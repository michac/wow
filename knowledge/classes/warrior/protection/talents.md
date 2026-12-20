---
title: Warrior Protection — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Warrior Protection — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Battle Stance | 386164 | 1 | ACTIVE | 2,2 | — | — |
| Defensive Stance | 386208 | 1 | ACTIVE | 2,6 | — | — |
| Fast Footwork | 382260 | 1 | PASSIVE | 3,1 | — | 90261 |
| War Machine | 262231 | 1 | PASSIVE | 3,3 | — | 90261 |
| Thunder Clap | 6343 | 1 | ACTIVE | 3,5 | — | 90330 |
| Leeching Strikes | 382258 | 1 | PASSIVE | 3,7 | — | 90330 |
| Impending Victory | 202168 | 1 | ACTIVE | 4,2 | — | 90328,90344 |
| Heroic Leap | 6544 | 1 | ACTIVE | 4,4 | — | 90328,90343 |
| Crackling Thunder | 203201 | 1 | PASSIVE | 4,5 | — | 90343 |
| Storm Bolt | 107570 | 1 | ACTIVE | 4,6 | — | 90343,90371 |
| Blood and Thunder | 384277 | 1 | PASSIVE | 5,1 | — | 90326,90344 |
| Second Wind | 29838 | 1 | PASSIVE | 5,2 | — | 90326 |
| Frothing Berserker | 392792 | 1 | PASSIVE | 5,3 | — | 90326,90328,90346 |
| Bounding Stride | 202163 | 1 | PASSIVE | 5,4 | — | 90346 |
| Pain and Gain | 382549 | 1 | PASSIVE | 5,5 | — | 90337,90346 |
| Intervene | 3411 | 1 | ACTIVE | 5,7 | — | 90337,90371 |
| Shockwave | 46968 | 1 | ACTIVE | 6,2 | 8 | 90352,110653 |
| Overwhelming Rage | 382767 | 1 | PASSIVE | 6,3 | 8 | 90352 |
| Rallying Cry | 97462 | 1 | ACTIVE | 6,4 | 8 | 90352,90353 |
| Field Dressing | 1271926 | 1 | PASSIVE | 6,5 | 8 | 90353 |
| Spell Reflection | 23920 | 1 | ACTIVE | 6,6 | 8 | 90329,90353 |
| Wrecking Throw / Shattering Throw | 384110 / 64382 | 1/1 | CHOICE | 7,1 | 8 | 90375,110653 |
| Rumbling Earth | 275339 | 1 | PASSIVE | 7,2 | 8 | 90375 |
| Berserker Shout / Fearless | 384100 / 1271925 | 1/1 | CHOICE | 7,3 | 8 | 90331,90375 |
| Intimidating Shout / Piercing Howl | 5246 / 12323 | 1/1 | CHOICE | 7,5 | 8 | 90331,90385 |
| Honed Reflexes | 391271 | 1 | PASSIVE | 7,7 | 8 | 90329,90385 |
| Armored to the Teeth | 384124 | 2 | PASSIVE | 8,2 | 8 | 90348,90351 |
| Double Time | 103827 | 1 | PASSIVE | 8,4 | 8 | 90348,108705 |
| Reinforced Plates | 382939 | 2 | PASSIVE | 8,6 | 8 | 95956,108705 |
| Barbaric Training | 383082 | 1 | PASSIVE | 9,1 | 23 | 90366 |
| Javelineer | 1271948 | 1 | PASSIVE | 9,3 | 23 | 90366,90382 |
| Resonant Voice | 1243660 | 1 | PASSIVE | 9,5 | 23 | 90368,90382 |
| Crushing Force | 382764 | 1 | PASSIVE | 9,7 | 23 | 90368 |
| Cruel Strikes | 392777 | 2 | PASSIVE | 10,2 | 23 | 90347,110118 |
| One-Handed Weapon Specialization | 382895 | 2 | PASSIVE | 10,4 | 23 | 108685,110118 |
| Wild Strikes | 382946 | 2 | PASSIVE | 10,6 | 23 | 108685,108686 |
| Anger Management | 152278 | 1 | PASSIVE | 11,1 | 23 | 90381 |
| Champion's Spear | 376079 | 1 | ACTIVE | 11,3 | 23 | 90324,90381 |
| Stance Mastery | 1280961 | 1 | PASSIVE | 11,5 | 23 | 90324,90360 |
| Battlefield Commander | 424742 | 1 | PASSIVE | 11,7 | 23 | 90360 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Ignore Pain | 190456 | 1 | ACTIVE | 2,18 | — | — |
| Demoralizing Shout | 1160 | 1 | ACTIVE | 3,17 | — | 90295 |
| Revenge | 6572 | 1 | ACTIVE | 3,19 | — | 90295 |
| Brace For Impact | 386030 | 1 | PASSIVE | 4,16 | — | 90305 |
| Armor Specialization | 1234769 | 1 | PASSIVE | 4,17 | — | 90305 |
| Fight Through the Flames | 452494 | 1 | PASSIVE | 4,18 | — | 90298 |
| Devastator | 236279 | 1 | PASSIVE | 4,20 | — | 90298 |
| Disrupting Shout | 386071 | 1 | ACTIVE | 5,17 | — | 90304 |
| Strategist | 384041 | 1 | PASSIVE | 5,18 | — | 90299,90306 |
| Devastating Focus | 1264330 | 1 | PASSIVE | 5,19 | — | 90297 |
| Brutal Vitality | 384036 | 1 | PASSIVE | 6,16 | 8 | 90304 |
| Instigate | 394311 | 1 | PASSIVE | 6,17 | 8 | 90303 |
| Shield Wall | 871 | 1 | ACTIVE | 6,18 | 8 | 90303 |
| Bloodsurge | 384361 | 1 | PASSIVE | 6,19 | 8 | 90303 |
| Best Served Cold | 202560 | 1 | PASSIVE | 6,20 | 8 | 90297 |
| Spellbreaker / Hunker Down | 1235023 / 1235022 | 1/1 | CHOICE | 7,15 | 8 | 90451 |
| Thunderlord | 385840 | 1 | PASSIVE | 7,16 | 8 | 90451 |
| Defender's Aegis / Impenetrable Wall | 397103 / 384072 | 1/1 | CHOICE | 7,17 | 8 | 90302 |
| Last Stand | 1243659 | 1 | PASSIVE | 7,18 | 8 | 90302 |
| Bloodborne / Sudden Death | 385704 / 29725 | 1/1 | CHOICE | 7,19 | 8 | 90302 |
| Punish | 275334 | 1 | PASSIVE | 7,20 | 8 | 90309 |
| Tough as Nails | 385888 | 1 | PASSIVE | 8,15 | 8 | 90308 |
| Fueled by Violence | 383103 | 1 | PASSIVE | 8,16 | 8 | 90308,90318 |
| Enduring Defenses | 386027 | 2 | PASSIVE | 8,18 | 8 | 90264,90318 |
| Unyielding Stance | 1235047 | 1 | PASSIVE | 8,20 | 8 | 90264,90448 |
| Deep Wounds | 1261060 | 1 | PASSIVE | 8,21 | 8 | 90448 |
| Heavy Repercussions / Into the Fray | 203177 / 202603 | 1/1 | CHOICE | 9,16 | 20 | 90319 |
| Focused Vigor | 384067 | 1 | PASSIVE | 9,17 | 20 | 90311 |
| Shield Specialization | 386011 | 1 | PASSIVE | 9,18 | 20 | 90311 |
| Enduring Alacrity | 384063 | 1 | PASSIVE | 9,19 | 20 | 90311 |
| Avatar | 107574 | 1 | ACTIVE | 9,20 | 20 | 90449 |
| Massacre | 281001 | 1 | PASSIVE | 10,15 | 20 | 90312 |
| Booming Voice | 202743 | 1 | PASSIVE | 10,17 | 20 | 90312,90315,90315 |
| Indomitable | 202095 | 1 | PASSIVE | 10,18 | 20 | 90315 |
| Violent Outburst | 386477 | 1 | PASSIVE | 10,19 | 20 | 90315,90433 |
| Heavy Handed | 1235088 | 1 | PASSIVE | 10,21 | 20 | 90433 |
| Shield Charge | 385952 | 1 | ACTIVE | 11,16 | 20 | 90312 |
| Battle-Scarred Veteran | 386394 | 1 | PASSIVE | 11,18 | 20 | 90265,90314,90434 |
| Whirling Blade / Ravager | 1235113 / 228920 | 1/1 | CHOICE | 11,20 | 20 | 90433 |
| Phalanx | 1269311 | 1 | ACTIVE | 12,18 | 20 | — |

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
