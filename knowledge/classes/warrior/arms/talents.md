---
title: Warrior Arms — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Warrior Arms — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Battle Stance | 386164 | 1 | ACTIVE | 2,2 | — | — |
| Defensive Stance | 386208 | 1 | ACTIVE | 2,6 | — | — |
| Fast Footwork | 382260 | 1 | PASSIVE | 3,1 | — | 90327 |
| War Machine | 262231 | 1 | PASSIVE | 3,3 | — | 90327 |
| Thunder Clap | 6343 | 1 | ACTIVE | 3,5 | — | 92537 |
| Leeching Strikes | 382258 | 1 | PASSIVE | 3,7 | — | 92537 |
| Impending Victory | 202168 | 1 | ACTIVE | 4,2 | — | 90328,90344 |
| Heroic Leap | 6544 | 1 | ACTIVE | 4,4 | — | 90328,90343 |
| Crackling Thunder | 203201 | 1 | PASSIVE | 4,5 | — | 90343 |
| Storm Bolt | 107570 | 1 | ACTIVE | 4,6 | — | 90343,90371 |
| Rend | 772 | 1 | ACTIVE | 5,1 | — | 90326,90344 |
| Second Wind | 29838 | 1 | PASSIVE | 5,2 | — | 90326 |
| Frothing Berserker | 392792 | 1 | PASSIVE | 5,3 | — | 90326,90328,90346 |
| Bounding Stride | 202163 | 1 | PASSIVE | 5,4 | — | 90346 |
| Pain and Gain | 382549 | 1 | PASSIVE | 5,5 | — | 90337,90346 |
| Intervene / Interpose | 3411 / 1244088 | 1/1 | CHOICE | 5,7 | — | 90337,90371 |
| Shockwave | 46968 | 1 | ACTIVE | 6,2 | 8 | 90352,109391 |
| Overwhelming Rage | 382767 | 1 | PASSIVE | 6,3 | 8 | 90352 |
| Rallying Cry | 97462 | 1 | ACTIVE | 6,4 | 8 | 90352,90353 |
| Field Dressing | 1271926 | 1 | PASSIVE | 6,5 | 8 | 90353 |
| Spell Reflection | 23920 | 1 | ACTIVE | 6,6 | 8 | 90353,108676 |
| Wrecking Throw / Shattering Throw | 384110 / 64382 | 1/1 | CHOICE | 7,1 | 8 | 90375,109391 |
| Rumbling Earth | 275339 | 1 | PASSIVE | 7,2 | 8 | 90375 |
| Berserker Shout / Fearless | 384100 / 1271925 | 1/1 | CHOICE | 7,3 | 8 | 90331,90375 |
| Intimidating Shout / Piercing Howl | 5246 / 12323 | 1/1 | CHOICE | 7,5 | 8 | 90331,90385 |
| Honed Reflexes | 391271 | 1 | PASSIVE | 7,7 | 8 | 90385,108676 |
| Armored to the Teeth | 384124 | 2 | PASSIVE | 8,2 | 8 | 90348,90351 |
| Double Time | 103827 | 1 | PASSIVE | 8,4 | 8 | 90348,108705 |
| Reinforced Plates | 382939 | 2 | PASSIVE | 8,6 | 8 | 95956,108705 |
| Barbaric Training | 383082 | 1 | PASSIVE | 9,1 | 23 | 90366 |
| Javelineer | 1271948 | 1 | PASSIVE | 9,3 | 23 | 90366,90382 |
| Resonant Voice | 1243660 | 1 | PASSIVE | 9,5 | 23 | 90368,90382 |
| Crushing Force | 382764 | 1 | PASSIVE | 9,7 | 23 | 90368 |
| Cruel Strikes | 392777 | 2 | PASSIVE | 10,2 | 23 | 90347,110118 |
| Two-Handed Weapon Specialization | 382896 | 2 | PASSIVE | 10,4 | 23 | 108685,110118 |
| Wild Strikes | 382946 | 2 | PASSIVE | 10,6 | 23 | 108685,108686 |
| Anger Management | 152278 | 1 | PASSIVE | 11,1 | 23 | 90381 |
| Champion's Spear | 376079 | 1 | ACTIVE | 11,3 | 23 | 90322,90381 |
| Stance Mastery | 1280961 | 1 | PASSIVE | 11,5 | 23 | 90322,90360 |
| Battlefield Commander | 424742 | 1 | PASSIVE | 11,7 | 23 | 90360 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Mortal Strike | 12294 | 1 | ACTIVE | 2,18 | — | — |
| Overpower | 7384 | 1 | ACTIVE | 3,17 | — | 90270 |
| Sudden Death | 29725 | 1 | PASSIVE | 3,19 | — | 90270 |
| Fueled by Violence / Ignore Pain | 383103 / 1277297 | 1/1 | CHOICE | 4,17 | — | 90271 |
| Die by the Sword | 118038 | 1 | ACTIVE | 4,19 | — | 90274 |
| Bloodsurge | 384361 | 1 | PASSIVE | 5,16 | — | 90276 |
| Improved Overpower | 385571 | 1 | PASSIVE | 5,17 | — | 90276 |
| Improved Execute | 316405 | 1 | PASSIVE | 5,19 | — | 90269 |
| Fervor of Battle | 202316 | 1 | PASSIVE | 5,20 | — | 90269 |
| Tactician | 184783 | 1 | PASSIVE | 6,16 | 8 | 90277,90279 |
| Colossus Smash | 167105 | 1 | ACTIVE | 6,18 | 8 | 90273,90279 |
| Impale | 383430 | 1 | PASSIVE | 6,20 | 8 | 90267,90273 |
| Brute Force / Efficiency | 1261046 / 1261047 | 1/1 | CHOICE | 7,15 | 8 | 90282 |
| Overpowering Finish / Mass Execution | 400205 / 1273075 | 1/1 | CHOICE | 7,16 | 8 | 90282 |
| Strength of Arms | 400803 | 2 | PASSIVE | 7,17 | 8 | 90282,90290 |
| Just Warming Up / Broad Strokes | 1261048 / 1261049 | 1/1 | CHOICE | 7,18 | 8 | 90290 |
| Sharpened Blades | 383341 | 2 | PASSIVE | 7,19 | 8 | 90290,90292 |
| Cleave | 845 | 1 | ACTIVE | 7,20 | 8 | 90292 |
| Powerful Momentum | 1261050 | 1 | PASSIVE | 7,21 | 8 | 90292 |
| Martial Prowess | 1273062 | 1 | PASSIVE | 8,15 | 8 | 92614,109681 |
| Dreadnaught | 262150 | 1 | PASSIVE | 8,16 | 8 | 92614,109687 |
| Deep Wounds | 1261060 | 1 | PASSIVE | 8,17 | 8 | 109687 |
| Tactical Edge / Crushing Combo | 1261051 / 1261056 | 1/1 | CHOICE | 8,18 | 8 | 109686 |
| Massacre | 281001 | 1 | PASSIVE | 8,19 | 8 | 90447 |
| Collateral Damage | 334779 | 1 | PASSIVE | 8,20 | 8 | 90293,90447,92536 |
| Bloodborne | 383287 | 2 | PASSIVE | 9,16 | 20 | 90285,109680,109684 |
| Bladestorm / Ravager | 227847 / 228920 | 1/1 | CHOICE | 9,18 | 20 | 90291,109683,109684 |
| Critical Thinking | 389306 | 2 | PASSIVE | 9,20 | 20 | 90291,109682 |
| Master Tactician | 1261057 | 1 | PASSIVE | 10,15 | 20 | 90283 |
| Bloodletting | 383154 | 1 | PASSIVE | 10,17 | 20 | 90283,90441 |
| Executioner's Precision | 386634 | 1 | PASSIVE | 10,19 | 20 | 90441,90444 |
| Fatality | 383703 | 1 | PASSIVE | 10,21 | 20 | 90444 |
| Battlelord | 386630 | 1 | PASSIVE | 11,16 | 20 | 90438,92615 |
| Mortal Wounds | 1261062 | 1 | PASSIVE | 11,18 | 20 | 90438,90445 |
| Avatar | 107574 | 1 | ACTIVE | 11,20 | 20 | 90439,90445 |
| Master of Warfare | 1269314 | 1 | ACTIVE | 12,18 | 20 | — |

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

