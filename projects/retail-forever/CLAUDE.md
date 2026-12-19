# Retail Forever — project root

A storyline-level journey guide through the old world, narrated by **the Guide**, an
artifact made to guide travellers. Addon folder `RetailForever/`, capture short name `rf`.

## Documents

- **`README.md`** — the design, the Guide (voice, writing rules, samples), the
  data model.
- **`backlog.md`** — `## Now` / `## Next` / open game-fact questions.

## How it ships — no repo, no releases

Tracked in **this** repo (not a gitignored sub-repo). Deploy is a directory copy:

```bash
projects/retail-forever/deploy.sh      # luacheck, then mirror RetailForever/ into AddOns
```

then `/reload` in game. Read captures with `uv run python -m wowkb.capture rf <stream>`
from `tools/`, and every character's journal with `… rf --journal`. SavedVariables only
flush on `/reload` or logout. Pure-logic tests: `busted tests/` from this folder.
The route's prose is `route/alliance.toml`; `python3 tool/gen_route.py` turns it into
`RetailForever/Route.lua`, which is generated and never hand-edited.

## Rules

- **Addon code follows the `wow-developer` skill and its house rules** — load it before
  writing Lua here.
- **The Guide's voice and length limits are in `README.md` § The narrator.** Anyone
  writing route prose reads that first.
- **Game facts used by the route** (zone ranges, boat routes, storyline achievements) go
  to the game KB under `knowledge/`, with front matter, not into this folder's prose.
