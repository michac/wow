---
title: Mage Fire — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Mage Fire — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Blazing Barrier | 235313 | 1 | ACTIVE | 1,4 | — | — |
| Alter Time | 342245 | 1 | ACTIVE | 2,3 | — | 62119 |
| Ice Block | 45438 | 1 | ACTIVE | 2,5 | — | 62119 |
| Time Walk / Temporal Realignment | 1244087 / 1244090 | 1/1 | CHOICE | 3,2 | — | 62115 |
| Master of Time | 342249 | 2 | PASSIVE | 3,3 | — | 62115 |
| Winter's Protection | 382424 | 2 | PASSIVE | 3,5 | — | 62122 |
| Frost Conditioning | 1250315 | 1 | PASSIVE | 3,6 | — | 62122 |
| Arcane Warding | 383092 | 2 | PASSIVE | 4,2 | — | 62102,108654 |
| Inspired Intellect | 458437 | 1 | PASSIVE | 4,4 | — | 62102,62123 |
| Mirror Image | 55342 | 1 | ACTIVE | 4,6 | — | 62107,62123 |
| Spellsteal | 30449 | 1 | ACTIVE | 5,1 | 8 | 62114 |
| Quick Witted | 382297 | 1 | PASSIVE | 5,3 | 8 | 62114,108660 |
| Dragon's Breath / Supernova | 31661 / 157980 | 1/1 | CHOICE | 5,4 | 8 | 108660 |
| Remove Curse | 475 | 1 | ACTIVE | 5,5 | 8 | 62124,108660 |
| Improved Conjuration | 1244025 | 2 | PASSIVE | 5,7 | 8 | 62124 |
| Improved Spellsteal | 1270827 | 1 | PASSIVE | 6,1 | 8 | 62084 |
| Shimmer / Improved Blink | 212653 / 1244340 | 1/1 | CHOICE | 6,2 | 8 | 62084,62104 |
| Improved Counterspell | 1270865 | 1 | PASSIVE | 6,3 | 8 | 62104 |
| Overflowing Energy | 390218 | 1 | PASSIVE | 6,4 | 8 | 62104,62116,101883 |
| Improved Remove Curse | 1270847 | 1 | PASSIVE | 6,5 | 8 | 62116 |
| Greater Invisibility | 110959 | 1 | ACTIVE | 6,6 | 8 | 62116,108662 |
| Improved Frost Nova / Ice Ward | 343183 / 205036 | 1/1 | CHOICE | 7,1 | 8 | 62105,110082 |
| Captured Thoughts | 1270872 | 1 | PASSIVE | 7,2 | 8 | 62105 |
| Tome of Rhonin | 382493 | 1 | PASSIVE | 7,3 | 8 | 62105,108661,110079 |
| Improved Warding | 1297073 | 1 | PASSIVE | 7,4 | 8 | 108661 |
| Tome of Antonidas | 382490 | 1 | PASSIVE | 7,5 | 8 | 93524,108661,110078 |
| Incantation of Swiftness | 382293 | 2 | PASSIVE | 7,6 | 8 | 93524 |
| Master of Escape | 210476 | 1 | PASSIVE | 7,7 | 8 | 93524 |
| Charm of Aegwynn | 1244105 | 1 | PASSIVE | 8,2 | 20 | 62110,62125,62127 |
| Brainstorm | 461261 | 1 | PASSIVE | 8,3 | 20 | 62127 |
| Flow of Time | 382268 | 1 | PASSIVE | 8,4 | 20 | 62098,62127,110597 |
| Mana Confluence | 1270845 | 1 | PASSIVE | 8,5 | 20 | 62098 |
| Charm of Medivh | 1244107 | 1 | PASSIVE | 8,6 | 20 | 62098,62112,108659 |
| Permafrost Bauble | 1265517 | 1 | PASSIVE | 9,1 | 20 | 108658 |
| Freezing Cold / Ice Nova | 386763 / 157997 | 1/1 | CHOICE | 9,2 | 20 | 108658 |
| Time Manipulation | 387807 | 1 | PASSIVE | 9,3 | 20 | 62096,108658,110081 |
| Ring of Frost / Mass Polymorph | 113724 / 383121 | 1/1 | CHOICE | 9,4 | 20 | 62096 |
| Energized Barriers | 386828 | 1 | PASSIVE | 9,5 | 20 | 62096,108657,110080 |
| Mass Invisibility | 414664 | 1 | ACTIVE | 9,6 | 20 | 108657 |
| Barrier Diffusion | 455428 | 1 | PASSIVE | 9,7 | 20 | 108657 |
| Ice Cold | 414658 | 1 | PASSIVE | 10,2 | 20 | 62086,62087,62129 |
| Spatial Manipulation / Reflection | 1244031 / 1270829 | 1/1 | CHOICE | 10,4 | 20 | 62088,62100,62129 |
| Improved Blazing Barrier | 321708 | 1 | PASSIVE | 10,6 | 20 | 62091,62092,62100 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Pyroblast | 11366 | 1 | ACTIVE | 1,18 | — | — |
| Fire Blast | 108853 | 1 | ACTIVE | 2,17 | — | 100998 |
| Firestarter | 205026 | 1 | PASSIVE | 2,18 | — | 100998 |
| Flamestrike / Flamestrike | 2120 / 1254851 | 1/1 | CHOICE | 2,19 | — | 100998 |
| Ignition | 1254756 | 1 | PASSIVE | 3,16 | — | 100989 |
| Combustion | 190319 | 1 | ACTIVE | 3,18 | — | 100989,109409 |
| Fuel the Fire | 416094 | 1 | PASSIVE | 3,20 | — | 109409 |
| Fervent Flickering | 387044 | 1 | PASSIVE | 4,16 | — | 109407 |
| Cauterize | 86949 | 1 | PASSIVE | 4,18 | — | 100995 |
| Meteor | 153561 | 1 | ACTIVE | 4,20 | — | 109406 |
| Scorch | 2948 | 1 | ACTIVE | 5,16 | 8 | 101027 |
| Flame On | 205029 | 1 | PASSIVE | 5,17 | 8 | 101027,109403 |
| Kindling | 1254194 | 1 | PASSIVE | 5,18 | 8 | 109403 |
| Critical Mass | 117216 | 2 | PASSIVE | 5,19 | 8 | 101021,109403 |
| Deep Impact | 1254857 | 1 | PASSIVE | 5,20 | 8 | 101021 |
| Heat Shimmer | 457735 | 1 | PASSIVE | 6,15 | 8 | 110322 |
| Scald | 450746 | 1 | PASSIVE | 6,17 | 8 | 101009,110322 |
| Controlled Destruction | 383669 | 1 | PASSIVE | 6,18 | 8 | 101009,101024,101029 |
| Mote of Flame | 343230 | 1 | PASSIVE | 6,19 | 8 | 101016,101029 |
| Blast Zone | 416719 | 1 | PASSIVE | 6,21 | 8 | 101016 |
| Conflagration | 1271171 | 1 | PASSIVE | 7,16 | 8 | 109408,109411 |
| Intensifying Flame | 416714 | 1 | PASSIVE | 7,17 | 8 | 109408 |
| Spontaneous Combustion | 451875 | 2 | PASSIVE | 7,18 | 8 | 109399,109401,109408 |
| Molten Fury | 457803 | 1 | PASSIVE | 7,19 | 8 | 109399 |
| Inflame | 417467 | 1 | PASSIVE | 7,20 | 8 | 109399,109400 |
| Wildfire | 1254828 | 2 | PASSIVE | 8,16 | 20 | 109402,110087 |
| Fevered Incantation | 383810 | 2 | PASSIVE | 8,18 | 20 | 109398,109402,109412 |
| Fire's Ire | 450831 | 2 | PASSIVE | 8,20 | 20 | 109398,110086 |
| Master of Flame | 384174 | 1 | PASSIVE | 9,15 | 20 | 109404 |
| From the Ashes | 342344 | 1 | PASSIVE | 9,17 | 20 | 101019,109404 |
| Fiery Rush | 383634 | 1 | PASSIVE | 9,18 | 20 | 101019 |
| Flame Accelerant | 453282 | 1 | PASSIVE | 9,19 | 20 | 101004,101019 |
| Pyromaniac | 451466 | 1 | PASSIVE | 9,21 | 20 | 101004 |
| Burnout | 1271177 | 1 | PASSIVE | 10,15 | 20 | 109395 |
| Feel the Burn | 383391 | 1 | PASSIVE | 10,17 | 20 | 109393 |
| Slow Burn / Burn It All | 383967 / 1254512 | 1/1 | CHOICE | 10,18 | 20 | 109393,109394,109396 |
| Pyroclasm | 269650 | 1 | PASSIVE | 10,19 | 20 | 109394 |
| Cinderstorm | 1254865 | 1 | PASSIVE | 10,21 | 20 | 110089 |
| Fired Up | 1257343 | 1 | ACTIVE | 11,18 | 20 | — |

