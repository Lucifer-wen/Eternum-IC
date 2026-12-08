################################################################################
# Eternum-IC  ·  dev/rewrite.rpy   (developer tool "Active rewrite")
#
# Switched on in IC-Mod settings. While playing, F8 (or the "Rewrite" button
# top right) opens the line on screen in an editor. Saving writes it into the
# right file at the right place and shows the line again with the new text:
#
#   line already replaced by the chosen group
#                   -> that replacement is edited in its map file
#   group has an entry for the line, but none fits here
#                   -> a new variant is added to that entry
#   line not mapped yet
#                   -> a new entry, placed right after the entry of the last
#                      replaced line before this one in the same script
#                      (or before the next one), so the map file stays in
#                      script order while you play forward. If the script
#                      has no entries yet, it goes to the end of
#                      maps/<group>/chNN.rpy (script5 -> ch05), which is
#                      created if needed.
#   line from the mod's own files (labels/, follow-up blocks)
#                   -> edited right there
#
# New entries get no condition if the line exists only once in the game,
# otherwise `after "<previous line>"` if that tells it apart, else
# `at script:line`.
#
# Nothing is guessed: if the file on disk doesn't contain what the mod
# loaded from it (edited by hand meanwhile), nothing is written - reload
# with F10 and try again.
################################################################################

