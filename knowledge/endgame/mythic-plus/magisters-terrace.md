---
title: Magisters' Terrace — Midnight S1 M+ dungeon guide (rotated out for S2)
patch: 12.1.7
fetched: 2026-08-11
reviewed: 2026-12-19
sources:
  - https://www.method.gg/guides/dungeons/magisters-terrace
  - https://www.icy-veins.com/wow/magisters-terrace-dungeon-guide
  - Blizzard journal-instance/1300 + journal-encounter/2659 + journal-encounter/2661 + journal-encounter/2660 + journal-encounter/2662 (tier 1, boss-name corroboration)
  - https://www.youtube.com/watch?v=DMcpeEK_tHE  # Dalaran Gaming "How to Master All 8 Dungeons: Midnight S1 M+ Walkthrough", uploaded 2026-03-24 (tier 3, boss corroboration)
  - https://worldofwarcraft.com/en-us/news/24293281  # 12.1 "Curse of Ula'tek" content update notes — S2 M+ rotation (tier 1)
  - https://worldofwarcraft.com/en-us/news/24294369  # Midnight Season 2 overview (tier 1)
confidence: high
---

# Magisters' Terrace — Midnight Season 1 Mythic+

> ⛔ **HISTORICAL — not in the current Mythic+ rotation.** Magisters' Terrace was a
> **Midnight Season 1** M+ dungeon. It **rotated out** with patch 12.1 "Curse of
> Ula'tek": the **Season 2 pool (from 2026-08-18)** is Altar of Fangs · Murder Row ·
> Den of Nalorakk · The Blinding Vale · Voidscar Arena · Ruby Life Pools · Kings' Rest ·
> Temple of Sethraliss. Season 1 ended with the week of **2026-08-11** maintenance, so
> nothing here feeds a keystone, an affix set, an M+ score or a seasonal reward any
> more. Everything below is kept as a **route/mechanics reference** — the encounters
> themselves are unchanged and still run outside M+.
>
> **The dungeon itself is still in the game and still used**: Grand Magister Rommath
> provides a Magisters' Terrace portal next to the Magister's Missive for the **Omnium
> Folio weekly quests** (12.0.7 hotfix, 2026-07-14), so the route below stays useful
> for that. Its **non-M+ difficulty availability under S2** (Normal / Heroic / Mythic 0)
> is not spelled out in the 12.1 notes — confirm in the Group Finder before planning
> around it. @verify-ingame
>
> For the current pool see [`season-2-overview.md`](season-2-overview.md); for the S1
> record (including the final title cutoffs) see
> [`season-1-overview.md`](season-1-overview.md).

Journal-instance **1300**. Four bosses (journal-confirmed):
Arcanotron Custos (2659) → Seranel Sunlash (2661) → Gemellus (2660) → Degentrius (2662).

Both guides read as Midnight Season 1 (Method "season 1 of Midnight", last updated
23 Mar 2026; Icy Veins "Midnight Season 1", updated 15 Jun 2026 for Patch 12.0.7).
Boss names match the journal exactly. Trash detail is almost entirely Method-sourced
(Icy Veins covers only the Arcane Tome and bosses), so most trash claims are flagged
`confidence: low` below. **The 12.1 notes list no changes to this dungeon's bosses or
trash**, so the mechanics below stand; only its seasonal status changed.

## Route

1. **Opening pull → Arcane Tome.** Clear the first handful of mobs (Arcane Sentry,
   Arcane Magister, Sunblade Enforcer, Lightward Healer) on the way down to the
   library. Grab the **Arcane Tome** — interacting grants a group-wide 5% haste buff
   (Arcane Empowerment) for 30 min that persists through death.
2. **Library gauntlet.** Work through the library fighting Animated Codex and the
   Blazing Pyromancer while avoiding the librarians (touching one teleports you back to
   the library entrance). Killing the Pyromancer opens the exit door and despawns the
   librarians.
3. **Courtyard.** New + familiar mobs (Spellwoven Familiar, Brightscale Wyrm). Drain
   the **Energy Crystals** scattered here for a temporary damage + healing increase.
