################################################################################
# Eternum-IC  ·  core/text.rpy
#
# Text normalisation used to match map entries against the game's lines.
# A line matches an entry if they are equal in any of these forms:
#   exact      -> as written
#   norm       -> curly quotes/dashes/ellipsis/nbsp folded, whitespace collapsed
#   no_tags    -> norm without {text tags}
#   no_mm      -> norm without Multi-Mod point annotations like [gr](Nancy +1)
#
# tools/map_check.py mirrors these rules - keep both in sync.
################################################################################

init -980 python in icmod:
    import re as _re

    _EQUIV = _bi.dict((_bi.ord(k), v) for k, v in (
        ("\u2018", "'"), ("\u2019", "'"), ("\u201a", "'"),
        ("\u201c", '"'), ("\u201d", '"'), ("\u201e", '"'),
        ("\u2013", "-"), ("\u2014", "-"), ("\u2212", "-"),
        ("\u00a0", " "), ("\u2026", "..."),
    ))
    _WS_RE = _re.compile(r"\s+")
    _TAG_RE = _re.compile(r"\{/?[^{}]+\}")

    # Multi-Mod text variables and their optional "(Name +1)" annotation.
    MM_TAGS = ("gr", "mm", "red", "blue", "green", "pink", "mt",
                "nova_pts", "nancy_pts", "dalia_pts", "annie_pts", "alex_pts",
                "penelope_pts", "luna_pts", "calypso_pts")
    _MM_ONE = (r"\[(?:%s)\](?:(?:\{[^{}]+\})?\([^()]+\)(?:\{/[^{}]+\})?)?"
                % "|".join(MM_TAGS))
    MM_RE = _re.compile(_MM_ONE)
    # Annotation block at the end of a line (kept when the line is replaced).
    MM_SUFFIX_RE = _re.compile(r"(?:\s*%s)+\s*$" % _MM_ONE)

    # Bonus Mod walkthrough colours, e.g. {color=[walk_points]}.
    BONUS_TAGS = ("walk_points", "walk_path", "walk_points_chat", "walk_path_chat",
                    "computer_color", "birthday_color", "reception_color",
                    "read_this_color", "leave_color", "stand_up_color",
                    "right_elevator_color", "left_elevator_color")
    BONUS_RE = _re.compile(r"\{color=\[(?:%s)\]\}" % "|".join(BONUS_TAGS))
    # Colour prefix at the start of a line (kept when the line is replaced).
    BONUS_PREFIX_RE = _re.compile(r"^(?:\{color=\[\w+\]\})+")

    def norm(s):
        return _WS_RE.sub(" ", s.translate(_EQUIV)).strip()

    def strip_tags(s):
        return _TAG_RE.sub("", s)

    def strip_mm(s):
        return MM_RE.sub("", s)

    _forms_cache = _bi.dict()

    def forms(s):
        """The four match forms of `s` (cached; game lines repeat a lot)."""
        rv = _forms_cache.get(s)
        if rv is None:
            n = norm(s)
            if "{" in s or "[" in s:
                rv = (s, n, norm(strip_tags(s)), norm(strip_mm(s)))
            else:
                # No tags, no Multi-Mod annotation: all stripped forms equal n.
                rv = (s, n, n, n)
            _forms_cache[s] = rv
        return rv

    def context_norm(s):
        """Form used to compare `after "..."` context lines."""
        return norm(strip_tags(BONUS_RE.sub("", strip_mm(s))))

    _NANCY_POSS_RE = _re.compile(r"\bNancy['\u2019]s\b")
    _NANCY_RE = _re.compile(r"\bNancy\b")

    # MC lines where "Nancy" must stay a name even when she is Mom.
    NANCY_KEEP = _bi.frozenset(norm(s) for s in (
        "No, I came with Nancy, my mother.",
        "(Our mother, Nancy, used to look after us and our sisters in Kredon. Since our father was always working, I can recall more memories with her than with him.)",
    ))

    def nancy_to_mom(s):
        if "Nancy" not in s or norm(s) in NANCY_KEEP:
            return s
        return _NANCY_RE.sub("Mom", _NANCY_POSS_RE.sub("Mom's", s))
