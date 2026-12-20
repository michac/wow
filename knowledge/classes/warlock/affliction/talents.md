---
title: Warlock Affliction — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Warlock Affliction — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Fel Domination | 333889 | 1 | ACTIVE | 2,2 | — | — |
| Soul Leech | 1311653 | 1 | PASSIVE | 2,4 | — | — |
| Burning Rush | 111400 | 1 | ACTIVE | 2,6 | — | — |
| Fel Pact | 386113 | 1 | PASSIVE | 3,2 | — | 71931 |
| Demon Skin | 219272 | 2 | PASSIVE | 3,3 | — | 71931,71933 |
| Fel Armor | 386124 | 2 | PASSIVE | 3,5 | — | 71933,71949 |
| Fiendish Stride | 386110 | 1 | PASSIVE | 3,6 | — | 71949 |
| Demonic Embrace | 288843 | 1 | PASSIVE | 4,2 | — | 71932,71952 |
| Nightmare / Horrify | 386648 / 56244 | 1/1 | CHOICE | 4,4 | — | 71950,71952 |
| Demonic Fortitude | 386617 | 1 | PASSIVE | 4,6 | — | 71948,71950 |
| Banish | 710 | 1 | ACTIVE | 5,1 | — | 71930 |
| Curse of Exhaustion | 334275 | 1 | ACTIVE | 5,3 | — | 71916,71930 |
| Curse of Tongues | 1714 | 1 | ACTIVE | 5,5 | — | 71916,71922 |
| Infernal Beneficiary | 1265810 | 1 | PASSIVE | 5,6 | — | 71922 |
| Mortal Coil | 6789 | 1 | ACTIVE | 5,7 | — | 71922 |
| Pact of the Annihilan | 1270693 | 1 | PASSIVE | 6,2 | 8 | 71944,109847 |
| Demonic Circle | 268358 | 1 | ACTIVE | 6,4 | 8 | 109846,109847 |
| Pact of the Satyr | 1270691 | 1 | PASSIVE | 6,6 | 8 | 71942,109844,109846 |
| Improved Mortal Coil | 1265816 | 1 | PASSIVE | 6,7 | 8 | 71942 |
| Dark Pact | 108416 | 1 | ACTIVE | 7,1 | 8 | 110071 |
| Foul Mouth | 1265813 | 1 | PASSIVE | 7,2 | 8 | 110071 |
| Empowered Healthstone | 1271699 | 1 | PASSIVE | 7,3 | 8 | 100941,110071 |
| Abyss Walker | 389609 | 1 | PASSIVE | 7,4 | 8 | 100941 |
| Fortified Soul | 1271694 | 1 | PASSIVE | 7,5 | 8 | 100941,110072 |
| Teachings of the Black Harvest | 385881 | 1 | PASSIVE | 7,6 | 8 | 110072 |
| Gorefiend's Avarice | 1270701 | 1 | PASSIVE | 7,7 | 8 | 109845,110072 |
| Ichor of Devils / Frequent Donor | 386664 / 386686 | 1/1 | CHOICE | 8,1 | 8 | 71936 |
| Pact of the Eredar | 1270695 | 1 | PASSIVE | 8,3 | 8 | 71954,109840,110075 |
| Pact of the Nathrezim | 1270690 | 1 | PASSIVE | 8,5 | 8 | 71954,110074 |
| Demonic Resilience | 389590 | 1 | PASSIVE | 8,6 | 8 | 71923,71938,110074 |
| Empowered Drain Life | 1271689 | 1 | PASSIVE | 8,7 | 8 | 71923 |
| Strength of Will / Dark Accord | 317138 / 386659 | 1/1 | CHOICE | 9,2 | 23 | 71937,109843 |
| Demonic Gateway | 111771 | 1 | ACTIVE | 9,4 | 23 | 109843,110073 |
| Howl of Terror / Shadowfury | 5484 / 30283 | 1/1 | CHOICE | 9,6 | 23 | 71917,110073,110076 |
| Swift Artifice | 452902 | 1 | PASSIVE | 10,1 | 23 | 71956 |
| Soul Link | 108415 | 2 | PASSIVE | 10,3 | 23 | 71955,71956 |
| Frequent Traveler | 1265801 | 1 | PASSIVE | 10,4 | 23 | 71955 |
| Fel Synergy | 389367 | 2 | PASSIVE | 10,5 | 23 | 71947,71955 |
| Oppressive Darkness | 1270255 | 1 | PASSIVE | 10,7 | 23 | 71947 |
| Pact of Gluttony | 386689 | 1 | PASSIVE | 11,2 | 23 | 71918,109842 |
| Soulburn | 385899 | 1 | ACTIVE | 11,4 | 23 | 71924,109841,109842 |
| Blight of Weakness / Blight of Tongues | 1271748 / 1271802 | 1/1 | CHOICE | 11,6 | 23 | 71924,71941 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Agony | 980 | 1 | ACTIVE | 2,18 | — | — |
| Unstable Affliction | 1259790 | 1 | ACTIVE | 3,17 | — | 72049 |
| Seed of Corruption | 27243 | 1 | ACTIVE | 3,19 | — | 72049 |
| Nightfall | 108558 | 1 | PASSIVE | 4,16 | — | 109862 |
| Haunt | 48181 | 1 | ACTIVE | 4,18 | — | 72050,109862 |
| Shared Agony | 1259825 | 1 | PASSIVE | 4,20 | — | 72050 |
| Improved Shadow Bolt / Drain Soul | 453080 / 388667 | 1/1 | CHOICE | 5,16 | — | 72047 |
| Improved Haunt | 458034 | 1 | PASSIVE | 5,18 | — | 72032 |
| Absolute Corruption / Siphon Life | 196103 / 452999 | 1/1 | CHOICE | 5,20 | — | 109861 |
| Cunning Cruelty | 453172 | 1 | PASSIVE | 6,15 | 8 | 72045 |
| Withering Bolt | 386976 | 2 | PASSIVE | 6,17 | 8 | 72045,102031 |
| Creeping Death | 264000 | 2 | PASSIVE | 6,19 | 8 | 72051,102031 |
| Dark Harvest | 1257052 | 1 | ACTIVE | 6,21 | 8 | 72051 |
| Practiced Pestilence | 1259811 | 1 | PASSIVE | 7,16 | 8 | 72054,72055 |
| Summon Darkglare | 205180 | 1 | ACTIVE | 7,18 | 8 | 72055,72058 |
| Summoner's Embrace / Grimoire of Sacrifice | 453105 / 108503 | 1/1 | CHOICE | 7,20 | 8 | 72058,109860 |
| Cull the Weak | 1259886 | 1 | PASSIVE | 7,21 | 8 | 109860 |
| Malediction | 453087 | 1 | PASSIVE | 8,15 | 8 | 110269 |
| Sudden Onset | 1260209 | 1 | PASSIVE | 8,16 | 8 | 110269 |
| Eye Contract | 1279521 | 1 | PASSIVE | 8,17 | 8 | 72034 |
| Malefic Grasp | 1261149 | 1 | PASSIVE | 8,18 | 8 | 72034 |
| Nether Plating | 1280733 | 1 | PASSIVE | 8,19 | 8 | 72034 |
| Sacrolash's Dark Strike | 386986 | 1 | PASSIVE | 8,20 | 8 | 72037 |
| Contagion | 453096 | 1 | PASSIVE | 8,21 | 8 | 72037,109859 |
| Shard Instability | 1260264 | 1 | PASSIVE | 9,15 | 20 | 72046,109849 |
| Niskaran Methods | 1279510 | 1 | PASSIVE | 9,17 | 20 | 109849,109858,110270 |
| Potent Soul Shards | 1259815 | 1 | PASSIVE | 9,19 | 20 | 71987,109850,109858 |
| Impetuous Wrath | 1312998 | 1 | PASSIVE | 9,21 | 20 | 72041,109850 |
| Xavius' Gambit | 416615 | 2 | PASSIVE | 10,16 | 20 | 109857,109863 |
| Ravenous Afflictions | 459440 | 1 | PASSIVE | 10,18 | 20 | 109863,109864 |
| Seeds of Destruction | 1259838 | 2 | PASSIVE | 10,20 | 20 | 109851,109864 |
| Fatal Echoes | 1260229 | 1 | PASSIVE | 11,15 | 20 | 109865 |
| Cascading Calamity | 1261124 | 1 | PASSIVE | 11,17 | 20 | 109865 |
| Death's Embrace | 234876 | 1 | PASSIVE | 11,18 | 20 | 102247 |
| Hedonic Gorging | 1311969 | 1 | PASSIVE | 11,19 | 20 | 109866 |
| Sow the Seeds | 196226 | 1 | PASSIVE | 11,21 | 20 | 109866 |
| Shadow of Nathreza | 1261984 | 1 | ACTIVE | 12,18 | 20 | — |

