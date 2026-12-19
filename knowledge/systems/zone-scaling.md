---
title: Zone Scaling and Storyline Achievements
patch: 12.1.7
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - "Live client read, build 12.1.7.71423, Alliance character: C_Map.GetMapLevels, C_QuestLog.GetZoneStoryInfo, GetAchievementCriteriaInfo over every Zone-type map under uiMapID 946"
  - https://warcraft.wiki.gg/wiki/Zone_scaling
  - https://wago.tools/db2/CriteriaTree
  - https://wago.tools/db2/Criteria
  - "Second live read, same build: a new level-1 Human character on the same account"
  - "Third live read, build 12.1.7.71586, the same Human character at level 14 outside Chromie Time and level 15 in The Cataclysm: C_Map.GetMapLevels, C_LFGInfo.GetLFDLockStates"
confidence: high
---

# Zone Scaling and Storyline Achievements

Every zone's level band **outside Chromie Time**, read from the live client, plus the
zone's storyline achievement where the game links one. Inside a band, mobs and quests
scale to you; above the top, the zone goes grey. **In Chromie Time every leveling zone
from vanilla through Shadowlands scales to 81, and the dungeon finder changes with it** — see *In Chromie Time* below.

## The shape

| Content | Band (most zones) | Notes |
|---|---|---|
| Vanilla (Cataclysm-revamped), Outland, Northrend | **…–30** | starting zones 1–30; others 5/7/10/15/20/25–30 |
| Cataclysm zones | **30–35** | Hyjal, Vashj'ir, Deepholm, Uldum, Twilight Highlands |
| Pandaria | 10–35 | |
| Draenor | 10–40 | Tanaan 40 only |
| Broken Isles | **10–45** | every leveling zone; Suramar, Broken Shore and Argus are 45 only |
| Kul Tiras / Zandalar | 10–60 | |
| Shadowlands | 10–53 … 10–60 | Zereth Mortis 60 only |
| Dragon Isles | 10–70 / 10–80 | the 10.1–10.2 zones run to 80 |
| Khaz Algar | 70–80 | K'aresh, Undermine 80 only |
| Quel'Thalas (Midnight) | 80–90 | Coiled Isle 90 only |

Cities, instanced phases and starting areas such as Northshire report **0–0** (no
scaling) and are left out of the tables below, as are alternate-phase copies of a zone
(e.g. a second Uldum at 50, a second Tirisfal at 60) and housing zones.

## In Chromie Time

Read on the same character just before and just after entering **The Cataclysm**
timeline [client 2026-12-19].

- **The top of the band becomes 81 for every leveling zone from vanilla through
  Shadowlands**, whichever timeline you chose. That covers vanilla, the Cataclysm zones,
  Outland, Northrend, Pandaria, Draenor, the Broken Isles, Argus, Kul Tiras, Zandalar and
  the four Shadowlands covenant zones. Bottoms don't move, except Isle of Quel'Danas (25
  → 30) and Isle of Thunder (32 → 35).
- **Unchanged:** the Dragon Isles (still 10–70 / 10–80), Khaz Algar, Quel'Thalas, Zereth
  Mortis (60), Nazjatar (50), and the goblin and worgen starting zones (1–20).
- **The dungeon finder shows only the timeline's dungeons.** The lock list
  (`C_LFGInfo.GetLFDLockStates`) tells it, one row per normal dungeon:

  | Expansion's normal dungeons | Outside Chromie Time (level 14) | In The Cataclysm (level 15) |
  |---|---|---|
  | Vanilla | hidden | **listed**; a few locked for level or faction |
  | Cataclysm | hidden | listed, locked: level too low |
  | Burning Crusade, Wrath, Pandaria, Draenor, Legion | hidden | hidden |
  | Battle for Azeroth onward | listed, locked (level too low, wrong faction, or an unnamed reason) | hidden |

  "Hidden" is a lock with an unnamed reason and the hide flag set, which is how the
  finder drops a dungeon from the list. So **the vanilla dungeons (Deadmines, Stockade
  and the rest) are queueable only from inside The Cataclysm timeline.** The other
  timelines are expected to open their own expansion's dungeons the same way; only The
  Cataclysm has been read. @verify-ingame

