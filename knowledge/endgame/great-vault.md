---
title: Great Vault — Midnight Season 2 (12.1)
patch: 12.1
fetched: 2026-08-11
reviewed: 2026-09-15
sources:
  - https://worldofwarcraft.com/en-us/news/24293281   # 12.1 Curse of Ula'tek content update notes (Tier 1)
  - https://us.forums.blizzard.com/en/wow/posts/29833350  # S1 ending / S2 pre-season details (Tier 1)
  - https://worldofwarcraft.com/en-us/news/24295085   # Lairs preview — S2 track ↔ ilvl anchors (Tier 1)
  - https://conquestcapped.com/guides/wow/midnight-mythic-plus-season-2/  # S2 M+ vault table (Tier 3, upd. 2026-08-02)
  - https://www.icy-veins.com/wow/great-vault-guide   # slot unlock thresholds (Tier 3)
  - https://www.icy-veins.com/wow/midnight-mythic-season-1-guide  # S1 table (historical)
  - IN-GAME 2026-09-08 (Encomplete) — Voidcore rolls work in Mythic+ and Delves; the 12.1 notes name neither
  - IN-GAME 2026-09-15 (user, vault UI) — 3 rows bottom-to-top world/dungeon/raid; two concession items paying tokens or a Nebulous Voidcore
  - raw/addon-research/wow-ui-source/Interface/AddOns/Blizzard_WeeklyRewards/Blizzard_WeeklyRewards.{lua,xml}  # Enum.WeeklyRewardChestThresholdType.Concession, ConcessionFrame1/2 (Tier 1, Blizzard UI source)
confidence: medium
---

# Great Vault (Midnight Season 2)

Weekly gear chest in the capital; slots unlock from last week's activity.
Open it after reset, before doing anything else.

## ⚠ Read this first — the vault is mid-season-transition right now

12.1 went live **2026-08-11**, but **Season 2 does not open until 2026-08-18**.
The week in between is an official **pre-season week**, and the vault behaves
differently in it (Tier 1, S1-ending blue post):

- **The vault you open the week of Aug 11 pays out on your *final Season 1
  week* activity** — S1 rows, S1 tracks, S1 item levels. Nothing about 12.1's
  new reward rules applies to it.
- **Season 2 vault credit starts accruing during the pre-season week.** What you
  do Aug 11–17 fills the panes you will **claim on Aug 18**.
- So this week: do the activities, but judge the *offered* items by the Season 1
  tables below (kept as history), not by the Season 2 ones.

Everything in the "Season 2 rules" section is **effective with the first S2
vault (claimable 2026-08-18)** unless the row says otherwise.

## Slot unlock counts (verified in-game 2026-06-03, re-confirmed 2026-09-15)

Unchanged in 12.1 — the thresholds are the same, only the qualifying content
rolled to Season 2:

**There are exactly THREE reward rows.** In the vault UI they run, **bottom to
top: world, dungeon, raid** (user-confirmed in game 2026-09-15). Anything the
`/ps` dump reports beyond those three is a *concession*, not a row — see below.

- **Raids**: defeat 2 / 4 / 6 Midnight Season 2 bosses
- **Dungeons**: complete 1 / 4 / 8 Heroic, Mythic, or Timewalking dungeons
- **World**: complete 2 / 4 / 8 world activities (Delves, Prey, Ritual Sites,
  world activities)

**Re-confirmed live 2026-09-15**, from all four characters' `/ps` dumps. These
numbers are unchanged from Season 1 and are the long-standing vault thresholds.

