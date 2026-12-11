"""
Eternum-IC  ·  tools/build_mod.py   (run via buildMod.bat)

Builds the release zip from the mod folder:

    dist/Eternum-IC-<version>.zip   Eternum-IC/<files> + Eternum-IC/manifest.json
    dist/version.json               what the in-game updater reads

The version comes from VERSION in core/bootstrap.rpy and is set there
from the kind of release you choose, counted from the latest released
version (asked live from GitHub's releases, plus the git tags v<x.y.z>):

    1  Major release   2.0.4 -> 3.0.0
    2  Minor release   2.0.4 -> 2.1.0
    3  Hotfix          2.0.4 -> 2.0.5   (Enter)

Only files that git
knows (committed or new, not ignored) and that players need are packed:
developer tools (dev/, tools/, *.bat), compiled files (*.rpyc), translation
work files and language folders (they ship separately) stay out.
"""

import hashlib
import io
import json
import os
import re
import subprocess
import sys
import zipfile

MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(MOD, "dist")
ZIP_ROOT = "Eternum-IC"

# Top-level folders/files that go into the release.
INCLUDE_DIRS = ("core", "compat", "ui", "maps", "labels", "assets", "tl")
INCLUDE_FILES = ("README.md",)
EXCLUDE_SUFFIXES = (".rpyc", ".rpymc", ".bak", ".icmod-tmp", ".pyc")
# Translation tooling that players don't need.
EXCLUDE_TL = ("im_tl_selftest.rpy", "im_tl_txt_merge.py")


class BuildError(Exception):
    pass


BOOTSTRAP = os.path.join(MOD, "core", "bootstrap.rpy")
VERSION_RE = re.compile(r'^(\s*VERSION\s*=\s*")([^"]+)(")', re.M)


def read_version():
    with io.open(BOOTSTRAP, encoding="utf-8") as f:
        m = VERSION_RE.search(f.read())
    if not m:
        raise BuildError("VERSION not found in core/bootstrap.rpy")
    return m.group(2)


def write_version(version):
    with io.open(BOOTSTRAP, encoding="utf-8", newline="") as f:
        text = f.read()
    new, n = VERSION_RE.subn(lambda m: m.group(1) + version + m.group(3), text, count=1)
    if not n:
        raise BuildError("VERSION not found in core/bootstrap.rpy")
    with io.open(BOOTSTRAP, "w", encoding="utf-8", newline="") as f:
        f.write(new)


def version_key(v):
    main, _sep, pre = str(v).lstrip("vV").partition("-")
    nums = tuple(int(x) for x in re.findall(r"\d+", main))
    return nums + (0,) * (4 - len(nums)), (0 if pre else 1), pre


# Kinds of release, in menu order: (key, menu text).
KINDS = (("major", "Major release"),
         ("minor", "Minor release"),
         ("hotfix", "Hotfix"))
DEFAULT_KIND = "hotfix"


def next_version(v, kind=DEFAULT_KIND):
    """
    The version after `v` for a release of `kind`:
        major  2.0.4 -> 3.0.0     minor  2.0.4 -> 2.1.0     hotfix  2.0.4 -> 2.0.5
    A pre-release becomes its own release if that is the step asked for
    (2.1.0-beta -> 2.1.0 for minor and hotfix, 3.0.0-beta -> 3.0.0 for all).
    """
    main, _sep, pre = str(v).lstrip("vV").partition("-")
    nums = [int(x) for x in re.findall(r"\d+", main)][:3]
    nums += [0] * (3 - len(nums))
    major, minor, patch = nums
    if kind == "major":
        nums = [major, 0, 0] if pre and not minor and not patch else [major + 1, 0, 0]
    elif kind == "minor":
        nums = [major, minor, 0] if pre and not patch else [major, minor + 1, 0]
    elif kind == "hotfix":
        nums = [major, minor, patch] if pre else [major, minor, patch + 1]
    else:
        raise BuildError("unknown kind of release %r" % (kind,))
    return ".".join(str(n) for n in nums)


def newest_released(latest=None, fetch=True):
    """Highest of `latest` (e.g. what GitHub serves) and the newest git tag."""
    known = [v for v in (latest, latest_tag(fetch)) if v]
    return max(known, key=version_key) if known else None


def ask_kind(newest):
    """Asks for the kind of release; shows the version each one gives."""
    print("Kind of release (latest released: %s):" % (newest or "-"))
    for i, (key, text) in enumerate(KINDS, 1):
        target = next_version(newest, key) if newest else read_version()
        mark = "   (Enter)" if key == DEFAULT_KIND else ""
        print("  %d  %-14s -> %s%s" % (i, text, target, mark))
    keys = [k for k, _t in KINDS]
    while True:
        answer = input("Choose 1-%d: " % len(KINDS)).strip().lower()
        if not answer:
            return DEFAULT_KIND
        if answer.isdigit() and 1 <= int(answer) <= len(KINDS):
            return keys[int(answer) - 1]
        for key, text in KINDS:
            if answer in (key, text.lower(), text.split()[0].lower()):
                return key
        print("  Please type a number from 1 to %d (or just Enter for %s)."
              % (len(KINDS), dict(KINDS)[DEFAULT_KIND]))


