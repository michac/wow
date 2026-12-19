# Retail Forever — backlog

## Now

- **The panel — built, unflown.** `/rf` shows the Guide's greeting once, then the chapter
  for your zone (or the next one not done): its intro, a History button, each part's
  progress read from quest completion, and a status line (level against the stop, XP
  lock, Chromie Time). Two chapters, Elwynn (quest line 566, 30 quests) and Westfall
  (quest line 421, its three achievement chapters). Route source `route/alliance.toml`,
  generator `tool/gen_route.py`. **Fly it:** `/reload`; check the greeting, Elwynn's
  count (the journal says 22 of 30 done), History, dragging, and closing with Escape.
- **The journal — flown, levels 5→10.** Quests, zones, taxi, tags and the quiet hold all
  read right. Level entries recorded the old level; fixed, unflown. The five saved
  `level` entries stay one low.
- **M0 — probes in flight.** Read with `uv run python -m wowkb.capture rf <stream>` from
  `tools/`. Answered so far, all in the KB: zone bands; chapters are **account-wide** and
  resolve to quest IDs in the game data; talent points per level and the section gates
  (exact level stops); the nine Chromie Time timelines. Zone storylines come from
  Blizzard's `QuestLine` / `QuestLineXQuest` tables (Northshire, Elwynn, Westfall …),
  campaigns from `C_CampaignInfo` — no hand-recorded quest lists.

  | Probe → stream | Still asks | Flies |
  |---|---|---|
  | `ZoneScan` → `zonescan` | does the XP lock hold in Chromie Time; which dungeons the other timelines open | outside Chromie Time and in The Cataclysm: flown (answers in `knowledge/systems/zone-scaling.md` § In Chromie Time); locked: warrior at 30 |
  | `Cinematic` → `cinematic` | each race's opening narration, word for word | `/run OpeningCinematic()` on one character per race |

  **Warrior, any time:** check the finder for the Deadmines and the Stockade (the lock list
  says both are open; see whether the list agrees).
  **Warrior at 30:** lock XP (Behsten, Stormwind Keep, 10g), `/reload` after the "zone scan"
  line.

## Next

- **M1 — the Guide, first chapters (Alliance).** Left: chapters for the human start,
  Redridge and Duskwood; the Guide's reactive lines.
- **M2 — the road.** Travel legs and the waypoint on the current stop; the level-stop
  warning + XP-lock nudge; the Chromie Time nudge (enter at 10, don't leave before The
  War Within); the in-zone flying tally.
- **M3 — the rest of vanilla**, then the first branch card (Outland or Northrend).
- **M4 — expansion by expansion** to Midnight.
- **Decide: Cataclysm's zones as their own stretch?** They pay off the story the vanilla
  zones start (the Shattering), but share the 58 stop with Pandaria. The talent gates fix
  only 30, 53, 58 and 70, so anything between 58 and 70 can be split freely.

## Open questions (game facts — settle before building on them)

- **Chromie Time's exit level.** In The Cataclysm every old zone reads a top of 81, which
  matches the wiki's Timewalking Campaigns page (12.0.1 raised the exit to 81, zones scale
  to 80, a timeline can't be *started* above 68). Whether you are dropped at 70 or 81 is
  still unread.
- **XP lock inside Chromie Time** — does it hold? (warrior at 30)
- **The XP lock's level limit.** Level 69 and below (`knowledge/systems/leveling-notes.md`
  § Locking XP; the wiki page was edited under Midnight and still says so). If it holds,
  the 70 stop can't be locked and The War Within's 80 stop can't be locked at all. Ask
  Behsten on the level-90 paladin.
- **Locked XP taxes a hand-made party 95%.** A friend grouped with a locked character
  levels almost not at all. Decides how a shared chapter works.
- **Do the other timelines open their own dungeons?** In The Cataclysm the finder lists
  the vanilla and Cataclysm dungeons and hides every other expansion's. Questing doesn't
  care which timeline you're in (every old zone scales to 80 in any of them), so the
  timeline only steers the finder. Expected: Portal to Outland opens the Outland ones.
  Read on the next timeline switch.
- **Chromie Time on a level 71+** — the API says a level 90 can enter. If true, the route
  could stay in Chromie Time past 70, which changes nothing planned but is worth knowing.
- **Party Sync across factions.** Does it work in a cross-faction party? Decides whether
  the Horde friend can join a chapter.
- **Alliance sea routes after Teldrassil.** Which Stormwind harbour boats still run, and
  where to?
- **Leaving Chromie Time for The War Within** — the exact step, and whether 70 or 71.
