################################################################################
# Eternum-IC  ·  ui/settings.rpy
#
# The mod's own settings page. The game's Preferences screen is NOT copied:
# an "IC-MOD" button is laid over it (config.always_shown_screens), so game
# updates to Preferences keep working. The page itself reuses the game's
# look - background, panels, radio/check buttons and the RETURN button -
# through the game's own images and styles.
#
#   left panel    mode; developer tools (developer installs only)
#   right panel   updates (opt-in, see core/updater.rpy)
################################################################################

default persistent.icmod_dev_badge = False
default persistent.icmod_dev_location = False
default persistent.icmod_dev_skip_stop = False
default persistent.icmod_dev_rewrite = False
default persistent.icmod_reload_key = True

# Small grey text under an option, aligned with the option's text (the
# radio/check buttons have a 48px left border for their box).
style icmod_note is gui_text:
    font gui.interface_text_font
    size 22
    color "#8c8c8c"
    xpos 48

style icmod_version is gui_text:
    font gui.interface_text_font
    size 26
    color "#8c8c8c"

style icmod_link_button is gui_button
style icmod_link_button_text is gui_button_text:
    font gui.interface_text_font
    size 26
    idle_color "#8c8c8c"
    hover_color gui.hover_color

style icmod_prefs_button is gui_button
style icmod_prefs_button_text is gui_button_text:
    font gui.interface_text_font
    size 44
    idle_color "#f1f1f1"
    hover_color gui.hover_color
    outlines [(2, "#000000a0", 0, 0)]

screen icmod_prefs_button():
    # Visible only while the game's Preferences screen is open, top right
    # above the panels (on the line the page title stands on).
    zorder 150
    if renpy.get_screen("preferences") and not renpy.get_screen("icmod_settings"):
        textbutton "IC-MOD":
            style "icmod_prefs_button"
            xanchor 1.0
            xpos 1820
            ypos 80
            action Show("icmod_settings")

