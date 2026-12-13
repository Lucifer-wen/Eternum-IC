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
# Applies (the condition of the variant, see core/syntax.rpy):
#   Everywhere / After "<previous line>" / Only here (at script:line).
#   Preselected: no condition if the line exists only once in the game,
#   otherwise `after "<previous line>"` if that tells it apart, else
#   `at script:line`. For an existing replacement its own condition.
#
# Inject after this line: Ren'Py lines that run after the line - written as
#   the variant's follow-up block (a new one, or appended to its existing
#   one); unchanged text is written as `same`. For lines of the mod's own
#   files they are inserted right after the line. The scripts are reloaded
#   afterwards (new statements need it); the game continues at the line.
#
# [variables] and {text tags} in the original, and in the preview of the new
# text, are highlighted; hovering one explains it. Descriptions of the game's
# variables: VAR_DOCS in dev/textvars.rpy (without one the current value is
# shown).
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
    RW.tips = []           # hover texts of the highlighted [vars] / {tags}
    RW.tip_ids = _bi.dict()
    RW.tip = None          # index into RW.tips of the hovered one

    # ------------------------------------------------- highlighting, tooltips

    # Descriptions of the game's text variables, by name: dev/textvars.rpy.
    VAR_DOCS = _bi.dict()

    TAG_DOCS = _bi.dict((
        ("b", "Bold."),
        ("i", "Italic."),
        ("u", "Underlined."),
        ("s", "Struck through."),
        ("plain", "Plain: switches bold, italic and underline off."),
        ("color", "Text colour, e.g. {color=#ff0000}...{/color}."),
        ("alpha", "Opacity, 0.0 - 1.0 (or +0.1 / -0.1, *0.5)."),
        ("size", "Text size: {size=30} in pixels, {size=+10} / {size=-10} relative, {size=*1.5}."),
        ("font", "Another font for the enclosed text."),
        ("outlinecolor", "Colour of the text outline."),
        ("k", "Letter spacing (kerning) in pixels."),
        ("a", "Hyperlink."),
        ("image", "An image inside the text."),
        ("space", "Horizontal space, in pixels."),
        ("vspace", "Vertical space (new line), in pixels."),
        ("w", "Waits for a click in the middle of the line ({w=1.0}: waits that many seconds), then the text goes on."),
        ("p", "Paragraph: waits for a click, then the text goes on in a new line ({p=1.0}: seconds)."),
        ("nw", "No wait: the line closes without a click when it is fully shown."),
        ("fast", "Everything before it appears at once (when the text is shown slowly)."),
        ("cps", "Text speed in characters per second ({cps=*2}: twice as fast)."),
        ("done", "Text after it is only used for the line layout, not shown."),
        ("clear", "Clears the window (NVL mode)."),
        ("rb", "Ruby text: the base text."),
        ("rt", "Ruby text: the small text above."),
        ("bt", "Game text effect (kinetic text tags): bouncing letters, {bt=height}."),
        ("sc", "Game text effect (kinetic text tags): shaking letters, {sc=strength}."),
        ("fi", "Game text effect (kinetic text tags): letters fade in."),
        ("chaos", "Game text effect (kinetic text tags): chaotic letters."),
    ))

    _FLAG_DOCS = _bi.dict((
        ("u", "!u = upper case"), ("l", "!l = lower case"), ("c", "!c = first letter upper case"),
        ("t", "!t = translated"), ("q", "!q = text tags in it are shown, not applied"),
        ("i", "!i = substituted again"), ("r", "!r = Python repr()"), ("s", "!s = str()"),
    ))

    _MARK_RE = _re.compile(r"\[\[|\{\{|\[([^\[\]]*)\]|\{([^{}]*)\}")
    _NAME_RE = _re.compile(r"\s*([A-Za-z_][\w.]*)")
    _TIP_HINT = "Hover a highlighted [variable] or {tag} for what it does."

    def _esc(s):
        """Text for a Text with substitute=False: braces shown, not applied."""
        return s.replace("{", "{{")

    def _var_tip(expr):
        m = _NAME_RE.match(expr)
        name = m.group(1) if m else expr.strip()
        rest = expr[m.end():] if m else ""
        doc = VAR_DOCS.get(name)
        if doc is None and name in MM_TAGS:
            doc = ("Multi-Mod point marker. Kept by itself when the line is replaced - "
                   "the new text doesn't need it.")
        if doc is None and name in BONUS_TAGS:
            doc = ("Bonus Mod walkthrough colour. A colour at the start of the line is kept "
                   "by itself when the line is replaced.")
        if doc is None:
            doc = "No description yet (VAR_DOCS in dev/textvars.rpy)."
        fl = _re.search(r"!([a-z]+)", rest)
        if fl:
            doc += "  " + ", ".join(_FLAG_DOCS.get(c, "!" + c) for c in fl.group(1)) + "."
        try:
            value = renpy.substitute("[" + expr + "]", translate=False)
            now = "Now: " + (value if value.strip() else "(empty)")
        except Exception:
            now = "Not defined right now."
        return "[%s]  %s\n%s" % (expr, doc, now)

    def _tag_tip(body):
        b = body.strip()
        closing = b.startswith("/")
        b = b.lstrip("/")
        if b.startswith("#"):
            return "{%s}  Comment / translation id: not shown." % body
        name = _re.match(r"[^=\s]*", b).group(0)
        doc = TAG_DOCS.get(name)
        if doc is None:
            custom = name in renpy.config.custom_text_tags or name in renpy.config.self_closing_custom_text_tags
            doc = ("A text tag of the game (no description)." if custom else
                   "Unknown text tag - typo? Ren'Py's tags: documentation, 'Text Tags'.")
        if closing:
            doc = "Ends {%s}.  %s" % (name, doc)
        tip = "{%s}  %s" % (body, doc)
        inner = _re.search(r"\[([^\[\]]+)\]", b)
        if inner:
            tip += "\n" + _var_tip(inner.group(1)).replace("\n", "  ")
        return tip

    def _tip_index(tip):
        i = RW.tip_ids.get(tip)
        if i is None:
            i = RW.tip_ids[tip] = _bi.len(RW.tips)
            RW.tips.append(tip)
        return i

    def rw_markup(s):
        """`s` for a Text with substitute=False: [vars] and {tags} shown
        literally, highlighted, with a tooltip on hover."""
        out = []
        pos = 0
        for m in _MARK_RE.finditer(s):
            out.append(_esc(s[pos:m.start()]))
            pos = m.end()
            tok = m.group(0)
            if tok in ("[[", "{{"):
                out.append(_esc(tok))
                continue
            if m.group(1) is not None:
                kind, tip = "var", _var_tip(m.group(1))
            else:
                kind, tip = "tag", _tag_tip(m.group(2))
            out.append("{a=icmodtip:%s:%d}%s{/a}" % (kind, _tip_index(tip), _esc(tok)))
        out.append(_esc(s[pos:]))
        return "".join(out)

    def rw_plain(s):
        """Messages for a Text with substitute=False: any "{" in them (the
        typed text, a tag name) is shown, not applied as a text tag."""
        return _esc(s)

    def has_markup(s):
        return "[" in s or "{" in s

    # hyperlink_functions of style icmod_rw_marked
    def rw_tip_style(target):
        if target.startswith("icmodtip:tag"):
            return renpy.store.style.icmod_rw_tag
        return renpy.store.style.icmod_rw_var

    def rw_tip_clicked(target):
        return None

    def rw_tip_hovered(target):
        i = None
        if target and target.startswith("icmodtip:"):
            i = _bi.int(target.rsplit(":", 1)[1])
        if RW.tip != i:
            RW.tip = i
            renpy.redraw(RW.tipd, 0)
        return None

    RW.hint = None         # explanation of the hovered button

    def rw_hint(text):
        """hovered/unhovered of the dialog's buttons: shows `text` in the info line."""
        if RW.hint != text:
            RW.hint = text
            renpy.redraw(RW.tipd, 0)

    class _TipDisplay(renpy.Displayable):
        """The tooltip line. Redrawn on hover - no screen restart needed."""

        def __init__(self, **kwargs):
            super(_TipDisplay, self).__init__(**kwargs)
            self.cache = _bi.dict()

        def render(self, width, height, st, at):
            tip = None
            if RW.tip is not None and RW.tip < _bi.len(RW.tips):
                tip = RW.tips[RW.tip]
            elif RW.hint:
                tip = RW.hint
            key = tip or _TIP_HINT
            t = self.cache.get(key)
            if t is None:
                t = self.cache[key] = renpy.store.Text(
                    _esc(key), style="icmod_rw_tip", substitute=False,
                    color=("#e8e8e8" if tip else "#6a6a6a"))
            return renpy.render(t, width, height, st, at)

    RW.tipd = _TipDisplay()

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

    # ------------------------------------------------------------- conditions

    def _cond_specs(ctx):
        """name -> (at, after) of the choices in the Applies row."""
        rv = _bi.dict(none=((), ()))
        row = ctx.row
        if row is not None:
            rv["at"] = (((row[4], row[5]),), ())
            if row[6] is not None:
                rv["after"] = ((), (row[6],))
        return rv

    def _cond_name(ctx, at, after):
        for name, spec in _cond_specs(ctx).items():
            if spec == (_bi.tuple(at), _bi.tuple(after)):
                return name
        return "custom"

    def _short(s, n=38):
        s = _core(s)
        return s if _bi.len(s) <= n else s[:n - 3].rstrip() + "..."

    def _label_quote(s):
        """Text for a textbutton label (substitution on): shown as written."""
        return s.replace("[", "[[").replace("{", "{{")

    def _cond_choices(ctx, t, disabled=()):
        """[(name, label, enabled)] for the Applies row."""
        specs = _cond_specs(ctx)
        occ = _occurrences(ctx)
        rv = []
        n = _bi.len(occ)
        rv.append(("none", "Everywhere" + (" (%d places)" % n if n > 1 else " (only place)"),
                   "none" not in disabled))
        if "after" in specs:
            cp = context_norm(ctx.row[6])
            k = _bi.sum(1 for r in occ if r[6] is not None and context_norm(r[6]) == cp)
            rv.append(("after", _label_quote('After "%s"' % _short(ctx.row[6]))
                       + (" (%d places)" % k if k > 1 else ""), "after" not in disabled))
        if "at" in specs:
            rv.append(("at", "Only here (%s:%d)" % (ctx.row[4], ctx.row[5]), "at" not in disabled))
        return rv

    def _apply_cond(ctx, t, current, at, after, disabled=()):
        """Sets t.cond / t.at / t.after from the choice in ctx, else `current`."""
        specs = _cond_specs(ctx)
        name = ctx.cond
        if name not in specs or name in disabled:
            name = current
        t.cond = name
        if name in specs:
            t.at, t.after = specs[name]
        else:
            t.at, t.after = at, after
        t.cond_changed = name != current

    def _entry_of(v):
        """(old, variants, index of v) of the entry holding variant `v`."""
        for entries in MAP_ENTRIES.values():
            for old, variants, _loc in entries:
                for j, x in _bi.enumerate(variants):
                    if x is v:
                        return old, variants, j
        return None

    def _target(ctx, group):
        t = _RW()
        t.error = None
        t.note = None
        t.where = ""
        t.choices = []
        t.cond = None
        t.cond_changed = False
        t.has_block = False
        node = ctx.node

        if ctx.hit is not None and ctx.hit[0] == group:
            v = ctx.hit[1]
            t.kind = "variant"
            t.variant = v
            t.real = real_path(v[4][0])
            t.line = v[4][1]
            t.has_block = v[3] is not None
            e = _entry_of(v)
            if e is None:
                raise RewriteError("the replacement is not in memory anymore - reload with F10")
            t.entry_old = e[0]
            t.where = "Edit the replacement in %s:%d" % (mod_relpath(t.real) or t.real, t.line)
            if ctx.row is not None:
                # A variant without condition before others would hide them.
                disabled = ("none",) if e[2] < _bi.len(e[1]) - 1 and (v[1] or v[2]) else ()
                current = _cond_name(ctx, v[1], v[2])
                t.choices = _cond_choices(ctx, t, disabled)
                if current == "custom":
                    t.choices.append(("custom", _label_quote("As written:" + _spec_text(v[1], v[2])), True))
                _apply_cond(ctx, t, current, v[1], v[2], disabled)
                if t.cond_changed:
                    t.where += "  ->  " + (_spec_text(t.at, t.after).strip() or "everywhere")
                if not (t.at or t.after):
                    n = _bi.len(_occurrences(ctx))
                    if n > 1:
                        t.note = "This replacement is used at all %d places of the line." % n
            else:
                t.at, t.after = v[1], v[2]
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
        disabled = ()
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
            if t.before is not None:
                # A second one without condition would hide the existing one.
                disabled = ("none",)
                if not (at or after):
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
        t.choices = _cond_choices(ctx, t, disabled)
        _apply_cond(ctx, t, _cond_name(ctx, at, after), at, after, disabled)
        t.cond_changed = False      # a new variant is written anyway
        if t.at or t.after:
            t.where += "  (" + _spec_text(t.at, t.after).strip() + ")"
        return t

    # ------------------------------------------------------------------ write

    def _check(lines, i, expected, what):
        if i < 0 or i >= _bi.len(lines) or _first_literal(lines[i]) != expected:
            raise RewriteError("%s is not where it was loaded from (file edited meanwhile?). "
                                "Nothing written - reload with F10 and try again." % what)

    # A variant line: indentation, then the new text or `same`, then
    # conditions, an optional colon (follow-up block) and a comment.
    _HEAD_RE = _re.compile(r'(\s*)("(?:[^"\\]|\\.)*"|same(?![\w"]))')
    _REST_RE = _re.compile(r'(?P<spec>(?:\s+(?:at|after|or)\s+(?:"(?:[^"\\]|\\.)*"|[A-Za-z_][\w\-]*:\d+|\d+))*)'
                           r'\s*(?P<colon>:)?\s*(?P<comment>#.*)?$')

    def _variant_text(line, old):
        """The new text a variant line stands for (`same` -> `old`), or None."""
        m = _HEAD_RE.match(line)
        if m is None:
            return None
        return old if m.group(2) == "same" else unquote(m.group(2)[1:-1])

    def _check_variant(lines, i, expected, old, what):
        if i < 0 or i >= _bi.len(lines) or _variant_text(lines[i], old) != expected:
            raise RewriteError("%s is not where it was loaded from (file edited meanwhile?). "
                                "Nothing written - reload with F10 and try again." % what)

    def _head(ctx, new, old):
        """`same` if `new` keeps the original line, else the literal."""
        if new == old or new == _core(ctx.orig):
            return "same"
        return rpy_string(new)

    def _indented(block, ind):
        return [(ind + s) if s.strip() else "" for s in block]

    def _loc_name(real, near=None):
        """A file name for a new location in `real`, in the format Ren'Py uses."""
        if near is not None:
            return near
        for entries in MAP_ENTRIES.values():
            for _old, _v, loc in entries:
                if real_path(loc[0]) == real:
                    return loc[0]
        return real

    def _write_variant(ctx, group, t, new, block):
        v = t.variant
        old = t.entry_old
        lines, nl = _read(t.real)
        i = t.line - 1
        _check_variant(lines, i, v[0], old, "The replacement")
        line = lines[i]
        h = _HEAD_RE.match(line)
        if t.cond_changed or (block and not t.has_block):
            r = _REST_RE.match(line, h.end())
            if r is None:
                raise RewriteError("The variant at %s:%d is written in a way this tool doesn't "
                                    "change (conditions over several lines?) - edit it by hand."
                                    % (mod_relpath(t.real), t.line))
            head = h.group(2) if new == v[0] else _head(ctx, new, old)
            spec = _spec_text(t.at, t.after) if t.cond_changed else r.group("spec")
            colon = ":" if (t.has_block or block) else ""
            comment = ("  " + r.group("comment")) if r.group("comment") else ""
            lines[i] = h.group(1) + head + spec + colon + comment
        elif new != v[0]:
            lines[i] = h.group(1) + rpy_string(new) + line[h.end():]
        if block:
            if t.has_block:
                k = _block_end(lines, i) + 1
                ind = None
                for s2 in lines[i + 1:k]:
                    if s2.strip():
                        ind = _indent(s2)
                        break
                ind = ind if ind is not None else _indent(line) + "    "
            else:
                k = i + 1
                ind = _indent(line) + "    "
            lines[k:k] = _indented(block, ind)
        _write(t.real, lines, nl)
        if block:
            return "%s:%d" % (mod_relpath(t.real), t.line)
        nv = (new, t.at, t.after) + v[3:]
        for entries in MAP_ENTRIES.values():
            for k, (o, variants, loc) in _bi.enumerate(entries):
                if _bi.any(x is v for x in variants):
                    entries[k] = (o, _bi.tuple(nv if x is v else x for x in variants), loc)
                    return "%s:%d" % (mod_relpath(t.real), t.line)
        raise RewriteError("Written, but the entry was not found in memory - reload with F10.")

    def _write_add_variant(ctx, group, t, new, block):
        old, eloc = t.entry
        lines, nl = _read(t.real)
        e = eloc[1] - 1
        _check(lines, e, old, "The map entry")
        if t.before is not None:
            i = t.before[4][1] - 1
            _check_variant(lines, i, t.before[0], old, "The map entry")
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

        new_lines = [ind + _head(ctx, new, old) + _spec_text(t.at, t.after) + (":" if block else "")]
        new_lines += _indented(block or (), ind + "    ")
        lines[i:i] = new_lines
        _write(t.real, lines, nl)
        if block:
            return "%s:%d" % (mod_relpath(t.real), i + 1)
        _shift(t.real, i + 1, _bi.len(new_lines))
        nv = (new, t.at, t.after, None, (_loc_name(t.real, eloc[0]), i + 1))
        o, variants, loc = entries[k]
        vs = _bi.list(variants)
        vs.insert(pos, nv)
        entries[k] = (o, _bi.tuple(vs), loc)
        return "%s:%d" % (mod_relpath(t.real), i + 1)

    def _write_entry(ctx, group, t, new, block):
        comment = "# %s:%d" % (ctx.row[4], ctx.row[5])
        variant = _head(ctx, new, t.key) + _spec_text(t.at, t.after) + (":" if block else "")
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
            new_lines = ["", ind + comment, ind + entry, vind + variant] + _indented(block or (), vind + "    ")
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
            new_lines = ([ind + comment, ind + entry, vind + variant]
                         + _indented(block or (), vind + "    ") + [""])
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
            new_lines += ["", ind + comment, ind + entry, ind + ind + variant]
            new_lines += _indented(block or (), ind * 3) + [""]
            i = _bi.len(lines)

        # 1-based line of the new entry line.
        first = i + new_lines.index(ind + entry) + 1
        lines[i:i] = new_lines
        _write(t.real, lines, nl)
        if block:
            return "%s:%d" % (mod_relpath(t.real), first)
        _shift(t.real, i + 1, _bi.len(new_lines))
        name = _loc_name(t.real, near)
        v = (new, t.at, t.after, None, (name, first + 1))
        entries.insert(pos, (t.key, (v,), (name, first)))
        return "%s:%d" % (mod_relpath(t.real), first)

    def _write_inplace(ctx, group, t, new, block):
        lines, nl = _read(t.real)
        i = t.line - 1
        if i >= _bi.len(lines):
            raise RewriteError("Line %d is not in the file anymore - reload with F10." % t.line)
        if new != ctx.start:
            changed = _replace_literal(lines[i], ctx.orig, new)
            if changed is None:
                raise RewriteError("The line's text is not on line %d as one \"...\" string "
                                    "(edited meanwhile, or spread over several lines). Nothing written." % t.line)
            lines[i] = changed
        if block:
            now = new if new != ctx.start else ctx.orig
            if _replace_literal(lines[i], now, now) is None:
                raise RewriteError("The line is not on line %d anymore - reload with F10." % t.line)
            k = _block_end(lines, i) + 1
            lines[k:k] = _indented(block, _indent(lines[i]))
            _write(t.real, lines, nl)
            return "%s:%d" % (mod_relpath(t.real), k + 1)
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
        ctx.cond = None            # Applies choice; None = preselected
        ctx.inject = False
        ctx.block_text = ""
        ctx.block_check = None     # (text, (lines, error)) of the last check
        return ctx, None

    def rewrite_open():
        ctx, why = rewrite_context()
        if ctx is None:
            renpy.notify(why)
            return
        renpy.config.skipping = None
        RW.tips = []
        RW.tip_ids = _bi.dict()
        RW.tip = None
        RW.tipd.cache.clear()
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

    def rewrite_set_cond(name):
        if RW.ctx is not None:
            RW.ctx.cond = name
            RW.ctx.targets.clear()
            renpy.restart_interaction()

    def rewrite_toggle_inject():
        if RW.ctx is not None:
            RW.ctx.inject = not RW.ctx.inject
            renpy.restart_interaction()

    # ---------------------------------------------------------------- inject

    # Written for people who don't program: every problem is explained in
    # plain words, with an example of how it should look.

    # Buttons above the inject box: (label, text added, explanation).
    SPEAKERS = (("mc", "MC"), ("mct", "MC thinks"), ("a", "Annie"), ("n", "Nancy"),
                ("d", "Dalia"), ("p", "Penelope"), ("l", "Luna"), ("x", "Alex"), ("no", "Nova"))
    INJECT_TEMPLATES = (
        ("Narration", "Narrator: ", "A line without a speaker (the grey narrator text). Type it after \"Narrator:\"."),
        ("Show image", "show ", "Shows a picture: type its name after \"show\", e.g.  show nancy 12  (the name the game uses for it)."),
        ("Pause", "pause 1.0", "Waits 1 second (change the number) - or until the player clicks."),
        ("Only if...", "if nancy_pts >= 3:\n    ",
         "The lines below it (with 4 spaces in front) only play when the condition is true. Change  nancy_pts >= 3  to what you need."),
        ("Play a scene", "call ", "Plays a whole scene written as a label in labels/ (it ends with  return), then continues here. Type the label name after \"call\"."),
    )
    _NARRATOR = ("narrator", "narration")

    _KEYWORDS = _bi.frozenset((
        "show", "scene", "hide", "with", "play", "stop", "queue", "pause", "window", "nvl",
        "call", "jump", "return", "if", "elif", "else", "while", "menu", "$", "python",
        "voice", "camera", "centered", "extend", "pass", "label", "init"))
    _SAY_TEXT_RE = _re.compile(r'"(?:[^"\\]|\\.)*"(?:\s+with\s+\w+)?\s*$')
    _ERR_RE = _re.compile(r'File "[^"]*", line (\d+):\s*')

    def _is_character(name):
        # A text works as speaker too (the game's `mc` is the MC's name).
        v = _bi.getattr(renpy.store, name, None)
        return _bi.isinstance(v, (renpy.character.ADVCharacter, _bi.str))

    def _speaker_aliases():
        """lower-case name -> variable of the character ("nancy" -> "n")."""
        rv = _bi.dict()
        for var, name in SPEAKERS:
            rv[name.lower()] = var
            rv[var] = var
        for var, v in _bi.sorted(_bi.vars(renpy.store).items(), key=lambda kv: _bi.len(kv[0])):
            if _bi.isinstance(v, renpy.character.ADVCharacter) and not var.startswith("_"):
                nm = v.name if _bi.isinstance(v.name, _bi.str) else ""
                if nm and "[" not in nm:
                    rv.setdefault(nm.lower(), var)
                rv.setdefault(var.lower(), var)
        rv["mom"] = "n"
        rv["mc thinks"] = "mct"
        return rv

    def _speakers_text():
        return ", ".join("%s (%s)" % (v, n) for v, n in SPEAKERS)

    def _convert(lines):
        """`Nancy: Hello` -> `n "Hello"`; everything else stays. -> (lines, error)"""
        aliases = None
        out = []
        for i, line in _bi.enumerate(lines):
            m = _re.match(r"^(\s*)([A-Za-z][\w .'?-]*?)\s*:(.*)$", line)
            if m and not m.group(3).strip().startswith(("=", ":")):
                who = m.group(2).strip().lower()
                if aliases is None:
                    aliases = _speaker_aliases()
                if who in aliases or who in _NARRATOR:
                    text = m.group(3).strip()
                    if not text:
                        return None, ("Line %d: write what %s says after the colon, e.g.  %s: Hello!"
                                      % (i + 1, m.group(2).strip(), m.group(2).strip()))
                    if _bi.len(text) >= 2 and text[0] == text[-1] == '"':
                        text = text[1:-1]
                    lit = rpy_string(text)
                    out.append(m.group(1) + (lit if who in _NARRATOR else aliases[who] + " " + lit))
                    continue
            out.append(line)
        return out, None

    def _names_in(expr):
        import ast
        try:
            tree = ast.parse(expr, mode="eval")
        except SyntaxError:
            return None
        return _bi.sorted(_bi.set(n.id for n in ast.walk(tree) if _bi.isinstance(n, ast.Name)))

    def _missing(names):
        return [n for n in names if not _bi.hasattr(renpy.store, n) and not _bi.hasattr(_bi, n)]

    def _friendly_check(block, typed=None):
        """(error or None, [warnings]) for the converted inject lines;
        messages quote the lines as typed."""
        typed = typed or block
        warns = []
        prev = None         # (index, indent, stripped) of the last line with content
        for i, line in _bi.enumerate(block):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            ts = typed[i].strip()
            here = 'Line %d  "%s"\n' % (i + 1, ts if _bi.len(ts) <= 70 else ts[:67] + "...")
            ind = _bi.len(line) - _bi.len(line.lstrip())
            opens = prev is not None and prev[2].endswith(":")
            if opens and ind <= prev[1]:
                return ('Line %d  "%s"\nends with a colon, so the lines that belong to it need 4 more '
                        'spaces in front. Example:\n    if nancy_pts >= 3:\n        Nancy: Only when the condition is true.'
                        % (prev[0] + 1, typed[prev[0]].strip())), warns
            if not opens and ind > (prev[1] if prev else 0):
                return (here + "starts with spaces, but the line before it isn't a condition (if ...:) "
                        "or a menu. Remove the spaces at the start."), warns
            prev = (i, ind, s)

            m = _re.match(r'(\$|[A-Za-z_]\w*)\s*(.*)$', s)
            word, rest = (m.group(1), m.group(2)) if m else ("", s)

            if s.startswith('"'):
                if not (_SAY_TEXT_RE.match(s) or (s.endswith(":") and _SAY_TEXT_RE.match(s[:-1]))):
                    return (here + "The text needs a quote \" at the start and one at the end. For a quote inside "
                            "the text use ' instead.\nEasier:  Narrator: your text"), warns
            elif word not in _KEYWORDS and rest.startswith('"'):
                if not _is_character(word):
                    return (here + "'%s' is not a character of the game. Write the line like  Nancy: Hello  "
                            "or use one of these: %s." % (word, _speakers_text())), warns
                if not _SAY_TEXT_RE.match(rest):
                    return (here + "The text needs a quote \" at the start and one at the end. For a quote "
                            "inside the text use ' instead.\nEasier:  Nancy: your text"), warns
            elif word in ("show", "scene"):
                parts = []
                for p in rest.split():
                    if p in ("at", "with", "behind", "onlayer", "as", "zorder", "expression", ":"):
                        break
                    parts.append(p)
                if not parts and word == "show":
                    return here + "Write the name of the picture after \"show\", e.g.  show nancy 12", warns
                if parts and not s.startswith(word + " expression"):
                    try:
                        ok = renpy.has_image(" ".join(parts))
                    except Exception:
                        ok = True
                    if not ok:
                        warns.append(here + "There is no picture called \"%s\" - typo? It would not be shown."
                                     % " ".join(parts))
            elif word in ("call", "jump"):
                target = rest.split()[0] if rest.split() else ""
                if not target:
                    return here + "Write the name of the scene (its label) after \"%s\"." % word, warns
                if not renpy.has_label(target):
                    return (here + "There is no scene (label) called \"%s\" in the game or the mod. "
                            "Scenes of the mod are labels in labels/*.rpy." % target), warns
                if word == "jump":
                    warns.append(here + "\"jump\" never comes back: the game doesn't continue after this line. "
                                 "Use \"call\" to play the scene and come back.")
            elif word in ("if", "elif", "while"):
                if not s.endswith(":"):
                    return here + "A condition needs a colon at the end, e.g.  if nancy_pts >= 3:", warns
                cond = s[_bi.len(word):-1].strip()
                names = _names_in(cond) if cond else None
                if names is None:
                    return (here + "The condition can't be read. Examples:  if nancy_pts >= 3:   "
                            "if lastname == \"Richards\":   if met_luna and not angry:"), warns
                gone = _missing(names)
                if gone:
                    warns.append(here + "%s doesn't exist in this game right now - typo? If it never exists, "
                                 "the game shows an error here." % ", ".join(gone))
            elif word == "else" or word == "menu":
                if not s.endswith(":"):
                    return here + "\"%s\" needs a colon at the end:  %s:" % (word, word), warns
            elif word == "pause":
                try:
                    if rest:
                        _bi.float(rest)
                except ValueError:
                    return here + "After \"pause\" comes the number of seconds, e.g.  pause 1.5", warns
            elif word == "$":
                try:
                    _bi.compile(rest, "<inject>", "exec")
                except SyntaxError as e:
                    return here + "This Python line can't be read (%s). Example:  $ nancy_pts += 1" % e.msg, warns
            elif word not in _KEYWORDS:
                return (here + "Ren'Py doesn't understand this line. For dialogue write who speaks, a colon "
                        "and the text:  Nancy: Hello   (or use the buttons above). For narration:  Narrator: text"), warns
        if prev is not None and prev[2].endswith(":"):
            return ('Line %d  "%s"\nends with a colon, but nothing comes after it. Add the lines that belong to it, '
                    'with 4 more spaces in front.' % (prev[0] + 1, typed[prev[0]].strip())), warns
        return None, warns

    def _parse_check(block):
        """None if `block` parses as Ren'Py statements, else the error."""
        P = renpy.parser
        try:
            saved = _bi.list(P.parse_errors)
            del P.parse_errors[:]
            try:
                src = "label icmod_inject_check:\n" + "\n".join(_indented(block, "    ")) + "\n"
                P.parse("icmod-inject.rpy", src)
                errors = _bi.list(P.parse_errors)
            finally:
                P.parse_errors[:] = saved
        except Exception as e:
            log("inject check skipped: %r", e)
            return None
        if not errors:
            return None
        msg = _bi.str(errors[0]).strip()
        msg = _ERR_RE.sub(lambda m: "Line %d: " % (_bi.int(m.group(1)) - 1), msg, count=1)
        return "Ren'Py can't read this yet:\n" + msg

    class _BlockCheck(_bi.object):
        lines = None        # what gets written (None: nothing / not valid)
        error = None
        warnings = ()
        converted = False   # some lines were written in the short form

    def rewrite_block(ctx):
        """_BlockCheck of the inject box (cached per text)."""
        import textwrap
        if ctx.block_check is not None and ctx.block_check[0] == ctx.block_text:
            return ctx.block_check[1]
        rv = _BlockCheck()
        raw = ctx.block_text.replace("\t", "    ").replace("\r", "").split("\n")
        while raw and not raw[-1].strip():
            raw.pop()
        while raw and not raw[0].strip():
            raw.pop(0)
        if not raw:
            rv.error = "Nothing to inject yet: click a button above or type a line, e.g.  Nancy: Hello"
        else:
            typed = [l.rstrip() for l in textwrap.dedent("\n".join(raw)).split("\n")]
            block, rv.error = _convert(typed)
            if block is not None:
                rv.converted = block != typed
                rv.error, rv.warnings = _friendly_check(block, typed)
                if rv.error is None:
                    rv.error = _parse_check(block)
                if rv.error is None:
                    rv.lines = block
        ctx.block_check = (ctx.block_text, rv)
        return rv

    def rewrite_add(text):
        """A button above the inject box: adds `text` as a new line."""
        ctx = RW.ctx
        if ctx is None:
            return
        cur = ctx.block_text
        if cur and not cur.endswith("\n"):
            # Keep the indentation of the current line (inside an "if").
            last = cur.split("\n")[-1]
            ind = _indent(last) if last.strip() else last
            cur += "\n" + ind
        ctx.block_text = cur + text
        renpy.restart_interaction()

    def rewrite_text_issue(ctx):
        """(error, warning) for the new text: broken {tags}, unknown [variables]."""
        t = ctx.text
        err = None
        try:
            err = renpy.check_text_tags(t)
        except Exception:
            pass
        if err:
            err = ("Problem with a {tag}: %s. Tags come in pairs:  {i}word{/i}. A single { must be "
                   "written as {{." % err)
        warn = None
        for m in _MARK_RE.finditer(t):
            if m.group(1) is None:
                continue
            try:
                renpy.substitute("[" + m.group(1) + "]", translate=False)
            except Exception:
                warn = ("[%s] doesn't exist in the game right now - typo? It would show an error. "
                        "Known: [mc], [lastname], ...  A single [ must be written as [[." % m.group(1))
                break
        # Shown in a Text (substitute False): its own {tags} would still be
        # applied - a single "{" in the message crashed the game while typing.
        return (_esc(err) if err else None), (_esc(warn) if warn else None)

    def rewrite_open_file():
        """Opens the file the save goes to (or went to) in the editor."""
        ctx = RW.ctx
        if ctx is None:
            return
        t = rewrite_target(ctx)
        real = _bi.getattr(t, "real", None)
        if not real or not _os.path.exists(real):
            renpy.notify("The file doesn't exist yet - it is created on save.")
            return
        line = _bi.getattr(t, "line", None)
        if line is None and t.kind == "add-variant":
            line = t.entry[1][1]
        if line is None and t.kind == "entry":
            a = t.before_anchor or t.after_anchor
            line = a[2][1] if a else 1
        if not renpy.launch_editor([real], line or 1):
            open_path(real)

    # ------------------------------------------------------------------ save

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
        text_err = rewrite_text_issue(ctx)[0]
        if text_err:
            renpy.notify("The new text has a problem - see the red note.")
            return
        block = None
        if ctx.inject:
            check = rewrite_block(ctx)
            if check.error:
                renpy.notify("The lines to inject have a problem - see the red note.")
                return
            block = check.lines
        same_text = new == ctx.start
        if t.kind == "variant" and same_text and not (t.cond_changed or block):
            renpy.notify("Nothing changed.")
            return
        if t.kind == "inplace" and same_text and not block:
            renpy.notify("Nothing changed.")
            return
        if t.kind in ("entry", "add-variant") and new == _core(ctx.orig) and not block:
            # `same` without a block only makes sense against a variant that
            # would otherwise replace the line here.
            if not (t.kind == "add-variant" and t.before is not None):
                renpy.notify("That's the original line - nothing to write. "
                             "(\"Inject after this line\" adds lines after it.)")
                return
        try:
            where = _WRITERS[t.kind](ctx, ctx.group, t, new, block)
        except RewriteError as e:
            renpy.notify(_bi.str(e))
            return
        except Exception as e:
            log("rewrite failed: %r", e)
            renpy.notify("Rewrite failed: %s" % (e,))
            return

        log("rewrite: %s -> %s%s", ctx.where, where, " (+%d injected lines)" % _bi.len(block) if block else "")
        RW.group = ctx.group
        RW.ctx = None
        renpy.hide_screen("icmod_rewrite")
        if block:
            # New statements need the scripts parsed again. The reload keeps
            # the game where it is: the line, then the injected lines.
            renpy.store.persistent.icmod_rw_notice = "Saved to %s - scripts reloaded" % where
            renpy.reload_script()
            return
        RT.plans.clear()
        RT.applied = None
        apply_plan(effective_mode())
        RW.notice = "Saved to %s" % where
        # Run the line again so it shows the new text.
        renpy.rollback(checkpoints=0, force=True, greedy=True)

    def _rw_notice(_name):
        p = renpy.store.persistent
        if p.icmod_rw_notice:
            msg, p.icmod_rw_notice = p.icmod_rw_notice, None
            renpy.notify(msg)
        elif RW.notice is not None:
            msg, RW.notice = RW.notice, None
            renpy.notify(msg)

    def RewriteInput():
        return _RewriteInput()

    def RewriteBlockInput():
        return _RewriteBlockInput()

    class _RewriteInput(renpy.store.InputValue):
        default = True
        editable = True
        returnable = False

        def get_text(self):
            return RW.ctx.text if RW.ctx is not None else ""

        def set_text(self, s):
            if RW.ctx is not None:
                RW.ctx.text = s
                renpy.restart_interaction()     # live preview

        def enter(self):
            rewrite_save()
            raise renpy.IgnoreEvent()

    class _RewriteBlockInput(_RewriteInput):
        default = False

        def get_text(self):
            return RW.ctx.block_text if RW.ctx is not None else ""

        def set_text(self, s):
            if RW.ctx is not None:
                RW.ctx.block_text = s
                renpy.restart_interaction()     # live check

    def group_hint(g):
        used = [MODES[k].title for k in MODE_ORDER if g in MODES[k].groups]
        return ("Saves into the map \"%s\" (maps/%s/). Used by the mode(s): %s."
                % (g, g, ", ".join(used) or "none"))

    COND_HINTS = _bi.dict((
        ("none", "The new text is used at every place where the game has exactly this line."),
        ("after", "Only where this line comes right after the line shown here. Keeps working after game updates - usually the best choice when the line exists more than once."),
        ("at", "Only at this exact place (file:line). Simple, but a game update that moves the line breaks it."),
        ("custom", "Keeps the condition as it is written in the map file."),
    ))

    renpy.config.statement_callbacks[:] = [
        cb for cb in renpy.config.statement_callbacks if not _bi.getattr(cb, "icmod_rw", False)]
    _rw_notice.icmod_rw = True
    renpy.config.statement_callbacks.append(_rw_notice)

