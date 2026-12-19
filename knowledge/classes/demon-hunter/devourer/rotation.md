---
title: Demon Hunter Devourer — Rotation (Midnight 12.1.7)
patch: 12.1.7
fetched: 2026-12-19
reviewed: 2026-12-19
augments: simc-apl.md @005c80d
sources:
  - knowledge/classes/demon-hunter/devourer/simc-apl.md  # tier 1, the generated priority list this file explains (apl_demon_hunter.cpp @005c80d, 2026-10-26)
  - https://worldofwarcraft.com/en-us/news/24304162  # tier 1, 12.1.5 notes — Collapsing Star cast rework, Void-Scarred Hunt/Soul Immolation resets; archived at knowledge/_meta/patch-notes/12.1.5.md
  - https://raw.githubusercontent.com/simulationcraft/simc/midnight/engine/class_modules/sc_demon_hunter.cpp  # tier 1, the spec implementation the APL is written against — read 2026-08-17 for buff/override identities and the Fury-drain model
  - https://wago.tools/db2  # tier 1, SpellName / Spell / SpellAuraOptions / SpellClassOptions / SpellActivationOverlay / CooldownSetSpell @ 12.1.0.69214
  - https://worldofwarcraft.com/en-us/news/24293281  # tier 1, 12.1 "Curse of Ula'tek" content update notes — CLASSES ▶ DEMON HUNTER ▶ Devourer; archived at knowledge/_meta/patch-notes/12.1.md
  - https://www.icy-veins.com/wow/devourer-demon-hunter-pve-dps-rotation-cooldowns-abilities  # tier 3, read 2026-07-11 @ 12.0.7 — pre-rebalance, corroboration only
  - https://www.method.gg/guides/devourer-demon-hunter/playstyle-and-rotation  # tier 3, upd. 2026-06-17 @ 12.0.7 — pre-rebalance, corroboration only
confidence: medium
---

# Demon Hunter Devourer — Rotation (Midnight 12.1.7)

**The priority list is `simc-apl.md` in this folder. This file is why each rung sits
where it does, and what the sim does not model.** It does not restate the list; open
that file for the order and the exact conditions.

Devourer is a **mid-range (~25 yd) Void caster** with two interlocking economies. **Fury**
is the primary resource and fuels **Void Ray**, the main spender, at 100 Fury. **Soul
Fragments** are the secondary economy: Reap harvests them, and every fragment you consume
**outside** demon form adds a stack to the `void_metamorphosis_stack` buff. That buff caps
at **50** `[T1: SpellAuraOptions.CumulativeAura on 1225789]` and **Void Metamorphosis is
not castable until it is full** — the transform is fragment-gated, not on a timer. *Soul
Glutton* lowers the requirement to 35 and drains Fury 25 % faster.

Inside Void Metamorphosis the same consumed fragments feed a **different** counter,
`collapsing_star_stacking` — every **30** grants a **Collapsing Star** cast, and the
counter itself caps at **40** `[T1: SpellAuraOptions.CumulativeAura on 1227702]`. So
in-window play is: harvest, spend Collapsing Star before the counter reaches 40, and keep
Fury above the drain until the form ends.

**Collapsing Star's cast since 12.1.5** (Tier 1, 2026-10-13): it gains extra range once
the cast starts, so a target stepping out of range cancels it less often. A cancelled
cast no longer puts it on a 5 s cooldown. Its slowed Fury drain is now capped: across
a cancel and a recast it slows the drain for about **1.5 full casts** in total, and after
that the drain runs at full rate whatever you do. Cancelling and recasting no longer
stretches the window.

The whole spec is that loop. **12.1 deliberately flattened how much of your damage lives
inside the window** — Mastery's in-Meta bonus fell 66 %, all ability damage rose 32 %, and
**Consume** (an out-of-Meta button) gained 60 % on top. Any pre-12.1 advice of the form
"pool everything for the window" is wrong now. `abilities.md` carries the full 12.1 change
table; `builds.md` carries the hero-tree argument.

## Two hero-tree lists, each split in and out of Meta

`actions.default` is not the body. After the shared `variables` and `cooldowns` lists, and
a Reap dump when the target has 4 s or less to live, it hands off to one list per **hero
tree**. Each of those then picks a sub-list on `buff.metamorphosis.up`:

