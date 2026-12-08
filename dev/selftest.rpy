################################################################################
# Eternum-IC  ·  dev/selftest.rpy   (developer tool, not needed to play)
#
#     lib/py3-windows-x86_64/python.exe Eternum.py . icmodtest [legacy.rpy]
#
# Runs without a window. For every mode it builds and applies the plan,
# checks the AST wiring, and - when the old IncestMod.rpy is given - compares
# every line with what the old engine produced from the old maps.
# Report: icmod_selftest.txt next to log.txt.
################################################################################

init 999 python in icmod:
    import re as _st_re
    import ast as _st_ast

    def _st_legacy_maps(path):
        """The old map dicts, read as plain Python literals."""
        src = _bi.open(path, encoding="utf-8-sig").read().splitlines()
        rv = _bi.dict()
        for name in ("mom_map", "annie_sister_map", "annie_only_sister_map",
                        "annie_half_sister_map", "annie_aunt_map"):
            start = next(i for i, l in _bi.enumerate(src) if _st_re.match(r"^    %s\s*=\s*\{\s*$" % name, l))
            end = next(j for j in _bi.range(start + 1, _bi.len(src)) if _st_re.match(r"^    \}\s*$", src[j]))
            rv[name] = _st_ast.literal_eval("{\n" + "\n".join(src[start + 1:end]) + "\n}")
        return rv

    _ST_OLD_MODES = _bi.dict(
        incest=("mom_map", "annie_sister_map"),
        mom=("mom_map",),
        sister=("annie_only_sister_map",),
        half=("mom_map", "annie_half_sister_map"),
        aunt=("annie_aunt_map",),
        off=(),
    )

    def _st_old_extract(value):
        if _bi.isinstance(value, _bi.str):
            return value, None, []
        items = _bi.list(value)
        text, spec, inj = items[0], None, []
        for it in items[1:]:
            if _bi.isinstance(it, _bi.bool):
                continue
            if _bi.isinstance(it, _bi.int) or _bi.isinstance(it, _bi.dict):
                if spec is None:
                    spec = it
            elif _bi.isinstance(it, _bi.str):
                if spec is None and ":" in it:
                    spec = it
                else:
                    inj.append(it)
            elif _bi.isinstance(it, (_bi.list, _bi.tuple)):
                inj.extend(it)
        return text, spec, inj

    def _st_old_spec(spec, short, line, prev, kind):
        if spec is None:
            return True
        if _bi.isinstance(spec, _bi.dict):
            if kind != "say" or prev is None:
                return False            # the old engine never found context for menus
            after = spec.get("after")
            if _bi.isinstance(after, _bi.str):
                after = (after,)
            return _bi.any(context_norm(a) == context_norm(prev) for a in after)
        if _bi.isinstance(spec, _bi.int):
            return line == spec
        s = _bi.str(spec)
        if ":" in s:
            f, n = s.split(":", 1)
            return f == short and _bi.str(line) == n.strip()
        return _bi.str(line) == s

    def _st_old_transform(merged, text, short, line, prev, kind, is_mc, mode):
        """The old engine's result for one line (replacement + Nancy rule)."""
        entries, index = merged
        t = text
        min_order = 0
        inj_out = None
        for _ in _bi.range(8):
            fm = forms(t)
            hit = None
            cands = _bi.set()
            for k in (0, 1, 2, 3):
                cands.update(index[k].get(fm[k], ()))
            for order in _bi.sorted(cands):
                if order < min_order:
                    continue
                old, new = entries[order]
                alts = new if (_bi.isinstance(new, (_bi.list, _bi.tuple)) and new and _bi.isinstance(new[0], (_bi.list, _bi.tuple))) else (new,)
                for alt in alts:
                    rep, spec, inj = _st_old_extract(alt)
                    if _st_old_spec(spec, short, line, prev, kind):
                        hit = (order, rep, inj)
                        break
                if hit:
                    break
            if hit is None:
                break
            min_order = hit[0] + 1
            t = hit[1]
            if inj_out is None and hit[2]:
                inj_out = hit[2]
        if mode.nancy_is_mom and is_mc:
            t = nancy_to_mom(t)
        return strip_missing_mod_tags(t), inj_out

    def _st_selftest():
        ap = renpy.arguments.ArgumentParser(description="Eternum-IC self-test")
        ap.add_argument("legacy", nargs="?", default=None)
        args = ap.parse_args()

        out = []
        def say(msg, *a):
            out.append(msg % a if a else msg)

        say("Eternum-IC %s self-test", VERSION)
        say("map groups: %s", ", ".join("%s=%d" % (g, _bi.len(e)) for g, e in _bi.sorted(MAP_ENTRIES.items())))
        say("label groups: %s", ", ".join("%s=%d" % (g, _bi.len(e)) for g, e in _bi.sorted(LABEL_ENTRIES.items())))
        say("follow-up blocks: %d", _bi.len(FOLLOW_UPS))

        import time
        t0 = time.perf_counter()
        scan = _scan()
        say("scan: %d lines, %d chat messages in %.0f ms", _bi.len(scan.lines), _bi.len(scan.msgs), (time.perf_counter() - t0) * 1000)

        legacy = _st_legacy_maps(args.legacy) if args.legacy else None
        problems = 0

        for key in MODE_ORDER:
            mode = MODES[key]
            t0 = time.perf_counter()
            plan = get_plan(key)
            t1 = time.perf_counter()
            apply_plan(key)
            t2 = time.perf_counter()
            say("")
            say("mode %-7s plan %6.0f ms  apply %5.1f ms  %r", key, (t1 - t0) * 1000, (t2 - t1) * 1000, plan.stats)

            # The AST really carries the plan.
            bad = [n for n, w in plan.say.items() if n.what != w]
            bad += [n for n, nx in plan.next.items() if n.next is not nx]
            if bad:
                problems += _bi.len(bad)
                say("  !! %d nodes not patched", _bi.len(bad))

            # Follow-ups: line -> call -> block ... -> return, back to the
            # line's original next statement.
            lookup = renpy.game.script.lookup
            for node, nx in plan.next.items():
                if not _bi.isinstance(nx, renpy.ast.Call):
                    if not _bi.isinstance(nx, renpy.ast.Label):
                        problems += 1
                        say("  !! %r: redirect target is not a label", node.name)
                    continue
                if nx.next is not RT.orig_next.get(node):
                    problems += 1
                    say("  !! %r: follow-up does not return to the original next line", node.name)
                n, steps = lookup(nx.label), 0
                while n is not None and n is not RT.followup_return and steps < 500:
                    n, steps = n.next, steps + 1
                if n is not RT.followup_return:
                    problems += 1
                    say("  !! %r: follow-up block does not end in the shared return", node.name)

            if legacy is None:
                continue
            merged = _bi.dict()
            for name in _ST_OLD_MODES[key]:
                merged.update(legacy[name])
            entries = _bi.list(merged.items())
            index = (_bi.dict(), _bi.dict(), _bi.dict(), _bi.dict())
            for order, (old, _new) in _bi.enumerate(entries):
                for k, f in _bi.enumerate(forms(old)):
                    index[k].setdefault(f, []).append(order)
            merged = (entries, index)
            diffs = []
            for kind, node, i, text, short, line, prev, is_mc in scan.lines:
                old_t, old_inj = _st_old_transform(merged, text, short, line, prev, kind, is_mc, mode)
                if kind == "say":
                    new_t = plan.say.get(node, text)
                    new_inj = node in plan.next
                else:
                    items = plan.menu.get(node)
                    new_t = items[i][0] if items else text
                    new_inj = False
                    # Kept on purpose: companion-mod decorations survive.
                    if old_t != new_t and (BONUS_PREFIX_RE.match(text) or MM_SUFFIX_RE.search(text)):
                        continue
                if old_t != new_t or _bi.bool(old_inj) != new_inj:
                    diffs.append((short, line, kind, text, old_t, new_t, old_inj, new_inj))
            say("  differences to the old engine: %d", _bi.len(diffs))
            for d in diffs[:40]:
                say("    %s:%s [%s] %r", d[0], d[1], d[2], d[3][:90])
                say("        old: %r%s", d[4][:90], "  +follow-up" if d[6] else "")
                say("        new: %r%s", d[5][:90], "  +follow-up" if d[7] else "")
            problems += _bi.len(diffs)

        apply_plan("off")
        # "off" still strips tags of companion mods that aren't installed.
        off = get_plan("off")
        restored = [n for n in RT.orig_what if n not in off.say and n.what != RT.orig_what[n]]
        restored += [n for n in RT.orig_next if n not in off.next and n.next is not RT.orig_next[n]]
        say("")
        say("after switching back to off: %d nodes not restored", _bi.len(restored))
        problems += _bi.len(restored)
        say("RESULT: %s (%d problems)", "OK" if not problems else "CHECK", problems)

        report = _os.path.join(renpy.config.logdir or renpy.config.basedir, "icmod_selftest.txt")
        with _bi.open(report, "w", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")
        try:
            print("\n".join(out[-3:]))
            print("report: " + report)
        except Exception:
            pass
        return False

    renpy.arguments.register_command("icmodtest", _st_selftest)
