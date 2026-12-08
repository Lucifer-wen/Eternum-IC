################################################################################
# Eternum-IC  ·  dev/devtools.rpy
#
# Helpers for writing maps (developer installs only - dev/ is not part of the
# release zip), switched on in the IC-Mod settings screen:
#   badge      "IC-Mod" in the top right when the current line was changed
#   location   file:line of the current line, ready for `at script5:1234`
#   skip stop  skipping (Ctrl/Tab) halts at every changed line
#   F10        reloads the scripts without restarting the game
#   rewrite    F8 / "Rewrite" button edits the current line (dev/rewrite.rpy)
################################################################################

init -900 python in icmod:

    HAS_DEV_TOOLS = True

    def current_node():
        try:
            return renpy.game.script.namemap.get(renpy.game.context().current)
        except Exception:
            return None

    def current_changed():
        plan = RT.plan
        if plan is None:
            return False
        try:
            return renpy.game.context().current in plan.changed
        except Exception:
            return False

    def current_location():
        n = current_node()
        if n is None or not n.filename:
            return None
        fn = n.filename.replace("\\", "/")
        return "%s:%d" % (_os.path.splitext(_os.path.basename(fn))[0], n.linenumber)

    def _skip_stop():
        if (renpy.store.persistent.icmod_dev_skip_stop
                and renpy.config.skipping and current_changed()):
            renpy.config.skipping = None

    def can_rewrite():
        return (renpy.store.persistent.icmod_dev_rewrite
                and not renpy.store.main_menu
                and RW.ctx is None
                and _bi.isinstance(current_node(), _Say))

    def reload_scripts():
        renpy.notify("Reloading scripts...")
        renpy.reload_script()

    _skip_stop.icmod = True
    renpy.config.interact_callbacks[:] = [
        cb for cb in renpy.config.interact_callbacks if not _bi.getattr(cb, "icmod", False)]
    renpy.config.interact_callbacks.append(_skip_stop)

screen icmod_dev_overlay():
    zorder 200
    if persistent.icmod_reload_key:
        key "K_F10" action Function(icmod.reload_scripts)

    $ _icmod_rw = icmod.can_rewrite()
    if _icmod_rw:
        key "K_F8" action Function(icmod.rewrite_open)

    if persistent.icmod_dev_badge or persistent.icmod_dev_location or _icmod_rw:
        vbox:
            xalign 1.0
            yalign 0.0
            xoffset -12
            yoffset 12
            spacing 6
            if persistent.icmod_dev_badge and icmod.current_changed():
                frame:
                    xalign 1.0
                    padding (10, 6, 10, 6)
                    background Solid("#0d1b2ae0")
                    text "IC-Mod" size 16 color "#00d4ff" bold True
            if persistent.icmod_dev_location:
                $ _icmod_loc = icmod.current_location()
                if _icmod_loc:
                    frame:
                        xalign 1.0
                        padding (10, 6, 10, 6)
                        background Solid("#2a0d1be0")
                        text _icmod_loc size 14 color "#ffaa44" bold True
            if _icmod_rw:
                textbutton _("Rewrite (F8)"):
                    xalign 1.0
                    padding (10, 6, 10, 6)
                    background Solid("#00cc99d0")
                    hover_background Solid("#02ffbf")
                    text_size 16
                    text_bold True
                    text_color "#000000"
                    action Function(icmod.rewrite_open)

init python:
    if "icmod_dev_overlay" not in config.overlay_screens:
        config.overlay_screens.append("icmod_dev_overlay")
