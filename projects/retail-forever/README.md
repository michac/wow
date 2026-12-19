# Retail Forever

A retail addon that guides one character through the old world **in expansion order**,
the way a 2004 character would have travelled it: starting zone → vanilla zones →
Outland / Northrend → Cataclysm → … → Midnight. It guides by **zone storyline**, not quest
by quest. The game already marks quests on the map; this addon supplies the *journey* —
where next, why, how to get there, and what level to be when you get there.

Your class grows the way the game's classes did: each stretch of the journey is played at
the level where the matching layer of your talents opens, so hero talents arrive in The
War Within and apex talents in Midnight.

On the surface it reads like a travelling companion: every zone opens with a few lines
from **the Guide** (below) saying why you're here and what's going on. A **History**
button shows the out-of-character story of the zone itself — when it shipped and what
reworked it.

## How the levels work

**Chromie Time plus the XP lock.** Outside Chromie Time, vanilla, Outland and Northrend
all stop scaling at 30 — about 36 zones' worth of story played with roughly 20 talent
points. Inside a Chromie Time timeline the old zones scale up to 80, and the timeline
ends at 81. With XP locked (the **Experience Eliminated** NPCs: Behsten in Stormwind Keep,
Slahtz in Orgrimmar), level stops being tied to the zone: you play each stretch at the
level the route names, and unlock only to climb to the next one.

| Journey | Level stop | What the stop gives you |
|---|---|---|
| Starting zone, vanilla | 10 → **30** | both middle sections, with points in them (class 3, spec 2) |
| Outland, Northrend | → **53** | the spec tree's bottom section, 2 points in it |
| Cataclysm, Pandaria | → **58** | the class tree's bottom section, 2 points in it (spec bottom 4) |
| Draenor → Dragonflight | → **70** | both trees full (31 class, 30 spec) |
| The War Within (70–80 natively; Chromie Time no longer needed) | 71 → **80** | **hero talents** — that expansion's addition |
| Midnight (80–90 natively) | 81 → **90** | **apex talents** — Midnight's addition |

A stop sits a few levels **past** the gate that opens a section, never on it: a section
opens at the exact level where every point you own is already spent above it, so at the
gate level it is visible and empty. 30 is also the top of vanilla's native band. A class whose class-tree bottom gate is 20
rather than 23 (Mage) opens it at 48 and reaches 58 with 5 points in it.

The levels are exact: the game's point schedule and section gates are in
`knowledge/classes/_talents/README.md` § Gates & leveling. Which journey gets which stop
is a draft. Native bands: `knowledge/systems/zone-scaling.md`.

## The player's house rules (honor system)

The addon notices these; it never enforces them.

- **Enter Chromie Time (The Cataclysm) at level 10, at the first chance, and stay in it until
  The War Within.** Vanilla's zones scale to 30 without it, but outside a timeline the
  dungeon finder hides the vanilla dungeons, and the zone stories end in them (Westfall in
  the Deadmines). The flier on the Goldshire inn's notice board sends you to Chromie.
- **Lock XP at each level stop; unlock only when the Guide moves you on.**
- **Flight paths, boats and zeppelins between zones; ground mount inside a zone.**
- **No heirlooms or account XP buffs** — the pace is the point.

## The narrator: the Guide

An artifact made to guide travellers, and convinced it was made for better ones. No maker,
no origin story, no name beyond "the Guide". A backstory can come later if the voice earns
one; nothing in the data depends on it.

The story it tells sits on `knowledge/lore/expansion-timeline.md`. Two places in the route
run out of story order and are the Guide's to explain: the vanilla zones show the world
after Cataclysm's Shattering, and Draenor is an alternate timeline.

### The arc: it warms up

The Guide starts out put-out at escorting a mortal through farmland and ends the journey
fond of you, which it will not admit. Each expansion in the route carries a `warmth` level
that the writing follows:

| Warmth | Where | How it sounds |
|---|---|---|
| 1 — **put out** | starting zone, vanilla | Sniffy about the job and the scale of the problems. Accurate anyway. |
| 2 — **grudging** | Outland, Northrend | Notices, despite itself, that you keep surviving. |
| 3 — **invested** | Cataclysm, Pandaria, Draenor | Starts saying "we". Takes the stakes seriously. |
| 4 — **fond, in denial** | Legion → Midnight | Plainly attached; covers it with dryness. |

### The voice

- **Second person, present tense.** It talks to you about where you are and why.
- **The snark never hides the information.** Every intro still says where you are, what's
  wrong, and where to start. One aside per intro at most.