## Storyline achievements

- **Old-world zones carry a "<Zone> Quests" achievement** whose criteria are the zone's
  storyline chapters (3–12 per zone). The game picks the **faction's** version: on an
  Alliance character the Horde-only zones (Durotar, Mulgore, Northern Barrens,
  Silverpine, Hillsbrad, Azshara, Tirisfal) return none.
- **Starting zones return none** — Elwynn Forest, Dun Morogh, Azuremyst Isle.
- **No zone from Zandalar, Shadowlands, Dragon Isles, Khaz Algar or Quel'Thalas returns
  one.** Those expansions' stories are campaigns, not zone achievements.
- **A chapter criterion is one of two kinds.** Type 27 is "complete quest", and its asset
  is the chapter's quest ID. Type 0 with asset 0 is a group: in the game data it is a
  criteria-tree node whose children are type-27 criteria, one per quest (Achievement →
  CriteriaTree → Criteria). So **every chapter resolves to quest IDs** — e.g. Loch
  Modan's "The Road to Thelsamar" is eight quests, Wetlands' "Slabchisel Survey" three.
  207 of 486 chapters are type 27 in the client API.
- **Chapter completion is account-wide.** A new level-1 character reported 155 of 450
  chapters done — exactly the set a level-90 character on the same account reported
  [client 2026-12-17]. Neither the achievement nor its criteria say what *this*
  character has done; that needs per-character quest completion
  (`C_QuestLog.IsQuestFlaggedCompleted`), which a type-27 chapter's asset feeds directly.
- **Level bands are per zone, not per character.** The level-1 and level-90 scans report
  identical bands for every zone both could see [client 2026-12-17].

## Zone tables

### Eastern Kingdoms

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Ruins of Gilneas | 217 | 1–20 | — |
| Dun Morogh | 27 | 1–30 | — |
| Elwynn Forest | 37 | 1–30 | — |
| Tirisfal Glades | 18 | 1–30 | — |
| Loch Modan | 48 | 5–30 | Loch Modan Quests — 4899 (4) |
| Silverpine Forest | 21 | 5–30 | — |
| Westfall | 52 | 5–30 | Westfall Quests — 4903 (3) |
| Hillsbrad Foothills | 25 | 7–30 | — |
| Redridge Mountains | 49 | 7–30 | Redridge Mountains Quests — 4902 (3) |
| Arathi Highlands | 14 | 10–30 | Arathi Highlands Quests — 4896 (3) |
| Deadwind Pass | 42 | 10–30 | — |
| Duskwood | 47 | 10–30 | Duskwood Quests — 12430 (5) |
| Northern Stranglethorn | 50 | 10–30 | Northern Stranglethorn Quests — 4906 (3) |
| Stranglethorn Vale | 224 | 10–30 | — |
| The Cape of Stranglethorn | 210 | 10–30 | Cape of Stranglethorn Quests — 4905 (4) |
| The Hinterlands | 26 | 10–30 | Hinterlands Quests — 4897 (3) |
| Wetlands | 56 | 10–30 | Wetlands Quests — 12429 (4) |
| Badlands | 15 | 15–30 | Badlands Quests — 4900 (4) |
| Blasted Lands | 17 | 15–30 | Blasted Lands Quests — 4909 (3) |
| Burning Steppes | 36 | 15–30 | Burning Steppes Quests — 4901 (4) |
| Eastern Plaguelands | 23 | 15–30 | Eastern Plaguelands Quests — 4892 (5) |
| Searing Gorge | 32 | 15–30 | Searing Gorge Quests — 4910 (4) |
| Swamp of Sorrows | 51 | 15–30 | Swamp of Sorrows Quests — 4904 (4) |
| Western Plaguelands | 22 | 15–30 | Western Plaguelands Quests — 4893 (4) |
| Twilight Highlands | 241 | 30–35 | Fading into Twilight — 4873 (7) |
| Vashj'ir | 203 | 30–35 | Sinking into Vashj'ir — 4869 (10) |

