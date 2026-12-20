---
title: Priest Discipline — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Priest Discipline — talents (12.1.7)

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
| Improved Purify | 390632 | 1 | PASSIVE | 4,4 | — | 109009 |
| Power Infusion | 10060 | 1 | ACTIVE | 4,5 | — | 82672,109009 |
| Painful Invocation | 1251030 | 1 | PASSIVE | 4,7 | — | 82672,82701 |
| Sheer Terror / Petrifying Scream | 390919 / 55676 | 1/1 | CHOICE | 4,9 | — | 82701 |
| Surge of Light | 109186 | 1 | PASSIVE | 5,2 | — | 82715,82718 |
| Body and Soul | 64129 | 1 | PASSIVE | 5,3 | — | 82715 |
| Mass Dispel | 32375 | 1 | ACTIVE | 5,4 | — | 82556,82705,82715 |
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
| Light's Inspiration | 373450 | 1 | PASSIVE | 10,2 | 23 | 82682 |
| Unwavering Will | 373456 | 2 | PASSIVE | 10,3 | 23 | 82677,82682 |
| Spell Warding | 390667 | 2 | PASSIVE | 10,5 | 23 | 82677,109011 |
| Phantasm | 108942 | 1 | PASSIVE | 10,7 | 23 | 82686,109014 |
| Angelic Bulwark | 108945 | 1 | PASSIVE | 11,2 | 23 | 82679,82697 |
| Benevolence / Focused Power | 415416 / 1249230 | 1/1 | CHOICE | 11,4 | 23 | 82697,109010 |
| Phantom Reach | 459559 | 1 | PASSIVE | 11,6 | 23 | 82674,109010 |
| Translucent Image | 373446 | 1 | PASSIVE | 11,8 | 23 | 82674,82686 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Atonement | 81749 | 1 | PASSIVE | 2,19 | — | — |
| Power Word: Radiance | 194509 | 1 | ACTIVE | 3,18 | — | 82594 |
| Pain Suppression | 33206 | 1 | ACTIVE | 3,19 | — | 82594 |
| Power of the Dark Side | 198068 | 1 | PASSIVE | 3,20 | — | 82594 |
| Light's Promise | 322115 | 1 | PASSIVE | 4,17 | — | 82593 |
| Sanctuary | 231682 | 1 | PASSIVE | 4,18 | — | 82587,82593 |
| Pain Transformation / Protector of the Frail | 372991 / 373035 | 1/1 | CHOICE | 4,19 | — | 82587 |
| Dark Indulgence | 372972 | 1 | PASSIVE | 4,20 | — | 82595 |
| Encroaching Shadows | 472568 | 1 | PASSIVE | 4,21 | — | 82595 |
| Bright Pupil / Enduring Luminescence | 390684 / 390685 | 1/1 | CHOICE | 5,16 | — | 82592 |
| Shield Discipline | 197045 | 1 | PASSIVE | 5,18 | — | 82592,92225 |
| Ultimate Penitence / Power Word: Barrier | 421453 / 62618 | 1/1 | CHOICE | 5,19 | — | 82588,82596,92225 |
| Painful Punishment | 390686 | 1 | PASSIVE | 5,20 | — | 82579,82596 |
| Revel in Darkness | 373003 | 1 | PASSIVE | 5,22 | — | 82579 |
| Holy Ray | 372969 | 1 | PASSIVE | 6,17 | 8 | 82589,82591 |
| Lenience | 238063 | 1 | PASSIVE | 6,19 | 8 | 82564,82589,82597 |
| Shadow Tap | 1235211 | 1 | PASSIVE | 6,21 | 8 | 82579,82580,82597 |
| Purge the Wicked | 1250218 | 1 | PASSIVE | 7,16 | 8 | 82590 |
| Castigation | 193134 | 1 | PASSIVE | 7,18 | 8 | 82590,82598 |
| Indemnity | 373049 | 1 | PASSIVE | 7,19 | 8 | 82598 |
| Pain and Suffering | 390689 | 2 | PASSIVE | 7,20 | 8 | 82581,82598 |
| Occultist | 1250293 | 1 | PASSIVE | 7,22 | 8 | 82581 |
| Harsh Discipline | 373180 | 2 | PASSIVE | 8,17 | 8 | 82566,82575 |
| Evangelism | 472433 | 1 | ACTIVE | 8,19 | 8 | 82575,82576,82578 |
| Abyssal Reverie | 373054 | 2 | PASSIVE | 8,21 | 8 | 82578,82582 |
| Divine Procession | 472361 | 1 | PASSIVE | 9,16 | 20 | 82600 |
| Inner Focus | 390693 | 1 | PASSIVE | 9,18 | 20 | 82577,82600 |
| Archangel / Mindbender | 197862 / 1280137 | 1/1 | CHOICE | 9,19 | 20 | 82577 |
| Shadow Mend | 1252217 | 1 | PASSIVE | 9,20 | 20 | 82577,82583 |
| Shadowfiend | 34433 | 1 | PASSIVE | 9,22 | 20 | 82583 |
| Greater Smite | 1253724 | 1 | PASSIVE | 10,16 | 20 | 82599 |
| Divine Aegis | 47515 | 1 | PASSIVE | 10,17 | 20 | 82599,82601 |
| Borrowed Time | 390691 | 2 | PASSIVE | 10,18 | 20 | 82571,82601 |
| Blaze of Light | 215768 | 2 | PASSIVE | 10,19 | 20 | 82567,82571 |
| Grim Deliverance | 1298779 | 1 | PASSIVE | 10,20 | 20 | 82567 |
| Death's Torment | 1240364 | 1 | PASSIVE | 10,21 | 20 | 82567,82570 |
| Inescapable Torment | 373427 | 1 | PASSIVE | 10,22 | 20 | 82570 |
| Eternal Barrier | 238135 | 1 | PASSIVE | 11,17 | 20 | 82569,82572,82602 |
| Weal and Woe | 390786 | 1 | PASSIVE | 11,18 | 20 | 82572 |
| Searing Light | 1280131 | 1 | PASSIVE | 11,19 | 20 | 82568,110648 |
| Expiation | 390832 | 2 | PASSIVE | 11,21 | 20 | 110277,110278,110648 |
| Master the Darkness | 1253590 | 1 | ACTIVE | 12,19 | 20 | — |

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

