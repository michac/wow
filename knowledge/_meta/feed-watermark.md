---
title: Feed Watermark — line in the sand for incremental KB review
patch: 12.1.7
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - https://us.forums.blizzard.com/en/wow/groups/blizzard-tracker/posts.json?category_id=171
  - https://worldofwarcraft.blizzard.com/en-us/news
  - https://wago.tools/api/builds?product=wow
confidence: high
---

# Feed Watermark

**The cursor for incremental KB updates.** A patch-day sweep no longer means
re-reading the whole tree — it means "pull every blue post / news item / build
since the watermark below, triage, apply, and advance the line." Update this
file at the **end** of every feed review.

## Pass ledger

**Every maintenance run gets an ID**, `<date>.<n>`, minted by `wowkb.kbpass allocate`
and never reused. **Generated artifacts stamp the ID in their front matter**, so
`wowkb.kbpass check` catches the one failure a log cannot: a pass that claims to have
regenerated something and did not. (That defect is not hypothetical — the 12.1 sweep
found `spec_inventory.PINNED_BUILD` and `gen_abilities.PATCH` hardcoded, so a
"regeneration" silently re-emitted the old patch.)

Hand-written files are **not** stamped with an ID — they keep `reviewed:` as a plain
date, because the front-matter convention needs it parseable. The residual limit: two
passes **on the same day over overlapping scopes** leave hand-written files
indistinguishable to `grep -rL 'reviewed: <date>'`. `allocate` warns when it mints a
second ID for a day. Generated artifacts are immune — they carry the full ID.

