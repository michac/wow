#!/usr/bin/env python3
"""`Suggest.lua`'s vocabulary -> `addon/docs/rule-language.md`, the published reference.

WHY THIS EXISTS, twice over.

`rule-language.md` at this project's root is a DESIGN RECORD -- it describes sections that
were never built and argues with itself about the ones that were, and it says so at the top.
Pointing a stranger's `## X-Website` at it would publish the wrong document. The addon repo is
public, so the player-facing copy lives there and this is what fills it.

And it is emitted rather than written, for the reason `gen_profiles.py` exists: a hand-kept
second copy of the vocabulary drifts the moment one side is edited, and a stale reference is
not a broken reference, so nothing says a word. The words, the bowl each belongs to and the
one-line gloss all come out of the tables `/sg help rules` prints from, so the page and the
addon cannot disagree about what a rule may say.

    uv --directory tools run python ../projects/smart-glo/tool/gen_rule_doc.py [--check]

`--check` writes nothing and exits 1 if the published page is out of date -- the release gate.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ADDON = ROOT / "addon" / "SmartGlo"
OUT = ROOT / "addon" / "docs" / "rule-language.md"

# The addon's load-time client dependencies, stubbed to the shape the load path uses. Nothing
# below `Suggest.lua` is evaluated: building the vocabulary touches no frame and no `C_*` call.
DRIVER = r"""
local dir = ...
local ns = {}
function CreateFrame()
  return { RegisterEvent = function() end, SetScript = function() end }
end
ns.RegisterCommand = function() end
ns.Print = function() end
ns.Printf = function() end
ns.Look = { IsColor = function() return true end, Names = function()
  return { "white", "yellow", "red", "green", "blue", "purple", "orange", "cyan" }
end }

for _, file in ipairs({ "Symbols.lua", "Names.lua", "Rules.lua", "Parse.lua", "Suggest.lua" }) do
  local chunk, why = loadfile(dir .. "/" .. file)
  if chunk == nil then error(why) end
  chunk("SmartGlo", ns)
end

local vocab = ns.Suggest.Vocabulary()
local out = {}
local function w(line) out[#out + 1] = line end

w("# The Smart Glo rule language")
w("")
w("A rule set is lines. Everything below is emitted from the addon itself, so this page and")
w("`/sg help rules` cannot describe different languages.")
w("")
w("```")
w("spec demonology")
w("glow \"tyrant window\"")
w("  on summon_demonic_tyrant")
w("  when ready(hand_of_guldan) and soul_shards >= 3")
w("  color orange")
w("```")
w("")
w("## The two bowls")
w("")
w("`when` and `bind` are not two ways of writing one thing. **`when` holds facts the addon")
w("can read**, as many as you like. **`bind` holds the one fact it cannot** -- a value the")
w("client evaluates and never shows us, which is why a glow may spend exactly one. A term in")
w("the wrong bowl is refused by name rather than accepted and left never firing.")
w("")

local ORDER = { "heads", "calls", "secondary", "operators", "suffixes", "primary" }
local TITLE = {
  heads = "Line keywords", calls = "Calls", secondary = "Secondary resources",
  operators = "Joining facts", suffixes = "Sealed suffixes", primary = "Primary resources",
}
for _, key in ipairs(ORDER) do
  local group = vocab[key]
  w(("## %s"):format(TITLE[key]))
  w("")
  w(("*%s.*"):format(group.blurb))
  if group.bowl ~= nil then
    w("")
    w(("Bowl: `%s`."):format(group.bowl))
  end
  w("")
  local glossed = false
  for _, word in ipairs(group.words) do
    local gloss = ns.Suggest.TERMS[word] or ns.Suggest.TERMS[string.gsub(word, "%%$", "")]
    if gloss ~= nil then
      w(("- `%s` -- %s."):format(word, gloss))
      glossed = true
    end
  end
  if not glossed then
    local quoted = {}
    for _, word in ipairs(group.words) do quoted[#quoted + 1] = "`" .. word .. "`" end
    w("- " .. table.concat(quoted, " · "))
  end
  w("")
end

w("## Bind forms")
w("")
w("```")
w(ns.Parse.BIND_FORMS)
w("```")
w("")
w("## Names")
w("")
w("A bare name resolves in whatever `spec` is above it. `/sg names <spec> <prefix>` lists")
w("what a spec calls things, the rule box completes one with Tab, and hovering a completion")
w("row shows the spell under the name the game gives it.")
w("")
w("An `aura()` term reads through a **Cooldown Manager row**. Without one it reads `?`")
w("forever and the glow stays dark -- deliberately, because a glow that cannot know is worse")
w("lit than dark. `/sg why` names the row that is missing.")
w("")

io.write(table.concat(out, "\n"), "\n")
"""


def emit():
    lua = shutil.which("lua5.1") or shutil.which("lua")
    if lua is None:
        sys.exit("lua5.1 is not on PATH -- the page is emitted by running the addon's own tables.")
    with tempfile.NamedTemporaryFile("w", suffix=".lua", delete=False) as fh:
        fh.write(DRIVER)
        driver = fh.name
    try:
        run = subprocess.run([lua, driver, str(ADDON)], capture_output=True, text=True, timeout=60)
    finally:
        Path(driver).unlink(missing_ok=True)
    if run.returncode != 0:
        sys.exit("driver failed: " + run.stderr.strip())
    return run.stdout


def main():
    check = "--check" in sys.argv
    body = emit()
    current = OUT.read_text() if OUT.exists() else None
    if current == body:
        print(f"{OUT.relative_to(ROOT)} is up to date.")
        return 0
    if check:
        print(f"{OUT.relative_to(ROOT)} is out of date -- run gen_rule_doc.py.")
        return 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(body)
    print(f"wrote {OUT.relative_to(ROOT)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
