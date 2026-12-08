################################################################################
# Eternum-IC  ·  core/modes.rpy
#
# THE one place that defines what each mode does. Everything else (patcher,
# opt-in menu, settings screen, chat names, info screens) reads this table.
#
# A mode is made of map groups. A group is a folder in maps/ whose files all
# use `icmod map <group>:` / `icmod labels <group>:`. When a mode uses several
# groups, later groups win where they define the same original line.
################################################################################

init -990 python in icmod:

    MC_SPEAKERS = _bi.frozenset(("mc", "mct", "mcd", "mcsc"))
    FAMILY = ("annie", "nancy", "dalia", "penelope")

    class Mode(_bi.object):
        def __init__(self, key, title, choice, groups=(), nancy_is_mom=False,
                        annie_dad=None, family=()):
            self.key = key
            # Short name, used on buttons.
            self.title = title
            # Long text, used in the opt-in menu.
            self.choice = choice
            # Map groups (maps/<group>/), in priority order (later wins).
            self.groups = _bi.tuple(groups)
            # MC lines say "Mom" instead of "Nancy".
            self.nancy_is_mom = nancy_is_mom
            # Display name of Annie's father (the `adad` character), or None.
            self.annie_dad = annie_dad
            # Characters who carry the MC's last name.
            self.family = _bi.frozenset(family)

    MODES = _bi.dict()
    MODE_ORDER = []

    def _mode(*args, **kwargs):
        m = Mode(*args, **kwargs)
        MODES[m.key] = m
        MODE_ORDER.append(m.key)

    _mode("incest", "Full Incest",
            "Full Incest (Nancy as Mom and Annie as sister)",
            groups=("mom", "sister_full"), nancy_is_mom=True,
            annie_dad="Grandpa", family=FAMILY)

    _mode("mom", "Nancy as Mom",
            "I only want Nancy as Mom",
            groups=("mom",), nancy_is_mom=True,
            family=("nancy", "dalia", "penelope"))

    _mode("sister", "Annie as Sister",
            "I only want Annie as sister",
            groups=("sister",),
            annie_dad="Grandpa", family=("annie",))

    _mode("half", "Mom + Half-Sister",
            "Nancy as Mom and Annie as half-sister",
            groups=("mom", "half_sister"), nancy_is_mom=True,
            # Annie shares the MC's father and his last name; Nancy and her
            # daughters keep "Carter".
            annie_dad="Annie's Uncle", family=("annie",))

    _mode("aunt", "Aunt + Stepsister",
            "Nancy as aunt and Annie as stepsister",
            groups=("aunt",))

    _mode("off", "Disabled", "Disabled")

    def get_mode(key):
        """The Mode for `key`; unknown keys and None mean "off"."""
        return MODES.get(key) or MODES["off"]
