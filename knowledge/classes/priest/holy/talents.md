---
title: Priest Holy — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Priest Holy — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Improved Flash Heal | 393870 | 1 | PASSIVE | 2,3 | — | — |
| Angelic Feather | 121536 | 1 | ACTIVE | 2,5 | — | — |
| Holy Fire | 14914 | 1 | ACTIVE | 2,7 | — | — |
| Holy Nova | 132157 | 1 | ACTIVE | 3,2 | — | 82717 |
| Dispel Magic | 528 | 1 | ACTIVE | 3,4 | — | 82703,82717 |
| Spiritual Guidance | 1250818 | 1 | PASSIVE | 3,6 | — | 82703,108730 |
| Psychic Scream | 8122 | 1 | ACTIVE | 3,8 | — | 108730 |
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
| Holy Word: Serenity | 2050 | 1 | ACTIVE | 2,19 | — | — |
| Holy Word: Sanctify | 34861 | 1 | ACTIVE | 3,18 | — | 82638 |
| Guardian Spirit | 47788 | 1 | ACTIVE | 3,19 | — | 82638 |
| Holy Word: Chastise | 88625 | 1 | ACTIVE | 3,20 | — | 82638 |
| Prayer of Healing | 596 | 1 | ACTIVE | 4,17 | — | 82631 |
| Restitution / Guardian Angel | 391124 / 200209 | 1/1 | CHOICE | 4,19 | — | 82637 |
| Censure | 200199 | 1 | PASSIVE | 4,20 | — | 82639 |
| Empyreal Blaze | 372616 | 1 | PASSIVE | 4,21 | — | 82639 |
| Prayerful Litany | 391209 | 1 | PASSIVE | 5,16 | — | 82632 |
| Cosmic Ripple | 238136 | 1 | PASSIVE | 5,18 | — | 82631,82632 |
| Afterlife | 196707 | 1 | PASSIVE | 5,19 | — | 82636 |
| Voice of Harmony | 390994 | 1 | PASSIVE | 5,20 | — | 82619,82636,82640 |
| Burning Vehemence | 372307 | 1 | PASSIVE | 5,22 | — | 82640 |
| Uplifting Words | 1250562 | 1 | PASSIVE | 6,17 | 8 | 82630,82632 |
| Cosmic Wave | 1248418 | 1 | PASSIVE | 6,18 | 8 | 82630 |
| Divine Hymn | 64843 | 1 | ACTIVE | 6,19 | 8 | 82620,82630,82635 |
| Enlightenment | 193155 | 1 | PASSIVE | 6,20 | 8 | 82620 |
| Light's Resurgence | 193157 | 1 | PASSIVE | 6,21 | 8 | 82607,82620 |
| Efficient Prayers | 1247131 | 1 | PASSIVE | 7,16 | 8 | 82633 |
| Healing Focus | 1247166 | 1 | PASSIVE | 7,18 | 8 | 82621,82622,103916 |
| Seraphic Crescendo / Gales of Song | 419110 / 372370 | 1/1 | CHOICE | 7,19 | 8 | 82621 |
| Divine Service | 391233 | 1 | PASSIVE | 7,20 | 8 | 82618,82621,82641 |
| Renewed Faith | 341997 | 1 | PASSIVE | 7,22 | 8 | 82641 |
| Angelic Touch | 1250565 | 1 | PASSIVE | 8,17 | 8 | 82622,82623,82634 |
| Apotheosis | 200183 | 1 | ACTIVE | 8,19 | 8 | 82613,82617,82634 |
| Prayers of the Virtuous | 390977 | 1 | PASSIVE | 8,21 | 8 | 82617,82642 |
| Dispersing Light / Trail of Light | 1215265 / 200128 | 1/1 | CHOICE | 9,16 | 20 | 82623,82627 |
| Miracle Worker | 235587 | 1 | PASSIVE | 9,18 | 20 | 82614,82627 |
| Eternal Sanctity / Divinity | 1215245 / 1215241 | 1/1 | CHOICE | 9,19 | 20 | 82614 |
| Ultimate Serenity | 1246517 | 1 | PASSIVE | 9,20 | 20 | 82614,82616 |
| Say Your Prayers | 391186 | 1 | PASSIVE | 9,22 | 20 | 82616,82642 |
| Crisis Management | 390954 | 1 | PASSIVE | 10,16 | 20 | 82604 |
| Light of the Naaru | 196985 | 2 | PASSIVE | 10,17 | 20 | 82604,82610 |
| Light in the Darkness | 471668 | 2 | PASSIVE | 10,18 | 20 | 82610 |
| Prismatic Echoes | 390967 | 2 | PASSIVE | 10,19 | 20 | 82610,82612,104097 |
| Desperate Times | 391381 | 2 | PASSIVE | 10,21 | 20 | 82612,82615 |
| Radiant Plea | 1250684 | 1 | PASSIVE | 10,22 | 20 | 82615 |
| Lightweaver | 390992 | 1 | PASSIVE | 11,17 | 20 | 82628,82629 |
| Holy Celerity | 1215275 | 1 | PASSIVE | 11,18 | 20 | 82629,103914 |
| Divine Image | 392988 | 1 | PASSIVE | 11,19 | 20 | 82611,103914 |
| Lasting Words | 471504 | 1 | PASSIVE | 11,20 | 20 | 82609,82611 |
| Epiphany | 414553 | 1 | PASSIVE | 11,21 | 20 | 82606,82609 |
| Benediction | 1262755 | 1 | ACTIVE | 12,19 | 20 | — |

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
