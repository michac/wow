---
title: Rogue Subtlety — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Rogue Subtlety — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Shiv | 5938 | 1 | ACTIVE | 2,2 | — | — |
| Blind | 2094 | 1 | ACTIVE | 2,4 | — | — |
| Cloak of Shadows | 31224 | 1 | ACTIVE | 2,6 | — | — |
| Toxic Stiletto | 1267182 | 1 | PASSIVE | 3,1 | — | 90740 |
| Fleet Footed | 378813 | 1 | PASSIVE | 3,3 | — | 90684,90740 |
| Gouge / Airborne Irritant | 1776 / 200733 | 1/1 | CHOICE | 3,4 | — | 90684 |
| Thrill Seeking | 394931 | 1 | PASSIVE | 3,5 | — | 90684,90697 |
| Shadowrunner | 378807 | 1 | PASSIVE | 3,7 | — | 90697 |
| Master Poisoner | 378436 | 1 | PASSIVE | 4,2 | — | 90764,110325 |
| Elusiveness / Cheat Death | 79008 / 31230 | 1/1 | CHOICE | 4,4 | — | 90695,90741,90764 |
| Tricks of the Trade / Blackjack | 57934 / 379005 | 1/1 | CHOICE | 4,6 | — | 90695,110324 |
| Improved Wound Poison | 319066 | 1 | PASSIVE | 5,1 | — | 90636 |
| Nimble Fingers | 378427 | 1 | PASSIVE | 5,3 | — | 90636 |
| Deadened Nerves | 231719 | 1 | PASSIVE | 5,4 | — | 90742 |
| Quick Fingers | 1267210 | 1 | PASSIVE | 5,5 | — | 90686 |
| Improved Sprint | 231691 | 1 | PASSIVE | 5,7 | — | 90686 |
| Superior Mixture | 423701 | 1 | PASSIVE | 6,1 | 8 | 90637 |
| Evasion | 5277 | 1 | ACTIVE | 6,2 | 8 | 90637,90745 |
| Iron Stomach | 193546 | 1 | PASSIVE | 6,3 | 8 | 90745 |
| Virulent Poisons | 381543 | 1 | PASSIVE | 6,4 | 8 | 90745,90746,110323 |
| Stillshroud | 423662 | 1 | PASSIVE | 6,5 | 8 | 90746 |
| Graceful Guile | 423647 | 1 | PASSIVE | 6,6 | 8 | 90687,90746 |
| Featherfoot | 423683 | 1 | PASSIVE | 6,7 | 8 | 90687 |
| Numbing Poison / Atrophic Poison | 5761 / 381637 | 1/1 | CHOICE | 7,2 | 8 | 90762,94567 |
| Deadly Precision | 381542 | 1 | PASSIVE | 7,3 | 8 | 90744,90747,90762 |
| Sanguine Vial | 1293135 | 1 | PASSIVE | 7,4 | 8 | 90747 |
| Deep Cuts | 1267216 | 1 | PASSIVE | 7,5 | 8 | 90747,90754,94563 |
| Unbreakable Stride | 400804 | 1 | PASSIVE | 7,6 | 8 | 90754,101714 |
| Danger Sense | 1267220 | 1 | PASSIVE | 8,2 | 8 | 90743,90763 |
| Swift Slasher | 381988 | 1 | PASSIVE | 8,4 | 8 | 90743,94562,110576 |
| Improved Ambush / Tight Spender | 381620 / 381621 | 1/1 | CHOICE | 8,6 | 8 | 94561,94562 |
| Leeching Poison | 280716 | 1 | PASSIVE | 9,2 | 23 | 90760 |
| Lethality | 382238 | 2 | PASSIVE | 9,3 | 23 | 90752,90760 |
| Recuperator | 378996 | 1 | PASSIVE | 9,4 | 23 | 90752 |
| Alacrity | 193539 | 2 | PASSIVE | 9,5 | 23 | 90692,90752 |
| Soothing Darkness | 393970 | 1 | PASSIVE | 9,6 | 23 | 90692 |
| Vigor | 14983 | 2 | PASSIVE | 10,2 | 23 | 90758 |
| Supercharger | 470347 | 2 | PASSIVE | 10,4 | 23 | 90640 |
| Subterfuge | 108208 | 2 | PASSIVE | 10,6 | 23 | 90691 |
| Thistle Tea / Thistle Tea | 381623 / 1298826 | 1/1 | CHOICE | 11,2 | 23 | 90759 |
| Cold Blooded Killer | 382245 | 1 | PASSIVE | 11,3 | 23 | 90749 |
| Echoing Reprimand / Forced Induction | 470669 / 470668 | 1/1 | CHOICE | 11,4 | 23 | 90639 |
| Deeper Stratagem | 193531 | 1 | PASSIVE | 11,5 | 23 | 90751 |
| Without a Trace | 382513 | 1 | PASSIVE | 11,6 | 23 | 90688 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Find Weakness | 91023 | 1 | PASSIVE | 2,18 | — | — |
| Improved Backstab | 319949 | 1 | PASSIVE | 3,17 | — | 90690 |
| Shadow Blades | 121471 | 1 | ACTIVE | 3,18 | — | 90690 |
| Improved Shuriken Storm | 319951 | 1 | PASSIVE | 3,19 | — | 90690 |
| Premeditation | 343160 | 1 | PASSIVE | 4,16 | — | 90739 |
| Quick Decisions / Ephemeral Bond | 382503 / 426563 | 1/1 | CHOICE | 4,18 | — | 90726 |
| Silent Storm | 385722 | 1 | PASSIVE | 4,20 | — | 90710 |
| Shrouded in Darkness | 382507 | 1 | PASSIVE | 5,15 | — | 90700 |
| Shot in the Dark / Exhilarating Execution | 257505 / 428486 | 1/1 | CHOICE | 5,17 | — | 90700,90728 |
| Cloaked in Shadows / Fade to Nothing | 382515 / 382514 | 1/1 | CHOICE | 5,19 | — | 90728,94582 |
| Night Terrors / Terrifying Pace | 277953 / 428387 | 1/1 | CHOICE | 5,21 | — | 94582 |
| Master of Shadows | 196976 | 1 | PASSIVE | 6,16 | 8 | 90698,90701 |
| Gloomblade | 200758 | 1 | ACTIVE | 6,17 | 8 | 90701 |
| Shadow Focus | 108209 | 1 | PASSIVE | 6,18 | 8 | 90701,90733 |
| Improved Secret Technique | 1279444 | 1 | PASSIVE | 6,19 | 8 | 90733 |
| Relentless Strikes | 58423 | 1 | PASSIVE | 6,20 | 8 | 90714,90733 |
| Weaponmaster | 193537 | 1 | PASSIVE | 7,15 | 8 | 90727 |
| Planned Execution / Warning Signs | 382508 / 426555 | 1/1 | CHOICE | 7,16 | 8 | 90727 |
| Double Dance | 394930 | 1 | PASSIVE | 7,17 | 8 | 90699,90727,90734 |
| Shadowed Finishers | 382511 | 1 | PASSIVE | 7,19 | 8 | 90709,90715,90734 |
| Secret Stratagem | 394320 | 1 | PASSIVE | 7,20 | 8 | 90709 |
| Shuriken Tornado | 1264764 | 1 | PASSIVE | 7,21 | 8 | 90709 |
| Umbral Edge | 1281468 | 1 | PASSIVE | 8,15 | 8 | 90703,90737 |
| Deepening Shadows | 185314 | 1 | PASSIVE | 8,17 | 8 | 90703,101715 |
| Goremaw's Bite | 426591 | 1 | ACTIVE | 8,18 | 8 | 90723,101715 |
| Veiltouched | 382017 | 1 | PASSIVE | 8,19 | 8 | 90722,90723 |
| Replicating Shadows | 382506 | 1 | PASSIVE | 8,21 | 8 | 90717,90722 |
| Improved Find Weakness | 382512 | 1 | PASSIVE | 9,16 | 20 | 90735,90738 |
| Perforated Veins | 382518 | 1 | PASSIVE | 9,17 | 20 | 90724,90735 |
| Lingering Shadow | 382524 | 1 | PASSIVE | 9,18 | 20 | 90724 |
| Deeper Daggers | 382517 | 1 | PASSIVE | 9,19 | 20 | 90713,90724 |
| Potent Powder | 1265952 | 1 | PASSIVE | 9,20 | 20 | 90713,90716 |
| Death Perception | 469642 | 2 | PASSIVE | 10,16 | 20 | 90704,90707 |
| Dark Shadow | 245687 | 2 | PASSIVE | 10,18 | 20 | 90707,90721,90731 |
| Finality | 382525 | 2 | PASSIVE | 10,20 | 20 | 90718,90721 |
| The Rotten | 382015 | 1 | PASSIVE | 11,16 | 20 | 90706 |
| Shadowcraft | 426594 | 1 | PASSIVE | 11,17 | 20 | 90706,90732 |
| Danse Macabre | 382528 | 1 | PASSIVE | 11,18 | 20 | 90732 |
| The First Dance | 382505 | 1 | PASSIVE | 11,19 | 20 | 90720,90732 |
| Dark Brew | 382504 | 1 | PASSIVE | 11,20 | 20 | 90720 |
| Ancient Arts | 1268932 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: Trickster

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Unseen Blade | 441146 | 1 | PASSIVE | 7,11 | — | — |
| Surprising Strikes | 441273 | 1 | PASSIVE | 8,9 | — | 95140 |
| Smoke / Mirrors | 441247 / 441250 | 1/1 | CHOICE | 8,10 | — | 95140 |
| Flawless Form | 441321 | 1 | PASSIVE | 8,11 | — | 95140 |
| Hoodwink | 1276626 | 1 | PASSIVE | 8,12 | — | 95140 |
| So Tricky / Don't Be Suspicious | 441403 / 441415 | 1/1 | CHOICE | 9,9 | — | 95121 |
| Devious Distractions | 441263 | 1 | PASSIVE | 9,10 | — | 95141 |
| Thousand Cuts / Flickerstrike | 441346 / 441359 | 1/1 | CHOICE | 9,11 | — | 95111 |
| Flashing Steel | 1276630 | 1 | PASSIVE | 9,12 | — | 109765 |
| Disorienting Strikes | 441274 | 1 | PASSIVE | 10,9 | — | 95134 |
| Cloud Cover / No Scruples | 441429 / 441398 | 1/1 | CHOICE | 10,10 | — | 95133 |
| Nimble Flurry | 441367 | 1 | PASSIVE | 10,11 | — | 95137 |
| Clever Combatant | 1276679 | 1 | PASSIVE | 10,12 | — | 109764 |
| Coup de Grace | 441423 | 1 | PASSIVE | 11,11 | — | 95116,95118,95128,109763 |

