---
title: Priest Shadow — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Priest Shadow — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Improved Flash Heal | 393870 | 1 | PASSIVE | 2,3 | — | — |
| Angelic Feather | 121536 | 1 | ACTIVE | 2,5 | — | — |
| Mind Blast | 8092 | 1 | ACTIVE | 2,7 | — | — |
| Holy Nova | 132157 | 1 | ACTIVE | 3,2 | — | 82717 |
| Dispel Magic | 528 | 1 | ACTIVE | 3,4 | — | 82703,82717 |
| Spiritual Guidance | 1250818 | 1 | PASSIVE | 3,6 | — | 82703,82713 |
| Psychic Scream | 8122 | 1 | ACTIVE | 3,8 | — | 82713 |
| Lightburst | 1246549 | 1 | PASSIVE | 4,1 | — | 82718 |
| Leap of Faith | 73325 | 1 | ACTIVE | 4,3 | — | 82718,109009 |
| Purify Disease | 213634 | 1 | ACTIVE | 4,4 | — | 109009 |
| Power Infusion | 10060 | 1 | ACTIVE | 4,5 | — | 82672,109009 |
| Painful Invocation | 1251030 | 1 | PASSIVE | 4,7 | — | 82672,82701 |
| Sheer Terror / Petrifying Scream | 390919 / 55676 | 1/1 | CHOICE | 4,9 | — | 82701 |
| Surge of Light | 109186 | 1 | PASSIVE | 5,2 | — | 82715,82718 |
| Body and Soul | 64129 | 1 | PASSIVE | 5,3 | — | 82715 |
| Mass Dispel | 32375 | 1 | ACTIVE | 5,4 | — | 82556,82704,82715 |
| Twins of the Sun Priestess | 373466 | 1 | PASSIVE | 5,5 | — | 82556 |
| Strength of Resolve | 1250820 | 1 | PASSIVE | 5,6 | — | 82556,109006 |
| Mind Control / Dominate Mind | 605 / 205364 | 1/1 | CHOICE | 5,8 | — | 82701,109006 |
| Psychic Voice / Void Tendrils | 196704 / 1250691 | 1/1 | CHOICE | 5,9 | — | 82695 |
| Everlasting Light | 1249233 | 1 | PASSIVE | 6,2 | 8 | 82716 |
| Move with Grace | 390620 | 1 | PASSIVE | 6,3 | 8 | 109917 |
| Mental Agility | 341167 | 1 | PASSIVE | 6,4 | 8 | 109890 |
| Twin Disciplines | 1251077 | 1 | PASSIVE | 6,5 | 8 | 82687,108731,109890 |
| Dark Enlightenment | 1250835 | 1 | PASSIVE | 6,7 | 8 | 82687,82710 |
| False Autonomy | 1250806 | 1 | PASSIVE | 6,8 | 8 | 82710 |
| Shackle Horror | 9484 | 1 | ACTIVE | 6,9 | 8 | 82708,82710 |
| Inspiration | 390676 | 1 | PASSIVE | 7,2 | 8 | 82699,82702 |
| Binding Heals | 368275 | 1 | PASSIVE | 7,4 | 8 | 82690,82699,109019 |
| Shadow Word: Death | 32379 | 1 | ACTIVE | 7,6 | 8 | 82690,109020 |
| Sanguine Teachings | 373218 | 1 | PASSIVE | 7,8 | 8 | 82693,109005,109020 |
| Desperate Prayer | 19236 | 1 | ACTIVE | 8,3 | 8 | 82678,82696 |
| Twist of Fate | 390972 | 2 | PASSIVE | 8,5 | 8 | 82678,82712 |
| Tithe Evasion | 373223 | 1 | PASSIVE | 8,6 | 8 | 82712 |
| Fade | 586 | 1 | ACTIVE | 8,7 | 8 | 82712,109021 |
| Angel's Mercy | 238100 | 1 | PASSIVE | 9,2 | 23 | 109012 |
| Protective Light | 193063 | 1 | PASSIVE | 9,4 | 23 | 82684,109012 |
| Mindpierce | 1251029 | 1 | PASSIVE | 9,6 | 23 | 82684,82711,109015 |
| Spectral Illusion | 1250378 | 1 | PASSIVE | 9,7 | 23 | 109015 |
| Improved Fade | 390670 | 2 | PASSIVE | 9,8 | 23 | 109015 |
| Light's Inspiration | 373450 | 1 | PASSIVE | 10,2 | 23 | 82680 |
| Unwavering Will | 373456 | 2 | PASSIVE | 10,3 | 23 | 82677,82680 |
| Spell Warding | 390667 | 2 | PASSIVE | 10,5 | 23 | 82677,109011 |
| Phantasm | 108942 | 1 | PASSIVE | 10,7 | 23 | 82686,109014 |
| Angelic Bulwark | 108945 | 1 | PASSIVE | 11,2 | 23 | 82679,82697 |
| Benevolence / Focused Power | 415416 / 1249230 | 1/1 | CHOICE | 11,4 | 23 | 82697,109010 |
| Phantom Reach | 459559 | 1 | PASSIVE | 11,6 | 23 | 82674,109010 |
| Translucent Image | 373446 | 1 | PASSIVE | 11,8 | 23 | 82674,82686 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Shadow Word: Madness | 335467 | 1 | ACTIVE | 2,19 | — | — |
| Psychic Link | 199484 | 1 | PASSIVE | 3,18 | — | 82665 |
| Misery / Invoked Nightmare | 238558 / 1279350 | 1/1 | CHOICE | 3,19 | — | 82665 |
| Intangibility / Mental Fortitude | 288733 / 377065 | 1/1 | CHOICE | 3,20 | — | 82665 |
| Thought Harvester | 406788 | 1 | PASSIVE | 4,18 | — | 82663 |
| Tentacle Slam | 1227280 | 1 | ACTIVE | 4,19 | — | 82666 |
| Shadowy Apparitions | 341491 | 1 | PASSIVE | 4,20 | — | 109017 |
| Tormenting Whispers | 1250492 | 1 | PASSIVE | 5,18 | — | 82653,93171 |
| Descending Darkness | 1242666 | 1 | PASSIVE | 5,19 | — | 93171 |
| Surge of Insanity | 391399 | 1 | PASSIVE | 5,20 | — | 82651 |
| Shadowy Insight | 375888 | 1 | PASSIVE | 6,17 | 8 | 82659 |
| Voidtouched | 407430 | 1 | PASSIVE | 6,18 | 8 | 82659 |
| Voidform | 228260 | 1 | ACTIVE | 6,19 | 8 | 82659,82668,82670 |
| Haunting Shadows | 1279355 | 1 | PASSIVE | 6,20 | 8 | 82668 |
| Mental Decay | 375994 | 1 | PASSIVE | 6,21 | 8 | 82668 |
| Shadowfiend | 34433 | 1 | PASSIVE | 7,16 | 8 | 82669 |
| Dark Thoughts | 1240388 | 1 | PASSIVE | 7,17 | 8 | 82669 |
| Maddening Touch | 391228 | 1 | PASSIVE | 7,18 | 8 | 82657,82669,108147 |
| Improved Voidform / Ancient Madness | 341240 / 1231346 | 1/1 | CHOICE | 7,19 | 8 | 82657 |
| Shadeburst | 73510 | 1 | PASSIVE | 7,20 | 8 | 82657,82658,108007 |
| Dark Evangelism | 391099 | 1 | PASSIVE | 7,21 | 8 | 108007 |
| Shattered Psyche | 391090 | 1 | PASSIVE | 7,22 | 8 | 108007 |
| Subservient Shadows | 1228516 | 1 | PASSIVE | 8,16 | 8 | 109018 |
| Mastermind | 391151 | 2 | PASSIVE | 8,17 | 8 | 82660,82662,109018 |
| Mind's Eye / Distorted Reality | 407470 / 409044 | 1/1 | CHOICE | 8,19 | 8 | 82656,82662 |
| Spectral Horrors | 407469 | 1 | PASSIVE | 8,20 | 8 | 82646,82656 |
| Instilled Doubt | 1242862 | 2 | PASSIVE | 8,21 | 8 | 82646,108029,108031 |
| Mindbender | 1230339 | 1 | PASSIVE | 9,16 | 20 | 82559,82645 |
| Deathspeaker / Death and Madness | 392507 / 321291 | 1/1 | CHOICE | 9,18 | 20 | 82645,82647 |
| Mind Devourer | 373202 | 1 | PASSIVE | 9,19 | 20 | 82647 |
| Auspicious Spirits | 155271 | 1 | PASSIVE | 9,20 | 20 | 82563,82647,108152 |
| Maddening Tentacles | 1279353 | 1 | PASSIVE | 9,22 | 20 | 108029,108152 |
| Inescapable Torment | 373427 | 1 | PASSIVE | 10,16 | 20 | 82648 |
| Madness Weaving | 1240394 | 2 | PASSIVE | 10,17 | 20 | 82558,82648 |
| Death's Torment | 1240364 | 1 | PASSIVE | 10,18 | 20 | 82558 |
| Screams of the Void | 375767 | 2 | PASSIVE | 10,19 | 20 | 82558,82667,108153 |
| Tormented Spirits | 391284 | 1 | PASSIVE | 10,20 | 20 | 82667 |
| Insidious Ire | 373212 | 2 | PASSIVE | 10,21 | 20 | 82654,82667 |
| Crushing Void | 1279354 | 1 | PASSIVE | 10,22 | 20 | 82654 |
| Idol of Y'Shaarj | 373310 | 1 | PASSIVE | 11,16 | 20 | 82644,82671 |
| Idol of N'Zoth | 373280 | 1 | PASSIVE | 11,18 | 20 | 82649,82671,108006 |
| Idol of Yogg-Saron | 373273 | 1 | PASSIVE | 11,20 | 20 | 82560,82649,93170 |
| Idol of C'Thun | 377349 | 1 | PASSIVE | 11,22 | 20 | 82560,82655 |
| Void Apparitions | 1264096 | 1 | ACTIVE | 12,19 | 20 | — |

