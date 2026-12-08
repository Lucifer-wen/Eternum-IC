################################################################################
# Eternum-IC  ·  compat/mods.rpy
#
# Detects the two big companion mods. The mod's own scenes (labels/) are
# written for all variants and use their text tags; when a mod is missing the
# patcher strips its tags from every line once, and the dummies below keep
# any line it can't see (e.g. renpy.say from Python) from crashing.
################################################################################

init -970 python in icmod:

    def _loadable(p):
        try:
            return _bi.bool(renpy.loadable(p))
        except Exception:
            return False

    HAS_MULTIMOD = _loadable("mod_additions/mod_options.rpy")
    HAS_BONUSMOD = _loadable("achievements/achievements.rpy")

    log("Multi-Mod: %s, Bonus Mod: %s", HAS_MULTIMOD, HAS_BONUSMOD)

    def _define_dummies():
        s = renpy.store
        if not HAS_MULTIMOD:
            for tag in MM_TAGS:
                if not _bi.hasattr(s, tag):
                    _bi.setattr(s, tag, "")
        if not HAS_BONUSMOD:
            for tag in BONUS_TAGS:
                if not _bi.hasattr(s, tag):
                    _bi.setattr(s, tag, "000000" if tag.endswith("_chat") else "CCCCCC")

    _define_dummies()

    def strip_missing_mod_tags(s):
        """Removes the tags of companion mods that are not installed."""
        if not HAS_MULTIMOD and "[" in s:
            s = MM_RE.sub("", s).strip()
        if not HAS_BONUSMOD and "{color=[" in s:
            s = BONUS_RE.sub("", s).strip()
        return s
