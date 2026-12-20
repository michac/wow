---
title: Paladin Holy — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Paladin Holy — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Lay on Hands | 633 | 1 | ACTIVE | 2,2 | — | — |
| Auras of the Resolute | 385633 | 1 | ACTIVE | 2,4 | — | — |
| Hammer of Wrath | 1241288 | 1 | PASSIVE | 2,6 | — | — |
| Improved Cleanse | 393024 | 1 | PASSIVE | 3,1 | — | 81597 |
| Empyreal Ward | 387791 | 1 | PASSIVE | 3,2 | — | 81597 |
| Fist of Justice | 234299 | 1 | PASSIVE | 3,3 | — | 81597,81600 |
| Blinding Light | 115750 | 1 | ACTIVE | 3,5 | — | 81510,81600 |
| Turn Evil | 10326 | 1 | ACTIVE | 3,7 | — | 81510 |
| A Just Reward | 469411 | 2 | PASSIVE | 4,1 | — | 81508 |
| Afterimage | 385414 | 1 | PASSIVE | 4,2 | — | 81508,103859,109999 |
| Guided Prayer | 404357 | 1 | PASSIVE | 4,3 | — | 109999 |
| Divine Steed | 190784 | 1 | ACTIVE | 4,4 | — | 81598,81600,109999 |
| Light's Countenance | 469325 | 1 | PASSIVE | 4,5 | — | 81598 |
| Greater Judgment | 231644 | 1 | PASSIVE | 4,6 | — | 81510,81598 |
| Wrench Evil / Stand Against Evil | 460720 / 469317 | 1/1 | CHOICE | 4,7 | — | 93010 |
| Holy Reprieve | 469445 | 1 | PASSIVE | 5,1 | — | 81613,103858 |
| Cavalier | 230332 | 1 | PASSIVE | 5,3 | — | 81632 |
| Divine Spurs | 469409 | 1 | PASSIVE | 5,4 | — | 81632 |
| Steed of Liberty / Blessing of Freedom | 469304 / 1044 | 1/1 | CHOICE | 5,5 | — | 81632 |
| Armory of Light | 1277443 | 1 | PASSIVE | 5,7 | — | 92220,103855 |
| Obduracy | 385427 | 2 | PASSIVE | 6,2 | 8 | 81605,103860 |
| Divine Toll / Holy Prism | 375576 / 114165 | 1/1 | CHOICE | 6,4 | 8 | 81605,81631 |
| Echoing Blessings / Unbound Freedom | 387801 / 305394 | 1/1 | CHOICE | 6,5 | 8 | 81631 |
| Sanctified Plates | 402964 | 2 | PASSIVE | 6,6 | 8 | 81631,92220,110092 |
| Divine Reach | 469476 | 1 | PASSIVE | 7,1 | 8 | 81630,103860 |
| Brought to Light | 1265549 | 1 | PASSIVE | 7,2 | 8 | 81630 |
| Blessing of Sacrifice | 6940 | 1 | ACTIVE | 7,3 | 8 | 81496,81605,81630 |
| Divine Resonance / Quickened Invocation | 386738 / 379391 | 1/1 | CHOICE | 7,4 | 8 | 81496 |
| Blessing of Protection | 1022 | 1 | ACTIVE | 7,5 | 8 | 81496,93009,93520 |
| Fear No Evil | 1265541 | 1 | PASSIVE | 7,6 | 8 | 93009 |
| Consecrated Ground | 204054 | 1 | PASSIVE | 7,7 | 8 | 93009 |
| Holy Aegis | 385515 | 1 | PASSIVE | 8,2 | 8 | 81614,93168,109998 |
| Sacrifice of the Just / Recompense | 384820 / 384914 | 1/1 | CHOICE | 8,3 | 8 | 81614 |
| Sacred Strength / Divine Purpose | 469337 / 223817 | 1/1 | CHOICE | 8,4 | 8 | 81614,81616 |
| Improved Blessing of Protection | 384909 | 1 | PASSIVE | 8,5 | 8 | 81616 |
| Unbreakable Spirit | 114154 | 1 | PASSIVE | 8,6 | 8 | 81543,81616,109997 |
| Lightforged Blessing | 406468 | 1 | PASSIVE | 9,1 | 23 | 81609,93168 |
| Lightforged Blessing | 406468 | 1 | PASSIVE | 9,1 | 23 | 81609,93168 |
| Lead the Charge | 469780 | 1 | PASSIVE | 9,2 | 23 | 81607,81609 |
| Worthy Sacrifice / Righteous Protection | 469279 / 469321 | 1/1 | CHOICE | 9,3 | 23 | 81607 |
| Holy Ritual | 199422 | 1 | PASSIVE | 9,4 | 23 | 81607,93191 |
| Blessed Calling | 469770 | 1 | PASSIVE | 9,5 | 23 | 81617,93191 |
| Inspired Guard | 469439 | 1 | PASSIVE | 9,6 | 23 | 81615,81617 |
| Light's Revocation | 146956 | 1 | PASSIVE | 9,7 | 23 | 81543,81615 |
| Faith's Armor | 406101 | 1 | PASSIVE | 10,1 | 23 | 103852,103853,103867 |
| Stoicism | 469316 | 1 | PASSIVE | 10,2 | 23 | 103867 |
| Seal of Might | 385450 | 2 | PASSIVE | 10,3 | 23 | 103865,103866,103867 |
| Vengeful Wrath | 1241958 | 2 | PASSIVE | 10,5 | 23 | 103864,103866,103868 |
| Eye for an Eye | 469309 | 1 | PASSIVE | 10,6 | 23 | 103864 |
| Golden Path / Selfless Healer | 377128 / 469434 | 1/1 | CHOICE | 10,7 | 23 | 81608,103864 |
| Blessing of Dawn | 183416 | 1 | PASSIVE | 11,2 | 23 | 81495,81621,103862 |
| Lightbearer | 469416 | 1 | PASSIVE | 11,4 | 23 | 81621,103851 |
| Blessing of Dusk | 1241945 | 1 | PASSIVE | 11,6 | 23 | 81628,103851,103856 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Holy Shock | 20473 | 1 | ACTIVE | 2,18 | — | — |
| Infusion of Light | 53576 | 1 | PASSIVE | 3,17 | — | 81555 |
| Light of Dawn | 85222 | 1 | ACTIVE | 3,19 | — | 81555 |
| Light's Conviction | 414073 | 1 | PASSIVE | 4,16 | — | 81569 |
| Aura Mastery | 31821 | 1 | ACTIVE | 4,18 | — | 81565,81569 |
| Beacon of the Lightbringer | 197446 | 1 | PASSIVE | 4,20 | — | 81565 |
| Extrication | 461278 | 1 | PASSIVE | 5,15 | — | 93927 |
| Ringing of the Heavens | 1241542 | 1 | PASSIVE | 5,17 | — | 81567 |
| Unending Light | 1271221 | 1 | PASSIVE | 5,19 | — | 81567 |
| Awestruck | 417855 | 1 | PASSIVE | 5,21 | — | 81568 |
| Moment of Compassion / Resplendent Light | 387786 / 392902 | 1/1 | CHOICE | 6,14 | 8 | 81590 |
| Divine Favor | 1270916 | 1 | PASSIVE | 6,16 | 8 | 93927,108099 |
| Unwavering Spirit / Protection of Tyr | 392911 / 200430 | 1/1 | CHOICE | 6,18 | 8 | 81567 |
| Imbued Infusions | 392961 | 1 | PASSIVE | 6,20 | 8 | 81568,81575 |
| Light of the Martyr | 447985 | 1 | PASSIVE | 6,22 | 8 | 81564 |
| Righteous Judgment | 414113 | 1 | PASSIVE | 7,15 | 8 | 81570,81571,81590 |
| Saved by the Light | 157047 | 1 | PASSIVE | 7,17 | 8 | 81566,81570,108099 |
| Light's Protection | 461243 | 1 | PASSIVE | 7,19 | 8 | 81557,81566 |
| Overflowing Light | 461244 | 1 | PASSIVE | 7,20 | 8 | 81557 |
| Shining Righteousness | 414443 | 1 | PASSIVE | 7,21 | 8 | 81557,81564 |
| Liberation / Crusader's Might | 461287 / 196926 | 1/1 | CHOICE | 8,14 | 8 | 81571,93523 |
| Tirion's Devotion | 414720 | 1 | PASSIVE | 8,15 | 8 | 93523 |
| Commanding Light | 387781 | 1 | PASSIVE | 8,16 | 8 | 81570,81574,93523 |
| Glistening Radiance | 1241805 | 1 | PASSIVE | 8,17 | 8 | 81574 |
| Breaking Dawn | 387879 | 2 | PASSIVE | 8,18 | 8 | 81574,93522 |
| Divine Revelations | 387808 | 1 | PASSIVE | 8,19 | 8 | 93522 |
| Divine Glimpse | 387805 | 1 | PASSIVE | 8,20 | 8 | 81556,81562,93522 |
| Bestow Light | 448040 | 1 | PASSIVE | 8,22 | 8 | 81561 |
| Beacon of Faith / Beacon of Virtue | 156910 / 200025 | 1/1 | CHOICE | 9,15 | 20 | 81573,81580,102502 |
| Empyrean Legacy | 1241358 | 1 | PASSIVE | 9,16 | 20 | 81580 |
| Veneration | 392938 | 1 | PASSIVE | 9,17 | 20 | 81576,81580,81583 |
| Avenging Wrath / Avenging Crusader | 31884 / 216331 | 1/1 | CHOICE | 9,19 | 20 | 81578,81583,81585 |
| Reclamation | 415364 | 1 | PASSIVE | 9,21 | 20 | 81560,81585 |
| Pillars of Light | 1232616 | 1 | PASSIVE | 10,14 | 20 | 81554 |
| Seek Deliverance | 1271016 | 1 | PASSIVE | 10,16 | 20 | 81554,81581,103831 |
| Sanctified Wrath / Awakening | 53376 / 414195 | 1/1 | CHOICE | 10,18 | 20 | 81584 |
| Call of the Righteous | 1241511 | 2 | PASSIVE | 10,20 | 20 | 81584 |
| Truth Prevails | 461273 | 1 | PASSIVE | 10,21 | 20 | 81558 |
| Divine Overload | 1271077 | 1 | PASSIVE | 10,22 | 20 | 81558,81560 |
| Rising Sunlight | 1277651 | 1 | PASSIVE | 11,15 | 20 | 81554 |
| Glorious Dawn | 461246 | 1 | PASSIVE | 11,17 | 20 | 81592,81594 |
| Seraphic Barrier | 1241714 | 1 | PASSIVE | 11,18 | 20 | 81592 |
| Tyr's Deliverance / Hand of Divinity | 1241275 / 1242008 | 1/1 | CHOICE | 11,19 | 20 | 81584,81587,81592 |
| Inflorescence of the Sunwell | 392907 | 1 | PASSIVE | 11,21 | 20 | 81587,81589,108034 |
| Beacon of the Savior | 1244878 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: Lightsmith

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Holy Bulwark | 432459 | 1 | ACTIVE | 7,11 | — | — |
| Holy Armaments | 432459 | 1 | ACTIVE | 7,11 | — | — |
| Rite of Sanctification / Rite of Adjuration | 433568 / 433583 | 1/1 | CHOICE | 8,9 | — | 95234,110257 |
| Solidarity | 432802 | 1 | PASSIVE | 8,10 | — | 95234,110257 |
| Divine Guidance / Blessed Assurance | 433106 / 433015 | 1/1 | CHOICE | 8,11 | — | 95234,110257 |
| Masterwork | 1271387 | 1 | PASSIVE | 8,12 | — | 95234,110257 |
| Laying Down Arms | 432866 | 1 | PASSIVE | 9,9 | — | 95233 |
| Divine Inspiration / Forewarning | 432964 / 432804 | 1/1 | CHOICE | 9,10 | — | 95228 |
| Authoritative Rebuke / Tempered in Battle | 469886 / 469701 | 1/1 | CHOICE | 9,11 | — | 95235 |
| Hammer and Anvil | 433718 | 1 | PASSIVE | 9,12 | — | 109742 |
| Shared Resolve | 432821 | 1 | PASSIVE | 10,9 | — | 95236 |
| Valiance | 432919 | 1 | PASSIVE | 10,10 | — | 95231 |
| Reflection of Radiance | 1271466 | 1 | PASSIVE | 10,11 | — | 95232 |
| Resounding Strike | 1271553 | 1 | PASSIVE | 10,12 | — | 109743 |
| Blessing of the Forge | 433011 | 1 | PASSIVE | 11,11 | — | 95229,95237,95238,109744 |

