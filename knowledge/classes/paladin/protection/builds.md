---
title: Protection Paladin — Talents & Builds (Midnight)
patch: 12.1.7
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - knowledge/_meta/patch-notes/12.1.md  # tier 1, verbatim 12.1 notes + hotfixes, Paladin ▶ Protection blocks
  - knowledge/_meta/patch-notes/12.1.5.md  # tier 1, no Protection changes
  - knowledge/_meta/patch-notes/12.1.7.md  # tier 1, no Protection changes
  - knowledge/classes/paladin/protection/talents.md  # tier 1 tree structure (Blizzard API + wago @ 12.1.7.71586)
  - knowledge/classes/paladin/protection/ability-inventory.tsv  # tier 1 @ 12.1.7.71586 (hero_tree + live tooltips)
  - knowledge/classes/paladin/protection/simc-apl.md  # tier 1, simc APL, commit 8f78e1e (2026-09-25)
  - https://www.method.gg/guides/protection-paladin/talents  # tier 3, "Patch 12.1.7", last updated 2026-12-02
  - https://www.icy-veins.com/wow/protection-paladin-midnight-guide  # tier 3, 12.0.7 (hero-tree descriptions only)
  - https://maxroll.gg/wow/class-guides/protection-paladin-raid-guide  # tier 3, 12.0.7 (hero-tree descriptions only)
confidence: medium
---

# Protection Paladin — talents & builds (Midnight, 12.1.7)

Layer this over `talents.md` / `talents.json` (the full Tier-1 tree). This file
is the **narrative**: which hero tree, which loadout, and why.

⚠ **The priority list is not here.** `simc-apl.md` in this directory is the
Tier-1 12.1 priority source (simc commit `8f78e1e`, 2026-09-25). Nothing below
states or reorders a rotation priority — read that file instead.

## Hero tree

**The pick is Lightsmith, for Mythic+ and for raid.**

**How strong that is, plainly:** it rests on **method.gg — Tier 3, "Patch
12.1.7", last updated 2026-12-02**, which recommends Lightsmith in both content
types and says Templar players can "simply swap hero specs and use the same
build". That is a current Season-2 guide, but it is still one Tier-3 opinion: no
Tier-1 or Tier-2 source in this repo (logs, Archon splits, a profileset sim)
ranks the two hero trees against each other.

**What the APL does and does not settle.** `simc-apl.md` is Tier 1 and
current, but it is written for **both** hero trees and so cannot pick between
them: the two `holy_armaments` rungs (precombat, `if=next_armament=holy_bulwark`;
default, timed to Avenging Wrath) are **Lightsmith**, while the `hammer_of_light`
rung and the `buff.undisputed_ruling` condition are **Templar** *(Undisputed
Ruling = Templar node, `talents.md` Hero: Templar 4,23)*. It carries **no
profileset results and no `talents=` string** — it is a priority list, not a
comparison — so it is not evidence for either tree.

**Reopening condition.** Warcraft Logs / Archon hero-tree splits or a
profileset sim putting **Templar** ahead in either content type overrides this
line.

The two trees, for context:

- **Lightsmith — Mythic+ / dungeons.** Adds the **Holy Armaments** system
  (**Sacred Weapon** damage buff + **Holy Bulwark** absorb, 15% max-health shield
  +2% every 2s for 20s, generating 3 Holy Power *[T1 tooltip @ 12.1.7.71586]*),
  the **Rite of Sanctification / Rite of Adjuration** choice, and
  **Blessing of the Forge** as the capstone. Absorb-heavy and forgiving.
- **Templar — the swap-in alternative.** Converts **Divine Toll** into a
  **Hammer of Light** burst button and layers **Shake the Heavens**, extended by
  **Higher Calling**. In 12.0.7 it was the raid / single-target pick; 12.1 cut
  **Hammer of Light −33%** and **Empyrean Hammer −33%** *[T1 12.1 notes]*, and
  Method's 12.1.7 guide no longer recommends it for raid.

## What 12.1.x changed for this spec

*All from `knowledge/_meta/patch-notes/12.1.md`, Paladin ▶ Protection (Tier 1).
**12.1.5 and 12.1.7 made no Protection changes** (`12.1.5.md`, `12.1.7.md`), and
the talent tree is unchanged from 12.1.0 to 12.1.7.71586.*

- **Hotfix tuning after launch, all damage increases:** **Sep 1** — Blaze of
  Glory +150%, Consecration +30%, Divine Guidance +30% (developers' note: to keep
  up with other tanks, "especially in dungeons"). **Sep 22** — all ability damage
  +6% (not PvP).

