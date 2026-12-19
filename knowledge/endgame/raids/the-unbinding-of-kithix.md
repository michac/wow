---
title: The Unbinding of Kith'ix (Single-Boss Raid — Midnight Season 2, added 12.1.5) — STUB
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - https://worldofwarcraft.com/en-us/news/24304162 (tier 1 — 12.1.5 content update notes; archived verbatim in _meta/patch-notes/12.1.5.md)
  - https://us.forums.blizzard.com/en/wow/t/world-of-warcraft-midnight-hotfixes-november-24/2382684/1 (tier 1 — rolling hotfix thread, 12.1.5; archived in _meta/patch-notes/12.1.5.md)
  - https://us.forums.blizzard.com/en/wow/groups/blizzard-tracker/posts.json?category_id=171 (tier 1 — blue-post tracker; 12.1.7 hotfix thread archived in _meta/patch-notes/12.1.7.md)
confidence: medium
---

# The Unbinding of Kith'ix

> ⚠ **Stub from patch notes only.** Everything below comes from the Tier-1 12.1.5
> content-update notes and the hotfix archive. **No game data has been pulled yet**:
> there is no journal instance or encounter ID, no ability list, no loot table and no
> drop item levels. **Do not answer "how do I do Kith'ix" from this file.** See `## TODO`.

A **single-boss raid** added in patch **12.1.5** (live **2026-10-13**), during
Midnight **Season 2**. It sits **beneath the Venomous Abyss**, where the Amani once
bound **Kith'ix, a C'Thraxxi general**. Ula'tek's defeat weakened those restraints.
Players fight him with **Lady Liadrin** at their side. The raid is the end of the
12.1.5 story campaign and, in the notes' words, "brings the story of Quel'Thalas and
Zul'Aman to a close."

## Difficulties

| Difficulty | Group size |
|---|---|
| Story Mode | — (not stated) |
| Raid Finder | standard flex (not stated) |
| Normal | standard flex (not stated) |
| Heroic | standard flex (not stated) |
| **Mythic** | **flexible, 15–25 players** |

The flexible Mythic size is the one group-size fact the notes give. It is a departure
from the usual fixed 20-player Mythic. The notes also do not say whether
the raid shares a lockout with the Venomous Abyss or has its own, or whether Raid
Finder opens on a separate schedule.

## Campaign: "The Promise of Tomorrow"

The 12.1.5 story campaign. It runs across **Quel'Thalas and Zul'Aman** and keeps an
uneasy peace between them. Players descend "to the deepest depths of the Coiled Isle"
and make a final stand against the Amani's ancient foe, Kith'ix. The raid is that
final stand. The notes do not say whether players must finish the campaign before
they can enter the raid.

## Boss

| # | Boss | Encounter ID | Notes |
|---|------|---|---|
| 1 | Kith'ix (C'Thraxxi general) | *not pulled* | fought with Lady Liadrin; the only boss |

No mechanics are known yet. See `## TODO`.

## Loot

- **Per-difficulty drop item levels have not been published or observed.** Do not
  infer them from the Venomous Abyss. Use `overview.md`'s Season 2 track ladder only
  as context until real drops confirm where Kith'ix's loot sits.
- **Kith'ix armor pieces have a Void Eruption effect.** The hotfix below names the
  effect, but nothing in the archive says which slots carry it or what it does.
- **Ascendant Venomstones.** The 12.1.5 notes say they drop from *"every Heroic or
  Mythic raid boss"*. The 2026-11-24 hotfix set the quantities at **4 per Mythic raid
  boss** and **2 per Heroic raid boss**. Neither post names Kith'ix, so applying them
  to this boss follows from the blanket wording. It is not stated outright. You need
  10 Venomstones at the Catalyst in Silvermoon to raise the item level of a fully
  upgraded Season 2 Hero, Myth or max-quality Tidal crafted weapon, trinket or
  necklace. See `endgame/catalyst.md`.

## Hotfixes and tuning

Every Kith'ix-specific change in `_meta/patch-notes/12.1.5.md` and
`_meta/patch-notes/12.1.7.md`, as of 2026-12-19:

| Date | Patch | Change |
|---|---|---|
| 2026-10-20 | 12.1.5 | The **Void Eruption** effect on **Kith'ix's armor pieces** can no longer hit targets you aren't in combat with. |

There has been **no encounter tuning** for Kith'ix in either archive. The 12.1.5 and
12.1.7 *Dungeons and Raids* raid tuning all targets Venomous Abyss bosses
(Sszorak, Vashnik, Ula'tek, The Coiled Altar). The 12.1.7 thread (through
2026-12-19) has no Kith'ix entry at all.

## See also

- `venomous-abyss.md` — the 8-boss Season 2 raid this one sits beneath.
- `overview.md` — the raid lineup and the Season 2 per-difficulty track ladder.
- `systems/coiled-isle.md` — the zone.
- `_meta/changelog-12.1.7.md` → *12.1.5 content update* — the ledger that covers
  12.1.5 and 12.1.7 together.

## TODO

This file was written on 2026-12-19 from the patch-note archive alone. The
Blizzard API pull could not run in this session because the `tools/` uv environment
failed to build `openexr`. Fill it in from these sources, in order:

1. **Tier 1, game data.** Find the instance in
   `wowkb.blizzard get /data/wow/journal-instance/index --namespace static-us`,
   then pull `journal-instance/<id>` and `journal-encounter/<id>`. That gives the
   **encounter ID, the ability list and the loot table**. Use `wowkb.blizzard item`
   for drop item levels and for what the Void Eruption armor effect does.
2. **Tier 1, Blizzard.** Find any Kith'ix raid preview article, or any later
   hotfix batch that names Kith'ix. Archive it into `_meta/patch-notes/` first.
   Also check whether the raid shares the Venomous Abyss lockout, and whether the
   campaign is required to enter.
3. **Tier 2, Warcraft Logs.** `wowkb.wcl` for the zone or encounter, to get cast
   lists and the group sizes Mythic teams actually bring within the 15–25 flex.
4. **Tier 3, guides.** Icy Veins and Wowhead Kith'ix guides for mechanics prose
   and strategy. Corroborate every number against 1–3. They must never overwrite a
   Tier-1 value.

Also missing: whether the raid has achievements, a Hall of Fame / Cutting Edge, or a
mount or other collectibles. Once drop item levels are confirmed, add them to
`_meta/moving-values.md` and drop the stub banner and the `— STUB` title suffix.
