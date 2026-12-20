# WoW Q&A Agent Workspace

This repo is a knowledge base + ingestion toolkit for answering World of
Warcraft questions **reliably**. Scope: **Retail, Midnight expansion only**
(no Classic, no leveling-era content unless asked historically).

## Git workflow

Single dev, single line of history. The rule is **no branch without a way back
to `main`**:

- **Ad-hoc work stays on the checked-out branch**, even if that's `main`. Starting
  a task is not a reason to `git checkout -b`, switch branches, or open a PR. This
  overrides any default to "branch first".
- **A branch may exist only inside a workflow that lands it.** Two do:
  - **`/spinoff`** (one task at a time): an `issue-<n>` branch + worktree
    (`../wow-wt-<n>`) from local `main`, worked by a background session I can attach
    to from `claude agents`. It never touches the main checkout; it reports ready and
    waits. **The main session lands it** (`/spinoffs`): reviews the diff, and on my
    say-so fast-forwards `main` (`merge --ff-only`) and cleans up. Rules:
    `.claude/spinoff-brief.md`; tool: `wowkb.spinoff`.
  - **`/gh-coordinate`** (a batch) in `direct` mode: the same branch and worktree
    names, forked from `origin/main`, fast-forwarded onto `main` when I say land.

  Neither kind of session ever creates a second branch, and landing never pushes.
- **Anything else is ask-first:** a branch outside such a workflow, a PR, a merge
  commit, a force-push. Never silently start working off a branch you created.

**Don't mother-hen the git state.** This is a scratch-history repo; uncommitted
work sitting in the tree is the normal resting state, not a problem to flag.
Commit and push **only when asked** — do not offer to commit, do not append
"(not pushed)" / "changes are uncommitted" / "want me to commit?" to answers,
and do not treat a dirty tree as a finding. If a `git status` detail actually
matters to the question, state it once, plainly, and move on. (Exception: the
gitignored sub-repos — `planner-state/`,
`projects/keybinder/addon/`, `projects/combat-assist/addon/` — where
"a push does not reach the game, you must cut a release" is a real deploy fact
worth saying when a deploy is in play.)