**The `/ps` dump's row labels are correct from PlannerState v0.9.0 (schema 11)
onward.** Before that the addon's `VAULT_TYPE` map was wrong for every row — it
called the dungeon row "raid", the raid row "world" and the world row "dungeon",
and dropped concessions as a bare `5`. `wowkb.charstate.load()` remaps a
`schema <= 10` dump automatically, so a character you have not `/ps`-reloaded
since 2026-09-15 still reads correctly. The real enum is (Tier 1,
`raw/addon-research/BlizzardInterfaceResources/Resources/LuaEnum.lua:8424-8432`,
corroborated verbatim at
`raw/addon-research/vscode-wow-api/Annotations/Core/Data/Enum.lua:10402-10411`):

| Value | `Enum.WeeklyRewardChestThresholdType` | Vault row |
|---|---|---|
| 0 | `None` | — |
| **1** | `Activities` | **dungeon / Mythic+** |
| 2 | `RankedPvP` | PvP (shown only when the world row is hidden) |
| **3** | `Raid` | **raid** |
| 4 | `AlsoReceive` | — |
| **5** | `Concession` | the two non-row extras (below) |
| **6** | `World` | **world** |

Decoded correctly, the live dump reads **dungeon 1/4/8, raid 2/4/6, world
2/4/8** — exactly the list above, which is how these thresholds were
re-confirmed. The mislabelling had reached `wowkb.plan`'s scoring (M+
breakpoints were read against the world row); fixed 2026-09-15 in PlannerState
v0.9.0 plus a loader-side remap.

### The two concession slots (the non-row rewards)

Below the three rows the vault shows up to **two extra reward choices**. They are
**not a fourth row** — Blizzard's UI source calls them **concessions**
(`Enum.WeeklyRewardChestThresholdType.Concession`, rendered by
`WeeklyRewardsConcessionTemplate` into `ConcessionsFrame.ConcessionFrame1` /
`ConcessionFrame2`, anchored to the **bottom** of the vault frame — Tier 1,
`Blizzard_WeeklyRewards.xml:496-500,687-718`).

- **Payout: an item or a currency**, one per concession
  (`Blizzard_WeeklyRewards.lua:1007-1038` picks the first reward that is an
  `Enum.CachedRewardType.Item` or `.Currency`, sorting items first, then by
  quantity). In practice, per the user in game 2026-09-15: **tokens, or a
  Nebulous Voidcore** for bonus rolls. The user's note on the tokens is
  *"no one takes those"* — the Voidcore is the real choice.
- **Unlock: 3 activity slots across the three rows, in any combination.** The
  live dump carries `threshold = 3` on the concession entry, matching both the
  user's in-game reading and the Tier-1 blue-post line that concessions can be
  selected by anyone who has unlocked at least 3 panes. A concession is unlocked
  when `progress >= threshold` (`Blizzard_WeeklyRewards.lua:1010`).
- **They are a CHOICE, not a bonus.** Taking a concession is taking it *instead
  of* a gear reward from the vault.

⚠ **Open: what the concession `progress` field actually counts.** On 2026-09-15,
immediately after reset, Encomplete's three rows were all at `progress 0` but his
concession entry read `progress 6, threshold 3` — so the field is not simply
"panes unlocked this reset". It may carry the prior week, or count completed
activities rather than unlocked panes. He also had **two** concession entries
(index 1 at `0/0`, index 2 at `6/3`) where the other three characters had only
one (index 2 at `0/3`). @verify-ingame Open the vault on two characters and
compare what the concession rows actually offer against these numbers.

@verify-ingame Icy Veins' 12.1 vault page words the raid row as "bosses in the
**two raids** of Midnight Season 2" (i.e. Venomous Abyss plus a second raid
still counting for credit). No Tier-1 note says that. Confirm on/after Aug 18
whether previous-tier raid bosses still fill S2 raid panes.

## Season 2 rules — what 12.1 changed

### Raid row: every reward jumps a difficulty (Tier 1)

Verbatim rule from the 12.1 notes (ITEMS → RAID REWARDS):