- **Power moved out of cooldown windows into baseline throughput** — the
  developers' note says so outright, and the numbers follow it: **Judgment
  +51%**, **Consecration +100%**, **Shield of the Righteous +150%**, **Hammer of
  the Righteous +50%**, **Avenger's Shield +30%**, **Lesser Weapon +50%**;
  against **Hammer of Light −33%**, **Empyrean Hammer −33%**, **Hammer and Anvil
  −20%**, **Bulwark of Righteous Fury 10%/stack (was 20%)**, **Divine Exaction's
  Divine Toll 80% (was 150%)**. ⚠ **Do not frame this spec as burst-window-shaped
  any more** — that framing described 12.0.7.
- **Avenging Wrath now gives +10% damage and healing and +10% critical strike**
  (was +20% damage/healing). ⚠ The **12.1.7.71586 spell tooltip in
  `ability-inventory.tsv` still reads 20%** for all three — that is the generic
  spell text without the Protection aura; the per-spec patch note is Tier 1 and
  wins.
- **Sanctified Wrath has been removed.** *(Verified absent from `talents.json` /
  `talents.md` / `ability-inventory.tsv` — nothing in this file ever referenced
  it.)*
- **Many talents have changed position in the talent tree.** Every position and
  pairing below was re-read off `talents.md` @ 12.1.7.71586; older prose about
  pathing is not trustworthy.
- **Guardian of Ancient Kings now has an 8 second initial cooldown.** This is a
  two-stage cooldown — our tooling reporting **`cd=8`** (`ability-inventory.tsv`)
  instead of 180s is **correct data, not a bug**.
- **Sentinel duration increased to 20 seconds** and it **now inherits Avenging
  Wrath's critical strike bonus**; **Righteous Protector** reduces its cooldown
  too *(see below)*.
- **Improved Ardent Defender redesigned** — now +20% maximum health while active,
  and it no longer cancels when fatal damage is sustained (a debuff marks that it
  did).
- **Seal of Reprisal redesigned** — Blessed Hammer / Crusader Strike now makes
  enemies deal **10% less damage to you for 8s**.
- **Bulwark of Order absorb raised to 75%** of Avenger's Shield damage (was 60%).
- **New talent: Blessed Word** — Word of Glory can no longer crit; its healing is
  increased by your crit chance and 80% of overhealing becomes an absorb. It is
  the **choice partner of Valiant Crusade** (spec 4,16).
- **Lightsmith's changes:** **Blessed Assurance now +100%** (was +200%) to the
  next Blessed Hammer / Hammer of the Righteous; **Divine Guidance redesigned**;
  **Masterwork updated**; **Sacred Weapon and Holy Bulwark now extend their
  duration when reapplied by the same caster**; **Reflection of Radiance's
  activation chance significantly reduced**; Rite of Adjuration healing +25%.

## Class + spec tree — the load-bearing talents

*Positions and choice pairings from `talents.md` @ 12.1.7.71586 (Tier 1).*

- **Righteous Protector** (spec 11,21) — **Avenging Wrath *and Sentinel* have 50%
  reduced cooldown and 40% reduced duration** *[T1 tooltip @ 12.1.7.71586]*. This
  is what makes the short-Wings cadence possible, and it is also what pays for
  Sentinel. Near-mandatory.
- **Solace / Instrument of the Divine** (spec 6,20, **choice**) — Instrument lets
  Shield of the Righteous consume up to 2 extra Holy Power for +50% damage per
  extra point; Solace makes Consecration heal you for 375% of its damage (raised
  from 300% in 12.1). With SotR at +150% baseline, this choice is worth re-testing
  rather than assumed.
- **Grand Crusader** (spec 4,18) + **Bulwark of Order** (spec 6,17) — Avenger's
  Shield resets (15% on avoid / Crusader Strike) and a 75%-of-damage absorb.
- **Improved Ardent Defender / Seal of Reprisal** (spec 7,18, **choice**) — ⚠ this
  pairing changed: Improved Ardent Defender is **no longer paired with Blessing of
  Spellwarding**, and both halves were redesigned in 12.1 (above). Big personal
  cooldown vs a constant 10% damage-taken reduction.
- **Blessing of Spellwarding / Uther's Counsel** (class 5,17, **choice**) — the
  magic-immunity wall now sits here.