- **It looks down on the situation, not on you.** Its contempt is for turnips, gnolls and
  the scale of mortal crises. It is on your side, even at warmth 1.
- **It notices.** Reactive lines for passing a level stop, forgetting the XP lock, and
  flying where you meant to ride follow the same warmth level. Wry, never scolding.
- **It never gives quest steps.** The game's quest log does that. The Guide says *why*.

### Writing rules (checked by the route generator, M1)

| Field | Voice | Limit |
|---|---|---|
| `intro` — the zone opening | in character, the retail (Cataclysm-or-later) story of that zone | ≤ 3 sentences, ≤ 320 characters |
| `history` — the History button | out of character, plain fact | ≤ 3 lines, ≤ 140 characters each, **each with a source** |
| `greeting` — the Guide's first words to a new character | in character, warmth 1 | ≤ 4 sentences, ≤ 420 characters |
| `pitch` — one option on a branch card | in character | 1 sentence (the card's own intro follows the `intro` rules) |
| `warmth` — per expansion | 1–4, from the arc table | the generator refuses an expansion without one |

- **Lore must match the retail zone**, which for the old world is the 2010 Cataclysm
  rewrite. "It used to be different" belongs in History.
- **Blizzard characters are mentioned, never voiced.** The Guide is the only speaker.
- **No real-world dates or patches in the Guide's voice**; those live in History.

### Voice samples (first drafts)

> **Westfall** (warmth 1). *Farmers, starving, being organised into a gang by someone with
> a grudge. I was made to catalogue worlds, and here I am explaining turnips. Start at Sentinel
> Hill, and do try to keep up.*
>
> **History.** Launch zone (2004). Rebuilt in Cataclysm (2010) around the Defias
> Brotherhood's return under Vanessa VanCleef. *(source to attach in M1)*

> **Redridge Mountains** (warmth 1). *A lake, a bridge, and orcs, which is apparently a
> crisis here. There is also a soldier the kingdom forgot. I can relate.*

> **Branch card intro — Outland or Northrend?** (warmth 1→2). *One is a shattered world and the
> other a frozen one. You'll see both; I am only asking which first. Choose. I've waited
> longer for less.*

> **Dragonblight** (warmth 2). *Every army on this continent is marching on the same gate.
> I know how this ends. I won't tell you; you'd only hurry, and you have — annoyingly —
> started doing this well.*

> **Quel'Thalas, Midnight** (warmth 4). *The Void is at the gates of Silvermoon. I have
> catalogued a great many ends of the world, and you've walked into most of them on my
> word. Do be careful; breaking in someone new would be tedious.*

**Reactive line — flying inside a zone**

- warmth 1: *You promised to ride. I wrote it down. I write everything down.*
- warmth 4: *Flying? Fine. Your knees aren't what they were in Northshire.*

## Design

Synthesised from two reference addons (surveys in this session's history; summarised
here):

- **Follow the Arrow** (retail, closed-source — ideas only) and **Polestar**
  (`../wow-forever/reference/polestar`, GPL-3 — ideas and schemas only, no code).

### What we take

| Idea | From | Ours |
|---|---|---|
| Progress is derived from live game state on every change; only choices are saved | both | A part is done when this character has completed its last quest (achievements are account-wide, so they can't say). Saved state: chosen route, skips, preferences. Party Sync and skipped zones can't desync it. |
| "Choose your path" cards with a pitch line | Polestar `next` + route choice | Branch points in the Guide's voice |
| Out-levelled event + banner | Polestar `GUIDE_OUTLEVELED` | A warning **before** the level stop: "You're one level from 30 and the lock is off." Plus one for leaving Chromie Time early. |
| Travel as legs; the waypoint sits on the *current* stop | Polestar travel planner | The arrow points at the dock or flight master, not the distant zone |
| Blizzard's waypoint (`C_Map.SetUserWaypoint` + `C_SuperTrack`) | both offer it | The only arrow. No custom arrow. |
| Text in place of the arrow | FTA `MANUAL` steps | Where the Guide speaks |

### What we skip

Quest-by-quest scripting (FTA: 300–600 lines per zone), Polestar's compiler, simulator,
navmeshes and ground trail, and an in-game travel router. The route is a fixed, deliberate
journey; each zone-to-zone leg is authored. Route-finding can come later if it is missed.

### Data model — one chapter per zone storyline

Hand-authored, in `route/alliance.toml`:

```toml
[[chapter]]
id = "westfall"
expansion = "vanilla"
map = 52                  # the zone's uiMapID: the panel shows this chapter while you're in it
questline = 421           # Blizzard's quest line for the zone: its quests, in order
achievement = 4903        # optional: the storyline achievement whose chapters split it
intro = "…"
history = [ { text = "…", source = "https://…" } ]
next = "redridge"
# planned: leg = { kind = "ride", label = "Ride to Sentinel Hill", map = 52, x = 0.56, y = 0.47 }
# planned: next = [ { id = "…", pitch = "…" }, … ] for a branch card
```

Chapters belong to an expansion, which carries what the whole stretch shares:

```toml
[[expansion]]
id = "vanilla"
name = "The old world"
warmth = 1
stop = 30                 # the XP lock level for this stretch
# planned: timeline, the Chromie Time option to pick (open: M0 alt scan)
```

From the game at runtime: quest completion (`C_QuestLog.IsQuestFlaggedCompleted`), XP
lock (`IsXPUserDisabled`),
Chromie Time (`C_PlayerInfo.IsPlayerInChromieTime`, `CanPlayerEnterChromieTime`, and the
offered timelines from `C_ChromieTime.GetChromieTimeExpansionOptions`), and the zone's
level range (`C_Map.GetMapLevels`), which in Chromie Time only matters as a check. The
storyline reads are flown; the Chromie Time ones fly in the M0 alt scan.

**Storyline achievements are account-wide**, so they can't say what *this* character has
done. Each chapter resolves to quest IDs in the game data (Achievement → CriteriaTree →
Criteria), and a chapter is done when the character has completed those quests
(`C_QuestLog.IsQuestFlaggedCompleted`). The generator pulls the quest lists from wago;
the achievement supplies the chapter names and order. Zones the game gives no storyline
achievement — the starting zones, and every zone from Zandalar onward — are one part, the
zone's whole quest line (`knowledge/systems/zone-scaling.md` § Storyline achievements).

**Source of truth for prose:** `route/<faction>.toml` (hand-edited) →
`tool/gen_route.py` → the addon's `Route.lua` (generated, never hand-edited; `deploy.sh`
refuses to copy a stale one). A chapter names its zone's Blizzard **quest line**, and
optionally its storyline **achievement**; the generator reads both from the game data in
`raw/wago/`. The quest line gives the zone's quests in order, and each achievement chapter
ends on one of them, so a chapter is a run of the quest line. A part is done when its
last quest is; a zone with no achievement is one part, the whole quest line. The
generator refuses prose over its limits, History lines without a source, and a chapter
built from several quests (not needed yet).

### The journal

A permanent, per-character, timestamped record of the journey (`Journal.lua`, stored in
`RetailForeverCharDB.journal`). Raw facts only; time per zone, quests per stop and the
flying tally are worked out when read. Shape taken from a survey of Questie's My Journey,
Widsith, DataStore_Quests, QuestKeeper and LevelHistory (ideas only — no code).

| Entry `k` | Written when | Fields |
|---|---|---|
| `start` / `login` | the journal is created / each login or reload | `lvl`, `map` |
| `quest` | a quest is turned in | `id`, `title`, `xp`, `tags` (world, task, campaign, daily, weekly, scheduled, repeatable, account) |
| `level`, `death` | you level / die | `lvl`, `map` |
| `zone` | you are in a new zone for 3 s (caves and buildings count as their zone) | `map`, `name` |
| `move` | taxi / flying / ground has held for 3 s | `mode` |
| `chromie`, `xplock` | either changes | `on` |

Every entry carries `t` (`GetServerTime()`), `lvl` and `map`. Decisions from the survey:
**turn-ins only, no abandon tracking** (where the others' bugs live); **tag, don't
filter** world quests and dailies; **no character-identity check** (Questie's wiped a
journey); **no size limit** (a whole journey is a few thousand entries). A crash loses
the session since the last `/reload`, as for every addon. Read it with
`uv run python -m wowkb.capture rf --journal` from `tools/`.

### Code shape

Per the house rules (`wow-developer` skill): the journey logic is a pure function from a
plain snapshot (`{level, xpLocked, chromie, questsDone, achievements…}`) to "current
chapter, warnings, next leg", unit-tested under lua5.1 with no client. A thin adapter
reads the game into that snapshot; the panel renders whatever the logic returns and
decides nothing. Tests: `busted tests/` from this folder.
