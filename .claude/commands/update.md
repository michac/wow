---
description: The one-door KB update. Detect what shipped since the watermark, apply it in one pass, close.
argument-hint: "[optional: a target patch, e.g. 12.2]"
---

# /update — detect, apply, close. One pass.

Run on **patch day and monthly**, so a pass covers weeks, not months. `$1` may name a
target patch. Follow the staleness doctrine in `CLAUDE.md` and `_meta/writing-claims.md`
throughout, rule 8 above all: **write absolute dates** ("opened 2026-08-18").

**Provenance precedence.** Tier-1 feed data (blue posts, `patch-notes/`, `moving-values.md`)
is the floor: a lower tier may corroborate or add, never overwrite it. On a source
conflict keep the Tier-1 value and flag it; settle names and numbers from game data
(wago DB2, the Wowhead DB page), not prose. When *we* were wrong, rewrite the claim.

**One pass, always.** Nothing is re-verified because it might have changed, and nothing
is sent round twice. Whatever this pass doesn't finish is listed for the user at the end.

## 1. Detect

1. Read `knowledge/_meta/feed-watermark.md`: reviewed-through date, last build, newest post.
2. Builds: `curl -s "https://wago.tools/api/builds?product=wow"` (live) and `?product=wowt` (PTR).
3. Blue posts: `https://us.forums.blizzard.com/en/wow/groups/blizzard-tracker/posts.json?category_id=171`,
   newest first, 20 a page. Page back with `&before=<URL-encoded created_at of the page's
   oldest post>` (not `offset`, not a post id) until you pass the watermark. Full body:
   `…/en/wow/posts/<id>.json` → `cooked`. Glance `https://worldofwarcraft.blizzard.com/en-us/news`.
4. Same build and no new posts → report "KB current as of `<watermark>`" and **stop**.
5. Otherwise show the user the delta (each post: hotfix / tuning / content / event / not-KB,
   and the KB file it touches) and what Apply will do. Mint the pass ID:
   `uv run python -m wowkb.kbpass allocate --kind feed --scope "<one line>"`.

## 2. Apply

1. **Archive verbatim.** Content-update notes go to `_meta/patch-notes/<patch>.md` under `##`
   headings with source URL and date; hotfix and tuning posts are appended as dated `####`
   entries under its `## Hotfix & blue-post change log`. No interpretation. Check the version
   on the page (codenames lie).
2. **Edit, inline, the files the notes name that exist.** Rewrite the claim in place, bump
   `fetched:`, add the post's URL to `sources:`. In `classes/`, edit prose only for **current
   specs**: `uv run python -m wowkb.charstate current-specs`. Other specs keep their old
   `patch:`, which is the honest stale marker. A claim that still needs an in-game look gets
   `@verify-ingame`. For a content patch, list what you edited and why in
   `_meta/changelog-<patch>.md`.
3. **Stub anything new.** A new raid, system or activity gets a stub, not a researched page:
   front matter, the patch it came in, one paragraph from the notes, and a `## TODO` naming
   the sources to read. The first question about it fills it in. Planner inputs are the
   exception, because the planner reads them every session: a new `endgame/` or
   `planning/activities/` entry gets its real facts (gates, rewards, cadence) now.
4. **Refresh** `_meta/moving-values.md` for every reward or tuning value that moved (old →
   `Was`, new → `Current value`, `Set by` = the post's date), and `_meta/next-patch.md` on
   any PTR signal (codename, PTR build, watch-list; `confidence: medium` while PTR-only).
5. **Regenerate by script**, never by hand:
   - `uv run python -m wowkb.gen_candidates` if `planning/activities/*.md` changed;
     `wowkb.gen_addon_quests` if `repeatables.json` changed; `wowkb.gen_verify` if a
     `@verify-ingame` marker moved. Each has `--check`.
   - `uv run python -m wowkb.simc --kb --all` (exit 1 on an APL older than live is a report).
   - On a new build, class data per `_meta/game-version.md`'s patch-day checklist: bump
     `spec_inventory.PINNED_BUILD` and `gen_abilities.PATCH`, then `wowkb.talents
     fetch/enrich/build` and `wowkb.gen_abilities`. Needs `.env` and wago; if missing, say so.
   - `uv run python -m wowkb.kbpass check`: an artifact left on an older pass ID was not regenerated.

**Subagents** only when the notes name more than ~15 files: one round of editors batched by
folder, then **one** checker. Apply what it confirms, fix small misses, list the rest.

**A blocked page** is no reason to drop a tier: use the URL relay (`CLAUDE.md`) and read the
user's dumps with `python3 -m wowkb.pagedump --url <url>`.

## 3. Close

1. **Content patch only:** bump `_meta/game-version.md` (patch, build, PTR, a "<patch>
   highlights" section; the prior patch becomes historical) and reset `next-patch.md`.
2. **Advance the watermark** in `feed-watermark.md`: reviewed-through = today, the live build,
   the newest post reviewed, and one review-log row (window, posts triaged, archived,
   edited, stubbed, rejected conflicts, leftovers).
3. `uv run python -m wowkb.kblint --all`. Fix any hit in a file you touched; gate 7
   (relative dates) is a warning until #8.
4. **Report:** posts archived, files edited, stubs written, values moved, artifacts
   regenerated, and the leftovers (what this pass did not do, and why). Stop there.