### Kalimdor

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Azuremyst Isle | 97 | 1–30 | — |
| Bloodmyst Isle | 106 | 1–30 | Bloodmyst Isle Quests — 4926 (8) |
| Durotar | 1 | 1–30 | — |
| Moonglade | 80 | 1–30 | — |
| Mulgore | 7 | 1–30 | — |
| Azshara | 76 | 5–30 | — |
| Darkshore | 62 | 5–30 | Darkshore Quests — 4928 (6) |
| Northern Barrens | 10 | 5–30 | — |
| Ashenvale | 63 | 7–30 | Ashenvale Quests — 4925 (7) |
| Desolace | 66 | 10–30 | Desolace Quests — 4930 (5) |
| Southern Barrens | 199 | 10–30 | Southern Barrens Quests — 4937 (7) |
| Stonetalon Mountains | 65 | 10–30 | Stonetalon Mountains Quests — 4936 (4) |
| Dustwallow Marsh | 70 | 15–30 | Dustwallow Marsh Quests — 4929 (7) |
| Felwood | 77 | 15–30 | Felwood Quests — 4931 (9) |
| Feralas | 69 | 15–30 | Feralas Quests — 4932 (5) |
| Silithus | 81 | 15–30 | Silithus Quests — 4934 (5) |
| Tanaris | 71 | 15–30 | Tanaris Quests — 4935 (5) |
| Thousand Needles | 64 | 15–30 | Thousand Needles Quests — 4938 (5) |
| Un'Goro Crater | 78 | 15–30 | Un'Goro Crater Quests — 4939 (3) |
| Winterspring | 83 | 15–30 | Winterspring Quests — 4940 (8) |
| Mount Hyjal | 198 | 30–35 | Coming Down the Mountain — 4870 (9) |
| Uldum | 249 | 30–35 | Unearthing Uldum — 4872 (7) |

### The Maelstrom

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Kezan | 194 | 1–20 | — |
| The Lost Isles | 174 | 1–20 | — |
| Deepholm | 207 | 30–35 | Deep into Deepholm — 4871 (4) |

### Outland

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Hellfire Peninsula | 100 | 10–30 | To Hellfire and Back — 40572 (8) |
| Zangarmarsh | 102 | 10–30 | Mysteries of the Marsh — 1190 (7) |
| Nagrand | 107 | 15–30 | Nagrand Slam — 1192 (8) |
| Terokkar Forest | 108 | 15–30 | Terror of Terokkar — 1191 (5) |
| Blade's Edge Mountains | 105 | 20–30 | On the Blade's Edge — 1193 (4) |
| Netherstorm | 109 | 25–30 | Into the Nether — 1194 (6) |
| Shadowmoon Valley | 104 | 25–30 | Shadow of the Betrayer — 40573 (8) |

### Northrend

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Borean Tundra | 114 | 10–30 | Nothing Boring About Borean — 40569 (8) |
| Howling Fjord | 117 | 10–30 | I've Toured the Fjord — 40570 (12) |
| Dragonblight | 115 | 15–30 | Might of Dragonblight — 35 (8) |
| Grizzly Hills | 116 | 15–30 | Fo' Grizzle My Shizzle — 37 (6) |
| Sholazar Basin | 119 | 20–30 | Into the Basin — 39 (6) |
| Zul'Drak | 121 | 20–30 | The Empire of Zul'Drak — 36 (8) |
| Crystalsong Forest | 127 | 25–30 | — |
| Icecrown | 118 | 25–30 | Icecrown: The Final Goal — 40571 (11) |
| The Storm Peaks | 120 | 25–30 | The Summit of Storm Peaks — 38 (9) |

### Pandaria

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| The Jade Forest | 371 | 10–35 | Upjade Complete — 6300 (12) |
| Krasarang Wilds | 418 | 15–35 | Mighty Roamin' Krasaranger — 40577 (5) |
| Valley of the Four Winds | 376 | 15–35 | Rally the Valley — 6301 (6) |
| Kun-Lai Summit | 379 | 20–35 | Slum It in the Summit — 6537 (10) |
| Townlong Steppes | 388 | 25–35 | One Steppe Forward, Two Steppes Back — 6539 (5) |
| Dread Wastes | 422 | 30–35 | Dread Haste Makes Dread Waste — 6540 (4) |
| The Veiled Stair | 433 | 30–35 | — |
| Timeless Isle | 554 | 30–35 | — |
| Vale of Eternal Blossoms | 390 | 30–35 | — |
| Isle of Thunder | 504 | 32–35 | — |
| Isle of Giants | 507 | 35–35 | — |