## Hero: Herald of the Sun

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Dawnlight | 431377 | 1 | PASSIVE | 2,11 | — | — |
| Morning Star / Gleaming Rays | 431482 / 431480 | 1/1 | CHOICE | 3,9 | — | 95099 |
| Eternal Flame | 156322 | 1 | ACTIVE | 3,10 | — | 95099 |
| Luminosity | 431402 | 1 | PASSIVE | 3,11 | — | 95099 |
| Endless Gleam | 1263787 | 1 | PASSIVE | 3,12 | — | 95099 |
| Illumine / Will of the Dawn | 431423 / 431406 | 1/1 | CHOICE | 4,9 | — | 95073 |
| Blessing of An'she / Lingering Radiance | 445200 / 431407 | 1/1 | CHOICE | 4,10 | — | 95095 |
| Sun Sear | 431413 | 1 | PASSIVE | 4,11 | — | 95080 |
| Solar Grace | 431404 | 1 | PASSIVE | 4,12 | — | 109748 |
| Aurora | 439760 | 1 | PASSIVE | 5,9 | — | 95098 |
| Walk Into Light | 1263782 | 1 | PASSIVE | 5,10 | — | 95071 |
| Second Sunrise | 431474 | 1 | PASSIVE | 5,11 | — | 95072 |
| Born in Sunlight | 1263920 | 1 | PASSIVE | 5,12 | — | 109750 |
| Sun's Avatar | 431425 | 1 | PASSIVE | 6,11 | — | 95069,95086,95094,109749 |
