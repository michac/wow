---
title: Rogue Outlaw — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Rogue Outlaw — talents (12.1.7)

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
| Opportunity | 279876 | 1 | PASSIVE | 2,18 | — | — |
| Hit and Run / Combat Stamina | 196922 / 381877 | 1/1 | CHOICE | 3,17 | — | 90683 |
| Adrenaline Rush | 13750 | 1 | ACTIVE | 3,18 | — | 90683 |
| Retractable Hook / Blinding Powder | 256188 / 256165 | 1/1 | CHOICE | 3,19 | — | 90683 |
| Expert Duelist | 1259498 | 1 | PASSIVE | 4,17 | — | 90659,90681 |
| Combat Potency | 61329 | 1 | PASSIVE | 4,19 | — | 90659,90673 |
| Deadly Pursuit | 1259612 | 1 | PASSIVE | 5,16 | — | 90645 |
| Precision Shot | 428377 | 1 | PASSIVE | 5,17 | — | 90645 |
| Crescendo of Violence | 1259499 | 1 | PASSIVE | 5,19 | — | 90648 |
| Deft Maneuvers | 381878 | 1 | PASSIVE | 5,20 | — | 90648 |
| Devious Stratagem | 394321 | 1 | PASSIVE | 6,16 | 8 | 90643,90755 |
| Fatal Flourish | 35551 | 1 | PASSIVE | 6,18 | 8 | 90659 |
| Quick Draw | 196938 | 1 | PASSIVE | 6,20 | 8 | 90647,90661 |
| Ruthlessness | 14161 | 1 | PASSIVE | 7,15 | 8 | 90679 |
| Blade Rush | 271877 | 1 | ACTIVE | 7,16 | 8 | 90679 |
| Loaded Dice | 256170 | 1 | PASSIVE | 7,17 | 8 | 90662,90679 |
| Sleight of Hand | 381839 | 1 | PASSIVE | 7,19 | 8 | 90662,90663 |
| Improved Between the Eyes | 235484 | 1 | PASSIVE | 7,20 | 8 | 90663 |
| Thief's Versatility / Flickering Steel | 381619 / 1259492 | 1/1 | CHOICE | 7,21 | 8 | 90663 |
| Audacity | 381845 | 1 | PASSIVE | 8,14 | 8 | 90680 |
| Heavy Hitter | 381885 | 2 | PASSIVE | 8,16 | 8 | 90649,90656,90680 |
| Improved Adrenaline Rush | 395422 | 1 | PASSIVE | 8,18 | 8 | 90662 |
| Ace Up Your Sleeve | 381828 | 2 | PASSIVE | 8,20 | 8 | 90651,90671,90753 |
| Dancing Steel | 272026 | 1 | PASSIVE | 8,22 | 8 | 90671 |
| Find an Opening | 1259457 | 1 | PASSIVE | 9,15 | 20 | 90641,90678,90680 |
| Acrobatic Strikes | 455143 | 1 | PASSIVE | 9,17 | 20 | 90654,90678 |
| Heightened Rush / Menacing Rush | 1259465 / 1256630 | 1/1 | CHOICE | 9,18 | 20 | 90654 |
| Zero In | 1259485 | 1 | PASSIVE | 9,19 | 20 | 90654,90668 |
| Grand Melee | 1259469 | 1 | PASSIVE | 9,21 | 20 | 90668,90669,90671 |
| Summarily Dispatched | 381990 | 2 | PASSIVE | 10,16 | 20 | 90664,90677 |
| Dragon-Bone Dice | 1259481 | 1 | PASSIVE | 10,18 | 20 | 90655,90664,90670 |
| Fan the Hammer | 381846 | 2 | PASSIVE | 10,20 | 20 | 90667,90670 |
| Hidden Opportunity | 383281 | 1 | PASSIVE | 11,15 | 20 | 90676 |
| Killing Spree | 51690 | 1 | ACTIVE | 11,17 | 20 | 90653,90676 |
| Keep It Rolling | 381989 | 1 | ACTIVE | 11,18 | 20 | 90653 |
| Fast Action | 1259480 | 1 | PASSIVE | 11,19 | 20 | 90653,90666 |
| Preparation | 1277933 | 1 | ACTIVE | 11,21 | 20 | 90666 |
| Gravedigger | 1265861 | 1 | ACTIVE | 12,18 | 20 | — |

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