def latest_tag(fetch=True):
    """Highest v<version> tag (fetched from GitHub first, if possible)."""
    if fetch:
        try:
            git("fetch", "--tags", "--quiet")
        except BuildError:
            pass  # offline: the local tags have to do
    tags = [t[1:] for t in git("tag", "--list", "v*").split()
            if TAG_RE.match(t)]
    return max(tags, key=version_key) if tags else None


TAG_RE = re.compile(r"^v\d+(\.\d+)*(-[\w.]+)?$")


def repo_name():
    """owner/name of the GitHub repository origin points to."""
    url = git("remote", "get-url", "origin").strip()
    m = re.search(r"github\.com[:/]([^/]+/[^/]+?)(?:\.git)?/?$", url)
    if not m:
        raise BuildError("origin is not a GitHub repository: %s" % url)
    return m.group(1)


def github_latest(session=None):
    """
    Highest version released on GitHub (all releases, drafts included when
    `session` is logged in), straight from the GitHub API. Raises BuildError
    if GitHub can't be asked.
    """
    try:
        import requests
    except ImportError:
        raise BuildError("the 'requests' package is missing - run it with the .bat file")
    get = session.get if session is not None else requests.get
    url = "https://api.github.com/repos/%s/releases" % repo_name()
    versions = []
    page = 1
    while True:
        try:
            r = get(url, params={"per_page": 100, "page": page}, timeout=30,
                    headers={"Accept": "application/vnd.github+json"})
        except requests.RequestException as e:
            raise BuildError("could not ask GitHub for the latest release: %s" % e)
        if r.status_code != 200:
            raise BuildError("could not ask GitHub for the latest release (%s)" % r.status_code)
        items = r.json()
        versions += [rel["tag_name"][1:] for rel in items if TAG_RE.match(rel.get("tag_name") or "")]
        if len(items) < 100:
            break
        page += 1
    return max(versions, key=version_key) if versions else None


def ensure_version(kind=DEFAULT_KIND, newest=None):
    """
    Sets VERSION to the release of `kind` after `newest` (the newest released
    version, see newest_released). Without any release yet VERSION is kept.
    Returns (version, old version or None if nothing had to change).
    """
    current = read_version()
    if not newest:
        return current, None
    version = next_version(newest, kind)
    if version == current:
        return current, None
    write_version(version)
    return version, current


def git(*args):
    r = subprocess.run(["git"] + list(args), cwd=MOD, capture_output=True,
                       text=True, encoding="utf-8")
    if r.returncode:
        raise BuildError("git %s failed: %s" % (" ".join(args), r.stderr.strip()))
    return r.stdout


def wanted(rel):
    if rel.endswith(EXCLUDE_SUFFIXES):
        return False
    parts = rel.split("/")
    if len(parts) == 1:
        return rel in INCLUDE_FILES
    if parts[0] not in INCLUDE_DIRS:
        return False
    if parts[0] == "tl":
        # Only the loader/converter scripts, no language folders or work files.
        return len(parts) == 2 and rel.endswith(".rpy") and parts[1] not in EXCLUDE_TL
    return True


def collect():
    tracked = set(git("ls-files", "-c", "--exclude-standard").splitlines())
    untracked = set(git("ls-files", "-o", "--exclude-standard").splitlines())
    ignored = set(git("ls-files", "-c", "-i", "--exclude-standard").splitlines())
    files = sorted(p for p in (tracked | untracked) - ignored
                   if wanted(p) and os.path.isfile(os.path.join(MOD, p)))
    return files, sorted(p for p in files if p in untracked)


def build(quiet=False):
    version = read_version()
    files, untracked = collect()
    if not files:
        raise BuildError("no files to pack")

    manifest = {"version": version, "files": {}}
    blobs = {}
    for rel in files:
        with open(os.path.join(MOD, rel), "rb") as f:
            data = f.read()
        blobs[rel] = data
        manifest["files"][rel] = hashlib.sha256(data).hexdigest()

    os.makedirs(DIST, exist_ok=True)
    zip_name = "Eternum-IC-%s.zip" % version
    zip_path = os.path.join(DIST, zip_name)
    tmp = zip_path + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files:
            z.writestr(ZIP_ROOT + "/" + rel, blobs[rel])
        z.writestr(ZIP_ROOT + "/manifest.json", json.dumps(manifest, indent=1, sort_keys=True))
    os.replace(tmp, zip_path)

    with open(zip_path, "rb") as f:
        zip_data = f.read()
    info = {
        "version": version,
        "zip": zip_name,
        "sha256": hashlib.sha256(zip_data).hexdigest(),
        "size": len(zip_data),
        # Filled in by tools/release.py once the repository is known.
        "url": None,
    }
    with open(os.path.join(DIST, "version.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1)

    if not quiet:
        print("Eternum-IC %s: %d files, %.1f MB" % (version, len(files), len(zip_data) / 1048576.0))
        print("  " + zip_path)
        if untracked:
            print("\nNot committed yet (packed anyway):")
            for p in untracked:
                print("  " + p)
    return version, zip_path, info, untracked


def main():
    try:
        try:
            latest = github_latest()
            print("Latest release on GitHub: %s" % (latest or "-"))
        except BuildError as e:
            latest = None
            print("(%s - using the git tags)" % e)
        newest = newest_released(latest)
        kind = ask_kind(newest)
        version, old = ensure_version(kind, newest)
        if old:
            print("VERSION %s -> %s (core/bootstrap.rpy)\n" % (old, version))
        build()
    except BuildError as e:
        print("BUILD FAILED: %s" % e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
