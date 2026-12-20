---
title: Demon Hunter Vengeance — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Demon Hunter Vengeance — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Vengeful Retreat | 198793 | 1 | ACTIVE | 2,2 | — | — |
| Felblade | 232893 | 1 | ACTIVE | 2,4 | — | — |
| Sigil of Misery | 207684 | 1 | ACTIVE | 2,6 | — | — |
| Vengeful Bonds | 320635 | 1 | PASSIVE | 3,2 | — | 90942 |
| Unrestrained Fury | 320770 | 1 | PASSIVE | 3,3 | — | 90942,108722 |
| Shattered Restoration | 389824 | 1 | PASSIVE | 3,5 | — | 90946,108722 |
| Improved Sigil of Misery | 320418 | 1 | PASSIVE | 3,6 | — | 90946 |
| Bouncing Glaives | 320386 | 1 | PASSIVE | 4,2 | — | 90930,90941 |
| Imprison | 217832 | 1 | ACTIVE | 4,4 | — | 90941,90950 |
| Charred Warblades | 213010 | 1 | PASSIVE | 4,6 | — | 90945,90950 |
| Chaos Nova | 179057 | 1 | ACTIVE | 5,1 | — | 90931 |
| Improved Disrupt | 320361 | 1 | PASSIVE | 5,3 | — | 90931,91007 |
| Consume Magic | 278326 | 1 | ACTIVE | 5,5 | — | 90948,91007 |
| Aldrachi Design | 391409 | 1 | PASSIVE | 5,7 | — | 90948 |
| Focused Ire | 1266296 | 1 | PASSIVE | 6,1 | 8 | 108729,108729 |
| Master of the Glaive / Champion of the Glaive | 389763 / 429211 | 1/1 | CHOICE | 6,2 | 8 | 90938 |
| Disrupting Fury | 183782 | 1 | PASSIVE | 6,3 | 8 | 90938 |
| Blazing Path | 320416 | 1 | PASSIVE | 6,4 | 8 | 90938,91006 |
| Swallowed Anger | 320313 | 1 | PASSIVE | 6,5 | 8 | 91006 |
| Aura of Pain | 207347 | 1 | PASSIVE | 6,6 | 8 | 90999,91006 |
| Live by the Glaive | 428607 | 1 | PASSIVE | 6,7 | 8 | 90999 |
| Pursuit | 320654 | 1 | PASSIVE | 7,1 | 8 | 90994,95154 |
| Soul Rending | 204909 | 2 | PASSIVE | 7,3 | 8 | 90937,90994,95150 |
| Felfire Haste | 389846 | 1 | PASSIVE | 7,4 | 8 | 95150 |
| Infernal Armor | 320331 | 2 | PASSIVE | 7,5 | 8 | 90933,95150 |
| Burn It Out / Soul Cleanse | 1266316 / 1266496 | 1/1 | CHOICE | 7,6 | 8 | 90933 |
| Lost in Darkness | 389849 | 1 | PASSIVE | 7,7 | 8 | 90933,95151 |
| Illidari Knowledge | 389696 | 2 | PASSIVE | 8,2 | 8 | 90936,90940 |
| Felbound | 1266762 | 1 | PASSIVE | 8,4 | 8 | 90936,90939,91004 |
| Will of the Illidari | 389695 | 2 | PASSIVE | 8,6 | 8 | 90927,90947,91004 |
| Internal Struggle | 393822 | 1 | PASSIVE | 9,2 | 23 | 90935 |
| Furious | 1266326 | 1 | PASSIVE | 9,3 | 23 | 90935,108728 |
| Remorseless | 1266328 | 1 | PASSIVE | 9,5 | 23 | 91000,108728 |
| First In, Last Out | 1266497 | 1 | PASSIVE | 9,6 | 23 | 91000 |
| Erratic Felheart | 391397 | 2 | PASSIVE | 10,2 | 23 | 90934,90934 |
| Final Breath | 1266500 | 1 | PASSIVE | 10,3 | 23 | 95152 |
| Darkness | 196718 | 1 | ACTIVE | 10,4 | 23 | 90929,95152 |
| Demon Muzzle | 1266329 | 1 | PASSIVE | 10,5 | 23 | 90929 |
| Soul Splitter | 1266330 | 2 | PASSIVE | 10,6 | 23 | 95149 |
| Wings of Wrath | 1266493 | 1 | PASSIVE | 11,2 | 23 | 90996 |
| Long Night / Pitch Black | 389781 / 389783 | 1/1 | CHOICE | 11,4 | 23 | 91002 |
| Demonic Resilience | 1266307 | 1 | PASSIVE | 11,6 | 23 | 90949 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Fel Devastation | 212084 | 1 | ACTIVE | 2,18 | — | — |
| Spirit Bomb | 247454 | 1 | ACTIVE | 3,17 | — | 90991 |
| Fiery Brand | 204021 | 1 | ACTIVE | 3,19 | — | 90991 |
| Perfectly Balanced Glaive | 320387 | 1 | PASSIVE | 4,16 | — | 90990 |
| Quickened Sigils | 209281 | 1 | PASSIVE | 4,18 | — | 90951,90990 |
| Ascending Flame | 428603 | 1 | PASSIVE | 4,20 | — | 90951 |
| Tempered Steel | 1265800 | 1 | PASSIVE | 5,15 | — | 90970 |
| Calcified Spikes | 389720 | 1 | PASSIVE | 5,16 | — | 90970 |
| Feed the Demon | 218612 | 1 | PASSIVE | 5,18 | — | 90989 |
| Retaliation | 389729 | 1 | PASSIVE | 5,20 | — | 90960 |
| Felfire Fist | 389724 | 1 | PASSIVE | 5,21 | — | 90960 |
| Sigil of Spite | 390163 | 1 | ACTIVE | 6,14 | 8 | 90968 |
| Agonizing Flames | 207548 | 1 | PASSIVE | 6,16 | 8 | 90967,90968,90988 |
| Sigil of Silence | 202137 | 1 | ACTIVE | 6,18 | 8 | 90988 |
| Burning Blood | 390213 | 1 | PASSIVE | 6,20 | 8 | 90952,90953,90988 |
| Revel in Pain | 343014 | 1 | PASSIVE | 6,22 | 8 | 90953 |
| Frailty | 389958 | 1 | PASSIVE | 7,15 | 8 | 90971,90978 |
| Feast of Souls | 207697 | 1 | PASSIVE | 7,16 | 8 | 90971 |
| Fallout | 227174 | 1 | PASSIVE | 7,17 | 8 | 90966,90971 |
| Ruinous Bulwark | 326853 | 1 | PASSIVE | 7,18 | 8 | 90966 |
| Volatile Flameblood | 390808 | 1 | PASSIVE | 7,19 | 8 | 90966,90987 |
| Soul Barrier / Soul Sigils | 1265924 / 395446 | 1/1 | CHOICE | 7,20 | 8 | 90987 |
| Fel Flame Fortification | 389705 | 1 | PASSIVE | 7,21 | 8 | 90957,90987 |
| Void Reaver | 268175 | 1 | PASSIVE | 8,14 | 8 | 90977 |
| Painbringer | 207387 | 2 | PASSIVE | 8,16 | 8 | 90969,90972,90977 |
| Roaring Fire | 391178 | 1 | PASSIVE | 8,18 | 8 | 90965,90972,90986 |
| Fiery Demise | 389220 | 2 | PASSIVE | 8,20 | 8 | 90955,90956,90986 |
| Chains of Anger | 389715 | 1 | PASSIVE | 8,22 | 8 | 90955 |
| Focused Cleave | 343207 | 1 | PASSIVE | 9,15 | 20 | 90974,90976 |
| Soulmonger | 389711 | 1 | PASSIVE | 9,16 | 20 | 90976 |
| Stoke the Flames | 393827 | 1 | PASSIVE | 9,18 | 20 | 90954,90958,90976 |
| Burning Alive | 207739 | 1 | PASSIVE | 9,20 | 20 | 90958 |
| Cycle of Binding | 389718 | 1 | PASSIVE | 9,21 | 20 | 90958,90964 |
| Vulnerability | 389976 | 2 | PASSIVE | 10,16 | 20 | 90973,90975 |
| Vengeful Beast | 1265818 | 1 | PASSIVE | 10,18 | 20 | 90959,90973,90984 |
| Charred Flesh | 336639 | 2 | PASSIVE | 10,20 | 20 | 90959,90963 |
| Soulcrush | 389985 | 1 | PASSIVE | 11,16 | 20 | 90981 |
| Soul Carver | 207407 | 1 | ACTIVE | 11,17 | 20 | 90981,90983 |
| Last Resort | 209258 | 1 | PASSIVE | 11,18 | 20 | 90983 |
| Darkglare Boon | 389708 | 1 | PASSIVE | 11,19 | 20 | 90962,90983 |
| Down in Flames | 389732 | 1 | PASSIVE | 11,20 | 20 | 90962 |
| Untethered Rage | 1270444 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: Aldrachi Reaver

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Art of the Glaive | 442290 | 1 | PASSIVE | 2,11 | — | — |
| Fury of the Aldrachi | 442718 | 1 | PASSIVE | 3,9 | — | 94915 |
| Evasive Action / Unhindered Assault | 444926 / 444931 | 1/1 | CHOICE | 3,10 | — | 94915 |
| Reaver's Mark | 442679 | 1 | PASSIVE | 3,11 | — | 94915 |
| Broken Spirit | 1272143 | 1 | PASSIVE | 3,12 | — | 94915 |
| Aldrachi Tactics | 442683 | 1 | PASSIVE | 4,9 | — | 94898 |
| Army Unto Oneself / Incorruptible Spirit | 442714 / 442736 | 1/1 | CHOICE | 4,10 | — | 94911 |
| Wounded Quarry | 442806 | 1 | PASSIVE | 4,11 | — | 94903 |
| Keen Edge | 1272138 | 1 | PASSIVE | 4,12 | — | 109771 |
| Incisive Blade | 442492 | 1 | PASSIVE | 5,9 | — | 94914 |
| Keen Engagement / Preemptive Strike | 442497 / 444997 | 1/1 | CHOICE | 5,10 | — | 94896 |
| Bladecraft | 1272153 | 1 | PASSIVE | 5,11 | — | 94897 |
| Warblade's Hunger | 442502 | 1 | PASSIVE | 5,12 | — | 109770 |
| Thrill of the Fight | 442686 | 1 | PASSIVE | 6,11 | — | 94895,94906,94910,109769 |

