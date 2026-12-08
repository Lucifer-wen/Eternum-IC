################################################################################
# Eternum-IC  ·  compat/translation.rpy
#
# The mod no longer needs a dialogue filter: lines are replaced in the AST.
# This small say/menu filter only exists for translations and other filters:
#
#   * With a language active, look the line up right away. Multi-Mod numbers
#     menu choices ("1. ...") and may resolve [mc] before Ren'Py's own late
#     lookup, which then finds no key. A few fallbacks cover Multi-Mod's point
#     annotations, see below.
#   * Chain a filter installed before us (e.g. Translator3000), but not while
#     Ren'Py predicts upcoming lines - Translator3000 may do web requests.
#
# Without a language and without a previous filter, this costs one attribute
# check per line.
################################################################################

init 991 python in icmod:
    import re as _tre

    _prev = renpy.config.say_menu_text_filter
    if _bi.getattr(_prev, "icmod", False):          # script reload
        _prev = _bi.getattr(_prev, "icmod_prev", None)

    _POINTS_MOM_RE = _tre.compile(r"(\(\s*)Mom(?=\s*[+-]\s*\d+\s*\))")
    _POINTS_NANCY_RE = _tre.compile(r"(\(\s*)Nancy(?=\s*[+-]\s*\d+\s*\))")
    _POINTS_SUFFIX_RE = _tre.compile(
        r"^(.*?)(\s*(?:\[[^\]\r\n]+\])+\([^()\r\n]*[+-]\s*\d+[^()\r\n]*\))(\s*)$", _tre.S)
    _NUMBERED_RE = _tre.compile(r"^(\s*\d+\.\s+)(.*)$", _tre.S)

    def _translate(text):
        tr = renpy.translation.translate_string
        rv = tr(text)
        if rv != text:
            return rv

        # "(Mom +1)": the mod renamed Nancy inside Multi-Mod's annotation, so
        # its complete key misses. Look up the original, rename afterwards.
        alias = _POINTS_MOM_RE.sub(r"\1Nancy", text)
        if alias != text:
            t = tr(alias)
            if t != alias:
                return _POINTS_NANCY_RE.sub(r"\1Mom", t)

        # Annotated choices that only have an unadorned translation:
        # translate the core, re-attach the annotation unchanged.
        m = _POINTS_SUFFIX_RE.match(text)
        if m:
            core, suffix = m.group(1), m.group(2) + m.group(3)
            t = tr(core)
            if t == core:
                n = _NUMBERED_RE.match(core)
                if n:
                    body = tr(n.group(2))
                    if body != n.group(2):
                        t = n.group(1) + body
            if t != core:
                return t + suffix

        # "1. Choice": translate the body, keep the number.
        n = _NUMBERED_RE.match(text)
        if n:
            body = tr(n.group(2))
            if body != n.group(2):
                return n.group(1) + body
        return text

    def say_menu_filter(text):
        if renpy.game.preferences.language is not None:
            try:
                text = _translate(text)
            except Exception:
                pass
        if _prev is not None and not renpy.predicting():
            try:
                text = _prev(text)
            except Exception:
                pass
        return text

    say_menu_filter.icmod = True
    say_menu_filter.icmod_prev = _prev
    renpy.config.say_menu_text_filter = say_menu_filter
