################################################################################
# Eternum-IC  ·  core/bootstrap.rpy
#
# Creates the `icmod` namespace and everything the rest of the mod relies on:
# the mod's root folder, logging and a few tiny helpers.
#
# All mod code lives in `init python in icmod:` blocks, so nothing leaks into
# the game's store. Screens reach it as `icmod.<name>`.
#
# Runtime state is kept in plain Python containers (builtins.dict/list/object).
# Store literals become Ren'Py "revertable" types, which would be tracked by
# rollback and could end up in save files.
################################################################################

init -999 python in icmod:
    import builtins as _bi
    import os as _os
    import time as _time

    # The mod's version. tools/build_mod.py reads it from here, the updater
    # compares it with the latest GitHub release. buildMod.bat and
    # UploadNewRelease.bat raise it automatically (2.0.0 -> 2.0.1); set it by
    # hand only for a bigger step (e.g. 2.1.0).
    VERSION = "2.0.0"

    def _find_root():
        """
        The folder the mod lives in, relative to game/ (normally "Eternum-IC").
        Derived from this file's own path, so the folder can be renamed.
        """
        try:
            fn = renpy.get_filename_line()[0].replace("\\", "/")
            marker = "/core/bootstrap.rpy"
            if fn.endswith(marker):
                root = fn[:-len(marker)]
                if root.startswith("game/"):
                    root = root[len("game/"):]
                return root
        except Exception:
            pass
        return "Eternum-IC"

    ROOT = _find_root()

    def path(*parts):
        """Path of a mod file relative to game/, usable for images and fonts."""
        return "/".join((ROOT,) + parts)

    def abspath(*parts):
        """Absolute filesystem path of a mod file."""
        return _os.path.join(renpy.config.gamedir, ROOT, *parts)

    # A git checkout of the mod is a developer install: the developer tools
    # (dev/, not part of the release zip) are available and the updater stays
    # off, so it can never overwrite work in progress.
    IS_DEV = _os.path.exists(abspath(".git"))
    # Set by dev/devtools.rpy when the developer tools are installed.
    HAS_DEV_TOOLS = False

    # ---------------------------------------------------------------- logging

    _LOG_FILE = _os.path.join(renpy.config.logdir or renpy.config.basedir, "icmod_log.txt")
    _log_started = [False]

    def log(msg, *args):
        """Appends a line to icmod_log.txt next to Ren'Py's log.txt."""
        if args:
            msg = msg % args
        try:
            mode = "a" if _log_started[0] else "w"
            _log_started[0] = True
            with _bi.open(_LOG_FILE, mode, encoding="utf-8") as f:
                f.write("%s  %s\n" % (_time.strftime("%H:%M:%S"), msg))
        except Exception:
            pass

    class Timer(_bi.object):
        """with Timer("what"): ...   -> logs how long the block took."""
        def __init__(self, what):
            self.what = what
        def __enter__(self):
            self.t0 = _time.perf_counter()
            return self
        def __exit__(self, *exc):
            self.ms = (_time.perf_counter() - self.t0) * 1000.0
            log("%s: %.1f ms", self.what, self.ms)
            return False

    log("Eternum-IC %s, root=%r, Ren'Py %s", VERSION, ROOT, renpy.version_only)