init -900 python in icmod:
    import io as _io

    class RewriteError(_bi.Exception):
        pass

    class _RW(_bi.object):
        pass

    RW = _RW()
    RW.ctx = None          # the line being edited (screen icmod_rewrite)
    RW.group = None        # group of the last write (default for the next)
    RW.notice = None       # message shown after the line is redisplayed
    RW.rows = None         # id(Say) -> index into RT.scan.lines

    # -------------------------------------------------------- string literals

    _LIT_RE = _re.compile(r'(?<![\w"])"((?:[^\\"]|\\.)*)"')

    def _dequote(m):
        c = m.group(1)
        if c == "{":
            return "{{"
        if c == "[":
            return "[["
        if c == "%":
            return "%%"
        if c == "n":
            return "\n"
        if c[0] == "u" and m.group(2):
            return _bi.chr(_bi.int(m.group(2), 16))
        return c

    def unquote(body):
        """What Ren'Py's lexer makes of the inside of a "..." literal."""
        s = _re.sub(r"[ \n]+", " ", body)
        return _re.sub(r"\\(u([0-9a-fA-F]{1,4})|.)", _dequote, s)

    def rpy_string(s):
        """A Ren'Py string literal that the lexer turns back into exactly `s`."""
        out = []
        i = 0
        while i < _bi.len(s):
            c = s[i]
            if c == "\\":
                out.append("\\\\")
            elif c == '"':
                out.append('\\"')
            elif c == "\n":
                out.append("\\n")
            elif c == " ":
                j = i
                while j < _bi.len(s) and s[j] == " ":
                    j += 1
                out.append(" " + "\\ " * (j - i - 1))
                i = j
                continue
            else:
                out.append(c)
            i += 1
        return '"' + "".join(out) + '"'

    def _replace_literal(line, expected, new, first_only=False):
        """`line` with the literal meaning `expected` replaced, or None."""
        for m in _LIT_RE.finditer(line):
            if unquote(m.group(1)) == expected:
                return line[:m.start()] + rpy_string(new) + line[m.end():]
            if first_only:
                return None
        return None

    def _first_literal(line):
        m = _LIT_RE.search(line)
        return unquote(m.group(1)) if m else None

    # ------------------------------------------------------------------ files

    _real_cache = _bi.dict()

    def real_path(fn):
        """Normalised absolute path of a file name as Ren'Py stores it."""
        rv = _real_cache.get(fn)
        if rv is None:
            p = fn
            if not _os.path.isabs(p):
                p = _os.path.join(renpy.config.basedir, fn)
                if not _os.path.exists(p):
                    q = _os.path.join(renpy.config.gamedir, fn)
                    if _os.path.exists(q):
                        p = q
            rv = _real_cache[fn] = _os.path.normcase(_os.path.abspath(p))
        return rv

    def mod_relpath(p):
        """`p` relative to the mod folder, or None if it is outside."""
        root = _os.path.normcase(_os.path.abspath(abspath()))
        p = _os.path.normcase(_os.path.abspath(p))
        if p.startswith(root + _os.sep):
            return p[_bi.len(root) + 1:].replace("\\", "/")
        return None

    def _read(p):
        with _io.open(p, encoding="utf-8", newline="") as f:
            data = f.read()
        nl = "\r\n" if "\r\n" in data else "\n"
        return data.split(nl), nl

    def _write(p, lines, nl):
        d = _os.path.dirname(p)
        if not _os.path.isdir(d):
            _os.makedirs(d)
        tmp = p + ".icmod-tmp"
        with _io.open(tmp, "w", encoding="utf-8", newline="") as f:
            f.write(nl.join(lines))
        _os.replace(tmp, p)

    def _indent(s):
        return s[:_bi.len(s) - _bi.len(s.lstrip())]

    def _block_end(lines, i):
        """Index of the last line of the block that starts at line index `i`."""
        ind = _bi.len(_indent(lines[i]))
        end = i
        j = i + 1
        while j < _bi.len(lines):
            s = lines[j]
            if s.strip():
                if _bi.len(_indent(s)) <= ind:
                    break
                end = j
            j += 1
        return end

    def _shift(real, first, delta):
        """Everything loaded from file `real` at line >= `first` moves by `delta`."""
        def fix(loc):
            if loc[1] >= first and real_path(loc[0]) == real:
                return (loc[0], loc[1] + delta)
            return loc

        for entries in MAP_ENTRIES.values():
            for i, (old, variants, loc) in _bi.enumerate(entries):
                nv = []
                changed = False
                for v in variants:
                    vl = fix(v[4])
                    if vl is not v[4]:
                        v = v[:4] + (vl,)
                        changed = True
                    nv.append(v)
                nloc = fix(loc)
                if changed or nloc is not loc:
                    entries[i] = (old, _bi.tuple(nv), nloc)

        for pairs in LABEL_ENTRIES.values():
            for i, (src, dst, loc) in _bi.enumerate(pairs):
                nloc = fix(loc)
                if nloc is not loc:
                    pairs[i] = (src, dst, nloc)

        seen = _bi.set()

        def node(n):
            if _bi.id(n) in seen:
                return
            seen.add(_bi.id(n))
            if n.filename and n.linenumber >= first and real_path(n.filename) == real:
                n.linenumber += delta

        for n in renpy.game.script.all_stmts:
            node(n)
        for sp in FOLLOW_UPS:
            for n in sp.block:
                n.get_children(node)

    # ------------------------------------------------------------------- line

    def _row(node):
        """The scan row of a Say node, or None."""
        if RW.rows is None:
            RW.rows = _bi.dict((_bi.id(r[1]), i) for i, r in _bi.enumerate(_scan().lines)
                                if r[0] == "say")
        i = RW.rows.get(_bi.id(node))
        return None if i is None else _scan().lines[i]

    def _core(t):
        """`t` without companion-mod decorations (the patcher re-adds them)."""
        m = BONUS_PREFIX_RE.match(t)
        if m:
            t = t[m.end():]
        m = MM_SUFFIX_RE.search(t)
        if m:
            t = t[:m.start()]
        return t

    def _same_line(a, b):
        fa, fb = forms(a), forms(b)
        return fa[0] == fb[0] or fa[1] == fb[1] or fa[2] == fb[2] or fa[3] == fb[3]

    def _occurrences(ctx):
        if ctx.occ is None:
            ctx.occ = [r for r in _scan().lines if _same_line(r[3], ctx.orig)]
        return ctx.occ

    def _precise(ctx):
        """(at, after) that single out this place among equal lines."""
        row = ctx.row
        others = [r for r in _occurrences(ctx) if not (r[1] is row[1] and r[2] == row[2])]
        if not others:
            return (), ()
        prev = row[6]
        if prev is not None:
            cp = context_norm(prev)
            if not _bi.any(r[6] is not None and context_norm(r[6]) == cp for r in others):
                return (), (prev,)
        return ((row[4], row[5]),), ()

    def _spec_text(at, after):
        s = ""
        if at:
            s += " at " + " or ".join(("%s:%d" % (f, n)) if f else ("%d" % n) for f, n in at)
        if after:
            s += " after " + " or ".join(rpy_string(a) for a in after)
        return s

    def _chapter_file(group, short):
        m = _re.match(r"script(\d*)$", short)
        name = ("ch%02d.rpy" % _bi.int(m.group(1) or 1)) if m else (short + ".rpy")
        return _os.path.normcase(_os.path.abspath(abspath("maps", group, name)))

    def _find_entry(group, text):
        """Index of the last entry of `group` whose original is `text`."""
        found = None
        for i, (old, _variants, _loc) in _bi.enumerate(MAP_ENTRIES.get(group, ())):
            if _same_line(old, text):
                found = i
        return found

    def _anchors(ctx, group, real):
        """
        The nearest mapped lines before and after this one in the same script
        whose entries live in file `real`: ((line, key, loc) or None, ...).
        """
        node, short, line = ctx.node, ctx.row[4], ctx.row[5]
        idx = _Index((group,))
        before = after = None
        for r in _scan().lines:
            if r[4] != short or r[1] is node:
                continue
            hit = idx.find(forms(r[3]), r[4], r[5], r[6], 0)
            if hit is None:
                continue
            order = hit[0]
            loc = idx.locs[order]
            if real_path(loc[0]) != real:
                continue
            item = (r[5], idx.keys[order], loc)
            if r[5] < line or (r[5] == line and r[0] == "menu"):
                if before is None or r[5] >= before[0]:
                    before = item
            elif r[5] > line and (after is None or r[5] < after[0]):
                after = item
        return before, after

    # ----------------------------------------------------------------- target

    def rewrite_target(ctx):
        """Where saving would write, for the group chosen in ctx (cached)."""
        t = ctx.targets.get(ctx.group)
        if t is None:
            try:
                t = _target(ctx, ctx.group)
            except Exception as e:
                t = _RW()
                t.kind = None
                t.error = "Can't work out where to write: %s" % (e,)
                t.where = ""
                t.note = None
            ctx.targets[ctx.group] = t
        return t

    def _target(ctx, group):
        t = _RW()
        t.error = None
        t.note = None
        t.where = ""
        node = ctx.node

        if ctx.hit is not None and ctx.hit[0] == group:
            v = ctx.hit[1]
            t.kind = "variant"
            t.variant = v
            t.real = real_path(v[4][0])
            t.line = v[4][1]
            t.where = "Edit the replacement in %s:%d" % (mod_relpath(t.real) or t.real, t.line)
            if not (v[1] or v[2]) and ctx.row is not None:
                n = _bi.len(_occurrences(ctx))
                if n > 1:
                    t.note = "This replacement is used at all %d places of the line." % n
            return t

        if ctx.mod_file and ctx.hit is None:
            t.kind = "inplace"
            t.real = real_path(node.filename)
            t.line = node.linenumber
            t.where = "Edit the line itself in %s:%d" % (mod_relpath(t.real), t.line)
            return t

        if ctx.row is None:
            t.kind = None
            t.error = "This line is not part of the game script - it can't be mapped."
            return t

        key = _core(ctx.orig)
        at, after = _precise(ctx)
        ei = _find_entry(group, ctx.orig)
        if ei is not None:
            old, variants, eloc = MAP_ENTRIES[group][ei]
            t.kind = "add-variant"
            t.entry = (old, eloc)
            t.real = real_path(eloc[0])
            # Before the first variant that fits everywhere, or it would never be reached.
            t.before = None
            for v in variants:
                if not (v[1] or v[2]):
                    t.before = v
                    break
            if t.before is not None and not (at or after):
                at = ((ctx.row[4], ctx.row[5]),)
            t.where = "Add a variant to the entry in %s:%d" % (mod_relpath(t.real) or t.real, eloc[1])
        else:
            t.kind = "entry"
            t.key = key
            t.real = _chapter_file(group, ctx.row[4])
            t.before_anchor, t.after_anchor = _anchors(ctx, group, t.real)
            rel = mod_relpath(t.real)
            if t.before_anchor is not None:
                t.where = "New entry in %s after the entry at line %d" % (rel, t.before_anchor[2][1])
                t.note = "Last replaced line before this one: %s:%d" % (ctx.row[4], t.before_anchor[0])
            elif t.after_anchor is not None:
                t.where = "New entry in %s before the entry at line %d" % (rel, t.after_anchor[2][1])
            elif _os.path.exists(t.real):
                t.where = "New entry at the end of %s" % rel
            else:
                t.where = "New file %s" % rel
        t.at = at
        t.after = after
        if at or after:
            t.where += "  (" + _spec_text(at, after).strip() + ")"
        return t

    # ------------------------------------------------------------------ write

    def _check(lines, i, expected, what):
        if i < 0 or i >= _bi.len(lines) or _first_literal(lines[i]) != expected:
            raise RewriteError("%s is not where it was loaded from (file edited meanwhile?). "
                                "Nothing written - reload with F10 and try again." % what)

    def _loc_name(real, near=None):
        """A file name for a new location in `real`, in the format Ren'Py uses."""
        if near is not None:
            return near
        for entries in MAP_ENTRIES.values():
            for _old, _v, loc in entries:
                if real_path(loc[0]) == real:
                    return loc[0]
        return real

    def _write_variant(ctx, group, t, new):
        v = t.variant
        lines, nl = _read(t.real)
        i = t.line - 1
        _check(lines, i, v[0], "The replacement")
        lines[i] = _replace_literal(lines[i], v[0], new, first_only=True)
        _write(t.real, lines, nl)
        nv = (new,) + v[1:]
        for entries in MAP_ENTRIES.values():
            for k, (old, variants, loc) in _bi.enumerate(entries):
                if _bi.any(x is v for x in variants):
                    entries[k] = (old, _bi.tuple(nv if x is v else x for x in variants), loc)
                    return "%s:%d" % (mod_relpath(t.real), t.line)
        raise RewriteError("Written, but the entry was not found in memory - reload with F10.")

    def _write_add_variant(ctx, group, t, new):
        old, eloc = t.entry
        lines, nl = _read(t.real)
        e = eloc[1] - 1
        _check(lines, e, old, "The map entry")
        if t.before is not None:
            i = t.before[4][1] - 1
            _check(lines, i, t.before[0], "The map entry")
            ind = _indent(lines[i])
        else:
            i = _block_end(lines, e) + 1
            ind = _indent(lines[e + 1]) if e + 1 < _bi.len(lines) else _indent(lines[e]) + "    "
        # Find the entry first: shifting line numbers rebuilds its tuples.
        entries = MAP_ENTRIES[group]
        k = pos = None
        for k2, (o, variants, loc) in _bi.enumerate(entries):
            if o == old and loc[1] == eloc[1] and real_path(loc[0]) == t.real:
                k = k2
                pos = _bi.len(variants)
                for j, x in _bi.enumerate(variants):
                    if x is t.before:
                        pos = j
        if k is None:
            raise RewriteError("The entry was not found in memory - reload with F10.")

        lines.insert(i, ind + rpy_string(new) + _spec_text(t.at, t.after))
        _write(t.real, lines, nl)
        _shift(t.real, i + 1, 1)
        nv = (new, t.at, t.after, None, (_loc_name(t.real, eloc[0]), i + 1))
        o, variants, loc = entries[k]
        vs = _bi.list(variants)
        vs.insert(pos, nv)
        entries[k] = (o, _bi.tuple(vs), loc)
        return "%s:%d" % (mod_relpath(t.real), i + 1)

    def _write_entry(ctx, group, t, new):
        comment = "# %s:%d" % (ctx.row[4], ctx.row[5])
        variant = rpy_string(new) + _spec_text(t.at, t.after)
        entry = rpy_string(t.key) + ":"
        entries = MAP_ENTRIES.setdefault(group, [])
        near = None
        pos = _bi.len(entries)

        def entry_index(anchor):
            for k, (o, _v, loc) in _bi.enumerate(entries):
                if o == anchor[1] and loc[1] == anchor[2][1] and real_path(loc[0]) == t.real:
                    return k
            raise RewriteError("The neighbouring entry was not found in memory - reload with F10.")

        if _os.path.exists(t.real):
            lines, nl = _read(t.real)
        else:
            lines, nl = ["################################################################################",
                         "# Eternum-IC map  ·  group `%s`  ·  %s" % (group, _os.path.splitext(_os.path.basename(t.real))[0]),
                         "# Format: see core/syntax.rpy",
                         "################################################################################",
                         "",
                         "icmod map %s:" % group,
                         ""], "\n"

        if t.before_anchor is not None:
            a = t.before_anchor
            e = a[2][1] - 1
            _check(lines, e, a[1], "The previous map entry")
            ind = _indent(lines[e])
            vind = _indent(lines[e + 1]) if e + 1 < _bi.len(lines) and lines[e + 1].strip() else ind + "    "
            i = _block_end(lines, e) + 1
            new_lines = ["", ind + comment, ind + entry, vind + variant]
            near = a[2][0]
            pos = entry_index(a) + 1
        elif t.after_anchor is not None:
            a = t.after_anchor
            e = a[2][1] - 1
            _check(lines, e, a[1], "The next map entry")
            ind = _indent(lines[e])
            vind = _indent(lines[e + 1]) if e + 1 < _bi.len(lines) and lines[e + 1].strip() else ind + "    "
            i = e
            # Keep the comments that belong to the next entry with it.
            while i > 0 and lines[i - 1].strip().startswith("#") and _indent(lines[i - 1]) == ind:
                i -= 1
            new_lines = [ind + comment, ind + entry, vind + variant, ""]
            near = a[2][0]
            pos = entry_index(a)
        else:
            # Append. The file's last top-level statement must be our map block.
            last_top = None
            for s in lines:
                if s.strip() and not s.startswith((" ", "\t", "#")):
                    last_top = s.strip()
            while lines and not lines[-1].strip():
                lines.pop()
            new_lines = []
            if last_top != "icmod map %s:" % group:
                new_lines += ["", "icmod map %s:" % group]
            ind = "    "
            new_lines += ["", ind + comment, ind + entry, ind + ind + variant, ""]
            i = _bi.len(lines)

        # 1-based line of the new entry line.
        first = i + new_lines.index(ind + entry) + 1
        lines[i:i] = new_lines
        _write(t.real, lines, nl)
        _shift(t.real, i + 1, _bi.len(new_lines))
        name = _loc_name(t.real, near)
        v = (new, t.at, t.after, None, (name, first + 1))
        entries.insert(pos, (t.key, (v,), (name, first)))
        return "%s:%d" % (mod_relpath(t.real), first)

    def _write_inplace(ctx, group, t, new):
        lines, nl = _read(t.real)
        i = t.line - 1
        if i >= _bi.len(lines):
            raise RewriteError("Line %d is not in the file anymore - reload with F10." % t.line)
        changed = _replace_literal(lines[i], ctx.orig, new)
        if changed is None:
            raise RewriteError("The line's text is not on line %d as one \"...\" string "
                                "(edited meanwhile, or spread over several lines). Nothing written." % t.line)
        lines[i] = changed
        _write(t.real, lines, nl)
        node = ctx.node
        if node in RT.orig_what:
            RT.orig_what[node] = new
        node.what = new
        # The scan keeps the original text of game lines; keep it in step.
        rows = _scan().lines
        idx = RW.rows.get(_bi.id(node)) if RW.rows is not None else None
        if idx is not None:
            r = rows[idx]
            rows[idx] = r[:3] + (new,) + r[4:]
            if idx + 1 < _bi.len(rows) and rows[idx + 1][4] == r[4] and rows[idx + 1][6] == ctx.orig:
                r2 = rows[idx + 1]
                rows[idx + 1] = r2[:6] + (new,) + r2[7:]
        return "%s:%d" % (mod_relpath(t.real), t.line)

    _WRITERS = _bi.dict((("variant", _write_variant), ("inplace", _write_inplace),
                        ("entry", _write_entry), ("add-variant", _write_add_variant)))

    # ------------------------------------------------------------------- flow

    def rewrite_context():
        """(ctx, None) for the line on screen, or (None, reason)."""
        node = current_node()
        if not _bi.isinstance(node, _Say) or not _bi.isinstance(node.what, _bi.str):
            return None, "Rewrite works on dialogue lines."
        fn = node.filename or ""
        if _is_translation_file(fn.replace("\\", "/")):
            return None, "A translation is shown - switch the language to English to rewrite."
        mode = get_mode(effective_mode())
        mod_file = bool(fn) and mod_relpath(real_path(fn)) is not None
        if not mode.groups and not mod_file:
            return None, "Choose a mode first - map entries belong to a mode."

        ctx = _RW()
        ctx.node = node
        ctx.orig = RT.orig_what.get(node, node.what)
        ctx.row = _row(node)
        ctx.mod_file = mod_file
        ctx.occ = None
        ctx.targets = _bi.dict()
        plan = RT.plan
        ctx.hit = plan.hits.get(node) if plan is not None and RT.applied == mode.key else None
        groups = _bi.list(mode.groups)
        if ctx.hit is not None and ctx.hit[0] in groups:
            # Groups before the one that made the line would lose against it.
            groups = groups[groups.index(ctx.hit[0]):]
        ctx.groups = groups
        if ctx.hit is not None:
            ctx.group = ctx.hit[0]
        elif RW.group in groups:
            ctx.group = RW.group
        else:
            ctx.group = groups[-1] if groups else None
        ctx.start = ctx.hit[1][0] if ctx.hit is not None else _core(node.what)
        ctx.text = ctx.start
        ctx.where = current_location()
        return ctx, None

    def rewrite_open():
        ctx, why = rewrite_context()
        if ctx is None:
            renpy.notify(why)
            return
        renpy.config.skipping = None
        RW.ctx = ctx
        renpy.show_screen("icmod_rewrite")
        renpy.restart_interaction()

    def rewrite_close():
        RW.ctx = None
        renpy.hide_screen("icmod_rewrite")
        renpy.restart_interaction()

    def rewrite_set_group(group):
        if RW.ctx is not None:
            RW.ctx.group = group
            renpy.restart_interaction()

    def rewrite_save():
        ctx = RW.ctx
        if ctx is None:
            return
        new = ctx.text
        if not new.strip():
            renpy.notify("The line can't be empty.")
            return
        t = rewrite_target(ctx)
        if t.error:
            renpy.notify(t.error)
            return
        if t.kind in ("variant", "inplace") and new == ctx.start:
            renpy.notify("Nothing changed.")
            return
        if t.kind in ("entry", "add-variant") and new == _core(ctx.orig):
            renpy.notify("That's the original line - nothing to write.")
            return
        try:
            where = _WRITERS[t.kind](ctx, ctx.group, t, new)
        except RewriteError as e:
            renpy.notify(_bi.str(e))
            return
        except Exception as e:
            log("rewrite failed: %r", e)
            renpy.notify("Rewrite failed: %s" % (e,))
            return

        log("rewrite: %s -> %s", ctx.where, where)
        RW.group = ctx.group
        RW.ctx = None
        RT.plans.clear()
        RT.applied = None
        apply_plan(effective_mode())
        RW.notice = "Saved to %s" % where
        renpy.hide_screen("icmod_rewrite")
        # Run the line again so it shows the new text.
        renpy.rollback(checkpoints=0, force=True, greedy=True)

    def _rw_notice(_name):
        if RW.notice is not None:
            msg, RW.notice = RW.notice, None
            renpy.notify(msg)

    def RewriteInput():
        return _RewriteInput()

    class _RewriteInput(renpy.store.InputValue):
        default = True
        editable = True
        returnable = False

        def get_text(self):
            return RW.ctx.text if RW.ctx is not None else ""

        def set_text(self, s):
            if RW.ctx is not None:
                RW.ctx.text = s

        def enter(self):
            rewrite_save()
            raise renpy.IgnoreEvent()

    renpy.config.statement_callbacks[:] = [
        cb for cb in renpy.config.statement_callbacks if not _bi.getattr(cb, "icmod_rw", False)]
    _rw_notice.icmod_rw = True
    renpy.config.statement_callbacks.append(_rw_notice)

