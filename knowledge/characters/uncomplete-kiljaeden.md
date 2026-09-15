---
title: Uncomplete – Kil'jaeden (US) — demon hunter alt snapshot
patch: 12.1
fetched: 2026-09-15
reviewed: 2026-09-15
sources:
  - https://us.api.blizzard.com/profile/wow/character/kiljaeden/uncomplete?namespace=profile-us
  - PlannerState /ps dump + Syndicator (currencies + items), 2026-09-15
confidence: high
---

# Uncomplete – Kil'jaeden (US)

> **Snapshot** — character data is volatile (updates on logout). Re-fetch the
> live profile before answering any gear/progress question. Raw JSON:
> `raw/blizzard/uncomplete-*.json`. Pull with
> `uv run python -m wowkb.character Uncomplete --realm kiljaeden`.
>
> **Δ since 2026-07-16 — the full re-sync the 08-15 spot-correction said was
> owed.** The body below was a `patch: 12.0.7` Season-1 snapshot at ilvl 260
> with a "spot-corrected identity, rest is stale" banner; it has been rewritten
> from live data. **Equipped ilvl 260 → 300** (API avg 301). **Active spec is
> Havoc / Fel-Scarred**, confirming the 08-15 correction (the 07-16 file said
> Devourer / Annihilator). **Two Season-2 *Abyssal Doomhound* tier pieces are in**
> — chest at **321 Hero 6/6** — and the warglaive pair went to **321 / 308**.
> Crests rebalanced into Mistcrests (**Champion 100 · Hero 85 · Myth 30**).
> Gold **21,774 → 35,610**. Currencies fresh (last login 2026-09-15 16:29 UTC).

**Alt on the user's account (LLOYDCHRISTMAS), alongside Encomplete (main,
Demonology warlock), Pollynomial (Ret paladin) and Hallick (Resto druid).**
Achievement points 9,245 (account-wide). No guild, no title.

## Identity

- Night Elf **Demon Hunter**, active spec **Havoc**, hero tree **Fel-Scarred**.
  Devourer and Vengeance loadouts also saved.
  *(This supersedes the 07-16 file's "active spec Devourer / Annihilator" and
  confirms the 08-15 spot-correction.)*
- Per the 08-15 loadout read, **three Havoc loadouts exist**: the active one is
  the single-target build (**Exergy**, **Dancing with Fate**, Essence Break, **no
  A Fire Inside**, so Immolation Aura is **one charge**); a second is the M+/AoE
  build (**A Fire Inside**, Inertia, Ragefire, Screaming Brutality).
  ⚠ Not re-read this sync — re-check with
  `wowkb.blizzard get /profile/wow/character/kiljaeden/uncomplete/specializations`
  before quoting which loadout is live.
- **Level 90 (cap)** — dinged 2026-07-09 · Alliance, Kil'jaeden

## Gear (equipped ilvl 300, API avg 301 — 2026-09-15)

| Slot | ilvl | Track | id | Item |
|---|---|---|---|---|
| Head | 305 | Hero 1/6 | 271537 | Abyssal Doomhound's Relentless Stare *(S2 tier)* |
| Neck | 305 | Hero 1/6 | 272229 | Serpentine Talisman |
| Shoulders | 295 | Champion 2/6 | 272244 | Miststalker's Spaulders |
| Chest | **321** | Hero 6/6 | 271540 | Abyssal Doomhound's Coreguard *(S2 tier)* |
| Waist | 305 | Hero 1/6 | 156208 | Waistguard of the Creator |
| Legs | 295 | Champion 2/6 | 272243 | Miststalker's Cuisses |
| Feet | 295 | Champion 2/6 | 272240 | Miststalker's Striders |
| Wrist | 305 | Hero 1/6 | 272246 | Miststalker's Wristbands |
| Hands | **269** | — | 250034 | Devouring Reaver's Essence Grips *(S1 tier)* |
| Ring 1 | 292 | Champion 1/6 | 275528 | Preyhunter's Ring |
| Ring 2 | 292 | Champion 1/6 | 275529 | Preyhunter's Circle |
| Trinket 1 | 295 | Champion 2/6 | 248583 | Drum of Renewed Bonds |
| Trinket 2 | 305 | Hero 1/6 | 251785 | Void-Reaper's Libram |
| Back | 298 | Champion 3/6 | 272230 | Pledgebearer's Pall |
| Main Hand | **321** | Hero 6/6 | 272277 | Spirit-Reaver |
| Off Hand | 308 | Champion 6/6 | 272277 | Spirit-Reaver |

