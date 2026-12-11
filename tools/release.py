"""
Eternum-IC  ·  tools/release.py   (run via UploadNewRelease.bat)

Builds the zip (tools/build_mod.py) and publishes it on GitHub as the latest
release, together with version.json for the in-game updater:

    tag v<version>  ·  Eternum-IC-<version>.zip  ·  version.json

It asks for the kind of release - 1 Major (2.0.4 -> 3.0.0), 2 Minor
(-> 2.1.0) or 3 Hotfix (-> 2.0.5, also on Enter) - and sets VERSION in
core/bootstrap.rpy to that step after the latest release on GitHub (asked
live from the GitHub API; see tools/build_mod.py). GitHub is asked
again right before uploading; if someone released in the meantime, nothing
is uploaded. That change is committed ("Set version to <x>") and
pushed after you confirm, then the release is made from that commit.

Refuses to run if there are uncommitted changes (other than that VERSION
line), or the commit isn't pushed yet - the release must match GitHub.

Login: it asks which GitHub account to use (remembered for next time in
%APPDATA%/Eternum-IC/release_account.txt, Enter keeps it; or set
GITHUB_USER) and gets that account's login from the Git Credential Manager -
a browser window opens if that account isn't signed in yet. A token in
GITHUB_TOKEN / GH_TOKEN is used instead if set. The version commit is pushed
as that account too. The account is shown and must be confirmed before
anything is uploaded.

The release is created as a draft, the files are uploaded, and only then is
it published - players never see a release without its files.

version.json is signed with your release key (tools/release_key.py,
"ReleaseKey.bat setup" once). The password is asked at most once a month.
Your key must be one that players already trust: listed in RELEASE_KEYS of
the latest released version (any key for the very first signed release).
"""

import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_mod  # noqa: E402
import release_key  # noqa: E402

try:
    import requests
except ImportError:
    print("This needs the 'requests' package. Run it with UploadNewRelease.bat,"
          " which uses the game's own Python.")
    sys.exit(1)

API = "https://api.github.com"


class ReleaseError(Exception):
    pass


def git(*args, input=None, strip=True):
    r = subprocess.run(["git"] + list(args), cwd=build_mod.MOD, capture_output=True,
                       text=True, encoding="utf-8", input=input)
    if r.returncode:
        raise ReleaseError("git %s failed: %s" % (" ".join(args), r.stderr.strip()))
    return r.stdout.strip() if strip else r.stdout


def repo_name():
    url = git("remote", "get-url", "origin")
    m = re.search(r"github\.com[:/]([^/]+/[^/]+?)(?:\.git)?/?$", url)
    if not m:
        raise ReleaseError("origin is not a GitHub repository: %s" % url)
    return m.group(1)


USER_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,38}$")


def account_file():
    return os.path.join(release_key._appdir("APPDATA", "~"), "release_account.txt")


def account():
    """The GitHub account to release as: GITHUB_USER, or asked (remembered)."""
    user = os.environ.get("GITHUB_USER", "").strip()
    if user:
        if not USER_RE.match(user):
            raise ReleaseError("GITHUB_USER is not a valid GitHub name: %r" % user)
        return user
    saved = ""
    try:
        with open(account_file(), encoding="utf-8") as f:
            saved = f.read().strip()
    except OSError:
        pass
    while True:
        if saved:
            prompt = "GitHub account to release as [%s, Enter = keep]: " % saved
        else:
            prompt = "GitHub account to release as: "
        user = input(prompt).strip() or saved
        if USER_RE.match(user):
            break
        print("  Type your GitHub user name (letters, digits and -), e.g. Lucifer-wen.")
    if user != saved:
        with open(account_file(), "w", encoding="utf-8") as f:
            f.write(user + "\n")
    return user


def token(user):
    for var in ("GITHUB_TOKEN", "GH_TOKEN"):
        if os.environ.get(var):
            return os.environ[var]
    out = git("credential", "fill",
              input="protocol=https\nhost=github.com\nusername=%s\n\n" % user)
    for line in out.splitlines():
        if line.startswith("password="):
            return line[len("password="):]
    raise ReleaseError("no GitHub login found for %s (sign in when the browser asks, "
                       "or set GITHUB_TOKEN)" % user)


def push_as(user, repo):
    """Push HEAD to its upstream branch with `user`'s login, not git's default one."""
    branch = git("rev-parse", "--abbrev-ref", "@{u}").split("/", 1)[1]   # origin/main -> main
    git("push", "https://%s@github.com/%s.git" % (user, repo), "HEAD:refs/heads/" + branch)
    try:
        git("fetch", "--quiet")  # so origin/<branch> knows the new commit
    except ReleaseError:
        pass


BOOTSTRAP_REL = "core/bootstrap.rpy"


def version_only_change():
    """True if core/bootstrap.rpy differs from HEAD in nothing but VERSION."""
    committed = git("show", "HEAD:" + BOOTSTRAP_REL).replace("\r\n", "\n")
    with open(build_mod.BOOTSTRAP, encoding="utf-8") as f:
        working = f.read().replace("\r\n", "\n")
    v = build_mod.read_version()
    committed = build_mod.VERSION_RE.sub(lambda m: m.group(1) + v + m.group(3), committed, count=1)
    return committed.strip() == working.strip()


def bootstrap_modified():
    return bool(git("status", "--porcelain", "--", BOOTSTRAP_REL))