## Hero: Voidweaver

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Void Torrent | 263165 | 1 | ACTIVE | 7,12 | — | — |
| Entropic Rift | 447444 | 1 | PASSIVE | 7,12 | — | — |
| No Escape / Dark Energy | 451204 / 451018 | 1/1 | CHOICE | 8,10 | — | 94684,110008 |
| Void Blast | 450405 | 1 | ACTIVE | 8,11 | — | 94684,110008 |
| Inner Quietus | 448278 | 1 | PASSIVE | 8,12 | — | 94684,110008 |
| Voidheart | 449880 | 1 | PASSIVE | 8,13 | — | 94684,110008 |
| Devour Matter | 451840 | 1 | PASSIVE | 9,10 | — | 94693 |
| Void Empowerment / Darkening Horizon | 450138 / 449912 | 1/1 | CHOICE | 9,11 | — | 94703 |
| Voidwraith | 451234 | 1 | PASSIVE | 9,12 | — | 94670 |
| Touch of the Void | 1266856 | 1 | PASSIVE | 9,13 | — | 109780 |
| Quickened Pulse | 1266845 | 1 | PASSIVE | 10,10 | — | 94668 |
| Void Infusion | 450612 | 1 | PASSIVE | 10,11 | — | 94695 |
| Void Leech / Embrace the Shadow | 451311 / 451569 | 1/1 | CHOICE | 10,12 | — | 100212 |
| Overwhelming Shadows | 1266883 | 1 | PASSIVE | 10,13 | — | 109779 |
| Collapsing Void | 448403 | 1 | PASSIVE | 11,12 | — | 94669,94692,94696,109778 |

