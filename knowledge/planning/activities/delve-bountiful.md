---
id: delve-bountiful
name: 6 keyed Bountiful delves
goal: [gearing]
venue: delve
group: solo
cadence: weekly
time: standing
scope: character
status: active
gate: { type: weekly_quest, quest: delve_weekly_cache }
breakpoint: { type: vault, track: world, thresholds: [2, 4, 8] }
reward: { type: [power], detail: "Mistcrests + catalyst + keyed coffer; fills the world Vault column. T7–10 pay Champion Mistcrests, T11 pays Hero" }
yields:
  # No `currencies` block. The crest TIER per delve tier is Tier-1 settled (the Mistcrest
  # currency descriptions themselves: T4 Adventurer · T5-6 Veteran · T7-10 Champion ·
  # T11 Hero), but no source at any tier states an AMOUNT for Season 2, and Blizzard calls
  # the Coffer Key Shard tuning explicitly ongoing. Absent currencies just means currency_R
  # falls back to reward_base (plan.py) — safe. Do not backfill S1/Dawncrest figures.
  slots:
    # End-of-run gear caps at Champion 2/6 = 295, reached at T8 (T9-11 add crests and
    # Journey progress, not ilvl). ⚠ The per-tier ilvl table behind this step is TIER 3
    # (Icy Veins, PTR-sourced): its track boundaries corroborate the Tier-1 Mistcrest
    # bands exactly, the exact step within Champion does not. Random slot.
    - { track: champion, ilvl: 295, chance: 1.0, slots: [all] }
time_blocks: 1
enjoyment: 1.4
patch: 12.1
fetched: 2026-08-11
reviewed: 2026-09-15
sources:
  - knowledge/planning/candidates.json
  - knowledge/endgame/delves/overview.md
  - https://us.forums.blizzard.com/en/wow/posts/29833350   # S1 ending / S2 information — the pre-season availability statement (Tier 1)
  - https://worldofwarcraft.com/en-us/news/24293281        # 12.1 Curse of Ula'tek content update notes (Tier 1)
  - https://wago.tools/db2/CurrencyTypes?build=12.1.0.69214 # S2 Mistcrests + upgrade bands, currency IDs 3437–3441 (Tier 1 game data)
  - https://www.icy-veins.com/wow/midnight-delve-rewards-guide      # Tier 3 — corroboration only, no number in this file comes from it
  - https://conquestcapped.com/guides/wow/midnight-delves-rewards/  # Tier 4 — S1-era reward table; never a source for an S2 number
confidence: medium
---
The core solo loop — key 6 Bountiful delves for crests, catalyst charges, and the coffer.

## What a tier pays

**Crest tier by delve tier — Tier 1, read off the Mistcrest currency descriptions
themselves:** **T4 → Adventurer · T5–6 → Veteran · T7–10 → Champion · T11 → Hero
Mistcrest** (verbatim source lists in `../../endgame/dawncrests.md`). **T11 is the only
solo Hero-crest source in Season 2** — Trovehunter's Bounty T8+ aside, every other Hero
row is Heroic raid or M+ +4 to +8. There is **no solo Myth source at all**.

**End-of-run gear** caps at **Champion 2/6 = 295** from **Tier 8** up; T9–11 add crests
and Journey progress, not item level. The Great Vault's World row draws higher — **Hero
1/6 = 305** from the second vault of the season onward. *(The per-tier ilvl table is
**Tier 3**, Icy Veins off the 12.1 PTR; its track boundaries match the Tier-1 Mistcrest
bands, the exact steps are not in-game verified — `../../endgame/delves/overview.md`.)*

The pool has three new delves — **The Ring of Glory**, **Gnarldor Isle**, and the
**Venomfall Deeps** Nemesis Delve — and existing Midnight delves gained snake/venom enemy
variants. **"??" Nemesis** is open alongside **"?"**.

## What still holds, and what is still unsourced

**Structure (no delve-specific change in 12.1):** running these **also fills the
world/delve column of the single Great Vault** (slots at **2/4/8**), so vault progress
is a `breakpoint` here rather than its own row (merged the old `delve-world-vault`).
Note that delves are still touched by 12.1's **global** combat retune — max-level
player health and creature damage both **+25%** (health consumables rescaled, several
DPS/Tank healing and absorb spells re-tuned), major DPS cooldowns shortened with
steady-state damage raised for several specs, and diminishing-return categories now
reset after **20s** (was 16s). Solo delve pacing and defensive planning change even
though no delve mechanic did.

What **is** Tier-1 settled for Season 2 (`CurrencyTypes` DB2 @ `12.1.0.69214`, currency
IDs 3437–3441 — the floor no editorial source may override): the crests are
**Mistcrests**, all five tiers named, and the whole upgrade ladder shifts a clean
**+45** — Adventurer **269–282** · Veteran **282–295** · Champion **295–308** ·
Hero **308–321** · Myth **321–334** (S1: 224–237 / 237–250 / 250–263 / 263–276 /
276–289). So Season 2 gear runs **269 → 334**, and an S1 figure like the 250 coffer is
below the *bottom* of the S2 ladder — not stale-ish, impossible.

What is **not** published is the **per-run crest amount** for Season 2 — the tier is
settled, the quantity is not, which is why `yields` declares no `currencies`. Do not fill
it from the +45 arithmetic (landing ilvls are a separate ladder from the crest bands — a
Hero drop *lands* at 305 while the Hero Mistcrest band starts at 308), and do not fill it
from SEO reward guides. @verify-ingame

**Coffer Key Shard sources were retuned** in 12.1, weighted toward Coiled Isle content — and Blizzard explicitly calls the tuning **ongoing and a work in
progress**. Treat any specific shard-per-source number as volatile and do not encode
one here.

**Gate TODO (roadmap):** the weekly cap sits on the Restored Coffer Key economy, not
the shard currency (the dump reports shards at `weeklyMax=0` while the `CurrencyTypes`
DB2 row carries `MaxEarnablePerWeek=600` — the two disagree, and whole keys from the
Delver's Starter Kit bypass the shard path entirely). Resolve the key signal in-game.
@verify-ingame

## Changelog

2026-09-15 — Season 2 is live; `yields.slots` re-declared from the S2 delve reward table (Champion 2/6 = 295, Tier 3) and the crest-tier-by-delve-tier map added from Tier-1 currency descriptions.