**Pushing this repo ⇒ push the addons too.** If you push **this** repo to
GitHub, assume I also want the latest addon code on GitHub for all four sub-repos
(they're separate repos a wow-repo push does not touch). So when you push here,
run `wowkb.addon check` and, for any addon it flags with **unpushed** commits,
`git -C <path> push` it as well; if it flags **uncommitted** changes, surface
that to me first. (`check` is read-only and exits non-zero when anything is
local-only — a clean pre-push gate.) Cutting a release is a separate step — ask-first for
`bb` and `ps`, pre-authorized for `cap` (`projects/combat-assist/CLAUDE.md` § Releasing) —
this is just "don't leave addon commits stranded on one machine."

## Current game state

- **Live: patch 12.1.7 "Echoes of the Worldcore"** — Midnight expansion, level cap
  **90**, build `12.1.7.71586`, live 2026-12-01. **Midnight Season 2** has been live
  since 2026-08-18. PTR: **12.2 "Eclipse"** (Season 3), not live.
- `knowledge/_meta/game-version.md` is the **single source of truth** for
  game state and must be updated on patch days. If anything in this file
  disagrees with it, that file wins.

## Staleness doctrine (read this before answering anything)

WoW is 22 years old. **Most of the internet describes a dead version of the
game.** Defenses, in order:

1. Answer from `knowledge/` first — it carries provenance.
2. Every KB file has YAML front matter: `patch`, `fetched`, `sources`,
   `confidence`. Treat `patch` older than live as needing re-verification.
3. When web-searching, require **"Midnight" / "12.0" / 2026** signals in
   results. Undated or pre-2026 content is suspect by default; pre-Midnight
   mechanics (The War Within 11.x and earlier) are historical.
4. Trust tiers live in `knowledge/_meta/sources.md`:
   1 = Blizzard API / wago.tools / patch notes / simc APLs,
   2 = Warcraft Logs / Archon, 3 = Icy Veins / Method / class Discords /
   trusted YouTubers, 4 = Wowhead editorial / Reddit / SEO sites (corroborate).
5. **Answers must cite the patch version and at least one source.** If
   confidence is low or data is stale, say so explicitly.
6. Volatile data (AH prices, token price, realm status, "what event is up
   this week") is **never** answered from the KB — fetch live.
7. **When you correct the KB, rewrite the claim — never append a correction
   under it.** A stale number left standing with a ⚠ note below it is a trap:
   the next reader greps that line, or stops reading before the note, and gets
   the wrong answer. Delete the old value; put one line in the file's
   `## Changelog` if the error is worth remembering. Full doctrine (and the
   `wowkb.kblint` gates that enforce it):
   **`knowledge/_meta/writing-claims.md`**.
8. **Write absolute dates, never relative ones.** "Season 2 opened 2026-08-18", not
   "opens Aug 18" / "this week" / "upcoming" / "pre-season": a relative claim goes
   false on a calendar day with no patch note to flag it (writing-claims.md rule 8;
   `wowkb.kblint` gate 7).

## Directory map

- `knowledge/_meta/` — game version (source of truth), source trust registry,
  `moving-values.md` (flattened latest-value-wins stale-data catcher — check it
  when a source's reward tier/ilvl looks off), `patch-notes/` (verbatim archive
  of official notes, against link rot), `changelog-<patch>.md` (per-patch diff),
  `feed-watermark.md` (the "reviewed through" cursor that drives `/update`),
  `verify-in-game.md` (**generated** "confirm while logged in" checklist —
  collected from `@verify-ingame` markers by `wowkb.gen_verify`; `/sync-characters`
  surfaces it. Resolve an item → edit the claim + drop the marker + regen),
  `kb-inbox.md` (**free-form parking lot** — drop any un-routed todo here instead of
  half-implementing it or asserting an unvalidated claim into `knowledge/**`: tooling
  ideas, addon features, research-to-do, structural work. Distinct from the three
  scoped queues — in-game-verify markers, `discovered-weeklies.json`, session
  `todo.md`; route/strike items as they land. Not harvested by any tool)
- `knowledge/endgame/` — `weekly-checklist.md` (the anchor doc), `raids/`,
  `mythic-plus/`, `delves/`, `prey.md`, `great-vault.md`, `world-events.md`
- `knowledge/characters/` — per-character snapshots from the Blizzard
  profile API (volatile — re-fetch live before answering; files are context).
  **To update these, use the `/sync-characters` command (or
  `wowkb.character <name>` for a single one). Don't re-improvise the API
  calls + Syndicator parse by hand.**
- `knowledge/factions/` — one file per renown faction (5)
- `knowledge/classes/<class>/<spec>/` — rotation.md, builds.md, gearing.md, sims.md
  (also abilities.md, talents.md/.json, maxroll-*.md captures). **builds.md =
  talents / loadouts / hero-tree only; gearing.md = stats / trinkets / tier-set /
  embellishments / enchants / gems / consumables.** This split exists for the 6
  DH/Warlock specs (devourer/havoc/vengeance + affliction/demonology/destruction)
  as of 2026-07-14; rolling it out to the other 34 specs is a documented follow-up.
- `knowledge/systems/` — housing, ritual sites, void incursions, professions
- `knowledge/lore/` — story reference: `expansion-timeline.md` (each expansion's plot in brief, in-world years)
- `knowledge/economy/` — pointers to live tools only; never cached prices
- `knowledge/planning/` — **the session-planner system** (rank "what should I
  do this session?"). Start at `planning/README.md` (overview + roadmap +
  cross-machine resume runbook); `scoring-model.md` is the scoring contract,
  `activities/*.md` the task catalog (`_facets.md` = its tag contract).
  `candidates.json` is the ranker input — **generated** from `activities/*.md`
  by `wowkb.gen_candidates`; edit the `.md`, not the JSON. Feeds off the
  **PlannerState** addon via `wowkb.plan`. `discovered-weeklies.json` is
  **auto-maintained** by `wowkb.plan` from the addon's active-quest-log dump —
  weeklies the watchlist doesn't track yet land there to be verified + promoted
  into `wowkb.repeatables`' seed (don't hand-curate it as a source of truth).
- `planner-state/` — **local checkout of the PlannerState addon** (separate repo
  `michac/wow-planner-state`; **gitignored** here via `/planner-state/`, so the
  wow repo never sees it as an embedded repo). This is the addon **source of
  truth** — edit `planner-state/PlannerState/*.lua` here, then deploy per that
  folder's `CLAUDE.md` (bump `.toc` Version + `schema`, luaparser-check, commit,
  **cut a GitHub release**, `ghaddons update`, in-game `/ps` + `/reload`). A plain
  push does **not** reach the game. Don't confuse it with the *installed* copy
  under `…/_retail_/Interface/AddOns/PlannerState/`.
- `addon-manager/` — `ghaddons`, a GitHub-driven WoW addon manager (installs
  PlannerState + any other addon from a repo list). Its own README; stdlib-only.
  **The one deploy command**, for any of our addons, runnable from any directory:
  ```bash
  PYTHONPATH=~/code/fun/wow/addon-manager python3 -m ghaddons.cli update <owner/repo>
  ```
  It installs from the **latest GitHub release**, so it only sees a change after
  `gh release create` — a push alone deploys nothing. `addons_dir` may be stored
  in either the WSL (`/mnt/c/...`) or native-Windows (`C:\…`) form; ghaddons
  translates to whichever side it's running on. Full recipe + per-addon release
  checklists: `addon-manager/README.md` and each addon repo's `CLAUDE.md`.
- `tools/` — uv project, `wowkb` package. **`tools/README.md` is the full command
  reference** (flags, subcommands, rationale); `tools/docs/` holds deeper per-tool docs
  (e.g. `wowkb-sim.md`, the sim harness design doc + field log)

⚠ **`grep` here OBEYS `.gitignore`, and every addon sub-repo is gitignored.** A repo-wide
`grep -rn` therefore skips `planner-state/`, all four `projects/*/addon/` checkouts and `raw/`
silently — which is exactly where the shipping Lua and the Blizzard UI source live. "No hits in
the repo" has been quietly meaning "no hits outside the addons". **Pass `--no-ignore-files`
whenever the answer could live in addon code:**

```bash
grep --no-ignore-files -rn 'PATTERN' --include='*.lua' .          # everything
grep --no-ignore-files -rn 'PATTERN' --include='*.lua' \
  planner-state projects/*/addon projects/addon-lab               # just the addons
```

This is not your shell profile: Claude Code injects a bash **function** named `grep` (so
`alias grep` shows nothing) that re-execs its own binary as `ugrep` with
`-G --ignore-files --hidden -I --exclude-dir=.git …` hardcoded. `--no-ignore-files` cancels the
one flag and keeps the rest, which is why it beats `command grep` — that drops you to plain GNU
grep and loses the hidden-file and binary-skip defaults. There is **no persistent switch**: a
`.ugrep` config file is not auto-loaded, `--config` is routed away to real grep, and no
`settings.json` key reaches this function. It is per-invocation or nothing.
- `raw/` — gitignored fetch cache; distill into `knowledge/`, don't cite raw/

### Side projects / prototypes (standalone apps — NOT the KB)

These are self-contained companion apps living beside the KB. They have their own build
stacks and don't follow the `knowledge/**.md` front-matter convention.

⚠ **These entries are ROUTING ONLY — what each project is, and where its own docs are.**
Design rationale, principles, taglines and current status deliberately live **inside** each
project, so they are read by someone working there and not by every session. **Read the
project's own docs before touching its code**, and do not carry a decision, a stance or a
prohibition from one project into another — several of these are the same shape (addons
riding the Cooldown Manager) and are *not* precedent for each other. What legitimately
crosses between them is **measured client facts**, and those travel through
`knowledge/addon-dev/`, where the KB's evidence gates apply — never project-to-project.

- `projects/trainer/` — **rotation trainer** (Flutter/Dart): a target-dummy rotation-practice
  game. Two packages, `sim/` (headless pure-Dart engine) and `app/` (Flutter UI, `path:`-depends
  on `sim/`). Spec + milestone log: `todo/rotation-trainer.md`.
- `projects/talent-calculator/` — **talent calculator** (`wow-talent-calculator`; Svelte + Vite,
  `bun`). Data-driven from a `build-data` script. Spec: `todo/talent-calculator-prototype.md`.
- `projects/mplus_memory/` — **M+ Memory Trainer**: spaced-repetition trainer for Midnight S1
  Mythic+ dungeon mechanics. Own `project-spec.md` + `backlog.md`, own inner `app/`
  (Svelte/Vite/bun). ⚠ Its data pipeline **writes into the KB proper**
  (`knowledge/systems/mechanic-archetypes.md` + per-dungeon files).
- `projects/keybinder/` — **BucketBinds** (`/bb`): one-shot keybind/action-bar dumper addon;
  sorts a spec's abilities into fixed bucket → action-slot categories, plus snapshot/restore of
  the whole keybind+bar+macro state. ⚠ `data/bellular-keybinds.seed.json` is **CANONICAL,
  hand-edited**; `tool/gen_data_lua.py` → `addon/BucketBinds/Data.lua` is **generated — never
  hand-edit**. `project-spec.md` owns the design + the layout-of-record. The addon
  (`michac/BucketBinds`) is at `addon/` — own git repo, **gitignored**, own `CLAUDE.md` for the
  release workflow.
- `projects/cooldown-hud/` — **Cooldown HUD** (CDMProbe): 🗄 **ARCHIVED 2026-08-30**, superseded
  by Combat Assist Plus. The GitHub repo (`michac/CDMProbe`) is **archived read-only**, `cdmp` is
  out of `wowkb.addon`'s registry, and the `wowkb.cdmp` graders are deleted (recoverable from
  git). **Do NOT route new work here**, and read anything present-tense in it as history. Its
  measured client facts already live in `knowledge/addon-dev/` — **that is the authority, never
  these docs**. Its per-spec rotation research (`specs/demonology/`) is still readable. Checkout
  at `addon/` (own git repo, gitignored); captures via `wowkb.capture cdmp`.
