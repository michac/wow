---
title: Death Knight Frost — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Death Knight Frost — talents (12.1.7)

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
| Frost Strike | 49143 | 1 | ACTIVE | 2,18 | — | — |
| Obliterate | 49020 | 1 | ACTIVE | 3,17 | — | 76115 |
| Howling Blast | 49184 | 1 | ACTIVE | 3,19 | — | 76115 |
| Killing Machine | 51128 | 1 | PASSIVE | 4,16 | — | 76116 |
| Empower Rune Weapon | 47568 | 1 | ACTIVE | 4,18 | — | 76114,76116 |
| Frostscythe | 207230 | 1 | ACTIVE | 4,20 | — | 76114 |
| Arctic Assault | 456230 | 1 | PASSIVE | 5,16 | — | 76117 |
| Runic Overflow | 316803 | 2 | PASSIVE | 5,17 | — | 76096,76117 |
| Frostbound Will | 1238680 | 1 | PASSIVE | 5,18 | — | 76096 |
| Runic Command | 376251 | 2 | PASSIVE | 5,19 | — | 76096,76113 |
| Biting Cold | 377056 | 1 | PASSIVE | 5,20 | — | 76113 |
| Inexorable Assault | 253593 | 1 | PASSIVE | 6,15 | 8 | 76118 |
| Frostreaper | 1230301 | 1 | PASSIVE | 6,17 | 8 | 76103,76118,109258 |
| Pillar of Frost | 51271 | 1 | ACTIVE | 6,18 | 8 | 109258 |
| Icy Onslaught | 1230272 | 1 | PASSIVE | 6,19 | 8 | 76102,76112,109258 |
| Gathering Storm | 194912 | 1 | PASSIVE | 6,21 | 8 | 76112 |
| Murderous Efficiency | 207061 | 1 | PASSIVE | 7,16 | 8 | 76098,76100,76118 |
| Rage of the Frozen Champion | 377076 | 1 | PASSIVE | 7,17 | 8 | 101929 |
| Enduring Strength | 377190 | 1 | PASSIVE | 7,18 | 8 | 101929 |
| Frozen Dominion | 377226 | 1 | PASSIVE | 7,19 | 8 | 101929 |
| Frigid Executioner | 377073 | 1 | PASSIVE | 7,20 | 8 | 76110,76112,106791 |
| Howling Blades | 1230223 | 1 | PASSIVE | 8,15 | 8 | 76100,76121 |
| Cryogenic Chamber | 456237 | 1 | PASSIVE | 8,16 | 8 | 76121,101931 |
| Frostwyrm's Fury | 279302 | 1 | ACTIVE | 8,18 | 8 | 101930,101931,102009 |
| Everfrost | 376938 | 1 | PASSIVE | 8,20 | 8 | 76092,102009 |
| Northwinds | 1230284 | 1 | PASSIVE | 8,21 | 8 | 76092,76110 |
| Bonegrinder | 377098 | 2 | PASSIVE | 9,16 | 20 | 76037,106790 |
| Smothering Offense | 435005 | 1 | PASSIVE | 9,17 | 20 | 76106,101931,106790 |
| Avalanche | 207142 | 1 | PASSIVE | 9,19 | 20 | 76099,76106,102009 |
| Icebreaker | 392950 | 2 | PASSIVE | 9,20 | 20 | 76099,76109 |
| Obliteration | 281238 | 1 | PASSIVE | 10,15 | 20 | 76122 |
| Icy Death Torrent | 435010 | 1 | PASSIVE | 10,17 | 20 | 76101,76122 |
| Shattering Blade | 207057 | 1 | PASSIVE | 10,19 | 20 | 76033,76105 |
| Hyperpyrexia | 456238 | 1 | PASSIVE | 10,21 | 20 | 76033 |
| Killing Streak | 1230153 | 1 | PASSIVE | 11,15 | 20 | 76091 |
| The Long Winter | 456240 | 1 | PASSIVE | 11,17 | 20 | 101933 |
| Frostbane | 455993 | 1 | PASSIVE | 11,19 | 20 | 76095 |
| Breath of Sindragosa | 1249658 | 1 | ACTIVE | 11,21 | 20 | 76108 |
| Chosen of Frostbrood | 1265632 | 1 | ACTIVE | 12,18 | 20 | — |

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