| Raid difficulty cleared | Vault reward comes in at |
|---|---|
| Raid Finder | first step of the **Normal** track |
| Normal | first step of the **Heroic** track |
| Heroic | **Myth 1/6** (stated by name in the notes) |
| Mythic | **Myth 6/6** |
| Mythic **Very Rare** items, and loot from the **penultimate and final bosses** | **Myth 9** — and that applies whether the item came from the boss directly or from the vault |

This is the single biggest gearing change in 12.1: a Heroic raid vault slot is
now a Myth-track item, so Heroic raiding feeds Myth gear without setting foot in
Mythic. @verify-ingame the exact **item levels** these tracks map to in the live
S2 build — day-1 third-party raid tables disagree with each other (one has the
Myth track topping out at 328, another has Myth 1/6 at 318), so only the *track
names* above are trustworthy today.

### The Season 2 bonus-roll currency — **Nebulous Voidcore** (resolved 2026-09-15)

The Season 2 bonus-roll currency is the **Nebulous Voidcore** — the same name as
Season 1. Three independent confirmations:

- **The vault UI** (user, in game 2026-09-15): the vault's concession slots offer
  "tokens or a **Nebulous Voidcore** (for bonus rolls)".
- **Live character balances** (Syndicator, 2026-09-15): Encomplete **1**,
  Hallick **1**, Pollynomial **2** Nebulous Voidcores held. The currency is not
  hypothetical; it is banked on three of four characters.
- **`CurrencyTypes` DB2** carries two live *Nebulous Voidcore* rows (`3418`,
  `3513`) at build 12.1.0.69214.

⚠ **`3511 = "[DNT, Unused] Venomous Voidcore"` is a development leftover.** It
appears in DB2 at both 12.1.0.69214 and 12.1.0.69382, and `/simc` exports track
it alongside 3418 (`bonus_roll_currencies=3418:0/3511:0`), but **no character has
ever held one and the vault does not offer one**. Do not quote "Venomous
Voidcore" as the S2 currency.

### Mechanics

- Season 1 Voidcores **convert to gold** at the end of S1 and can no longer be
  spent on S1 content.
- **From the start of Season 2, Voidcores are a Great Vault reward option.**
- ⚠ **Not in the first S2 vault.** Voidcore bonus rolls arrived the **week of
  Aug 25** (second week of S2). (Icy Veins' page says "starting with the first
  week of Season 2" — that is **wrong**; the Tier-1 blue post is explicit that
  week 1 has none.)
- **The Voidcore is offered as a vault CONCESSION**, unlocked at **3 activity
  slots** across the three rows — see *The two concession slots* above. Taking it
  means giving up a gear pick.
- The **raid re-roll cost is now 1 Voidcore** (was 2). Items bought with a
  Voidcore remain **item-level-equivalent to a vault reward**.
- **Orin Straylight** has relocated **near the Catalyst in Silvermoon** and
  hands out **one extra Voidcore per week starting week 8 of Season 2**.

### Where a Voidcore can be spent

⚠ **This list is NOT exhaustive and must not be read as one.** The 12.1 notes
enumerate the spends they changed, not every spend that exists; treating the
published list as complete produced a wrong answer on 2026-09-08 (a session told
the user Voidcore rolls were raid-and-Lair-only and that M+ was not a target).

Confirmed spends:

- **Raid** — 1 Voidcore per re-roll.
- **Lair** — once per week, per Lair (see `lairs.md`).
- **Mythic+ and Delves** — **confirmed in game 2026-09-08 by the user.** Neither
  is named in the 12.1 notes; both work.
- **Prey** — the user reports this as likely but not certain. Unconfirmed.
  @verify-ingame

⚠ **The item level a Voidcore roll pays outside the vault is UNRESOLVED, and it
is the number that decides where to spend one.** The "item-level-equivalent to a
vault reward" line above is stated about items *bought* with a Voidcore, and it
is not established that it governs a roll on a boss or a dungeon. The two
readings differ materially: at +10 and up, an M+ **vault** reward is Myth 1/6
(318) while the **end-of-dungeon** drop is Hero 3/6 (311). Read the actual ilvl
off a roll before ranking targets by anything but their loot table.
@verify-ingame
- The **Tier 6 Advanced Ritual Studies** quests no longer offer a Voidcore bonus
  roll (still completable for the achievement) — see `../systems/ritual-sites.md`.