## Hero: Sunfury

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Spellfire Spheres | 448601 | 1 | PASSIVE | 7,10 | — | — |
| Mana Cascade | 449293 | 1 | PASSIVE | 8,9 | — | 94647 |
| Invocation: Arcane Phoenix | 448658 | 1 | PASSIVE | 8,10 | — | 94647 |
| Burden of Power | 451035 | 1 | PASSIVE | 8,11 | — | 94647 |
| Glorious Incandescence | 449394 | 1 | PASSIVE | 8,12 | — | 94647 |
| Merely a Setback / Time Twist | 449330 / 1255166 | 1/1 | CHOICE | 9,9 | — | 94653 |
| Codex of the Sunstriders | 449382 | 1 | PASSIVE | 9,10 | — | 94652 |
| Lessons in Debilitation / Explosive Potential | 449627 / 1246030 | 1/1 | CHOICE | 9,11 | — | 94644 |
| Pyrocosm | 1260673 | 1 | PASSIVE | 9,12 | — | 109675 |
| Savor the Moment / Sunfury Execution | 449412 / 449349 | 1/1 | CHOICE | 10,9 | — | 94649 |
| Ashes of Inspiration | 1260272 | 1 | PASSIVE | 10,10 | — | 94645 |
| Rondurmancy | 449596 | 1 | PASSIVE | 10,11 | — | 94651 |
| Spellfire Salvo | 1260616 | 1 | PASSIVE | 10,12 | — | 109674 |
| Memory of Al'ar | 449619 | 1 | PASSIVE | 11,10 | — | 94643,94648,94650,109673 |

