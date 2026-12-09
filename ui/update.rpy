################################################################################
# Eternum-IC  ·  ui/update.rpy
#
# The screens of the updater (core/updater.rpy): an invisible watcher that
# starts the check and reacts when it is done, and the "Ask me" prompt.
################################################################################

style icmod_update_text is gui_text:
    font gui.interface_text_font
    size 30
    color "#f1f1f1"

style icmod_update_small is icmod_update_text:
    size 22
    color "#8c8c8c"

style icmod_update_button is gui_button
style icmod_update_button_text is gui_button_text:
    font gui.interface_text_font
    size 32

screen icmod_update_watch():
    # Nothing visible. The timer only exists while the player opted in and
    # something is pending, so it costs nothing otherwise.
    if icmod.update_poll_needed():
        timer 1.0 repeat True action Function(icmod.update_poll, _update_screens=False)
    # Update test of developer installs (core/updater.rpy): refreshes the
    # settings page while it runs and announces the result.
    if icmod.UPT.busy or icmod.UPT.unseen:
        timer 0.5 repeat True action Function(icmod.update_test_poll)

screen icmod_update_offer():
    modal True
    zorder 260

    $ new_version = (icmod.UP.info or {}).get("version", "?")

    frame:
        xalign 0.5
        ypos 60
        xsize 1100
        padding (40, 26, 40, 26)
        background Frame(Solid("#050505f2"), 0, 0)

        vbox:
            spacing 12
            label _("IC-MOD UPDATE")
            text _("Version [new_version] is available - you have [icmod.VERSION].") style "icmod_update_text"

            if icmod.UP.state in ("downloading", "installed", "reloading"):
                text icmod.UP.message style "icmod_update_small" color "#00cc99"
            elif icmod.UP.state == "error":
                text icmod.UP.message style "icmod_update_small" color "#ff6060"
                textbutton _("Close") style "icmod_update_button" xalign 1.0 action Hide("icmod_update_offer")
            else:
                text _("The game reloads after the update and continues where you are.") style "icmod_update_small"
                hbox:
                    xalign 1.0
                    spacing 40
                    textbutton _("Skip this version") style "icmod_update_button" action Function(icmod.update_skip)
                    textbutton _("Later") style "icmod_update_button" action Hide("icmod_update_offer")
                    textbutton _("Update now") style "icmod_update_button" action Function(icmod.update_install)

init python:
    if "icmod_update_watch" not in config.always_shown_screens:
        config.always_shown_screens.append("icmod_update_watch")