### World row is capped, and the cap moves after week 1 (Tier 1)

- **First S2 vault (claimable Aug 18): World row maxes at Champion 3/6.**
- **Every vault after that: World row maxes at Hero 1/6.**

That kills the S1 habit of treating the world row as a near-free Hero-track
slot in the opening week. It also interacts with the pre-season Delve caps —
during the pre-season week Delves only pay **Adventurer 3/6 gear + Veteran
crests**, and **there are no Bountiful Delves** until Aug 18
(`delves/overview.md`).

### Dungeon row during the pre-season week

Mythic 0 is on a **weekly** lockout for the week of Aug 11 only and drops
**Champion 1/6 (292)**; it returns to a daily lockout on Aug 18 when keystones
start dropping (`mythic-plus/keystones.md`). Heroic/M0 runs done this week still
count toward the **Season 2** dungeon panes you claim on Aug 18.

## Mythic+ slot ilvls — Season 2 (from 2026-08-18)

Tier-3 table (ConquestCapped, updated 2026-08-02). Its track ↔ ilvl anchors
agree with the Tier-1 Lairs reward table (Veteran 1/6 = 279 · Champion 1/6 = 292 ·
Hero 1/6 = 305), which is why it is carried here — but the numbers have **not**
been seen in a live vault yet. @verify-ingame confirm against the vault UI at the
first S2 reset.

| Key level | End-of-run ilvl | Crest | Vault ilvl |
|-----------|-----------------|-------|------------|
| Mythic 0 | 292 (Champion 1/6) | — | — |
| +2 to +3 | 295 (Champion 2/6) | Champion Mistcrest | 305 (Hero 1/6) |
| +4 | 298 (Champion 3/6) | Hero Mistcrest | 308 (Hero 2/6) |
| +5 | 302 (Champion 4/6) | Hero Mistcrest | 308 (Hero 2/6) |
| +6 to +8 | 305 (Hero 1/6) | Hero Mistcrest | 311–315 (Hero 3–4/6) |
| +9 | 308 (Hero 2/6) | **Myth Mistcrest** | 315 (Hero 4/6) |
| **+10 and up** | 311 (Hero 3/6) | Myth Mistcrest | **318 (Myth 1/6)** |

→ **+10 is still the vault target** — it is the first key level whose vault
reward is Myth-track. Run 8× +10 for max M+ row choices.

⚠ **Two Myth thresholds sit one key level apart — do not conflate them.**
**Crests** go Myth at **+9** (Tier-1 DB2 source map, `dawncrests.md:132`).
**Gear** goes Myth at **+10** (the table above — Tier-3, never seen in a live
vault). "+9 and up is Myth" is *correct for crests* and is the likely source of
any recollection that +9 pays Myth gear. If a +9 vault or Voidcore roll is
observed paying Myth-track **gear**, this table is wrong and the +9 row should be
rewritten — that is the specific thing to watch for. @verify-ingame
⚠ Season 2 crests are **Mistcrests**, not Dawncrests (`dawncrests.md`).

## Mythic+ slot ilvls — Season 1 (HISTORICAL, ended 2026-08-11)

Kept because the vault opened during the pre-season week still pays out on S1
activity. Do not use these for anything after Aug 18.

| Key level | End-of-run ilvl | Vault ilvl |
|-----------|-----------------|------------|
| Mythic 0 | 246 | 256 |
| +2 to +3 | 250 | 259 |
| +4 to +5 | 253–256 | 263 |
| +6 to +9 | 259–263 | 266–269 |
| **+10 and up** | 266 | **272 (cap)** |