## Hero: Deathstalker

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Deathstalker's Mark | 457052 | 1 | PASSIVE | 2,11 | — | — |
| Clear the Witnesses | 1248793 | 1 | PASSIVE | 3,9 | — | 95136 |
| Hunt Them Down | 457054 | 1 | PASSIVE | 3,10 | — | 95136 |
| Singular Focus | 457055 | 1 | PASSIVE | 3,11 | — | 95136 |
| Precise Killer | 1272989 | 1 | PASSIVE | 3,12 | — | 95136 |
| Unshakeable Drive | 1248774 | 1 | PASSIVE | 4,9 | — | 95110 |
| Corrupt the Blood | 1248785 | 1 | PASSIVE | 4,10 | — | 95132 |
| Lingering Darkness / Symbolic Victory | 457056 / 457062 | 1/1 | CHOICE | 4,11 | — | 95117 |
| Quietus Celeris | 1273017 | 1 | PASSIVE | 4,12 | — | 109762 |
| Ethereal Cloak / Bait and Switch | 457022 / 457034 | 1/1 | CHOICE | 5,9 | — | 95135 |
| Momentum of Despair / Follow the Blood | 457067 / 457068 | 1/1 | CHOICE | 5,10 | — | 95108 |
| Shadewalker / Shroud of Night | 457057 / 457063 | 1/1 | CHOICE | 5,11 | — | 95109 |
| Mass Casualty | 1273035 | 1 | PASSIVE | 5,12 | — | 109761 |
| Darkest Night | 457058 | 1 | PASSIVE | 6,11 | — | 95106,95123,95131,109760 |
