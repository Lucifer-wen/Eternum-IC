#!/usr/bin/env python3
"""
Converts the replacement maps of the old single-file mod (IncestMod.rpy, mod
version 1.x) into the `icmod map` files of Eternum-IC 2.

    git show main:IncestMod.rpy > old.rpy
    python tools/convert_legacy_maps.py old.rpy maps/

Writes maps/<group>/chNN.rpy (one file per game version section) and keeps
every comment.

It never guesses: an entry that can't be carried over with exactly the same
behaviour is left in the file as commented-out original, marked
`# NOT CONVERTED: <reason>`, and listed at the end (exit code 1). If a map
can't be read at all, nothing is written (exit code 2).

Needs Python 3.8+.
"""

import argparse
import ast
import io
import os
import re
import sys
from collections import OrderedDict

# old dict name -> new group
GROUPS = OrderedDict([
    ("mom_map", "mom"),
    ("annie_sister_map", "sister_full"),
    ("annie_only_sister_map", "sister"),
    ("annie_half_sister_map", "half_sister"),
    ("annie_aunt_map", "aunt"),
])

GROUP_TITLES = {
    "mom": "Nancy as Mom, Penelope and Dalia as older sisters",
    "sister_full": "Annie as sister - used by Full Incest (on top of `mom`)",
    "sister": "Annie as sister - used by \"Annie as Sister\" alone",
    "half_sister": "Annie as half-sister - used by Mom + Half-Sister (on top of `mom`)",
    "aunt": "Nancy as aunt, Penelope and Dalia as cousins, Annie as stepsister",
}

CHAPTER_RE = re.compile(r"#\s*v0\.(\d+)\s+script(\d*)\.rpy", re.I)

warnings = []      # converted, but worth a look
failures = []      # NOT converted - left as commented-out original


class NotConvertible(Exception):
    """An entry that cannot be converted without changing what it does."""


def warn(where, msg):
    warnings.append("%s: %s" % (where, msg))


# --------------------------------------------------------------- literals

def rpy_string(s):
    """A Ren'Py string literal that the lexer turns back into exactly `s`."""
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            out.append("\\\\")
        elif c == '"':
            out.append('\\"')
        elif c == "\n":
            out.append("\\n")
        elif c == " ":
            j = i
            while j < len(s) and s[j] == " ":
                j += 1
            out.append(" " + "\\ " * (j - i - 1))
            i = j
            continue
        else:
            out.append(c)
        i += 1
    return '"' + "".join(out) + '"'


# ------------------------------------------------------- old entry format

def literal(node):
    try:
        return ast.literal_eval(node)
    except Exception:
        raise NotConvertible("not a plain literal")


def split_alternatives(value):
    """Old rule: a list/tuple whose first item is a list/tuple = variants."""
    if isinstance(value, (list, tuple)) and value and isinstance(value[0], (list, tuple)):
        return list(value)
    return [value]


def extract(alt):
    """Mirror of the old _im_extract_entry: (text, spec, injections)."""
    if isinstance(alt, str):
        return alt, None, []
    if not isinstance(alt, (list, tuple)) or not alt or not isinstance(alt[0], str):
        raise NotConvertible("variant %r has no text" % (alt,))
    text, spec, inj = alt[0], None, []
    for item in alt[1:]:
        if isinstance(item, bool):
            continue
        if isinstance(item, int):
            if spec is None:
                spec = item
        elif isinstance(item, dict):
            if spec is None:
                spec = item
        elif isinstance(item, str):
            if spec is None and ":" in item:
                spec = item
            else:
                inj.append(item)
        elif isinstance(item, (list, tuple)):
            inj.extend(x for x in item if isinstance(x, str))
    return text, spec, inj


