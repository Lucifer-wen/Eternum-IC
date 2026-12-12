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
# that would overwrite work in progress. Use git there. Instead they get the
# update test (IC-Mod settings -> "Update test"): it runs the real installer,
# but into a copy outside the game folder - see update_test() below.
#
# What a release contains (made by tools/build_mod.py, uploaded by
# tools/release.py):
#   version.json            {"version", "zip", "url", "sha256", "size"}
#   Eternum-IC-<v>.zip      Eternum-IC/... + Eternum-IC/manifest.json
#                           (version + sha256 of every file)
# Every release is signed (tools/release_key.py): version.json carries
# "signer" and "sig", an Ed25519 signature over the rest of it (which holds
# the zip's sha256). An update is only offered and installed if one of
# RELEASE_KEYS below signed it - creating a release on GitHub (collaborators,
# a stolen login) is not enough. New keys only count once a release that
# contains them is installed, so a key can't be slipped in with an update.
#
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

    # Public keys of the people who may release: tools/release_key.py
    # ("ReleaseKey.bat setup") adds yours. Empty: updates are not checked
    # (only until the first signed release).
    RELEASE_KEYS = _bi.dict((
        ("Lucifer-wen", "RjQvUA+QGJgyiMLj6Ca1wH4b6mDiWkWGsO+nKLYKcP0="),
        ("Lucifer-wen-recovery", "4c6XKUPo4h5HmCtabTyHXebUcAmITQCgSMI5trzY7IY="),
        ("BlueArrow2000", "XKPKjY/2NXcP346Jl6Nt/TPVRwekhImK1cKJ3+SZr3E="),
    ))

    def signed_by(info):
        """Name of the RELEASE_KEYS key that signed version.json `info`, None if
        none did, "" if no keys are configured (nothing to check)."""
        if not RELEASE_KEYS:
            return ""
        import base64, ecdsa
        sig = info.get("sig")
        if not _bi.isinstance(sig, _bi.str):
            return None
        data = _json.dumps(_bi.dict((k, v) for k, v in info.items() if k not in ("sig", "signer")),
                           sort_keys=True, separators=(",", ":")).encode("utf-8")
        for name, pub in RELEASE_KEYS.items():
            try:
                vk = ecdsa.VerifyingKey.from_string(base64.b64decode(pub), curve=ecdsa.Ed25519)
                if vk.verify(base64.b64decode(sig), data):
                    return name
            except Exception:
                continue
        return None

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

    def _check_info(info):
        for k in ("version", "url", "sha256"):
            if not _bi.isinstance(info.get(k), _bi.str):
                raise ValueError("version.json has no %r" % k)
        return info

    def _fetch_info():
        """version.json of the latest release, or None if none is published."""
        r = _get(VERSION_URL, 15)
        if r.status_code == 404:
            return None
        r.raise_for_status()
        return _check_info(r.json())

    def _check_worker(mode, skip, manual):
        try:
            info = _fetch_info()
            if info is None:
                _set("current", "No update information published yet.")
                return
            if version_key(info["version"]) <= version_key(VERSION):
                _set("current", "Up to date.")
                return
            if skip == info["version"] and not manual:
                _set("current", "Version %s skipped." % info["version"])
                return
            if signed_by(info) is None:
                log("update %s refused: not signed by a trusted key (signer %r)",
                    info["version"], info.get("signer"))
                _set("error", "Version %s is not signed by the mod's authors - not installed. "
                              "Please report this on GitHub." % info["version"])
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

    def _verify_zip(info, data):
        if _bi.len(data) > _MAX_ZIP:
            raise ValueError("download too large")
        if _sha(data) != info["sha256"].lower():
            raise ValueError("download is damaged (checksum mismatch)")
        return data

    def _download(info):
        r = _get(info["url"], 120)
        r.raise_for_status()
        return _verify_zip(info, r.content)

    class _SimulatedFailure(_bi.Exception):
        pass

    def _install(info, data, root, progress=None, simulate_failure=False):
        """
        Installs the verified zip `data` into the mod folder `root`.
        Returns {"added", "changed", "unchanged", "removed"} (relative paths).
        On any error every file is restored and the error is raised again.
        `simulate_failure` raises _SimulatedFailure right before the end (after
        all files were written and removed) - the update test uses it to check
        that the restore really brings everything back.
        """
        import io, shutil, tempfile, zipfile
        report = _bi.dict(added=[], changed=[], unchanged=[], removed=[])
        backup = None
        written = []        # (target, backup copy or None)
        try:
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

            if progress:
                progress("Installing %s..." % info["version"])
            for rel in _bi.sorted(contents):
                target = _os.path.join(root, *rel.split("/"))
                if _os.path.exists(target):
                    with _bi.open(target, "rb") as f:
                        same = f.read() == contents[rel]
                    report["unchanged" if same else "changed"].append(rel)
                    if same:
                        continue
                else:
                    report["added"].append(rel)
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
                        report["removed"].append(rel if g == target else rel + "c")

            target = _os.path.join(root, "manifest.json")
            save(target)
            with _bi.open(target, "wb") as f:
                f.write(manifest_raw)

            if simulate_failure:
                raise _SimulatedFailure("simulated failure at the last step")
            return report

        except BaseException:
            for target, copy in _bi.reversed(written):
                try:
                    if copy is None:
                        if _os.path.exists(target):
                            _os.remove(target)
                    else:
                        shutil.copy2(copy, target)
                except Exception as e2:
                    log("update rollback of %s failed: %r", target, e2)
            raise
        finally:
            if backup:
                shutil.rmtree(backup, ignore_errors=True)

    def _install_worker(info):
        _set("downloading", "Downloading %s..." % info["version"])
        try:
            if signed_by(info) is None:
                raise ValueError("the update is not signed by the mod's authors")
            data = _download(info)
            report = _install(info, data, abspath(), progress=lambda m: _set("downloading", m))
            log("updated %s -> %s (%d new, %d changed, %d removed)", VERSION, info["version"],
                _bi.len(report["added"]), _bi.len(report["changed"]), _bi.len(report["removed"]))
            _set("installed", "Version %s installed." % info["version"])
        except Exception as e:
            log("update failed: %r", e)
            _set("error", "Update failed, nothing changed: %s" % (e,))
        finally:
            UP.busy = False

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
            return ("Developer install: nothing is installed here - update with git. "
                    "The update test below tries a release on a copy instead.")
        if not renpy.store.persistent.icmod_update_check:
            return "Off. Nothing is sent anywhere."
        return UP.message or "Checked when the game starts."

    # ----------------------------------------------------------- update test
    #
    # Developer installs only. Runs the real installer (_install), but into a
    # sandbox OUTSIDE game/ (Ren'Py would load .rpy files below game/):
    #
    #     <game root>/icmod_update_test/<mod folder>/
    #
    #   "release"  old version = a copy of this working copy (with a manifest
    #              of the files a release of it would contain, so removing
    #              files is tested too), update = the latest GitHub release -
    #              exactly what a player's updater would download.
    #   "local"    old version = the latest GitHub release (installed fresh
    #              into the empty sandbox; your working copy if offline),
    #              update = dist/ from buildMod.bat - what players will get
    #              once you upload this build.
    #
    # Both also run the install once more on a second copy with a failure
    # forced at the very end, and check that the restore leaves every file
    # exactly as it was. The report goes to icmod_update_test.txt (next to
    # icmod_log.txt). The sandbox stays for inspection until the next test.

    class _UpdateTest(_bi.object):
        pass

    UPT = _UpdateTest()
    UPT.busy = False
    UPT.state = "idle"      # idle running passed failed
    UPT.message = ""
    UPT.unseen = False      # finished, not announced yet
    UPT.report = None       # path of the report file

    TEST_DIR = "icmod_update_test"
    # What tools/build_mod.py packs (keep in sync): used to give the working
    # copy the manifest a release of it would have.
    _RELEASE_DIRS = ("core", "compat", "ui", "maps", "labels", "assets", "tl")
    _RELEASE_FILES = ("README.md",)
    _RELEASE_SKIP = (".rpyc", ".rpymc", ".bak", ".icmod-tmp", ".pyc")
    _RELEASE_SKIP_TL = ("im_tl_selftest.rpy", "im_tl_txt_merge.py")

    def _t(msg):
        UPT.message = msg

    def _release_wanted(rel):
        if rel.endswith(_RELEASE_SKIP):
            return False
        parts = rel.split("/")
        if _bi.len(parts) == 1:
            return rel in _RELEASE_FILES
        if parts[0] not in _RELEASE_DIRS:
            return False
        if parts[0] == "tl":
            return _bi.len(parts) == 2 and rel.endswith(".rpy") and parts[1] not in _RELEASE_SKIP_TL
        return True

    def _snapshot(root):
        """rel path -> sha256 of every file below `root`."""
        rv = _bi.dict()
        for d, _dirs, files in _os.walk(root):
            for fn in files:
                full = _os.path.join(d, fn)
                rel = _os.path.relpath(full, root).replace("\\", "/")
                with _bi.open(full, "rb") as f:
                    rv[rel] = _sha(f.read())
        return rv

    def _copy_working_copy(dst):
        import shutil
        shutil.copytree(abspath(), dst, ignore=shutil.ignore_patterns(
            ".git", ".vs", "dist", "__pycache__", "*.icmod-tmp"))
        if not _os.path.exists(_os.path.join(dst, "manifest.json")):
            files = _bi.dict((rel, h) for rel, h in _snapshot(dst).items() if _release_wanted(rel))
            with _bi.open(_os.path.join(dst, "manifest.json"), "w", encoding="utf-8") as f:
                f.write(_json.dumps(_bi.dict(version=VERSION, files=files), indent=1, sort_keys=True))

    def _local_build():
        dist = abspath("dist")
        try:
            with _bi.open(_os.path.join(dist, "version.json"), "rb") as f:
                info = _json.loads(f.read().decode("utf-8"))
        except (IOError, OSError):
            raise ValueError("no local build in dist/ - run buildMod.bat first")
        name = info.get("zip") or _os.path.basename(info.get("url") or "")
        if not name or not _bi.isinstance(info.get("sha256"), _bi.str):
            raise ValueError("dist/version.json is incomplete - run buildMod.bat again")
        with _bi.open(_os.path.join(dist, _os.path.basename(name)), "rb") as f:
            data = f.read()
        return info, _verify_zip(info, data)

    def _test_worker(source):
        import shutil, time
        out = []
        w = out.append
        ok = True
        try:
            base = update_test_dir()
            shutil.rmtree(base, ignore_errors=True)
            root = _os.path.join(base, ROOT)
            w("Eternum-IC update test  %s" % time.strftime("%Y-%m-%d %H:%M:%S"))
            w("Sandbox: %s" % root)
            w("Your working copy is not touched.")
            w("")

            if source == "release":
                _t("Reading version.json of the latest release...")
                info = _fetch_info()
                if info is None:
                    raise ValueError("no release published yet (%s)" % VERSION_URL)
                _t("Downloading %s..." % info["version"])
                data = _download(info)
                w("Update:      latest release %s from GitHub (%d bytes, checksum ok)" % (info["version"], _bi.len(data)))
                _t("Copying the working copy...")
                _copy_working_copy(root)
                old_version = VERSION
                w("Old version: your working copy %s" % VERSION)
            else:
                info, data = _local_build()
                w("Update:      local build %s from dist/ (%d bytes, checksum ok)" % (info["version"], _bi.len(data)))
                try:
                    _t("Downloading the latest release as the old version...")
                    rinfo = _fetch_info()
                    if rinfo is None:
                        raise ValueError("no release published yet")
                    rdata = _download(rinfo)
                    _os.makedirs(root)
                    _install(rinfo, rdata, root)
                    old_version = rinfo["version"]
                    w("Old version: latest release %s, freshly installed into the empty sandbox (fresh install ok)" % old_version)
                except Exception as e:
                    shutil.rmtree(root, ignore_errors=True)
                    _copy_working_copy(root)
                    old_version = VERSION
                    w("Old version: your working copy %s (latest release not available: %s)" % (VERSION, e))

            signer = signed_by(info)
            if signer:
                w("Signature:   ok, signed by %s" % signer)
            elif signer == "":
                w("Signature:   not checked - RELEASE_KEYS is empty (ReleaseKey.bat setup)")
            elif source == "local":
                w("Signature:   none yet - UploadNewRelease.bat signs it when uploading")
            else:
                w("Signature:   MISSING OR INVALID (signer %r) - players' updaters refuse this release"
                  % info.get("signer"))
                ok = False

            offered = version_key(info["version"]) > version_key(old_version)
            w("")
            if offered:
                w("Would players get it?  yes  (%s -> %s)" % (old_version, info["version"]))
            elif source == "local":
                w("Would players get it?  NO - %s is not newer than %s; the updater only "
                  "installs newer versions (buildMod.bat raises the version)" % (info["version"], old_version))
                ok = False
            else:
                w("Would players get it?  not from your version (%s is not older than %s) - "
                  "installed anyway for the test" % (old_version, info["version"]))

            before = _snapshot(root)

            # 1. Restore test, on a copy.
            _t("Testing the restore after a failed update...")
            rb = root + "-restore-test"
            shutil.copytree(root, rb)
            try:
                _install(info, data, rb, simulate_failure=True)
                restored = False
                why = "the simulated failure didn't happen"
            except _SimulatedFailure:
                after_rb = _snapshot(rb)
                restored = after_rb == before
                why = ""
                if not restored:
                    diff = _bi.sorted(_bi.set(after_rb.items()) ^ _bi.set(before.items()))
                    why = "differs: " + ", ".join(_bi.sorted(_bi.set(k for k, _h in diff)))[:500]
            finally:
                shutil.rmtree(rb, ignore_errors=True)
            w("Restore after a failure:  %s" % ("ok - every file as before" if restored else "FAILED - " + why))
            ok = ok and restored

            # 2. The real install into the sandbox.
            _t("Installing %s into the sandbox..." % info["version"])
            report = _install(info, data, root)
            after = _snapshot(root)

            import zipfile, io
            z = zipfile.ZipFile(io.BytesIO(data))
            mname = [n for n in z.namelist() if n.endswith("manifest.json") and n.count("/") <= 1][0]
            manifest = _json.loads(z.read(mname).decode("utf-8"))
            bad = [rel for rel, h in manifest["files"].items() if after.get(_safe_rel(rel)) != h]
            w("Install:                  %s" % ("ok" if not bad else "FAILED"))
            ok = ok and not bad

            kept = _bi.sorted(rel for rel in after if rel not in manifest["files"]
                              and rel != "manifest.json" and not rel.endswith((".rpyc", ".rpymc")))
            w("")
            w("  %4d new" % _bi.len(report["added"]))
            w("  %4d changed" % _bi.len(report["changed"]))
            w("  %4d unchanged" % _bi.len(report["unchanged"]))
            w("  %4d removed (files of the old version the new one doesn't have)" % _bi.len(report["removed"]))
            w("  %4d kept (not part of any release: translations, dev/, your own files; .rpyc not listed)" % _bi.len(kept))
            for title, items in (("NOT AS IN THE MANIFEST", bad), ("New", report["added"]),
                                 ("Changed", report["changed"]), ("Removed", report["removed"]),
                                 ("Kept", kept)):
                if items:
                    w("")
                    w("%s:" % title)
                    for rel in _bi.sorted(items):
                        w("    " + rel)
            w("")
            w("Not tested here: the reload of the running game after an update.")

            if ok:
                UPT.state = "passed"
                _t("Update test passed: %s -> %s, %d new, %d changed, %d removed." % (
                    old_version, info["version"], _bi.len(report["added"]),
                    _bi.len(report["changed"]), _bi.len(report["removed"])))
            else:
                UPT.state = "failed"
                _t("Update test FAILED - see the report.")
        except Exception as e:
            log("update test failed: %r", e)
            w("")
            w("FAILED: %s" % (e,))
            UPT.state = "failed"
            _t("Update test failed: %s" % (e,))
        finally:
            try:
                path = _os.path.join(renpy.config.logdir or renpy.config.basedir, "icmod_update_test.txt")
                with _bi.open(path, "w", encoding="utf-8") as f:
                    f.write("\n".join(out) + "\n")
                UPT.report = path
            except Exception as e:
                log("update test report not written: %r", e)
            log("update test (%s): %s", source, UPT.message)
            UPT.busy = False
            UPT.unseen = True

    def update_test(source):
        """Developer installs: try an update on a copy ("release" or "local")."""
        if updates_allowed() or UPT.busy:
            return
        UPT.busy = True
        UPT.state = "running"
        UPT.report = None
        _t("Starting...")
        t = _threading.Thread(target=_test_worker, args=(source,), name="icmod-update-test")
        t.daemon = True
        t.start()

    def update_test_dir():
        return _os.path.join(renpy.config.basedir, TEST_DIR)

    def update_test_poll():
        if not UPT.busy and UPT.unseen:
            UPT.unseen = False
            renpy.notify(UPT.message)

    def open_path(p):
        """Opens a file or folder with the system's default program."""
        try:
            if renpy.windows:
                _os.startfile(p)
            else:
                import subprocess
                subprocess.Popen(["open" if renpy.macintosh else "xdg-open", p])
        except Exception as e:
            renpy.notify("Can't open %s: %s" % (p, e))
