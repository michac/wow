---
title: Aqir Invasions — Hourly Zone-Wide Public Events (Midnight 12.1.5+)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - https://worldofwarcraft.com/en-us/news/24304162            # 12.1.5 Content Update Notes, "Aqir Invasions" section + Oct 14 hotfix (tier 1; archived ../_meta/patch-notes/12.1.5.md)
  - https://www.method.gg/guides/aqir-invasions-midnight-world-event-overview-patch-12-1-5  # rewards, objective names, boss name (tier 3, dated 2026-10-09 — pre-launch)
  - https://warcraft.wiki.gg/wiki/Aqir_Invasions              # stub; corroboration only (tier 4)
confidence: medium
---

# Aqir Invasions (12.1.5 "Promise of Tomorrow" onward)

**New in 12.1.5** (live 2026-10-13), unchanged structurally through 12.1.7.
An Aqir Invasion is a **zone-wide public event in Eversong or Zul'Aman**. For
**ten minutes each hour** the zone runs a series of public-event scenarios,
one after another, and the window ends in a **boss fight**. Rewards scale with
how many objectives the zone completes before the ten minutes are up.
[T1: 12.1.5 Content Update Notes]

The structure (zones, ten-minute hourly window, six scenario types, eight
affixes, closing boss) is Tier-1. The **reward** and **timing-detail** sections
below come from Tier-3 and pre-launch sources and carry `confidence: medium`.

## Structure

- **Where:** Eversong or Zul'Aman, one at a time. [T1] Method (Tier 3) says
  the zone **alternates weekly**. It also writes "Silvermoon City" for
  Eversong in one place; Tier-1 says Eversong.
- **When:** ten minutes every hour. [T1] Method says the event starts **at the
  top of the hour**, and the boss then stays up for **5 minutes** before it
  despawns if nobody kills it.
- **Scenarios:** six types, **three combat and three non-combat**. [T1]
  Method names the six objectives as *Disrupt Aqir*, *Aid Defenders!*,
  *Aqir Nesting Grounds*, *Whack the Aqir*, *Aerial Assault* and
  *Reinforce Defenses*. Tier-1 does not say which three are the combat ones.
- **Boss:** each invasion ends in a boss fight. [T1] There are **three boss
  types**, and since the 2026-10-14 hotfix the game picks one at random
  (see Hotfixes). Method calls the boss the **Aqir Monstrosity**. The other
  two types are not named in any source we have.

## Affixes

Every **combat** scenario rolls **one of eight** affixes. [T1, verbatim
meanings from the 12.1.5 notes]

| Affix | Effect |
|---|---|
| **Void Protection** | Chance for an Aqir Voidweaver to appear. It puts a protective barrier on every other aqir. |
| **Aqir Burrower** | Several aqir burrow through the area and knock anyone who gets close into the sky. |
| **Void Sphere** | Void Spheres move around the area and try to trap players inside them. |
| **Astalor's Anguish** | Astalor's Anguish Crystals explode, damaging the aqir **and** any player caught in the blast. |
| **Swarms!** | Every aqir enemy is replaced by swarms of smaller aqir. |
| **Aqir Elites** | Every aqir enemy is replaced by fewer, stronger aqir. |
| **Void Infestation** | Some aqir are void-infested. They explode a few seconds into combat, damaging players and infecting other aqir. |
| **Web Weavers** | Chance for an Aqir Webweaver to spawn. If its channel is not interrupted, it webs a player. |

Kill the Voidweaver first on Void Protection, interrupt the Webweaver on
Web Weavers, and stay out of crystal blasts on Astalor's Anguish.

## Rewards (Tier 3/4, pre-launch, medium confidence)

Tier-1 says only that groups "will be rewarded for completing as many
objectives as possible before the ten-minute window closes." What follows is
from Method (2026-10-09, written before launch), with web-search aggregators
as partial corroboration:

- **Currency: Voidlight Marl**, earned from objectives. It is spent at the
  Aqir Invasion vendor. Aggregators name the vendor **Estelia Archtender**.
- **Aqir Research Satchel** from killing the boss: crests, Coffer Key Shards
  and an **Aqir Research Token**. Method says the token comes only from your
  **first invasion completion each week**.
- **Reputation: Aqir Research Enclave.** It offers a mount and **catch-up
  tokens for the other Midnight renowns**, bought with Aqir Research Tokens.
  One aggregator names the mount **Corrupted Swarmer** (2,500 Voidlight Marl,
  Exalted with the Enclave). No Tier-1 source confirms that.
- **Achievements:** aggregators list three invasion achievements that together
  give the title **Bane of the Swarm**. Examples are *No Hives Left Standing*
  (complete all six scenarios) and *Driving Back the Swarm* (10 invasions).
  Unverified.

## Hotfixes

- **2026-10-14:** the final boss now picks randomly among the three boss
  types. Before the fix it was not randomizing. [T1:
  `../_meta/patch-notes/12.1.5.md`, Oct 14 hotfixes]
- No Aqir Invasion changes are listed in the 12.1.7 notes.

## TODO / open questions

- [ ] **Confirm the reward table against Tier 1 or game data.** This covers
      the satchel's crest tier and amount, the Voidlight Marl vendor list and
      costs, the Enclave renown track, and the mount. Sources: wago.tools DB2
      `CurrencyTypes` (Voidlight Marl), `Faction` (Aqir Research Enclave) and
      `ItemSparse` (satchel and mount), the Wowhead NPC page for the vendor,
      and the Icy Veins Aqir Invasions guide
      (https://www.icy-veins.com/wow/aqir-invasions-guide, which returned 403
      on fetch 2026-12-19). @verify-ingame
- [ ] Is there an unlock quest? Aggregators cite *The Aqir Swarm* in
      Silvermoon City (Lor'themar Theron). Method says there is no intro quest.
- [ ] Which three scenarios are the combat ones, and what are the names of the
      other two boss types. Source: in-game, or the Wowhead NPC database.
- [ ] Confirm the weekly Eversong / Zul'Aman alternation, and whether the
      game shows which zone is active (map pin, calendar).
- [ ] Do invasions credit any Great Vault row or a weekly quest? No source
      says so.