| List | Selected by | Lines |
| --- | --- | ---: |
| `annihilator_meta` | Annihilator, in Void Metamorphosis | 18 |
| `annihilator_out` | Annihilator, outside it | 11 |
| `voidscarred_meta` | Void-Scarred, in Void Metamorphosis | 23 |
| `voidscarred_out` | Void-Scarred, outside it (+ the 3-line `voidscarred_hunt_entry`) | 16 |

**The Hunt is no longer a branch switch.** The `5f916c6` APL (2026-08-14) forked each hero
tree on `talent.the_hunt` into a ranged list and a melee list. `005c80d` (2026-10-26)
dropped that fork. The Hunt is now a rung inside the lists: Annihilator presses it in Meta
when it has *Devourer's Bite*. Void-Scarred enters it through `voidscarred_hunt_entry`
(Voidblade, then Vengeful Retreat, then The Hunt during the retreat's movement), at single
target with a full soul bank. That matches 12.1.5 moving The Hunt to the middle gate,
where most builds can reach it.

⚠ **Do not read a rung number across lists.** Rung numbers below count lines **within
their own list**.

## The transform overrides — six pairs, and the transform button is one of them

Void Metamorphosis re-skins buttons the way demon form does for Havoc, and the same
override-identity care applies. `sc_demon_hunter.cpp` (Tier 1, read 2026-08-17) names the first
five by inheritance; the sixth is not a simc fact and was measured in the client:

| Outside Meta | Inside Meta | Evidence |
| --- | --- | --- |
| **Reap** `1226019` | **Cull** `1245453` | long-known; both in `SpellName` |
| **Consume** `473662` | **Devour** `1217610` | both in `SpellName` |
| **Voidblade** `1245412` | **Pierce the Veil** `1245483` | `pierce_the_veil_t : voidsurge_trigger_t<PIERCE_THE_VEIL, voidblade_base_t>` |
| **Hungering Slash** `1239123` ⚠ *[T3]* | **Reaper's Toll** `1245470` `[T1]` | `reapers_toll_t : voidsurge_trigger_t<REAPERS_TOLL, hungering_slash_base_t>` |
| **The Hunt** `1246167` | **Predator's Wake** `1259431` | `predators_wake_t : voidsurge_trigger_t<PREDATORS_WAKE, the_hunt_base_t>` |
| **Void Metamorphosis** `1217605` | **Collapsing Star** `1221167` | in-game 2026-08-27 — the button itself is overridden for the whole window |

⚠ **The transform button becomes the payoff button, and that is stronger than "unlocks".**
Collapsing Star is not a new button that appears somewhere: **Void Metamorphosis's own button
becomes it for the duration of the form** — the same keybind casts it, the art changes, and below
the 30-fragment grant it simply draws unusable rather than disappearing. Measured in the client
2026-08-27. It behaves like every other row above, which is why it is in this table; what makes it
worth its own note is that the other five re-skin a *rotational* button while this one re-skins the
**cooldown you pressed to get here**, so for the whole window there is no Void Metamorphosis button
on the bar at all. Neither `1221167` nor `1221150` has a `CooldownSetSpell` row of its own
(`CooldownSetID 1864` @ `12.1.0.69214` `[T1]`) — which is exactly what an override does not need,
since it borrows the row of the spell it replaces.

⚠ **Hungering Slash is a FAMILY of ids, and only one of them is Tier 1 here.** `1239519` is the
**talent entry** — the node you take — and it is what `all-talents.tsv` and
`spell-descriptions.tsv` carry at `12.1.0.69214` `[T1]`. `1239123` is the **cast / override**
id, the one the Voidblade button becomes, and it is the id in the table above; the two damage /
energize members (`1239127`, `1239507`) appear nowhere in this KB. They are not in conflict —
one talent, four spells, which is the ordinary shape.

**But `1239123` has no Tier-1 backing in this workspace.** It reaches us only through Wowhead
links inside `maxroll-raid.md` / `maxroll-mplus.md`, both Tier 3 and both `verbatim: true`, so
it is marked `[T3]` above rather than left bare beside its Tier-1 neighbours. `projects/combat-assist/specs/devourer/catalog.md`
builds an override chain on it, which is the reason this matters.

- Confirm Hungering Slash's cast id: cast it and read the override, or pull `SpellName` / the override tables at `12.1.0.69214` for 1239123, 1239127 and 1239507. @verify-ingame

⚠ **Reaper's Toll, Pierce the Veil and Predator's Wake are new to this file** and were
previously unexplained APL actions. They are Void-Scarred's **Voidsurge** casts: entering
Void Metamorphosis empowers Voidblade, Hungering Slash and The Hunt, and the *first* cast
of each in the window induces a Voidsurge explosion. Like Cull and Devour they attach to no
acquisition table, so they appear in **no** generated inventory — but all three are in
`SpellName` at `12.1.0.69214` with descriptions that match their parents' text, which is
what settles them.

⚠ **"Voidsurge" is what 12.1 calls it; "Demonsurge" is the stale name.** The Void-Scarred
hero tree is the **same node set and the same spell IDs as Havoc's Fel-Scarred tree**
(452402–452415, choice pairs and all). `talents.md` @ `12.1.0.68914` still emits the Havoc
name **Demonsurge** for 452402; the ability data @ `12.1.0.69214` carries `Voidsurge` with
`Demonsurge` recorded as a former name. **Use Voidsurge.**

## Void-Scarred (`actions.voidscarred_out` / `voidscarred_meta`) — why the key rungs are there

**Outside Meta** (`voidscarred_out`, 16 lines):

1–2. **Pick up fragments, then wait.** Walk over souls when the bank is 3 short of full,
   and hold the global (`wait,sec=0.05`) when it is 1 short and a soul is still on the
   ground. Fill the bank from the floor, not from a spender.
3. **Vengeful Retreat on Voidstep** — `buff.voidstep` (`1223157`) is *"Your next Vengeful
   Retreat will release a Cosmic explosion at your location"*, granted by **Hungering
   Slash**. A damage press, not a mobility one. No Voidstep, no press.
4. **Consume on Soulburst** — `buff.soulburst` is the **Season 2 2-piece** (`1297433`):
   harvesting 4+ fragments with Reap has a 20 % chance to make your next Consume instant
   and explode. It moves the list's last button near the top. **Without the tier the rung
   is gone.**
5. **The Hunt entry, single target, full bank** — Voidblade → Vengeful Retreat → The Hunt
   (`voidscarred_hunt_entry`). The Hunt then lands as the transform comes up.
6. **Voidblade** whenever the Hunt entry is not due (AoE, no The Hunt, or The Hunt on
   cooldown).
7. **Void Metamorphosis**, gated on `buff.eradicate.up` (or no *Eradicate*, or single
   target, or under 15 s left): don't transform half-way through setting up the AoE
   upgrade. The button is uncastable below a full soul bank anyway: simc's
   `action_ready()` returns false unless `void_metamorphosis_stack` is at max stacks.
8–14. **Void Ray** to bank Eradicate in AoE, a Reap that tops Fury to 100, **Hungering
   Slash**, Soul Immolation in AoE, Reap/Eradicate at 4+ fragments (8+ with Eradicate up
   in AoE), **Void Ray**, then Soul Immolation at single target. `actions.reaps` is
   `eradicate` → `cull` → `reap`: one list, whichever form is live.
15–16. **The Hunt** as an AoE filler with Eradicate at 4+ targets, then **Consume**, the floor.

**Inside Meta** (`voidscarred_meta`, 23 lines), the parts that differ from the old list:

- **Collapsing Star is a core press** (rung 9, unconditional once granted). 12.1.5 moved
  Void-Scarred's bonuses onto it: with *Demonic Intensity* each Collapsing Star resets
  **The Hunt**, and the empowered Hunt deals +30 %. That is why **Predator's Wake**
  (The Hunt's Meta form) sits right before it, on `buff.collapsing_star.up`, with
  Reaper's Toll and Pierce the Veil there too when you have *Voidrush*.
  *Violent Transformation* now resets **Soul Immolation** instead of The Hunt.
- **One Void Ray per window first**: `variable.no_ray_this_window` puts a Void Ray at
  rung 2 if none has been cast since this Meta started (single target, or no Eradicate).
- **Soul Immolation as a form-saver** — the late rung fires when Fury is under one
  second of drain. **Inside Meta it is an emergency top-up that keeps the form alive**,
  which no other DH spec has: a press that *sustains a form* rather than spending into
  it. Soul Immolation returns 30 Fury (+12 with *Singed Spirit*) over 5 s. Two earlier
  Soul Immolation rungs cover 4+ targets and single target with stacked Impending
  Apocalypse.
- **Devour** is the unconditional floor.

### The Fury drain is a fitted model, not a game number

`void_metamorphosis_base_drain_ps` in the APL is simc's own curve,
`15.0 + 1.40 · e^(0.0775 · stacks)` where `stacks` counts drain ticks so far
(`sc_demon_hunter.cpp`, `fury_state_t`; the comment says it was fit against per-tick drain
schedules from logs, PR #11549). That is **≈16.4 Fury/s at the start of a window and
accelerating** — ~22/s twenty ticks in. *Soul Glutton* raises the whole curve by 25 %.
Since 12.1.5 a Collapsing Star cast slows this drain only for about 1.5 casts in total
per window (above).
So the Meta Soul Immolation rung's `fury < void_metamorphosis_base_drain_ps` means roughly *"under ~16–25 Fury,
one tick from dropping out"*. It is a model, not a tooltip. `@verify-ingame`

### One sim-only buff, flagged

- ⚠ **`buff.collapsing_star`** gates Predator's Wake, Reaper's Toll and Pierce the Veil in
  `voidscarred_meta`. It reads as the after-cast state of a Collapsing Star (the
  Demonic Intensity window). Which game aura it maps to, if any, has not been checked
  against the simc source or the client. `@verify-ingame`

## Season 2 tier on this list

- **2-piece → `buff.soulburst`** (`1297433`, damage `1297432`): the Soulburst
  Devour/Consume rungs exist only with it, in all four lists.
- **4-piece**: since the Aug 18 hotfix Soulburst gives 2 Soul Fragments (was 8) and
  Reap +10 % (was 20 %), and it still grants *Moment of Craving*. The `005c80d` APL has
  **no** `set_bonus.midnight_season_2_4pc` term left, so the 4-piece no longer changes
  any rung's order. `gearing.md` holds the set text.

## What the sim does not model

- **Range and planting.** Void Ray is a ~2.7 s channel you stand still for, and the sim's
  dummy never has to move. The real cost of a dropped channel is a lost Eradicate upgrade
  *and* a lost Moment of Craving reset, which is much worse than the lost damage.
- **Picking fragments up.** `pick_up_fragment` is a real action in **three** of the four
  lists: `annihilator_meta`, `annihilator_out` and `voidscarred_out`. It is *walking over
  a soul*, with a `line_cd` and a `mode=nearest`. It is not a button and it has no spell;
  it is the sim's model of positioning, and in play it is the largest thing on this list
  that no icon can tell you about.
- **`fight_remains` / `target.time_to_die`.** The default list's Reap dump at 4 s to live,
  the late-fight Collapsing Star and Metamorphosis rungs, and the trinket lines are
  perfect-information dumps with no human equivalent. Read them as "burn it if the pull
  is nearly over".
- **`wait,sec=0.05`.** `voidscarred_out` contains an explicit *do nothing*: hold the
  global rather than spend a fragment that would overflow the bank. The correct answer
  at that moment is genuinely "press nothing".
- **`retarget`.** The default list now retargets to the longest-living enemy every
  0.25 s. That is target selection, not a button.

## Talent gates that change the priority

- **The Hunt** — a rung, not a branch, since `005c80d` (above). Middle gate since 12.1.5.
- **Devourer's Bite** — gates Annihilator's in-Meta The Hunt and Voidblade rungs and its
  pre-transform Voidblade.
- **Eradicate** — without it, Void Metamorphosis's out-of-Meta condition is vacuous and
  it is pressed the moment the bank fills. Middle gate since 12.1.5.
- **Voidrush** — adds the Reaper's Toll and Pierce the Veil rungs that follow a
  Collapsing Star in `voidscarred_meta`.
- **Soul Glutton / Emptiness** — 35-soul windows that are shorter and faster, versus 50-soul
  windows that ramp Haste. Icy Veins' 12.1 Void-Scarred lists take Soul Glutton to cycle
  Voidsurge as often as possible.
- **Moment of Craving** — the Void-Ray-resets-Reap loop. Also granted by the S2 4-piece.
- **Second Helping** — a flat extra Reap charge, unconditional.
- **Hero tree** — the top-level split above. `builds.md` owns the contested Annihilator vs
  Void-Scarred call.

## Open questions

- `@verify-ingame` **Void Ray's in-Meta cooldown.** *Voidpurge* reduces it by 2.5 s
  (12.1.5; was 2 s) `[T1]`, so a cooldown exists; the magnitude is still Tier-3 (~16 s before Voidpurge)
  and the 12.1 DB2 lists none on the spell.
- `@verify-ingame` **Final Hour's Voidfall persistence.** The 12.1 patch notes say **6 s**;
  the `12.1.0.69214` tooltip still reads 8 s. The notes are the floor. Time it after a
  3-stack Reap.
- `@verify-ingame` **The Fury drain rate.** simc's fitted curve (above) is the only number
  anyone has. Watch a window and see whether ~16/s rising is right.
- `@verify-ingame` **Is Void Metamorphosis greyed out below a full bank, or merely
  unusable?** simc refuses the action; whether the client shows the button as unusable (and
  therefore whether the Cooldown Manager already communicates the gate) is unmeasured.
- No Warcraft Logs history has been distilled for this spec — it is new in Midnight and
  Season 2 has not opened.

## Changelog

**2026-12-19 — re-sourced against `simc-apl.md` @ `005c80d` (2026-10-26) and 12.1.5.**
The APL no longer forks on `talent.the_hunt`. It is two hero-tree lists, each split in
and out of Meta. The four-branch table and the `voidscarred_ranged` rung walk are
replaced, and so are the two oddities that went with them: the `annihilator_ranged`
set-bonus negation and the Voidsurge placeholder buffs. Added the 12.1.5 Collapsing Star
cast rework and the Void-Scarred resets (Collapsing Star → The Hunt, Violent
Transformation → Soul Immolation). Voidpurge is 2.5 s.

**2026-08-27 — Void Metamorphosis → Collapsing Star added to the override table.** The table
listed five pairs and omitted the sixth, and `abilities.md` said only that the transform
*"unlocks"* Collapsing Star. Measured in the client: the Void Metamorphosis button **becomes**
Collapsing Star for the whole window — same keybind, changed art, drawn unusable below the
30-fragment grant. "Unlocks" was not wrong so much as weaker than the fact, and the difference
is load-bearing for anything reading the button rather than the spell.

**2026-08-17 — rewritten as a supplement to the generated `simc-apl.md`.** The file was a
hand-transcription of the **12.0.7** MID1 profiles, at `confidence: low`, with no reference
to `simc-apl.md` at all — two copies of the priority in one folder. The transcribed
Annihilator single-target / AoE / in-Meta lists are deleted rather than annotated; the
current list is one file away. What the re-source changed:

- **The APL has four branches, not one.** The old file described a single Annihilator
  priority with Void-Scarred as a footnote. `talent.the_hunt` forks each hero tree into a
  ranged priority list and a melee one, and `voidscarred_melee` is a three-state machine
  rather than a list.
- **`collapsing_star_stacking` caps at 40, not 30.** The old sourcing note read "max_stack
  30 confirms Collapsing Star's 30-Soul cost". 30 is the *grant threshold*
  (`talent.collapsing_star->effectN(1)`); the buff's `CumulativeAura` is **40**. The
  distinction is what makes `voidscarred_ranged`'s `stack>=35` reachable at all — under the
  old number it would have been dead code and Collapsing Star would never fire at single
  target.
- **Reaper's Toll, Pierce the Veil and Predator's Wake are identified** as the Void
  Metamorphosis forms of Hungering Slash, Voidblade and The Hunt.
- **Voidstep is real.** `abilities.md` said "no talent named Voidstep exists in the 12.1
  tree", which is true and misleading: Voidstep (`1223157`) is the **buff** Hungering Slash
  grants — *"your next Vengeful Retreat will release a Cosmic explosion"* — and it is the
  only thing that makes Vengeful Retreat a press in `voidscarred_ranged`.
- **Voidsurge is the 12.1 name** for the Void-Scarred signature; `talents.md`'s
  **Demonsurge** is a stale build's string, and the tree itself is Fel-Scarred's node set.
- **The Season 2 tier set moves three rungs**, including creating the branch's biggest rank
  swing (Soulburst on Consume).
- **The Fury drain in Meta is a fitted simc curve**, not a game constant.

**2026-08-11 — the 12.1 rebalance.** Mastery's in-Meta bonus −66 %, all ability damage
+32 %, Consume +60 % (Devour excluded), Void Ray's Meta bonus 40 % (was 67 %), Collapsing
Star +12 %, Eradicate −6 % / −15 % secondary, Impending Apocalypse 20 % (was 30 %), Final
Hour 6 s (was 8 s), Otherworldly Focus 30 % (was 35 %), Hungering Slash's follow-up reworked
to a temporary Vengeful Retreat charge. `abilities.md` holds the full table.
