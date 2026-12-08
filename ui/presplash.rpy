################################################################################
# Eternum-IC  ·  ui/presplash.rpy
#
# Ren'Py shows game/presplash_*.png before any script runs, so the mod can't
# swap it at runtime. Instead the IC images are copied over the game's once;
# the new presplash appears from the next launch on. Skipped when the files
# are already identical. Purely cosmetic: any error is ignored.
################################################################################

init python in icmod:
    import shutil as _shutil

    def _install_presplash():
        for part in ("background", "foreground"):
            src = abspath("assets", "presplash", "presplash_%s_IC.png" % part)
            dst = _os.path.join(renpy.config.gamedir, "presplash_%s.png" % part)
            try:
                if not _os.path.exists(src):
                    continue
                if _os.path.exists(dst):
                    a, b = _os.stat(src), _os.stat(dst)
                    if a.st_size == b.st_size and _bi.int(a.st_mtime) == _bi.int(b.st_mtime):
                        continue
                _shutil.copy2(src, dst)
                log("presplash_%s.png installed", part)
            except Exception as e:
                log("presplash_%s.png not installed: %r", part, e)

    _install_presplash()