screen icmod_settings():
    modal True
    zorder 200
    key "game_menu" action Hide("icmod_settings")

    add "gui/msp5/pref_bg.png"
    label _("{color=#f1f1f1}{size=100}IC-MOD") xpos 110 ypos 25
    # Feedback / bug report (GitHub issue forms in the browser, ui/report.rpy)
    # and the version, in one line above the panels (their frame is at y=179).
    hbox:
        xanchor 1.0
        xpos 1820
        ypos 105
        spacing 36
        textbutton _("Feedback"):
            style "icmod_link_button"
            yalign 0.5
            action Function(icmod.report_feedback)
        textbutton _("Report a bug"):
            style "icmod_link_button"
            yalign 0.5
            action Function(icmod.report_bug)
        text ("v[icmod.VERSION] (developer)" if icmod.IS_DEV else "v[icmod.VERSION]"):
            style "icmod_version"
            yalign 0.5

    # Left panel: mode, and the developer tools next to it.
    hbox:
        xpos 140
        ypos 219
        spacing 40

        vbox:
            style_prefix "radio"
            xsize 520
            label _("Mode")
            if main_menu:
                text _("The mode is chosen per playthrough. Start or load a game to change it.") style "icmod_note"
            else:
                for key in icmod.MODE_ORDER:
                    $ _icmod_m = icmod.MODES[key]
                    textbutton _icmod_m.title:
                        action Function(icmod.set_mode, key)
                        selected icmod.effective_mode() == key
                    if _icmod_m.choice != _icmod_m.title:
                        text _icmod_m.choice style "icmod_note"

        if icmod.HAS_DEV_TOOLS:
            vbox:
                style_prefix "check"
                xsize 480
                label _("Developer")
                textbutton _("Mark changed lines") action ToggleField(persistent, "icmod_dev_badge")
                textbutton _("Show file:line") action ToggleField(persistent, "icmod_dev_location")
                textbutton _("Stop skip at changes") action ToggleField(persistent, "icmod_dev_skip_stop")
                textbutton _("Active rewrite") action ToggleField(persistent, "icmod_dev_rewrite")
                text _("F8 edits the line on screen and writes it into the map files.") style "icmod_note"
                textbutton _("F10 reloads scripts") action ToggleField(persistent, "icmod_reload_key")

                null height 20
                label _("Jump to chapter")
                hbox:
                    spacing 14
                    box_wrap True
                    for _icmod_n, _icmod_label in icmod.chapters():
                        textbutton _icmod_n:
                            style "icmod_update_button"
                            action Function(icmod.jump_to_chapter, _icmod_label)
                text (_("Starts a new game at that chapter.") if main_menu else
                      _("Continues this game at the start of that chapter (your choices so far stay).")):
                    style "icmod_note"
                text _("Choices from chapters you skip keep their start values."):
                    style "icmod_note"

    # Right panel: updates. The panel's RETURN button starts at y=884, so the
    # content ends above it and scrolls if it gets longer (update test
    # messages in developer installs).
    viewport:
        xpos 1300
        ypos 219
        xsize 500
        ysize 645
        mousewheel True
        scrollbars "vertical"
        vscrollbar_unscrollable "hide"
        has vbox
        xsize 470
        spacing 4

        vbox:
            style_prefix "check"
            label _("Updates")
            # Shown in developer installs too, so the page looks the same -
            # there the updater itself never runs (see updates_allowed()).
            textbutton _("Check online"):
                action [ToggleField(persistent, "icmod_update_check"),
                        Function(icmod.update_check, True)]

        if persistent.icmod_update_check:
            vbox:
                style_prefix "radio"
                textbutton _("Ask me") action SetField(persistent, "icmod_update_mode", "ask")
                textbutton _("Auto update") action SetField(persistent, "icmod_update_mode", "auto")

        null height 10
        text icmod.update_status() style "icmod_note" xpos 0 xmaximum 470

        if persistent.icmod_update_check:
            # Plain buttons (no checkbox): these are actions, not settings.
            hbox:
                spacing 40
                style_prefix "icmod_update"
                textbutton _("Check now"):
                    action Function(icmod.update_check, True)
                    sensitive not icmod.UP.busy
                if icmod.UP.state == "available":
                    textbutton _("Update now") action Function(icmod.update_install)

        if not icmod.updates_allowed():
            # Developer installs: the real installer, run on a copy outside
            # game/ (core/updater.rpy, "update test").
            null height 16
            vbox:
                style_prefix "check"
                label _("Update test")
            text _("Installs an update into a copy in icmod_update_test/ next to the game folder; your files here stay as they are."):
                style "icmod_note"
                xpos 0
                xmaximum 470
            hbox:
                spacing 40
                style_prefix "icmod_update"
                textbutton _("Latest release"):
                    action Function(icmod.update_test, "release")
                    sensitive not icmod.UPT.busy
                textbutton _("Local build"):
                    action Function(icmod.update_test, "local")
                    sensitive not icmod.UPT.busy
            text _("Latest release: your working copy -> the release on GitHub.\nLocal build: latest release -> dist/ (run buildMod.bat first)."):
                style "icmod_note"
                xpos 0
                xmaximum 470
            if icmod.UPT.message:
                null height 8
                text icmod.UPT.message:
                    style "icmod_note"
                    xpos 0
                    xmaximum 470
                    substitute False
                    color ("#00cc99" if icmod.UPT.state == "passed" else
                           "#ff6060" if icmod.UPT.state == "failed" else "#8c8c8c")
            if icmod.UPT.report and not icmod.UPT.busy:
                hbox:
                    spacing 40
                    style_prefix "icmod_update"
                    textbutton _("Report") action Function(icmod.open_path, icmod.UPT.report)
                    textbutton _("Sandbox") action Function(icmod.open_path, icmod.update_test_dir())

    # Same RETURN button as the game's own menus.
    default return_h = None
    button:
        action Hide("icmod_settings")
        focus_mask True
        image "gui/msp5/return.png"
        image Transform("gui/msp5/return.png",
                matrixcolor=ColorizeMatrix("#f1f1f1", "#f1f1f1") * OpacityMatrix(0.5)):
            if return_h == 1:
                at transform:
                    easein_quint (0.5 * persistent.motion) alpha 1.0 blur 0
            elif return_h == 0:
                at transform:
                    easein_quint (0.5 * persistent.motion) alpha 0.0 blur 5
            else:
                at transform:
                    alpha 0.0
        hovered [ SetLocalVariable("return_h", 1) ]
        unhovered [ SetLocalVariable("return_h", 0) ]

init python:
    if "icmod_prefs_button" not in config.always_shown_screens:
        config.always_shown_screens.append("icmod_prefs_button")
