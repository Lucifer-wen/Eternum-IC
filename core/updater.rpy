################################################################################
# Eternum-IC  ·  core/updater.rpy
#
# Updates the mod from its GitHub releases. Strictly opt-in: unless the
# player switched on "Check online" in the IC-Mod settings, this file never
# touches the network.
#
#   Ask me        a new version is announced in the game; the player chooses
#                 "Update now", "Later" or "Skip this version"
#   Auto update   it is downloaded and installed in the background, then the
#                 game reloads (and continues where it was)
#
# Developer installs (a git checkout, or dev/ tools present) never update:
# that would overwrite work in progress. Use git there.
#
# What a release contains (made by tools/build_mod.py, uploaded by
# tools/release.py):
#   version.json            {"version", "zip", "url", "sha256", "size"}
#   Eternum-IC-<v>.zip      Eternum-IC/... + Eternum-IC/manifest.json
#                           (version + sha256 of every file)
# The check reads releases/latest/download/version.json (one small request,
# no GitHub API rate limit). An update is only installed if the zip's hash
# matches version.json and every file matches the manifest. Files of the old
# version that the new one no longer has are removed (with their .rpyc);
# files that aren't in a manifest (translations, your own files) are never
# touched. If anything fails, all files are restored.
################################################################################

default persistent.icmod_update_check = False
default persistent.icmod_update_mode = "ask"
default persistent.icmod_update_skip = None

