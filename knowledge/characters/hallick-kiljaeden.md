---
title: Hallick – Kil'jaeden (US) — druid alt snapshot
patch: 12.1
fetched: 2026-09-15
reviewed: 2026-09-15
sources:
  - https://us.api.blizzard.com/profile/wow/character/kiljaeden/hallick?namespace=profile-us
  - PlannerState /ps dump + Syndicator (currencies + items), 2026-09-15
confidence: high
---

# Hallick – Kil'jaeden (US)

> **Snapshot** — character data is volatile (updates on logout). Re-fetch the
> live profile before answering any gear/progress question. Raw JSON:
> `raw/blizzard/hallick-*.json`.
>
> **Δ since 2026-07-11 — the whole file was stale; this is a two-month jump
> across a patch and a season.** The prior snapshot was `patch: 12.0.7` and
> described a static, un-logged-in character at ilvl 153. Since then:
> **★ the active spec changed from Feral to RESTORATION** (hero tree
> **Wildstalker**, replacing Druid of the Claw) — every Feral-specific note in
> the old file was about a spec he no longer plays. **Equipped ilvl 153 → 263**
> (API avg 285). A **Miststalker's** Season-2 set is in across
> shoulders/legs/wrist/hands at 295. Gold **14,074 → 23,150**. Crests went from
> none to a real bank (**Hero 130 · Myth 20**). Currencies fresh (last login
> 2026-09-15 16:40 UTC).

**Alt of the user's main (Encomplete).** Guild **The Soggy Bottom Boys** (same
as Pollynomial; Encomplete is in Dungeon Dojo). Achievement points 9,245
(account-wide).

## Identity

- Night Elf **Druid**, active spec **Restoration**, hero tree **Wildstalker**
  — ★ **changed from Feral / Druid of the Claw** since the last sync.
  Balance and Feral loadouts are still saved.
- **Level 90 (cap)** · Alliance, Kil'jaeden · title *Knight-Lieutenant Hallick*
- Last login at fetch: 2026-09-15 16:40 UTC (fresh)

## Gear (equipped ilvl 263, API avg 285 — 2026-09-15)

The 22-point gap between worn (263) and API average (285) is the usual
best-in-bags inflation; **263 is the real number**.

| Slot | ilvl | Track | id | Item |
|---|---|---|---|---|
| Head | 272 | Adventurer 3/6 | 272242 | Miststalker's Cowl |
| Neck | 279 | Veteran 1/6 | 256970 | Loa-Blessed Beads |
| Shoulders | 295 | Champion 2/6 | 272244 | Miststalker's Spaulders |
| Chest | 266 | Adventurer 1/6 | 264554 | Frilly Leather Vest |
| Waist | **253** | — | 258926 | Tarnished Dawnlit Corsair's Belt |
| Legs | 295 | Champion 2/6 | 272243 | Miststalker's Cuisses |
| Feet | **253** | — | 258921 | Tarnished Dawnlit Corsair's Boots |
| Wrist | 295 | Champion 2/6 | 272246 | Miststalker's Wristbands |
| Hands | 295 | Champion 2/6 | 272241 | Miststalker's Grips |
| Ring 1 | 295 | Champion 2/6 | 272148 | Anguine Gyre |
| Ring 2 | 292 | Champion 1/6 | 275529 | Preyhunter's Circle |
| Trinket 1 | **165** | — | 251783 | Lost Idol of the Hash'ey |
| Trinket 2 | **198** | — | 251792 | Glorious Crusader's Keepsake |
| Back | **171** | — | 251132 | Speakeasy Shroud |
| Main Hand | 295 | Champion 2/6 | 272273 | Enshrined Ceremonial Scepter |