def check_tree():
    # Not stripped: " M core/..." starts with a space that is part of the status.
    changed = [line[3:] for line in git("status", "--porcelain", strip=False).splitlines() if line.strip()]
    if changed == [BOOTSTRAP_REL] and version_only_change():
        changed = []
    if changed:
        raise ReleaseError("there are uncommitted changes - commit them first: " + ", ".join(changed))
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
        user = account()

        s = requests.Session()
        s.headers.update({"Authorization": "Bearer " + token(user),
                          "Accept": "application/vnd.github+json",
                          "User-Agent": "Eternum-IC-release"})

        r = s.get(API + "/user", timeout=30)
        if r.status_code != 200:
            raise ReleaseError("GitHub login failed (%s)" % r.status_code)
        login = r.json()["login"]
        if login.lower() != user.lower():
            if os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN"):
                hint = "GITHUB_TOKEN / GH_TOKEN holds a token of %s - remove it or use one of %s." % (login, user)
            else:
                hint = "Run it again and type %s, or sign in as %s when the browser asks." % (login, user)
            raise ReleaseError("you chose the account %s, but the login belongs to %s. %s"
                               % (user, login, hint))

        # Newest release on GitHub (asked live, every release counts), so the
        # new one always gets the next number.
        latest = build_mod.github_latest(s)
        newest = build_mod.newest_released(latest)
        kind = build_mod.ask_kind(newest)
        kind_text = dict(build_mod.KINDS)[kind]

        # The key that signs must be one the players' updaters know: those of
        # the latest released version (the version they have).
        trusted = {}
        published = build_mod.latest_tag(fetch=True)
        if published:
            try:
                trusted = release_key.trusted_keys(git("show", "v%s:core/updater.rpy" % published))
            except (ReleaseError, release_key.KeyError_):
                trusted = {}
        signer, seed = release_key.unlock()
        public = release_key.b64(release_key.public_of(seed))
        sign_name, sign_seed = signer, seed
        if trusted and trusted.get(signer) != public:
            # After "I lost my key": the recovery code signs this one release,
            # which brings the new key to the players.
            rec = release_key.recovery_session()
            if rec and trusted.get(rec[0]) == release_key.b64(release_key.public_of(rec[1])):
                sign_name, sign_seed = rec
            else:
                raise ReleaseError(
                    "your release key (%s) is not trusted by players yet - the latest release %s "
                    "trusts: %s. Someone listed there must make the release that adds your key."
                    % (signer, latest, ", ".join(sorted(trusted))))
        if release_key.trusted_keys().get(signer) != public:
            raise ReleaseError("your key (%s) is not in RELEASE_KEYS of core/updater.rpy - "
                               "without it players won't accept your next releases. "
                               "Run ReleaseKey.bat setup / public." % signer)

        # Set VERSION for that kind of release (writes core/bootstrap.rpy, not committed yet).
        version, bumped_from = build_mod.ensure_version(kind, newest)
        tag = "v" + version
        r = s.get("%s/repos/%s/releases/tags/%s" % (API, repo, tag), timeout=30)
        if r.status_code == 200:
            raise ReleaseError("%s is already released on GitHub" % tag)

        version, zip_path, info, untracked = build_mod.build(quiet=True)
        if untracked:
            raise ReleaseError("files not committed: " + ", ".join(untracked))
        info["url"] = "https://github.com/%s/releases/download/%s/%s" % (repo, tag, info["zip"])
        info = release_key.sign_info(info, sign_name, sign_seed)
        sign_public = release_key.b64(release_key.public_of(sign_seed))
        if release_key.verify_info(info, {sign_name: sign_public}) != sign_name:
            raise ReleaseError("signing failed")
        version_json = json.dumps(info, indent=1).encode("utf-8")
        commit_version = bootstrap_modified()

        print("\nRelease Eternum-IC %s  (%s)" % (version, kind_text))
        print("  repository : %s" % repo)
        print("  GitHub user: %s" % login)
        if sign_name != signer:
            note = "  (recovery code - brings your new key to players)"
        else:
            note = "" if trusted else "  (first signed release)"
        print("  signed by  : %s%s" % (sign_name, note))
        print("  latest now : %s" % (latest or "-"))
        if commit_version:
            print("  commit     : new commit \"Set version to %s\" on %s, pushed first" % (version, head[:10]))
        else:
            print("  commit     : %s" % head[:10])
        print("  zip        : %s (%.1f MB)" % (info["zip"], info["size"] / 1048576.0))
        if input("\nUpload as the latest release? [y/N] ").strip().lower() not in ("y", "yes", "j", "ja"):
            if bumped_from:
                build_mod.write_version(bumped_from)
            print("Cancelled - nothing committed or uploaded.")
            return 1

        # Ask GitHub again right before uploading: someone may have released
        # while this one was being built or waiting for "y".
        now = build_mod.github_latest(s)
        taken = s.get("%s/repos/%s/releases/tags/%s" % (API, repo, tag), timeout=30).status_code == 200
        if taken or (now and build_mod.version_key(now) >= build_mod.version_key(version)):
            if bumped_from:
                build_mod.write_version(bumped_from)
            raise ReleaseError("meanwhile %s was released on GitHub - nothing was uploaded. "
                               "Pull the newest changes and start again; it will then take %s."
                               % ("v" + now if now else tag, build_mod.next_version(now or version, kind)))
        print("  latest on GitHub still %s - uploading %s" % (now or "-", tag))

        if commit_version:
            git("add", "--", BOOTSTRAP_REL)
            git("commit", "-m", "Set version to %s" % version)
            push_as(user, repo)
            head = git("rev-parse", "HEAD")
            print("  committed and pushed %s" % head[:10])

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

        if sign_name != signer:
            release_key.clear_recovery_session()
        print("\nPublished: %s" % r.json()["html_url"])
        return 0

    except (ReleaseError, build_mod.BuildError, release_key.KeyError_) as e:
        print("\nRELEASE FAILED: %s" % e)
        return 1


if __name__ == "__main__":
    sys.exit(main())