default persistent.icmod_rw_notice = None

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

# Original / preview: [vars] and {tags} are hyperlinks with a tooltip.
style icmod_rw_marked is icmod_rw_text:
    hyperlink_functions (icmod.rw_tip_style, icmod.rw_tip_clicked, icmod.rw_tip_hovered)

style icmod_rw_var is icmod_rw_text:
    color "#ffcc33"
    hover_color "#ffffff"
    underline False
    hover_underline True

style icmod_rw_tag is icmod_rw_var:
    color "#6fb8ff"

style icmod_rw_tip is icmod_rw_small:
    color "#e8e8e8"

style icmod_rw_input is gui_text:
    size 30
    color "#ffffff"

style icmod_rw_block_input is icmod_rw_input:
    size 24

style icmod_rw_button is gui_button
style icmod_rw_button_text is gui_button_text:
    font gui.interface_text_font
    size 32

# Choices (Applies, Inject): grey, green when chosen.
style icmod_rw_choice is gui_button:
    padding (0, 2, 0, 2)
style icmod_rw_choice_text is gui_button_text:
    font gui.interface_text_font
    size 24
    idle_color "#8c8c8c"
    hover_color "#ffffff"
    selected_idle_color "#00cc99"
    selected_hover_color "#02ffbf"
    insensitive_color "#4a4a4a"