style icmod_rw_label is gui_label
style icmod_rw_label_text is gui_label_text:
    size 40

style icmod_rw_small is gui_text:
    font gui.interface_text_font
    size 22
    color "#8c8c8c"

style icmod_rw_text is gui_text:
    size 28
    color "#f1f1f1"

style icmod_rw_input is gui_text:
    size 30
    color "#ffffff"

style icmod_rw_button is gui_button
style icmod_rw_button_text is gui_button_text:
    font gui.interface_text_font
    size 32

screen icmod_rewrite():
    modal True
    zorder 300
    key "game_menu" action Function(icmod.rewrite_close)

    default value = icmod.RewriteInput()
    $ ctx = icmod.RW.ctx

    if ctx is not None:
        $ target = icmod.rewrite_target(ctx)

        add Solid("#000000a0")

        frame:
            xalign 0.5
            ypos 60
            xsize 1640
            padding (40, 26, 40, 26)
            background Frame(Solid("#050505f2"), 0, 0)

            vbox:
                spacing 14

                hbox:
                    xfill True
                    label _("REWRITE") style "icmod_rw_label"
                    if ctx.where:
                        text ctx.where style "icmod_rw_small" xalign 1.0 yalign 0.5

                text _("Original") style "icmod_rw_small"
                text ctx.orig style "icmod_rw_text" substitute False color "#b0b0b0"

                text _("New text  (Enter saves, Esc cancels)") style "icmod_rw_small"
                frame:
                    xfill True
                    padding (16, 10, 16, 10)
                    background Solid("#ffffff14")
                    input:
                        value value
                        style "icmod_rw_input"
                        copypaste True
                        xmaximum 1540

                if len(ctx.groups) > 1 and target.kind != "inplace":
                    hbox:
                        spacing 24
                        style_prefix "radio"
                        text _("Map group") style "icmod_rw_small" yalign 0.5
                        for g in ctx.groups:
                            textbutton g:
                                action Function(icmod.rewrite_set_group, g)
                                selected ctx.group == g

                if target.error:
                    text target.error style "icmod_rw_small" color "#ff6060"
                else:
                    text target.where style "icmod_rw_small" color "#00cc99"
                    if target.note:
                        text target.note style "icmod_rw_small"

                hbox:
                    xalign 1.0
                    spacing 40
                    textbutton _("Cancel"):
                        style "icmod_rw_button"
                        action Function(icmod.rewrite_close)
                    textbutton _("Save"):
                        style "icmod_rw_button"
                        action Function(icmod.rewrite_save)
                        sensitive not target.error