<!-- pass:begin -->
| Pass | Date | Kind | Scope |
|---|---|---|---|
| `2026-07-07.1` | 2026-07-07 | full | 12.0.7 whole-tree sweep, 131 files (excl. `_meta`) |
| `2026-08-11.1` | 2026-08-11 | full | 12.1 sweep — game-KB core (97) + 26 warlock/DH class files; 34 other specs banner'd, not swept |
| `2026-08-17.1` | 2026-08-17 | tooling | simc APL artifacts generated for all 40 specs (36 landed, 4 have no upstream APL) |
| `2026-08-25.1` | 2026-08-25 | full | Season 2 open (build 12.1.0.69497): pre-season->live state flip across endgame/planning/_meta, 3 class-tuning waves, M0 daily lockout, Aqirbane Reliquary, Sparks 3->4 |
| `2026-12-19.1` | 2026-12-19 | full | 12.1.0 -> 12.1.7: 12.1.5 + Echoes of the Worldcore notes, hotfixes 2026-08-11..2026-12-19, skim sweep (issue #5) |
<!-- pass:end -->

## Current watermark — reviewed through 2026-12-19

| Cursor | Value |
|---|---|
| Reviewed through (date) | **2026-12-19** |
| Latest retail build seen | **12.1.7.71586** |
| Latest PTR build seen | **12.2.0.71569** (`wowxptr`, 2026-12-18) — 12.2 "Eclipse" |
| Newest blue-tracker post | id **31344853** @ `2026-12-15T23:03:08Z` ("World of Warcraft: Midnight Hotfixes - December 15") |
| Newest news article seen | `24317868` (12.1.7 content update notes) |
| Live patch at review time | **12.1.7 "Echoes of the Worldcore"** — live **2026-12-01** |

> **"Since last update" = anything after these cursors.** The blue-tracker post
> id and build number are both monotonic, so they're the reliable diff keys;
> the date is the human-readable fallback.

## The feeds (poll these, in trust order)

1. **Build trigger (Tier 1):** `https://wago.tools/api/builds?product=wow` — a
   new build number is the authoritative "the game changed" signal. Compare the
   top `version` against *Latest retail build seen*. ⚠ The endpoint **ignores
   the `?product=` filter** and returns every product keyed by name — read
   `["wow"]` for retail and `["wowt"]` for PTR out of the same payload.
2. **Blue-post tracker (Tier 1 text):**
   `https://us.forums.blizzard.com/en/wow/groups/blizzard-tracker/posts.json?category_id=171`
   — JSON, 20 posts/page newest-first, fields `id` / `created_at` /
   `topic_title` / `excerpt`. Paginate with
   `&before=<URL-encoded ISO created_at of the oldest post on the page>` (NOT
   `offset` — ignored; NOT `before=<post_id>` — 500s). Full verbatim body per
   post at `…/en/wow/posts/<id>.json` (`cooked`). ⚠ The response shape is **not
   stable** — it comes back sometimes as a bare JSON array and sometimes as
   `{"posts": [...]}`. Handle both or the diff silently reads zero new posts.
   ⚠ Many posts are **teasers** whose `cooked` is one line plus a "View Full
   Article" link; the substance is in the linked `worldofwarcraft.com/news/<id>`
   article, which needs its own fetch.
3. **News feed (Tier 1, broader):** `https://worldofwarcraft.blizzard.com/en-us/news`
   — HTML, monotonic article IDs; catches non-forum items (Trading Post, event
   go-lives). Corroboration + event coverage.
4. Blizzard's own RSS is **dead** (redirects to a 404). Wowhead's
   `https://www.wowhead.com/news/rss/all` works as a firehose fallback but is
   Tier-4 and unfiltered.

## Review log

| Reviewed on | Window | Posts triaged | Applied | Notes |
|---|---|---|---|---|
| 2026-07-07 | 2026-06-19 → 2026-07-07 | 15 blue-tracker | **Archived:** Jun 18/22/23/25/30 hotfix batches + 2 tuning announcements + Showdown reward post → `patch-notes/12.0.7.md`. **Applied (verified):** world-boss loot supersede + rare/crest/Dark-Particle bullet → `world-events.md`; matching rows → `moving-values.md`; Omnium Folio account-wide weekly + Ritual Sites T6 quest pickup → `systems/`. **Rejected:** blue-post "Maren Silversong" name "fix" — game data (wowhead npc=255473) confirms **Silverwing**; the hotfix post has a typo. **Archive-only:** all June 30 class tuning (KB class files are stubs / PvP-scoped, no claim contradicted). | First run. Baseline = last KB sweep 2026-06-19. Surfaced two gaps: **12.1 "Curse of Ula'tek" has a live PTR** (build 68412) — `next-patch.md` stale; and `classes/warlock/demonology/{rotation,builds}.md` are still `patch: 12.0.5` (missed by the 12.0.7 sweep). |
| 2026-08-11 | 2026-07-02 → 2026-08-11 | **41** blue-tracker (14 content · 5 hotfix/tuning · 22 not-KB) | **FULL apply — 12.1 "Curse of Ula'tek" went live this day.** **Archived verbatim:** the content-update notes + the "S1 Ending / S2 Information" post → **new** `patch-notes/12.1.md`; the Jul 7/14/21/28 hotfix batches + the Jul 17 tuning post → `patch-notes/12.0.7.md` (they were issued under 12.0.7). **Ledger:** new `changelog-12.1.md`. **Swept:** 97 files (`endgame/` `systems/` `factions/` `planning/` `economy/` `_meta/`) + 26 warlock/DH class files, each adversarially verified, with three fix-up rounds. **Created 16 NEW files** — `endgame/lairs.md`, `endgame/raids/venomous-abyss.md`, `endgame/mythic-plus/season-2-overview.md` + 8 S2 dungeon stubs, `systems/coiled-isle.md`, `factions/zuljarras-forces.md`, and 3 planner activities. **Regenerated from live 12.1 game data:** 40 `talents.md`/`.json`, 40 `ability-inventory.md` (7,105 rows), 12 maxroll captures, `candidates.json`, `verify-in-game.md`. **`addon-dev/` handled separately** under its own evidence rules; `wowkb.kblint` now exits 0 (it was failing with 52 hits at HEAD). **Rejected / caught:** three PTR-era claims that never shipped (one-time Profession Knowledge reset, account-wide UI settings, "no gear-upgrade cost scaling") — recorded in `next-patch.md` so a stale pre-release source is recognisable; and 5 maxroll guides that bumped their headers to 12.1 while still recommending talents 12.1 **deleted** (flagged via `kb_caveat`, disproved against Tier-1 talent data). | **Best find:** `CurrencyTypes` DB2 @ 12.1.0.69214 gave the complete S2 crest ladder — Adventurer/Veteran/Champion/Hero/Myth **Mistcrest**, IDs 3437–3441, bands **269→334** vs S1's 224→289 (a clean +45 shift). Tier-1, no editorial source needed. **Three ledger errors of mine that the adversarial verifiers caught and I corrected mid-sweep:** (1) I told the sweep the Adventurer/Myth Mistcrest names were unconfirmed — the DB2 pull disproved it an hour later, after ~10 files had written the caution in as fact; (2) I truncated the Lairs reward table and suppressed the **Mythic row (312 → 318, Myth 1/6, Myth Mistcrest)**, which is in the source; (3) I wrote the Altar of Corrosion as fed by "Spirits of Corrosion" — it is fed by **Corrosive Coins**; Spirit of Corrosion I/II are discrete renown-8/14 grants. **Tooling defect found:** `spec_inventory.PINNED_BUILD` and `gen_abilities.PATCH` are hardcoded, so a "regeneration" silently re-emits the old patch — bumped, and a patch-day checklist item added to `game-version.md`. **Structural finding worth carrying forward:** Ritual Sites T6 no longer prints Myth crests, so Season 2 currently has **no repeatable solo Myth-crest source** — this invalidated the headline worked example in `planning/redesign-needs-first.md`. **Coverage gap, deliberate and declared:** the 34 non-warlock/DH specs' 102 `rotation`/`builds`/`abilities`/`gearing`/`sims` files were **not** re-verified; they keep `patch: 12.0.7` and carry an explicit dated "NOT RE-VERIFIED FOR 12.1" banner naming the four global class changes, rather than a false `reviewed:` stamp. `verify-in-game.md` grew 315 → 445 open items. |
| 2026-12-19 | 2026-08-11 → 2026-12-19 | **183** blue-tracker | **FULL apply, 12.1.0 → 12.1.7** (pass `2026-12-19.1`, issue #5). **Archived verbatim:** new `patch-notes/12.1.5.md` (content notes + hotfix log) and `patch-notes/12.1.7.md` (Echoes notes, Talebound and S2-rewards articles, hotfix log); the 12.1 hotfix log 2026-08-11 → 10-12 into `patch-notes/12.1.md`. **Ledger:** new `changelog-12.1.7.md` (covers 12.1.5 and 12.1.7). **Swept:** 36 files edited and 5 NEW (`raids/the-unbinding-of-kithix.md`, `labyrinths.md`, `aqir-invasions.md`, `ascendant-venomstones.md`, `systems/talebound.md`) via `kb-patch-sweep` (batched: 28 agents); 20 skim-cleared files restamped; pre-season framing hand-rewritten in `weekly-checklist.md`, `prey.md`, `raids/venomous-abyss.md`, `raids/overview.md`. **Regenerated:** 36 `simc-apl.md`, `candidates.json`, `verify-in-game.md`. `moving-values.md`, `next-patch.md` (12.2 Eclipse PTR) and `game-version.md` rewritten. **Hand-fixed after the checker:** Labyrinth hotfix dates (archive wins), a converter markup error in the 12.1.5 archive, the Curse Surge date (Sep 15) in the ledger. | **Coverage gaps, declared:** (1) ~53 files the skim flagged for pre-season "opens Aug 18" framing keep `patch: 12.1`, an honest stale marker. The `2026-08-25.1` pass that should have flipped them is in the ledger but never advanced this watermark and its edits are not in this tree. (2) 140 hand-written class prose files and the DB2-derived class data (`talents`, `ability-inventory`) were not regenerated: this machine has no `.env` and no wago cache, so it is a separate issue. **Correction:** 12.1.5.70961 is a 12.1.5 hotfix build, not a new patch. |

## Full-tree verify sweeps

The history of the whole-KB re-verification runs. The full-tree sweep was retired
2026-12-19 (#9): `/update` is one pass over the files the notes name, and an old
`patch:` is the stale marker.

| Swept on | Target | Scope | Result |
|---|---|---|---|
| 2026-07-07 | 12.0.7 | whole tree, 131 files (excl. `_meta`) | 128 passed · 7 drift auto-fixed · 3 hand-fixed · 0 tier-downgrades. All 16 files stranded on 12.0.5 brought current. Manifest: `scratchpad/sweep-items-2026-07-07.json`. |
| 2026-08-11 | 12.1 | game-KB core (`endgame` `systems` `factions` `planning` `economy` `_meta`) = 97 files, + 26 warlock/DH class files. **Excluded by design:** `addon-dev/` (own pass, own lint gates), `characters/` (volatile), 102 files across the other 34 specs (banner'd, see review log), generated artifacts (regenerated instead of swept). | Round 1: 97 items → **56 passed / 41 failed**. Round 2 (failures re-dispatched with the verifiers' own findings + the two corrected ledger facts): **25 more passed**, 16 left. Round 3: **14 more passed**; final 2 hand-fixed. Classes: 26 items → 19 passed, 7 re-dispatched. **`grep -rL 'reviewed: 2026-08-11'` over the swept scope returns ZERO** — no file was silently left behind. Fix-up workflows kept at `.claude/workflows/kb-12.1-*.js`. |
