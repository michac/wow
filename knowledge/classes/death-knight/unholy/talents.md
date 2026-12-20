---
title: Death Knight Unholy — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Death Knight Unholy — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Icebound Fortitude | 48792 | 1 | ACTIVE | 2,2 | — | — |
| Death Strike | 49998 | 1 | ACTIVE | 2,4 | — | — |
| Raise Dead | 46585 | 1 | ACTIVE | 2,6 | — | — |
| Runic Attenuation | 207104 | 1 | PASSIVE | 3,2 | — | 76081 |
| Improved Death Strike | 374277 | 1 | PASSIVE | 3,4 | — | 76071 |
| Cleaving Strikes | 316916 | 1 | PASSIVE | 3,6 | — | 76072 |
| Mind Freeze | 47528 | 1 | ACTIVE | 4,1 | — | 76045 |
| Blinding Sleet | 207167 | 1 | ACTIVE | 4,2 | — | 76045 |
| Gloom Ward | 391571 | 2 | PASSIVE | 4,3 | — | 76045,76067 |
| March of Darkness / Wraith Walk | 391546 / 212552 | 1/1 | CHOICE | 4,4 | — | 76067 |
| Unholy Momentum | 374265 | 2 | PASSIVE | 4,5 | — | 76067,76073 |
| Control Undead | 111673 | 1 | ACTIVE | 4,6 | — | 76073 |
| Enfeeble | 392566 | 1 | PASSIVE | 4,7 | — | 76073 |
| Coldthirst | 378848 | 1 | PASSIVE | 5,1 | — | 76084 |
| Proliferating Chill | 373930 | 1 | PASSIVE | 5,2 | — | 76044,76052,76084 |
| Permafrost | 207200 | 1 | PASSIVE | 5,3 | — | 76052 |
| Veteran of the Third War | 48263 | 1 | PASSIVE | 5,4 | — | 76052,76069,76074 |
| Death Pact | 48743 | 1 | ACTIVE | 5,5 | — | 76069 |
| Brittle | 374504 | 1 | PASSIVE | 5,6 | — | 76059,76069,110029 |
| Blood Bond | 1267028 | 1 | PASSIVE | 5,7 | — | 110029 |
| Icy Talons | 194878 | 1 | PASSIVE | 6,2 | 8 | 76066,76083,101708 |
| Death Notes | 1266819 | 1 | PASSIVE | 6,3 | 8 | 76066 |
| Anti-Magic Zone | 51052 | 1 | ACTIVE | 6,4 | 8 | 76066,76068,76075 |
| Death Defiance | 1266818 | 1 | PASSIVE | 6,5 | 8 | 76075 |
| Unholy Bond | 374261 | 1 | PASSIVE | 6,6 | 8 | 76060,76061,76075 |
| Ice Prison | 454786 | 1 | PASSIVE | 7,1 | 8 | 76085 |
| Asphyxiate / Death's Reach | 221562 / 276079 | 1/1 | CHOICE | 7,3 | 8 | 76065,76085,110030 |
| Assimilation | 374383 | 1 | PASSIVE | 7,4 | 8 | 76065 |
| Anti-Magic Barrier | 205727 | 1 | PASSIVE | 7,5 | 8 | 76065,76076,110031 |
| Grip of the Dead | 273952 | 1 | PASSIVE | 7,7 | 8 | 76076 |
| Suppression | 374049 | 1 | PASSIVE | 8,2 | 8 | 76064,76086 |
| Blood Scent | 374030 | 1 | PASSIVE | 8,4 | 8 | 76046,76048,76064 |
| Unholy Endurance | 389682 | 1 | PASSIVE | 8,6 | 8 | 76046,76057 |
| Osmosis | 454835 | 1 | PASSIVE | 9,1 | 23 | 76087 |
| Insidious Chill | 391566 | 1 | PASSIVE | 9,3 | 23 | 76078,76087 |
| Runic Protection | 454788 | 1 | PASSIVE | 9,5 | 23 | 76058,76078 |
| Blood Draw | 374598 | 1 | PASSIVE | 9,7 | 23 | 76058 |
| Rune Mastery | 374574 | 2 | PASSIVE | 10,2 | 23 | 76051,76088 |
| Subduing Grasp | 454822 | 1 | PASSIVE | 10,4 | 23 | 76051,76055 |
| Will of the Necropolis | 206967 | 2 | PASSIVE | 10,6 | 23 | 76055,76056 |
| Null Magic | 454842 | 1 | PASSIVE | 11,1 | 23 | 76079 |
| Unyielding Will | 457574 | 1 | PASSIVE | 11,3 | 23 | 76079,76080 |
| Death's Echo | 356367 | 1 | PASSIVE | 11,5 | 23 | 76054,76080 |
| Vestigial Shell | 454851 | 1 | PASSIVE | 11,7 | 23 | 76054 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Outbreak | 77575 | 1 | ACTIVE | 2,18 | — | — |
| Scourge Strike | 55090 | 1 | ACTIVE | 3,17 | — | 76189 |
| Sudden Doom | 49530 | 1 | PASSIVE | 3,19 | — | 76189 |
| Clawing Shadows | 1241567 | 1 | PASSIVE | 4,16 | — | 76190 |
| Putrefy | 1247378 | 1 | ACTIVE | 4,18 | — | 76190,76191 |
| Dark Transformation | 1233448 | 1 | ACTIVE | 4,20 | — | 76191 |
| Foul Infections | 455396 | 1 | PASSIVE | 5,16 | — | 108131 |
| Plague Mastery / Grave Mastery | 390166 / 1238900 | 1/1 | CHOICE | 5,18 | — | 108129 |
| Necromancer's Cunning | 288848 | 1 | PASSIVE | 5,20 | — | 76185 |
| Ebon Fever | 207269 | 1 | PASSIVE | 6,15 | 8 | 76162 |
| Festering Scythe | 455397 | 1 | PASSIVE | 6,16 | 8 | 76162 |
| Superstrain | 390283 | 1 | PASSIVE | 6,17 | 8 | 76162,76186 |
| Soul Reaper | 343294 | 1 | ACTIVE | 6,19 | 8 | 76186,110260 |
| Magus of the Dead | 390196 | 1 | PASSIVE | 6,20 | 8 | 110260 |
| Infected Claws | 207272 | 1 | PASSIVE | 6,21 | 8 | 110260 |
| Cycle of Death | 1290864 | 1 | PASSIVE | 7,16 | 8 | 76193,76197 |
| Coil of Devastation | 390270 | 1 | PASSIVE | 7,17 | 8 | 76192,76193 |
| Army of the Dead | 42650 | 1 | ACTIVE | 7,18 | 8 | 76179,76186,76192 |
| Reaping | 377514 | 1 | PASSIVE | 7,19 | 8 | 76148,76179 |
| Menacing Magus | 455135 | 1 | PASSIVE | 7,20 | 8 | 76148 |
| Ghoulish Frenzy | 377587 | 1 | PASSIVE | 7,21 | 8 | 76148,76187 |
| Morbidity | 377592 | 1 | PASSIVE | 8,15 | 8 | 76155,76197 |
| Harbinger of Doom | 276023 | 1 | PASSIVE | 8,17 | 8 | 76155,76156,76196 |
| Raise Abomination / Summon Gargoyle | 1242608 / 1242147 | 1/1 | CHOICE | 8,18 | 8 | 76196 |
| Unholy Devotion | 1241858 | 1 | PASSIVE | 8,19 | 8 | 76196,101882,109392 |
| All Will Serve | 194916 | 1 | PASSIVE | 8,21 | 8 | 76194,101882 |
| Blightburst | 1254552 | 1 | PASSIVE | 9,16 | 20 | 76155,76160,76178 |
| Putrid Echoes | 377580 | 1 | PASSIVE | 9,18 | 20 | 76176,76178,76184 |
| Doomed Bidding | 455386 | 1 | PASSIVE | 9,20 | 20 | 76181,76184,101882 |
| Scourging | 1242604 | 2 | PASSIVE | 10,16 | 20 | 108126 |
| Ancient Power | 377590 | 2 | PASSIVE | 10,17 | 20 | 108126,108151 |
| Unholy Aura | 377440 | 2 | PASSIVE | 10,19 | 20 | 108130,108151 |
| Commander of the Dead | 390259 | 2 | PASSIVE | 10,20 | 20 | 108130 |
| Blightfall | 1271974 | 1 | PASSIVE | 11,16 | 20 | 108127 |
| Lord of the Dead | 1256813 | 1 | PASSIVE | 11,18 | 20 | 76150,76152 |
| Outnumber | 1241705 | 1 | PASSIVE | 11,20 | 20 | 76149 |
| Forbidden Knowledge | 1242158 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: San'layn

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Vampiric Strike | 433901 | 1 | PASSIVE | 2,23 | — | — |
| Newly Turned / Vampiric Speed | 433934 / 434028 | 1/1 | CHOICE | 3,21 | — | 95051 |
| Blood-Soaked Ground / Desecrate | 434033 / 1234559 | 1/1 | CHOICE | 3,22 | — | 95051 |
| Vampiric Aura / Bloody Fortitude | 434100 / 434136 | 1/1 | CHOICE | 3,23 | — | 95051 |
| Thrill of Blood | 1265547 | 1 | PASSIVE | 3,24 | — | 95051 |
| Infliction of Sorrow | 434143 | 1 | PASSIVE | 4,21 | — | 95064 |
| Frenzied Bloodthirst | 434075 | 1 | PASSIVE | 4,22 | — | 95048 |
| The Blood is Life | 434260 | 1 | PASSIVE | 4,23 | — | 95056 |
| Visceral Strength | 434157 | 1 | PASSIVE | 4,24 | — | 109737 |
| Inevitable | 1280658 | 1 | PASSIVE | 5,21 | — | 95033 |
| Incite Terror | 434151 | 1 | PASSIVE | 5,22 | — | 95065 |
| Pact of the San'layn / Sanguine Scent | 434261 / 434263 | 1/1 | CHOICE | 5,23 | — | 95046 |
| Transfusion | 1265574 | 1 | PASSIVE | 5,24 | — | 109738 |
| Gift of the San'layn | 434152 | 1 | PASSIVE | 6,23 | — | 95040,95045,95055,109736 |