**★ The kit is bimodal, and the low half is the whole story.** Seven slots sit
at 292–295 on Champion tracks; five sit at **165–266 with no upgrade track at
all**. The two trinkets (165, 198) and the cloak (171) are **leveling-era
items** — roughly 100 item levels below the rest of the character and by far
the cheapest power available. Belt and boots (253, trackless
*Tarnished Dawnlit Corsair's*) are the next tier of the same problem.

**No enchants or gems on any slot.** Unclaimed, as at the last sync.

### Mist ladder — not on it yet

The S2 ladder (`../endgame/dawncrests.md:245-249`) needs a **282 high watermark
in every slot** for the first rung (*Adventurer of the Mist*). Hallick's worn
floor is **165**, so he is nowhere near it — and because the ladder is
per-slot, the three leveling pieces block it single-handedly.

⚠ **Ignore the digest's "Champion 50% discount: LIVE" line.** That is
`wowkb.character`'s hardcoded **Season 1** gate
(`tools/wowkb/character.py:494-496`) and is stale for S2 — the S1
"…of the Dawn" achievements are inert now that Dawncrests are dead. No
"…of the Mist" rung is earned on this account.

## Progress

- **Mythic+**: **no rated runs this season.**
- **Raids**: none recorded.

## Renown (account-wide, 2026-09-15)

Renown is account-wide, so this is identical to Encomplete's table —
see `encomplete-kiljaeden.md` § *Renown*. Midnight-relevant highlights:
Silvermoon Court **17** · Hara'ti **11** · The Singularity **11** ·
Amani Tribe **11** · Zul'jarra's Forces **6** · Ritual Sites **5**.

Delve companions: Valeera Sanguinar **80** · Brann Bronzebeard **45**.

## Professions

- **Herbalism** — Midnight **21/100** (unchanged since 07-11) · Classic 1/300
- **Alchemy** — Midnight **7/100** (unchanged) · Classic 1/300
- Cooking 124/300, Fishing 122/300 (Classic tiers)
- Artisan Alchemist's Moxie 20 · Artisan Herbalist's Moxie 65
- Herb/Alch is a self-sufficient gathering+consumables pair, but **neither
  Midnight tier has moved in two months** — this character is not yet a
  crafting asset.

## Currencies (Syndicator, 2026-09-15)

- **Gold 23,150g** (was 14,074 — **+9.1k**)
- **Mistcrests: Adventurer 26 · Veteran 40 · Champion 10 · Hero 130 · Myth 20.**
  ⚠ The shape is inverted against the gear: **Hero 130 is the big pile**, but
  every worn slot is Champion track or worse, so there is nothing Hero-track to
  spend it on. Champion **10** is the crest he actually needs and the one he has
  least of.
- **Midnight**: Voidlight Marl 6,073 · Tidal Spark Dust 5 · Nebulous Voidcore 1
- **Delves**: Undercoin 2,067 · Untainted Mana-Crystals 25 · Coffer Key Shards 248
- **Features**: Remnant of Anguish 467 · Field Accolade **157**
- **Season 2**: Venomblight Manaflux 3 *(= Catalyst charges)*
- **Zones**: Brimming Arcana 50 · Shard of Dundun 3
- Other: Community Coupons 60 · Trader's Tender 3,910 · Kej 5,000 ·
  Resonance Crystals 5,000 · Spirit Shard 27
- **Crafting mats (Syndicator items):** Spark of Radiance **7** ·
  Ascendant Voidshard **0**. ⚠ Spark of *Radiance* is the **Season 1** spark and
  does not craft S2 gear; the S2 line is **Tidal Spark Dust (5)**.

## This reset (PlannerState, 2026-09-15)

- **Great Vault:** all three rows empty on a fresh reset. *(Row labels in
  earlier snapshots were unreliable — PlannerState mislabelled every vault row
  until v0.9.0, fixed 2026-09-15; these are decoded correctly.)*
- **World bosses killed:** 0.
- ★ Important quests flagged: *Feathering the Nest*, *Spark of Tides*,
  *You've Seen it All Before*, *The Clarion Call*.
- Large untouched weekly backlog. Run `wowkb.plan --character Hallick` rather
  than working from the raw list by hand.

## Implications for advice

- **★ The three leveling slots — trinket 1 (165), trinket 2 (198), back (171) —
  are the entire near-term gearing story.** Any Season-2 drop, vendor piece or
  craft in those slots is worth ~100 item levels each. Nothing else on this
  character comes close.
- **Then belt and boots (253, trackless).** Trackless pieces cannot be crested;
  they must be replaced.
- **Crest mismatch:** Hero 130 banked with no Hero-track gear to put it on.
  Getting *any* Hero-track piece equipped unlocks that bank. Until then the
  binding constraint is Champion crests (10).
- **No enchants or gems anywhere** — cheap and entirely unclaimed. Encomplete
  is at Midnight Enchanting 42/100 and can supply most of these once he hits
  skill 50.
- ⚠ **Resto-specific KB is thin.** `../classes/druid/restoration/` should be the
  lookup path now that the spec changed; the old Feral notes below are historical.

## Talent audit (2026-07-02) — ⚠ SUPERSEDED, FERAL-ERA

Kept as a dated record only. **Hallick's active spec is now Restoration
(Wildstalker)**, so none of this describes the current build.

- *(Feral era)* Hero tree was **Druid of the Claw** (Ravage, Dreadful Wound,
  Wildshape Mastery, Twin Claw, Claw Rampage, …) — a full 14-node hero loadout.
- *(Feral era)* Leveling rotation page built at level 80:
  `../classes/druid/feral/leveling-rotation.html`.

## TODO

- [ ] **Restoration build/rotation docs** (`../classes/druid/restoration/`) —
      the spec swap makes this the live need; the existing Feral pages are now
      historical for this character.
- [ ] Audit the Resto talent loadout vs a reference build on real gear
- [ ] Replace the three leveling slots (both trinkets + cloak) — highest-value
      action on the character by a wide margin
- [ ] Level Midnight Herbalism/Alchemy (both static for two months)
- [ ] Enchants/gems on every slot once the low half stabilises
