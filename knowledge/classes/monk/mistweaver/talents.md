---
title: Monk Mistweaver — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Monk Mistweaver — talents (12.1.7)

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
| Improved Detox | 388874 | 1 | PASSIVE | 4,6 | — | 101149,101185 |
| Vivacious Vivification / Serene Surge | 388812 / 1266734 | 1/1 | CHOICE | 5,1 | — | 101144,101146 |
| Silent Sanctuary | 1266719 | 1 | PASSIVE | 5,2 | — | 101146 |
| Jade Walk | 450553 | 1 | PASSIVE | 5,3 | — | 101146,101153,101161 |
| Pressure Points | 450432 | 1 | PASSIVE | 5,4 | — | 101153 |
| Chi Warding | 1277444 | 1 | PASSIVE | 5,5 | — | 101089,101148,101153 |
| Reinvigoration | 1266740 | 1 | PASSIVE | 5,6 | — | 101089 |
| Ancient Arts | 344359 | 2 | PASSIVE | 5,7 | — | 101089,101185 |
| Chi Wave | 450391 | 1 | PASSIVE | 6,2 | 8 | 101160,110024,110026 |
| Transcendence | 101643 | 1 | ACTIVE | 6,4 | 8 | 101141,101160,110097 |
| Celerity / Chi Torpedo | 115173 / 115008 | 1/1 | CHOICE | 6,6 | 8 | 101184,110027,110097 |
| Stillstep Coil | 1266733 | 1 | PASSIVE | 6,7 | 8 | 101184 |
| Quick Footed / Hasty Provocation | 450503 / 328670 | 1/1 | CHOICE | 7,1 | 8 | 102432,110026 |
| Ferocity of Xuen | 388674 | 2 | PASSIVE | 7,3 | 8 | 101167 |
| Ring of Peace / Song of Chi-Ji | 116844 / 198898 | 1/1 | CHOICE | 7,4 | 8 | 101167 |
| Spirit's Essence | 450595 | 1 | PASSIVE | 7,5 | 8 | 101167 |
| Tiger Tail Sweep | 264348 | 1 | PASSIVE | 7,6 | 8 | 101183 |
| Improved Touch of Death | 322113 | 1 | PASSIVE | 7,7 | 8 | 101183,110025 |
| Mist Caller | 1266811 | 1 | PASSIVE | 8,2 | 8 | 101158,101166,102432 |
| Yu'lon's Grace | 414131 | 1 | PASSIVE | 8,3 | 8 | 101136,101166 |
| Peace and Prosperity | 450448 | 1 | PASSIVE | 8,4 | 8 | 101136 |
| Fortifying Brew | 115203 | 1 | ACTIVE | 8,5 | 8 | 101136,101138 |
| Dance of the Wind | 432181 | 1 | PASSIVE | 8,6 | 8 | 101138,101140,101182 |
| Save Them All | 389579 | 1 | PASSIVE | 9,1 | 23 | 101158,110019 |
| Swift Art | 450622 | 1 | PASSIVE | 9,2 | 23 | 101165,110019 |
| Vital Clarity | 1266748 | 1 | PASSIVE | 9,3 | 23 | 101165 |
| Jade Infusion / Summon Jade Serpent Statue | 1242910 / 115313 | 1/1 | CHOICE | 9,4 | 23 | 101163,101165,101173 |
| Ironshell Brew / Expeditious Fortification | 388814 / 388813 | 1/1 | CHOICE | 9,5 | 23 | 101173 |
| Diffuse Magic | 1243287 | 1 | PASSIVE | 9,6 | 23 | 101173 |
| Celestial Determination | 450638 | 1 | PASSIVE | 9,7 | 23 | 101139,101140 |
| Chi Proficiency | 450426 | 2 | PASSIVE | 10,2 | 23 | 101155,101157,110021 |
| Healing Winds | 450560 | 1 | PASSIVE | 10,3 | 23 | 110021 |
| Windwalking | 157411 | 1 | PASSIVE | 10,4 | 23 | 101164,101174,110021 |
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
| Enveloping Mist | 124682 | 1 | ACTIVE | 2,18 | — | — |
| Thunder Focus Tea | 116680 | 1 | ACTIVE | 3,17 | — | 101134 |
| Misty Coalescence | 1268817 | 1 | PASSIVE | 3,19 | — | 101134 |
| Life Cocoon | 116849 | 1 | ACTIVE | 4,16 | — | 101133 |
| Mana Tea | 115869 | 1 | ACTIVE | 4,18 | — | 101107,101133 |
| Invigorating Mists | 274586 | 1 | PASSIVE | 4,20 | — | 101107 |
| Crane Style | 446260 | 1 | PASSIVE | 5,15 | — | 101096 |
| Revival / Restoral | 115310 / 388615 | 1/1 | CHOICE | 5,18 | — | 101132 |
| Healing Elixir | 122280 | 1 | PASSIVE | 5,21 | — | 101110 |
| Calming Coalescence / Refreshment | 388218 / 467270 | 1/1 | CHOICE | 6,16 | 8 | 101096 |
| Uplifted Spirits | 388551 | 1 | PASSIVE | 6,17 | 8 | 101131 |
| Way of the Serpent / Way of the Crane | 1243155 / 388779 | 1/1 | CHOICE | 6,18 | 8 | 101131 |
| Energizing Brew / Lifecycles | 422031 / 197915 | 1/1 | CHOICE | 6,19 | 8 | 101131 |
| Zen Pulse | 446326 | 1 | PASSIVE | 6,20 | 8 | 101110 |
| Mists of Life | 388548 | 1 | PASSIVE | 7,15 | 8 | 101095,101097 |
| Overflowing Mists | 388511 | 1 | PASSIVE | 7,17 | 8 | 101092,101095 |
| Invoke Yu'lon, the Jade Serpent / Invoke Chi-Ji, the Red Crane | 322118 / 325197 | 1/1 | CHOICE | 7,18 | 8 | 101104 |
| Deep Clarity | 446345 | 1 | PASSIVE | 7,19 | 8 | 101108 |
| Rapid Diffusion | 388847 | 2 | PASSIVE | 7,21 | 8 | 101108,101109 |
| Chrysalis / Burst of Life | 202424 / 399226 | 1/1 | CHOICE | 8,15 | 8 | 101099 |
| Yu'lon's Whisper | 388038 | 1 | PASSIVE | 8,16 | 8 | 101094,101095,101099 |
| Mist Wrap | 197900 | 1 | PASSIVE | 8,17 | 8 | 101094,101129 |
| Celestial Harmony | 343655 | 1 | PASSIVE | 8,18 | 8 | 101129 |
| Dancing Mists / Vital Expenditure | 388701 / 1299572 | 1/1 | CHOICE | 8,19 | 8 | 101122,101129 |
| Lotus Infusion | 458431 | 1 | PASSIVE | 8,20 | 8 | 101111,101122 |
| Amplified Rush | 1271431 | 1 | PASSIVE | 9,15 | 20 | 101098,101100 |
| Pool of Mists | 173841 | 1 | PASSIVE | 9,17 | 20 | 101093,101100,101128 |
| Jade Bond / Gift of the Celestials | 388031 / 388212 | 1/1 | CHOICE | 9,18 | 20 | 101128 |
| Jade Empowerment / Morning Breeze | 467316 / 1277302 | 1/1 | CHOICE | 9,19 | 20 | 101112,101128 |
| Focused Thunder | 197895 | 1 | PASSIVE | 9,20 | 20 | 101112,101121 |
| Sheilun's Gift | 399491 | 1 | ACTIVE | 9,21 | 20 | 101111,101121 |
| Jadefire Teachings / Rushing Wind Kick | 467293 / 467307 | 1/1 | CHOICE | 10,16 | 20 | 101103,101127 |
| Resplendent Mist | 388020 | 2 | PASSIVE | 10,17 | 20 | 101113,101127 |
| Secret Infusion | 388491 | 2 | PASSIVE | 10,18 | 20 | 101113 |
| Misty Peaks | 388682 | 2 | PASSIVE | 10,19 | 20 | 101113,101125 |
| Peaceful Mending | 388593 | 1 | PASSIVE | 10,20 | 20 | 101115,101120,101125 |
| Veil of Pride / Tranquil Tea | 400053 / 1270621 | 1/1 | CHOICE | 10,21 | 20 | 101120 |
| Emperor's Elixir | 1268807 | 1 | PASSIVE | 11,16 | 20 | 101102,101126 |
| Dance of Chi-Ji | 438439 | 1 | PASSIVE | 11,18 | 20 | 101124,101126 |
| Mistline | 1280297 | 1 | PASSIVE | 11,19 | 20 | 101114,101124 |
| Tear of Morning / Rising Mist | 387991 / 274909 | 1/1 | CHOICE | 11,20 | 20 | 101114,101116,101119 |
| Legacy of Wisdom / Emperor's Favor | 404408 / 471761 | 1/1 | CHOICE | 11,22 | 20 | 101119 |
| Spiritfont | 1260511 | 1 | ACTIVE | 12,18 | 20 | — |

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

