---
id: mplus
name: Mythic+ dungeons
goal: [gearing, rating]
venue: dungeon
group: group
cadence: weekly
time: standing
scope: character
status: active
gate: { type: mplus_weekly_lt, n: 8 }
breakpoint: { type: vault, track: mplus, thresholds: [1, 4, 8] }
reward: { type: [power], detail: "per-run loot + Season 2 crests + IO; fills the Vault's M+ column" }
time_blocks: 2
patch: 12.1
fetched: 2026-08-11
reviewed: 2026-09-15
sources:
  - knowledge/planning/candidates.json
  - knowledge/endgame/mythic-plus/
  - https://worldofwarcraft.blizzard.com/en-us/news/24294369   # Midnight Season 2 overview (Tier 1)
  - https://us.forums.blizzard.com/en/wow/posts/29833350       # S1 ending / S2 pre-season information (Tier 1)
confidence: high
---
Run Season 2 keystones for per-run loot, Mistcrests and IO score.

**Crest tier by key level — Tier 1, read off the Mistcrest currency descriptions
themselves:** **+2 to +3 → Champion Mistcrest · +4 to +8 → Hero Mistcrest · +9 and up →
Myth Mistcrest**. M+ is one of only two Myth-crest sources in Season 2 (the other is
Mythic raid), and there is **no solo Myth source at all**. Verbatim source lists:
`../../endgame/dawncrests.md`.

**Mythic 0 is not this activity.** It sits below the keystone ladder on a **daily**
lockout and drops **Champion 1/6 (ilvl 292)** — real gearing value, but no keystone, no
IO and no M+ vault credit, and the catalog still has no separate M0/Heroic row.

**Season 2 pool (8):** Altar of Fangs (new, 3 bosses, inside the Vaults of Atal'Utek) ·
Murder Row · Den of Nalorakk · The Blinding Vale · Voidscar Arena · Ruby Life Pools
(Dragonflight) · Kings' Rest (BfA) · Temple of Sethraliss (BfA). The three returning
dungeons ship with design/QoL updates. The Season 1 pool (Algeth'ar Academy, Magisters'
Terrace, Maisara Caverns, Nexus-Point Xenas, Pit of Saron, Seat of the Triumvirate,
Skyreach, Windrunner Spire) has rotated out.

Running keys **also fills the Mythic+ column of the single Great Vault** (slots at 1/4/8 runs) — that vault contribution is a `breakpoint` here,
**not** a separate activity. `goal` spans `gearing` and `rating`: above ~+10 the loot
flattens but IO keeps climbing, so completionists push past the gear breakpoint.
`breakpoint_R()` boosts the run that crosses the next threshold; R→0 once capped.
