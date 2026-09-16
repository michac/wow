#!/usr/bin/env python3
"""`rules/*.sg` -> the `glows` block of each profile in `addon/SmartGlo/Profiles.lua`.

WHY THIS EXISTS. `Profiles.lua` and `rules/*.sg` were twins with no emitter between them:
the `.sg` file was authored, reviewed and checked, and then the same rules were re-typed by
hand into Lua. They drifted immediately and silently -- the addon shipped an 18-glow
Demonology and a 15-glow Retribution for two sessions after both were rewritten, and nothing
said so, because a stale twin is not a broken twin. Everything the checker gives you was
being spent on a file that was not the one flying.

⚠ It rewrites ONE BLOCK per profile and nothing else. `label`, `spec`, `hero` and every
comment outside a `glows = { ... }` are hand-maintained and are left exactly as found -- so
is the whole `demonology` starter profile, which has no `.sg` and is matched by no rule file.
The join is the filename: `rules/<key>.sg` fills `Profiles.list["<key>"]`, and a rule file
naming a profile the Lua does not have is an error rather than a new entry, because inventing
a profile means inventing the `label`/`spec`/`hero` this file deliberately does not own.

⚠ Comments INSIDE a glows block do not survive, and must not be written there. The `.sg` file
is where a glow's reasoning belongs; it is the reviewed copy and the one with line numbers in
the prose. Anything found in a block being replaced is reported by name so it can be moved
first rather than discovered missing later.

    uv --directory tools run python ../projects/smart-glo/tool/gen_profiles.py [--check]

`--check` writes nothing and exits 1 if any block is out of date -- the CI gate, and the
answer to "is what the addon ships still what the rules say".
"""

import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))

from wowkb import smartglo  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULES = ROOT / "rules"
PROFILES = ROOT / "addon" / "SmartGlo" / "Profiles.lua"

# The width a rendered node is allowed to reach before it breaks across lines. 92 is where the
# hand-written file sat, and matching it is what keeps the first generated diff to the glows
# that actually changed rather than to every line in the file.
WRAP = 92


def lua_scalar(v):
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, str):
        return '"%s"' % v.replace("\\", "\\\\").replace('"', '\\"')
    if isinstance(v, float):
        # 2.0 is written `2` -- a seconds threshold is read by a human before it is read by Lua.
        return str(int(v)) if v == int(v) else repr(v)
    return str(v)


def render(node, indent):
    """One AST node as Lua, inline when it fits and broken when it does not.

    `t` leads because it is what the reader dispatches on, and `terms`/`term` trail because
    they are the part that recurses -- so a broken node reads as a header and its children."""
    if not isinstance(node, dict):
        return lua_scalar(node)
    keys = [k for k in ("t", "family") if k in node]
    keys += [k for k in node if k not in ("t", "family", "terms", "term")]
    keys += [k for k in ("terms", "term") if k in node]

    flat = []
    for k in keys:
        v = node[k]
        if k == "terms":
            flat.append("terms = { %s }" % ", ".join(render(t, 0) for t in v))
        else:
            flat.append("%s = %s" % (k, render(v, 0)))
    one = "{ %s }" % ", ".join(flat)
    if indent + len(one) <= WRAP or "terms" not in node:
        return one

    pad = " " * (indent + 4)
    head = ", ".join(f for f, k in zip(flat, keys) if k != "terms")
    lines = ["{ %s, terms = {" % head]
    for t in node["terms"]:
        lines.append("%s%s," % (pad, render(t, indent + 4)))
    lines.append("%s} }" % (" " * (indent + 2)))
    return "\n".join(lines)


def render_glows(glows, indent=4):
    """The `glows = { ... }` block, including its own opening and closing lines."""
    pad = " " * indent
    out = ["%sglows = {" % pad]
    for g in glows:
        out.append("%s  {" % pad)
        out.append('%s    name = %s,' % (pad, lua_scalar(g["name"])))
        out.append("%s    subject = %d," % (pad, g["subject"]))
        for key in ("when", "bind"):
            if g.get(key) is not None:
                col = indent + 4 + len(key) + 3
                out.append("%s    %s = %s," % (pad, key, render(g[key], col)))
        if g.get("color"):
            out.append("%s    color = %s," % (pad, lua_scalar(g["color"])))
        if g.get("urgent"):
            out.append("%s    urgent = true," % pad)
        out.append("%s  }," % pad)
    out.append("%s}," % pad)
    return "\n".join(out)


def find_block(text, key):
    """The span of `glows = { ... }` inside `Profiles.list["<key>"]`, by brace counting.

    A regex cannot do this: the block is full of braces and the closing one is only
    identifiable by depth. Counting ignores braces inside strings, which a glow `name`
    routinely has (`Grimoire: Imp Lord`), and there are no comments inside a block to skip --
    the docstring says why, and `orphan_comments` is what enforces it."""
    start = text.index('["%s"] = {' % key)
    g = text.index("glows = {", start)
    line_start = text.rindex("\n", 0, g) + 1
    depth, i, in_str = 0, g + len("glows = ") , False
    while i < len(text):
        c = text[i]
        if in_str:
            if c == "\\":
                i += 2
                continue
            if c == '"':
                in_str = False
        elif c == '"':
            in_str = True
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                end = text.index("\n", i) + 1
                return line_start, end
        i += 1
    raise SystemExit("unterminated glows block for %s" % key)


def orphan_comments(block, key):
    return [l.strip() for l in block.splitlines() if l.strip().startswith("--")]


def main():
    check = "--check" in sys.argv
    text = io.open(PROFILES, encoding="utf-8").read()
    original = text
    changed, notes = [], []

    for path in sorted(RULES.glob("*.sg")):
        key = path.stem
        if '["%s"] = {' % key not in text:
            raise SystemExit(
                "%s names no profile in Profiles.lua. Add the entry by hand (label, spec, "
                "hero) -- this tool fills glows and nothing else." % path.name)
        glows = smartglo.parse(io.open(path, encoding="utf-8").read())
        start, end = find_block(text, key)
        old = text[start:end]
        for c in orphan_comments(old, key):
            notes.append("%s: comment dropped -- move it to %s: %s" % (key, path.name, c[:60]))
        new = render_glows(glows) + "\n"
        if old != new:
            changed.append("%s (%d glows)" % (key, len(glows)))
            text = text[:start] + new + text[end:]

    for n in notes:
        print("  !", n)
    if not changed:
        print("Profiles.lua is up to date with rules/ (%d profiles)." % len(list(RULES.glob("*.sg"))))
        return 0
    if check:
        print("Profiles.lua is STALE: " + ", ".join(changed))
        print("run `gen_profiles.py` -- the addon ships what this file says, not what rules/ says.")
        return 1
    io.open(PROFILES, "w", encoding="utf-8").write(text)
    print("rewrote %d block(s): %s" % (len(changed), ", ".join(changed)))
    print("  %d lines -> %d" % (original.count("\n"), text.count("\n")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
