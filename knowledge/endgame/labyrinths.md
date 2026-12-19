---
title: Labyrinths — the Labyrinth of Kindo'jan (12.1.5+)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - https://worldofwarcraft.com/en-us/news/24304162   # 12.1.5 content update notes (Tier 1), verbatim in _meta/patch-notes/12.1.5.md § LABYRINTHS
  - https://us.forums.blizzard.com/en/wow/groups/blizzard-tracker/posts.json?category_id=171   # Blizzard hotfix log + blue posts (Tier 1), verbatim in _meta/patch-notes/12.1.5.md § Hotfix & blue-post change log
  - https://us.forums.blizzard.com/en/wow/t/fabled-let-me-solo-him-kindojan-achievement-extended-an-additional-week/2387015/1   # blue post 2026-10-19 (Tier 1) — Fabled achievement deadline
confidence: medium   # the system description and every hotfix are Tier 1; reward item levels, the unlock list and the wing/chamber map are NOT yet sourced (see TODO)
---

# Labyrinths (Labyrinth of Kindo'jan)

New endgame pillar added in **12.1.5** (live 2026-10-13). One Labyrinth exists:
the **Labyrinth of Kindo'jan**, an ancient Amani funeral complex in Zul'Aman that
"looters and Vilebranch" are picking over while its interred spirits defend it.
The **12.1.7 notes and hotfixes contain no Labyrinth changes**, so everything
below is the 12.1.5 state with its hotfixes applied.

## What it is

From the 12.1.5 content update notes (Tier 1, `../_meta/patch-notes/12.1.5.md` § LABYRINTHS):

- **Delve-like, but much bigger**: a "massive **nine-chamber** Delve-like challenge"
  and a "sprawling, mega-dungeon-like experience".
- **Companion: Valeera Sanguinar**, the same companion as Delves
  (loadout: `delves/companion.md`).
- **Its own progression systems and unlocks**, separate from the Delver's Journey.
- **Rewards scale to the challenge, up to Mythic gear.** The notes do not give
  item levels.
- **Run it whole or one wing at a time.** One wing still earns rewards. Each
  additional room you complete adds treasure opportunities and adds risk.
- **Group size**: the hotfixes cover group play (group health/damage scaling,
  L00T RAID-R Minis "in a group", Valeera with a healer present). It is not
  solo-only.

## Known pieces (named in the Tier-1 hotfix log)

The overview never lists the chambers. These names come from the hotfixes, so
the list is incomplete and does not show which wing each belongs to.

- **Scenarios**: "Bear's Burden", "The Wandering", "Containment Breach",
  "Encroaching Darkness", "Returning the Bounty", "Fools and Curses",
  "A Golden Opportunity", and the final **Kindo'jan** scenario.
- **Places**: De Empire's Rest (with an antechamber), Jan'alai's Refuge,
  The Speaker's Chamber, Halazzi's Lair, Nalorakk's Rest.
- **Bosses and encounters**: **Kindo'jan** (final boss), Sullied Revenant,
  Sha'kuro (Soul Storm, stunned once all Unfortunate Souls are dead), and the
  Pit Boss in "Returning the Bounty".
- **NPC Kinduru**: talk to him in De Empire's Rest antechamber to leave the
  labyrinth during the Kindo'jan scenario. After a full completion he also hands
  out the mount and toy if you left them in the chest.
- **Final chest: Ancestral Bounty.** It holds the **Loa-Blessed Wayfarer** mount
  and the **Loa-Blessed Victory** toy.
- **Spirit Conduit Loa powers**: an in-run power system. They cannot be used
  during the Kindo'jan fight.
- **Carrying a Jan'alai Tear**: a buff you carry. You can hold up to **4 stacks**.
- **Ancient Hash'ey Battle Art**: glove enchants whose effects work **only inside
  delves and the Labyrinth of Kindo'jan**. Maximum item level **344**. They can be
  applied to Warbound Until Equipped items.

## Rewards and weekly credit

- **Great Vault**: Labyrinth scenarios **grant Great Vault credit**. Some did not
  until a fix on 2026-10-27. The notes don't say which Vault row they fill or at
  what item level; see `great-vault.md`.
