---
title: Warlock Destruction — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Warlock Destruction — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Fel Domination | 333889 | 1 | ACTIVE | 2,2 | — | — |
| Soul Leech | 1311653 | 1 | PASSIVE | 2,4 | — | — |
| Burning Rush | 111400 | 1 | ACTIVE | 2,6 | — | — |
| Fel Pact | 386113 | 1 | PASSIVE | 3,2 | — | 71931 |
| Demon Skin | 219272 | 2 | PASSIVE | 3,3 | — | 71931,71933 |
| Fel Armor | 386124 | 2 | PASSIVE | 3,5 | — | 71933,71949 |
| Fiendish Stride | 386110 | 1 | PASSIVE | 3,6 | — | 71949 |
| Demonic Embrace | 288843 | 1 | PASSIVE | 4,2 | — | 71932,71952 |
| Nightmare / Horrify | 386648 / 56244 | 1/1 | CHOICE | 4,4 | — | 71950,71952 |
| Demonic Fortitude | 386617 | 1 | PASSIVE | 4,6 | — | 71948,71950 |
| Banish | 710 | 1 | ACTIVE | 5,1 | — | 71930 |
| Curse of Exhaustion | 334275 | 1 | ACTIVE | 5,3 | — | 71916,71930 |
| Curse of Tongues | 1714 | 1 | ACTIVE | 5,5 | — | 71916,71922 |
| Infernal Beneficiary | 1265810 | 1 | PASSIVE | 5,6 | — | 71922 |
| Mortal Coil | 6789 | 1 | ACTIVE | 5,7 | — | 71922 |
| Pact of the Annihilan | 1270693 | 1 | PASSIVE | 6,2 | 8 | 71944,109847 |
| Demonic Circle | 268358 | 1 | ACTIVE | 6,4 | 8 | 109846,109847 |
| Pact of the Satyr | 1270691 | 1 | PASSIVE | 6,6 | 8 | 71942,109844,109846 |
| Improved Mortal Coil | 1265816 | 1 | PASSIVE | 6,7 | 8 | 71942 |
| Dark Pact | 108416 | 1 | ACTIVE | 7,1 | 8 | 110071 |
| Foul Mouth | 1265813 | 1 | PASSIVE | 7,2 | 8 | 110071 |
| Empowered Healthstone | 1271699 | 1 | PASSIVE | 7,3 | 8 | 100941,110071 |
| Abyss Walker | 389609 | 1 | PASSIVE | 7,4 | 8 | 100941 |
| Fortified Soul | 1271694 | 1 | PASSIVE | 7,5 | 8 | 100941,110072 |
| Teachings of the Black Harvest | 385881 | 1 | PASSIVE | 7,6 | 8 | 110072 |
| Gorefiend's Avarice | 1270701 | 1 | PASSIVE | 7,7 | 8 | 109845,110072 |
| Ichor of Devils / Frequent Donor | 386664 / 386686 | 1/1 | CHOICE | 8,1 | 8 | 71936 |
| Pact of the Eredar | 1270695 | 1 | PASSIVE | 8,3 | 8 | 71954,109840,110075 |
| Pact of the Nathrezim | 1270690 | 1 | PASSIVE | 8,5 | 8 | 71954,110074 |
| Demonic Resilience | 389590 | 1 | PASSIVE | 8,6 | 8 | 71923,71938,110074 |
| Empowered Drain Life | 1271689 | 1 | PASSIVE | 8,7 | 8 | 71923 |
| Strength of Will / Dark Accord | 317138 / 386659 | 1/1 | CHOICE | 9,2 | 23 | 71937,109843 |
| Demonic Gateway | 111771 | 1 | ACTIVE | 9,4 | 23 | 109843,110073 |
| Howl of Terror / Shadowfury | 5484 / 30283 | 1/1 | CHOICE | 9,6 | 23 | 71917,110073,110076 |
| Swift Artifice | 452902 | 1 | PASSIVE | 10,1 | 23 | 71956 |
| Soul Link | 108415 | 2 | PASSIVE | 10,3 | 23 | 71955,71956 |
| Frequent Traveler | 1265801 | 1 | PASSIVE | 10,4 | 23 | 71955 |
| Fel Synergy | 389367 | 2 | PASSIVE | 10,5 | 23 | 71947,71955 |
| Oppressive Darkness | 1270255 | 1 | PASSIVE | 10,7 | 23 | 71947 |
| Pact of Gluttony | 386689 | 1 | PASSIVE | 11,2 | 23 | 71918,109842 |
| Soulburn | 385899 | 1 | ACTIVE | 11,4 | 23 | 71924,109841,109842 |
| Blight of Weakness / Blight of Tongues | 1271748 / 1271802 | 1/1 | CHOICE | 11,6 | 23 | 71924,71941 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Chaos Bolt | 116858 | 1 | ACTIVE | 2,18 | — | — |
| Conflagrate | 17962 | 1 | ACTIVE | 3,17 | — | 110282 |
| Rain of Fire / Rain of Fire | 5740 / 1214467 | 1/1 | CHOICE | 3,19 | — | 110282 |
| Improved Conflagrate | 231793 | 1 | PASSIVE | 4,16 | — | 72068 |
| Backdraft | 196406 | 1 | PASSIVE | 4,17 | — | 72068 |
| Practiced Chaos | 1244284 | 1 | PASSIVE | 4,19 | — | 72069 |
| Roaring Blaze | 1244310 | 1 | PASSIVE | 4,20 | — | 72069 |
| Explosive Potential | 388827 | 1 | PASSIVE | 5,16 | — | 72067,108680 |
| Mayhem / Havoc | 387506 / 80240 | 1/1 | CHOICE | 5,18 | — | 72067,108678 |
| Scalding Flames | 388832 | 1 | PASSIVE | 5,20 | — | 72065,108678 |
| Shadowburn | 17877 | 1 | ACTIVE | 6,15 | 8 | 72059 |
| Backlash | 387384 | 2 | PASSIVE | 6,17 | 8 | 71979,72059 |
| Improved Havoc | 1244460 | 1 | PASSIVE | 6,18 | 8 | 71979 |
| Ashen Remains | 387252 | 2 | PASSIVE | 6,19 | 8 | 71973,71979 |
| Cataclysm | 152108 | 1 | ACTIVE | 6,21 | 8 | 71973 |
| Fiendish Cruelty | 1245633 | 1 | PASSIVE | 7,15 | 8 | 72060 |
| Chaotic Inferno | 1244788 | 1 | PASSIVE | 7,16 | 8 | 71983,72060 |
| Flashpoint | 387259 | 1 | PASSIVE | 7,17 | 8 | 71983 |
| Summon Infernal | 1122 | 1 | ACTIVE | 7,18 | 8 | 71961,71969,71983 |
| Emberstorm | 454744 | 1 | PASSIVE | 7,19 | 8 | 71969 |
| Fire and Brimstone | 196408 | 1 | PASSIVE | 7,20 | 8 | 71969,71974 |
| Lake of Fire | 1244877 | 1 | PASSIVE | 7,21 | 8 | 71974 |
| Reverse Entropy / Internal Combustion | 205148 / 266134 | 1/1 | CHOICE | 8,16 | 8 | 71972,72061,101994 |
| Crashing Chaos / Rain of Chaos | 417234 / 266086 | 1/1 | CHOICE | 8,18 | 8 | 71985 |
| Summoner's Embrace / Grimoire of Sacrifice | 453105 / 108503 | 1/1 | CHOICE | 8,20 | 8 | 71982,72062,102427 |
| Ruin | 387103 | 2 | PASSIVE | 9,16 | 20 | 71980 |
| Improved Chaos Bolt | 456951 | 1 | PASSIVE | 9,17 | 20 | 71960,71980 |
| Destructive Rapidity | 1244928 | 1 | PASSIVE | 9,19 | 20 | 71960,71971 |
| Devastation | 454735 | 2 | PASSIVE | 9,20 | 20 | 71971 |
| Dimensional Rift / Soul Fire | 1280868 / 6353 | 1/1 | CHOICE | 10,15 | 20 | 72066 |
| Chaos Incarnate | 387275 | 1 | PASSIVE | 10,17 | 20 | 72066,101992 |
| Conflagration of Chaos | 387108 | 1 | PASSIVE | 10,18 | 20 | 71964,101992 |
| Diabolic Embers | 387173 | 1 | PASSIVE | 10,19 | 20 | 71964,110281 |
| Demonfire Infusion / Channel Demonfire | 1214442 / 196447 | 1/1 | CHOICE | 10,21 | 20 | 110281 |
| Avatar of Destruction | 1245089 | 1 | PASSIVE | 11,15 | 20 | 108681 |
| Inferno | 1280483 | 1 | PASSIVE | 11,17 | 20 | 71966 |
| Alythess's Ire | 1244941 | 1 | PASSIVE | 11,19 | 20 | 71968 |
| Raging Demonfire | 387166 | 1 | PASSIVE | 11,21 | 20 | 72064 |
| Embers of Nihilam | 1265770 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: Hellcaller

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Wither | 445468 | 1 | ACTIVE | 1,23 | — | — |
| Xalan's Ferocity | 440044 | 1 | PASSIVE | 2,22 | — | 94840 |
| Blackened Soul | 440043 | 1 | PASSIVE | 2,23 | — | 94840 |
| Xalan's Cruelty | 440040 | 1 | PASSIVE | 2,24 | — | 94840 |
| Through the Felvine | 1266799 | 1 | PASSIVE | 2,25 | — | 94840 |
| Curse of the Satyr / Aura of Enfeeblement | 440057 / 440059 | 1/1 | CHOICE | 3,22 | — | 94853 |
| Hatefury Rituals / Bleakheart Tactics | 440048 / 440051 | 1/1 | CHOICE | 3,23 | — | 94837 |
| Zevrim's Resilience / Illhoof's Design | 440065 / 440070 | 1/1 | CHOICE | 3,24 | — | 94845 |
| Devil Fruit | 1266805 | 1 | PASSIVE | 3,25 | — | 109836 |
| Mark of Xavius | 440046 | 1 | PASSIVE | 4,22 | — | 94822 |
| Seeds of Their Demise | 440055 | 1 | PASSIVE | 4,23 | — | 94854 |
| Mark of Peroth'arn | 440045 | 1 | PASSIVE | 4,24 | — | 94835 |
| Alzzin's Iniquity | 1266803 | 1 | PASSIVE | 4,25 | — | 109835 |
| Malevolence | 442726 | 1 | ACTIVE | 5,23 | — | 94829,94834,94844,109834 |

