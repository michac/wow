---
id: prey-weekly
name: 3 Nightmare Prey hunts
goal: [gearing]
venue: world
group: solo
cadence: weekly
time: standing
scope: character
status: active
gate: { type: weekly_quest, quest: prey_weekly }   # "A Nightmarish Task" still exists in S2 (owner, in-game); the ID behind the slug is S1's 94446 and is unverified for S2 — a mismatch reads as permanently "not done", so confirm it against a live quest log.
reward: { type: [power], detail: "weekly objective; S2 Nightmare pays Champion-track" }
yields:
  # S2 crest yield is UNMEASURED — no Tier-1 source states an amount, and the S1-era
  # "20 Hero Dawncrests" figure never reconciled with dawncrests.md, so do NOT resurrect
  # it under a Mistcrest name. No `currencies` block until it is
  # read off a live S2 hunt. Absent currencies just means currency_R falls back to
  # reward_base (plan.py) — safe.
  slots:
    - { track: champion, ilvl: 292, chance: 1.0, slots: [all] }   # S2 Nightmare = Champion gear (Tier 1); 292 = S2 Champion 1/6 (dawncrests.md — DB2 + Lairs reward table); exact step unverified
time_blocks: 1.5
enjoyment: 1.1
patch: 12.1.7
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - https://us.forums.blizzard.com/en/wow/posts/29833350   # S1 ending / S2 information — pre-season Prey state (Tier 1)
  - https://worldofwarcraft.com/en-us/news/24293281        # 12.1 "Curse of Ula'tek" content update notes (Tier 1)
  - https://worldofwarcraft.com/en-us/news/24294369        # Midnight Season 2 overview — Aug 18 (Tier 1)
  - https://wago.tools/db2/CurrencyTypes?build=12.1.0.69214      # Mistcrest names/IDs 3437-3441 + upgrade bands (Tier 1 game data — the floor)
  - https://www.method.gg/guides/prey-in-wow-midnight-season-2   # S2 target names, Ral'kala relic cost, Coiled Nightmares achievement (Tier 3, corroboration)
  - https://worldofwarcraft.com/en-us/news/24304162        # 12.1.5 content update notes, PREY — catch-up + Soul-use restriction (Tier 1)
  - https://us.forums.blizzard.com/en/wow/t/world-of-warcraft-midnight-hotfixes-november-24/2382684/1  # 2026-11-24 hotfix — Nightmare Prey Equipment Cache drops 1 Ascendant Venomstone (Tier 1)
  - knowledge/_meta/patch-notes/12.1.5.md
  - knowledge/endgame/prey.md
confidence: medium
---
Track and kill 3 Nightmare Prey for the weekly objective.

⚠ **The gate's quest ID is unverified for Season 2.** *"A Nightmarish Task"* (objective
*Nightmare Hunts completed (3)*) **does exist in Season 2**, and the PlannerState dump
exposes it as `have/need` (reads e.g. "at 1/3"). What `gate.quest: prey_weekly` maps to is
the **S1** id **94446**, and nothing confirms the S2 quest carries the same id — a holiday
name matching across seasons was exactly the trap that broke the calendar scan. If the id
moved, this row reads as permanently "not done". Read the live id out of a quest log and
re-point the slug; `../../endgame/weekly-checklist.md` also reserves `prey_s2_weekly`
against that. @verify-ingame

**The weekly's terminal reward is a flute.** Completing it hands a flute that **summons the
Prey nemesis**; killing the nemesis pays a **Trovehunter's Bounty** trove map on top of its
own drops. That map is the Hero-track payload — spent inside a **Tier 8+ Bountiful delve**
it opens a Hidden Trove with Hero Mistcrests and a Hero 1/6 piece — so this weekly's real
gearing value is a **delve** reward, and it is **once per week per character**
(`delve-bountiful.md`, `../../endgame/delves/overview.md`).

In Season 1 this cleared alongside the **Lady Liadrin world-event weekly**, whose four-choice
offering includes *3 Prey Hunts*. **Do not assume that overlap in Season 2**: `liadrin-spark.md`
records that the S2 quest-giver, the quest IDs, and even the survival of the four-choice weekly
are all unconfirmed — and its Prey option counts *hunts*, which during the pre-season means
Normal/Hard hunts that do nothing for this row.

## Difficulty

Prey runs **Normal**, **Hard** and **Nightmare**. Hard drops Season 2 **Veteran** gear — a
gearing floor for a fresh character — but only **Nightmare** hunts count for this row.

**Nothing about Prey combat is "unchanged by 12.1".** There is no Prey-specific
combat change in the notes, but 12.1's four **global** class changes apply here like
everywhere else: **player health and creature damage both +25% at max level** (health
consumables rescaled, several DPS/Tank healing and absorb spells retuned), **major DPS
cooldowns lowered with steady-state damage raised** on several specs, interrupts now showing
a **"missed" visual + sound** when the target wasn't casting, and **diminishing-return
categories resetting after 20s (was 16)**. Nightmare Prey is solo content tuned against
creature damage, so an S1-comfortable hunt is not automatically the same fight — treat the
`time_blocks: 1.5` estimate as untested for 12.1.

## The Season 2 shape

- **Unlock is a questline.** *Prey: A Slithering Threat* (Astalor) opens Nightmare
  Mode and the S2 Journey track. Whether that unlock is account-wide or must be repeated
  per character is **unverified** — the S1 answer (Nightmare available on a fresh 90, no
  per-character Rank-4 gate, resolved in-game 2026-07-10) does **not** carry over, because
  S2 puts a new questline in front of it. @verify-ingame