- **Avenging Wrath** (spec 6,18) and **Sentinel** (spec 10,18) are **separate
  nodes** — not a choice pair, so both can be talented and each costs its own
  point. ⚠ **But taking Sentinel REPLACES the Avenging Wrath button**: the live
  12.1 client prints *"Replaced by Sentinel"* on the Avenging Wrath talent
  tooltip *[T1: in-client tooltip, 2026-08-31]*. Two nodes, one button. The
  developers' note that 12.1 "reduce[s] the opportunity cost associated with
  taking Sentinel" is about the **point cost**, not about keeping both buttons —
  reading it as the latter is the error this line replaces.
  **So a Protection paladin with Sentinel talented has no Avenging Wrath button**,
  and anything keyed to Avenging Wrath — including the simc APL's top rung, which
  never mentions Sentinel — describes a build they are not playing.
- **Sanctified Plates** (class 6,6) / **Holy Aegis** (class 8,2) / **Faith's
  Armor** (class 10,1) — passive mitigation floor.
- **Consecration in Flame** (spec 7,21) / **Sanctuary** (spec 8,20) /
  **Consecrated Ground** (class 7,7) — reward staying in Consecration; bigger
  after the +100% Consecration retune.
- **Final Stand** (spec 11,19) — makes Divine Shield also **taunt**; situational.
- **Valiant Crusade / Blessed Word** (spec 4,16, **choice**) — Blessed Word is the
  new 12.1 option; Valiant Crusade no longer cancels on death.

## Hero-tree specifics

**Lightsmith** — the Holy Armaments loop:
- **Holy Armaments** (7,11) grants alternating **Holy Bulwark / Sacred Weapon**
  charges. ⚠ 12.1: reapplying either **by the same caster extends its duration**
  rather than clipping it.
- **Rite of Sanctification / Rite of Adjuration** (8,9, choice) — Sanctification
  is +5% armor / +2% primary for an hour; Adjuration is the healing option
  (+25% in 12.1).
- **Divine Guidance / Blessed Assurance** (8,11, choice) — ⚠ **this is a
  Lightsmith hero choice, not a spec-tree one**, and both halves changed in 12.1.
  **Divine Guidance** (redesigned): each Holy Power ability cast makes your next
  Consecration deal immediate Holy damage split across all enemies, healing up to
  3 nearby allies for 30% of it — the old "5-stack → empowered
  Consecration/Shield of the Righteous" description is dead, though the stacking
  buff itself still exists (`simc-apl.md` reads it). **Blessed Assurance** is now
  **+100%** (was +200%) to the next Blessed Hammer / Hammer of the Righteous.
- **Masterwork** (8,12) — 12.1: after a Holy Armament, your next **3** casts of
  Hammer of the Righteous / Blessed Hammer / Crusader Strike bestow a **Lesser
  Armament** of the same kind on a nearby ally. **Lesser Weapon damage +50%.**
- **Solidarity** (8,10) — bestowing an Armament on an ally also gives you its
  benefit, and vice versa.
- **Hammer and Anvil** (9,12) — Judgment crits heal up to 5 injured allies
  (damage **−20%** in 12.1).
- **Reflection of Radiance** (10,11) — ⚠ **re-check before building around it.**
  Its 12.1 tooltip reads "chance to gain **Awakening**" when Holy Bulwark absorbs
  or Sacred Weapon acts, and 12.1 "significantly reduced" that chance. The
  12.0.7 claim that it feeds extra **Grand Crusader** procs / Avenger's Shields
  is **not what the live tooltip says**, and **Awakening does not appear anywhere
  in Protection's 12.1 ability inventory**, so what it actually grants this spec
  is **unverified**. @verify-ingame
- **Blessing of the Forge** (11,11) capstone — Avenging Wrath summons an extra
  Sacred Weapon which echoes your Holy Power abilities during Wings.

**Templar** — the Divine Toll → Hammer of Light loop:
- **Light's Guidance** (1,23) / **Light's Judicator** (3,24) wire Hammer of Light
  onto Divine Toll.
- **Shake the Heavens** (2,22) upkeep is the skill test; **Higher Calling** (3,22)
  extends it.
- **Undisputed Ruling** (4,23), **Endless Wrath / Sanctification** (4,21),
  **Hammerfall** (4,22), **Wrathful Descent** (2,23) shape the burst;
  **Light's Deliverance** (5,23) is the capstone.
- **Divine Exaction / Seal of the Templar** (4,24, choice) — Divine Exaction's
  Divine Toll effectiveness was cut to **80%** (was 150%) in 12.1.

## Build variants

*Tier 3: method.gg, "Patch 12.1.7", last updated 2026-12-02. Both builds are
Lightsmith. Every talent named below was checked against `talents.md` @
12.1.7.71586 and exists at the position given.*