def spec_words(spec):
    """Old specifier -> (at-list, after-list)."""
    if spec is None:
        return [], []
    if isinstance(spec, int):
        return [str(spec)], []
    if isinstance(spec, dict):
        after = spec.get("after")
        if isinstance(after, str):
            after = [after]
        if not after or not all(isinstance(a, str) for a in after):
            raise NotConvertible("context specifier %r is not {'after': text}" % (spec,))
        return [], list(after)
    s = str(spec).strip()
    if re.fullmatch(r"[A-Za-z_][\w\-]*:\d+|\d+", s):
        return [s], []
    raise NotConvertible("place specifier %r is not FILE:LINE or LINE" % s)


_WITH_RE = re.compile(r"\s+with\s+(\w+)\s*$", re.I)
_SAY_RE = re.compile(r"^(\w+)\s+[\"'](.+)[\"']$", re.S)


def injection_lines(inj, where):
    """Old injection strings -> Ren'Py statements."""
    out = []
    for raw in inj:
        s = raw.strip()
        trans = None
        m = _WITH_RE.search(s)
        if m:
            trans = m.group(1)
            s = s[:m.start()].strip()
        low = s.lower()
        if low.startswith(("show ", "hide ", "scene ")):
            out.append(s + (" with " + trans if trans else ""))
        elif low.startswith(("play ", "queue ", "stop ")):
            out.append(s)
            if trans:
                out.append("with " + trans)
        else:
            m = _SAY_RE.match(s)
            if m:
                out.append("%s %s%s" % (m.group(1), rpy_string(m.group(2)),
                                         " with " + trans if trans else ""))
            else:
                # The old mod silently skipped these, so skipping keeps behaviour.
                warn(where, "injection %r was ignored by the old mod; kept as comment" % raw)
                out.append("# (ignored by the old mod) " + raw)
    return out


def convert_entry(key, value, where):
    """Returns the lines (indented 4) of one `"old": variants` entry."""
    variants = []
    for alt in split_alternatives(value):
        text, spec, inj = extract(alt)
        at, after = spec_words(spec)
        variants.append([text, at, after, injection_lines(inj, where)])

    if not variants:
        raise NotConvertible("no variants")

    # Merge variants that differ only in their `at` places
    # (the old maps repeat them for base game / Bonus Mod / Multi-Mod).
    merged = []
    for v in variants:
        for m in merged:
            if (m[1] and v[1] and not m[2] and not v[2]
                    and m[0] == v[0] and m[3] == v[3]):
                m[1] = m[1] + [a for a in v[1] if a not in m[1]]
                break
        else:
            merged.append(v)

    # A variant without conditions fits everywhere -> everything after it is
    # dead. Same as in the old mod, so it is converted as is, but reported.
    for i, v in enumerate(merged[:-1]):
        if not v[1] and not v[2]:
            warn(where, "variant %d has no place and hides the ones after it" % (i + 1))
            break

    lines = ["    %s:" % rpy_string(key)]
    for text, at, after, block in merged:
        line = "        " + rpy_string(text)
        if at:
            line += " at " + " or ".join(at)
        if after:
            line += " after " + " or ".join(rpy_string(a) for a in after)
        if block:
            lines.append(line + ":")
            lines.extend("            " + b for b in block)
        else:
            lines.append(line)
    return lines


# ------------------------------------------------------------- file split

class MapUnreadable(Exception):
    pass


def find_dict(lines, name):
    start = None
    for i, l in enumerate(lines):
        if re.match(r"^    %s\s*=\s*\{\s*$" % re.escape(name), l):
            start = i
            break
    if start is None:
        raise MapUnreadable("`%s = {` not found" % name)
    for j in range(start + 1, len(lines)):
        if re.match(r"^    \}\s*$", lines[j]):
            return start, j
    raise MapUnreadable("end of %s not found" % name)


