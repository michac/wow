---
title: Warlock Demonology — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Warlock Demonology — talents (12.1.7)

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
| Hand of Gul'dan | 105174 | 1 | ACTIVE | 2,18 | — | — |
| Demoniac | 426115 | 1 | ACTIVE | 3,17 | — | 101891 |
| Call Dreadstalkers | 104316 | 1 | ACTIVE | 3,19 | — | 101891 |
| Dominant Hand | 1276433 | 1 | PASSIVE | 4,16 | — | 109244 |
| Fel Intellect | 1250372 | 1 | PASSIVE | 4,17 | — | 109244 |
| Practiced Rituals | 1250375 | 1 | PASSIVE | 4,19 | — | 101894 |
| Dreadlash | 264078 | 1 | PASSIVE | 4,20 | — | 101894 |
| Imp-erator | 416230 | 1 | PASSIVE | 5,16 | — | 109250,110195 |
| Implosion / Power Siphon | 196277 / 264130 | 1/1 | CHOICE | 5,18 | — | 109250,109251 |
| Summon Felguard | 30146 | 1 | ACTIVE | 5,20 | — | 101888,109251 |
| Infernal Rapidity | 1263941 | 1 | PASSIVE | 6,15 | 8 | 101923 |
| Rune of Shadows | 453744 | 2 | PASSIVE | 6,17 | 8 | 101893,101923 |
| Carnivorous Stalkers | 386194 | 2 | PASSIVE | 6,19 | 8 | 101893,109257 |
| Fel Armaments | 1263935 | 1 | PASSIVE | 6,21 | 8 | 109257 |
| Imp Gang Boss | 1250768 | 1 | PASSIVE | 7,15 | 8 | 109934 |
| Demonic Brutality | 453908 | 1 | PASSIVE | 7,16 | 8 | 101914,109934 |
| Inner Demons | 267216 | 1 | PASSIVE | 7,17 | 8 | 101914 |
| Summon Demonic Tyrant | 265187 | 1 | ACTIVE | 7,18 | 8 | 101887,101914 |
| Blighted Maw | 1276956 | 1 | PASSIVE | 7,19 | 8 | 101887 |
| Improved Demonic Tactics | 453800 | 1 | PASSIVE | 7,20 | 8 | 101887,109936 |
| Empowered Felstorm | 1279575 | 1 | PASSIVE | 7,21 | 8 | 109936 |
| Spiteful Reconstitution | 428394 | 1 | PASSIVE | 8,16 | 8 | 101920,109253,110194 |
| Tyrant's Oblation | 1276746 | 1 | PASSIVE | 8,17 | 8 | 101905 |
| Antoran Armaments | 1250921 | 1 | PASSIVE | 8,19 | 8 | 101905 |
| Flametouched | 453699 | 1 | PASSIVE | 8,20 | 8 | 101892,109248,110192 |
| Demonic Knowledge | 386185 | 2 | PASSIVE | 9,16 | 20 | 110193 |
| Sacrificed Souls | 267214 | 1 | PASSIVE | 9,17 | 20 | 110191,110193 |
| Reign of Tyranny | 1276748 | 1 | PASSIVE | 9,18 | 20 | 109241,110191 |
| Master Summoner | 1240189 | 1 | PASSIVE | 9,19 | 20 | 101909,109241 |
| Demonic Calling | 1276947 | 2 | PASSIVE | 9,20 | 20 | 101909 |
| Doom | 460551 | 1 | PASSIVE | 10,15 | 20 | 109249 |
| Hellbent Commander | 1250897 | 1 | PASSIVE | 10,17 | 20 | 101886,109249,110201 |
| Grimoire: Imp Lord / Grimoire: Fel Ravager | 1276452 / 1276467 | 1/1 | CHOICE | 10,19 | 20 | 101903,101908,110201 |
| Summon Vilefiend | 1251778 | 1 | PASSIVE | 10,21 | 20 | 101903 |
| Summon Doomguard | 1276672 | 1 | ACTIVE | 11,15 | 20 | 110200 |
| To Hell and Back | 1281511 | 1 | PASSIVE | 11,17 | 20 | 110198 |
| Stabilized Portals | 1276661 | 1 | PASSIVE | 11,19 | 20 | 110197 |
| Mark of Shatug / Mark of F'harg | 455449 / 455450 | 1/1 | CHOICE | 11,21 | 20 | 109252 |
| Dominion of Argus | 1276163 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: Soul Harvester

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Demonic Soul | 449614 | 1 | PASSIVE | 2,10 | — | — |
| Necrolyte Teachings | 449620 | 1 | PASSIVE | 3,9 | — | 94851 |
| Soul Anathema | 449624 | 1 | PASSIVE | 3,10 | — | 94851 |
| Demoniac's Fervor | 449629 | 1 | PASSIVE | 3,11 | — | 94851 |
| Manifested Avarice | 1268884 | 1 | PASSIVE | 3,12 | — | 94851 |
| Gorebound Fortitude / Friends In Dark Places | 449701 / 449703 | 1/1 | CHOICE | 4,9 | — | 94825 |
| Shared Fate / Feast of Souls | 449704 / 449706 | 1/1 | CHOICE | 4,10 | — | 94847 |
| Eternal Servitude / Gorefiend's Resolve | 449707 / 389623 | 1/1 | CHOICE | 4,11 | — | 94832 |
| Shared Vessel | 1268889 | 1 | PASSIVE | 4,12 | — | 109839 |
| Wicked Reaping | 449631 | 1 | PASSIVE | 5,9 | — | 94850 |
| Quietus | 449634 | 1 | PASSIVE | 5,10 | — | 94823 |
| Sataiel's Volition | 449637 | 1 | PASSIVE | 5,11 | — | 94824 |
| Eternal Hunger | 1268903 | 1 | PASSIVE | 5,12 | — | 109838 |
| Shadow of Death | 449638 | 1 | PASSIVE | 6,10 | — | 94821,94838,94846,109837 |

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
