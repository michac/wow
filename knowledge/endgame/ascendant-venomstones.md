---
title: Ascendant Venomstones — Midnight Season 2 late-season ilvl currency
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - https://worldofwarcraft.com/en-us/news/24304162   # 12.1.5 Content Update Notes — unlock chain + use (archived verbatim: _meta/patch-notes/12.1.5.md)
  - https://worldofwarcraft.com/en-us/news/24295093   # 12.1.5 Overview — "Ascendant Voidcores will return as Ascendant Venomstones"
  - https://us.forums.blizzard.com/en/wow/t/world-of-warcraft-midnight-hotfixes-november-24/2382684/1  # hotfix 2026-11-24 — per-source drop quantities (archived: _meta/patch-notes/12.1.5.md)
  - https://worldofwarcraft.com/en-us/news/24316984   # Season 2 reward retrospective — "Mantlestones" for S3, "hotfixed to apply to Season 2" (archived: _meta/patch-notes/12.1.7.md)
  - https://worldofwarcraft.com/en-us/news/24317867   # Talebound rewards — Venomstone Cache (10) from the Traveling Raven (archived: _meta/patch-notes/12.1.7.md)
confidence: high   # unlock, use and drop table are all Tier-1 blue text; the ilvl raise AMOUNT is not stated by any Tier-1 source (see below)
---

# Ascendant Venomstones

Season 2's late-season power currency, added in the **12.1.5** mid-season refresh. It is
the Season 2 version of Season 1's Ascendant Voidcores ("Ascendant Voidcores will return as
Ascendant Venomstones" — 12.1.5 Overview).

## What they do

Collect **10 Ascendant Venomstones** and use them **near the Catalyst in Silvermoon City**
to **raise the item level** of one **fully upgraded** Season 2 item of these kinds:

- **Hero** track, **Myth** track, or **maximum-quality Tidal Crafted**
- slot: **weapon, trinket or necklace** only

Blizzard's notes do **not** say how many item levels the raise is. Secondary guides publish
before/after tables, but none of them has been checked against game data. Get the number
from the item tooltip in game, or from wago `ItemBonus` data, before quoting one.

A 2026-10-23 hotfix fixed items upgraded with Venomstones getting the wrong item level
(`_meta/patch-notes/12.1.5.md`). That bug was in the result, not in the cost.

## Unlock (Orin Straylight, Silvermoon City)

1. **"Ancient Depths, Ancient Venom"**: offered from maintenance the week of **2026-10-13**.
   Turning it in starts Orin's research.
2. **"Ascending with Venomstones"**: offered once the research finishes, at maintenance the week
   of **2026-10-20**. Venomstones only start dropping once you complete it (hotfix: "now
   available after completing the quest").

This is the same NPC and the same timed-research pattern as the extra weekly Nebulous Voidcore
chain (see `systems/void-forge.md`).

## Where they drop (hotfix 2026-11-24, Tier-1)

The drop amounts went up on 2026-11-24 and now scale with difficulty:

| Source | Venomstones |
|---|---|
| Mythic raid boss | **4** |
| Heroic raid boss | **2** |
| Mythic+ **+10** | **1** |
| Mythic+ **+14** | **2** |
| Mythic+ **+18** | **3** |
| Delve **Bountiful Coffer (Tier 11)** | **1** |
| **Nightmare** Prey Equipment Cache | **1** |

Normal/LFR raid, keys below +10, Delves below Tier 11, and Normal/Hard Prey drop **none**.
For M+, read the +14 and +18 rows as thresholds (a +16 most likely pays 2). The table only
lists those three levels, so that reading is our inference.

**One-time source (12.1.7):** Talebound's **Traveling Raven** in Silvermoon City hands out a
**Venomstone Cache (10 Ascendant Venomstones)** for completing the Final Confrontation on
**Normal**, **Veteran** and **Heroic**, once per difficulty. That is 30 in total, enough for
three upgrades.

## ⚠ "Mantlestones": naming not settled

The 12.1.7-era **Season 2 reward retrospective** (news/24316984) is titled "Ascendant
Venomstones to Ascendant Mantlestones". It says Season 3 will "eventually unlock access to
Ascendant **Mantlestones** with the same familiar functions as Venomstones", and that "this
structure has also been hotfixed to apply to Season 2". It then gives the **same** per-source
table as the 2026-11-24 Venomstone hotfix.

We read "this structure" as the **drop-quantity structure**, which the 11-24 hotfix already
applied to Venomstones. We do **not** read it as a rename. The 11-24 hotfix and the 12.1.7
Talebound rewards ("Venomstone Cache … 10 Ascendant Venomstones") both still call the Season 2
currency **Venomstones**. Treat **Mantlestones as the Season 3 (Eclipse, 12.2) name**. Do not
rename the Season 2 currency until a Tier-1 source shows the currency or item renamed (e.g.
wago `CurrencyTypes` or the item name). Confirm the currency's name in the Season 2 currency
tab. @verify-ingame

## Changelog

- 2026-12-19: created in the 12.1.7 sweep from the 12.1.5 notes, the 2026-11-24 hotfix,
  and the 12.1.7 Talebound and reward-retrospective articles.
