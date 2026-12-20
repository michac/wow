---
title: Demon Hunter Havoc — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Demon Hunter Havoc — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Vengeful Retreat | 198793 | 1 | ACTIVE | 2,2 | — | — |
| Felblade | 232893 | 1 | ACTIVE | 2,4 | — | — |
| Sigil of Misery | 207684 | 1 | ACTIVE | 2,6 | — | — |
| Vengeful Bonds | 320635 | 1 | PASSIVE | 3,2 | — | 90942 |
| Unrestrained Fury | 320770 | 1 | PASSIVE | 3,3 | — | 90942,91008 |
| Shattered Restoration | 389824 | 1 | PASSIVE | 3,5 | — | 90946,91008,91008 |
| Improved Sigil of Misery | 320418 | 1 | PASSIVE | 3,6 | — | 90946 |
| Bouncing Glaives | 320386 | 1 | PASSIVE | 4,2 | — | 90930,90941 |
| Imprison | 217832 | 1 | ACTIVE | 4,4 | — | 90941,90950 |
| Charred Warblades | 213010 | 1 | PASSIVE | 4,6 | — | 90945,90950 |
| Chaos Nova | 179057 | 1 | ACTIVE | 5,1 | — | 90931,90931,90931,90931,90931 |
| Improved Disrupt | 320361 | 1 | PASSIVE | 5,3 | — | 90931,91007 |
| Consume Magic | 278326 | 1 | ACTIVE | 5,5 | — | 90948,91007 |
| Aldrachi Design | 391409 | 1 | PASSIVE | 5,7 | — | 90948 |
| Focused Ire | 1266296 | 1 | PASSIVE | 6,1 | 8 | 90993 |
| Master of the Glaive / Champion of the Glaive | 389763 / 429211 | 1/1 | CHOICE | 6,2 | 8 | 90938,90993 |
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
| Furious | 1266326 | 1 | PASSIVE | 9,3 | 23 | 90935,91003 |
| Remorseless | 1266328 | 1 | PASSIVE | 9,5 | 23 | 91000,91003 |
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
| Eye Beam | 198013 | 1 | ACTIVE | 2,18 | — | — |
| Critical Chaos | 320413 | 1 | PASSIVE | 3,16 | — | 91018 |
| Burning Hatred | 320374 | 1 | PASSIVE | 3,19 | — | 91018 |
| Never Say Die | 427794 | 1 | PASSIVE | 4,15 | — | 91028 |
| Improved Chaos Strike | 343206 | 1 | PASSIVE | 4,16 | — | 91028 |
| First Blood | 206416 | 1 | PASSIVE | 4,18 | — | 90923,91028 |
| Accelerated Blade | 391275 | 1 | PASSIVE | 4,19 | — | 90923 |
| Demon Hide | 428241 | 1 | PASSIVE | 4,21 | — | 90923 |
| Desperate Instincts | 205411 | 1 | PASSIVE | 5,16 | — | 90925,91030,93014 |
| Deflecting Dance / Mortal Dance | 427776 / 328725 | 1/1 | CHOICE | 5,19 | — | 90925,91011,91017 |
| Initiative | 388108 | 1 | PASSIVE | 6,15 | 8 | 93016 |
| Scars of Suffering | 428232 | 1 | PASSIVE | 6,16 | 8 | 93016 |
| Demonic | 213410 | 1 | PASSIVE | 6,18 | 8 | 93015,93016 |
| Furious Throws | 393029 | 1 | PASSIVE | 6,19 | 8 | 93015 |
| Trail of Ruin | 258881 | 1 | PASSIVE | 6,21 | 8 | 93015 |
| Tactical Retreat | 389688 | 1 | PASSIVE | 7,15 | 8 | 91027 |
| Blind Fury | 203550 | 2 | PASSIVE | 7,16 | 8 | 90914,90922,91027 |
| Furious Gaze | 343311 | 1 | PASSIVE | 7,18 | 8 | 90922 |
| Dancing with Fate | 389978 | 2 | PASSIVE | 7,19 | 8 | 90915,90922,93013 |
| Growing Inferno | 390158 | 1 | PASSIVE | 7,21 | 8 | 90915 |
| Exergy / Inertia | 206476 / 427640 | 1/1 | CHOICE | 8,15 | 8 | 91022 |
| Isolated Prey | 388113 | 1 | PASSIVE | 8,16 | 8 | 91022,91026 |
| The Hunt | 370965 | 1 | ACTIVE | 8,18 | 8 | 91015,91025,91026 |
| Serrated Glaive | 390154 | 1 | PASSIVE | 8,19 | 8 | 90916,91015 |
| Burning Wound | 391189 | 1 | PASSIVE | 8,21 | 8 | 90916 |
| Unbound Chaos | 347461 | 1 | PASSIVE | 9,15 | 20 | 91021 |
| Chaos Theory / Inner Demon | 389687 / 389693 | 1/1 | CHOICE | 9,16 | 20 | 90921,91021,91036 |
| Chaotic Transformation | 388112 | 1 | PASSIVE | 9,18 | 20 | 90921 |
| Relentless Onslaught / Soulscar | 389977 / 388106 | 1/1 | CHOICE | 9,19 | 20 | 90917,90921,91013 |
| Ragefire | 388107 | 1 | PASSIVE | 9,21 | 20 | 90917 |
| Know Your Enemy | 388118 | 2 | PASSIVE | 10,16 | 20 | 91020,91024,91035 |
| Cycle of Hatred | 258887 | 1 | PASSIVE | 10,18 | 20 | 91024 |
| Chaotic Disposition | 428492 | 2 | PASSIVE | 10,19 | 20 | 90918,91012,91024 |
| Essence Break | 258860 | 1 | ACTIVE | 11,15 | 20 | 91034 |
| Glaive Tempest | 1244557 | 1 | PASSIVE | 11,16 | 20 | 91032,91034 |
| Shattered Destiny / Collective Anguish | 388116 / 390152 | 1/1 | CHOICE | 11,18 | 20 | 91032 |
| Screaming Brutality | 1220506 | 1 | PASSIVE | 11,19 | 20 | 91032,95147 |
| A Fire Inside | 427775 | 1 | PASSIVE | 11,21 | 20 | 95147 |
| Eternal Hunt | 1270898 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: Fel-Scarred

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Demonsurge | 452402 | 1 | PASSIVE | 7,11 | — | — |
| Wave of Debilitation / Pursuit of Angriness | 452403 / 452404 | 1/1 | CHOICE | 8,9 | — | 94917 |
| Focused Hatred | 452405 | 1 | PASSIVE | 8,10 | — | 94917 |
| Set Fire to the Pain / Improved Soul Rending | 452406 / 452407 | 1/1 | CHOICE | 8,11 | — | 94917 |
| Blind Focus | 1272364 | 1 | PASSIVE | 8,12 | — | 94917 |
| Burning Blades | 452408 | 1 | PASSIVE | 9,9 | — | 94913 |
| Violent Transformation | 452409 | 1 | PASSIVE | 9,10 | — | 94918 |
| Enduring Torment | 452410 | 1 | PASSIVE | 9,11 | — | 94899 |
| Undying Embers | 1272405 | 1 | PASSIVE | 9,12 | — | 109773 |
| Untethered Fury | 452411 | 1 | PASSIVE | 10,9 | — | 94905 |
| Student of Suffering / Flamebound | 452412 / 452413 | 1/1 | CHOICE | 10,10 | — | 94912 |
| Monster Rising | 452414 | 1 | PASSIVE | 10,11 | — | 94916 |
| Volatile Instinct | 1272453 | 1 | PASSIVE | 10,12 | — | 109774 |
| Demonic Intensity | 452415 | 1 | PASSIVE | 11,11 | — | 94902,94904,94909,109772 |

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