- `projects/combat-assist/` — **Combat Assist Plus** (`/cap`): the live Cooldown-Manager overlay
  addon. **Start at its `CLAUDE.md`** (project root), which owns the doc map; `specs/backlog.md`
  → `## Status` owns what is built and what has flown. ⚠ **cap's releases do NOT need asking**
  (2026-08-31) — its `CLAUDE.md` § Releasing carries the standing authorization. The addon
  (`michac/cap`) is at `addon/` — own git repo, **gitignored**, own `CLAUDE.md` for the release
  workflow.
- `projects/addon-lab/` — **ClientLab** (`/clab`): the scratch lab addon that answers
  `knowledge/addon-dev/` questions by running Lua in the live client, plus `questions.json`, the
  test registry. Deliberately **not** a product: no repo, no releases, not in `wowkb.addon`;
  deploy is a directory copy. ⚠ **An unknown is recorded as a marker on the claim, not in a
  tool**, and a marked claim you are about to build on is a **STOP: ask**. Process:
  `docs/lab-process.md`; addon rules: its `CLAUDE.md`.
- `projects/mdt-desktop/` — **MDT Desktop**: standalone second-monitor Mythic+ route viewer (WPF,
  .NET 10 — the **first .NET code in this repo**; its toolchain stays in-tree, nothing hoisted to
  the repo root). ⚠ **It never reads the WoW install** — no `AddOns/`, no `SavedVariables/`; all
  dungeon data is fetched at runtime from MDT's GitHub release zip. Lua data is read by **real Lua
  in a child process** (`lua/`) — nothing here parses Lua. `README.md` owns the design;
  `backlog.md` → `## Status` owns what is built. ⚠ MDT is **GPLv2** — the bundling decision is
  deferred and recorded in `README.md`.
