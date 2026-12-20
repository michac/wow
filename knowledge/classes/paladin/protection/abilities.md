---
title: Protection Paladin — Ability Inventory (Midnight)
patch: 12.1.7
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - knowledge/classes/paladin/protection/ability-inventory.tsv  # tier 1, generated from DB2 @ build 12.1.7.71586 — name/spellID/origin/cooldown floor
  - knowledge/_meta/patch-notes/12.1.md  # tier 1, Paladin ▶ Protection (12.1.5 and 12.1.7 made no Protection changes)
  - knowledge/classes/_abilities/reconcile-ledger.md  # tier 1 adjudication of this file's claims @ 12.0.7.67808
  - https://www.method.gg/guides/protection-paladin/playstyle-and-rotation  # tier 3, upd. 2026-07-09 (the `~` values)
  - https://www.icy-veins.com/wow/protection-paladin-pve-tank-rotation-cooldowns-abilities  # tier 3, 12.0.7 (the `~` values)
  - https://www.icy-veins.com/wow/protection-paladin-pve-tank-spell-summary  # tier 3, 12.0.7 (the `~` values)
  - knowledge/classes/paladin/protection/talents.md  # tier 1 talent tree (Blizzard API + wago @ 12.1.7.71586)
  - raw/wago/SpellName-12.1.7.71586.csv  # tier 1, spell-ID anchors @ build 12.1.7.71586
  - raw/wago/Spell-12.1.7.71586.csv  # tier 1, spell + aura description text @ build 12.1.7.71586
  - raw/wago/SpellEffect-12.1.7.71586.csv  # tier 1, effect/aura types + implicit targets @ build 12.1.7.71586
  - raw/wago/SpellMisc-12.1.7.71586.csv  # tier 1, DurationIndex @ build 12.1.7.71586
  - raw/wago/SpellDuration-12.1.7.71586.csv  # tier 1, aura durations @ build 12.1.7.71586
  - raw/wago/SpellCategory-12.1.7.71586.csv  # tier 1, Holy Armaments charges @ build 12.1.7.71586
  - raw/wago/CooldownSetSpell-12.1.7.71586.csv  # tier 1, Cooldown-Manager rows @ build 12.1.7.71586
  - raw/wago/CooldownSet-12.1.7.71586.csv  # tier 1, CooldownSetID -> ChrSpecialization @ build 12.1.7.71586
confidence: high
---

