################################################################################
# Eternum-IC  ·  core/syntax.rpy
#
# Defines the two statements the map files are written in.
#
# ── icmod map <group>: ──────────────────────────────────────────────────────
#
#   icmod map mom:
#
#       "Original line":                         # replaced everywhere
#           "New line"
#
#       "Same line, several places":             # one variant per place
#           "Version A" after "Line right before it"
#           "Version B" at script:1234
#           "Version C" at script:867 or script:987
#
#       "Line with a follow-up":                 # colon -> follow-up block
#           "New line" after "Previous line":
#               show train 6 with dis
#               a "Any Ren'Py statement works here."
#
#   The first variant whose conditions fit wins. A variant without `at` /
#   `after` fits everywhere, so put it last.
#
#   at FILE:LINE  -> only the line at that place (FILE = script name without
#                    .rpy, e.g. script5). `at 867` checks the line number only.
#   after "TEXT"  -> only where the dialogue line right before it (in the same
#                    file, other statements in between don't count) is TEXT.
#                    Same in the base game, Bonus Mod and Multi-Mod, and it
#                    survives game updates. Write TEXT as in the ORIGINAL game.
#   Several places: `at A or B`, `after "x" or "y"`. Both together: both must fit.
#
#   The follow-up runs after the player clicks through the line, then the game
#   continues where it was. It is real Ren'Py script: rollback, saving and
#   translation work as everywhere else.
#
# ── icmod labels <group>: ───────────────────────────────────────────────────
#
#   icmod labels mom:
#       potionslabel -> potionslabel_mod
#
#   Whenever the game reaches `potionslabel` (jump, call or falling into it),
#   `potionslabel_mod` runs instead.
################################################################################

python early in icmod:
    import builtins as _bi

    # Filled while the init phase runs; read by core/patcher.rpy.
    #   MAP_ENTRIES[group]  -> list of Entry in file order
    #   LABEL_ENTRIES[group]-> list of (source, target, (file, line))
    MAP_ENTRIES = _bi.dict()
    LABEL_ENTRIES = _bi.dict()
    # Every follow-up block, so the patcher can wire them up and exclude
    # their lines from replacement.
    FOLLOW_UPS = _bi.list()

    _SPEC_RE = r"[A-Za-z_][\w\-]*:\d+|\d+"

    def _parse_at(l):
        specs = []
        while True:
            spec = l.match(_SPEC_RE)
            if spec is None:
                l.error("expected a place like script5:1234 or 1234 after `at`")
            if ":" in spec:
                f, n = spec.rsplit(":", 1)
                specs.append((f, _bi.int(n)))
            else:
                specs.append((None, _bi.int(spec)))
            if not l.keyword("or"):
                return _bi.tuple(specs)

    def _parse_after(l):
        texts = []
        while True:
            texts.append(l.require(l.string, "a quoted line after `after`"))
            if not l.keyword("or"):
                return _bi.tuple(texts)

    def _parse_variant(l):
        loc = l.get_location()
        new = l.require(l.string, "the new text in quotes")
        at = ()
        after = ()
        while True:
            if l.keyword("at"):
                at = at + _parse_at(l)
            elif l.keyword("after"):
                after = after + _parse_after(l)
            else:
                break
        follow_up = None
        if l.match(":"):
            l.expect_eol()
            l.expect_block("follow-up")
            follow_up = l.subblock_lexer().renpy_block()
        else:
            l.expect_eol()
            l.expect_noblock("replacement (add a colon for a follow-up block)")
        return (new, at, after, follow_up, loc)

    def parse_map(l):
        group = l.require(l.name, "a map group name")
        l.require(":")
        l.expect_eol()

        entries = []
        bl = l.subblock_lexer()
        while bl.advance():
            loc = bl.get_location()
            old = bl.require(bl.string, "the original line in quotes")
            bl.require(":")
            bl.expect_eol()
            bl.expect_block("map entry")
            variants = []
            vl = bl.subblock_lexer()
            while vl.advance():
                variants.append(_parse_variant(vl))
            entries.append((old, _bi.tuple(variants), loc))
        return (group, entries)

    def execute_map(parsed):
        group, entries = parsed
        target = MAP_ENTRIES.setdefault(group, [])
        target.extend(entries)
        for _old, variants, _loc in entries:
            for v in variants:
                if v[3] is not None:
                    FOLLOW_UPS.append(v[3])

    def parse_labels(l):
        group = l.require(l.name, "a map group name")
        l.require(":")
        l.expect_eol()
        pairs = []
        bl = l.subblock_lexer()
        while bl.advance():
            loc = bl.get_location()
            src = bl.require(r"[\w.]+", "a label name")
            bl.require("->")
            dst = bl.require(r"[\w.]+", "a label name")
            bl.expect_eol()
            pairs.append((src, dst, loc))
        return (group, pairs)

    def execute_labels(parsed):
        group, pairs = parsed
        LABEL_ENTRIES.setdefault(group, []).extend(pairs)

    renpy.register_statement(
        "icmod map",
        parse=parse_map,
        execute_init=execute_map,
        init=True,
        init_priority=-500,
        block=True,
    )

    renpy.register_statement(
        "icmod labels",
        parse=parse_labels,
        execute_init=execute_labels,
        init=True,
        init_priority=-500,
        block=True,
    )
