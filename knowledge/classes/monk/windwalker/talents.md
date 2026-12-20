---
title: Monk Windwalker — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Monk Windwalker — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Soothing Mist | 115175 | 1 | ACTIVE | 2,2 | — | — |
| Paralysis | 115078 | 1 | ACTIVE | 2,4 | — | — |
| Rising Sun Kick | 107428 | 1 | ACTIVE | 2,6 | — | — |
| Elusive Mists | 388681 | 1 | PASSIVE | 3,1 | — | 101143 |
| Tiger's Lust | 116841 | 1 | ACTIVE | 3,3 | — | 101142,101143 |
| Crashing Momentum / Disable | 450335 / 116095 | 1/1 | CHOICE | 3,5 | — | 101142,101186 |
| Fast Feet | 388809 | 1 | PASSIVE | 3,7 | — | 101186 |
| Grace of the Crane | 388811 | 1 | PASSIVE | 4,2 | — | 101144,101147 |
| Bounding Agility | 450520 | 1 | PASSIVE | 4,3 | — | 101147 |
| Calming Presence | 388664 | 1 | PASSIVE | 4,4 | — | 101147,101149 |
| Wind's Reach | 450514 | 1 | PASSIVE | 4,5 | — | 101149 |
| Detox | 218164 | 1 | ACTIVE | 4,6 | — | 101149,101185 |
| Vivacious Vivification | 388812 | 1 | PASSIVE | 5,1 | — | 101144,101146 |
| Silent Sanctuary | 1266719 | 1 | PASSIVE | 5,2 | — | 101146 |
| Jade Walk | 450553 | 1 | PASSIVE | 5,3 | — | 101146,101153,101161 |
| Pressure Points | 450432 | 1 | PASSIVE | 5,4 | — | 101153 |
| Spear Hand Strike | 116705 | 1 | ACTIVE | 5,5 | — | 101148,101150,101153 |
| Reinvigoration | 1266740 | 1 | PASSIVE | 5,6 | — | 101150 |
| Ancient Arts | 344359 | 2 | PASSIVE | 5,7 | — | 101150,101185 |
| Tiger Fang | 1272781 | 1 | PASSIVE | 6,2 | 8 | 101160,110023,110024 |
| Transcendence | 101643 | 1 | ACTIVE | 6,4 | 8 | 101141,101160,110098 |
| Energy Transfer | 450631 | 1 | PASSIVE | 6,5 | 8 | 110098 |
| Celerity / Chi Torpedo | 115173 / 115008 | 1/1 | CHOICE | 6,6 | 8 | 101184,110027,110098 |
| Stillstep Coil | 1266733 | 1 | PASSIVE | 6,7 | 8 | 101184 |
| Quick Footed / Hasty Provocation | 450503 / 328670 | 1/1 | CHOICE | 7,1 | 8 | 101159,110023 |
| Ferocity of Xuen | 388674 | 2 | PASSIVE | 7,3 | 8 | 101167 |
| Ring of Peace / Song of Chi-Ji | 116844 / 198898 | 1/1 | CHOICE | 7,4 | 8 | 101167 |
| Spirit's Essence | 450595 | 1 | PASSIVE | 7,5 | 8 | 101167 |
| Tiger Tail Sweep | 264348 | 1 | PASSIVE | 7,6 | 8 | 101183,110095 |
| Improved Touch of Death | 322113 | 1 | PASSIVE | 7,7 | 8 | 101183,110025 |
| Vigorous Expulsion | 392900 | 1 | PASSIVE | 8,2 | 8 | 101158,101159,101166 |
| Yu'lon's Grace | 414131 | 1 | PASSIVE | 8,3 | 8 | 101136,101166 |
| Peace and Prosperity | 450448 | 1 | PASSIVE | 8,4 | 8 | 101136 |
| Fortifying Brew | 115203 | 1 | ACTIVE | 8,5 | 8 | 101136,101138 |
| Dance of the Wind | 432181 | 1 | PASSIVE | 8,6 | 8 | 101138,101140,101182 |
| Save Them All | 389579 | 1 | PASSIVE | 9,1 | 23 | 101158,110020 |
| Swift Art | 450622 | 1 | PASSIVE | 9,2 | 23 | 101165,110020 |
| Strength of Spirit / Profound Rebuttal | 387276 / 392910 | 1/1 | CHOICE | 9,3 | 23 | 101165 |
| Zenith Stomp | 1272694 | 1 | PASSIVE | 9,4 | 23 | 101163,101165,101173 |
| Ironshell Brew / Expeditious Fortification | 388814 / 388813 | 1/1 | CHOICE | 9,5 | 23 | 101173 |
| Diffuse Magic | 1243287 | 1 | PASSIVE | 9,6 | 23 | 101173 |
| Celestial Determination | 450638 | 1 | PASSIVE | 9,7 | 23 | 101137,101140 |
| Chi Proficiency | 450426 | 2 | PASSIVE | 10,2 | 23 | 101155,101157,110022 |
| Healing Winds | 450560 | 1 | PASSIVE | 10,3 | 23 | 110022 |
| Windwalking | 157411 | 1 | PASSIVE | 10,4 | 23 | 101162,101174,110022 |
| Chi Transfer | 1272452 | 1 | PASSIVE | 10,5 | 23 | 101174 |
| Martial Instincts | 450427 | 2 | PASSIVE | 10,6 | 23 | 101174,101180 |
| Lighter Than Air | 449582 | 1 | PASSIVE | 11,1 | 23 | 101169 |
| Flow of Chi | 450569 | 1 | PASSIVE | 11,3 | 23 | 101169,101171 |
| Escape from Reality / Transcendence: Linked Spirits | 394110 / 434774 | 1/1 | CHOICE | 11,4 | 23 | 101171,101175,101177 |
| Fatal Touch | 394123 | 1 | PASSIVE | 11,5 | 23 | 101177,101179 |
| Rushing Reflexes | 450154 | 1 | PASSIVE | 11,7 | 23 | 101179 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Fists of Fury | 113656 | 1 | ACTIVE | 2,18 | — | — |
| Momentum Boost | 451294 | 1 | PASSIVE | 3,17 | — | 101218 |
| Combat Wisdom | 121817 | 1 | PASSIVE | 3,18 | — | 101218 |
| Sharp Reflexes | 261917 | 1 | PASSIVE | 3,19 | — | 101218 |
| Touch of the Tiger | 388856 | 1 | PASSIVE | 4,16 | — | 101048 |
| Ferociousness | 458623 | 2 | PASSIVE | 4,17 | — | 101048 |
| Hardened Soles | 391383 | 2 | PASSIVE | 4,19 | — | 101036 |
| Ascension | 115396 | 1 | PASSIVE | 4,20 | — | 101036 |
| Dual Threat | 451823 | 1 | PASSIVE | 5,16 | — | 101035,101049 |
| Teachings of the Monastery | 116645 | 1 | PASSIVE | 5,18 | — | 101217 |
| Glory of the Dawn | 392958 | 1 | PASSIVE | 5,20 | — | 101037,101047 |
| Crane Vortex | 388848 | 1 | PASSIVE | 6,15 | 8 | 101055 |
| Meridian Strikes | 391330 | 1 | PASSIVE | 6,16 | 8 | 101055 |
| Rising Star | 388849 | 1 | PASSIVE | 6,17 | 8 | 101054,101055 |
| Zenith | 1249625 | 1 | ACTIVE | 6,18 | 8 | 101054 |
| Hit Combo | 196740 | 1 | PASSIVE | 6,19 | 8 | 101039,101054 |
| Brawler's Intensity | 451485 | 1 | PASSIVE | 6,21 | 8 | 101039 |
| Jade Ignition | 392979 | 1 | PASSIVE | 7,15 | 8 | 101211 |
| Cyclone's Drift / Crashing Fists | 1248749 / 1248747 | 1/1 | CHOICE | 7,16 | 8 | 101061,101205,101211 |
| Drinking Horn Cover / Spiritual Focus | 391370 / 280197 | 1/1 | CHOICE | 7,17 | 8 | 101053,101053 |
| Obsidian Spiral | 1249832 | 1 | PASSIVE | 7,19 | 8 | 101053,101053 |
| Combo Breaker | 137384 | 1 | PASSIVE | 7,20 | 8 | 101038,101039,101216 |
| Dance of Chi-Ji | 325201 | 1 | PASSIVE | 8,16 | 8 | 101050,101057 |
| Shadowboxing Treads | 392982 | 1 | PASSIVE | 8,17 | 8 | 101052,101052,101057 |
| Strike of the Windlord / Whirling Dragon Punch | 392983 / 152175 | 1/1 | CHOICE | 8,18 | 8 | 101053 |
| Energy Burst | 451498 | 1 | PASSIVE | 8,19 | 8 | 101215 |
| Inner Peace | 397768 | 1 | PASSIVE | 8,21 | 8 | 101215 |
| Sequenced Strikes | 451515 | 1 | PASSIVE | 9,15 | 20 | 101060 |
| Sunfire Spiral | 1272415 | 1 | PASSIVE | 9,16 | 20 | 101060,101062 |
| Communion With Wind | 451576 | 1 | PASSIVE | 9,17 | 20 | 101207 |
| Revolving Whirl / Echo Technique | 451524 / 1250042 | 1/1 | CHOICE | 9,18 | 20 | 101207 |
| Universal Energy | 1272175 | 1 | PASSIVE | 9,19 | 20 | 101056,101207 |
| Memory of the Monastery | 454969 | 1 | PASSIVE | 9,20 | 20 | 101056,101214,101215 |
| Rushing Wind Kick | 1250566 | 1 | PASSIVE | 10,14 | 20 | 101059 |
| Xuen's Battlegear | 392993 | 1 | PASSIVE | 10,16 | 20 | 101041,101059,101213 |
| Thunderfist | 392985 | 1 | PASSIVE | 10,17 | 20 | 101203 |
| Weapon of Wind | 1272678 | 1 | PASSIVE | 10,18 | 20 | 101203 |
| Knowledge of the Broken Temple | 451529 | 1 | PASSIVE | 10,19 | 20 | 101046,101203 |
| Slicing Winds | 1217413 | 1 | ACTIVE | 10,20 | 20 | 101046,101209 |
| Jadefire Stomp | 457974 | 1 | PASSIVE | 10,21 | 20 | 101209,101214 |
| Skyfire Heel | 1248704 | 1 | PASSIVE | 11,15 | 20 | 101210 |
| Harmonic Combo | 1250041 | 1 | PASSIVE | 11,16 | 20 | 101210 |
| Flurry of Xuen | 452137 | 1 | PASSIVE | 11,17 | 20 | 101040,101206,101210 |
| Martial Agility | 1272685 | 1 | PASSIVE | 11,19 | 20 | 101206,101212 |
| Airborne Rhythm / Hurricane's Vault | 1248833 / 1248837 | 1/1 | CHOICE | 11,20 | 20 | 102250 |
| Path of Jade / Singularly Focused Jade | 392994 / 451573 | 1/1 | CHOICE | 11,22 | 20 | 101045 |
| Tigereye Brew | 1261703 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: Conduit of the Celestials

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Invoke Xuen, the White Tiger | 123904 | 1 | ACTIVE | 2,10 | — | — |
| Celestial Conduit | 443028 | 1 | ACTIVE | 2,10 | — | — |
| Temple Training / Xuen's Guidance | 442743 / 442687 | 1/1 | CHOICE | 3,9 | — | 101243,110067,110067 |
| Courage of the White Tiger | 443087 | 1 | PASSIVE | 3,10 | — | 101243,110067,110067 |
| Restore Balance / Yu'lon's Knowledge | 442719 / 443625 | 1/1 | CHOICE | 3,11 | — | 110067 |
| Restore Balance / Xuen's Bond | 442719 / 392986 | 1/1 | CHOICE | 3,11 | — | 101243 |
| Heart of the Jade Serpent | 443294 | 1 | PASSIVE | 3,12 | — | 101243,110067 |
| Chi-Ji's Swiftness | 443566 | 1 | PASSIVE | 4,9 | — | 101236,101236,101236 |
| Strength of the Black Ox | 443110 | 1 | PASSIVE | 4,10 | — | 101242,101242,101242 |
| Path of the Falling Star | 1273154 | 1 | PASSIVE | 4,11 | — | 101233,110221 |
| Yu'lon's Avatar | 1262667 | 1 | PASSIVE | 4,12 | — | 109701,109701 |
| Niuzao's Protection / Jade Sanctuary | 442747 / 443059 | 1/1 | CHOICE | 5,9 | — | 101237,101237 |
| Stampede of the Ancients | 1262756 | 1 | PASSIVE | 5,10 | — | 110211 |
| Celestial Conduit | 1248989 | 1 | PASSIVE | 5,10 | — | 110211 |
| Inner Compass | 443571 | 1 | PASSIVE | 5,11 | — | 101234,101234 |
| Flowing Wisdom | 1262672 | 1 | PASSIVE | 5,12 | — | 110218,110218 |
| Unity Within | 443589 | 1 | PASSIVE | 6,10 | — | 101235,101235,101238,101238,101238,101240,109700,109700,110220 |

