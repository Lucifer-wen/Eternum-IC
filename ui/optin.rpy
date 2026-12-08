################################################################################
# Eternum-IC  ·  ui/optin.rpy
#
# The "which mode?" question. Called right after `label start` begins (see
# core/runtime.rpy) and after loading a save that has no mode yet.
################################################################################

init -900 python in icmod:

    # Translated at display time through the string table (tl/).
    OPTIN_QUESTION = "Which Incest Mode would you like to use? (You can always toggle it in the Preferences menu.)"

    def choose_mode():
        items = [(OPTIN_QUESTION, None)]
        items += [(MODES[k].choice, k) for k in MODE_ORDER]
        key = None
        while key is None:
            key = renpy.display_menu(items)
        set_mode(key)

label icmod_optin:
    $ icmod.RT.game_started = True
    if icmod.mode is None:
        $ icmod.choose_mode()
    return
