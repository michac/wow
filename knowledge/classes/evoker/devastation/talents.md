---
title: Evoker Devastation — talent tree (12.1.7)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
sources:
  - https://us.api.blizzard.com/data/wow/talent-tree (Blizzard Game Data API, Tier 1)
  - https://wago.tools/db2 Trait* @ 12.1.7.71586 (Tier 1)
confidence: high
---

# Evoker Devastation — talents (12.1.7)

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
| Pyre | 357211 | 1 | ACTIVE | 4,18 | — | — |
| Ruby Essence Burst | 376872 | 1 | PASSIVE | 5,17 | — | 93334 |
| Azure Essence Burst | 375721 | 1 | PASSIVE | 5,19 | — | 93334 |
| Lay Waste | 371034 | 1 | PASSIVE | 6,16 | — | 93285 |
| Quell | 351338 | 1 | ACTIVE | 6,18 | — | 93285,93333 |
| Eternity Surge | 359073 | 1 | ACTIVE | 6,20 | — | 93333 |
| Volatility | 369089 | 2 | PASSIVE | 7,15 | — | 93284 |
| Power Nexus | 369908 | 1 | PASSIVE | 7,17 | — | 93284 |
| Dragonrage | 375087 | 1 | ACTIVE | 7,18 | — | 93332 |
| Azure Sweep | 1265867 | 1 | PASSIVE | 7,19 | — | 93275 |
| Arcane Intensity | 375618 | 2 | PASSIVE | 7,21 | — | 93275 |
| Ruby Embers | 365937 | 1 | PASSIVE | 8,16 | 8 | 93276,93283 |
| Animosity | 375797 | 1 | PASSIVE | 8,18 | 8 | 93331 |
| Essence Attunement | 375722 | 1 | PASSIVE | 8,20 | 8 | 93273,93274 |
| Engulfing Blaze | 370837 | 1 | PASSIVE | 9,15 | 8 | 93282 |
| Heat Wave | 375725 | 2 | PASSIVE | 9,17 | 8 | 93282,93330 |
| Honed Aggression | 371038 | 2 | PASSIVE | 9,19 | 8 | 93319,93330 |
| Eternity's Span | 375757 | 1 | PASSIVE | 9,20 | 8 | 93319 |
| Eye of Infinity / Event Horizon | 411165 / 411164 | 1/1 | CHOICE | 9,21 | 8 | 93319 |
| Catalyze | 386283 | 1 | PASSIVE | 10,16 | 8 | 93278,93281 |
| Tyranny | 376888 | 1 | PASSIVE | 10,18 | 8 | 93281,93329 |
| Charged Blast | 370455 | 1 | PASSIVE | 10,20 | 8 | 93318,93329 |
| Shattering Stars | 1265802 | 1 | PASSIVE | 10,21 | 8 | 93318 |
| Feed the Flames | 369846 | 1 | PASSIVE | 11,15 | 20 | 93278 |
| Burnout | 375801 | 1 | PASSIVE | 11,17 | 20 | 93280,93328 |
| Onyx Legacy | 386348 | 1 | PASSIVE | 11,18 | 20 | 93328 |
| Spellweaver's Dominance | 370845 | 1 | PASSIVE | 11,19 | 20 | 93317,93328 |
| Star Salvo | 1265826 | 1 | PASSIVE | 11,21 | 20 | 93316 |
| Imminent Destruction | 370781 | 1 | PASSIVE | 12,16 | 20 | 93277,93314 |
| Font of Magic | 411212 | 1 | PASSIVE | 12,17 | 20 | 93314 |
| Titanic Wrath | 386272 | 1 | PASSIVE | 12,18 | 20 | 93314,93323 |
| Azure Celerity | 1219723 | 1 | PASSIVE | 12,19 | 20 | 93323 |
| Power Swell | 370839 | 1 | PASSIVE | 12,20 | 20 | 93315,93323 |
| Strafing Run | 1266151 | 1 | PASSIVE | 13,15 | 20 | 93326 |
| Scorching Embers | 370819 | 1 | PASSIVE | 13,17 | 20 | 93279 |
| Causality | 375777 | 1 | PASSIVE | 13,18 | 20 | 93272 |
| Scintillation | 370821 | 1 | PASSIVE | 13,20 | 20 | 93325 |
| Iridescence | 370867 | 1 | PASSIVE | 13,21 | 20 | 93322 |
| Rising Fury | 1271687 | 1 | ACTIVE | 14,18 | 20 | — |

## Hero: Scalecommander

| Talent | Spell ID | Ranks | Type | Row,Col | Req pts | Prereqs |
|---|---|---|---|---|---|---|
| Mass Disintegrate | 436335 | 1 | PASSIVE | 2,23 | — | — |
| Mass Eruption | 438587 | 1 | PASSIVE | 2,23 | — | — |
| Might of the Black Dragonflight | 441705 | 1 | PASSIVE | 3,21 | — | 94939,98931 |
| Bombardments | 434300 | 1 | PASSIVE | 3,22 | — | 94939,98931 |
| Onslaught | 441245 | 1 | PASSIVE | 3,23 | — | 94939,98931 |
| Command Squadron | 1260745 | 1 | PASSIVE | 3,24 | — | 94939,98931 |
| Melt Armor | 441176 | 1 | PASSIVE | 4,21 | — | 94952 |
| Wingleader | 441206 | 1 | PASSIVE | 4,22 | — | 94936 |
| Unrelenting Siege | 441246 | 1 | PASSIVE | 4,23 | — | 94944 |
| Concentrated Power | 1261448 | 1 | PASSIVE | 4,24 | — | 109795,109795 |
| Hardened Scales / Menacing Presence | 441180 / 441181 | 1/1 | CHOICE | 5,21 | — | 94921 |
| Extended Battle / Diverted Power | 441212 / 441219 | 1/1 | CHOICE | 5,22 | — | 94953 |
| Nimble Flyer / Slipstream | 441253 / 441257 | 1/1 | CHOICE | 5,23 | — | 94934 |
| Refined Essence | 1261452 | 1 | PASSIVE | 5,24 | — | 109794,109794 |
| Maneuverability | 433871 | 1 | PASSIVE | 6,23 | — | 94928,94933,94943,109793,109793 |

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