## Hero: Rider of the Apocalypse

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Rider's Champion | 444005 | 1 | PASSIVE | 7,10 | — | — |
| On a Paler Horse / Death Charge | 444008 / 444010 | 1/1 | CHOICE | 8,9 | — | 95066 |
| Mograine's Might | 444047 | 1 | PASSIVE | 8,10 | — | 95066 |
| Horsemen's Aid / Pact of the Apocalypse | 444074 / 444083 | 1/1 | CHOICE | 8,11 | — | 95066 |
| Ride or Die! | 1265959 | 1 | PASSIVE | 8,12 | — | 95066 |
| Whitemane's Famine | 444033 | 1 | PASSIVE | 9,9 | — | 95060 |
| Nazgrim's Conquest | 444052 | 1 | PASSIVE | 9,10 | — | 95067 |
| Trollbane's Icy Fury | 444097 | 1 | PASSIVE | 9,11 | — | 95037 |
| Let Terror Reign | 1265949 | 1 | PASSIVE | 9,12 | — | 109741 |
| Hungering Thirst | 444037 | 1 | PASSIVE | 10,9 | — | 95047 |
| Fury of the Horsemen / A Feast of Souls | 444069 / 444072 | 1/1 | CHOICE | 10,10 | — | 95059 |
| Mawsworn Menace | 444099 | 1 | PASSIVE | 10,11 | — | 95063 |
| Unholy Armaments | 1265971 | 1 | PASSIVE | 10,12 | — | 109740 |
| Apocalypse Now | 444040 | 1 | PASSIVE | 11,10 | — | 95042,95044,95054,109739 |
