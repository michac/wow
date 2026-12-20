---
title: Monk Brewmaster — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Monk Brewmaster — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Soothing Mist | 115175 | 1 | ACTIVE | 2,2 | — | — |
| Paralysis | 115078 | 1 | ACTIVE | 2,4 | — | — |
| Stagger | 115069 | 1 | ACTIVE | 2,6 | — | — |
| Elusive Mists | 388681 | 1 | PASSIVE | 3,1 | — | 101143 |
| Tiger's Lust | 116841 | 1 | ACTIVE | 3,3 | — | 101142,101143 |
| Crashing Momentum / Disable | 450335 / 116095 | 1/1 | CHOICE | 3,5 | — | 101142,109827 |
| Fast Feet | 1261543 | 1 | PASSIVE | 3,7 | — | 109827 |
| Grace of the Crane | 388811 | 1 | PASSIVE | 4,2 | — | 101144,101147 |
| Bounding Agility | 450520 | 1 | PASSIVE | 4,3 | — | 101147 |
| Calming Presence | 388664 | 1 | PASSIVE | 4,4 | — | 101147,101149 |
| Wind's Reach | 450514 | 1 | PASSIVE | 4,5 | — | 101149 |
| Detox | 218164 | 1 | ACTIVE | 4,6 | — | 101149,109826 |
| Vivacious Vivification | 388812 | 1 | PASSIVE | 5,1 | — | 101144,101146 |
| Silent Sanctuary | 1266719 | 1 | PASSIVE | 5,2 | — | 101146 |
| Jade Walk | 450553 | 1 | PASSIVE | 5,3 | — | 101146,101153,101161 |
| Pressure Points | 450432 | 1 | PASSIVE | 5,4 | — | 101153 |
| Spear Hand Strike | 116705 | 1 | ACTIVE | 5,5 | — | 101090,101148,101153 |
| Reinvigoration | 1266740 | 1 | PASSIVE | 5,6 | — | 101090 |
| Ancient Arts | 344359 | 2 | PASSIVE | 5,7 | — | 101090,109826 |
| Chi Wave / Chi Burst | 450391 / 123986 | 1/1 | CHOICE | 6,2 | 8 | 101145,101160,110024 |
| Transcendence | 101643 | 1 | ACTIVE | 6,4 | 8 | 101141,101152,101160 |
| Energy Transfer | 450631 | 1 | PASSIVE | 6,5 | 8 | 101152 |
| Celerity / Chi Torpedo | 115173 / 115008 | 1/1 | CHOICE | 6,6 | 8 | 101152,101184,110027 |
| Stillstep Coil | 1266733 | 1 | PASSIVE | 6,7 | 8 | 101184 |
| Quick Footed / Hasty Provocation | 450503 / 328670 | 1/1 | CHOICE | 7,1 | 8 | 101145,102433 |
| Ferocity of Xuen | 388674 | 2 | PASSIVE | 7,3 | 8 | 101167 |
| Ring of Peace / Song of Chi-Ji | 116844 / 198898 | 1/1 | CHOICE | 7,4 | 8 | 101167 |
| Spirit's Essence | 450595 | 1 | PASSIVE | 7,5 | 8 | 101167 |
| Tiger Tail Sweep | 264348 | 1 | PASSIVE | 7,6 | 8 | 101151,101183 |
| Improved Touch of Death | 322113 | 1 | PASSIVE | 7,7 | 8 | 101183,110025 |
| Vigorous Expulsion | 392900 | 1 | PASSIVE | 8,2 | 8 | 101158,101166,102433 |
| Yu'lon's Grace | 414131 | 1 | PASSIVE | 8,3 | 8 | 101136,101166 |
| Peace and Prosperity | 450448 | 1 | PASSIVE | 8,4 | 8 | 101136 |
| Fortifying Brew | 115203 | 1 | ACTIVE | 8,5 | 8 | 101136,101138 |
| Dance of the Wind | 414132 | 1 | PASSIVE | 8,6 | 8 | 101138,101140,101182 |
| Save Them All | 389579 | 1 | PASSIVE | 9,1 | 23 | 101156,101158 |
| Swift Art | 450622 | 1 | PASSIVE | 9,2 | 23 | 101156,101165 |
| Strength of Spirit / Profound Rebuttal | 387276 / 392910 | 1/1 | CHOICE | 9,3 | 23 | 101165 |
| Summon Black Ox Statue | 115315 | 1 | ACTIVE | 9,4 | 23 | 101163,101165,101173 |
| Ironshell Brew / Expeditious Fortification | 388814 / 388813 | 1/1 | CHOICE | 9,5 | 23 | 101173 |
| Diffuse Magic | 1243287 | 1 | PASSIVE | 9,6 | 23 | 101173 |
| Celestial Determination | 450638 | 1 | PASSIVE | 9,7 | 23 | 101140,101181 |
| Chi Proficiency | 450426 | 2 | PASSIVE | 10,2 | 23 | 101135,101155,101157 |
| Healing Winds | 450560 | 1 | PASSIVE | 10,3 | 23 | 101135 |
| Windwalking | 157411 | 1 | PASSIVE | 10,4 | 23 | 101135,101172,101174 |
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
| Keg Smash | 121253 | 1 | ACTIVE | 2,18 | — | — |
| Purifying Brew | 119582 | 1 | ACTIVE | 3,17 | — | 101088 |
| Shuffle | 322120 | 1 | PASSIVE | 3,19 | — | 101088 |
| August Blessing | 454483 | 1 | PASSIVE | 4,16 | — | 101064 |
| Staggering Strikes / Quick Sip | 387625 / 388505 | 1/1 | CHOICE | 4,17 | — | 101064 |
| Elixir of Determination | 455139 | 1 | PASSIVE | 4,18 | — | 101064,101087 |
| Improved Blackout Kick | 383695 | 1 | PASSIVE | 4,19 | — | 101087 |
| Swift as a Coursing River | 1263346 | 1 | PASSIVE | 4,20 | — | 101087 |
| Gift of the Ox | 124502 | 1 | PASSIVE | 5,16 | — | 101065,109883 |
| Special Delivery / Rushing Jade Wind | 196730 / 116847 | 1/1 | CHOICE | 5,18 | — | 101065,101072,101085 |
| Spirit of the Ox | 400629 | 1 | PASSIVE | 5,20 | — | 101063,101072 |
| Jade Flash | 1262334 | 1 | PASSIVE | 6,15 | 8 | 101071 |
| Celestial Brew / Celestial Infusion | 322507 / 1241059 | 1/1 | CHOICE | 6,16 | 8 | 101071 |
| Niuzao's Resolve | 1241097 | 1 | PASSIVE | 6,17 | 8 | 101071,101202 |
| Celestial Flames | 1263353 | 1 | PASSIVE | 6,18 | 8 | 101202 |
| Shadowboxing Treads / Fluidity of Motion | 387638 / 387230 | 1/1 | CHOICE | 6,19 | 8 | 101086,101202 |
| Elusive Footwork | 387046 | 1 | PASSIVE | 6,20 | 8 | 101086 |
| One With the Wind | 454484 | 1 | PASSIVE | 6,21 | 8 | 101086 |
| Breath of Fire | 115181 | 1 | ACTIVE | 7,15 | 8 | 101067,101070 |
| Gai Plin's Imperial Brew | 383700 | 1 | PASSIVE | 7,17 | 8 | 101067,101076,101084 |
| Light Brewing / Training of Niuzao | 325093 / 383714 | 1/1 | CHOICE | 7,19 | 8 | 101076,101078,109882 |
| Pretense of Instability | 393516 | 1 | PASSIVE | 7,21 | 8 | 101710,109882 |
| Scalding Brew / Sal'salabim's Strength | 383698 / 383697 | 1/1 | CHOICE | 8,15 | 8 | 101069 |
| Fortifying Brew: Determination | 322960 | 1 | ACTIVE | 8,16 | 8 | 101067,101069,102004 |
| Bob and Weave / Black Ox Brew | 280515 / 115399 | 1/1 | CHOICE | 8,17 | 8 | 102004 |
| Walk with the Ox | 387219 | 2 | PASSIVE | 8,18 | 8 | 101076,101082,102004 |
| Zen State | 1241136 | 1 | PASSIVE | 8,19 | 8 | 101082 |
| Tranquil Spirit | 393357 | 1 | PASSIVE | 8,20 | 8 | 101082,101201,109882 |
| Face Palm | 389942 | 1 | PASSIVE | 8,21 | 8 | 101201 |
| Dragonfire Brew / Charred Passions | 383994 / 386965 | 1/1 | CHOICE | 9,14 | 20 | 101188 |
| High Tolerance | 196737 | 2 | PASSIVE | 9,16 | 20 | 101068,101188,101190 |
| Press the Advantage / Blackout Combo | 418359 / 196736 | 1/1 | CHOICE | 9,18 | 20 | 101074,101077,101190 |
| Anvil and Stave | 386937 | 2 | PASSIVE | 9,20 | 20 | 101077,101080,101083 |
| Counterstrike | 383785 | 1 | PASSIVE | 9,22 | 20 | 101080 |
| Exploding Keg | 325153 | 1 | ACTIVE | 10,15 | 20 | 101187,101188,101189 |
| Ox Stance | 455068 | 1 | PASSIVE | 10,17 | 20 | 101189,101190,101193 |
| Awakening Spirit / Vital Flame | 1262628 / 1262659 | 1/1 | CHOICE | 10,19 | 20 | 101077,101081,101193 |
| Invoke Niuzao, the Black Ox | 132578 | 1 | ACTIVE | 10,21 | 20 | 101079,101080,101081 |
| Fuel on the Fire | 1262017 | 1 | PASSIVE | 11,14 | 20 | 101197 |
| Empty the Cellar | 1262329 | 1 | PASSIVE | 11,16 | 20 | 101197 |
| Stormstout's Last Keg | 383707 | 1 | PASSIVE | 11,18 | 20 | 101193,101196,101199 |
| Heart of the Ox | 1263245 | 1 | PASSIVE | 11,20 | 20 | 101075 |
| Mighty Stomp | 322740 | 1 | PASSIVE | 11,22 | 20 | 101075 |
| Bring Me Another | 1265129 | 1 | ACTIVE | 12,18 | 20 | — |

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