**Tier: 2 of 4 Season-2 pieces.** Head (271537) and chest (271540) are
*Abyssal Doomhound*, the **Season 2 Demon Hunter set** — the item-id range
271535–271540 is corroborated in
`../classes/demon-hunter/havoc/maxroll-raid.md:418-426`.
⚠ **`../classes/warlock/demonology/gearing.md:17` attributes those same items
(271535–271540) to an "S2 Demo set" — that is a misattribution; they are the DH
set.** Filed in `../_meta/kb-inbox.md`.

**★ Hands (269, *Devouring Reaver's Essence Grips*) is the Season 1 set piece and
the one broken slot.** It is **trackless** — 36 item levels below the next-lowest
slot and impossible to crest. It must be **replaced**, and replacing it with an
*Abyssal Doomhound* glove would also take the character from 2pc to 3pc. Route:
the S2 set vendor, the Catalyst (1 Venomblight Manaflux banked), or a drop.

**The warglaive pair is split:** *Spirit-Reaver* main hand at **321 Hero 6/6**
(capped) and the off-hand copy at **308 Champion 6/6** (also capped). Both are at
their track ceilings, so the off-hand needs a replacement to close the 13-point
gap, not crests.

**No enchants or gems detected on any slot** — unchanged since 07-16 and still
unclaimed.

### Mist ladder — the gloves block the first rung

Judged against **worn** ilvl (the achievement uses the per-slot high watermark,
which the API doesn't expose, so this is a lower bound):

| Rung | Needs (every slot) | Worn-gear standing |
|---|---|---|
| Adventurer of the Mist | 282 | ✗ — **hands (269) alone** |
| Veteran of the Mist | 295 | ✗ — hands + both rings (292) |
| Champion of the Mist | 308 | ✗ — 9 slots short |

**One slot — the 269 gloves — is the only thing between this character and
*Adventurer of the Mist*.** Both rings (292, Champion 1/6) are pure crest spend
after that: 292 → 295 is a single rank each, and → 308 is the Champion ceiling.

⚠ Ignore the digest's "Champion 50% discount: LIVE" line — that is
`wowkb.character`'s hardcoded **Season 1** gate
(`tools/wowkb/character.py:494-496`), stale for S2. The account holds no
"…of the Mist" rung.

## Progress

- **Mythic+**: **no rated runs this season.** *(The 07-16 file's 166.1 rating
  was Season 1 and does not carry.)*
- **Raids**: none recorded.

## Renown (account-wide, 2026-09-15)

Renown is account-wide — identical to Encomplete's table, see
`encomplete-kiljaeden.md` § *Renown*. Midnight-relevant highlights:
Silvermoon Court **17** · Hara'ti **11** · The Singularity **11** ·
Amani Tribe **11** · Zul'jarra's Forces **6** · Ritual Sites **5**.

Delve companions: Valeera Sanguinar **80** (was 46) · Brann Bronzebeard **45**.

## Professions

- **Fishing** (secondary) — Classic 1/300 · Midnight 1/300
- **Cooking** (secondary) — Classic 1/300 · Midnight 1/100 *(new since 07-16)*
- **Still no primary professions.** The open question from the last sync stands:
  the warband covers Tailoring/Enchanting (Encomplete), Herb/Alch (Hallick) and
  Mining/JC (Pollynomial) — a Leatherworking or Inscription slot is the gap.

## Currencies (Syndicator, 2026-09-15)

- **Gold: 35,610g** (was 21,774 — **+13.8k**)
- **Mistcrests: Adventurer 128 · Veteran 80 · Champion 100 · Hero 85 · Myth 30.**
  *(Not comparable to the 07-16 Dawncrest figures — Dawncrests are a dead S1
  currency.)* **Champion 100 is the spendable pile** and matches the need: both
  rings are Champion 1/6 with room to 308.
- **Midnight**: Voidlight Marl 19,188 · Tidal Spark Dust 7
- **Delves**: Undercoin 3,707 · Untainted Mana-Crystals 90 ·
  Coffer Key Shards 219 · Restored Coffer Key 3
- **Features**: Remnant of Anguish 1,690 · **Field Accolade 712** (was 1,001 —
  **−289**, spent) · Illusionary Coin 50
- **Season 2**: Venomblight Manaflux **3** *(= Catalyst charges)*
- **Zones**: Brimming Arcana 240 · Corrosive Coin 766 · Shard of Dundun 1
- Other: Timewarped Badge 2,960 · Trader's Tender 3,910 · Community Coupons 107
- **Crafting mats (Syndicator items):** Spark of Radiance **10** ·
  Ascendant Voidshard **2**. ⚠ Spark of *Radiance* is the **Season 1** spark and
  does not craft S2 gear; the S2 line is **Tidal Spark Dust (7)**.
- ⚠ **Nebulous Voidcores no longer appear in the dump** (4 banked at 07-16).
  A missing row means "no balance reported" — spent, or the row is retired.
  Don't plan against it.

## This reset (PlannerState, 2026-09-15)

- **Great Vault:** all three rows empty on a fresh reset. *(Row labels in
  earlier snapshots were unreliable — PlannerState mislabelled every vault row
  until v0.9.0, fixed 2026-09-15; these are decoded correctly.)*
- **World bosses killed:** 0.
- ★ Important quests flagged: *Feathering the Nest*, *The Magisters' Call*,
  *Upgrade Practicum*.
- Large untouched weekly backlog. Run `wowkb.plan --character Uncomplete`
  rather than working from the raw list by hand.

## Implications for advice

- **★ Replace the 269 gloves.** One slot, and it simultaneously (a) is the only
  thing blocking *Adventurer of the Mist*, (b) is 36 ilvls below everything
  else, and (c) would take the S2 tier set from 2pc to 3pc if the replacement is
  an *Abyssal Doomhound* glove. Nothing else on this character is close.
- **Then crest both rings** (292, Champion 1/6 — 100 Champion Mistcrests in
  hand, ceiling 308) and **replace the 308 off-hand glaive** (Champion 6/6,
  capped, 13 below the main hand).
- **Enchants and gems: zero across the character.** Unclaimed since he hit cap.
- **Spec routing:** `../classes/demon-hunter/havoc/` is the live path
  (Fel-Scarred hero tree). The Devourer/Vengeance pages apply only to the saved,
  inactive loadouts.

## Gearing plan — see the per-slot chart

The active plan (per-slot cache/crest targets + the accolade-allocation
heuristic) lives in **`uncomplete-plan.md`** (mirrors `encomplete-plan.md`).
⚠ That plan was written at ilvl 260 in Season 1 and is **due a rewrite** against
the 300-ilvl Season-2 state above.

## TODO

- [x] **Level to 90** — done 2026-07-09.
- [x] **Full re-sync** owed since the 2026-08-15 spot-correction — done
      2026-09-15.
- [ ] Rewrite `uncomplete-plan.md` for the Season-2 / ilvl-300 state
- [ ] Havoc build/rotation audit vs the simc Fel-Scarred reference on real gear
- [ ] Decide primary professions (the warband's remaining gap)
- [ ] Enchants + gems on every slot
