---
title: Evoker Augmentation — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Evoker Augmentation — talents (12.1.7)

> **Build provenance.** Blizzard Game Data API at `12.1.7.71067` (what its `static-` namespace reported) joined to wago `Trait*` DB2 at **12.1.7.71586**. wago has no export at the API's build. Measured 2026-12-19: every class-tree `Trait*` row is identical at 12.1.7.71087 (nearest wago build to the API's), 12.1.7.71138 (12.1.7 launch) and 12.1.7.71586 (live); the only rows that differ belong to trait tree 1261, which is not a class tree.

> Generated from `knowledge/classes/_talents/all-talents.tsv`. Spell IDs are the talent's granted spell. Choice nodes show both options as `A / B`. See `_talents/README.md` for the schema.

## Class tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Landslide | 358385 | 1 | ACTIVE | 4,2 | — | — |
| Obsidian Scales | 363916 | 1 | ACTIVE | 4,4 | — | — |
| Expunge | 365585 | 1 | ACTIVE | 4,6 | — | — |
| Natural Convergence | 369913 | 1 | PASSIVE | 5,2 | — | 93305 |
| Heavy Wingbeats | 368838 | 1 | PASSIVE | 5,4 | — | 93304 |
| Verdant Embrace | 360995 | 1 | ACTIVE | 5,6 | — | 93306 |
| Forger of Mountains | 375528 | 1 | PASSIVE | 6,1 | — | 93312 |
| Innate Magic | 375520 | 2 | PASSIVE | 6,3 | — | 93312,103843 |
| Obsidian Bulwark | 375406 | 1 | PASSIVE | 6,4 | — | 103843 |
| Enkindled | 375554 | 2 | PASSIVE | 6,5 | — | 93341,103843 |
| Scarlet Adaptation | 372469 | 1 | PASSIVE | 6,7 | — | 93341 |
| Inner Radiance | 386405 | 1 | PASSIVE | 7,2 | — | 93302,93312 |
| Recall | 371806 | 1 | PASSIVE | 7,3 | — | 93302 |
| Clobbering Sweep | 375443 | 1 | PASSIVE | 7,4 | — | 93295,93302 |
| Tailwind | 375556 | 1 | PASSIVE | 7,5 | — | 93295 |
| Cauterizing Flame | 374251 | 1 | ACTIVE | 7,6 | — | 93295,93341 |
| Ancient Flame | 369990 | 1 | PASSIVE | 8,1 | 8 | 93311 |
| Instinctive Arcana | 376164 | 2 | PASSIVE | 8,2 | 8 | 93311 |
| Tip the Scales | 370553 | 1 | ACTIVE | 8,4 | 8 | — |
| Attuned to the Dream | 376930 | 2 | PASSIVE | 8,6 | 8 | 93294 |
| Sleep Walk | 360806 | 1 | ACTIVE | 8,7 | 8 | 93294 |
| Protracted Talons | 369909 | 1 | PASSIVE | 9,2 | 8 | 93310 |
| Inherent Resistance | 375544 | 2 | PASSIVE | 9,3 | 8 | 93301,93350 |
| Draconic Legacy | 376166 | 1 | PASSIVE | 9,4 | 8 | 93350 |
| Extended Flight | 375517 | 2 | PASSIVE | 9,5 | 8 | 93290,93350 |
| Bountiful Bloom | 370886 | 1 | PASSIVE | 9,6 | 8 | 93292 |
| Regenerative Magic | 387787 | 1 | PASSIVE | 10,1 | 8 | 110064 |
| Blast Furnace | 375510 | 1 | PASSIVE | 10,2 | 8 | 93355,110064 |
| Exuberance | 375542 | 1 | PASSIVE | 10,3 | 8 | 93355 |
| Renewing Blaze | 374348 | 1 | PASSIVE | 10,4 | 8 | 93300 |
| Walloping Blow | 387341 | 1 | PASSIVE | 10,5 | 8 | 93349 |
| Panacea | 387761 | 1 | PASSIVE | 10,6 | 8 | 93291,93349 |
| Stretch Time | 410352 | 1 | PASSIVE | 11,1 | 23 | 93309 |
| Unravel | 1264378 | 1 | PASSIVE | 11,2 | 23 | 93309 |
| Oppressing Roar | 372048 | 1 | ACTIVE | 11,3 | 23 | 93299,93309,93354 |
| Foci of Life | 375574 | 1 | PASSIVE | 11,4 | 23 | 93354 |
| Rescue | 370665 | 1 | ACTIVE | 11,5 | 23 | 93286,93348,93354 |
| Lush Growth | 375561 | 2 | PASSIVE | 11,6 | 23 | 93348 |
| Source of Magic | 369459 | 1 | ACTIVE | 11,7 | 23 | 93348 |
| Strike from Above | 1267206 | 1 | PASSIVE | 12,1 | 23 | 93308 |
| Leaping Flames | 369939 | 1 | PASSIVE | 12,2 | 23 | 93298,93307,93308 |
| Overawe | 374346 | 1 | PASSIVE | 12,3 | 23 | 93298 |
| Aerial Mastery | 365933 | 1 | PASSIVE | 12,4 | 23 | 93288,93298,93345 |
| Twin Guardian | 370888 | 1 | PASSIVE | 12,5 | 23 | 93288 |
| Potent Mana | 418101 | 1 | PASSIVE | 12,7 | 23 | 93344 |
| Terror of the Skies | 371032 | 1 | PASSIVE | 13,2 | 23 | 93343,110065 |
| Time Spiral / Spatial Paradox | 374968 / 406732 | 1/1 | CHOICE | 13,4 | 23 | 93352 |
| Zephyr | 374227 | 1 | ACTIVE | 13,6 | 23 | 93287,93347,93715 |