init -950 python in icmod:
    import hashlib as _hashlib
    import json as _json
    import threading as _threading

    UPDATE_REPO = "Lucifer-wen/Eternum-IC"
    VERSION_URL = "https://github.com/%s/releases/latest/download/version.json" % UPDATE_REPO
    _MAX_ZIP = 200 * 1024 * 1024
    _USER_AGENT = "Eternum-IC-updater"

    def version_key(v):
        """Sortable form of "2.0.1" / "2.1.0-beta" (pre-releases sort first)."""
        import re
        main, _sep, pre = _bi.str(v).lstrip("vV").partition("-")
        nums = _bi.tuple(_bi.int(x) for x in re.findall(r"\d+", main))
        return nums + (0,) * (4 - _bi.len(nums)), (0 if pre else 1), pre

    def updates_allowed():
        return not (IS_DEV or HAS_DEV_TOOLS)

    class _UpdateState(_bi.object):
        pass

    UP = _UpdateState()
    UP.state = "idle"      # idle checking current available downloading installed reloading error
    UP.info = None         # version.json of the latest release
    UP.message = ""
    UP.started = False     # first automatic check done this session
    UP.offered = False     # "Ask me" prompt shown for UP.info
    UP.busy = False        # a worker thread is running

    def _set(state, message=""):
        UP.state = state
        UP.message = message

    # ------------------------------------------------------------- workers
    # They run in a thread and must not call Ren'Py. The poll below (main
    # thread) reacts to their result.

    def _get(url, timeout):
        import requests
        r = requests.get(url, timeout=timeout, headers={"User-Agent": _USER_AGENT})
        return r

    def _check_worker(mode, skip, manual):
        try:
            r = _get(VERSION_URL, 15)
            if r.status_code == 404:
                _set("current", "No update information published yet.")
                return
            r.raise_for_status()
            info = r.json()
            for k in ("version", "url", "sha256"):
                if not _bi.isinstance(info.get(k), _bi.str):
                    raise ValueError("version.json has no %r" % k)
            if version_key(info["version"]) <= version_key(VERSION):
                _set("current", "Up to date.")
                return
            if skip == info["version"] and not manual:
                _set("current", "Version %s skipped." % info["version"])
                return
            UP.info = info
            UP.offered = False
            if mode == "auto":
                _install_worker(info)
            else:
                _set("available", "Version %s is available." % info["version"])
        except Exception as e:
            log("update check failed: %r", e)
            _set("error", "Update check failed: %s" % (e,))
        finally:
            UP.busy = False

    def _safe_rel(p):
        p = p.replace("\\", "/")
        if not p or p.startswith("/") or ":" in p or ".." in p.split("/"):
            raise ValueError("unsafe path in update: %r" % p)
        return p

    def _sha(data):
        return _hashlib.sha256(data).hexdigest()

    def _install_worker(info):
        import io, shutil, tempfile, zipfile
        _set("downloading", "Downloading %s..." % info["version"])
        backup = None
        written = []        # (target, backup copy or None)
        try:
            r = _get(info["url"], 120)
            r.raise_for_status()
            data = r.content
            if _bi.len(data) > _MAX_ZIP:
                raise ValueError("download too large")
            if _sha(data) != info["sha256"].lower():
                raise ValueError("download is damaged (checksum mismatch)")

            z = zipfile.ZipFile(io.BytesIO(data))
            names = [n for n in z.namelist() if n.endswith("manifest.json") and n.count("/") <= 1]
            if _bi.len(names) != 1:
                raise ValueError("no manifest in the update")
            prefix = names[0][:-_bi.len("manifest.json")]
            manifest_raw = z.read(names[0])
            manifest = _json.loads(manifest_raw.decode("utf-8"))
            if manifest.get("version") != info["version"]:
                raise ValueError("manifest is for version %r" % manifest.get("version"))
            new_files = _bi.dict((_safe_rel(p), h) for p, h in manifest["files"].items())

            # Read and verify everything before the first file is touched.
            contents = _bi.dict()
            for rel, h in new_files.items():
                blob = z.read(prefix + rel)
                if _sha(blob) != h:
                    raise ValueError("%s is damaged in the update" % rel)
                contents[rel] = blob

            root = abspath()
            old_files = ()
            try:
                with _bi.open(_os.path.join(root, "manifest.json"), "rb") as f:
                    old_files = [_safe_rel(p) for p in _json.loads(f.read().decode("utf-8"))["files"]]
            except Exception:
                pass

            backup = tempfile.mkdtemp(prefix="icmod-update-backup-")

            def save(target):
                if _os.path.exists(target):
                    copy = _os.path.join(backup, "%d" % _bi.len(written))
                    shutil.copy2(target, copy)
                    written.append((target, copy))
                else:
                    written.append((target, None))

            _set("downloading", "Installing %s..." % info["version"])
            for rel in _bi.sorted(contents):
                target = _os.path.join(root, *rel.split("/"))
                save(target)
                d = _os.path.dirname(target)
                if not _os.path.isdir(d):
                    _os.makedirs(d)
                tmp = target + ".icmod-tmp"
                try:
                    with _bi.open(tmp, "wb") as f:
                        f.write(contents[rel])
                    _os.replace(tmp, target)
                finally:
                    if _os.path.exists(tmp):
                        _os.remove(tmp)

            for rel in old_files:
                if rel in new_files:
                    continue
                target = _os.path.join(root, *rel.split("/"))
                gone = [target]
                if target.endswith(".rpy"):
                    gone.append(target + "c")
                for g in gone:
                    if _os.path.exists(g):
                        save(g)
                        _os.remove(g)

            target = _os.path.join(root, "manifest.json")
            save(target)
            with _bi.open(target, "wb") as f:
                f.write(manifest_raw)

            log("updated %s -> %s (%d files)", VERSION, info["version"], _bi.len(contents))
            _set("installed", "Version %s installed." % info["version"])

        except Exception as e:
            log("update failed: %r", e)
            for target, copy in _bi.reversed(written):
                try:
                    if copy is None:
                        if _os.path.exists(target):
                            _os.remove(target)
                    else:
                        shutil.copy2(copy, target)
                except Exception as e2:
                    log("update rollback of %s failed: %r", target, e2)
            _set("error", "Update failed, nothing changed: %s" % (e,))
        finally:
            UP.busy = False
            if backup:
                shutil.rmtree(backup, ignore_errors=True)

    def _start(target, *args):
        UP.busy = True
        t = _threading.Thread(target=target, args=args, name="icmod-update")
        t.daemon = True
        t.start()

    # ---------------------------------------------------------- main thread

    def update_check(manual=False):
        """Looks for a new version - only if the player opted in."""
        p = renpy.store.persistent
        if not updates_allowed():
            if manual and p.icmod_update_check:
                renpy.notify("Developer install - the updater doesn't run here.")
            return
        if not p.icmod_update_check or UP.busy:
            return
        UP.started = True
        _set("checking", "Checking for updates...")
        _start(_check_worker, p.icmod_update_mode, p.icmod_update_skip, manual)

    def update_install():
        """"Update now" in the Ask-me prompt or the settings."""
        if UP.busy or UP.info is None or not updates_allowed():
            return
        _set("downloading", "Downloading %s..." % UP.info["version"])
        _start(_install_worker, UP.info)

    def update_skip():
        if UP.info is not None:
            renpy.store.persistent.icmod_update_skip = UP.info["version"]
            _set("current", "Version %s skipped." % UP.info["version"])
        renpy.hide_screen("icmod_update_offer")

    def update_poll_needed():
        if not updates_allowed():
            return False
        if not UP.started:
            return bool(renpy.store.persistent.icmod_update_check)
        return UP.busy or UP.state in ("available", "installed", "reloading")

    def update_poll():
        """Runs about once a second while something update-related is going on."""
        if not UP.started:
            update_check()
            return
        if UP.state == "available" and not UP.offered:
            UP.offered = True
            renpy.show_screen("icmod_update_offer")
            renpy.restart_interaction()
        elif UP.state == "installed":
            _set("reloading", "Updated to %s - reloading..." % UP.info["version"])
            renpy.notify(UP.message)
        elif UP.state == "reloading":
            UP.state = "idle"
            renpy.hide_screen("icmod_update_offer")
            if RT.game_started:
                # In a game: save, reload, load - the player continues there.
                renpy.reload_script()
            else:
                # Splashscreen / main menu: nothing to keep. reload_script()
                # would save and reload the splashscreen state, which has no
                # mode and so pops up the mode question (and that choice would
                # then leak into the next new game).
                renpy.utter_restart()

    def update_status():
        """One line for the settings page."""
        if not updates_allowed():
            return "Developer install: the settings are kept, but nothing is checked or downloaded - update with git."
        if not renpy.store.persistent.icmod_update_check:
            return "Off. Nothing is sent anywhere."
        return UP.message or "Checked when the game starts."
