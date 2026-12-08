################################################################################
# Eternum-IC  ·  dev/mapcheck.rpy   (developer tool, not needed to play)
#
#     lib/py3-windows-x86_64/python.exe Eternum.py . icmodcheck
#         [--game "D:/.../Eternum-0.9.5 Bonus Mod"] [--game "D:/.../Eternum-0.9.5 Multimod"]
#
# Checks every map against the game, using the mod's own matching code (so it
# can't disagree with what the game does). `--game` adds the scripts of other
# installs (Bonus Mod, Multi-Mod, ...): they are only read and parsed, nothing
# there is changed, and the mod doesn't have to be installed there.
#
#   duplicate     the same original line twice in one group - the later wins
#   dead          the original line exists in none of the games
#   never fits    a variant whose `at` / `after` matches none of the places
#                 where the line occurs, in any of the games
#   label         a label redirect whose source or target doesn't exist
#
# Report: icmod_mapcheck.txt next to log.txt. Exit code 1 if anything was found.
################################################################################

init 999 python in icmod:

    _MC_SKIP_DIRS = _bi.frozenset(("tl", "cache", "saves", "renpy", ".git", ".vscode"))

    def _mc_parse_install(base):
        """Dialogue lines of another install, parsed from its .rpy files."""
        import io
        game = _os.path.join(base, "game")
        if not _os.path.isdir(game):
            raise Exception("%s has no game/ folder" % base)
        nodes = []
        errors = 0
        for dirpath, dirnames, filenames in _os.walk(game):
            # Skip translations and any copy of this mod (old or new).
            dirnames[:] = [d for d in dirnames if d not in _MC_SKIP_DIRS
                            and not _os.path.exists(_os.path.join(dirpath, d, "IncestMod.rpy"))
                            and not _os.path.exists(_os.path.join(dirpath, d, "core", "syntax.rpy"))]
            for fn in filenames:
                if not fn.endswith(".rpy"):
                    continue
                path = _os.path.join(dirpath, fn).replace("\\", "/")
                with io.open(path, encoding="utf-8-sig") as f:
                    data = f.read()
                del renpy.parser.parse_errors[:]
                stmts = renpy.parser.parse(path, data)
                errors += _bi.len(renpy.parser.parse_errors)
                del renpy.parser.parse_errors[:]
                if stmts:
                    collected = []
                    for s in stmts:
                        s.get_children(collected.append)
                    nodes.extend(collected)
        return collect_lines(nodes), errors

    def _mc_places(lines, msgs=()):
        where = (_bi.dict(), _bi.dict(), _bi.dict(), _bi.dict())
        for kind, node, i, text, short, line, prev, is_mc in lines:
            for k, f in _bi.enumerate(forms(text)):
                where[k].setdefault(f, []).append((short, line, prev))
        for msg, text, is_mc in msgs:
            for k, f in _bi.enumerate(forms(text)):
                where[k].setdefault(f, []).append((None, None, None))
        return where

    def _mc_check():
        ap = renpy.arguments.ArgumentParser(description="Eternum-IC map check")
        ap.add_argument("--game", action="append", default=[],
                        help="another Eternum install to check against (read only)")
        args = ap.parse_args()

        scan = _scan()
        sources = [("this game", _mc_places(scan.lines, scan.msgs))]
        notes = []
        for base in args.game:
            name = _os.path.basename(_os.path.normpath(base))
            lines, errors = _mc_parse_install(base)
            sources.append((name, _mc_places(lines)))
            notes.append("%s: %d lines%s" % (name, _bi.len(lines),
                            (", %d parse errors (lines skipped)" % errors) if errors else ""))

        judge = _Index(())
        out = []
        found = 0

        def report(kind, group, loc, msg):
            out.append("%-11s %-12s %s:%s  %s" % (kind, group, loc[0], loc[1], msg))

        for group in _bi.sorted(MAP_ENTRIES):
            seen = _bi.dict()
            for old, variants, loc in MAP_ENTRIES[group]:
                if old in seen:
                    report("duplicate", group, loc, "%r (first at line %s)" % (old[:70], seen[old][1]))
                    found += 1
                seen[old] = loc

                places = []          # (source, short, line, prev)
                for sname, where in sources:
                    got = _bi.set()
                    for k, f in _bi.enumerate(forms(old)):
                        got.update(where[k].get(f, ()))
                    places.extend((sname,) + p for p in got)
                if not places:
                    report("dead", group, loc, repr(old[:90]))
                    found += 1
                    continue
                for v in variants:
                    if not (v[1] or v[2]):
                        continue
                    if not _bi.any(judge._fits(v, s, l, p) for _src, s, l, p in places):
                        conds = []
                        if v[1]:
                            conds.append("at " + " or ".join("%s:%s" % (f or "*", n) for f, n in v[1]))
                        if v[2]:
                            conds.append("after %r" % (v[2][0][:40],))
                        here = _bi.sorted("%s %s:%s" % (src, s, l) for src, s, l, p in places if s)[:8]
                        report("never fits", group, v[4], "%s - line is at %s" % (" ".join(conds), "; ".join(here)))
                        found += 1

        namemap = renpy.game.script.namemap
        for group in _bi.sorted(LABEL_ENTRIES):
            for src, dst, loc in LABEL_ENTRIES[group]:
                for name in (src, dst):
                    if name not in namemap:
                        report("label", group, loc, "label %r does not exist" % name)
                        found += 1

        head = ["Eternum-IC %s map check" % VERSION,
                "games: this game (Multi-Mod: %s, Bonus Mod: %s)%s" % (
                    HAS_MULTIMOD, HAS_BONUSMOD, "".join("; " + n for n in notes)),
                "%d entries in %d groups, %d problems" % (
                    _bi.sum(_bi.len(e) for e in MAP_ENTRIES.values()), _bi.len(MAP_ENTRIES), found),
                ""]
        path = _os.path.join(renpy.config.logdir or renpy.config.basedir, "icmod_mapcheck.txt")
        with _bi.open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(head + out) + "\n")
        try:
            print(head[1])
            print(head[2])
            print("report: " + path)
        except Exception:
            pass
        if found:
            renpy.exports.quit(status=1)
        return False

    renpy.arguments.register_command("icmodcheck", _mc_check)