- `projects/smart-glo/` — **Smart Glo** (`/sg`): rule-driven glows on Cooldown Manager icons.
  **Start at its `CLAUDE.md`** (project root); `README.md` owns the design and the rule
  vocabulary, `backlog.md` → `## Status` owns what is built. The addon (`michac/SmartGlo`) is at
  `addon/` — own git repo, **gitignored**, own `CLAUDE.md` for the release workflow.
- `projects/retail-forever/` — **Retail Forever**: storyline-level journey guide through the
  old world in expansion order, in Chromie Time with XP locked at talent milestones, narrated
  by an in-world guide artifact. **Start at its `CLAUDE.md`**; `README.md` owns the design and the narrator's voice,
  `backlog.md` the work list. Tracked in **this** repo (no sub-repo, no releases); deploy is
  `deploy.sh`, a directory copy. Captures via `wowkb.capture rf`.
- `todo/` — design docs / specs with milestone logs for the above
  (`rotation-trainer.md`, `talent-calculator-prototype.md`). The informal
  "what's unfinished" inventory, but not exhaustive (mplus_memory's spec lives
  in its own folder).

### Front-matter convention (every knowledge/**.md)

```yaml
---
title: Midnight Season 1 Mythic+ Overview
patch: 12.0.5            # game version the content describes
fetched: 2026-06-03      # when the content was last sourced / changed
reviewed: 2026-07-07     # when the claims were last verified-still-true (a sweep stamps this even if nothing changed)
sources:
  - https://...
confidence: high          # high | medium | low
---
```