## Hero: Soul Harvester

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Demonic Soul | 449614 | 1 | PASSIVE | 2,10 | — | — |
| Necrolyte Teachings | 449620 | 1 | PASSIVE | 3,9 | — | 94851 |
| Soul Anathema | 449624 | 1 | PASSIVE | 3,10 | — | 94851 |
| Demoniac's Fervor | 449629 | 1 | PASSIVE | 3,11 | — | 94851 |
| Manifested Avarice | 1268884 | 1 | PASSIVE | 3,12 | — | 94851 |
| Gorebound Fortitude / Friends In Dark Places | 449701 / 449703 | 1/1 | CHOICE | 4,9 | — | 94825 |
| Shared Fate / Feast of Souls | 449704 / 449706 | 1/1 | CHOICE | 4,10 | — | 94847 |
| Eternal Servitude / Gorefiend's Resolve | 449707 / 389623 | 1/1 | CHOICE | 4,11 | — | 94832 |
| Shared Vessel | 1268889 | 1 | PASSIVE | 4,12 | — | 109839 |
| Wicked Reaping | 449631 | 1 | PASSIVE | 5,9 | — | 94850 |
| Quietus | 449634 | 1 | PASSIVE | 5,10 | — | 94823 |
| Sataiel's Volition | 449637 | 1 | PASSIVE | 5,11 | — | 94824 |
| Eternal Hunger | 1268903 | 1 | PASSIVE | 5,12 | — | 109838 |
| Shadow of Death | 449638 | 1 | PASSIVE | 6,10 | — | 94821,94838,94846,109837 |