## Hero: Diabolist

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Diabolic Ritual | 428514 | 1 | PASSIVE | 7,10 | — | — |
| Cloven Souls | 428517 | 1 | PASSIVE | 8,9 | — | 94855 |
| Touch of Rancora | 429893 | 1 | PASSIVE | 8,10 | — | 94855 |
| Secrets of the Coven | 428518 | 1 | PASSIVE | 8,11 | — | 94855 |
| Diabolic Oculi | 1268709 | 1 | PASSIVE | 8,12 | — | 94855 |
| Soul-Etched Circles / Annihilan's Bellow | 428911 / 429072 | 1/1 | CHOICE | 9,9 | — | 94849 |
| Cruelty of Kerxan / Infernal Machine | 429902 / 429917 | 1/1 | CHOICE | 9,10 | — | 94856 |
| Infernal Vitality / Infernal Bulwark | 429115 / 429130 | 1/1 | CHOICE | 9,11 | — | 94826 |
| Looks That Kill | 1268713 | 1 | PASSIVE | 9,12 | — | 109833 |
| Flames of Xoroth | 429657 | 1 | PASSIVE | 10,9 | — | 94836 |
| Abyssal Dominion | 429581 | 1 | PASSIVE | 10,10 | — | 94848 |
| Gloom of Nathreza | 429899 | 1 | PASSIVE | 10,11 | — | 94852 |
| Mind's Eyes | 1268716 | 1 | PASSIVE | 10,12 | — | 109832 |
| Ruination | 428522 | 1 | PASSIVE | 11,10 | — | 94831,94833,94843,109831 |