## Hero: Shado-Pan

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Flurry Strikes | 450615 | 1 | PASSIVE | 2,23 | — | — |
| Pride of Pandaria / High Impact | 450979 / 450982 | 1/1 | CHOICE | 3,21 | — | 101248 |
| Veteran's Eye | 450987 | 1 | PASSIVE | 3,22 | — | 101248 |
| Martial Precision | 450990 | 1 | PASSIVE | 3,23 | — | 101248 |
| Shado Over the Battlefield | 1262612 | 1 | PASSIVE | 3,24 | — | 101248 |
| Combat Stance / Initiator's Edge | 1272844 / 1272849 | 1/1 | CHOICE | 4,21 | — | 101247 |
| One Versus Many | 450988 | 1 | PASSIVE | 4,22 | — | 101249 |
| Whirling Steel / Predictive Training | 450991 / 450992 | 1/1 | CHOICE | 4,23 | — | 101246 |
| Stand Ready | 1262603 | 1 | PASSIVE | 4,24 | — | 109697 |
| Against All Odds | 450986 | 1 | PASSIVE | 5,21 | — | 101254 |
| Efficient Training | 450989 | 1 | PASSIVE | 5,22 | — | 101250 |
| Vigilant Watch | 450993 | 1 | PASSIVE | 5,23 | — | 101245 |
| Weapons of the Wall | 1262610 | 1 | PASSIVE | 5,24 | — | 109698 |
| Wisdom of the Wall | 1272821 | 1 | PASSIVE | 6,23 | — | 101244,101251,101253,109699 |
