---
title: Encomplete – Kil'jaeden (US) — main character snapshot
patch: 12.1
fetched: 2026-09-15
reviewed: 2026-09-15
sources:
  - https://us.api.blizzard.com/profile/wow/character/kiljaeden/encomplete?namespace=profile-us
  - PlannerState /ps dump + Syndicator (currencies + items), 2026-09-15
confidence: high
---

# Encomplete – Kil'jaeden (US)

> **Snapshot** — character data is volatile (updates on logout). Re-fetch
> before answering gear/progress questions; this file is for context, not
> live state. Raw JSON: `raw/blizzard/encomplete-*.json`.
>
> ⚠ For **sims**, item IDs below are not enough — SimC needs the full
> `bonus_id` strings. Use the in-game **SimulationCraft addon** (`/simc`,
> or `/simc [item link]` for a single piece) and paste the export.
>
> **Δ since 2026-08-20 — a month of Season 2, and the S1 tier problem is solved.**
> **Equipped ilvl 294 → 314** (API avg 297 → 315). All four Season-1
> *Abyssal Immolator's* pieces are gone; the **Season 2 *Damned Necrolyte* 4-set
> is complete** (shoulders/chest/legs/hands), with **chest and legs at 321 Myth
> 2/6**. Cloak **292 → 331** and weapon **318 → 331** are now the two best slots.
> **Enchants and gems are largely in** — three gems and three enchants where the
> last snapshot had zero gems. **M+ 2604.0** on the live ladder (16 runs, best a
> **timed +13 Altar of Fangs**). Crest stock rebuilt across the board
> (**Hero 28 → 110, Myth 20 → 106**). Gold **30,072 → 23,104** (−7.0k, spent).
> ⚠ **One regression:** trinket 1 went *Freightrunner's Flask* (305, **S-tier**)
> → *Void-Reaper's Libram* (311, **Junkyard tier**) — see *Trinkets* below.
> Currencies fresh (last login 2026-09-15 16:25 UTC).

**The user's current main.**

## Identity

- Gnome **Warlock**, active spec **Demonology** (hero tree **Diabolist**)
  — unchanged since 07-19. Affliction + Destruction loadouts still saved.
- Level **90** (cap), Alliance, guild **Dungeon Dojo**
- Titles: *Encomplete, Champion of the Frozen Wastes* · 9,245 achievement
  points (account-wide; +520 since 08-20)
- Last login at fetch: 2026-09-15 16:25 UTC (fresh)

## Gear (equipped ilvl 314, API avg 315 — 2026-09-15)

| Slot | ilvl | Track | id | Item | Ench / Gem |
|---|---|---|---|---|---|
| Head | 308 | Champion 6/6 | 272234 | Pyrewalker's Miter | — |
| Neck | 311 | Hero 3/6 | 272228 | Whispering Periapt | gem: Indecipherable Eversong Diamond |
| Shoulders | **295** | Veteran 6/6 *(capped)* | 271544 | Spires of the Damned Necrolyte *(S2 tier)* | — |
| Chest | 321 | Myth 2/6 | 271549 | Damned Necrolyte's Rattling Robes *(S2 tier)* | — |
| Waist | 311 | Hero 3/6 | 272237 | Pyrewalker's Obi | *(n/a)* |
| Legs | 321 | Myth 2/6 | 271545 | Damned Necrolyte's Leg Bindings *(S2 tier)* | +32 Int & +3% Mana |
| Feet | 311 | Hero 3/6 | 159259 | Sandswept Sandals | — |
| Wrist | 311 | Hero 3/6 | 272238 | Pyrewalker's Wraps | *(n/a)* |
| Hands | 311 | Hero 3/6 | 271547 | Damned Necrolyte's Charred Grasps *(S2 tier)* | *(n/a)* |
| Ring 1 | 311 | Hero 3/6 | 251136 | Signet of Snarling Servitude | Eyes of the Eagle; gem: Flawless Deadly Peridot |
| Ring 2 | 311 | Hero 3/6 | 272148 | Anguine Gyre | Eyes of the Eagle; gem: Flawless Deadly Peridot |
| Trinket 1 | 311 | Hero 3/6 | 251785 | Void-Reaper's Libram | *(n/a)* |
| Trinket 2 | 308 | Champion 6/6 | 273649 | Stormbound Emblem of Dazar | *(n/a)* |
| Back | **331** | — | 239656 | Adherent's Silken Shroud | — |
| Main Hand | **331** | — | 245770 | Aln'hara Cane | Acuity of the Ren'dorei |

