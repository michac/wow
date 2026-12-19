---
id: omnium-folio
name: Omnium Folio weekly (Seeking Knowledge)
goal: [gearing, story]
venue: quest
group: solo
cadence: weekly
time: standing
scope: account            # 12.1: row unlocks AND the intro questline are both account-wide — see "Alt cost" below
status: invalidated       # ⚠ NOT "gone" — 12.1.7 (2026-12-01) adds two more Motes and a Tier-1 hotfix names a live "Seeking Knowledge: Memories and Tales" quest, but its cadence and quest ID are unconfirmed. RE-ACTIVATE once the gate's quest ID is read off a live log.
gate: { type: weekly_quest, quest: omnium_seeking_knowledge }
reward: { type: [power], detail: "Mote of Omnial Inquiry → empower a folio rune — the Midnight runic-power track (added 12.0.7, runes persist through Midnight; 12.1.7 adds two more Motes and two runes). ⚠ 12.1.7 quest cadence + ID unverified; see prose" }
time_blocks: 1
patch: 12.1.7
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - https://worldofwarcraft.com/en-us/news/24317868        # 12.1.7 "Echoes of the Worldcore" notes — two more Motes, Rune of Empowerment, Rune of Critical Mass (Tier 1)
  - https://us.forums.blizzard.com/en/wow/t/world-of-warcraft-midnight-hotfixes-december-15/2437078/1  # 12.1.7 rolling hotfixes — rune tuning 12-15, proc fixes 12-08, "Seeking Knowledge: Memories and Tales" fix (Tier 1)
  - https://worldofwarcraft.blizzard.com/news/24277442/   # Omnium Folio deep-dive — the system + weekly cadence (Tier 1)
  - https://worldofwarcraft.com/en-us/news/24293281        # 12.1 content update notes — QUESTS: intro questline account-skippable (Tier 1)
  - https://us.forums.blizzard.com/t/world-of-warcraft-midnight-hotfixes-june-30/2296045/364  # 2026-06-25 hotfix — Seeking Knowledge prerequisites account-wide from Week 2; also names "Seeking Knowledge Week 4 of 5" (Tier 1)
  - https://us.forums.blizzard.com/en/wow/posts/29759681   # 2026-07-14 hotfix — Rommath's Magister's Terrace portal beside the Missive (Tier 1)
  - https://warcraft.wiki.gg/wiki/Seeking_Knowledge_Week_1_of_5:_The_Omnium_Folio  # quest 96410, "Patch 12.0.7 (2026-06-16): Added" — corroborates the Week-1-of-5 start (Tier 3)
  - knowledge/systems/omnium-folio.md                      # full mechanics: 5 rows, account-wide row unlocks, rune swapping
confidence: medium
---
The **Omnium Folio** is the runic-power progression track added in 12.0.7 and still present
in **12.1** — the runes are "available to players throughout the rest of the Midnight
expansion" (Tier-1 12.0.7 notes), so Season 2 does not reset them. You join **Magister
Umbric** and **Grand Magister Rommath** to restore the **Sunstrider Omnium**, starting from
the **Magister's Missive** in **Silvermoon City**; since the **2026-07-14 hotfix** Rommath
parks a **Magister's Terrace portal right next to the Missive**, so the weekly no longer
costs a run across the city. Full mechanics — rows, rune swapping, currency — live in
`knowledge/systems/omnium-folio.md`; this file is only the planner row.

**12.1.7 reopened it — but the row stays unrankable until the gate resolves.** The 12.0.7
series was a **fixed five-week** run (Tier-1 hotfix archive names *"Seeking Knowledge Week 4
of 5: Magical Primessence"*, `_meta/patch-notes/12.0.7.md`), and it ran out the reset week
of **2026-07-14**. **12.1.7 "Echoes of the Worldcore" (live 2026-12-01)** adds **two more
Motes of Omnial Inquiry** to earn, and a Tier-1 hotfix fixes the quest *"Seeking Knowledge:
Memories and Tales"* (it wrongly required exactly 40 Imprinted Tales) — so Folio questing is
live again. What is **not** confirmed: whether the new Mote quests are **weekly**, how many
weeks they run, and the **quest ID** behind `gate.quest: omnium_seeking_knowledge` (an S1 id
reads as permanently "not done"). So `status: invalidated` stays until someone reads the
live quest log; then re-point the slug and flip the row active.
@verify-ingame 12.1.7 Omnium Folio Mote quests — weekly or one-off, how many weeks, and the quest ID of "Seeking Knowledge: Memories and Tales" (re-point `omnium_seeking_knowledge`).

**What the two new Motes buy (12.1.7, Tier 1).** Two new runes — **Rune of Empowerment**
(your stat rune grants **50% more of its stat**; launched at 20%, raised 2026-12-15) and
**Rune of Critical Mass** (your Core Rune's damage/healing can proc **3 Void orbs** with
Void-Touched Orbs, or a **Fire blast** with Unleashed Fire). Hotfixes: **2026-12-15** damage
and healing runes **+200%** (also lifts Critical Mass), **2026-12-08** damage dealers no
longer get fewer Folio procs than tanks/healers. Each Mote is a larger power step than it
was at 12.1.7 launch — detail in `knowledge/systems/omnium-folio.md`.

**Alt cost is near-zero (12.1) — hence `scope: account`.** Two changes stack:

- **2026-06-25 hotfix** — from **Week 2**, the Seeking Knowledge weekly's quest
  *prerequisites* are account-wide, so an alt does not grind back up through the earlier
  weeks to reach the current week's quest.
- **12.1** — the **Sunstrider Omnium introduction questline can be skipped** on any other
  character once **one** character on the account has completed it. That was the last real
  per-alt tax.

Row unlocks were already account-wide (systems file), so nothing about this activity is
per-character any more except slotting the runes — which is not the work the ranker counts.
The `scope: character` this file used to carry was justified solely by the intro questline
and is retired; that settles the DECIDE item filed in `knowledge/_meta/kb-inbox.md`.

⚠ It is **not** the only Midnight system handing out player power — 12.1 shipped the
**Altar of Corrosion**, a zone-scoped custom talent tree on the Coiled Isle
(`knowledge/systems/coiled-isle.md`), fed by **Corrosive Coins**, with **Spirit of
Corrosion I/II** as discrete Zul'jarra renown-8/14 grants rather than feedstock. Any older
phrasing calling the Folio "the one Midnight addition tied to new player power" is dead as
of 12.1.

`gate` is best-effort on the weekly step ID — read the live log if it doesn't resolve.
