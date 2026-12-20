---
title: Rogue Assassination — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Rogue Assassination — talents (12.1.7)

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
| Deadly Poison | 2823 | 1 | ACTIVE | 2,18 | — | — |
| Motivated Murderer | 1247993 | 1 | PASSIVE | 3,17 | — | 90783 |
| Improved Poisons | 381624 | 1 | PASSIVE | 3,18 | — | 90783 |
| Path of Blood | 423054 | 1 | PASSIVE | 3,19 | — | 90783 |
| Crimson Tempest | 1247227 | 1 | ACTIVE | 4,16 | — | 90628 |
| Canny Strikes / Internal Bleeding | 1250359 / 381627 | 1/1 | CHOICE | 4,18 | — | 90628,94536 |
| Improved Garrote | 381632 | 1 | PASSIVE | 4,20 | — | 94536 |
| Thrown Precision | 381629 | 1 | PASSIVE | 5,15 | — | 94557 |
| Seal Fate | 14190 | 1 | PASSIVE | 5,17 | — | 90634,94557 |
| Doomblade | 381673 | 1 | PASSIVE | 5,19 | — | 90625,90634 |
| Razor Wire | 1249802 | 1 | PASSIVE | 5,21 | — | 90625 |
| Bloody Mess | 381626 | 1 | PASSIVE | 6,16 | 8 | 90630,90757,94557 |
| Deathmark | 360194 | 1 | ACTIVE | 6,18 | 8 | 90757,94556 |
| Caustic Spatter | 421975 | 1 | PASSIVE | 6,20 | 8 | 90625,90780,94556 |
| Sanguine Stratagem | 457512 | 1 | PASSIVE | 7,15 | 8 | 90633 |
| Intent to Kill / Iron Wire | 381630 / 196861 | 1/1 | CHOICE | 7,16 | 8 | 90633 |
| Fatal Concoction | 392384 | 2 | PASSIVE | 7,17 | 8 | 90633,90769 |
| Finish the Job / Negotiable Contract | 1249809 / 1292996 | 1/1 | CHOICE | 7,18 | 8 | 90769 |
| Lethal Dose | 381640 | 2 | PASSIVE | 7,19 | 8 | 90769,90779 |
| Flying Daggers / Secondary Poisoning | 381631 / 1250141 | 1/1 | CHOICE | 7,20 | 8 | 90779 |
| Poison Bomb | 255544 | 1 | PASSIVE | 7,21 | 8 | 90779 |
| Amplifying Poison | 381664 | 1 | ACTIVE | 8,16 | 8 | 90772,94554,109004 |
| Venomous Wounds | 79134 | 1 | PASSIVE | 8,18 | 8 | 90624,90626,90772 |
| Systemic Failure | 381652 | 1 | PASSIVE | 8,20 | 8 | 90624,94555,109003 |
| Dashing Scoundrel | 381797 | 1 | PASSIVE | 9,16 | 20 | 90771 |
| Kingsbane | 385627 | 1 | ACTIVE | 9,17 | 20 | 90768,90771 |
| Rapid Injection | 455072 | 2 | PASSIVE | 9,18 | 20 | 90768 |
| Shrouded Suffocation | 385478 | 1 | PASSIVE | 9,19 | 20 | 90768,90777 |
| Blindside | 328085 | 1 | PASSIVE | 9,20 | 20 | 90777 |
| Zoldyck Recipe | 381798 | 2 | PASSIVE | 10,16 | 20 | 90770,90786 |
| Regicide's Reward | 1250325 | 1 | PASSIVE | 10,17 | 20 | 90770 |
| Inspiring Strike / Poisoner's Drive | 1250036 / 1250318 | 1/1 | CHOICE | 10,18 | 20 | 90766 |
| Avulsion | 1250358 | 1 | PASSIVE | 10,19 | 20 | 90766,90776 |
| Scent of Blood | 381799 | 2 | PASSIVE | 10,20 | 20 | 90622,90776 |
| Unstable Toxin | 1298812 | 1 | PASSIVE | 11,16 | 20 | 90785 |
| Dragon-Tempered Blades | 381801 | 1 | PASSIVE | 11,18 | 20 | 90767 |
| Sudden Demise | 423136 | 1 | PASSIVE | 11,20 | 20 | 90775 |
| Implacable | 1265385 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: Fatebound

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Hand of Fate | 452536 | 1 | PASSIVE | 1,23 | — | — |
| Chosen's Revelry / Tempted Fate | 1249201 / 454286 | 1/1 | CHOICE | 2,22 | — | 95125 |
| Mean Streak | 453428 | 1 | PASSIVE | 2,23 | — | 95125 |
| Inexorable March / Death's Arrival | 454432 / 454433 | 1/1 | CHOICE | 2,24 | — | 95125 |
| Sometimes Lucky | 1277030 | 1 | PASSIVE | 2,25 | — | 95125 |
| Deal Fate | 454419 | 1 | PASSIVE | 3,22 | — | 95138 |
| Fate Intertwined | 1249215 | 1 | PASSIVE | 3,23 | — | 95122 |
| Edge Case | 453457 | 1 | PASSIVE | 3,24 | — | 95130 |
| Controlled Chaos | 1276816 | 1 | PASSIVE | 3,25 | — | 109767 |
| Delivered Doom | 1249194 | 1 | PASSIVE | 4,22 | — | 95107 |
| Overflowing Purse / Destiny Defined | 1249190 / 454435 | 1/1 | CHOICE | 4,23 | — | 95139 |
| Rush to the Inevitable | 1249204 | 1 | PASSIVE | 4,24 | — | 95120 |
| Ravenholdt Mint | 1276809 | 1 | PASSIVE | 4,25 | — | 109768 |
| Lucky Coin | 1248970 | 1 | PASSIVE | 5,23 | — | 95114,95119,95129,109766 |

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
