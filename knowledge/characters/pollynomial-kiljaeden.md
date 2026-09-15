---
title: Pollynomial – Kil'jaeden (US) — paladin alt snapshot
patch: 12.1
fetched: 2026-09-15
reviewed: 2026-09-15
sources:
  - https://us.api.blizzard.com/profile/wow/character/kiljaeden/pollynomial?namespace=profile-us
  - PlannerState /ps dump + Syndicator (currencies + items), 2026-09-15
confidence: high
---

# Pollynomial – Kil'jaeden (US)

> **Snapshot** — character data is volatile (updates on logout). Re-fetch the
> live profile before answering any gear/progress question. Raw JSON:
> `raw/blizzard/pollynomial-*.json`.
>
> **Δ since 2026-08-30 — a strong two weeks.** **Equipped ilvl 299 → 308**
> (API avg 299 → 309), and the shape improved more than the number: **every slot
> except the cloak is now 308+**, and the **Season-2 *Consecrated Flame* 4-set is
> complete** (head/shoulders/legs/hands) with shoulders and legs at **321 Hero
> 6/6**. **First rated M+ runs of the season** (rating 572.8, 3 runs). Raid
> progress **2/8 → 4/8 LFR**. Gold **40,674 → 51,133**. ⚠ **Crest banks moved
> the wrong way** — Champion 155 → 65 and **Hero 120 → 0**, spent on the
> upgrades above. Currencies fresh (last login 2026-09-15 16:38 UTC).

**Paladin alt.** Guild **The Soggy Bottom Boys** (same as Hallick; Encomplete is
in Dungeon Dojo). 9,245 achievement points (account-wide).

## Identity

- Draenei **Paladin**, active spec **Retribution** (hero tree **Templar**)
- ⚠ **Protection and Holy loadouts are saved but not active.** Any tank or
  healer question about this character is about a spec they are not currently
  playing — the worn set below is the Ret set, there is no shield, and the main
  hand is a two-hander (*Realm Splitter*).
- **Level 90 (cap)** · Alliance, Kil'jaeden · title *Pollynomial Jenkins*
- Equipped ilvl **308** (API avg 309)
- Last login at fetch: 2026-09-15 16:38 UTC (fresh)

## Gear (worn ilvl 308, 2026-09-15)

| Slot | ilvl | Track | id | Item |
|---|---|---|---|---|
| Head | 308 | Champion 6/6 | 271465 | Warhelm of the Consecrated Flame *(S2 tier)* |
| Neck | 308 | Hero 2/6 | 272229 | Serpentine Talisman |
| Shoulders | **321** | Hero 6/6 | 271463 | Pauldrons of the Consecrated Flame *(S2 tier)* |
| Chest | 308 | Champion 6/6 | 156283 | Chestplate of Titanic Fury |
| Waist | 308 | Hero 2/6 | 171556 | Belt of the Forgotten Martyr |
| Legs | **321** | Hero 6/6 | 271464 | Greaves of the Consecrated Flame *(S2 tier)* |
| Feet | 308 | Champion 6/6 | 272256 | Pledgebearer's Sabatons |
| Wrist | 308 | Hero 2/6 | 272262 | Pledgebearer's Splints |
| Hands | 308 | Hero 2/6 | 271466 | Gauntlets of the Consecrated Flame *(S2 tier)* |
| Ring 1 | 308 | Hero 2/6 | 272147 | Colubrine Band |
| Ring 2 | 308 | Champion 6/6 | 272150 | Ouroboric Signet |
| Trinket 1 | 308 | Hero 2/6 | 265657 | Fiber of Living Agony |
| Trinket 2 | 308 | Champion 6/6 | 270173 | Zul'jin's Guillotine Technique |
| Back | **292** | Champion 1/6 | 275522 | Preyhunter's Refined Shawl |
| Main Hand | 308 | Champion 6/6 | 272274 | Realm Splitter |

**★ The Season 2 4-set is complete** — head, shoulders, legs and hands are all
*Consecrated Flame* (271463–271466). Shoulders and legs are **Hero 6/6, capped
at 321**; head and hands are Champion 6/6 / Hero 2/6 and still have room.

**Nine slots are at exactly 308 and four of them are Champion 6/6 (capped).**
Chest, feet, ring 2, trinket 2 and the main hand cannot be crested further —
308 is the Champion ceiling. They need **replacements**, not crests. The Hero
2/6 slots (neck, waist, wrist, hands, ring 1, trinket 1) are the ones crests
still move, toward a 321 ceiling.

**Still no enchants or gems on any slot.** Unchanged since 08-30 and still the
cheapest unclaimed power on the character — including the Great Vault Vendor's
socket-adding jewelbinder.

**Trinket 1 changed:** *Voracious Heart of Ula'tek* (302) → **Fiber of Living
Agony** moved into slot 1 at 308, and **Zul'jin's Guillotine Technique** (270173,
308 Champion 6/6) is the new trinket 2. The Voracious Heart — the #2-ranked
Paladin trinket on MythicSim's S2 list per the 08-30 note — is **no longer
equipped**. ⚠ That is worth a sim rather than an assumption: `/simc` export +
the `optimize-gear` skill.

### Mist ladder — one slot from Champion of the Mist

