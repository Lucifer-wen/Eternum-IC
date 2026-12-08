"""
Eternum-IC  ·  tools/build_mod.py   (run via buildMod.bat)

Builds the release zip from the mod folder:

    dist/Eternum-IC-<version>.zip   Eternum-IC/<files> + Eternum-IC/manifest.json
    dist/version.json               what the in-game updater reads

The version comes from VERSION in core/bootstrap.rpy. Only files that git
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


def read_version():
    with io.open(os.path.join(MOD, "core", "bootstrap.rpy"), encoding="utf-8") as f:
        m = re.search(r'^\s*VERSION\s*=\s*"([^"]+)"', f.read(), re.M)
    if not m:
        raise BuildError("VERSION not found in core/bootstrap.rpy")
    return m.group(1)


def version_key(v):
    main, _sep, pre = str(v).lstrip("vV").partition("-")
    nums = tuple(int(x) for x in re.findall(r"\d+", main))
    return nums + (0,) * (4 - len(nums)), (0 if pre else 1), pre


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
        build()
    except BuildError as e:
        print("BUILD FAILED: %s" % e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
