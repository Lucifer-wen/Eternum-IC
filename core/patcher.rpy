################################################################################
# Eternum-IC  ·  core/patcher.rpy
#
# Applies a mode by rewriting the loaded script (the AST) in place, instead of
# filtering every line while the game runs:
#
#   dialogue      Say.what            -> replaced text
#   menu choices  Menu.items          -> replaced labels
#   phone chats   Msg.text            -> replaced text
#   follow-ups    Say.next            -> a `call` into the follow-up block,
#                                        which returns to the original next line
#   label maps    Label.next          -> the replacement label
#   Annie's dad   adad.name           -> "Grandpa" / "Annie's Uncle"
#
# Everything a mode changes is computed once per session ("plan") and applied
# by swapping references, so switching modes is cheap and the game itself
# runs exactly as fast as without the mod. The originals are kept and
# restored when a mode no longer changes a node.
#
# Nothing here is saved: the AST is rebuilt from the .rpyc files on every
# start, and runtime.rpy re-applies the saved mode after loading/rollback.
################################################################################

init -960 python in icmod:
    import os as _os

    _Say = renpy.ast.Say
    _Menu = renpy.ast.Menu

    class _Runtime(_bi.object):
        pass

    RT = _Runtime()
    RT.scan = None                 # see _scan()
    RT.plans = _bi.dict()          # mode key -> _Plan
    RT.plan = None                 # plan currently on the AST
    RT.applied = None              # its mode key
    RT.orig_what = _bi.dict()      # Say -> original text
    RT.orig_items = _bi.dict()     # Menu -> original item list
    RT.orig_next = _bi.dict()      # Say/Label -> original next node
    RT.orig_msg = _bi.dict()       # Msg -> original text
    RT.orig_adad = None
    RT.gateways = _bi.dict()       # (id(say), id(block)) -> Call node
    RT.followup_return = None

    class _Plan(_bi.object):
        def __init__(self, key):
            self.key = key
            self.say = _bi.dict()       # Say -> new text
            self.menu = _bi.dict()      # Menu -> new item list
            self.next = _bi.dict()      # node -> new next node
            self.msg = _bi.dict()       # Msg -> new text
            self.adad = None
            self.changed = _bi.frozenset()  # names of nodes whose text changed
            self.hits = _bi.dict()      # Say -> (group, variant) that made its text
            self.stats = _bi.dict()

    # ------------------------------------------------------------------ scan

    def _is_translation_file(fn):
        return fn.startswith("tl/") or "/tl/" in fn

    def _wire_followups():
        """Lets every follow-up block end in a shared `return`."""
        if RT.followup_return is None:
            ret = renpy.ast.Return(("icmod", 0), None)
            ret.name = ("icmod", "followup-return")
            renpy.game.script.namemap[ret.name] = ret
            RT.followup_return = ret
        for sp in FOLLOW_UPS:
            sp.block[-1].chain(RT.followup_return)

    def collect_lines(nodes):
        """
        (kind, node, index, text, file, line, prev, is_mc) for every dialogue
        line and menu choice among `nodes` (translation files are skipped).
        Used for the loaded game and, by dev/mapcheck.rpy, for parsed scripts
        of other installs.
        """
        by_file = _bi.dict()
        for node in nodes:
            if not _bi.isinstance(node, (_Say, _Menu)):
                continue
            fn = (node.filename or "").replace("\\", "/")
            if _is_translation_file(fn):
                continue
            by_file.setdefault(fn, []).append(node)

        lines = []
        for fn, nodes in by_file.items():
            nodes.sort(key=lambda n: n.linenumber)
            short = _os.path.splitext(_os.path.basename(fn))[0]
            prev_text = None
            prev_who = None
            for n in nodes:
                if _bi.isinstance(n, _Say):
                    who = n.who
                    if who == "extend":
                        who = prev_who
                    else:
                        prev_who = who
                    if _bi.isinstance(n.what, _bi.str):
                        lines.append(("say", n, None, n.what, short, n.linenumber,
                                        prev_text, who in MC_SPEAKERS))
                        prev_text = n.what
                else:
                    for i, item in _bi.enumerate(n.items):
                        label, _cond, block = item
                        if label:
                            lines.append(("menu", n, i, label, short, n.linenumber,
                                            prev_text, block is not None))
        return lines

    def _scan():
        """
        Collects every line the maps could apply to, once per session:
            RT.scan.lines -> (kind, node, index, text, file, line, prev, is_mc)
            RT.scan.msgs  -> (msg, text, is_mc)
        `prev` is the previous dialogue line in the same file, `is_mc` whether
        the MC says it (menu choices count as MC lines, captions don't).
        """
        if RT.scan is not None:
            return RT.scan

        with Timer("scan"):
            _wire_followups()

            skip = _bi.set()
            for sp in FOLLOW_UPS:
                for n in sp.block:
                    n.get_children(lambda x: skip.add(_bi.id(x)))

            lines = collect_lines(n for n in renpy.game.script.all_stmts
                                    if _bi.id(n) not in skip)

            msgs = []
            Msg = _bi.getattr(renpy.store, "Msg", None)
            if Msg is not None:
                seen = _bi.set()
                for value in _bi.list(_bi.vars(renpy.store).values()):
                    if not _bi.isinstance(value, _bi.dict):
                        continue
                    for m in value.values():
                        if _bi.isinstance(m, Msg) and _bi.id(m) not in seen:
                            seen.add(_bi.id(m))
                            if _bi.isinstance(m.text, _bi.str) and m.text:
                                msgs.append((m, m.text, m.who == "mc"))

            scan = _Runtime()
            scan.lines = lines
            scan.msgs = msgs
            RT.scan = scan
            log("scan: %d lines, %d chat messages, %d follow-up blocks",
                _bi.len(lines), _bi.len(msgs), _bi.len(FOLLOW_UPS))
        return scan

    # ----------------------------------------------------------------- index

    class _Index(_bi.object):
        """All map entries of a mode, findable by any match form."""

        def __init__(self, groups):
            merged = _bi.dict()
            for g in groups:
                for old, variants, loc in MAP_ENTRIES.get(g, ()):
                    merged[old] = (variants, g, loc)
            # Parallel lists, indexed by an entry's order.
            self.keys = _bi.list(merged)
            self.entries = [e[0] for e in merged.values()]
            self.groups = [e[1] for e in merged.values()]
            self.locs = [e[2] for e in merged.values()]
            self.by_form = (_bi.dict(), _bi.dict(), _bi.dict(), _bi.dict())
            for order, old in _bi.enumerate(merged):
                for k, f in _bi.enumerate(forms(old)):
                    self.by_form[k].setdefault(f, []).append(order)
            self._after = _bi.dict()

        def _after_set(self, variant):
            rv = self._after.get(_bi.id(variant))
            if rv is None:
                rv = self._after[_bi.id(variant)] = _bi.frozenset(context_norm(a) for a in variant[2])
            return rv

        def _fits(self, variant, short, line, prev):
            at, after = variant[1], variant[2]
            if at and not _bi.any((f is None or f == short) and n == line for f, n in at):
                return False
            if after and (prev is None or context_norm(prev) not in self._after_set(variant)):
                return False
            return True

        def find(self, fm, short, line, prev, min_order):
            # Hot path: ~75k lines per plan, almost all of them without a hit.
            orders = None
            for k in (0, 1, 2, 3):
                hit = self.by_form[k].get(fm[k])
                if hit:
                    orders = hit if orders is None else orders + hit
            if orders is None:
                return None
            for order in _bi.sorted(_bi.set(orders)):
                if order < min_order:
                    continue
                for v in self.entries[order]:
                    if self._fits(v, short, line, prev):
                        return order, v
            return None

    # ------------------------------------------------------------------ plan

    def transform(text, index, mode, is_mc, short=None, line=None, prev=None, trace=None):
        """
        The final text of one line under `mode`, plus its follow-up block.
        A replacement may itself be the original of a later entry, so lookups
        repeat (only moving forward in the map order, at most 8 times).
        `trace`, a list, receives (group, variant) of every entry that hit.
        """
        t = text
        follow_up = None
        if index is not None:
            fm = forms(t)
            min_order = 0
            for _ in _bi.range(8):
                hit = index.find(fm, short, line, prev, min_order)
                if hit is None:
                    break
                order, v = hit
                if trace is not None:
                    trace.append((index.groups[order], v))
                t = v[0]
                fm = forms(t)
                min_order = order + 1
                if follow_up is None:
                    follow_up = v[3]
            if t != text:
                # Keep companion-mod decorations the replacement doesn't carry.
                pre = BONUS_PREFIX_RE.match(text)
                if pre and not BONUS_PREFIX_RE.match(t):
                    t = pre.group(0) + t
                suf = MM_SUFFIX_RE.search(text)
                if suf and not MM_SUFFIX_RE.search(t):
                    t = t + suf.group(0)
        if mode.nancy_is_mom and is_mc:
            t = nancy_to_mom(t)
        return strip_missing_mod_tags(t), follow_up

    def _gateway(node, block):
        """A `call` into a follow-up block that returns to node's next line."""
        key = (_bi.id(node), _bi.id(block))
        gw = RT.gateways.get(key)
        if gw is None:
            target = block.block[0].name
            gw = renpy.ast.Call((node.filename, node.linenumber), target, False, None)
            gw.name = ("icmod", "followup", node.name, target)
            renpy.game.script.namemap[gw.name] = gw
            RT.gateways[key] = gw
        gw.next = RT.orig_next.get(node, node.next)
        return gw

    def _build_plan(mode):
        scan = _scan()
        plan = _Plan(mode.key)
        index = _Index(mode.groups) if mode.groups else None
        changed = _bi.set()
        n_follow = 0

        with Timer("plan %s" % mode.key):
            trace = []
            for kind, node, i, text, short, line, prev, is_mc in scan.lines:
                new, follow_up = transform(text, index, mode, is_mc, short, line, prev, trace)
                if kind == "say":
                    if trace:
                        plan.hits[node] = trace[-1]
                    if new != text:
                        plan.say[node] = new
                        changed.add(node.name)
                    if follow_up is not None:
                        plan.next[node] = _gateway(node, follow_up)
                        n_follow += 1
                elif new != text:
                    items = plan.menu.get(node)
                    if items is None:
                        items = plan.menu[node] = _bi.list(RT.orig_items.get(node, node.items))
                    _label, cond, block = items[i]
                    items[i] = (new, cond, block)
                    changed.add(node.name)
                if trace:
                    del trace[:]

            for msg, text, is_mc in scan.msgs:
                new, _fu = transform(text, index, mode, is_mc)
                if new != text:
                    plan.msg[msg] = new

            # Label redirects (later groups win).
            pairs = _bi.dict()
            for g in mode.groups:
                for src, dst, _loc in LABEL_ENTRIES.get(g, ()):
                    pairs[src] = dst
            namemap = renpy.game.script.namemap
            for src, dst in pairs.items():
                s, d = namemap.get(src), namemap.get(dst)
                if s is None or d is None:
                    log("label redirect %s -> %s: label missing, skipped", src, dst)
                    continue
                plan.next[s] = d

            plan.adad = mode.annie_dad
            plan.changed = _bi.frozenset(changed)
            plan.stats = _bi.dict(say=_bi.len(plan.say), menu=_bi.len(plan.menu),
                                    msg=_bi.len(plan.msg), followups=n_follow,
                                    labels=_bi.len(pairs))
        log("plan %s: %r", mode.key, plan.stats)
        return plan

    def get_plan(key):
        mode = get_mode(key)
        plan = RT.plans.get(mode.key)
        if plan is None:
            plan = RT.plans[mode.key] = _build_plan(mode)
        return plan

    # ----------------------------------------------------------------- apply

    def _swap(old_map, new_map, orig, get, put):
        for node in old_map:
            if node not in new_map:
                put(node, orig[node])
        for node, value in new_map.items():
            if node not in orig:
                orig[node] = get(node)
            put(node, value)

    def _set_what(n, v):
        n.what = v

    def _set_items(n, v):
        n.items = v

    def _set_next(n, v):
        n.next = v

    def _set_msg(m, v):
        # Bypass Ren'Py's rollback tracking: chat data is constant per mode.
        _bi.object.__setattr__(m, "text", v)

    def apply_plan(key):
        """Puts mode `key` onto the AST. Cheap if it is already there."""
        mode = get_mode(key)
        if RT.applied == mode.key:
            return
        plan = get_plan(mode.key)
        old = RT.plan or _Plan(None)

        _swap(old.say, plan.say, RT.orig_what, lambda n: n.what, _set_what)
        _swap(old.menu, plan.menu, RT.orig_items, lambda n: n.items, _set_items)
        _swap(old.next, plan.next, RT.orig_next, lambda n: n.next, _set_next)
        _swap(old.msg, plan.msg, RT.orig_msg, lambda m: m.text, _set_msg)

        adad = _bi.getattr(renpy.store, "adad", None)
        if adad is not None and _bi.hasattr(adad, "name"):
            if RT.orig_adad is None:
                RT.orig_adad = adad.name
            adad.name = plan.adad or RT.orig_adad

        RT.plan = plan
        RT.applied = mode.key
        log("applied mode %s", mode.key)