## Hero: Archon

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Halo | 120644 | 1 | ACTIVE | 2,23 | — | — |
| Halo | 120517 | 1 | ACTIVE | 2,23 | — | — |
| Perfected Form | 453917 | 1 | PASSIVE | 3,22 | — | 94697,108724 |
| Power Surge | 453109 | 1 | PASSIVE | 3,23 | — | 94697,108724 |
| Manifested Power | 453783 | 1 | PASSIVE | 3,24 | — | 94697,108724 |
| Focused Outburst | 1272320 | 1 | PASSIVE | 3,25 | — | 94697,108724 |
| Shock Pulse / Incessant Screams | 453852 / 453918 | 1/1 | CHOICE | 4,22 | — | 94677 |
| Energy Conservation | 1272308 | 1 | PASSIVE | 4,23 | — | 94681 |
| Empowered Surges | 453799 | 1 | PASSIVE | 4,24 | — | 94699 |
| Word of Supremacy / Heightened Alteration | 453726 / 453729 | 1/1 | CHOICE | 4,25 | — | 109777 |
| Energy Compression / Sustained Potency | 449874 / 454001 | 1/1 | CHOICE | 5,22 | — | 94686 |
| Resonant Energy | 453845 | 1 | PASSIVE | 5,23 | — | 94680 |
| Energy Cycle | 453828 | 1 | PASSIVE | 5,24 | — | 94688 |
| Realized Potential / Spiritwell | 1272326 / 1247178 | 1/1 | CHOICE | 5,25 | — | 109776 |
| Divine Halo | 449806 | 1 | PASSIVE | 6,23 | — | 94676,94678,94685,109775 |