- **Treasure**: Impressive Treasure Chest, Impressive Treasure Pile and Impressive
  Treasure Trove can be **looted from level 80** (it was 90).
- **"A Golden Opportunity"** can be started with its lever **at level 80 and above**.
- **Achievement *Fabled: Let Me Solo Him: Kindo'jan***: time-limited. Blizzard
  extended it to **weekly maintenance in the week of 2026-10-27**, so it is no
  longer earnable.

## Hotfixes since 12.1.5 launch (all Tier 1, `../_meta/patch-notes/12.1.5.md`)

Dates are the hotfix-log section dates in the archive.

| Date | Change |
|---|---|
| 2026-10-15 | Impressive Treasure Chest / Pile / Trove loot level **80** (was 90). |
| 2026-10-14 | Ancient Hash'ey Battle Art max item level **344** (was 334); its effects no longer trigger outside delves and the Labyrinth. |
| 2026-10-14 | Fixed: Kindo'jan encounter not completing at 1 health; boss kill credit not registering when the same boss is killed a second time in one run. |
| 2026-10-15 | Fixed: Sullied Revenant and Sha'kuro health not resetting on a failed attempt. |
| 2026-10-14 | "Returning the Bounty": fixed the opening bag interaction and "Hording Looters" that stopped spawning. "Fools and Curses": Cursed Energy can no longer be cleansed. Halazzi's Lair spawns-in-walls and Nalorakk's Rest fall-through fixed. |
| 2026-10-16 | Labyrinth and delve creatures and bosses no longer scale health and damage too high in groups. |
| 2026-10-16 | Valeera's Stagger now works when a healer is in the group. Scar of Kathra'natir DoT no longer over-damages Valeera. Sha'kuro's Soul Storm can no longer be interrupted before all Unfortunate Souls are dead. |
| 2026-10-16 | Mount and toy are granted by Kinduru if they weren't looted from the Ancestral Bounty. L00T RAID-R Mini is no longer limited to one use per run. Pit Boss spawn and Speaker's Chamber fall-through fixed. |
| 2026-10-19 | Blue post: *Fabled: Let Me Solo Him: Kindo'jan* extended to weekly maintenance in the week of 2026-10-27. |
| 2026-10-20 | Spirit Conduit Loa powers can no longer be used during the Kindo'jan fight. "Fools and Curses" can no longer get stuck incomplete. Ancient Hash'ey Battle Art glove enchants can go on Warbound Until Equipped items. |
| 2026-10-21 | **Carrying a Jan'alai Tear: up to 4 stacks** (was 1). Kinduru in De Empire's Rest antechamber lets you leave during the Kindo'jan scenario. "A Golden Opportunity" lever usable at **80+**. L00T RAID-R Minis usable in a group. "Returning the Bounty" Pit Boss no longer despawns when it leaves combat. |
| 2026-10-23 | Shorter character models no longer fall through the floor when respawning in Jan'alai's Refuge. |
| 2026-10-26 | "The Wandering": the Remnant no longer pauses as players enter and leave its tether. "Containment Breach": a relit Flame of Jan'alai brazier no longer counts twice. "Come to Your Senses" no longer completes multiple times outside "Encroaching Darkness". |
| 2026-10-27 | **Labyrinth scenarios now grant Great Vault credit** (some did not). |
| 2026-10-30 | "Bear's Burden": "Voices of Stone" bonus objective no longer gets stuck on the UI. "The Wandering": Tether icons no longer flicker. |

## TODO

- **Reward item levels and upgrade tracks** per wing and per full clear, and which
  Great Vault row Labyrinth credit fills. Sources: Wowhead or Icy Veins Labyrinth
  guide (Tier 3/4, require 12.1.5+ dating), cross-checked against wago `ItemBonus`.
- **The unlock and progression list** ("dedicated progression systems, powerful
  unlocks"): what it is, what it costs, any weekly lockout.
- **The nine-chamber map**: which chambers make up which wing, the entrance
  location, and the minimum level or item level to enter.

## Changelog

2026-12-19 — Created for the 12.1.7 pass from the 12.1.5 content notes and every
Labyrinth hotfix in the verbatim archive. Dates follow the archive's hotfix-log
sections.