- **Mythic+ (Lightsmith):**
  - **Blessed Hammer** over Hammer of the Righteous (spec 3,19): "the default
    talent in this choice node".
  - **Divine Guidance** over Blessed Assurance (Lightsmith 8,11): "the default
    choice in M+".
  - **Punishment** (class 6,7): "an extremely important node in M+".
  - **Imbued Shield** over Redoubt (spec 4,20) in general; **Redoubt** in
    dungeons with very little magic damage.
  - **Divine Resonance** (class 7,4): "very good value" in M+.
  - **Instrument of the Divine** (spec 6,20): "a solid damage option if other
    defensive talents aren't needed".
- **Raid (Lightsmith):**
  - **Blessed Assurance** with **Hammer of the Righteous**, the pairing Method
    says is "often used in raid". Blessed Hammer still carries "significantly
    more defensive upside".
  - **Consecration in Flame** (spec 7,21) can be bought by dropping Bulwark of
    Order and either Seal of Reprisal or Light of the Titans.
  - **Sweeping Verdict** over Adjudication (spec 11,15) on cleave encounters.
  - Spellwarding, Redoubt / Imbued Shield, Searing Sunlight and Blessed Word are
    the flex points, adjusted per fight.
- **Templar:** Method's advice is the same builds with the hero tree swapped.
- **Both:** Righteous Protector is what makes **Sentinel** available "more
  frequently, which is very nice in both M+ and Raid". Sentinel replaces the
  Avenging Wrath button (see above).

Method does not state a pick for Solace, Improved Ardent Defender vs Seal of
Reprisal, Valiant Crusade vs Blessed Word, or Rite of Sanctification vs
Adjuration. Read those off the import strings below.

## Talent strings (reference only)

From method.gg, "Patch 12.1.7", 2026-12-02 (Tier 3):

- **Lightsmith, Mythic+:**
  ```
  CIEAAAAAAAAAAAAAAAAAAAAAAsZsNLjZMzMzMLLjxYWmlZMAADAAAAAAaamZZmxMDzMbtBgBGwAbAAAEgZmltlWmZsYbBDAYGGDAmZAwMDyYB
  ```
- **Lightsmith, raid:**
  ```
  CIEAAAAAAAAAAAAAAAAAAAAAAsNDzyMzYmZmx2yYMLzithBAYAAAAAAQamZZmxMzYMbtBgBMwMYDAAgAMzsst0yMjFbbYAwYGGAwMDAmZQGL
  ```

These are current-patch strings, but they have not been imported here. The
simc APL source carries no `talents=` string, so there is still no Tier-1 12.1
loadout in this repo. Confirm the hero tree and the choice nodes on import.
@verify-ingame

## TODO

- [ ] Re-sim the ST/AoE hero-tree gap on 12.1.7 (profilesets), or pull Archon
      hero-tree splits. Either is what would turn the Lightsmith pick above from
      Tier 3 into measured.
- [ ] Resolve what **Reflection of Radiance**'s "Awakening" grants Protection.

## Changelog

- **2026-12-19** — re-checked for 12.1.7. The hero-tree pick, the build variants
  and the import strings now come from Method's 12.1.7 guide (2026-12-02), which
  recommends Lightsmith for raid as well as M+; the 12.0.7 Templar-for-raid
  advice and the 12.0.7 SimC string are gone. Corrected the APL claim (two
  `holy_armaments` rungs, not three) and added the Sep 1 / Sep 22 hotfix tuning.
  Tooltip and position citations re-read at 12.1.7.71586; none changed.

- **2026-08-31** — **corrected the Avenging Wrath / Sentinel claim, which was
  wrong in a way that produced wrong advice.** The 2026-08-23 pass fixed a real
  12.0.7 error (they are not a choice *node*) and overshot into implying you keep
  both buttons. The client says **"Replaced by Sentinel"**. Rewritten above.
  ⚠ Consequence worth carrying: **Sentinel has no `CooldownSetSpell` row of its
  own** in this spec's inventory, so it can only reach the Cooldown Manager as an
  **override on Avenging Wrath's row** — the same shape as Sacred Weapon riding
  Holy Bulwark. Not yet confirmed against an exhaustive every-set DB2 sweep.

- **2026-08-23** — brought to 12.1. Corrected four claims that were wrong even
  before 12.1 or were invalidated by it: Divine Guidance / Blessed Assurance are
  a **Lightsmith hero** choice (was filed under the spec tree) and Divine
  Guidance was redesigned; Improved Ardent Defender pairs with **Seal of
  Reprisal**, not Blessing of Spellwarding; Avenging Wrath and Sentinel are
  **separate nodes**, not a choice pair; Reflection of Radiance grants
  **Awakening**, not Grand Crusader procs. Removed the burst-window framing
  (12.1 moved power into baseline throughput) and the blanket
  "NOT RE-VERIFIED FOR 12.1" banner, replaced by per-claim warnings.