> Checked against 12.1.7 game data (build `12.1.7.71586`) and the 12.1 patch
> notes on 2026-12-19. `ability-inventory.tsv`, `talents.md` and `simc-apl.md`
> beside this file are generated and Tier 1: where this file and they disagree,
> **they win**. A `~` value below is a Tier-3 guide number from 12.0.7 that the
> generated data cannot settle (see "What the Tier-1 floor does and does not
> cover"). Absolute damage and healing numbers are omitted on purpose.


# Protection Paladin — abilities (Midnight)

## Overview

Protection Paladin is a plate melee tank built on the **Holy Power** resource
(0–5). Short-cooldown builders (Judgment, Blessed Hammer / Hammer of the
Righteous, Avenger's Shield) generate Holy Power in ones and twos; you spend it
in blocks of **3** on **Shield of the Righteous** (the mitigation button — armor
+ block/avoidance buff, off-GCD) or **Word of Glory** (a Holy-Power heal). The
active-mitigation loop is: never Holy-Power-cap, keep **Consecration** down under
you, and keep **Shield of the Righteous** rolling. The two hero trees fork the
kit: **Templar** turns **Divine Toll** into a **Hammer of Light** burst window
and layers **Shake the Heavens**; **Lightsmith** adds the **Holy
Armaments** buffs (**Sacred Weapon** / **Holy Bulwark**) via a rechargeable
charge system.

> **Midnight changes worth flagging (12.0.x):**
> - **Hammer of Wrath is no longer its own button** — it is now a *transform of
>   Judgment* that is only castable during **Avenging Wrath** (and, baseline, on
>   enemies below the execute threshold). During Wings, press Judgment and it
>   fires Hammer of Wrath. This simplifies the bar and shifts the Holy-Power
>   economy. @verify-ingame (exact charge/HP behaviour of the Judgment→HoW swap)
> - **Moment of Glory and Bastion of Light are gone**: neither has any row in
>   `ability-inventory.tsv` @ 12.1.7.71586.
> - **Eye of Tyr is unresolved.** Tier-3 guides say Midnight removed it, but the
>   inventory still lists it (`209202`, class-baseline, Paladin skill line 800)
>   for all three Paladin specs. That row has `AcquireMethod=3`, which carries
>   both dead Legion artifact rows and live class kit, so the data cannot say
>   which this is. Do not author it as a live button until the client settles it.
>   @verify-ingame

## Ability inventory

**`ability-inventory.tsv` in this directory is the Tier-1 floor** — canonical name, spellID,
origin and baseline cooldown are regenerated there from DB2 and are not duplicated here.
This file is the prose layer: what each button does for the active-mitigation loop. `~`
values below are guide-derived; `@verify-ingame` marks what Tier 1 could not settle.

> **What the Tier-1 floor does and does not cover.** A **bold `[T1]`** cooldown
> below was read straight out of `ability-inventory.tsv` (wago DB2 @ 12.1.7.71586).
> A `~` value was **not**: it is a Tier-3 guide number that the tsv could not
> settle, and it is kept on purpose. The tsv's `cooldown` column is
> `SpellCooldowns` at DifficultyID 0 — `max(RecoveryTime, CategoryRecoveryTime)` —
> which is the real cooldown for a normal button and is **wrong for a charge
> ability**, where it returns the GCD (Fire Blast 0.5s, Purifying Brew 1s). The
> recharge lives in `SpellCategory.ChargeRecoveryTime`, unreachable without
> breaking the build pin (`_abilities/reconcile-ledger.md` §5 G6). **So "the tsv
> wins" applies to the values it actually carries, not to every row** — 194 rows
> across the 40 files read 0 or sub-10s there and keep their `~` prose instead.
>
> Names this file asserts that **no** acquisition row reaches are catalogued in
> `../../_abilities/section-4-catalogue.md`; ones game data reaches indirectly are
> in `section-3-corroborated.md`. ⚠ Neither is a backlog — an entry there is
> researched when someone **asks**, never because it has sat there a while.

| Ability | Function | Resource | Cast / CD | Description |
|---|---|---|---|---|
| Shield of the Righteous | Rotational-spender (Defensive) | 3 Holy Power | Instant / off-GCD (no CD) | Core active mitigation. Deals Holy AoE damage in front and grants the SotR buff (armor + block/avoidance) for ~4.5s. Your primary Holy-Power sink; keep the buff rolling and never HP-cap. |
| Judgment | Rotational-builder | Generates Holy Power | Instant / ~6s (Crusader's Judgment adds a charge) | Ranged builder; applies Judgment debuff (Greater Judgment). **During Avenging Wrath it becomes Hammer of Wrath.** |
| Blessed Hammer | Rotational-builder | Generates 1 Holy Power | Instant / ~3 charges, ~4.5s recharge | Choice-node builder (vs Hammer of the Righteous). Throws hammers that damage and briefly reduce enemy damage. Default M+/AoE builder. |
| Hammer of the Righteous | Rotational-builder | Generates Holy Power | Instant / charges | Choice-node alternative to Blessed Hammer; melee builder, favored in some single-target/Templar setups (Blessed Assurance empowerment). |
| Avenger's Shield | Rotational-builder / Interrupt / Utility | Generates Holy Power (up to 3 w/ Glory of the Vanguard) | Instant, ranged / ~15s (reset by Grand Crusader) | Throws shield at up to 3 targets (more with Bulwark of Order/Soaring Shield), **interrupts and silences** the first for 3s, applies a small absorb. Grand Crusader procs reset it. |
| Consecration | Rotational / Utility | — | Instant / ~9s (or by charge) | Ground effect that deals Holy damage and enables/boosts several talents; stay standing in it. Refresh when it drops or when moving off it. The cast is **`26573`** (**12s** field) and the *"you are standing in it"* player buff is a separate spell, **`188370`** — see **Spell-ID anchors** below. |
| Hammer of Wrath | Rotational-builder (execute) | Generates Holy Power | Instant, ranged / usable during Avenging Wrath or on low-HP targets | Now a **Judgment transform** during Avenging Wrath; also usable baseline on enemies below the execute HP threshold. High-priority builder when available. |
| Divine Toll | Major cooldown / Rotational-builder | Generates Holy Power | Instant / **60s** `[T1]` | Casts Avenger's Shield at up to 5 nearby enemies, generating a burst of Holy Power. **Templar:** casting it grants **Hammer of Light** for a short window. Synced with the Avenging Wrath window. ⚠ The window's length is not in our data: the Light's Guidance tooltip in the inventory is the Retribution text (Wake of Ashes, 20 sec). |
| Hammer of Light | Rotational-spender (Templar) | 3 Holy Power | Instant / available for a short window after Divine Toll | Templar-only. Big Holy AoE nuke that replaces Divine Toll after it is cast; top priority while active. Sustains Shake the Heavens. 12.1: damage −33% for Protection. |
| Word of Glory | Rotational-spender (Self-heal) | 3 Holy Power | Instant / no CD | Holy-Power heal scaling with missing health; **free/empowered with Shining Light** procs (and, for Templar, cheaper with Shake the Heavens active). |
| Sacred Weapon | Utility buff (Lightsmith) | Holy Armaments charge | Instant / rechargeable charges | Lightsmith armament: a weapon buff that adds Holy damage/healing. The cast is **`432472`**; the buff it applies is **`432502`** and lasts **20s** *[Tier 1: `SpellMisc` → `SpellDuration` @ 12.1.7.71586]* — see **Spell-ID anchors** below. ⚠ **The buff cannot be refreshed before it drops.** Both armaments share charge category 2220
and the cast alternates, so two charges — **120s** — separate one Sacred Weapon from the next,
against a **20s** buff. It is down for at least 100s in between, which makes simc's
`buff.sacred_weapon.remains<6|!buff.sacred_weapon.up` guard a tautology on that rung. **Not a talent of its own [T1]** — the tree node is **Holy Armaments**, which alternates this with Holy Bulwark (the tsv carries the `Holy Bulwark ⇄ Holy Armaments` alias). |
| Holy Bulwark | Defensive (Lightsmith) | Holy Armaments charge | Instant / rechargeable charges | Lightsmith armament: a personal absorb shield. Shares the Holy Armaments charge pool with Sacred Weapon; spend outside the Wings window. Same acquisition point as Sacred Weapon [T1]. |
| **Holy Armaments** | Major cooldown / armament source (Lightsmith) | — | Instant / **2 charges, 60s recharge** *[Tier 1: `SpellCategory` 2220 "Class - Paladin - Lightsmith - Holy Armaments", `MaxCharges=2 ChargeRecoveryTime=60000` @ 12.1.7.71586]* | **The acquisition point for both armaments** — the Lightsmith tree node itself (432459 `talent-active`, hero subtree Lightsmith, node 95234) *[Tier 1]*. Each cast alternates between **Sacred Weapon** and **Holy Bulwark**, which is why neither of those has a row of its own in `ability-inventory.tsv`. The tsv carries this entry under the `Holy Bulwark ⇄ Holy Armaments` alias; one trait entry, two names, not a conflict. |
| Avenging Wrath | Major cooldown (offensive) | — | Instant / **120s** `[T1]` (60s with Righteous Protector, which also cuts its duration 40%) | "Wings." For Protection, **+10% damage and healing and +10% critical strike** (12.1 notes; the generic tooltip in the tsv still reads 20%). Converts Judgment to Hammer of Wrath. **Its own talent node (spec 6,18), not a choice with Sentinel** — but talenting Sentinel replaces this button. |
| Sentinel | Major cooldown (defensive) | — | Instant / **120s** `[T1]` (60s with Righteous Protector) | Separate talent node (spec 10,18). **Replaces the Avenging Wrath button** when talented. 15 stacks of Divine Resolve, each +1% maximum health and −2% damage taken, for 20s; stacks start falling off after 5s, slowed by spending Holy Power `[T1 tooltip]`. 12.1: inherits Avenging Wrath's critical strike bonus. |
| Ardent Defender | Defensive | — | Instant / **90s** `[T1]` | **30% damage reduction for 12s** `[T1 tooltip]`; while active, the next hit that would kill you instead leaves you at 20% maximum health. **Improved Ardent Defender** (12.1 redesign) adds +20% maximum health while it is active and no longer ends it when the cheat-death fires. Shortest-CD major wall. |
| Guardian of Ancient Kings | Major defensive | — | Instant / see note | **50% damage reduction for 8s** `[T1 tooltip]`; a second charge is possible via Empyrean Authority. 12.1 gave it "an 8 second initial cooldown", which is the `cd=8` the tsv reads; the full cooldown after that is not in our data. @verify-ingame |
| Divine Shield | ⚠ Defensive (immunity) — **NOT a tank cooldown without Final Stand** | — | Instant / ~5 min | Full immunity for 8s. With **Final Stand** it also taunts nearby enemies (keeps aggro instead of dropping it). Drops threat otherwise. |
| Lay on Hands | Defensive (emergency heal) | — | Instant / ~10 min | Heals the target to full (self or ally). Emergency button. |
| Blessing of Freedom | Utility (movement) | — | Instant / ~25s | Removes and grants immunity to movement-impairing effects for a short time. |
| Blessing of Protection | ⚠ Defensive (external) — **threat drop; not a self-save for a tank** | — | Instant / ~5 min | Physical-damage immunity on an ally (or self); causes a threat drop without Hand of Reckoning follow-up. |
| Blessing of Spellwarding | Defensive (external) | — | Instant / ~3 min | Class-tree choice with Uther's Counsel (class 5,17): magic-damage immunity for 10s, no threat concern; **shares a cooldown with Blessing of Protection** `[T1 tooltip]`. Usable on self as a magic wall. |
| Blessing of Sacrifice | Defensive (external) | — | Instant / **120s** `[T1]` | Redirects a portion of an ally's incoming damage to you; core cooldown for guarding a co-tank or squishy. |
| Divine Steed | Movement | — | Instant / 2 charges (Cavalier) | Temporary mounted speed boost; two charges with Cavalier for chaining gaps. |
| Hand of Reckoning | Taunt | — | Instant, ranged / ~8s | Single-target taunt; forces the enemy to attack you. |
| Rebuke | Interrupt | — | Instant / ~15s | Melee kick; interrupts a spellcast. Your on-demand interrupt (Avenger's Shield is the ranged one). |
| Hammer of Justice | CC (stun) | — | Instant / **45s** `[T1]` / Fist of Justice) | Ranged stun. |
| Blinding Light | CC (disorient) | — | Instant / ~90s | AoE disorient around you. |
| Turn Evil | CC (fear) | — | Cast / ~15s | Fears an Undead/Demon/Aberration target (instant with Wrench Evil). |
| Cleanse Toxins | Dispel | — | Instant / ~8s | Removes Poison and Disease from an ally. |
| Flash of Light | Utility (heal) | Mana | ~1.5s cast / — | Mana heal cast; slow off-Holy-Power topping tool. |
| Intercession | Utility (combat rez) | Mana | Cast / **600s** `[T1]` | Battle resurrection (in-combat rez). |
| Redemption | Utility (rez) | Mana | Cast / — | Out-of-combat resurrection. |
| Rite of Sanctification | Utility buff (Lightsmith) | — | Cast (precombat) / — | Lightsmith raid buff (choice with Rite of Adjuration); set before pull. |
| Devotion Aura | Passive/Utility (aura) | — | Instant / — | Group armor aura; set-and-forget (one aura active). |
| Crusader Aura | Passive/Utility (aura) | — | Instant / — | Mounted movement-speed aura; travel only. |
| Guardian's/Empyrean absorbs (Bulwark of Order) | Passive | — | — | Avenger's Shield grants an absorb shield (Bulwark of Order); part of the passive EHP layer. |

> Auras are mutually exclusive (one active at a time) — Devotion is the default and
> Crusader is travel-only. There is **no Concentration Aura to swap to** (see the
> reconciliation notes).

## Reconciliation notes — Tier 1 @ 12.0.7.67808, rechecked @ 12.1.7.71586

- **Concentration Aura is not acquirable** (still no row at 12.1.7.71586) and the row is deleted: no spell of
  that name attaches to a trait node, skill line, `SpecializationSpells` or `PvpTalent` row.
  `Devotion Aura` is still on the Paladin skill line and `Aura Mastery` /
  `Auras of the Resolute` are still on tree **790**, so the aura system survives — this aura
  does not. The old "swap to Concentration on interrupt fights" advice is dead; plan
  silence-heavy pulls without it.
- **Sacred Weapon is an output of Holy Armaments, not a talent** — no spell named Sacred
  Weapon has an acquisition row at all. The rows above are re-anchored to Holy Armaments
  (live tree 790, Lightsmith subtree).

## Spell-ID anchors — Tier 1 @ build 12.1.7.71586

Which spell id a display should bind when a name maps to several ids. Everything
below is read from wago DB2 at build **12.1.7.71586** — `SpellName`, `Spell`
(description + aura-description text), `SpellEffect`, `SpellMisc` →
`SpellDuration`, and `CooldownSetSpell` → `CooldownSet`.

### Consecration — the player aura is `188370`

Four ids carry the Consecration flow and exactly one of them is the *"you are
standing in your own Consecration"* **player buff**.

| ID | What it is | Evidence |
|---|---|---|
| `26573` | **The cast.** `SpellEffect` idx1 `Effect=179` (create area-trigger) `EffectMiscValue_0=4488`; idx2 `Effect=28` (summon). `SpellMisc.DurationIndex=29` → `SpellDuration.Duration=12000` — the **12s field**. Also the only Consecration row in the Protection Cooldown-Manager set: `CooldownSetSpell` at `CooldownSetID=637` (`CooldownSet.ChrSpecialization=66`) carries `SpellID=26573` twice, `Category=0 OrderIndex=33` and `Category=3 OrderIndex=24`. |
| `81297` | **The periodic damage inside the field.** `SpellEffect` idx0 `Effect=2` (school damage), `ImplicitTarget_0=87` (destination/area), `EffectRadiusIndex_1=14`. Its `Spell.Description_lang` is *"Deals $s1 Holy damage every $26573t1 sec to enemies within $A1 yards."* — a damage spell, not the cast and not an aura. |
| **`188370`** | ✅ **The player aura — bind this.** All three `SpellEffect` rows are `Effect=6` (apply aura) with `ImplicitTarget_0=1` (**caster**): `EffectAura=4`, `EffectAura=108`, and `EffectAura=87 EffectMiscValue_0=127` (damage-taken percent, all schools). `Spell.AuraDescription_lang` ends `$?!s53595&$w3=0[Standing in Consecration.][]`. `SpellMisc.DurationIndex=21` → `SpellDuration.Duration=-1`. |
| `204242` | **The enemy debuff, not a player buff.** `Effect=6` on `ImplicitTarget_0=6` (**target enemy**) with `EffectAura=33` (movement-speed decrease); `SpellMisc.DurationIndex=29` → `Duration=12000`. `Spell.Description_lang` is `$@spelldesc204054` and the aura text reads *"Taking Holy damage every $26573t1 sec$?$w2<0[ and movement speed reduced by $w2%.][.]"* — i.e. this is the **Consecrated Ground** (`204054`) snare on the enemies inside the field. |

Cross-check: **Strength of Conviction** (`379008`) is `Effect=6 EffectAura=107`
(add flat modifier) with `EffectTriggerSpell=188370` — the Protection talent that
deepens the damage-taken reduction points at exactly this aura, which no other
candidate id carries.

⚠ **`188370` has `Duration=-1`**, so a *remaining time* readout cannot come from
the player buff — it is present-or-absent for as long as you stand in the field.
The 12s clock belongs to the cast (`26573`).

### Sacred Weapon — the buff is `432502`

Five ids in `SpellName` are named "Sacred Weapon".

| ID | What it is | Evidence |
|---|---|---|
| `432472` | **The armament cast.** `SpellEffect` idx0 `Effect=32` (trigger missile) `EffectTriggerSpell=432502`; idx1 `Effect=30` (energize) `EffectMiscValue_0=9` (Holy Power) `EffectBasePointsF=3`. `SpellMisc.DurationIndex=0` — the cast itself has no duration. Description: *"Will the Light to coalesce and become manifest as a Holy Armament, wielded by your target."* |
| **`432502`** | ✅ **The applied buff — bind this.** The only "Sacred Weapon" id with any `Effect=6` (apply aura) rows: five of them, every one at `ImplicitTarget_0=21` (**target ally**), including `EffectAura=468 EffectTriggerSpell=469703` (*Tempered in Battle*) — the proc engine rides this aura. `SpellMisc.DurationIndex=18` → `SpellDuration.Duration=20000` (**20s**), and the description ends *"Lasts $d."* This is the aura whose life a "plenty left" band rides. |
| `432616` | **The damage side of the proc.** `Effect=2` (school damage) at `ImplicitTarget_0=53` (destination at target enemy), `EffectRadiusIndex_1=14`. Its description is `$@spelldesc432502` — it is described *by* the buff, and `432502`'s own text spends `$432616s1` / `$432616s2` for the proc's numbers. |
| `441590` | **The healing side of the same proc.** `Effect=10` (heal) at `ImplicitTarget_0=132`, plus an `Effect=3` dummy. Also `$@spelldesc432502`. |
| `432757` | **Name residue on the armament pairing.** One `Effect=3` (dummy) row, no aura, no duration — and its description is `$@spelldesc432459`, i.e. it renders **Holy Bulwark**'s text under the Sacred Weapon name. Not a button and not a buff. |

**This agrees with the "no Cooldown-Manager row" finding.** Filtering
`CooldownSetSpell` on an exact `SpellID` match for
`{432472, 432502, 432616, 432757, 441590}` returns **zero rows**
*[searched 2026-12-19: `CooldownSetSpell` DB2 @ 12.1.7.71586, all rows, exact
`SpellID` column match — not a substring grep]*. The Protection set
(`CooldownSetID=637`) carries **`432459` Holy Bulwark** at `Category=0
OrderIndex=23` and nothing else from the armament pair; the Holy set
(`CooldownSetID=1164`, `ChrSpecialization=65`) carries the same id at
`OrderIndex=46`. The swap that puts Sacred Weapon on that row is
`1289892` *Holy Armaments*: `Effect=6 EffectAura=332` (action-bar override) with
`EffectTriggerSpell=432459` and `EffectBasePointsF=432459`.


## Changelog

- **2026-12-19** — re-checked for 12.1.7 and the 12.0.7 banner removed. Rewrote
  the rows 12.1 had made wrong: Avenging Wrath (+10% / +10% crit, and a separate
  node from Sentinel, not a choice), Sentinel, Ardent Defender (30% for 12s, 90s,
  from the tooltip), Guardian of Ancient Kings (the 8s initial cooldown). Eye of
  Tyr moved from "removed" to unresolved, since the inventory still lists it.
  Dropped the 12-second Hammer of Light window, which no current data supports.
  Spell-ID anchors re-read at 12.1.7.71586: every cited DB2 row is identical to
  12.1.0.69214.