## Hero: Frostfire

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Frostfire Bolt | 431044 | 1 | ACTIVE | 1,22 | — | — |
| Frostfire Bolt | 431044 | 1 | ACTIVE | 1,22 | — | — |
| Imbued Warding / Meltdown | 431066 / 431131 | 1/1 | CHOICE | 2,21 | — | 94636,109956 |
| Frostfire Empowerment | 431176 | 1 | PASSIVE | 2,22 | — | 94636,109956 |
| Elemental Affinity / Flame and Frost | 431067 / 431112 | 1/1 | CHOICE | 2,23 | — | 94636,109956 |
| Duality | 1262843 | 1 | PASSIVE | 2,24 | — | 94636,109956 |
| Heat Sink | 1248002 | 1 | PASSIVE | 3,21 | — | 94642 |
| Thermal Conditioning / Severe Temperatures | 431117 / 431189 | 1/1 | CHOICE | 3,22 | — | 94641 |
| Dualcasting Adept | 1248014 | 1 | PASSIVE | 3,23 | — | 94633 |
| Molten Chill | 1262844 | 1 | PASSIVE | 3,24 | — | 109672 |
| Frostfire Infusion | 431166 | 1 | PASSIVE | 4,21 | — | 94638 |
| Flash Freezeburn | 431178 | 1 | PASSIVE | 4,22 | — | 94640 |
| Blast Radius | 1248016 | 1 | PASSIVE | 4,23 | — | 94634 |
| Elemental Conduit | 1262845 | 1 | PASSIVE | 4,24 | — | 109671 |
| Isothermic Core | 431095 | 1 | PASSIVE | 5,22 | — | 94632,94637,94639,109670 |