4. **Arcanotron Custos** (boss 1).
5. **Path to Seranel.** Re-clears of earlier mob types plus the new Runed Spellbreaker.
6. **Seranel Sunlash** (boss 2).
7. **Cynosure of Twilight.** Climb the platform behind Seranel's arena and channel the
   Cynosure of Twilight; this spawns the Void wing's mobs, which you fight back toward
   the start of the dungeon.
8. **Void gauntlet.** Voidling, Hollowsoul Shredder, Dreaded Voidwalker, Shadowrift
   Voidcaller, Unstable Voidling, Void Infuser, Devouring Tyrant.
9. **Gemellus** (boss 3).
10. **Degentrius** (boss 4) atop Magisters' Terrace.

## Trash

Single-sourced (Method only) unless noted; those are flagged `low`.

### Arcanotron wing

| Mob | Ability | See → Do | Archetype | Tier | Role |
|---|---|---|---|---|---|
| Arcane Sentry (CC-immune) | **Ethereal Shackles** | Roots the tank → root-break or Magic dispel it off _(Method-only)_ | dispel | 🔵 | tank |
| Arcane Sentry | **Arcane Beam** | Channels into a random player → avoid the puddles it leaves _(Method-only)_ | ground-void-zone | 🟠 | all |
| Arcane Sentry | **Crowd Dispersal** | AoE hit + knockback → watch health and positioning _(Method-only)_ | knockback | 🟠 | all |
| Arcane Magister | **Polymorph** | Casts on a random player → interrupt on priority; Magic dispel if it lands _(Method-only)_ | interruptible-cast; dispel | 🔵 | all |
| Arcane Magister | **Arcane Bolt** | Random-target cast → use spare interrupts _(Method-only)_ | interruptible-cast | ⚪ | all |
| Sunblade Enforcer | **Arcane Blade** | Magic buff empowering strikes → purge it, else tank defensive _(Method-only)_ | purge-soothe; tank-buster | 🔵 | tank |
| Sunblade Enforcer | **Charge** | Gap-closes when kited → kiting these is hard _(Method-only)_ | charge | ⚪ | tank |
| Lightward Healer | **Holy Fire** | Casts on a random player → Magic dispel it _(Method-only)_ | dispel | 🔵 | all |
| Lightward Healer | **Power Word: Shield** | Shields a random ally → purge it if possible _(Method-only)_ | purge-soothe | 🔵 | all |
| Animated Codex | **Arcane Volley** | Constant pulsing AoE → limit how many you pull; pre-heal/defensives _(Method-only)_ | pulsing-aura | 🟠 | all |
| Blazing Pyromancer (CC-immune) | **Pyroblast** | Hard cast → interrupt every one _(Method-only)_ | interruptible-cast | 🟠 | all |
| Blazing Pyromancer | **Ignition** | Active damage window → defensives/healing cooldowns _(Method-only)_ | raid-damage | 🟠 | all |
| Blazing Pyromancer | **Flamestrike** | AoE hit + puddle → avoid the impact and the zone _(Method-only)_ | ground-void-zone | 🟠 | all |
| Spellwoven Familiar | **Blink** | AoE group hit → mind it when stacked on other AoE _(Method-only)_ | raid-damage | 🟠 | all |
| Brightscale Wyrm | **Energy Release** | Death cast → stagger kills, but stay close for the stacking buff _(Method-only)_ | balance-kill | 🟠 | all |

### Seranel wing

| Mob | Ability | See → Do | Archetype | Tier | Role |
|---|---|---|---|---|---|
| Runed Spellbreaker (CC-immune) | **Runic Glaive** | Hits 2 random players → watch health, defensive/potion if targeted _(Method-only)_ | raid-damage | 🟠 | all |
| Runed Spellbreaker | **Shield Slam** | Line toward the tank → point it away from group and step out yourself _(Method-only)_ | frontal-cone | 🟠 | tank |

### Gemellus / Void wing