## Hero: Oracle

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Guiding Light | 1248423 | 1 | PASSIVE | 2,12 | — | — |
| Preventive Measures | 440662 | 1 | PASSIVE | 3,10 | — | 94683 |
| Preemptive Care | 440671 | 1 | PASSIVE | 3,11 | — | 94683 |
| Waste No Time | 440681 | 1 | PASSIVE | 3,12 | — | 94683 |
| Words of the Wise | 1272352 | 1 | PASSIVE | 3,13 | — | 94683 |
| Assured Safety | 440766 | 1 | PASSIVE | 4,10 | — | 94698 |
| Divine Feathers / Save the Day | 440670 / 440669 | 1/1 | CHOICE | 4,11 | — | 94674 |
| Foreseen Circumstances | 440738 | 1 | PASSIVE | 4,12 | — | 94679 |
| Prophet's Insight | 1272359 | 1 | PASSIVE | 4,13 | — | 109782 |
| Prophet's Will / Desperate Measures | 433905 / 458718 | 1/1 | CHOICE | 5,10 | — | 94691 |
| Prompt Prognosis | 1246799 | 1 | PASSIVE | 5,11 | — | 94675 |
| Piety | 1246802 | 1 | PASSIVE | 5,12 | — | 94689 |
| Unfolding Vision | 1272363 | 1 | PASSIVE | 5,13 | — | 109783 |
| Twinsight | 440742 | 1 | PASSIVE | 6,12 | — | 94673,94690,94700,109781 |