- **The gear roll stays Champion-track — what moved is the ladder, not the tier.**
  Nightmare Prey awards **Season 2 Champion** gear (Tier 1), and S1 Nightmare paid
  **Champion-track** too (`../../_meta/moving-values.md` before-column;
  `../../endgame/prey.md`) — this is not a tier drop from a Hero roll.
  The label is unchanged; the numbers are not — **S2 Champion runs 292 (1/6) → 308 (6/6)**
  against S1 Champion's 246 → 263, and **Champion Mistcrest** upgrades the **295–308** band
  (Tier-1 `CurrencyTypes` DB2 @ 12.1.0.69214 + the Lairs reward table, via
  `../../endgame/dawncrests.md`). Which Champion step the hunt reward lands on is
  unconfirmed, so the `yields` slot carries the 292 floor.
- **Four new serpent Nightmare targets, hunted across the Coiled Isle** rather than only the
  four Midnight zones (Tier 1). ⚠ The *names* — Janoa the Fang, Batani the Scaled, Kursak the
  Coiled, Kadani the Claw — are **Tier 3** (method.gg) and appear in no Blizzard note; so is
  the separate claim that killing all four awards a ***Prey: Coiled Nightmares*** achievement,
  which is attested nowhere else in this KB. **Both need in-game corroboration.**
- **"The Curse of the Isle"** — a **permanent, toggleable zone-wide Nightmare mode** for the
  Coiled Isle, for players who want more danger (Tier 1). Whether hunts run under the toggle
  count toward this weekly, or whether it only raises difficulty/drops, is **unstated** — if
  it means you can stay in Nightmare without re-arming a hunt, it changes how this row is
  farmed. @verify-ingame
- **Ral'kala, Terror of the Isle** — summoned by burning **Ossified Relics** at **Haunted
  Braziers** while in Nightmare mode. Blizzard designed it as **group content**, so it is
  not this solo row's business; it is the reason to keep a group handy on the isle. Its
  guaranteed drops are *reported* to include **Champion Mistcrests** — the crest name and
  band are Tier-1 game data (currency **3439**), but **the drop claim itself is Tier 3**.
- **Afflicted / Tormented Souls** drop from **Tier 6+ Bountiful Delves** and are used
  **between hunts** — since 12.1.5 they **cannot be used while a hunt is active** — granting bonus **Champion-track** (Afflicted) / **Hero-track**
  (Tormented) equipment, **once per week per character**. That makes `delve-bountiful.md` a
  *prerequisite* to running Prey efficiently, not a parallel chore — and it is the one
  **solo** Hero-track equipment grant outside a delve's own rewards.
  ⚠ **The delve drops them only once the Prey Journey has unlocked them** — Tier 1 states the
  Journey grants the ability to collect Souls from delves; the ranks (**4** Afflicted, **9**
  Tormented) are **Tier 3 and uncorroborated**. So the Hero-track piece is gated behind Prey
  progress, not delve progress (`../../endgame/prey.md`).
- **Season 2 Prey Journey track: 10 levels** (vendors Construct Ali'a and Construct V'anore
  at Astalor's Sanctum, Silvermoon; track viewable in the Adventure Guide, Shift+J).
  **12.1.5 catch-up (live 2026-10-13):** below **Rank 4**, *every* hunt gives **4000 Journey
  — a full rank** (in place of the first-four-hunts-a-week bonus); at **Ranks 4–9**, each of
  the **first four hunts a week** gives **2000**. A late starter reaches Rank 4 in four hunts.
- **Anguish costs for housing items are substantially cut**, for both S1 and S2 items — so
  a stockpiled Anguish balance buys noticeably more than the KB's old prices imply.

## Why run it (terminal reward, not the gear roll)

The forced hunt gear piece is a **Champion-track** roll (S2 Champion, 292 floor) — the same
tier S1 paid, so it deflates for a geared main exactly as it did last season and the
slot-target R will discount it fast. The durable reason to keep running Prey is the **Journey
track terminal** (10 ranks of decor, cosmetics, mounts), **Ral'kala's rare drops**, and the
cheaper Anguish spend — not the weekly gear roll. Since the 2026-11-24 hotfix the
**Nightmare Prey champion chest (Equipment Cache) also drops 1 Ascendant Venomstone** — the
12.1.5 currency that raises a fully upgraded S2 weapon, trinket or necklace (10 per item;
`../../endgame/ascendant-venomstones.md`).

The S1 draw was **Nightmare → Ascendant Voidshards** (weapon/trinket overcap mats,
`../../systems/void-forge.md`). The 12.1 notes don't mention the Void Forge at all, so that
is **carried, not re-verified**: assume Voidshards still drop until someone checks a live S2
Nightmare hunt. @verify-ingame

Full system detail: `../../endgame/prey.md`.

## Changelog

2026-12-19 — 12.1.5 Prey catch-up and the between-hunts Soul rule; Nightmare champion chest drops an Ascendant Venomstone (2026-11-24).
2026-09-15 — Season 2 is live; the pre-season section is gone and `gate` moved to `manual` (the S2 weekly's quest ID is still unknown).
2026-08-17 — S2 Nightmare Prey pays Champion track and so did S1; this row previously called it a tier drop from a Hero roll.
