################################################################################
# Eternum-IC translation extractor  (developer tool)
#
# Collects every string the mod can put on screen and writes a JSON template to
#     <mod>/tl/<language>/dialogue.json
#
# Run it from the console (Shift+O):
#     im_tl_extract("<language>")                     # mod strings only
#     im_tl_extract("<language>", include_base=True)  # + the whole base game
#
# The strings come straight from the patcher's plans (core/patcher.rpy): for
# every mode, exactly the text the AST carries while that mode is active. That
# is the form renpy.substitute() looks up in the string table. [mc] and
# [lastname] stay unresolved: Ren'Py interpolates them after the lookup, which
# keeps the translation independent of the player's name.
################################################################################

init -900 python:
    import json as _im_tlx_json
    import os as _im_tlx_os
    import builtins as _im_bi

    def _im_tlx_forms(s):
        """
        `s` plus its forms without Multi-Mod / Bonus Mod tags. Which form is
        on screen depends on the mods installed; listing all of them makes the
        file work for every combination.
        """
        if not isinstance(s, _im_bi.str) or not s.strip():
            return []
        out = [s]
        for f in (icmod.strip_mm, lambda t: icmod.BONUS_RE.sub("", t)):
            for existing in list(out):
                v = f(existing).strip()
                if v and v not in out:
                    out.append(v)
        return out

    def _im_tlx_is_mod_file(filename):
        fn = (filename or "").replace("\\", "/")
        root = icmod.ROOT.strip("/")
        return fn.startswith(root + "/") or ("/%s/" % root) in fn

    def _im_tlx_collect(include_base=False):
        """Ordered list of strings that belong in the mod's file."""
        scan = icmod._scan()

        # What the unmodded game shows: the base translation's job.
        base = []
        base_set = set()
        for kind, node, i, text, short, line, prev, is_mc in scan.lines:
            if not _im_tlx_is_mod_file(node.filename) and text not in base_set:
                base_set.add(text)
                base.append(text)
        for msg, text, is_mc in scan.msgs:
            if text not in base_set:
                base_set.add(text)
                base.append(text)

        ordered = []
        seen = set()

        def add(s):
            for f in _im_tlx_forms(s):
                if f in seen or ((not include_base) and f in base_set):
                    continue
                seen.add(f)
                ordered.append(f)

        # The mod's own UI.
        add(icmod.OPTIN_QUESTION)
        for key in icmod.MODE_ORDER:
            add(icmod.MODES[key].choice)
            add(icmod.MODES[key].title)

        # Every line as it reads in every mode. Plans are built as if Multi-Mod
        # and Bonus Mod were installed, so their tags survive; _im_tlx_forms()
        # adds the stripped forms. These plans are throw-away (not cached).
        flags = (icmod.HAS_MULTIMOD, icmod.HAS_BONUSMOD)
        icmod.HAS_MULTIMOD = icmod.HAS_BONUSMOD = True
        try:
            plans = [icmod._build_plan(icmod.MODES[k]) for k in icmod.MODE_ORDER]
        finally:
            icmod.HAS_MULTIMOD, icmod.HAS_BONUSMOD = flags
        for plan in plans:
            for kind, node, i, text, short, line, prev, is_mc in scan.lines:
                if kind == "say":
                    add(plan.say.get(node, text))
                else:
                    items = plan.menu.get(node)
                    add(items[i][0] if items else text)
            for msg, text, is_mc in scan.msgs:
                add(plan.msg.get(msg, text))

        # Follow-up blocks (not part of the scan: they are never replaced).
        def visit(n):
            if isinstance(n, renpy.ast.Say) and isinstance(n.what, _im_bi.str):
                add(n.what)
            elif isinstance(n, renpy.ast.Menu):
                for label, _c, _b in n.items:
                    if label:
                        add(label)
        for sp in icmod.FOLLOW_UPS:
            for n in sp.block:
                n.get_children(visit)

        if include_base:
            for s in base:
                add(s)

        return ordered, base

    def im_tl_extract(language="German", include_base=False, filename=None):
        """
        Writes <mod>/tl/<language>/dialogue.json, keeping translations that are
        already in the file. Returns a short summary string.
        """
        base_dir = _im_tl_dir()
        if base_dir is None:
            return "Eternum-IC tl: mod tl/ directory not found."

        langdir = _im_tlx_os.path.join(base_dir, language)
        try:
            _im_tlx_os.makedirs(langdir, exist_ok=True)
        except Exception as e:
            return "Eternum-IC tl: cannot create %s: %r" % (langdir, e)

        if filename is None:
            filename = "base_dialogue.json" if include_base else "dialogue.json"
        path = _im_tlx_os.path.join(langdir, filename)

        # Keep whatever has been translated already.
        existing = {}
        if _im_tlx_os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    existing = _im_tlx_json.load(f) or {}
            except Exception as e:
                return ("Eternum-IC tl: %s exists but is unreadable (%r) -- "
                        "refusing to overwrite." % (path, e))

        applied = icmod.RT.applied
        try:
            ordered, base_strings = _im_tlx_collect(include_base=include_base)
        finally:
            # get_plan() doesn't touch the AST, but be explicit about it.
            if applied is not None:
                icmod.apply_plan(applied)

        out = {}
        translated = 0
        for s in ordered:
            old = existing.get(s, "")
            if not isinstance(old, _im_bi.str):
                old = ""
            if old:
                translated += 1
            out[s] = old

        # Translations whose English line the mod no longer shows are never
        # thrown away: they go to stale.json (merged with earlier runs), so
        # they can be reused for reworded lines.
        stale = dict(
            (k, v) for k, v in existing.items()
            if not k.startswith("_") and k not in out and v
        )
        stale_path = _im_tlx_os.path.join(langdir, "stale.json")
        if stale:
            try:
                if _im_tlx_os.path.exists(stale_path):
                    with open(stale_path, "r", encoding="utf-8") as f:
                        merged = _im_tlx_json.load(f) or {}
                    merged.update(stale)
                    stale = merged
                with open(stale_path, "w", encoding="utf-8") as f:
                    _im_tlx_json.dump(stale, f, ensure_ascii=False, indent=2)
                    f.write("\n")
            except Exception as e:
                return ("Eternum-IC tl: cannot save stale translations to %s (%r) -- "
                        "%s left untouched." % (stale_path, e, path))

        try:
            with open(path, "w", encoding="utf-8") as f:
                _im_tlx_json.dump(out, f, ensure_ascii=False, indent=2)
                f.write("\n")
        except Exception as e:
            return "Eternum-IC tl: cannot write %s: %r" % (path, e)

        msg = (
            "Eternum-IC tl: wrote %d strings to %s (%d already translated, "
            "%d base-game lines skipped, %d no longer used -> stale.json)."
            % (len(out), path, translated, len(base_strings), len(stale))
        )
        _im_tl_log(msg)
        return msg