| Mob | Ability | See → Do | Archetype | Tier | Role |
|---|---|---|---|---|---|
| Voidling | **Void Gash (passive)** | Bonus shadow damage on melee → tank awareness _(Method-only)_ | flavor | ⚪ | tank |
| Hollowsoul Shredder | **Dimensional Shred** | Random-target hit → play near the pack to cleave them down _(Method-only)_ | raid-damage | ⚪ | all |
| Dreaded Voidwalker | **Shadow Bolt** | Random-target cast → spare interrupts _(Method-only)_ | interruptible-cast | ⚪ | all |
| Shadowrift Voidcaller (CC-immune) | **Call of the Void** | Spawns adds → tank picks them up _(Method-only)_ | kill-priority-add | 🔵 | tank |
| Shadowrift Voidcaller | **Consuming Shadows** | Heavy group damage → healing/defensives, or LoS to avoid entirely _(Method-only)_ | positional-gimmick; raid-damage | 🟠 | all |
| Unstable Voidling | **Void Eruption** | Death cast → stagger kills to avoid overwhelming the group _(Method-only)_ | balance-kill | 🟠 | all |
| Void Infuser | **Terror Wave** | Hard cast → interrupt every one _(Method-only)_ | interruptible-cast | 🟠 | all |
| Void Infuser | **Consuming Void** | Debuffs a random player → dispel, or defensive/CDs if too many _(Method-only)_ | dispel | 🔵 | healer |
| Devouring Tyrant (CC-immune) | **Devouring Strike** | Tank-target healing absorb → defensive + self-heal to chew the absorb _(Method-only)_ | heal-absorb; tank-buster | 🟠 | tank |
| Devouring Tyrant | **Void Bomb** | Random-target healing absorb → avoid cleaving allies, self-heal it off _(Method-only)_ | heal-absorb | 🟠 | all |

## Bosses

### Arcanotron Custos <!-- enc:2659 -->

**Hint:** soak the refuel orbs

| Ability | What it does | Do | Archetype | Tier | Role |
|---|---|---|---|---|---|
| Arcane Expulsion | AoE hit + knocks all players back; leaves a heavy-damage puddle (Arcane Residue) under the boss that persists ~2 min | Pre-heal; back to a wall/edge before it fires. Don't stand in the residue; tank steers boss to drop casts along the edge or over existing puddles to save floor | knockback | 🟠 | all |
| Ethereal Shackles | Roots 2 random players + periodic damage | Magic dispel / freedom it; immunity or self-dispel (e.g. Stoneform) works; defensive if it overlaps Expulsion | dispel | 🟠 | all |
| Repulsing Slam | Heavy arcane hit + knockback on the tank | Tank defensive; use terrain to stop the knockback | tank-buster; knockback | 🟠 | tank |
| Refueling Protocol | At 0 energy boss draws in Energy Orbs to refuel; boss takes 20% more damage this window | Burn cooldowns; loosely spread to soak Energy Orbs | soak; burn-window | 🔴 | all |
| Energy Orb / Arcane Empowerment | An Orb that reaches the boss grants Arcane Empowerment → group-wide AoE | Soak every Orb so none reach the boss | soak | 🔴 | all |
| Unstable Energy | Stacking DoT from soaking Orbs | Watch stacks; defensive if you soak several | raid-damage | 🟠 | all |

### Seranel Sunlash <!-- enc:2661 -->

**Hint:** step into the silence zone

| Ability | What it does | Do | Archetype | Tier | Role |
|---|---|---|---|---|---|
| Suppression Zone | Boss drops a zone under itself; standing in it clears Runic Mark and survives Wave of Silence, but silences/pacifies you for the duration | Step in to clear Runic Mark / survive Wave of Silence; time entry so you don't need to cast while inside | positional-gimmick | 🔵 | all |
| Runic Mark | Debuff inflicting moderate damage to nearby players | Spread so marks don't overlap, then step into the Suppression Zone to clear it; 2nd to clear takes a Null Reaction stack — use a personal and keep spacing to avoid combo chains | spread-out | 🟠 | all |
| Wave of Silence | At 100 energy: heavy damage + 8s silence/pacify to players outside a Suppression Zone | Step into the Suppression Zone just before the cast finishes | positional-gimmick | 🔴 | all |
| Hastening Ward | Buff: increases Seranel's attack speed + adds Arcane to melee | Purge it; otherwise tank uses a major defensive | purge-soothe; tank-buster | 🟠 | all |

