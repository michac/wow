---
title: Mage Frost — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Mage Frost — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Ice Barrier | 11426 | 1 | ACTIVE | 1,4 | — | — |
| Alter Time | 342245 | 1 | ACTIVE | 2,3 | — | 62117 |
| Ice Block | 45438 | 1 | ACTIVE | 2,5 | — | 62117 |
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
| Improved Ice Barrier | 1244069 | 1 | PASSIVE | 10,6 | 20 | 62091,62092,62100 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Ice Lance | 30455 | 1 | ACTIVE | 1,18 | — | — |
| Blizzard / Blizzard | 190356 / 1248829 | 1/1 | CHOICE | 2,17 | — | 62176 |
| Fingers of Frost | 112965 | 1 | PASSIVE | 2,19 | — | 62176 |
| Frostbite | 1248825 | 1 | PASSIVE | 3,17 | — | 108864 |
| Icicles | 1246832 | 1 | PASSIVE | 3,19 | — | 62164 |
| Flurry | 44614 | 1 | ACTIVE | 4,16 | — | 62157 |
| Cold Snap / Glacial Bulwark | 235219 / 1244110 | 1/1 | CHOICE | 4,18 | — | 62157,109915 |
| Frozen Orb | 84714 | 1 | ACTIVE | 4,20 | — | 109915 |
| Brain Freeze | 190447 | 1 | PASSIVE | 5,15 | 8 | 62178 |
| Piercing Cold | 378919 | 1 | PASSIVE | 5,17 | 8 | 62178 |
| Ray of Frost | 205021 | 1 | ACTIVE | 5,18 | 8 | 108653 |
| Everlasting Frost | 385167 | 1 | PASSIVE | 5,19 | 8 | 62177 |
| Permafrost Lances | 460590 | 1 | PASSIVE | 5,21 | 8 | 62177 |
| Frozen Touch | 205030 | 1 | PASSIVE | 6,15 | 8 | 62179 |
| Splitting Ice | 56377 | 1 | PASSIVE | 6,16 | 8 | 62179,62181 |
| Flash Freeze | 379993 | 1 | PASSIVE | 6,17 | 8 | 62153,62181 |
| Splintering Ray / Frigid Focus | 418733 / 1247055 | 1/1 | CHOICE | 6,18 | 8 | 62153 |
| Winter's Blessing | 417489 | 1 | PASSIVE | 6,19 | 8 | 62153,81468 |
| Freezing Rain | 270233 | 1 | PASSIVE | 6,20 | 8 | 62170,81468 |
| Cone of Frost | 1247090 | 1 | PASSIVE | 6,21 | 8 | 62170 |
| Fractured Frost | 378448 | 1 | PASSIVE | 7,16 | 8 | 62163,62180,108851 |
| Improved Shatter | 1246811 | 1 | PASSIVE | 7,17 | 8 | 103771,108851 |
| Deep Shatter | 1247025 | 1 | PASSIVE | 7,19 | 8 | 62150,103771 |
| Wintertide / White Out | 378406 / 1281638 | 1/1 | CHOICE | 7,20 | 8 | 62150,62174,108860 |
| Glacial Attunement | 1247759 | 2 | PASSIVE | 8,16 | 20 | 62151,108859 |
| Heart of Ice | 1247799 | 1 | PASSIVE | 8,18 | 20 | 108859,110258 |
| Rimecaster | 1247743 | 2 | PASSIVE | 8,20 | 20 | 62173,110258 |
| Freezing Winds | 1216953 | 1 | PASSIVE | 9,15 | 20 | 108858 |
| Improved Flurry | 1247769 | 1 | PASSIVE | 9,16 | 20 | 108858 |
| Glacial Assault | 378947 | 1 | PASSIVE | 9,17 | 20 | 108858,109916 |
| Crystalline Refraction | 1247544 | 1 | PASSIVE | 9,18 | 20 | 109916 |
| Summon Water Elemental / Lonely Winter | 31687 / 205024 | 1/1 | CHOICE | 9,19 | 20 | 108852,109916 |
| Glacial Chill / Glacial Shatter | 1280779 / 1280780 | 1/1 | CHOICE | 9,20 | 20 | 108852 |
| Hailstones | 1247742 | 1 | PASSIVE | 9,21 | 20 | 108852 |
| Thermal Void | 1247729 | 1 | PASSIVE | 10,16 | 20 | 108853,108855 |
| Glaciate | 1247798 | 1 | PASSIVE | 10,18 | 20 | 108849,108850,110283 |
| Comet Storm | 1247777 | 1 | PASSIVE | 10,20 | 20 | 108857,108863 |
| Hand of Frost | 1262935 | 1 | ACTIVE | 11,18 | 20 | — |

## Hero: Spellslinger

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Splintering Sorcery | 443739 | 1 | PASSIVE | 2,10 | — | — |
| Augury Abounds | 1280165 | 1 | PASSIVE | 3,9 | — | 94664 |
| Force of Will | 444719 | 1 | PASSIVE | 3,10 | — | 94664 |
| Splintering Orbs | 444256 | 1 | PASSIVE | 3,11 | — | 94664 |
| Attuned Familiar / Shifting Shards | 1261106 / 444675 | 1/1 | CHOICE | 3,12 | — | 94664 |
| Slippery Slinging / Look Again | 444752 / 444756 | 1/1 | CHOICE | 4,9 | — | 94662 |
| Controlled Instincts | 444483 | 1 | PASSIVE | 4,10 | — | 94663 |
| Reactive Barrier / Phantasmal Image | 444827 / 444784 | 1/1 | CHOICE | 4,11 | — | 94661 |
| Infused Splinters | 1261080 | 1 | PASSIVE | 4,12 | — | 109669 |
| Archmage's Wrath | 444968 | 1 | PASSIVE | 5,9 | — | 94659 |
| Signature Spell | 470021 | 1 | PASSIVE | 5,10 | — | 94656 |
| Spellfrost Teachings | 444986 | 1 | PASSIVE | 5,11 | — | 94660 |
| Polished Focus | 1261082 | 1 | PASSIVE | 5,12 | — | 109668 |
| Splinterstorm | 443783 | 1 | PASSIVE | 6,10 | — | 94655,94657,94658,109667 |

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
