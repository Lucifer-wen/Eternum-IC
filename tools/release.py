"""
Eternum-IC  ·  tools/release.py   (run via UploadNewRelease.bat)

Builds the zip (tools/build_mod.py) and publishes it on GitHub as the latest
release, together with version.json for the in-game updater:

    tag v<version>  ·  Eternum-IC-<version>.zip  ·  version.json

Refuses to run if
  * there are uncommitted changes, or the commit isn't pushed yet
    (the release must match what is on GitHub),
  * v<version> already exists or isn't newer than the latest release
    (bump VERSION in core/bootstrap.rpy first).

Login: the token git already uses for github.com (Git Credential Manager),
or the GITHUB_TOKEN / GH_TOKEN environment variable. The account is shown
and must be confirmed before anything is uploaded.

The release is created as a draft, the files are uploaded, and only then is
it published - players never see a release without its files.
"""

import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_mod  # noqa: E402

try:
    import requests
except ImportError:
    print("This needs the 'requests' package. Run it with UploadNewRelease.bat,"
          " which uses the game's own Python.")
    sys.exit(1)

API = "https://api.github.com"


class ReleaseError(Exception):
    pass


def git(*args, input=None):
    r = subprocess.run(["git"] + list(args), cwd=build_mod.MOD, capture_output=True,
                       text=True, encoding="utf-8", input=input)
    if r.returncode:
        raise ReleaseError("git %s failed: %s" % (" ".join(args), r.stderr.strip()))
    return r.stdout.strip()


def repo_name():
    url = git("remote", "get-url", "origin")
    m = re.search(r"github\.com[:/]([^/]+/[^/]+?)(?:\.git)?/?$", url)
    if not m:
        raise ReleaseError("origin is not a GitHub repository: %s" % url)
    return m.group(1)


def token():
    for var in ("GITHUB_TOKEN", "GH_TOKEN"):
        if os.environ.get(var):
            return os.environ[var]
    out = git("credential", "fill", input="protocol=https\nhost=github.com\n\n")
    for line in out.splitlines():
        if line.startswith("password="):
            return line[len("password="):]
    raise ReleaseError("no GitHub login found (set GITHUB_TOKEN or push once with git)")


def check_tree():
    if git("status", "--porcelain"):
        raise ReleaseError("there are uncommitted changes - commit them first")
    try:
        git("rev-parse", "@{u}")
    except ReleaseError:
        raise ReleaseError("this branch has no upstream - push it first")
    git("fetch", "--quiet")
    head = git("rev-parse", "HEAD")
    if head != git("rev-parse", "@{u}"):
        raise ReleaseError("HEAD is not the pushed commit - push (or pull) first")
    return head


def main():
    try:
        repo = repo_name()
        head = check_tree()
        version = build_mod.read_version()
        tag = "v" + version

        s = requests.Session()
        s.headers.update({"Authorization": "Bearer " + token(),
                          "Accept": "application/vnd.github+json",
                          "User-Agent": "Eternum-IC-release"})

        r = s.get(API + "/user", timeout=30)
        if r.status_code != 200:
            raise ReleaseError("GitHub login failed (%s)" % r.status_code)
        login = r.json()["login"]

        r = s.get("%s/repos/%s/releases/tags/%s" % (API, repo, tag), timeout=30)
        if r.status_code == 200:
            raise ReleaseError("%s is already released - bump VERSION in core/bootstrap.rpy" % tag)

        r = requests.get("https://github.com/%s/releases/latest/download/version.json" % repo, timeout=30)
        latest = r.json().get("version") if r.status_code == 200 else None
        if latest and build_mod.version_key(version) <= build_mod.version_key(latest):
            raise ReleaseError("%s is not newer than the latest release %s" % (version, latest))

        version, zip_path, info, untracked = build_mod.build(quiet=True)
        if untracked:
            raise ReleaseError("files not committed: " + ", ".join(untracked))
        info["url"] = "https://github.com/%s/releases/download/%s/%s" % (repo, tag, info["zip"])
        version_json = json.dumps(info, indent=1).encode("utf-8")

        print("Release Eternum-IC %s" % version)
        print("  repository : %s" % repo)
        print("  GitHub user: %s" % login)
        print("  commit     : %s" % head[:10])
        print("  latest now : %s" % (latest or "-"))
        print("  zip        : %s (%.1f MB)" % (info["zip"], info["size"] / 1048576.0))
        if input("\nUpload as the latest release? [y/N] ").strip().lower() not in ("y", "yes", "j", "ja"):
            print("Cancelled - nothing uploaded.")
            return 1

        r = s.post("%s/repos/%s/releases" % (API, repo), timeout=60, json={
            "tag_name": tag,
            "target_commitish": head,
            "name": "Eternum-IC %s" % version,
            "generate_release_notes": True,
            "draft": True,
        })
        if r.status_code != 201:
            raise ReleaseError("creating the release failed: %s %s" % (r.status_code, r.text[:300]))
        rel = r.json()
        upload = rel["upload_url"].split("{")[0]

        try:
            with open(zip_path, "rb") as f:
                zip_data = f.read()
            for name, data, ctype in ((info["zip"], zip_data, "application/zip"),
                                      ("version.json", version_json, "application/json")):
                print("  uploading %s ..." % name)
                r = s.post(upload, params={"name": name}, data=data, timeout=600,
                           headers={"Content-Type": ctype})
                if r.status_code != 201:
                    raise ReleaseError("upload of %s failed: %s %s" % (name, r.status_code, r.text[:300]))

            r = s.patch("%s/repos/%s/releases/%d" % (API, repo, rel["id"]), timeout=60,
                        json={"draft": False, "make_latest": "true"})
            if r.status_code != 200:
                raise ReleaseError("publishing failed: %s %s" % (r.status_code, r.text[:300]))
        except Exception:
            s.delete("%s/repos/%s/releases/%d" % (API, repo, rel["id"]), timeout=60)
            print("  (draft removed again)")
            raise

        print("\nPublished: %s" % r.json()["html_url"])
        return 0

    except (ReleaseError, build_mod.BuildError) as e:
        print("\nRELEASE FAILED: %s" % e)
        return 1


if __name__ == "__main__":
    sys.exit(main())
