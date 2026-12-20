---
title: Current Game Version — Single Source of Truth
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - https://worldofwarcraft.com/en-us/news/24317868   # 12.1.7 "Echoes of the Worldcore" content update notes (Tier 1)
  - https://worldofwarcraft.com/en-us/news/24304162   # 12.1.5 content update notes (Tier 1)
  - https://worldofwarcraft.com/en-us/news/24293281   # Curse of Ula'tek content update notes (Tier 1)
  - https://worldofwarcraft.com/en-us/news/24294369   # Midnight Season 2 overview + unlock schedule (Tier 1)
  - https://wago.tools/api/builds                     # live + PTR client builds (Tier 1)
confidence: high
---

# Current Game Version

> **This file is the single source of truth for game state.** Every answer the
> agent gives must be consistent with this file. Update it on patch days.

| Field | Value |
|-------|-------|
| Expansion | **Midnight** (WoW's 11th expansion, 10th in numbering: 12.x) |
| Live patch | **12.1.7 "Echoes of the Worldcore"** (live client build `12.1.7.71586`, live 2026-12-01) |
| PTR patch | **12.2 "Eclipse"** — `wowxptr` build `12.2.0.71569` (2026-12-18). PTR only; brings Season 3. See `next-patch.md`. |
| Level cap | **90** |
| Current season | **Midnight Season 2** — live since 2026-08-18 |
| Weekly reset | Tuesday (US region) |

> ⚠ **Game Data API namespace lag** (measured at 12.1.0, 2026-08-11): the
> Blizzard Game Data API's `static-` namespace has trailed the live client build.
> Don't report the namespace's build as the live build; take the live build from
> wago.tools.

## 12.1.7 "Echoes of the Worldcore" highlights (live 2026-12-01)

- **Campaign "The Return to Dornogal"** — the Worldcore, through the damaged
  Coreway in Dornogal.
- **Talebound** — a PvE action-RPG game mode, hub **Quillgrave**; currencies
  Bound Silver (cosmetics store) and Ducats (`systems/talebound.md`).
- **Lorewalking** — Li Li Stormstout, four storylines (Jaina, Thrall, Titans, Tyr).
- **Turbulent Timeways** — running again, eight weeks from 2026-12-01 (ends about
  2027-01-26); mount *Markeet of the Infinite* (`endgame/world-events.md`).
- **Omnium Folio**: two more Motes of Omnial Inquiry; new **Rune of Empowerment**
  (hotfixed to 50%) and **Rune of Critical Mass**.

## 12.1.5 highlights (live 2026-10-13)

- **Campaign "The Promise of Tomorrow"** and the single-boss raid **The Unbinding
  of Kith'ix**, beneath the Venomous Abyss (`endgame/raids/the-unbinding-of-kithix.md`).
- **The Labyrinth of Kindo'jan** — a nine-chamber Delve-like mega-dungeon with
  Valeera (`endgame/labyrinths.md`).
- **Aqir Invasions** — hourly ten-minute public events in Eversong / Zul'Aman
  (`endgame/aqir-invasions.md`).
- **Season 2 mid-season refresh**: Orin Straylight sells one extra Nebulous
  Voidcore a week (from 2026-10-06); **Ascendant Venomstones** raise fully upgraded
  weapons, trinkets and necklaces (from 2026-10-20, `endgame/ascendant-venomstones.md`);
  **Mistcrests, Conquest and Bloody Tokens uncapped** (2026-10-20); Prey Journey
  catch-up.
- Talent changes for several specs (MM Hunter's **Unload removed**, Devourer and
  Holy Priest position swaps) — `changelog-12.1.7.md`.

## 12.1 "Curse of Ula'tek" highlights (live 2026-08-11; Season 2 opened 2026-08-18)

- **New zone: The Coiled Isle** — island off the east coast of Zul'Aman.
  **Vaults of Atal'Utek** (group content + rotating public events), **Curse
  Surges** (rare elites at 5 rotating locations; each kill unlocks **Venom
  Fishing** there), the **Altar of Corrosion** zone-scoped talent tree bought
  with **Corrosive Coins**, and the tortollan captain **Tokka**'s local story.
  (`systems/coiled-isle.md`)
- **New renown faction: Zul'jarra's Forces** — 20 ranks, quartermaster
  **Jan'sari the Watchful** at Tokka's Landing (`factions/zuljarras-forces.md`).
- **Lairs** — a new **instanced world-boss format**, World/Normal/Heroic/Mythic
  (flex 15–25), Delve-like locations with a summoning stone. First lair: **the
  Tidebound Grotto** (boss Nymrissa Wavecaller). (`endgame/lairs.md`)
- **New dungeon: Altar of Fangs** (3 bosses) and **new raid: The Venomous
  Abyss** (8 bosses, final boss Ula'tek), open since 2026-08-18.
- **Three new Delves**: The Ring of Glory, Gnarldor Isle, and the **Venomfall
  Deeps** Nemesis delve.
- **Season 2 crests are Mistcrests**, and the whole gear ladder shifts **+45**:
  S2 runs **ilvl 269 → 334** against Season 1's 224 → 289.
  (`endgame/dawncrests.md`)
- **Global combat retune**: player health **and** creature damage **+25%** at max
  level (health consumables rescaled); major DPS cooldowns lowered with
  steady-state damage raised; interrupts now show a "missed" visual + sound;
  diminishing-return categories reset after **20s** (was 16s).
- **Cooldown Manager now tracks trinkets, potions and racial cooldowns**, and
  spells/items on it can be **pinged**; new `/pingspell:` and `/pingitem:`
  macros. New addon APIs for displaying filtered aura sets without exposing the
  underlying aura data. (`knowledge/addon-dev/`)
- **Housing**: Blueprints (export/import, 50 slots), Pet Beds, four new
  neighborhood Endeavors, **houses to level 12**, new Artisanal Rooms.
- **Earthen**: zone-exploration XP **−60%** baseline (low-level zones no longer
  reduced); Ingest Minerals' Well Fed **+30%**.

## 12.0.7 "Revelations" highlights (historical)

- New zones **Val and Naigtal**; the **Omnium Folio** runic-power system;
  the single-boss **Sporefall** raid; **Ritual Sites Tier 6** (3-site rotation);
  Void Assault XP/drop buffs; gear no longer takes combat durability damage;
  Turbulent Timeways (**ended 2026-08-11**).

## 12.0.5 "Lingering Shadows" (historical)

- Ritual Sites + Field Accolades; Void Incursions / Void Strikes; Abyss Anglers;
  Decor Duels; the Voidforge questline and Nebulous Voidcores.

## Update checklist (patch day)

1. Bump `patch:` / `build:` / PTR fields above.
2. Re-verify `knowledge/endgame/weekly-checklist.md` — the anchor doc.
3. Don't sweep `knowledge/**`: a file's `patch:` older than live is its stale marker,
   and the file is re-checked when someone needs it (`/update`, one pass).
4. Regenerate the DB2-derived artifacts — `wowkb.talents fetch/enrich/build` and
   `wowkb.gen_abilities`. ⚠ **Both carry a hardcoded build/patch constant**
   (`spec_inventory.PINNED_BUILD`, `gen_abilities.PATCH`); bump them or the
   "regenerated" files silently stay on the old patch.
