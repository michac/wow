---
title: Evoker Preservation — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Evoker Preservation — talents (12.1.7)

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
| Echo | 364343 | 1 | ACTIVE | 4,18 | — | — |
| Dream Breath | 355936 | 1 | ACTIVE | 5,17 | — | 93339 |
| Reversion | 366155 | 1 | ACTIVE | 5,19 | — | 93339 |
| Temporal Compression | 362874 | 1 | PASSIVE | 6,16 | — | 93240 |
| Essence Burst | 369297 | 1 | PASSIVE | 6,18 | — | 93240,93338 |
| Rewind | 363534 | 1 | ACTIVE | 6,20 | — | 93338 |
| Lifebind | 373270 | 1 | PASSIVE | 7,16 | — | 93241 |
| Essence Attunement | 375722 | 1 | PASSIVE | 7,18 | — | 93239 |
| Time Dilation | 357170 | 1 | ACTIVE | 7,20 | — | 93337 |
| Unshakable | 1239581 | 1 | PASSIVE | 8,15 | 8 | 93253 |
| Fluttering Seedlings | 359793 | 2 | PASSIVE | 8,17 | 8 | 93238,93253 |
| Font of Magic | 375783 | 1 | PASSIVE | 8,18 | 8 | 93238 |
| Golden Hour | 378196 | 1 | PASSIVE | 8,19 | 8 | 93238,93336 |
| Delay Harm / Just in Time | 376207 / 376204 | 1/1 | CHOICE | 8,20 | 8 | 93336 |
| Temporal Anomaly | 373861 | 1 | ACTIVE | 8,21 | 8 | 93336 |
| Empath / Spiritual Clarity | 376138 / 376150 | 1/1 | CHOICE | 9,15 | 8 | 93245 |
| Exhilarating Burst | 377100 | 2 | PASSIVE | 9,16 | 8 | 93245,93247 |
| Field of Dreams | 370062 | 1 | PASSIVE | 9,17 | 8 | 93247 |
| Power Nexus | 369908 | 1 | PASSIVE | 9,18 | 8 | 93252 |
| Time Lord | 372527 | 2 | PASSIVE | 9,19 | 8 | 93255 |
| Flow State | 385696 | 2 | PASSIVE | 9,20 | 8 | 93255,93257 |
| Temporal Barrier / Nozdormu's Teachings | 1291636 / 376237 | 1/1 | CHOICE | 9,21 | 8 | 93257 |
| Call of Ysera | 373834 | 1 | PASSIVE | 10,16 | 8 | 93242,93248 |
| Dream Flight / Stasis | 359816 / 370537 | 1/1 | CHOICE | 10,18 | 8 | 93248,93249,93254 |
| Grace Period | 376239 | 1 | PASSIVE | 10,20 | 8 | 93254,93258 |
| Spark of Insight | 377099 | 1 | PASSIVE | 11,15 | 20 | 93250 |
| Ouroboros | 381921 | 1 | PASSIVE | 11,16 | 20 | 93250 |
| Life-Giver's Flame | 371426 | 1 | PASSIVE | 11,17 | 20 | 93250,93267 |
| Inner Flame | 1242745 | 1 | PASSIVE | 11,18 | 20 | 93267 |
| Temporal Artificer | 381922 | 1 | PASSIVE | 11,19 | 20 | 93260,93267 |
| Energy Loop | 372233 | 1 | PASSIVE | 11,20 | 20 | 93260 |
| Time of Need | 368412 | 1 | PASSIVE | 11,21 | 20 | 93260 |
| Renewing Breath | 371257 | 2 | PASSIVE | 12,16 | 20 | 93237,93251,93269 |
| Lifeforce Mender | 376179 | 2 | PASSIVE | 12,18 | 20 | 93237,93264,93266 |
| Timeless Magic | 376240 | 2 | PASSIVE | 12,20 | 20 | 93259,93261,93264 |
| Dream Simulacrum / Wings of Liberty | 1241669 / 1241704 | 1/1 | CHOICE | 13,15 | 20 | 93268 |
| Titan's Gift | 443264 | 1 | PASSIVE | 13,17 | 20 | 93268 |
| Lifespark | 443177 | 1 | PASSIVE | 13,18 | 20 | 93236 |
| Twin Echoes | 1242031 | 1 | PASSIVE | 13,19 | 20 | 93263 |
| Tempo Charged | 1237978 | 1 | PASSIVE | 13,21 | 20 | 93263 |
| Merithra's Blessing | 1256577 | 1 | ACTIVE | 14,18 | 20 | — |

## Hero: Flameshaper

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Legacy of the Lifebinder | 1264269 | 1 | PASSIVE | 3,11 | — | — |
| Trailblazer / Shape of Flame | 444849 / 445074 | 1/1 | CHOICE | 4,9 | — | 94950 |
| Ashes in Motion | 1264365 | 1 | PASSIVE | 4,10 | — | 94950 |
| Enkindle / Expanded Lungs | 444016 / 444845 | 1/1 | CHOICE | 4,11 | — | 94950 |
| Essence Well | 1265993 | 1 | PASSIVE | 4,12 | — | 94950 |
| Conduit of Flame | 444843 | 1 | PASSIVE | 5,9 | — | 94937 |
| Burning Adrenaline | 444020 | 1 | PASSIVE | 5,10 | — | 99857 |
| Fulminous Roar | 1218447 | 1 | PASSIVE | 5,11 | — | 94956 |
| Twin Flame | 1265979 | 1 | PASSIVE | 5,12 | — | 109797 |
| Titanic Precision | 445625 | 1 | PASSIVE | 6,9 | — | 94949 |
| Deep Exhalation | 1264321 | 1 | PASSIVE | 6,10 | — | 94946 |
| Lifecinders / Draconic Instincts | 444322 / 445958 | 1/1 | CHOICE | 6,11 | — | 94923 |
| Fire Torrent | 1265992 | 1 | PASSIVE | 6,12 | — | 109798 |
| Consume Flame | 444088 | 1 | PASSIVE | 7,11 | — | 94920,94931,94945,109796 |

## Hero: Chronowarden

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Chrono Flame | 431442 | 1 | PASSIVE | 8,10 | — | — |
| Warp | 429483 | 1 | PASSIVE | 9,9 | — | 94954 |
| Temporal Burst | 431695 | 1 | PASSIVE | 9,10 | — | 94954 |
| Chronoboon | 1260484 | 1 | PASSIVE | 9,11 | — | 94954 |
| Reverberations | 431615 | 1 | PASSIVE | 9,12 | — | 94954 |
| Temporality / Motes of Acceleration | 431873 / 432008 | 1/1 | CHOICE | 10,9 | — | 94948 |
| Nozdormu Adept | 431715 | 1 | PASSIVE | 10,10 | — | 94955 |
| Chronal Dynamo | 1291522 | 1 | PASSIVE | 10,11 | — | 109510 |
| Primacy | 431657 | 1 | PASSIVE | 10,12 | — | 94925 |
| Double-time / Time Convergence | 431874 / 431984 | 1/1 | CHOICE | 11,9 | — | 94935 |
| Instability Matrix | 431484 | 1 | PASSIVE | 11,10 | — | 94947 |
| Overclock | 1260647 | 1 | PASSIVE | 11,11 | — | 109509 |
| Golden Opportunity | 432004 | 1 | PASSIVE | 11,12 | — | 94951 |
| Afterimage | 431875 | 1 | PASSIVE | 12,10 | — | 94930,94932,94942,109508 |