Judged against **worn** ilvl (the achievement uses the per-slot high watermark,
which the API doesn't expose, so worn gear is a lower bound):

| Rung | Needs (every slot) | Worn-gear standing |
|---|---|---|
| Adventurer of the Mist | 282 | ✓ cleared |
| Veteran of the Mist | 295 | ✗ — **cloak (292) alone** |
| Champion of the Mist | 308 | ✗ — **cloak (292) alone** |
| Hero of the Mist | 321 | ✗ — 13 slots short |

**★ The cloak is the only thing between this character and two ladder rungs at
once.** *Preyhunter's Refined Shawl* is **Champion 1/6**, whose ceiling is 308 —
so unlike Encomplete's capped shoulders, **this one is pure crest spend**:
5 ranks × 20 = **100 Champion Mistcrests** takes it 292 → 308 and clears both
*Veteran* and *Champion of the Mist*. He currently holds **65 Champion
Mistcrests**, so he is ~35 short.

⚠ Ignore the digest's "Champion 50% discount: LIVE" line — that is
`wowkb.character`'s hardcoded **Season 1** gate
(`tools/wowkb/character.py:494-496`), stale for S2.

## Progress

- **Mythic+**: **rating 572.8, 3 runs** — the first rated keys of the season
  (was "no rated runs" on 08-30). Timed **+6 The Blinding Vale (24.0m)**,
  timed +2 Ruby Life Pools, timed +2 Temple of Sethraliss.
- **Raid**: The Venomous Abyss [Raid Finder] **4/8** (was 2/8) ·
  The Tidebound Grotto [Raid Finder] 1/1

## Renown (account-wide, 2026-09-15)

Renown is account-wide — identical to Encomplete's table, see
`encomplete-kiljaeden.md` § *Renown*. Midnight-relevant highlights:
Silvermoon Court **17** (was 16) · Hara'ti **11** (was 10) · The Singularity
**11** (was 10) · Amani Tribe **11** (was 10) · Zul'jarra's Forces **6**
(was 5) · Ritual Sites **5**.

Delve companions: Valeera Sanguinar **80** (was 66) · Brann Bronzebeard **45**.

## Professions

- **Mining** — Classic 116/300 · Midnight **10/100** (was 5)
- **Jewelcrafting** — Classic 207/305 · *(still no Midnight tier started)*
- Fishing (secondary) — Classic 1/300 · Midnight 1/300
- Artisan Miner's Moxie 40 (was 20)

⚠ Both primaries are barely started on their Midnight tiers, so this character
is still not a crafting asset. **Jewelcrafting is the notable gap** — he wears
no gems and could eventually cut his own.

## This reset (PlannerState, 2026-09-15)

- **Great Vault:** all three rows empty on a fresh reset. *(Row labels in
  earlier snapshots were unreliable — PlannerState mislabelled every vault row
  until v0.9.0, fixed 2026-09-15; these are decoded correctly.)*
  (Was 3/3 in one row at the 08-30 fetch.)
- **World bosses killed:** 0.
- ★ Important quests flagged: *Feathering the Nest*, *An Artificer's Appeal*.
- Large untouched weekly backlog. Run `wowkb.plan --character Pollynomial`
  rather than working from the raw list by hand.

## Currencies (Syndicator, 2026-09-15)

- **Gold**: **51,133g** (was 40,674 — **+10.5k**)
- **Mistcrests: Adventurer 379 (+99) · Veteran 215 (+85) · Champion 65 (−90) ·
  Hero 0 (−120) · Myth 80 (+60).**
  ⚠ **Hero is fully spent and Champion is down to 65.** Adventurer 379 +
  Veteran 215 are dead weight — every worn slot is Champion track or better.
  The live stock is **65 Champion** (35 short of finishing the cloak) and
  **80 Myth**.
- **Midnight**: Voidlight Marl 18,553 · Tidal Spark Dust 7 · Nebulous Voidcore 2
- **Delves**: Undercoin 5,222 · Untainted Mana-Crystals 300 · Coffer Key Shards 100
- **Features**: Remnant of Anguish 2,285 · Field Accolade 359
- **Season 2**: Venomblight Manaflux 1 *(= Catalyst charges)*
- **Zones**: Brimming Arcana 420 · Corrosive Coin 3,211 · Shard of Dundun 2
- **Professions**: Artisan Miner's Moxie 40
- Other: Timewarped Badge 1,685 · Trader's Tender 3,910 · Community Coupons 333 ·
  Kej 1,500 · Resonance Crystals 750 · Honor 1
- **Crafting mats (items)**: Spark of Radiance **4** · Ascendant Voidshard **0**

⚠ **No Spark of Tides.** The 4 Sparks held are **Spark of Radiance**, the Season 1
spark — they do not craft Season 2 gear. The S2 line is **Tidal Spark Dust (7)**.

## Implications for advice

- **★ Spend Champion Mistcrests on the cloak.** 292 → 308 is 5 ranks (100
  crests, 65 in hand) and clears **both** *Veteran* and *Champion of the Mist*,
  turning on the 50% warband Champion discount for all four characters. It is
  the highest-leverage crest spend on the account.
- **Then: enchants and gems, still zero across 15 slots.** Free-ish power that
  has now gone unclaimed across two syncs.
- **Sim the trinket pair** — *Voracious Heart of Ula'tek* came out of the set
  and the replacement was not obviously an upgrade beyond item level.
- **Four Champion 6/6 slots (chest, feet, ring 2, main hand) are capped at 308**
  and need drops, not crests. Myth 80 is banked for when Hero/Myth-track pieces
  start landing.
