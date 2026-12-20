---
title: Death Knight Blood — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Death Knight Blood — talents (12.1.7)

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
| Heart Strike | 206930 | 1 | ACTIVE | 2,18 | — | — |
| Marrowrend | 195182 | 1 | ACTIVE | 3,17 | — | 76169 |
| Blood Boil | 50842 | 1 | ACTIVE | 3,19 | — | 76169 |
| Vampiric Blood | 55233 | 1 | ACTIVE | 4,17 | — | 76168 |
| Bone Collector | 458572 | 1 | PASSIVE | 4,19 | — | 76170 |
| Ossuary | 219786 | 1 | PASSIVE | 5,16 | — | 76173 |
| Improved Vampiric Blood | 317133 | 2 | PASSIVE | 5,17 | — | 76173 |
| Improved Heart Strike | 374717 | 2 | PASSIVE | 5,19 | — | 76171 |
| Relish in Blood | 317610 | 1 | PASSIVE | 5,20 | — | 76171 |
| Leeching Strike | 377629 | 1 | PASSIVE | 6,15 | 8 | 76144 |
| Heartbreaker | 221536 | 1 | PASSIVE | 6,16 | 8 | 76144 |
| Foul Bulwark | 206974 | 1 | PASSIVE | 6,17 | 8 | 76140,76144 |
| Dancing Rune Weapon | 49028 | 1 | ACTIVE | 6,18 | 8 | 76126,76140 |
| Hemostasis | 273946 | 1 | PASSIVE | 6,19 | 8 | 76126,76146 |
| Perseverance of the Ebon Blade | 374747 | 1 | PASSIVE | 6,20 | 8 | 76146 |
| Bloodworms | 195679 | 1 | PASSIVE | 6,21 | 8 | 76146 |
| Gorefiend's Grasp / Abomination Limb | 108199 / 1263569 | 1/1 | CHOICE | 7,16 | 8 | 76135,76145,76167 |
| Improved Bone Shield | 374715 | 1 | PASSIVE | 7,17 | 8 | 76138,76167 |
| Insatiable Blade | 377637 | 1 | PASSIVE | 7,18 | 8 | 76138 |
| Deadly Reach | 1264235 | 1 | PASSIVE | 7,19 | 8 | 76137,76138 |
| Rapid Decomposition | 194662 | 1 | PASSIVE | 7,20 | 8 | 76124,76137,76147 |
| Boiling Point | 1265790 | 1 | PASSIVE | 8,15 | 8 | 76042,76145 |
| Lifeblood | 1264296 | 1 | PASSIVE | 8,17 | 8 | 76042,76129,76142 |
| Everlasting Bond | 377668 | 1 | PASSIVE | 8,18 | 8 | 76129 |
| Voracious | 273953 | 1 | PASSIVE | 8,19 | 8 | 76129,76141,76166 |
| Blood Feast | 391386 | 1 | PASSIVE | 8,21 | 8 | 76141,76147 |
| Plague Infusion | 1265869 | 1 | PASSIVE | 9,16 | 20 | 76039,76143 |
| Bloody Reflection | 1279633 | 1 | PASSIVE | 9,17 | 20 | 76143 |
| Iron Heart | 391395 | 1 | PASSIVE | 9,18 | 20 | 76043,76130,76143 |
| Bloodied Blade | 458753 | 1 | PASSIVE | 9,19 | 20 | 76043 |
| Coagulopathy | 391477 | 1 | PASSIVE | 9,20 | 20 | 76043,76174 |
| Blood Mist | 1263743 | 1 | PASSIVE | 10,16 | 20 | 102243 |
| Sanguine Ground | 391458 | 1 | PASSIVE | 10,17 | 20 | 76139,76172 |
| Bloodshot | 391398 | 1 | PASSIVE | 10,18 | 20 | 76172 |
| Consumption | 1263824 | 1 | ACTIVE | 10,19 | 20 | 76172,102242 |
| Red Thirst | 205723 | 1 | PASSIVE | 10,20 | 20 | 76041 |
| Sanguinary Burst | 1263781 | 1 | PASSIVE | 11,16 | 20 | 76128 |
| Purgatory | 114556 | 1 | PASSIVE | 11,17 | 20 | 76131 |
| Carnage | 458752 | 1 | PASSIVE | 11,19 | 20 | 102244 |
| Umbilicus Eternus | 391517 | 1 | PASSIVE | 11,20 | 20 | 76132 |
| Dance of Midnight | 1264506 | 1 | ACTIVE | 12,18 | 20 | — |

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

## Hero: Deathbringer

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Reaper's Mark | 439843 | 1 | ACTIVE | 2,10 | — | — |
| Wave of Souls | 439851 | 1 | PASSIVE | 3,9 | — | 95062 |
| Wither Away | 441894 | 1 | PASSIVE | 3,10 | — | 95062 |
| Bind in Darkness | 440031 | 1 | PASSIVE | 3,11 | — | 95062 |
| Frigid Resolve | 1265859 | 1 | PASSIVE | 3,12 | — | 95062 |
| Soul Rupture | 437161 | 1 | PASSIVE | 4,9 | — | 95036 |
| Grim Reaper | 434905 | 1 | PASSIVE | 4,10 | — | 95058 |
| Pact of the Deathbringer / Rune Carved Plates | 440476 / 440282 | 1/1 | CHOICE | 4,11 | — | 95043 |
| Deathly Blows | 1265932 | 1 | PASSIVE | 4,12 | — | 109735 |
| Swift and Painful | 443560 | 1 | PASSIVE | 5,9 | — | 95061 |
| Dark Talons / Reaper's Onslaught | 436687 / 469870 | 1/1 | CHOICE | 5,10 | — | 95034 |
| Death's Messenger / Expelling Shield | 437122 / 439948 | 1/1 | CHOICE | 5,11 | — | 95035 |
| Echoing Fury | 1265855 | 1 | PASSIVE | 5,12 | — | 109734 |
| Exterminate | 441378 | 1 | PASSIVE | 6,10 | — | 95032,95049,95057,109733 |