# Buttons that add a line to the inject box.
style icmod_rw_add is gui_button:
    padding (10, 2, 10, 2)
    background Solid("#ffffff0c")
    hover_background Solid("#00cc9940")
style icmod_rw_add_text is gui_button_text:
    font gui.interface_text_font
    size 22
    idle_color "#c8c8c8"
    hover_color "#ffffff"

style icmod_rw_field is default:
    xfill True
    padding (16, 10, 16, 10)
    background Solid("#ffffff10")
    hover_background Solid("#ffffff18")

screen icmod_rewrite():
    modal True
    zorder 300
    key "game_menu" action Function(icmod.rewrite_close)

    default value = icmod.RewriteInput()
    default block_value = icmod.RewriteBlockInput()
    $ ctx = icmod.RW.ctx

    if ctx is not None:
        $ target = icmod.rewrite_target(ctx)
        $ text_err, text_warn = icmod.rewrite_text_issue(ctx)

        add Solid("#000000a0")

        frame:
            xalign 0.5
            ypos 30
            xsize 1640
            padding (40, 18, 40, 18)
            background Frame(Solid("#050505f2"), 0, 0)

            vbox:
                spacing 8

                hbox:
                    xfill True
                    label _("REWRITE") style "icmod_rw_label"
                    if ctx.where:
                        text ctx.where style "icmod_rw_small" xalign 1.0 yalign 0.5

                text _("Original") style "icmod_rw_small"
                text icmod.rw_markup(ctx.orig) style "icmod_rw_marked" substitute False color "#b0b0b0"

                text _("New text  (Enter saves, Esc cancels)") style "icmod_rw_small"
                button:
                    style "icmod_rw_field"
                    key_events True
                    action value.Enable()
                    hovered Function(icmod.rw_hint, "Type the new text of the line. [mc] and the other [names] are filled in by the game; leave them as they are.", _update_screens=False)
                    unhovered Function(icmod.rw_hint, None, _update_screens=False)
                    input:
                        value value
                        style "icmod_rw_input"
                        copypaste True
                        xmaximum 1540
                if icmod.has_markup(ctx.text) and ctx.text != ctx.orig:
                    hbox:
                        spacing 16
                        text _("Preview") style "icmod_rw_small" yalign 0.5
                        text icmod.rw_markup(ctx.text) style "icmod_rw_marked" substitute False xmaximum 1440
                if text_err:
                    text text_err style "icmod_rw_small" color "#ff6060" substitute False
                elif text_warn:
                    text text_warn style "icmod_rw_small" color "#ffcc33" substitute False

                # Explanations: hovered [vars] / {tags} and buttons.
                fixed:
                    xfill True
                    ysize 54
                    add icmod.RW.tipd

                if len(ctx.groups) > 1 and target.kind != "inplace":
                    hbox:
                        spacing 24
                        style_prefix "radio"
                        text _("Map group") style "icmod_rw_small" yalign 0.5
                        for g in ctx.groups:
                            textbutton g:
                                action Function(icmod.rewrite_set_group, g)
                                selected ctx.group == g
                                hovered Function(icmod.rw_hint, icmod.group_hint(g), _update_screens=False)
                                unhovered Function(icmod.rw_hint, None, _update_screens=False)

                if target.choices:
                    hbox:
                        spacing 30
                        box_wrap True
                        text _("Applies") style "icmod_rw_small" yalign 0.5
                        for name, choice_label, ok in target.choices:
                            textbutton choice_label:
                                style "icmod_rw_choice"
                                action Function(icmod.rewrite_set_cond, name)
                                selected target.cond == name
                                sensitive ok
                                hovered Function(icmod.rw_hint, icmod.COND_HINTS.get(name, "") if ok else
                                                 "Not possible here: another version of this line already applies everywhere, it would be hidden.",
                                                 _update_screens=False)
                                unhovered Function(icmod.rw_hint, None, _update_screens=False)

                if target.kind is not None:
                    hbox:
                        spacing 30
                        textbutton _("Inject after this line"):
                            style "icmod_rw_choice"
                            action [Function(icmod.rewrite_toggle_inject),
                                    If(ctx.inject, NullAction(), block_value.Enable())]
                            selected ctx.inject
                            hovered Function(icmod.rw_hint, "Adds new lines that play after this one: dialogue, pictures, a scene... The line itself can stay as it is or change too.", _update_screens=False)
                            unhovered Function(icmod.rw_hint, None, _update_screens=False)
                        if ctx.inject:
                            text (_("Added after the lines this line already injects.") if target.has_block else
                                  _("Inserted after the line in its file.") if target.kind == "inplace" else
                                  _("Plays after this line, then the game goes on as before.")):
                                style "icmod_rw_small"
                                yalign 0.5

                if ctx.inject:
                    $ check = icmod.rewrite_block(ctx)
                    text _("What should happen after this line? One thing per line - click a button to add one, then type. Dialogue: who speaks, a colon, the text (Nancy: Hello). Shift+Enter: new line."):
                        style "icmod_rw_small"
                        substitute False
                    hbox:
                        spacing 22
                        box_wrap True
                        for var, name in icmod.SPEAKERS:
                            textbutton name:
                                style "icmod_rw_add"
                                action [Function(icmod.rewrite_add, name + ": "), block_value.Enable()]
                                hovered Function(icmod.rw_hint, "Adds a line %s says. Type the text after the colon. (Written into the file as  %s \"...\")" % (name, var) if var != "mct" else "Adds a thought of the MC (shown in brackets). Type it after the colon.", _update_screens=False)
                                unhovered Function(icmod.rw_hint, None, _update_screens=False)
                        for name, add, hint in icmod.INJECT_TEMPLATES:
                            textbutton name:
                                style "icmod_rw_add"
                                action [Function(icmod.rewrite_add, add), block_value.Enable()]
                                hovered Function(icmod.rw_hint, hint, _update_screens=False)
                                unhovered Function(icmod.rw_hint, None, _update_screens=False)
                    button:
                        style "icmod_rw_field"
                        key_events True
                        action block_value.Enable()
                        yminimum 110
                        input:
                            value block_value
                            style "icmod_rw_block_input"
                            multiline True
                            copypaste True
                            xmaximum 1540
                    if check.error:
                        if ctx.block_text.strip():
                            text icmod.rw_plain(check.error) style "icmod_rw_small" color "#ff6060" substitute False
                    else:
                        text (_("Ready: %d line(s) will play after this line.") % len(check.lines)) style "icmod_rw_small" color "#00cc99"
                        if check.converted:
                            text icmod.rw_plain(_("Written into the file as:  ") + "   |   ".join(check.lines)) style "icmod_rw_small" substitute False
                    for w in check.warnings[:2]:
                        text icmod.rw_plain("Note: " + w) style "icmod_rw_small" color "#ffcc33" substitute False

                if target.error:
                    text icmod.rw_plain(target.error) style "icmod_rw_small" color "#ff6060" substitute False
                else:
                    text icmod.rw_plain(_("Saves to: ") + target.where) style "icmod_rw_small" color "#00cc99" substitute False
                    if target.note:
                        text icmod.rw_plain(target.note) style "icmod_rw_small" substitute False

                hbox:
                    xfill True
                    textbutton _("Open file"):
                        style "icmod_rw_button"
                        action Function(icmod.rewrite_open_file)
                        sensitive not target.error
                        hovered Function(icmod.rw_hint, "Opens the map file at this place in your text editor - for longer scenes.", _update_screens=False)
                        unhovered Function(icmod.rw_hint, None, _update_screens=False)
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
