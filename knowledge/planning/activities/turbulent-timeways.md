---
id: turbulent-timeways
name: Turbulent Timeways (Timewalking event)
goal: [gearing, collectibles, leveling]
venue: dungeon
group: flex
cadence: event
time: time-boxed
scope: character
status: active            # Turbulent Timeways VI: 2026-12-01 → ~2027-01-26 (12.1.7, eight weeks). Flip back to invalidated when it ends.
gate: { type: event_active, match: "Timewalking" }
reward: { type: [collectible, power], detail: "Markeet of the Infinite Skyriding mount (Master of the Turbulent Timeways VI = Mastery of Timeways in any 4 of the 8 event weeks); Aethas Sunreaver's Silvermoon Timewalking quests give a Heroic-level Cache of Quel'Thalas Treasures; new housing decor on Timewalking vendors; +30% XP (Mastery of Timeways)" }
yields:
  slots:
    - { track: hero, ilvl: 305, chance: 1.0, slots: [all] }   # "Heroic-level" cache (Tier 1); 305 = S2 Hero 1/6 floor (dawncrests.md) — the cache's exact ilvl is unverified
time_blocks: 2
patch: 12.1.7
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - https://worldofwarcraft.com/en-us/news/24317868   # 12.1.7 "Echoes of the Worldcore" notes — TAKE SOME TIME FOR TURBULENT TIMEWAYS (Tier 1)
  - knowledge/_meta/patch-notes/12.1.7.md
  - "yt:rliFXbEHghU"
  - "yt:kUP8oqI7Ekc"
  - knowledge/endgame/world-events.md
  - knowledge/_meta/moving-values.md
  - https://www.wowhead.com/news/spawn-of-vyranoth-mount-requires-one-less-week-of-timewalking-during-turbulent-381738
  - https://www.wowhead.com/achievement=61463/master-of-the-turbulent-timeways-v
  - https://www.wowhead.com/quest=93497/a-soaring-path-through-time
  - https://www.icy-veins.com/wow/turbulent-timeways-guide
confidence: medium   # the VI run is Tier-1; the weekly-quest count, cache ilvl and achievement ID are unverified for this run
---
**Live: Turbulent Timeways VI, 2026-12-01 → ~2027-01-26.** 12.1.7 "Echoes of the
Worldcore" brought the event back for **eight weeks** from its launch (Tier 1), so it ends
around **2027-01-26**. `status: active` is what puts it back in front of the ranker —
flip it to `invalidated` when the run closes. ⚠ Do **not** rely on the gate to retire it:
`event_active` / "Timewalking" matches *any* Timewalking holiday in the calendar dump, and
an ordinary Timewalking week is not this event — `status:` is the thing doing the work.

**This run (Tier 1, 12.1.7 notes):**
- **Mount:** *Markeet of the Infinite* (Skyriding), from the achievement **"Master of the
  Turbulent Timeways VI"** — hold **Mastery of the Timeways in any four weeks** of the
  eight. So you can miss up to four weeks; a late start still makes it if four weeks remain.
- **XP buff:** each Timewalking dungeon grants **Knowledge of the Timeways** (5%, stacking);
  after **four** dungeons it upgrades to **Mastery of Timeways** (**+30% XP**).
- **Gear:** for a limited time **Archmage Aethas Sunreaver**'s Timewalking quests in
  **Silvermoon City** reward an all-new **Heroic-level Cache of Quel'Thalas Treasures**.
  The notes give no item level and no dungeon count for the quest — the 305 in `yields` is
  the Season 2 Hero floor, not a measured drop. @verify-ingame
- **Decor:** fresh housing decor on the Timewalking vendors.

The achievement ID for VI is not in any Tier-1 source; the V recipe below (read the meta's
week-counter criterion) is how to track it once the ID is known. @verify-ingame

## Turbulent Timeways V (historical, 2026-06-30 → 2026-08-11)

The previous run — six weeks, **Dragonflight**-bookended, closed on 12.1 patch day.
Everything in this section is a record of that run, in past tense.

**Mechanics measured during the run (`yt:rliFXbEHghU`, `yt:kUP8oqI7Ekc`):**
- First TW dungeon of the week → **Knowledge of Timeways** (+5% XP). Four TW dungeons →
  upgraded to **Mastery of Timeways** (+30% XP to kills *and quest turn-ins*, 3h, **persisted
  through death**); re-queuing a dungeon refreshed the timer.
- The XP buff **stacked with Darkmoon Faire** and other XP buffs — banking delve/WQ quest
  turn-ins under Mastery was a huge leveling burst (the alt-leveling star case).
- **5 TW dungeons/week** completed the weekly quest → a **Heroic Cache of Quel'Thalas**
  (one **Season 1** Heroic-track piece, ilvl **259–276**). The weekly-quest ID **rotated by the
  active week's expansion** — Dragonflight weeks (which bookended this run) were **"A Soaring
  Path Through Time," quest 93497** (cache = item **250116**). ⚠ Those are S1 numbers on the
  retired Dawncrest track; 12.1 moved endgame gearing to **Season 2 / Mistcrests**
  (`endgame/dawncrests.md`), so do not reuse this band as a live reference.
- **Mount:** *Spawn of Vyranoth* (new proto-drake) required earning **Mastery of Timeways in
  4 of the event's 6 weeks** — you could **miss up to two** (the requirement was **reduced from
  5 to 4** near launch, Wowhead #381738, which is the source of the older "4 of 5 / miss at
  most one" phrasing). Progress was **account-wide** and could be spread across alts.
  **Missed it → it is gone with this run**; treat any "buy it later from a Timewalking
  vendor" claim as unverified (only low-tier guide sites say so, and they contradict each
  other) until it's confirmed in game or on a Tier-1 source.
- **Tracking (for the addon):** the mount meta was **achievement 61463** ("Master of the
  Turbulent Timeways V") — account-wide, a single week-counter criterion, so
  `GetAchievementCriteriaInfo(61463, 1)` read "weeks earned / needed" and survived logout;
  the transient **Mastery of Timeways** aura told you "is this week banked yet." That answered
  the "can PlannerState surface mount progress?" — **yes**, off the achievement, not the buff.
  Keep this: it's the reusable recipe for the *next* run's meta, whose achievement ID will
  differ (each Turbulent Timeways numbers its own).

## Why it ranks the way it does

At **max level** the value is the **mount** (collectible) and the **Heroic-level cache** —
the +30% XP is worthless. On a **leveler** `goal:leveling` + +30% XP makes it a top pick
*while live* — the "1 hour → level the alt" flip. `time: time-boxed` drives U up (1.5,
recurring) so the fun survives efficiency-first. ⚠ The scorer does **not** suppress the
`leveling` reward for a capped char (no level-conditional R until Phase 4's roster/level
model), so on a 90 the `leveling` tag still nudges `reward_base` — a known over-count
pending Phase 4.
