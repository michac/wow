---
title: Warrior Fury — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Warrior Fury — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Berserker Stance | 386196 | 1 | ACTIVE | 2,2 | — | — |
| Defensive Stance | 386208 | 1 | ACTIVE | 2,6 | — | — |
| Fast Footwork | 382260 | 1 | PASSIVE | 3,1 | — | 90325 |
| War Machine | 262231 | 1 | PASSIVE | 3,3 | — | 90325 |
| Thunder Clap | 6343 | 1 | ACTIVE | 3,5 | — | 92538 |
| Leeching Strikes | 382258 | 1 | PASSIVE | 3,7 | — | 92538 |
| Impending Victory | 202168 | 1 | ACTIVE | 4,2 | — | 90328,90344 |
| Heroic Leap | 6544 | 1 | ACTIVE | 4,4 | — | 90328,90343 |
| Crackling Thunder | 203201 | 1 | PASSIVE | 4,5 | — | 90343 |
| Storm Bolt | 107570 | 1 | ACTIVE | 4,6 | — | 90343,90371 |
| Storm of Blood | 1299025 | 1 | PASSIVE | 5,1 | — | 90326,90344 |
| Second Wind | 29838 | 1 | PASSIVE | 5,2 | — | 90326 |
| Frothing Berserker | 392792 | 1 | PASSIVE | 5,3 | — | 90326,90328,90346 |
| Bounding Stride | 202163 | 1 | PASSIVE | 5,4 | — | 90346 |
| Pain and Gain | 382549 | 1 | PASSIVE | 5,5 | — | 90337,90346 |
| Intervene / Interpose | 3411 / 1244088 | 1/1 | CHOICE | 5,7 | — | 90337,90371 |
| Shockwave | 46968 | 1 | ACTIVE | 6,2 | 8 | 90352,110654 |
| Overwhelming Rage | 382767 | 1 | PASSIVE | 6,3 | 8 | 90352 |
| Rallying Cry | 97462 | 1 | ACTIVE | 6,4 | 8 | 90352,90353 |
| Field Dressing | 1271926 | 1 | PASSIVE | 6,5 | 8 | 90353 |
| Spell Reflection | 23920 | 1 | ACTIVE | 6,6 | 8 | 90353,108674 |
| Wrecking Throw / Shattering Throw | 384110 / 64382 | 1/1 | CHOICE | 7,1 | 8 | 90375,110654 |
| Rumbling Earth | 275339 | 1 | PASSIVE | 7,2 | 8 | 90375 |
| Berserker Shout / Fearless | 384100 / 1271925 | 1/1 | CHOICE | 7,3 | 8 | 90331,90375 |
| Intimidating Shout / Piercing Howl | 5246 / 12323 | 1/1 | CHOICE | 7,5 | 8 | 90331,90385 |
| Honed Reflexes | 391271 | 1 | PASSIVE | 7,7 | 8 | 90385,108674 |
| Armored to the Teeth | 384124 | 2 | PASSIVE | 8,2 | 8 | 90348,90351 |
| Double Time | 103827 | 1 | PASSIVE | 8,4 | 8 | 90348,108705 |
| Reinforced Plates | 382939 | 2 | PASSIVE | 8,6 | 8 | 95956,108705 |
| Barbaric Training | 383082 | 1 | PASSIVE | 9,1 | 23 | 90366 |
| Javelineer | 1271948 | 1 | PASSIVE | 9,3 | 23 | 90366,90382 |
| Resonant Voice | 1243660 | 1 | PASSIVE | 9,5 | 23 | 90368,90382 |
| Crushing Force | 382764 | 1 | PASSIVE | 9,7 | 23 | 90368 |
| Cruel Strikes | 392777 | 2 | PASSIVE | 10,2 | 23 | 90347,110118 |
| Dual Wield Specialization | 382900 | 2 | PASSIVE | 10,4 | 23 | 108685,110118 |
| Wild Strikes | 382946 | 2 | PASSIVE | 10,6 | 23 | 108685,108686 |
| Anger Management | 152278 | 1 | PASSIVE | 11,1 | 23 | 90381 |
| Champion's Spear | 376079 | 1 | ACTIVE | 11,3 | 23 | 90373,90381 |
| Stance Mastery | 1280961 | 1 | PASSIVE | 11,5 | 23 | 90360,90373 |
| Battlefield Commander | 424742 | 1 | PASSIVE | 11,7 | 23 | 90360 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Bloodthirst | 23881 | 1 | ACTIVE | 2,18 | — | — |
| Raging Blow | 85288 | 1 | ACTIVE | 3,18 | — | 90392 |
| Sudden Death | 29725 | 1 | PASSIVE | 4,16 | — | 90396 |
| Frenzied Enrage / Powerful Enrage | 383848 / 440277 | 1/1 | CHOICE | 4,18 | — | 90396 |
| Improved Execute | 316402 | 1 | PASSIVE | 4,20 | — | 90396 |
| Focus in Chaos | 383486 | 1 | PASSIVE | 5,15 | — | 90430 |
| Enraged Regeneration | 184364 | 1 | ACTIVE | 5,17 | — | 90398,90430 |
| Warpaint | 208154 | 1 | PASSIVE | 5,19 | — | 90398,90429 |
| Improved Whirlwind | 12950 | 1 | PASSIVE | 5,21 | — | 90429 |
| Massacre | 206315 | 1 | PASSIVE | 6,15 | 8 | 90403 |
| Fresh Meat | 215568 | 1 | PASSIVE | 6,16 | 8 | 90395,90403 |
| Invigorating Fury | 383468 | 1 | PASSIVE | 6,17 | 8 | 90395 |
| Rampage | 184367 | 1 | ACTIVE | 6,18 | 8 | 90394,90395 |
| Improved Raging Blow | 383854 | 1 | PASSIVE | 6,20 | 8 | 90394,90427 |
| Rampaging Ruin | 1265357 | 1 | PASSIVE | 6,21 | 8 | 90427 |
| Deep Wounds | 1261060 | 1 | PASSIVE | 7,15 | 8 | 90399,90410 |
| Spite | 383852 | 2 | PASSIVE | 7,16 | 8 | 90399 |
| Scent of Blood | 1265355 | 1 | PASSIVE | 7,17 | 8 | 90408 |
| Kill or Be Killed | 1265361 | 1 | PASSIVE | 7,18 | 8 | 90408 |
| Hack and Slash | 383877 | 1 | PASSIVE | 7,19 | 8 | 90408 |
| Cruelty | 392931 | 2 | PASSIVE | 7,20 | 8 | 90390 |
| Meat Cleaver / Carving Blades | 280392 / 1300463 | 1/1 | CHOICE | 7,21 | 8 | 90390,90391 |
| Cold Steel, Hot Blood | 383959 | 1 | PASSIVE | 8,15 | 8 | 90397 |
| Ragedrinker | 1265356 | 1 | PASSIVE | 8,17 | 8 | 90397,109969 |
| Recklessness | 1719 | 1 | ACTIVE | 8,18 | 8 | 90407,109965,109969 |
| Bloodcraze | 393950 | 1 | PASSIVE | 8,19 | 8 | 90407,90428 |
| Wrath and Fury | 392936 | 1 | PASSIVE | 8,21 | 8 | 90428 |
| Deft Experience | 383295 | 2 | PASSIVE | 9,16 | 20 | 90402,109962 |
| Frenzy | 335077 | 1 | PASSIVE | 9,18 | 20 | 90405,90412,109962 |
| Critical Thinking | 383297 | 2 | PASSIVE | 9,20 | 20 | 90387,90405 |
| Vicious Contempt | 383885 | 1 | PASSIVE | 10,15 | 20 | 90421 |
| Odyn's Fury | 385059 | 1 | ACTIVE | 10,17 | 20 | 90406,90421 |
| Bloodborne | 385703 | 1 | PASSIVE | 10,19 | 20 | 90406,90425 |
| Surge of Adrenaline | 1265359 | 1 | PASSIVE | 10,21 | 20 | 90425 |
| Executioner's Wrath | 1265570 | 1 | PASSIVE | 11,16 | 20 | 109963,110203 |
| Reckless Abandon | 396749 | 1 | PASSIVE | 11,18 | 20 | 90401,110203 |
| Avatar / Bladestorm | 107574 / 227847 | 1/1 | CHOICE | 11,20 | 20 | 90401,109964 |
| Rampaging Berserker | 1269308 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: Slayer

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Slayer's Dominance | 444767 | 1 | PASSIVE | 2,11 | — | — |
| Imminent Demise | 444769 | 1 | PASSIVE | 3,9 | — | 94814 |
| Overwhelming Blades | 444772 | 1 | PASSIVE | 3,10 | — | 94814 |
| Relentless Pursuit / Vicious Agility | 444776 / 444777 | 1/1 | CHOICE | 3,11 | — | 94814 |
| Violent Euphoria | 1270717 | 1 | PASSIVE | 3,12 | — | 94814 |
| Death Drive | 444770 | 1 | PASSIVE | 4,9 | — | 94788 |
| Culling Cyclone / Brutal Finish | 444778 / 446085 | 1/1 | CHOICE | 4,10 | — | 94810 |
| Fierce Followthrough / Opportunist | 444773 / 444774 | 1/1 | CHOICE | 4,11 | — | 94795 |
| Deadly Focus | 1270718 | 1 | PASSIVE | 4,12 | — | 109817 |
| Show No Mercy | 444771 | 1 | PASSIVE | 5,9 | — | 94813 |
| Reap the Storm | 444775 | 1 | PASSIVE | 5,10 | — | 94786 |
| Slayer's Malice | 444779 | 1 | PASSIVE | 5,11 | — | 94787 |
| Unhinged | 386628 | 1 | PASSIVE | 5,12 | — | 109816 |
| Unrelenting Onslaught | 444780 | 1 | PASSIVE | 6,11 | — | 94784,94801,94809,109815 |