`reviewed:` ≥ `fetched:` always. A file can be `patch: 12.0.7` (current game
version) yet `reviewed:` weeks old — meaning it *looks* current but hasn't been
re-checked. `grep -rL 'reviewed: <sweep-date>' knowledge --include='*.md'` after
a sweep = every file the sweep did **not** cover (audit + resume list). This is
how we avoid another silent "16 files left behind."

**`verbatim: true`** marks an *unedited external capture* (e.g. a maxroll guide
via `wowkb.maxroll --kb`) rather than a curated/distilled claim. The doctrine:
**distill on read, not on insert** — distilling both when writing *and* when
answering garbles the content, so these land whole (with `source:` +
`confidence: medium` since we didn't re-verify) and get condensed only at query
time. Grep them apart from curated files with `grep -rl 'verbatim: true'`.

## Tools (run from `tools/`, needs `.env` at repo root — see `.env.example`)

**`tools/README.md` is the full reference** — every command's flags, subcommands, and
the hard-won rationale/gotchas behind each. Run `<cmd> --help` for exact flags. This
section is the **index + the doctrine that must stay in context**; when in doubt about a
command, open `tools/README.md`.

```bash
# Research & fetch
uv run python -m wowkb.youtube transcript|channel <url>   # YouTube → raw/youtube/
uv run python -m wowkb.blizzard token-price|get <path>    # Blizzard Game Data / profile API
uv run python -m wowkb.wcl rankings|casts …               # Warcraft Logs
uv run python -m wowkb.wago <Db2Table> [--build …]        # wago.tools DB2 → raw/wago/
uv run python -m wowkb.fetch <url>                        # page → raw/pages/
uv run python -m wowkb.maxroll <url> [--kb]               # maxroll guide → markdown
python3 -m wowkb.pagedump [--list | --url <url> … | NAME] [--html]   # pages the user relayed (the URL relay, below)
# APLs (Tier 1, from the simc checkout)
uv run python -m wowkb.simc <class> <spec> [--variant|--module|--list]  # upstream default APL → raw/simc/ (REFUSES a stale profile)
uv run python -m wowkb.simc --kb [--all|<class> [<spec>]] [--check]      # the KB door: writes knowledge/…/simc-apl.md (--check = CI drift gate)
# Sim harness  — doctrine below; full reference in tools/README.md + tools/docs/wowkb-sim.md
uv run python -m wowkb.sim import|check|compare|gear|crests|log …        # local SimulationCraft harness (import --from-api builds from the Blizzard API)
# Character & planner
uv run python -m wowkb.character <name> [--realm …] [--json]            # full char digest (unions all 3 sources; "This reset" section)
uv run python -m wowkb.plan [--minutes N | --gear --character <name>]   # ranked session shortlist / per-slot gearing chart
uv run python -m wowkb.charstate current-specs [--character <name>]     # which specs are current (logged in ≤60 days) + their prose's patch
# KB generation & maintenance
uv run python -m wowkb.gen_addon_quests | gen_candidates | gen_verify   # regen generated artifacts (edit the source .md/.json, not the output; --check in CI)
uv run python -m wowkb.kbpass current|allocate|check                    # pass identity for /update runs (check = did a claimed regen actually happen)
python3 -m wowkb.spinoff start|status|land|cleanup|sweep               # one task in its own worktree + bg session, landed by the main session (/spinoff, /spinoffs)
uv run python -m wowkb.spec_inventory [--spec X] [--validate CHAR]      # per-spec ability inventory, all 40 specs (feeds BucketBinds floats)
uv run python -m wowkb.kblint [--gate N] [--all]                        # the 7 KB gates (exit 1 on any hit; gate 7, relative dates, warns only)
uv run python -m wowkb.citecheck [--lines] [--verbose]                  # do the Tier-1 `[T1 src …]` citations still resolve? symbol-anchored fails hard; line-anchored counted, not failed
# Addon-dev & art
uv run python -m wowkb.uiart find|atlas|icon|manifest                   # Blizzard UI art → image files (+ tintability measure)
uv run python -m wowkb.capart tokens|assets|import|build|export|check   # combat-assist previews + the addon's Style.lua/art (numbers live in specs/render-tokens.json, not here)
uv run python -m wowkb.serve <dir> [--watch PATH] [--on-change CMD]     # stdlib static server + mtime watcher + live reload
# Addons & captures
uv run python -m wowkb.addon list|pull|check|release|deploy <bb|ps|cap>  # the one door for the 3 sub-repo addons
uv run python -m wowkb.capture <bb|cap|cdmp|clab|ps> [stream]           # THE ONE READER for addon captures
uv run python -m wowkb.lab deploy|show|drain|blocked                    # the ClientLab addon-dev lab
uv run python -m wowkb.obs list|check|drain OBS-nnn                     # the addon-dev observations queue + drain
```

Blizzard + WCL commands require credentials in `.env` (user-registered). ⚠ git-bash
mangles leading-slash args (`/data/...` → `C:/Program Files/Git/data/...`) — prefix
`wowkb.blizzard get` calls with `MSYS_NO_PATHCONV=1`.

**Doctrine that must stay in context (the rest of each command's docs is in `tools/README.md`):**

- **`wowkb.sim` — the local SimulationCraft harness.** A sim result is **evidence for an
  answer, not a sourced claim**; it never belongs in `knowledge/**`. The APL always comes
  from upstream unmodified (never simc's built-in list); the **FIRING GATE** — an equipped
  or swapped-in on-use effect that never fires is invisible in simc's own output — is the
  reason the tool exists. `check` reports **no DPS** on purpose; `compare` deltas only
  **within one invocation**. ⚠ **LIVING COMMAND** — when a session gives a wrong answer the
  fix is a new GATE, never a hand-edited profile or APL. **Read `tools/docs/wowkb-sim.md`'s
  Field log before designing a comparison, and append to it after.**
- **`wowkb.capture` is the one door for getting data out of an addon** — every recorder in
  every addon writes `<AddonDB>.captures.<stream>` and this is the only thing that reads it,
  which is the enforcement. Contract + the Lua-side `Capture.lua`/`DumpPanel.lua`:
  `.claude/skills/wow-developer/references/capture-and-dump-standard.md`. ⚠ SavedVariables
  only flush on `/reload` or logout.
- **`wowkb.addon` is the one door for the three gitignored sub-repos** (`bb` = BucketBinds ·
  `ps` = PlannerState · `cap` = Combat Assist Plus; short name = slash prefix; CDMProbe left
  the registry when it was archived, though `wowkb.capture cdmp` still reads its captures). `list` is the **live version signal — never hardcode an addon's version, run it.**
  The addons are gitignored and cloned **independently per worktree**, so **run
  `wowkb.addon pull` on a fresh checkout / in any worktree you have not released from lately,
  before touching or releasing an addon** (`list`'s `drift` column flags a stale one as
  `BEHIND release — pull`). `check` is the pre-push gate (local-only work → exit 1); pushing
  **this** repo means the addon code should go to GitHub too. Cutting a release is ask-first
  for `bb` and `ps` and **pre-authorized for `cap`** (`projects/combat-assist/CLAUDE.md`
  § Releasing).
- **Routing — don't reinvent the planner from the KB.** For any "how do I gear up / progress
  <char>" question, run the tools FIRST — `wowkb.plan --gear --character <name>`,
  `wowkb.plan --character <name>`, `wowkb.character <name>` (the **`/plan-character`** command
  wraps this) — rather than re-deriving a per-slot chart by hand. **Three sources, one
  loader:** `wowkb.charstate.load` unions the PlannerState `/ps` dump (reset-state the API
  can't see + the **primary upgrade-track source**), the Blizzard API, and Syndicator
  (gold + currencies).
- **Reading a character's talents — use the profile API, not the loadout string.**
  `wowkb.blizzard get /profile/wow/character/<realm>/<name>/specializations --namespace profile`
  returns every loadout with resolved names, its `talent_loadout_code`, and an `is_active`
  flag — no need to decode the export string.

## Workflow: the KB grows through use

1. **Answer from `knowledge/`** when fresh (`patch` == live, decent confidence).
2. **If missing or stale**: fetch with the tools (tier-highest source first),
   distill, and **write back** to the right `knowledge/` file with full front
   matter and resolved TODOs.
3. **New content lands as a stub by default.** When a patch adds a raid, system or
   activity, `/update` writes a stub: front matter, the patch it came in, a
   one-paragraph summary from the notes, and a `## TODO` naming the sources to read.
   The first question about it fills it in: follow the TODO's sources. (Planner
   inputs — `endgame/`, `planning/activities/`, `moving-values.md` — get their real
   facts at once, because the planner reads them every session.)
4. Keep `raw/` as scratch; the curated claim + citation goes in `knowledge/`.
5. **Class prose is maintained for current specs only** (a tracked character logged
   in on it within ~60 days: `wowkb.charstate current-specs`). Other specs keep their
   prose and their old `patch:`, the honest stale marker; `/plan-character` refreshes
   a character's active spec when its prose is missing or behind live.

### The URL relay — for pages that block automated fetches

Wowhead, Icy Veins and some Blizzard pages refuse bots. **Fetch normally first.**
When a page is blocked, **don't fall back to a lower-tier source.** Instead give the
user up to **~10 clickable URLs**, each with one line on why it's needed. The user
opens each one and clicks the Edge extension "Page Dump for Claude", then says
"done". Read the dumps by URL: `python3 -m wowkb.pagedump --url <url> [--url …]`
(exits 1 naming any URL not dumped yet; `--html` for markup). The folder is
`PAGE_DUMP_DIR` in `.env`. Any session can use it. A dump is `raw/`-class scratch:
distil it into `knowledge/`, **cite the page's URL, never the dump file.**

## Keeping the KB current: the `/update` command

`/update` is the **one door** for patch/hotfix maintenance, run on **patch day and
monthly**. Three steps, **one pass**:

- **Detect** — the live build (wago) and blue-tracker posts since
  `_meta/feed-watermark.md`; nothing new → stop.
- **Apply** — archive the posts verbatim to `patch-notes/<patch>.md`; edit, inline,
  the files the notes name (in `classes/`, current specs only); **stub** anything
  new; refresh `moving-values.md` / `next-patch.md`; regenerate artifacts by script.
- **Close** — bump `game-version.md` (content patch), advance the watermark, run
  `wowkb.kblint --all`.

There is **no full-tree sweep**: nothing is re-verified because it might have
changed, and an old `patch:` is the stale marker that the answer-time doctrine
already distrusts. Unfinished work is listed for the user, never sent round again.
Subagents only when the notes name more than ~15 files (one batch round, one checker).

**Provenance precedence (the immune system):** authoritative Tier-1 feed data —
blue posts, the `patch-notes/` archive, `moving-values.md` — is the **floor**.
Lower-tier sources (Icy Veins / Wowhead editorial) may corroborate or add but
must **never overwrite** it; on conflict, keep the Tier-1 value and flag. Resolve
name/number conflicts via game data (wago DB2 / Wowhead DB page), not prose.

⚠ **This governs a SOURCE CONFLICT — two live sources disagreeing now.** It does
**not** govern a **temporal correction**, where we were simply wrong and now know
better. There is no disagreement to preserve there: **delete the old claim and
write the new one** (staleness doctrine 7). Reading "keep it and flag" as
"never delete anything" is exactly how a KB file grows a stack of ⚠ notes with
the dead value still sitting at the top.