### Gemellus <!-- enc:2660 -->

**Hint:** cleave the clones

| Ability | What it does | Do | Archetype | Tier | Role |
|---|---|---|---|---|---|
| Triplicate | At fight start and 50% HP, creates clones that drift around; all share health via Synaptic Nexus | Cleave the clones — shared HP. Below 50% every player incl. tank is targeted by a clone | kill-priority-add | 🔵 | all |
| Cosmic Sting | Heavy damage; leaves a persistent Void Secretions puddle under the target | Move the target out to drop the puddle at the edge; don't stand in it — it kills if you linger | ground-void-zone | 🟠 | all |
| Neural Link | Debuff linking you to a specific clone (arrow under your feet) | Run to and touch the linked clone to clear the debuff and strip the boss's shield | positional-gimmick | 🔵 | all |
| Astral Grasp | Pulls players toward their Gemellus; pull-in circles appear around all clones. The boss's hit range carries a heavy-damage Cosmic Radiation aura while active | Run from the pull-in circles; use movement speed to escape before entering hit range and the Cosmic Radiation aura | knockback | 🟠 | all |

### Degentrius <!-- enc:2662 -->

**Hint:** cover the pizza slices

Stationary boss — does not melee; hits via Entropy Blast wherever you are.

| Ability | What it does | Do | Archetype | Tier | Role |
|---|---|---|---|---|---|
| Void Torrent | Beam(s) that carve the arena into "pizza-slice" zones; contact = moderate damage + stun | Never touch the beams; keep group split across both sides | ground-void-zone | 🟠 | all |
| Unstable Void Essence | Bouncing ball that must be soaked; a missed catch stacks Void Destruction (raid-wide damage), and >1 stack usually wipes | Spread to cover each arena slice so someone is always under the ball on impact; every ball must be caught | soak | 🔴 | all |
| Hulking Fragment | Tank-targeted hit that can one-shot nearby players; applies Umbral Splinters Magic DoT and drops a Stygian Ichor pool | Tank mitigates and faces away from party to avoid cleaving. Healer dispels the DoT right after the hit; tank drops the Stygian Ichor away from where DPS stand — don't walk through it | tank-buster | 🔴 | tank; healer |
| Devouring Entropy | Debuffs random players with varying durations; creates Entropy Orbs on removal | Defensive if your timer is long; aim orbs where others can see them; healer major CDs | raid-damage | 🟠 | healer |
| Entropy Blast | Boss's ranged attack used regardless of your position (it never melees) | Keep healing through it; no melee to dodge | raid-damage | 🔵 | healer |
| Null Bomb | Tank mechanic: massive raid damage if not triggered by a player | Trigger it (tank) so it doesn't go off untouched | soak | 🔴 | tank |

## DPS notes (player is DPS)

- **Interrupts are the throughput tax here.** Polymorph (Arcane Magister), Pyroblast
  (Pyromancer, CC-immune), Terror Wave (Void Infuser, CC-immune) all want kicks; Arcane
  Bolt / Shadow Bolt take spare interrupts.
- **Arcanotron:** save burst for **Refueling Protocol** (boss takes 20% more damage);
  soak Energy Orbs but watch your Unstable Energy stacks.
- **Seranel:** you personally clear Runic Mark by stepping into the Suppression Zone, and
  you must be inside it before Wave of Silence finishes or you eat an 8s pacify.
- **Gemellus:** cleave all clones (shared HP). Touch your Neural Link clone promptly.
- **Degentrius:** own your slice for the Unstable Void Essence bounce — a missed soak
  (Void Destruction stack) is a group-killer. Spread for Devouring Entropy and place
  Entropy Orbs visibly.
- Grab the **Arcane Tome** (group 5% haste, 30 min, persists death) and drain the
  courtyard **Energy Crystals** for the temporary damage/healing buff.