## Hero: Mountain Thane

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Lightning Strikes | 434969 | 1 | PASSIVE | 1,23 | — | — |
| Crashing Thunder | 436707 | 1 | PASSIVE | 2,21 | — | 94803 |
| Ground Current | 436148 | 1 | PASSIVE | 2,22 | — | 94803 |
| Strength of the Mountain | 437068 | 1 | PASSIVE | 2,23 | — | 94803 |
| Storm Surge | 275336 | 1 | PASSIVE | 2,24 | — | 94803 |
| Thunder Blast | 435607 | 1 | PASSIVE | 3,21 | — | 94816 |
| Storm Bolts / Storm Shield | 436162 / 438597 | 1/1 | CHOICE | 3,22 | — | 94800 |
| Keep Your Feet on the Ground / Steadfast as the Peaks | 438590 / 434970 | 1/1 | CHOICE | 3,23 | — | 94808 |
| Conductivity | 1270723 | 1 | PASSIVE | 3,24 | — | 109811 |
| Flashing Skies / Snap Induction | 437079 / 456270 | 1/1 | CHOICE | 4,21 | — | 94785 |
| Gathering Clouds / Thorim's Might | 436201 / 436152 | 1/1 | CHOICE | 4,22 | — | 94817 |
| Burst of Power | 437118 | 1 | PASSIVE | 4,23 | — | 94798 |
| Capacitance | 1270724 | 1 | PASSIVE | 4,24 | — | 109810 |
| Avatar of the Storm | 437134 | 1 | PASSIVE | 5,23 | — | 94792,94797,94807,109809 |
