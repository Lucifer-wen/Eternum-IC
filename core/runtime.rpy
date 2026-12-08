################################################################################
# Eternum-IC  ·  core/runtime.rpy
#
# Keeps the AST in step with the saved mode:
#   * set_mode()            - user picks a mode (opt-in menu, settings screen)
#   * after load            - the loaded save may use another mode
#   * every statement       - rollback or "return to main menu" may have
#                             changed the mode; one comparison, nothing else
# and asks for a mode when a new game starts.
################################################################################

# The mode of the current playthrough (saved). None = not chosen yet.
default icmod.mode = None
# Last mode the player picked; used for gallery replays.
default persistent.icmod_last_mode = None

init -950 python in icmod:

    RT.prompting = False
    RT.prompt_pending = False
    # True once a game was started or loaded this session (not just the
    # splashscreen / main menu). The updater uses it to decide how to reload.
    RT.game_started = False

    def effective_mode():
        m = mode
        if m is None and renpy.store._in_replay:
            m = renpy.store.persistent.icmod_last_mode
        return m or "off"

    def set_mode(key):
        global mode
        if key not in MODES:
            raise ValueError("unknown Eternum-IC mode %r" % (key,))
        mode = key
        renpy.store.persistent.icmod_last_mode = key
        apply_plan(key)
        try:
            renpy.restart_interaction()
        except Exception:
            pass

    def _on_statement(_name):
        # Ren'Py also reports statements of the init phase (incl. contexts
        # it opens then); `mode` is a `default` and doesn't exist yet.
        try:
            m = mode
        except NameError:
            return
        if RT.applied != (m or "off"):
            key = effective_mode()
            if RT.applied != key:
                apply_plan(key)
        if RT.prompt_pending and mode is None and not RT.prompting:
            RT.prompt_pending = False
            ask_mode()

    def _convert_legacy_save():
        """
        Saves of mod 1.x keep the mode in `im_incest_mode`. Take it over only
        if it is unambiguous; otherwise say so and let the player choose.
        """
        global mode
        legacy = renpy.store.__dict__.get("im_incest_mode")
        if legacy is None:
            return
        if _bi.isinstance(legacy, _bi.str) and legacy in MODES:
            mode = legacy
            log("old save: mode %r taken over", legacy)
            renpy.notify("IC-Mod: mode taken over from an old save (%s)" % MODES[legacy].title)
        else:
            log("old save: mode %r could not be converted", legacy)
            renpy.notify("IC-Mod: the mode of this old save could not be converted - please choose one")

    def _after_load():
        RT.game_started = True
        if mode is None:
            _convert_legacy_save()
        apply_plan(effective_mode())
        RT.prompt_pending = mode is None

    def ask_mode():
        """Shows the opt-in menu (in its own context, from anywhere)."""
        if RT.prompting:
            return
        RT.prompting = True
        try:
            renpy.call_in_new_context("icmod_optin")
        finally:
            RT.prompting = False

    def _install_callbacks():
        # Tagged so a script reload (Shift+R) replaces instead of duplicating.
        _on_statement.icmod = True
        _after_load.icmod = True
        for lst, fn in ((renpy.config.statement_callbacks, _on_statement),
                        (renpy.config.after_load_callbacks, _after_load)):
            lst[:] = [cb for cb in lst if not _bi.getattr(cb, "icmod", False)]
            lst.append(fn)

    _install_callbacks()

init 999 python in icmod:

    def _hook_start():
        """Runs the opt-in menu right at the start of a new game."""
        namemap = renpy.game.script.namemap
        start = namemap.get("start")
        if start is None:
            log("label start not found - opt-in menu only via settings")
            return
        call = renpy.ast.Call((start.filename, start.linenumber), "icmod_optin", False, None)
        call.name = ("icmod", "start-optin")
        call.next = start.next
        namemap[call.name] = call
        start.next = call

    _hook_start()