## World row mechanics (measured in S1 — mechanics still apply, caps do not)

The *shape* of the world row was measured in-game during Season 1 and 12.1
changed none of it; only the reward ceiling moved (above). Keep the mechanics,
discard the S1 item levels.

- **Each slot's reward = the Nth-highest world activity of the week** — slot 1 =
  2nd-highest, slot 2 = 4th, slot 3 = 8th. Confirmed by the vault-slot tooltip
  (2026-06-05): *"Current Reward: Item Level 259 - (Tier 9) · Top 2 Runs This
  Week: Tier 10 (1), Tier 9 (1) · Reward at Highest Item Level."*
- **Vault credit is per completion, not per loot.** A T10 delve counted for the
  vault even though the Bountiful Coffer was lost to deaths.
- **Unkeyed delve completions count as world activities.** In S1 that made
  6 keyed + 2 unkeyed T8s enough to put all three world slots at the cap.
- **Low-tier fillers drag the slot down.** Because the reward is the Nth-highest
  activity, a stack of T3 ritual sites fills the counters but lowers what the
  slot offers. Use rituals for accolades/crests, delves for vault slot quality.
- **The vault UI shows ilvl only, not track** — hover the actual item at reset
  for its "Upgrade Level: <track> x/6" line if the track matters.
- The world row **can offer real class tier-set pieces** (observed in S1:
  Abyssal Immolator's Fury warlock shoulders) — no Catalyst charge needed.
- **Skipping the gear pays a flat 6× currency** instead (observed 2026-06-03;
  currency identity still unverified — likely the seasonal vault token).
- Ritual sites → vault tier mapping is being realigned in 12.1: **T1–6 vault
  rewards now match Season 2 Delve tiers 1–6**, with new recommended ilvls
  **T4 259 · T5 268 · T6 275** (`../systems/ritual-sites.md`).

## Open questions

- @verify-ingame Item levels behind the S2 raid-row tracks (Normal-first-step,
  Heroic-first-step, Myth 1/6, Myth 6/6, "Myth 9"). Tier-1 gives names only and
  day-1 third-party tables conflict.
- @verify-ingame Whether the S2 raid row counts bosses from more than one raid
  (see the slot-unlock note above).
- @verify-ingame The S2 M+ vault ilvl table above, against the live vault UI at
  the first S2 reset (2026-08-18).
- ~~The identity of the "skip the gear" currency payout.~~ **Resolved
  2026-09-15** (user, vault UI): the two *concession* slots pay **tokens** or a
  **Nebulous Voidcore** — see *The two concession slots*.
- @verify-ingame What the concession `progress` counter actually counts, and why
  one character had two concession entries and the others one (see the same
  section).

## Changelog

- **2026-09-15** — The "fourth vault row" in the `/ps` dump is not a row: it is
  Blizzard's **concession** slot type (`Enum.WeeklyRewardChestThresholdType.Concession`,
  max **two**, rendered below the three activity rows). Documented the row order
  (bottom→top: world, dungeon, raid), the concession payout (tokens or a Nebulous
  Voidcore) and its 3-slot unlock. **Resolved the S2 bonus-roll currency name to
  *Nebulous Voidcore*** — the previous revision recorded a Venomous-vs-Nebulous
  dispute; the vault UI, live Syndicator balances on three characters, and the
  live DB2 rows all say Nebulous, and `3511 "[DNT, Unused] Venomous Voidcore"` is
  a dev leftover. Documented the real `WeeklyRewardChestThresholdType` values
  and **fixed PlannerState's `VAULT_TYPE` map, which mislabelled all three rows**
  (shipped as v0.9.0 / schema 11, with a loader-side remap for older dumps). The
  row thresholds in this file (dungeon 1/4/8, raid 2/4/6, world 2/4/8) were right
  all along and are now re-confirmed against the live dump, once decoded.