### Draenor

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Frostfire Ridge | 525 | 10–40 | — |
| Shadowmoon Valley | 539 | 10–40 | As I Walk Through the Valley of the Shadow of Moon — 8845 (7) |
| Gorgrond | 543 | 15–40 | Putting the Gore in Gorgrond — 8923 (4) |
| Talador | 535 | 20–40 | Don't Let the Tala-door Hit You on the Way Out — 8920 (4) |
| Spires of Arak | 542 | 30–40 | Between Arak and a Hard Place — 8925 (9) |
| Nagrand | 550 | 35–40 | Nagrandeur — 8927 (8) |
| Tanaan Jungle | 534 | 40–40 | — |

### Broken Isles

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Azsuna | 630 | 10–45 | Azsuna Matata — 40580 (5) |
| Highmountain | 650 | 10–45 | Ain't No Mountain High Enough — 10059 (7) |
| Stormheim | 634 | 10–45 | Vrykul Story, Bro — 40581 (8) |
| Val'sharah | 641 | 10–45 | That's Val'sharah Folks! — 40579 (7) |
| Broken Shore | 646 | 45–45 | Breaching the Tomb — 40582 (15) |
| Suramar | 680 | 45–45 | Good Suramaritan — 11124 (11) |

### Argus

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Antoran Wastes | 885 | 45–45 | You Are Now Prepared! — 40583 (3) |
| Eredath | 882 | 45–45 | You Are Now Prepared! — 40583 (3) |
| Krokuun | 830 | 45–45 | You Are Now Prepared! — 40583 (3) |

### Kul Tiras

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Tiragarde Sound | 895 | 10–60 | A Sound Plan — 40584 (7) |
| Drustvar | 896 | 20–60 | Drust Do It. — 12497 (10) |
| Stormsong Valley | 942 | 30–60 | Stormsong and Dance — 12496 (8) |

### Zandalar

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Zuldazar | 862 | 10–60 | — |
| Nazmir | 863 | 20–60 | — |
| Vol'dun | 864 | 30–60 | — |

### The Shadowlands

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Bastion | 1533 | 10–53 | — |
| Maldraxxus | 1536 | 10–55 | — |
| Ardenweald | 1565 | 10–58 | — |
| Revendreth | 1525 | 10–60 | — |
| Zereth Mortis | 1970 | 60–60 | — |

### Dragon Isles

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| The Waking Shores | 2022 | 10–70 | — |
| Amirdrassil | 2239 | 10–80 | — |
| Emerald Dream | 2200 | 10–80 | — |
| Zaralek Cavern | 2133 | 10–80 | — |
| Ohn'ahran Plains | 2023 | 20–70 | — |
| The Azure Span | 2024 | 30–70 | — |
| Thaldraszus | 2025 | 40–70 | — |
| The Forbidden Reach | 2151 | 70–70 | — |

### Khaz Algar

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Azj-Kahet | 2255 | 70–80 | — |
| Hallowfall | 2215 | 70–80 | — |
| Isle of Dorn | 2248 | 70–80 | — |
| The Ringing Deeps | 2214 | 70–80 | — |
| K'aresh | 2371 | 80–80 | — |
| Undermine | 2346 | 80–80 | — |

### Quel'Thalas

| Zone | uiMapID | Levels | Storyline achievement (chapters) |
|---|---|---|---|
| Eversong Woods | 2395 | 80–90 | — |
| Harandar | 2413 | 80–90 | — |
| Isle of Quel'Danas | 2424 | 80–90 | — |
| Val | 2599 | 80–90 | — |
| Voidstorm | 2405 | 80–90 | — |
| Zul'Aman | 2437 | 80–90 | — |
| The Coiled Isle | 2512 | 90–90 | — |