## Spec tree

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Ebon Might | 395152 | 1 | ACTIVE | 4,18 | — | — |
| Eruption | 395160 | 1 | ACTIVE | 5,17 | — | 93198 |
| Essence Burst | 396187 | 1 | PASSIVE | 5,19 | — | 93198 |
| Quell | 351338 | 1 | ACTIVE | 6,16 | — | 93200 |
| Ricocheting Pyroclast | 406659 | 1 | PASSIVE | 6,17 | — | 93200 |
| Essence Attunement | 375722 | 1 | PASSIVE | 6,19 | — | 93220 |
| Pupil of Alexstrasza / Echoing Strike | 407814 / 410784 | 1/1 | CHOICE | 6,20 | — | 93220 |
| Upheaval | 396286 | 1 | ACTIVE | 7,16 | — | 93199,93208 |
| Breath of Eons | 403631 | 1 | ACTIVE | 7,18 | — | 93208,93219 |
| Defy Fate | 404195 | 1 | PASSIVE | 7,20 | — | 93219,93221 |
| Ignition Rush | 408775 | 1 | PASSIVE | 8,15 | 8 | 93203 |
| Power Nexus | 369908 | 1 | PASSIVE | 8,16 | 8 | 93203 |
| Volcanism | 406904 | 1 | PASSIVE | 8,17 | 8 | 93203 |
| Perilous Fate / Chrono Ward | 410253 / 409676 | 1/1 | CHOICE | 8,18 | 8 | 93234 |
| Bestow Weyrnstone | 408233 | 1 | ACTIVE | 8,19 | 8 | 93222,93234 |
| Timelessness | 412710 | 1 | ACTIVE | 8,20 | 8 | 93222 |
| Improved Defy Fate | 1268881 | 1 | PASSIVE | 8,21 | 8 | 93222 |
| Blistering Scales | 360827 | 1 | ACTIVE | 9,16 | 8 | 93201,93206,93368 |
| Draconic Attunements | 403208 | 1 | ACTIVE | 9,18 | 8 | 93206,93235,93382 |
| Prescience | 409311 | 1 | ACTIVE | 9,20 | 8 | 93195,93360,93382 |
| Unyielding Domain / Tectonic Locus | 412733 / 408002 | 1/1 | CHOICE | 10,15 | 8 | 93209,93368 |
| Regenerative Chitin / Molten Blood | 406907 / 410643 | 1/1 | CHOICE | 10,16 | 8 | 93209 |
| Momentum Shift | 408004 | 1 | PASSIVE | 10,17 | 8 | 93209,93218 |
| Aspects' Favor | 407243 | 2 | PASSIVE | 10,18 | 8 | 93218 |
| Arcane Reach | 454983 | 1 | PASSIVE | 10,19 | 8 | 93218,93358 |
| Fate Mirror | 412774 | 1 | PASSIVE | 10,20 | 8 | 93358 |
| Symbiotic Bloom | 410685 | 2 | PASSIVE | 10,21 | 8 | 93358 |
| Reactive Hide | 409329 | 1 | PASSIVE | 11,15 | 20 | 93211 |
| Font of Magic | 408083 | 1 | PASSIVE | 11,16 | 20 | 93211 |
| Hoarded Power | 375796 | 1 | PASSIVE | 11,17 | 20 | 93207,93211,93217 |
| Motes of Possibility | 409267 | 1 | PASSIVE | 11,19 | 20 | 93217,93225,93367 |
| Anachronism | 407869 | 1 | PASSIVE | 11,20 | 20 | 93367 |
| Prolong Life / Dream of Spring | 410687 / 414969 | 1/1 | CHOICE | 11,21 | 20 | 93215 |
| Accretion | 407876 | 1 | PASSIVE | 12,16 | 20 | 93210,93212,93231 |
| Imminent Destruction | 459537 | 1 | PASSIVE | 12,17 | 20 | 93212 |
| Time Skip | 404977 | 1 | ACTIVE | 12,18 | 20 | 93212,93230 |
| Clairvoyant | 1250914 | 1 | PASSIVE | 12,19 | 20 | 93230 |
| Inferno's Blessing | 410261 | 1 | PASSIVE | 12,20 | 20 | 93223,93359 |
| Rumbling Earth | 459120 | 1 | PASSIVE | 13,15 | 20 | 93229 |
| Plot the Future | 407866 | 1 | PASSIVE | 13,17 | 20 | 102248 |
| Tomorrow, Today / Interwoven Threads | 412723 / 412713 | 1/1 | CHOICE | 13,18 | 20 | 93232 |
| Overlord | 410260 | 1 | PASSIVE | 13,19 | 20 | 93227 |
| Mighty Inferno | 1291457 | 1 | PASSIVE | 13,21 | 20 | 93197 |
| Duplicate | 1259173 | 1 | ACTIVE | 14,18 | 20 | — |