## Hero: Annihilator

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Voidfall | 1253304 | 1 | PASSIVE | 7,10 | — | — |
| Swift Erasure | 1253668 | 1 | PASSIVE | 8,9 | — | 109449 |
| Meteoric Rise | 1253377 | 1 | PASSIVE | 8,10 | — | 109449 |
| Catastrophe | 1253769 | 1 | PASSIVE | 8,11 | — | 109449 |
| Phase Shift | 1256245 | 1 | PASSIVE | 8,12 | — | 109449 |
| Path to Oblivion / State of Matter | 1253399 / 1253402 | 1/1 | CHOICE | 9,9 | — | 109454 |
| Mass Acceleration | 1256295 | 1 | PASSIVE | 9,10 | — | 109455 |
| Doomsayer / Harness the Cosmos | 1253676 / 1279247 | 1/1 | CHOICE | 9,11 | — | 109453 |
| Celestial Echoes | 1253415 | 1 | PASSIVE | 9,12 | — | 109452 |
| Final Hour | 1253805 | 1 | PASSIVE | 10,9 | — | 109448 |
| Meteoric Fall | 1253391 | 1 | PASSIVE | 10,10 | — | 109447 |
| Dark Matter | 1256307 | 1 | PASSIVE | 10,11 | — | 109450 |
| Otherworldly Focus | 1253817 | 1 | PASSIVE | 10,12 | — | 109451 |
| World Killer | 1256353 | 1 | PASSIVE | 11,10 | — | 109443,109444,109445,109446 |