## Hero: Master of Harmony

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Aspect of Harmony | 450508 | 1 | PASSIVE | 7,10 | — | — |
| Manifestation | 450875 | 1 | PASSIVE | 8,9 | — | 101223 |
| Purified Spirit / Harmonic Gambit | 450867 / 450870 | 1/1 | CHOICE | 8,10 | — | 101223 |
| Balanced Stratagem | 450889 | 1 | PASSIVE | 8,11 | — | 101223 |
| Harmonic Surge | 1270958 | 1 | PASSIVE | 8,12 | — | 101223 |
| Tiger's Vigor / Roar from the Heavens | 451041 / 451043 | 1/1 | CHOICE | 9,9 | — | 101222 |
| Endless Draught | 450892 | 1 | PASSIVE | 9,10 | — | 101224 |
| Mantra of Purity / Mantra of Tenacity | 451036 / 451029 | 1/1 | CHOICE | 9,11 | — | 101230 |
| Potential Energy | 1271048 | 1 | PASSIVE | 9,12 | — | 109694 |
| Overwhelming Force | 451024 | 1 | PASSIVE | 10,9 | — | 101221 |
| Path of Resurgence / Way of a Thousand Strikes | 450912 / 450965 | 1/1 | CHOICE | 10,10 | — | 101225 |
| Clarity of Purpose | 451017 | 1 | PASSIVE | 10,11 | — | 101229 |
| Meditative Focus | 1271105 | 1 | PASSIVE | 10,12 | — | 109695 |
| Coalescence | 450529 | 1 | PASSIVE | 11,10 | — | 101220,101226,101228,109696 |