## Hero: Hellcaller

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Wither | 445468 | 1 | ACTIVE | 1,23 | — | — |
| Xalan's Ferocity | 440044 | 1 | PASSIVE | 2,22 | — | 94840 |
| Blackened Soul | 440043 | 1 | PASSIVE | 2,23 | — | 94840 |
| Xalan's Cruelty | 440040 | 1 | PASSIVE | 2,24 | — | 94840 |
| Through the Felvine | 1266799 | 1 | PASSIVE | 2,25 | — | 94840 |
| Curse of the Satyr / Aura of Enfeeblement | 440057 / 440059 | 1/1 | CHOICE | 3,22 | — | 94853 |
| Hatefury Rituals / Bleakheart Tactics | 440048 / 440051 | 1/1 | CHOICE | 3,23 | — | 94837 |
| Zevrim's Resilience / Illhoof's Design | 440065 / 440070 | 1/1 | CHOICE | 3,24 | — | 94845 |
| Devil Fruit | 1266805 | 1 | PASSIVE | 3,25 | — | 109836 |
| Mark of Xavius | 440046 | 1 | PASSIVE | 4,22 | — | 94822 |
| Seeds of Their Demise | 440055 | 1 | PASSIVE | 4,23 | — | 94854 |
| Mark of Peroth'arn | 440045 | 1 | PASSIVE | 4,24 | — | 94835 |
| Alzzin's Iniquity | 1266803 | 1 | PASSIVE | 4,25 | — | 109835 |
| Malevolence | 442726 | 1 | ACTIVE | 5,23 | — | 94829,94834,94844,109834 |