## Hero: Colossus

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Demolish | 436358 | 1 | ACTIVE | 7,11 | — | — |
| Martial Expert | 429638 | 1 | PASSIVE | 8,9 | — | 94818 |
| Colossal Might | 429634 | 1 | PASSIVE | 8,10 | — | 94818 |
| Boneshaker / Earthquaker | 429639 / 440992 | 1/1 | CHOICE | 8,11 | — | 94818 |
| Decimator | 1270704 | 1 | PASSIVE | 8,12 | — | 94818 |
| One Against Many / Arterial Bleed | 429637 / 440995 | 1/1 | CHOICE | 9,9 | — | 94812 |
| Tide of Battle | 429641 | 1 | PASSIVE | 9,10 | — | 94819 |
| No Stranger to Pain / Veteran Vitality | 429644 / 440993 | 1/1 | CHOICE | 9,11 | — | 94789 |
| Cut to the Bone | 1270709 | 1 | PASSIVE | 9,12 | — | 109814 |
| Practiced Strikes | 429647 | 1 | PASSIVE | 10,9 | — | 94799 |
| Precise Might | 431548 | 1 | PASSIVE | 10,10 | — | 94811 |
| Mountain of Muscle and Scars | 429642 | 1 | PASSIVE | 10,11 | — | 94815 |
| Celeritous Conclusion | 1270710 | 1 | PASSIVE | 10,12 | — | 109813 |
| Dominance of the Colossus | 429636 | 1 | PASSIVE | 11,11 | — | 94794,94796,94806,109812 |