def convert_map(lines, name, group):
    start, end = find_dict(lines, name)
    body = lines[start + 1:end]
    src = "{\n" + "\n".join(body) + "\n}\n"
    try:
        tree = ast.parse(src, mode="eval").body
    except SyntaxError as e:
        raise MapUnreadable("%s is not valid Python: %s" % (name, e))
    if not isinstance(tree, ast.Dict):
        raise MapUnreadable("%s is not a dict" % name)
    # body line k (0-based) is src line k + 2

    entries = []
    for k, v in zip(tree.keys, tree.values):
        if k is None:
            raise MapUnreadable("%s uses **unpacking" % name)
        entries.append((k.lineno - 2, v.end_lineno - 2, k, v))

    chapters = OrderedDict()      # "chNN" -> list of output lines
    current = "ch00"
    chapters[current] = []
    pos = 0
    count = 0

    def emit_comment(raw):
        stripped = raw.strip()
        out = chapters[current]
        if not stripped:
            if out and out[-1] != "":
                out.append("")
        else:
            out.append("    " + stripped)

    for first, last, knode, vnode in entries:
        for raw in body[pos:first]:
            m = CHAPTER_RE.search(raw)
            if m:
                current = "ch%02d" % int(m.group(1))
                chapters.setdefault(current, [])
            emit_comment(raw)
        where = "%s, old line %d" % (name, start + 2 + first)
        try:
            key = literal(knode)
            if not isinstance(key, str):
                raise NotConvertible("original line is not a string")
            converted = convert_entry(key, literal(vnode), where)
        except NotConvertible as e:
            # Never guess: keep the original, commented out, and report it.
            failures.append("%s: %s" % (where, e))
            out = chapters[current]
            out.append("    # NOT CONVERTED: %s" % e)
            out.append("    # Original entry (old format), convert by hand:")
            out.extend("    # " + raw.strip() for raw in body[first:last + 1])
        else:
            # Comments inside the entry (e.g. "# Bonus Mod") go above it.
            for raw in body[first + 1:last]:
                if raw.strip().startswith("#"):
                    chapters[current].append("    " + raw.strip())
            chapters[current].extend(converted)
            count += 1
        pos = last + 1
    for raw in body[pos:]:
        emit_comment(raw)
    return chapters, count


def render_group(group, chapters):
    """-> list of (filename, text)."""
    preamble = chapters.pop("ch00", [])
    files = []
    for idx, (ch, body) in enumerate(chapters.items()):
        while body and body[0] == "":
            body.pop(0)
        while body and body[-1] == "":
            body.pop()
        head = [
            "#" * 80,
            "# Eternum-IC map  ·  group `%s`  ·  %s" % (group, ch),
            "# %s" % GROUP_TITLES.get(group, group),
            "# Format: see core/syntax.rpy",
            "#" * 80,
            "",
            "icmod map %s:" % group,
            "",
        ]
        if idx == 0 and preamble:
            head += [l for l in preamble if l.strip()] + [""]
        files.append((ch + ".rpy", "\n".join(head + body) + "\n"))
    return files


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("legacy", help="old IncestMod.rpy")
    ap.add_argument("outdir", help="maps/ folder to write into")
    args = ap.parse_args()

    try:
        with io.open(args.legacy, encoding="utf-8-sig") as f:
            lines = f.read().splitlines()
    except (OSError, UnicodeDecodeError) as e:
        print("CANNOT CONVERT: %s" % e)
        return 2

    # Convert everything in memory first; nothing is written if a map can't be read.
    results = []
    for name, group in GROUPS.items():
        try:
            chapters, count = convert_map(lines, name, group)
        except MapUnreadable as e:
            print("CANNOT CONVERT: %s" % e)
            print("Nothing was written.")
            return 2
        results.append((name, group, render_group(group, chapters), count))

    total = 0
    for name, group, files, count in results:
        gdir = os.path.join(args.outdir, group)
        os.makedirs(gdir, exist_ok=True)
        for fn, text in files:
            with io.open(os.path.join(gdir, fn), "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        total += count
        print("%-22s -> %-12s %4d entries in %d files" % (name, group, count, len(files)))
    print("total: %d entries converted" % total)

    if warnings:
        print("\n%d notes (converted, please check):" % len(warnings))
        for w in warnings:
            print("  " + w)
    if failures:
        print("\n%d entries could NOT be converted (left commented out, marked NOT CONVERTED):"
              % len(failures))
        for f in failures:
            print("  " + f)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