*(Shirt 6097 and Tabard 43157 are cosmetic and excluded from every count here.)*

**★ The Season 2 4-set is complete.** Shoulders, chest, legs and hands are all
*Damned Necrolyte* — the S2 Warlock set (items 271544/271549/271545/271547,
Tier-1 confirmed in `../classes/warlock/destruction/gearing.md:115-118`). This
was the single biggest open item on the 08-20 snapshot and it is closed. The
Demonology set bonuses (2pc Wild Imp / Implosion, 4pc imp self-detonation) are
live.

**⚠ Trinkets — an ilvl upgrade that is probably a DPS downgrade.**
*Freightrunner's Flask* (250215, 305) was replaced by **Void-Reaper's Libram**
(251785, 311). `../classes/warlock/demonology/gearing.md:151,155` puts
Freightrunner's Flask on the **S-Tier** line and Void-Reaper's Libram on the
**Junkyard** line. Six item levels is unlikely to cover that gap.
**Do not resolve this by eyeballing — run `/simc` and the `optimize-gear`
skill.** *Stormbound Emblem of Dazar* (trinket 2) remains S-tier.

**Enchants — 3 of 8 enchantable slots filled; gems now present.** Filled:
**legs** (spellthread), **both rings** (Eyes of the Eagle), **weapon** (Acuity
of the Ren'dorei). **Bare (4): head, shoulders, chest, feet.** Note the chest
lost its enchant in the tier swap — the old S1 robe carried Mark of the
Worldsoul, the new *Rattling Robes* is bare.
**Gems: 3 socketed** — neck (Indecipherable Eversong Diamond) and both rings
(**Flawless Deadly Peridot** = crit). That cut matches Demonology's
Mastery≈Crit>>Vers priority, so the gem choice here is right even though the
spec's `gearing.md` gem list still prints a Versatility cut (open TODO below).
Enchanting is now **Midnight 42/100**, past the skill-50-gated BiS enchants'
ceiling for most rows — the four bare slots are self-craftable. Route:
`../systems/enchanting-leveling.md`.

### Mist ladder — Veteran cleared by worn gear; one slot blocks Champion

⚠ **`wowkb.character` still prints the Season 1 ladder.** Its digest reports
*"Champion 50% discount: LIVE — every slot ≥ 263"*, which is the hardcoded S1
gate (263 / achievement 42768) at `tools/wowkb/character.py:494-496`.
**That line is stale for Season 2 and must not be quoted.** The S1
"…of the Dawn" achievements are still on the account but are **inert** —
the discount is per-crest-currency and Dawncrests are dead from S2 onward
(`../endgame/dawncrests.md` § *The "…of the Mist" achievements*). Filed in
`../_meta/kb-inbox.md`.

The live S2 ladder (`../endgame/dawncrests.md:245-249`), judged against **worn**
ilvl — the achievement actually uses the per-slot **high watermark**, which the
profile API does not expose, so worn gear is a *lower bound*:

| Rung | Needs (high watermark, every slot) | Worn-gear standing |
|---|---|---|
| Adventurer of the Mist | **282** | ✓ cleared |
| Veteran of the Mist | **295** | ✓ cleared |
| Champion of the Mist | **308** | ✗ — **shoulders (295) alone** |
| Hero of the Mist | **321** | ✗ — 9 slots short |
| Myth of the Mist | **331** average | ✗ |

**★ The whole Champion-of-the-Mist rung comes down to one slot: shoulders at
295, Veteran 6/6 — a *capped* track.** 295 is the ceiling of Veteran, so crests
cannot move it; the slot needs a **replacement** *Spires of the Damned
Necrolyte* on a Champion track or better (Catalyst, vault, or a raid/M+ drop),
not an upgrade. Clearing it turns on the **50% warband Champion-Mistcrest
discount** for all four characters.

## Season 2 progress

- **Mythic+**: **rating 2604.0**, **16 runs** on the current ladder.
  Best: **timed +13 Altar of Fangs (26.9m)**, timed +10 Blinding Vale (21.9m),
  timed +10 Voidscar Arena, timed +10 Den of Nalorakk, timed +10 Murder Row,
  timed +9 Temple of Sethraliss, timed +9 Ruby Life Pools.
  Untimed at +11: Voidscar Arena, Temple of Sethraliss, Altar of Fangs.
  ⚠ **Season-numbering correction:** the current Blizzard season id is **18**
  (Midnight Season 2); **17 is Midnight Season 1**, which closed at rating
  **2200.5** across 11 runs (Seat of the Triumvirate, Skyreach, Nexus-Point
  Xenas, Maisara Caverns, Windrunner Spire, Magisters' Terrace, Algeth'ar
  Academy, Pit of Saron). The 08-20 snapshot labelled the then-current rating
  "Season 17 rating 794.0" and paired it with S1's run list — that pairing was
  wrong, and it is a **tool bug**: `wowkb.character` prints
  `current_mythic_rating` (current season) under the season id of the *last*
  entry in `seasons[]`. Filed in `../_meta/kb-inbox.md`.
- **Raids**: **The Venomous Abyss [Raid Finder] 6/8** (was 0/8) ·
  Sporefall [Normal] 1/1. Naxx / Obsidian Sanctum entries are Wrath-era.

### Renown (API, 2026-09-15)

Midnight-relevant factions (older-expansion renowns omitted). Renown is
account-wide, so this table is identical on all four characters:

| Faction | Renown | Δ since 08-20 |
|---|---|---|
| Silvermoon Court | 17 (106/2500) | **+2** |
| Hara'ti | 11 (480/2500) | **+1** |
| The Singularity | 11 (1896/2500) | **+1** |
| Amani Tribe | 11 (895/2500) | **+1** |
| Zul'jarra's Forces | 6 (1130/2500) | **+1** |
| Maruuk Centaur | 6 (162/2500) | (Dragonflight-era) |
| Ritual Sites | 5 (515/2500) | — |
| Flame's Radiance | 1 (0/2500) | — |
| The K'aresh Trust | 1 (0/2500) | — |

Maxed (25): The Severed Threads, The Assembly of the Deeps, Hallowfall Arathi,
Council of Dornogal. Cartels of Undermine **20**.
Companions: **Valeera Sanguinar lvl 80** (was 56 — **+24**, heavy delve
activity), **Brann Bronzebeard lvl 45** (unchanged).

### Currencies (Syndicator SavedVariables, snapshot 2026-09-15)

> Source: the **Syndicator** addon writes a per-character `currencyID → amount`
> table to disk; IDs resolved to names via wago.tools `CurrencyTypes` DB2
> (Tier-1). Reflects the character's last in-game `/reload` or logout — **fresh**
> (last login 2026-09-15 16:25 UTC). Deltas are vs the 2026-08-20 snapshot.

- **Mistcrests: Adventurer 413 (+227) · Veteran 477 (+308) · Champion 120 (−20) ·
  Hero 110 (+82) · Myth 106 (+86).** **No "…of the Mist" discount is active**, so
  upgrades cost the full **20 crests per rank**. Hero and Myth are the piles that
  matter now — Adventurer 413 and Veteran 477 are dead weight, since every worn
  slot is already at or above those tracks' ceilings.
- **Voidlight Marl 53,628** (was 40,208) · **Remnant of Anguish 6,256**
  (was 4,341) · **Undercoin 4,434** (was 2,829) · **Field Accolade 1,604**
  (was 1,235) · Brimming Arcana 590 · Corrosive Coin 471 · Shard of Dundun 8 ·
  **Tidal Spark Dust 7** (was 4) · **Untainted Mana-Crystals 300** (absent at
  08-20) · **Nebulous Voidcore 1** (absent at 08-20) ·
  **Venomblight Manaflux 2** (the S2 Catalyst-charge currency; was 1)
- Artisan Tailor's Moxie **1,055** (was 925) · Artisan Enchanter's Moxie **345**
  (was 70 — **+275**) · Artisan Skinner's Moxie 15
- Community Coupons **700** (was 484) · Trader's Tender 3,910 (was 4,200) ·
  Timewarped Badge 1,775 · Resonance Crystals 380 · Dragon Isles Supplies 133 ·
  Garrison Resources 140 · Champion's Seal 35
- Gold **23,104g** (was 30,072 — **−7.0k**, a net spend)
- **Crafting mats (from Syndicator items):** Spark of Radiance **13** ·
  Ascendant Voidshard **1**. *(Items, read from Syndicator's bag/bank/warband
  inventory — not currencies.)* ⚠ Spark of **Radiance** is the **Season 1**
  spark; it does not craft S2 gear. The S2 line is **Tidal Spark Dust** (7).
- ⚠ **Coffer Key Shards (298 at 08-20) no longer appear in the dump.** A missing
  row means "no balance reported", which may be zero or retired — do not plan a
  spend against it.
- ⚠ **Sparks of Radiance and Catalyst charges** are separate systems from the
  currency table; **Catalyst charges = Venomblight Manaflux (2)** in Season 2.

### This reset (PlannerState, 2026-09-15)

- **Great Vault:** all three rows empty on a fresh reset; the whole vault is
  untouched. *(The dump's fourth column keyed `5` is the **concession** slot
  type, not a row — the vault has three rows plus up to two concessions. See
  `../endgame/great-vault.md` § *The two concession slots*.)* **Both concessions are
  unlocked (2/2).** *(Row labels in earlier snapshots were unreliable —
  PlannerState mislabelled every vault row until v0.9.0, fixed 2026-09-15;
  these are decoded correctly.)*
- **World bosses killed this reset:** 0.
- **Active events:** Timewalking Dungeon Event · PvP Brawl: Classic Ashran ·
  Winds of Mysterious Fortune.
- **Turbulent Timeways: ✓ complete** (Spawn of Vyranoth mount).
- ★ **Important quests flagged (purple-!):** Feathering the Nest ·
  Midnight: World Tour · Shifting Gears · Mistcrest Capstone.
- Weeklies still open include prey_weekly, void_assault ×2, ritual_sites_weekly,
  delve_call_weekly, nalorakk_weekly, several special_assignments, and the
  Midnight world-tour chains (full list in the `/ps` dump). Run
  `wowkb.plan --character Encomplete` rather than working this list by hand.

### Season journeys — ⚠ SEASON 1 DATA, SUPERSEDED

The figures below were read from the in-game Journeys UI on **2026-06-03**, in
**Season 1**. Season 2 opened 2026-08-18 and reset these tracks. They are kept
only as a historical calibration point and must not be quoted as current.

- *(S1)* Prey rank 3, 0/4000 to rank 4 · Delves rank 3 "Treasure Hunter",
  1160/4200 to rank 4.
- *(S1, user-reported 2026-06-03)* cleared T9 delves solo at ~236 ilvl, some
  pulls rough — the only datapoint we have on solo-delve tuning for this
  character.


## Professions (API 2026-09-15)

- **Tailoring — Midnight tier MAXED (100/100)** (all older tiers maxed too).
  Self-crafts Midnight spark gear + both embellishments; no crafting orders
  needed.
- **Enchanting — Midnight 42/100** (was 25, **+17**), and Artisan Enchanter's
  Moxie is up to 345. Every enchant on the Demonology BiS list is gated at
  **skill 50**, so he is 8 points from self-crafting the whole list. Route:
  `../systems/enchanting-leveling.md`.
- Cooking 214/300, Fishing 135/300 (Classic tiers).

## Implications for advice

- **Gearing phase: equipped ilvl 314** with the **S2 4-set complete**, a **331
  cloak and 331 weapon**, and gems/enchants mostly in. This is a well-built kit;
  the remaining work is narrow and specific.
- **★ Two things to fix, in order:**
  1. **Trinket 1.** *Void-Reaper's Libram* (311) is **Junkyard-tier** for
     Demonology while the *Freightrunner's Flask* (305) it replaced is
     **S-tier**. Sim it — `/simc` export + the `optimize-gear` skill — before
     anything else; it may be the largest single DPS swing available.
  2. **Shoulders (295, Veteran 6/6, capped).** The only slot below 308, so it
     alone blocks *Champion of the Mist* and the **50% warband Champion-crest
     discount** that would benefit all four characters. It cannot be crested —
     it needs a replacement *Spires of the Damned Necrolyte*.
- **Cheap gains after that:** the **four bare enchants**
  (head/shoulders/chest/feet — self-craftable at Enchanting 50, currently 42),
  and the **entirely empty Great Vault (0/3/0/3/0/3)** on a fresh reset.
- **Crest stock:** **Hero 110 · Myth 106** are the piles that matter — enough to
  push the Hero 3/6 cluster (neck, waist, feet, wrist, hands, both rings,
  trinket 1) toward its 321 ceiling several times over at 20/rank. Adventurer
  413 and Veteran 477 are stranded above every slot's track.
- Spec context for KB lookups: `knowledge/classes/warlock/demonology/`
  (**active spec, Diabolist hero tree**; Affliction + Destruction loadouts also
  saved).

> **Active plan moved to `encomplete-plan.md`** (priority checklist,
> weekly rotation, spend rules, milestones). Section below kept as the
> 2026-06-03 reasoning record.

## Gearing plan (sketched 2026-06-03, ilvl 236 baseline)

Rationale: base spark crafts hit **259 at max quality with zero crests**
— 23 ilvls over current average. Tier slots (head/shoulders/chest/legs/
hands) are reserved for the Catalyst — **VERIFIED 2026-06-03: crafted
gear cannot be catalyzed in 12.0** (Icy Veins/Wowhead catalyst guides).
Craft crestless at 259 now; recraft to 285 with Myth Dawncrests later
(recrafts don't refund crests, so skip the Hero-crest detour).

Revised 2026-06-03 after digesting SignsOfKelani 12.0.5 gearing video —
**ritual sites are now the primary solo engine** (see
`../systems/ritual-sites.md`, `../systems/void-forge.md`):

1. Spark-craft (~10 sparks): belt 214→259, wrist 233→259, boots 227→259,
   and 2H staff 246→259 (4 sparks) — carries both embellishments.
   Recraft to 285 later with Myth Dawncrests (20/wk from 4× T11
   bountiful delves, or M+9s).
2. **Ritual sites** (start at whatever tier is comfortable at 236; T5 =
   100+ accolades + 20 Hero crests/run): T4–5 push the vault world row
   to 269; do the Silvermoon challenge-unlock quests early.
   ⚠ The 500-accolade hero piece is a **random slot** (video comments,
   unverified) — strong value *now* at zero hero pieces (any roll likely
   upgrades), decaying as slots fill. Front-load purchases early; once
   ~half the slots are hero-track, accolade runs are mainly for crests +
   vault and sparks/vault/M+ take over for targeting.
3. **Voidforge**: run Decimus's 6-quest line → 2 Nebulous Void Cores/wk
   (bonus-roll hero gear from delves/prey). Start Ascendant Nilhammer
   weekly chain now — 4 weeks to unlock weapon/trinket overcap
   (285 craft → 295).
4. Catalyst (6 charges): catalyze highest-ilvl non-tier drops in tier
   slots for 2pc→4pc; legs (214) and shoulders (224) most urgent —
   accolade champion/hero vendor pieces work as catalyst fodder
   (vendor gear ≠ crafted; verify once in-game). @verify-ingame
5. Champion crests (100+): upgrade champion-track drops; don't
   over-invest — hero pieces from accolades/delve renown 9 supersede.
6. Enchants on everything (zero detected at the 2026-06-03 snapshot;
   **partially done by the 2026-06-23 fetch** — chest/legs/ring1/weapon
   now enchanted, see the Gear table; neck/wrist/feet/ring2/back still
   open).
7. Tailoring: commission first crafts via crafting orders now; level
   Midnight Tailoring in background for self-crafting later.
8. Prey: **exactly 4 hunts/week** until Preyseeker rank 4 (first 4 =
   1,000 pts each, then 50 — never grind past 4) → Nightmare unlock
   questline → then beacon-only. Nightmare hunts drop Ascendant
   Voidshards. (Slayer's Rise: cosmetics-only PvP rep — deprioritized.)
9. Delves: **6 keyed bountifuls + the weekly quest item ≈ 1.3 Delver's
   Journey ranks/week** → rank 5 gear vendor ("nightcoin"/Untainted
   Mana Crystals — name unconfirmed), rank 9 = 276 hero vendor gear.
   Extra unkeyed runs = 125 rep, skip unless near a rank breakpoint.

API-tracked progress 2026-06-03: Ritual Sites renown 1, Valeera lvl 20.

## Talent audit (2026-06-03)

Active Affliction loadout simmed **−12.7% ST / −3.9% @4T** vs the simc
MID1 reference string on identical gear — 5 spec points in ≤3/50-usage
nodes (Withering Bolt ×2, Xavius' Gambit ×2, Improved Shadow Bolt) at
the cost of Improved Haunt / Patient Zero / Sow the Seeds / Drain Soul /
Cunning Cruelty, plus fringe defensive class picks over Demonic Circle /
Empowered Healthstone / Improved Mortal Coil. Details:
`../classes/warlock/affliction/builds.md` + `sims.md`.

## How to refresh currencies (no screenshots needed)

Currencies aren't in the Blizzard profile API, but the **Syndicator** addon
(already installed; it's the Baganator backend) logs them to disk. The WoW
install is readable from WSL, so the loop is fully local:

1. In-game on the character, type `/reload` (or just log out) — Syndicator
   flushes current values to its SavedVariables.
2. File: `/mnt/c/Program Files (x86)/World of Warcraft/_retail_/WTF/Account/
   LLOYDCHRISTMAS/SavedVariables/Syndicator.lua` — per-character
   `["currencies"] = { [id] = amount }` map (+ `money` in copper).
3. Resolve IDs → names with wago.tools (tier-1):
   `uv run python -m wowkb.wago CurrencyTypes` → `raw/wago/CurrencyTypes.csv`
   (`ID`, `Name_lang`). New Midnight currencies 404 on the Blizzard Game
   Data API, so wago is the name source.

Note (updated 2026-07-11): **Sparks of Radiance / Ascendant Voidshards** are
items, not currencies — `wowkb.character` now reads them from Syndicator's
full bag/bank/warband inventory (`item_counts`), so they're no longer a gap.
**Catalyst charges = Dawnlight Manaflux** (currency 3378), also in the table.

## TODO

- [ ] Re-snapshot after gearing sessions (or just fetch live per doctrine)
- [ ] Re-audit talents after they respec (and re-sim with enchants on)
- [ ] Add WCL character parses subcommand to `wowkb.wcl` for this character
- [x] Verified 2026-06-03: crafted gear CANNOT be catalyzed in 12.0
- [x] Crest names confirmed: **Dawncrests** (Adventurer/Veteran/Champion/
      Hero/Myth tiers)
- [ ] Midnight Tailoring leveling cost (knowledge points, recipe access)
- [ ] Fix Demo `gearing.md` gem list: it prints "Flawless Versatile Garnet"
      but Demo's stat priority is Mastery≈Crit>>Vers — Vers is Demo's worst
      secondary. Should be a Crit (Deadly) / Mastery (Masterful) cut + the
      unique Eversong Diamond.
