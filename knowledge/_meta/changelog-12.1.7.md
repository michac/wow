---
title: Change ledger — 12.1.0 → 12.1.7 (12.1 hotfixes, 12.1.5, Echoes of the Worldcore)
patch: 12.1.7
build: 12.1.7.71586
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - knowledge/_meta/patch-notes/12.1.md
  - knowledge/_meta/patch-notes/12.1.5.md
  - knowledge/_meta/patch-notes/12.1.7.md
  - https://worldofwarcraft.com/en-us/news/24304162
  - https://worldofwarcraft.com/en-us/news/24317868
  - https://us.forums.blizzard.com/en/wow/groups/blizzard-tracker/posts.json?category_id=171
confidence: high
---

# Change ledger — 12.1.0 → 12.1.7

One ledger for everything since the 12.1 launch pass: the 12.1 hotfixes after
2026-08-11 (the 2026-08-25 pass never archived them), **12.1.5** (live 2026-10-13)
and **12.1.7 "Echoes of the Worldcore"** (live 2026-12-01), through 2026-12-19
(pass `2026-12-19.1`). This is a distillation; the verbatim text is in
`patch-notes/12.1.md`, `12.1.5.md` and `12.1.7.md` and wins over this file.
Pure % class tuning is summarized per spec, not itemized; read the archives for
the numbers.

## 12.1.5 content update (live 2026-10-13)

Source: `patch-notes/12.1.5.md` → "12.1.5 Content Update Notes".

**New content**
- **Campaign "The Promise of Tomorrow"** — Quel'Thalas / Zul'Aman, ends at the C'Thraxxi general Kith'ix.
- **Raid: The Unbinding of Kith'ix** — single boss, beneath the Venomous Abyss, with Lady Liadrin. Story / LFR / Normal / Heroic / Mythic; Mythic is flexible 15–25.
- **Labyrinth of Kindo'jan** — a Delve-like nine-chamber "mega-dungeon" with companion Valeera Sanguinar, its own progression and unlocks, Mythic-track gear, run whole or a wing at a time.
- **Aqir Invasions** — zone-wide public events in Eversong or Zul'Aman, ten minutes each hour: a chain of scenarios (3 combat, 3 non-combat) ending in a boss. Combat scenarios roll one of 8 affixes (Void Protection, Aqir Burrower, Void Sphere, Astalor's Anguish, Swarms!, Aqir Elites, Void Infestation, Web Weavers).

**Season 2 mid-season refresh**
- **Extra Nebulous Voidcore**, from the week of 2026-10-06: quests "In the Catalyst's Shadow" (Decimus, Voidstorm) → "Prismatic Potential" (Orin Straylight, Silvermoon) → research timer → "Umbral Blessings of the Catalyst". Orin then sells **one additional Nebulous Voidcore a week** for gold, Voidlight Marl or Veteran Mistcrests.
- **Ascendant Venomstones**, from 2026-10-20: "Ancient Depths, Ancient Venom" (10-13) → "Ascending with Venomstones" (10-20). They drop from every Heroic/Mythic raid boss, M+ +10 and up, Tier 11 Bountiful Delves and Nightmare Prey champion chests. **10 Venomstones** at the Catalyst raise the item level of a fully upgraded S2 Hero / Myth / max-quality Tidal crafted **weapon, trinket or necklace**. (Drop quantities: hotfix 2026-11-24, below.)
- **Crest cap lifted** the week of 2026-10-20.

**Achievements** — *Midnight Keystone Myth: Season 2* (3600 rating): title "the Venomous Contender" + Timelost Saddle. *Snake Eyes*, *Snake Eater* and *Good Night, Sweet Prince* are no longer required for Glory of the Wartorn Hero.

**Classes (talent / mechanic changes only; pure % tuning is in the archive)**
- **Devourer DH**: Collapsing Star gains range once its cast starts, no longer has a 5 s cooldown when cancelled, and now slows Fury drain only for about 1.5 casts in total. Soulforged Blades 18% (was 15%), Voidpurge 2.5 s (was 2 s). **Talent positions reshuffled**: The Hunt and Eradicate move to the middle gate. **Void-Scarred**: Demonic Intensity now makes Collapsing Star reset The Hunt, and its empowered Hunt gets +30% damage. Violent Transformation now resets Soul Immolation and no longer resets or buffs The Hunt. Monster Rising +10% Int out of demon form (was 15%), +20% Collapsing Star damage (was 15%).
- **Resto Druid**: Nature's Bounty redesigned (Regrowth heals up to 3 Rejuvenation targets for 15%).
- **Aug Evoker**: Chronowarden Temporality / Temporal Burst durations now scale with Mastery. Scalecommander Melt Armor +100%.
- **Pres Evoker**: Merithra's Blessing lasts 30 s (was 1 min). Consume Flame no longer double-dips healing increases. Flameshaper Consume Flame +20%.
- **MM Hunter**: **Unload removed**; new talent **Blood Fletching** (Aimed Shot crits apply the Master Marksman bleed at 20%, plus a 4 s extra-bleed window).
- **Frost Mage / Spellslinger**: Splinterstorm can be tracked in the Cooldown Manager as a Buff, and is no longer removed at the start of a raid encounter or M+.
- **Disc Priest**: Master the Darkness lasts 30 s (was 1 min).
- **Holy Priest**: Holy Celerity and **Ultimate Serenity swap positions**; Ultimate Serenity moves up.
- **Outlaw Rogue**: Deft Maneuvers now raises Blade Flurry's cost by 5 per target hit, up to 30 (was a flat +30).
- **Sub Rogue**: Shadow-damage modifiers reworked so they no longer double-dip; +14% all ability damage to compensate.
- **Resto Shaman**: Swelling Tides now extends the Riptide timer instead of resetting it.
- **Prot Warrior**: Execute +30%. Colossus **Practiced Strikes** gains an effect: Execute and Revenge cost 10 less Rage.

**Other systems**
- **Prey**: catch-up. Below Rank 4, each hunt gives 4000 Journey (a full rank) instead of the first-four-a-week bonus. Ranks 4–9 get 2000 from each of the first four hunts a week. Afflicted/Tormented Souls can no longer be used during a hunt.
- **Delves**: higher recipe drop rates.
- **Housing**: floorplan floor keybinds, blueprint stairwell export, dye-list fixes. Crafted decor from pre-Midnight professions costs less.
- **UI**: player coordinates under the minimap, dispel "ants" and a pulsing overlay on raid frames, the "Pulse Your Health" audio alert, and #showtooltip shown in macro pings.
- **Warband reputation**: Legion and Battle for Azeroth reputations are now warband-wide.

## 12.1.7 "Echoes of the Worldcore" (live 2026-12-01)

Source: `patch-notes/12.1.7.md` → content notes.

- **Campaign "The Return to Dornogal"** — the Worldcore, reached through the damaged Coreway in Dornogal (with Arator, Brinthe, Dagran and Brann).
- **Talebound** — a new PvE action-RPG game mode ("Tales of the Storyteller"), with hub **Quillgrave**. Its currencies are **Bound Silver** (warband-bound, spent on cosmetics at the Talebound store, which opens from character select, the Game Menu or Nib in Quillgrave) and **Ducats**, which are converted into Talebound progression resources and Bound Silver.
- **Lorewalking** — Li Li Stormstout (Stormwind / Orgrimmar / Silvermoon), level 10 and up, four storylines (Jaina, Thrall, Titans, Tyr). Repeatable, and blocks other questing while active.
- **Turbulent Timeways (again)** — eight weeks from 2026-12-01, so it ends around 2027-01-26. Mount: *Markeet of the Infinite* (Skyriding) from "Master of the Turbulent Timeways VI" (Mastery of the Timeways in any 4 weeks). Knowledge of the Timeways gives 5% per dungeon; after 4 dungeons it becomes Mastery of Timeways (+30% XP). Silvermoon TW quests from Aethas Sunreaver reward a Heroic-level Cache of Quel'Thalas Treasures. New decor on Timewalking vendors.
- **Omnium Folio** — two more Motes of Omnial Inquiry, and two new runes: **Rune of Empowerment** (secondary-stat rune +20%, later hotfixed to 50%) and **Rune of Critical Mass** (Core Rune proc effects).
- **Professions**: Patron Orders for cooldown recipes no longer trigger the cooldown. Midnight Herbalism (Bountiful Harvests) and Mining (Plentiful Ores) give more Deftness.
- **UI**: the Personal Resource Display can be set to click-through. Transmog Outfit 1 is the one shown on the Armory.

## Hotfixes and blue posts

### 12.1 (2026-08-11 → 2026-10-12)


Source: patch-notes/12.1.md (rolling hotfix thread, dated batches; Class Tuning Incoming posts; dungeon/raid/trinket/item posts). PvP-only, pure bug fixes, cosmetic and quest-bug items omitted. Patch 12.1 throughout; the Oct 13 posts ship with the 12.1.5 update.

##### Raids (The Venomous Abyss)
- Aug 19: LFR/Normal/Heroic/Mythic no-op fixes only; Hex Lord Malacrass/Zul'jan regain less health during intermission (fix).
- Aug 20 (Ula'tek): Blight Vein damage reduced on Heroic. Grasping Fangs targets 3 players per side on Heroic regardless of size. Volatile Purge radius now scales with raid size on Normal/Heroic (largest at 10, smallest at 30). Spectral Coils no longer scales on non-Mythic; needs 40% of raid to reduce it to minimum.
- Aug 20 (Vashnik): Shrouded Venom health redistributed to 40% health / 60% shields.
- Aug 21 (Vashnik): Adaptive Infection target scaling reduced for large groups.
- Aug 25: Venom Withdrawal damage -30%, duration -50%; Serpent Wards health -75%; fewer creature spawns and less blood needed for doors. Ula'tek: Greasy Hatchling duration 35s (was 20s); fewer players needed to soak Serpent's Bite; Calcified Corpse now radiates large raid damage on Heroic/Mythic. Malacrass: phase 3 health -10% Normal/Heroic; Veil of Twilight absorb -15% Normal/Heroic; Dreadmarch cast on all players 10s after enrage.
- Aug 27 (Vashnik, LFR): Siphoning Infection and Siphon Blood damage -33%; healing reduction 80% (was 100%); Siphoning Infection healing +500% LFR, +10% Normal.
- Aug 31: Ula'tek egg-carry damage now periodic; Grasping Fangs range increased. Coiled Altar: Defilement healing absorb -20% on Mythic.
- Sep 1: Nek'zali health -15% LFR; Entombed Sentinels (Breath/Blood of Ula'tek) health -15% LFR; Sszorak health -10% for smaller Normal/Heroic groups; Twin Fangs: Eternal Venom kills at 10 applications on Mythic (was lower), Ravenous Feast min targets 4 on Mythic, Vexhul/Ithraz health -20% LFR, Eternal Venom max-health effect 50% LFR; Coiled Altar: Coalesced Venom -15% Mythic, Venom Rupture -10% Mythic, small-group reductions on Heroic/LFR/Normal, Guillotine failure threshold 3 players on LFR/Normal/Heroic.
- Sep 2: Ula'tek Soul Constrictor 5s on Mythic; Blight Vein damage -25% on Mythic.
- Sep 15 (announced Sep 14): Sszorak Tempest -20% Heroic/Mythic; Caustic Claws no pool on Heroic. Twin Fangs Corrosive Spit -20% Mythic; Rouse the Brood spawns 10 Broodlings; Visceral Burst cast +0.5s. Coiled Altar: Venom Rupture -10% Heroic/Mythic, Mutagenic Venom -15%, Wail of Terror cast 12s Heroic / 10s Mythic, Dreadmarch target count no longer grows, Fragments of Malacrass -25% Mythic. Ula'tek: Stone Venom damage reduced on all difficulties; Putrid Membrane 30s on Mythic (was 1 hour); Blightscale Spawn Stage 1 = 8 per wave on Mythic (was 13), Stage 2 = 12 per side (was 14); intermission eggs 8 (was 14); several LFR reductions.
- Sep 21/22: Ula'tek Stone Venom damage -40% on all difficulties (with weekly restarts); Boiling Venom on Mythic now an Important Aura.
- Oct 6 (Ula'tek): Spectral Coils -20% Heroic/Mythic; Toxic Burn -30% Mythic; Caustic Waves emit 3 waves per tail on Mythic (was 7). Stage 2: Warden's Protection -80%, Grasping Fangs periodic -30% Heroic/Mythic, Blight Vein duration 4s Heroic/Mythic (was 6s), fewer Virulent Spit ground targets. Stage 3: Blightscale Shrieker/Clutch health -20% Heroic/Mythic, Slithering Clutch -20% Mythic, Circling Prey raid damage -30% Heroic/Mythic; Serpent's Bite never needs more than 3 soakers at any raid size.
- Oct 13 (announced Oct 12, ships with 12.1.5): Sszorak takes +5s to reach 100 rage on Mythic. Coiled Altar Mythic: Toxic Deluge Phase 1 orbs 8 (was 10), Virulent Mutations 4 (was 5), Virulent Mutation/Mutagenic Venom radius 6 yd (was 8), Dreadmarch targets 3 (was 4), Eternal Nightfall cast +2s on all difficulties.
- Aug 28 announcement / Sep 1: raid Bonus Rolls only usable on encounters where the player is eligible for loot (no bonus roll on a 2nd+ kill of a boss after loot lockout on that difficulty).
- Oct 12: Venomous Abyss Hall of Fame is full; closes for further entries at the Oct 13 reset.

##### Mythic+ / dungeons (Season 2 pool)
- Aug 18: Mythic lockout for Season 2 dungeons now resets daily. Murder Row required enemy forces 655 (was 690). Den of Nalorakk Warding Incense: Versatility 5% (was 3%), benefits all allies in instance, persists through death; Spirit of Hunger Insatiable Hunger limited to 5 stacks. Kings' Rest: Council of Tribes encounter ends immediately after Zanazal dies; Five Star Review 5 min (was 4); Blade Dance 2s cast and -10% impact damage. Ziekket (Blinding Vale) Lightbloom's Essence periodic damage -25%. Ruby Life Pools: Hailburst cast 3s (was 2s); Flaming Embers radius 5 yd (was 7). Temple of Sethraliss Avatar: Corrupted Lifeforce soak time 6s (was 4.5s); Corruption physical vulnerability 250% (was 300%), periodic +33%; Tainted Strike periodic -50%, max 2 applications, 25s; Cleansed Lifeforce capped at 3 applications, ticks every 3s (was 2s). Voidscar Arena: Aegyra Champion's Spear health -15%; Raj'kess Disruption Orb cast 13s (was 15s).
- Aug 21 (Altar of Fangs): Ravenous grants 10% attack speed per stack (was 20%) and -20% movement; Paralyzing Shots initial -50%; Blood Sacrifice absorb -10%; Unstable Totem -10%; Evolve cooldown up, Envenom cast 3s (was 2.5s), Mass Envenom 3.5s (was 2.5s); Ascendant Serpent health -10%; Rav'i Feeding Frenzy no longer increases rate of Messy Eater and Carrion Burst; Hydrastrike -33%; Zul'jan Ritual of the Fang cast 5s (was 4s), initial cast later, Fang Empowered -20%.
- Aug 25: Tidebound Grotto: Nymrissa health -5% Heroic / -10% Mythic; Abyssal Rain initial -12.5%, periodic -12% Heroic / -20% Mythic; Frost Burst -40%; Shatter after 40s (was 30s); Chilling Frost -1.5s; Bubblefin Frostscales per wave 2 (was 3). Blinding Vale: enemy forces 686 (was 655). Potatoad Matriarch: forces 60 (was 30), health -10%, Toxic Spew initial -50%. Den of Nalorakk: 2 fewer Earthwhisper Tenders. Thornclaw Gatherer Rotten Supplies cooldown 17s (was 14s). Kings' Rest: Shadow of Zul cooldown up, Bloodsworn Assassin rupture prefers new target. Murder Row Lithiel: Fingers of Gul'dan prefers non-tanks, 4 targets (was 5), 4 Wild Imps (was 3). Ruby Life Pools: Deepstone Earthshaper replaces a Flashfrost Chillweaver (health -8%, Tectonic Strikes vulnerability 25% was 35%), Chillweaver health -10%, Cinderweaver Living Bomb -10%. Temple of Sethraliss: Faithless Subjugator replaced by Lightning Serpent; routing unchanged.
- Sep 1: Tidebound Grotto (lair) small-group tuning: Frost Orb damage -33% (Normal/Heroic) / -17% (Mythic) for lower sizes; Frost Orb aura 12s (was 16s); Nymrissa/murlocs health -10% lower sizes.
- Sep 17: Ruby Life Pools Blazebound Destroyers/Primalist Flamedancers now always contribute enemy forces (tooltip no longer shows contribution).
- Oct 13 (announced Oct 12): Altar of Fangs Primal Serpent Piercing Hiss -25% damage, +10% cooldown; Ravenous Descendant health -9%; Twinfang Harrower health -6%, Paralyzing Shot periodic -20%, duration 14s (was 20s); Ritual Chieftain Blood Sacrifice absorb -12%; Rattling Writhe health -6%, Rattle -25%; Bloodletter health -5%; Ascendant Serpent health -21%; Living Venom health -25%, Venom Burst -50%; Rav'i Carrion Burst periodic -10%; Zul'jan Axegrinder -15%. Murder Row Zaen Fire Bomb -33%. Ruby Life Pools: Earthbound's Imprint impact -21% / periodic -13%; Defier Draghar health -27%; Living Bomb now dispellable (no explosion if dispelled); Thunderous Stomp -18%; Ryvati Tempest Stormshield 15% max health (was 20%); Kokia Blazebound Firestorm health -12.5%, Inferno -18%, periodic -14%. Temple of Sethraliss Static Anomaly Spark Step -25%. Blinding Vale: Sporeblight Belcher health -11%, Spouting Floret -16%, Belch Sore -16% and 3 projectiles/tick (was 5); Radiant Spellsower Light Bolt Volley -16%; Lightwarden Ruia Lightfire -15%, Pulverizing Strikes -12%; Ziekket Lightspawn Lasher health -10%, Lightspore Shot -16%, Oozing Xylem -16%, Vicious Regrowth buff 20% (was 30%). Voidscar Arena: Feral Saberon Savage Leap cooldown +25%; Chitigoth Insidious Aura 8s (was 10s); Brutal Overseer slam stacking 8% (was 10%); Atroxus Poison Splash -11%, Toxic Aura -20%; Charonus Condensed Mass -20%.
- Aug 31/Sep 2/Sep 4/Sep 9/Sep 10/Sep 21 fixes with no number change (Den of Nalorakk, Murder Row, Temple of Sethraliss, Omnium Folio) omitted.

##### Delves
- Sep 1: Trinkets no longer drop as abundantly in Delves.
- Aug 31: Gnarldor Isle "Minchi's Osseous Adventure" needs 4 bone piles (was 6).
- Aug 21: only one Oddball Ingredient can be carried at a time (Delve variant mechanic).
- Sep 24: Oddball "Ingredient" in Shadow Enclave "Infiltrate and Ameliorate" teleports if dropped in the pit.
- Sep 9: Bountiful Coffers now rewards Zul'jarra's Forces reputation (fix).

##### Prey
- Aug 20: Toxic Snare damage and slow decreased. Aug 25: Pack Hunters/Ambushers no longer spawn Venom-Bloated Pythons.
- Sep 9: Ral'kala: players may receive 500 Corrosive Coin daily on each character that defeats him after Preyhunter's Journey rank 6 (was first character only).
- Sep 10: Afflicted and Tormented Soul buff is no longer removed on death, entering a battleground/arena, or switching specializations.

##### Great Vault / crests / item level / upgrades
- Aug 26: Offered Silvermoon Splendor in Great Vault can still be selected and grants a Nebulous Voidcore. Raid armor from Coiled Altar and Ula'tek obtained via Vault or Voidcore rolls can now be catalyzed (existing items fixed). "Overflowing" caches at max Renown now contain Veteran Mistcrests during Season 2.
- Sep 1: Midnight World Quests reward Adventurer Crests again (fix).
- Sep 2: remaining Great Vault items that couldn't be catalyzed fixed; non-armor items no longer appear convertible.
- Aug 28 post (live Sep 1): Raid Bonus Roll eligibility rule (see Raids).
- Sep 4: some non-set class armor no longer appears eligible for redundant Catalyst conversion.

##### Professions & crafting
- Aug 14 post: maximum number of Sparks raised to 4 (was 3 for some players, 2 for others), effective weekly reset Aug 18. Aug 25 / Sep 2 / Sep 15: missing Sparks of Tides restored (login delivery Sep 15); background process removes over-grants.
- Aug 19/Sep 1: weekly quests "Midnight: Vaults of Atal'Utek", "Turn Back the Surge", "Sparks of War: Eversong Woods" tooltips no longer claim two Sparks of Tide (UI typo; rewards unchanged).
- Aug 27: Contract: Zul'jarra's Forces now applies to the whole Warband.
- Aug 31: Satchel of Corrosive Coins (Er'iyne) no longer unique.

##### Housing
- Aug 21/25: Decor Catalog preview shows accurate Voidlight Marl prices for Silvermoon decor sold by the Disguised Decor Duel Vendor.
- Sep 4: Vacation Season endeavor Secret Souvenir credit fix (retroactive). Sep 22: Rustbolt Jetpack no longer errors in unstable decor (cosmetic).

##### Systems & currencies
- Sep 15: Coiled Isle Curse Surges now rotate every 30 minutes (was 45 minutes).
- Aug 31: Housewarming housing quest groups listed under Questing (was Custom) in Premade Group Finder.
- Sep 9: achievement Soft Underbelly is now account-wide.

##### World events
- Sep 29: Brewfest: Coren Direbrew drops have required level set to the receiving player (low-level can trade, must reach level to equip).
- Oct 12: Hall of Fame for The Venomous Abyss closes at Oct 13 reset.

##### Items & trinkets
- Aug 19: Aman'muso, Warlord's Vengeance restricted to main-hand slot again (dev note: recent change caused adverse incentives for certain specs; Zatha'tek, Breath of Corruption unaffected). Companion Command Crystal now bind-on-pickup (Aug 20).
- Aug 18 post (applied Aug 25): Aqirbane Reliquary now grants a smaller quantity of all secondary stats (was a large quantity of only Critical Strike); first on-equip effect unchanged; second on-equip effect now increases a random secondary stat (was only Crit) while decreasing the other three.
- Aug 21: Hex Lord's Dooming Idol stacks no longer removed at end of an M+ boss encounter. Aug 27: Sszorak's Ferocity tornado visible only to wearer, smaller. Sep 3: Zul'jin's Guillotine Technique (Perfected Guillotine) no longer targets non-combat enemies for second target. Sep 4/9: Preternatural Antivenom absorb cap and wearer-only fixes.
- Sep 22 trinket tuning (announced Sep 15): Preternatural Antivenom healing +75%; Seed of Radiant Hope cooldown 1 min (was 1.5), healing +40%; Mycolic Medicine effect frequency +33%, healing +58%; Unstable Felheart Crystal cooldown 1.5 min (was 2), healing +58%; Ruby Whelp Shell effect frequency +100%, all damage -42%, single-target healing +37%, multi-target healing +5%, stat effects -50%; Gaze of the Alnseer primary stat -10%; Vaelgor's Final Stare Mastery -10%; Algeth'ar Puzzle Box Mastery -25%. Dev note: final raid/dungeon trinket pass for S2.
- Season 1 M+ 0.1%/1% rewards distributed Sep 15. Final cutoffs: 0.1% = NA 4185, EU 4204, KR 4257, TW 4280, CN 4256; 1% = NA 3935, EU 3981, KR 4019, TW 4059, CN 4012. Title and mount (mount delivered to bag after leaving and re-entering Silvermoon).
- PvP trinket set bonus (Gladiator's Distinction) increases primary stat by 20% for damage dealers and tanks (was 15%) from Aug 18.

##### Classes
Planned tuning dates: Aug 18, Aug 25, Sep 1, Sep 22, Oct 6 (additional passes as needed). Pure % tuning below is PvE unless stated; PvP-only changes omitted.

**Death Knight**
- Blood: -6% all ability and minion damage, +15% Death Strike (Sep 22); Death Strike cleave to 2 targets at 60% (was 75%) via Deadly Reach.
- Blood San'layn: Visceral Strength 6% Strength (was 10%), Transfusion +5% Dancing Rune Weapon damage (was 10%) (Aug 18).
- Blood Deathbringer (Sep 22): Exterminate +25%, Reaper's Mark +20%, Wave of Souls +20%; Bind in Darkness +50% Blood Boil (was 30%); Deathly Blows +20% Death Strike (was 12%); Swift and Painful +15% Strength (was 10%).
- Frost: +9% all ability and auto-attack damage (Aug 18); +6% all ability/melee and +15% Obliterate (Aug 25); +15% Howling Blast main target, +15% Obliterate, +20% Frost Strike, +10% melee (Sep 1); Frostreaper +100%, Obliterate +10% (Sep 22). Venomous Abyss 2-set: 1% attack speed per stack (was 2%), Icy Death Torrent +2% per stack (was 4%) (Aug 18).
- Unholy: Sep 22 Scourging plague eruption 65%/100% (was 50%/70%); Blightfall deals 200% of remaining plague damage (was 100%); Oct 6 Blightfall back to 100% (was 200%) plus Augmentation Reattribution attribution fix. San'layn (Sep 22): Infliction of Sorrow 75% (was 30%), Thrill of Blood Dread Plague +20% (was 10%), Frenzied Bloodthirst +5% Death Coil/Death Strike per stack. Unholy Devotion attack-speed neutral-effect bug fixed Aug 25; Plague Erupt crit and damage-modifier bugs fixed Aug 31/Sep 1/Sep 23.

**Demon Hunter**
- Devourer: Aug 18 +14% all ability damage, Reap/Cull/Eradicate -12%, Eradicate AoE 90% of base (was 85%); Venomous Abyss 4-set now generates 2 soul fragments (was 8) and Reap +10% (was +20%). Sep 22 Collapsing Star primary +25%, Consume/Devour +8%; Oct 6 Consume/Devour +8%, Reap/Cull +8%, Eradicate primary +8%, Collapsing Star primary +8%, The Hunt initial +10%, Voidblade +10%.
- Havoc: +3% (Aug 25), +4% (Sep 1). Aldrachi Reaver (Sep 22): Art of the Glaive enhanced strikes +15% (was 10%) and +30% (was 20%); Reaver's Glaive +25%; Reaver's Mark 7% (was 6%); Broken Spirit shatter chance 20% (was 15%).
- Vengeance: Mastery Fel Blood +24% effectiveness (Aug 25); Sep 1 Demonic Wards 15% (was 12%), Void Reaver Frailty 6% (was 5%), Fel Devastation healing +25%. Aldrachi Reaver (Sep 22): Art of the Glaive 15%/30% (was 10%/20%), Reaver's Glaive +25%, Reaver's Mark 8% (was 7%).

**Druid**
- Balance +4% (Sep 1); Shred +10% all Druid (Sep 1).
- Feral: +5% abilities, +10% auto-attack, +10% Ferocious Bite (Sep 1); Wildstalker Patient Custodian 10% (was 8%) and Bursting Growth +15% (Sep 22). Oct 1 Rampant Ferocity single-target trigger fix. Sep 2 Unseen Predator targeting fix.
- Restoration: Aug 18 +4% healing, +20% damage; Aug 25 4-set Genesis +8s (was +4s), Rejuvenation/Germination +15%, Wild Growth +10%, Nature's Bounty 10% of Regrowth (was 20%), Everbloom 5 targets (was 6) at 48% of Lifebloom final heal (was 40%); Sep 1 +4% healing; Sep 22 +4% healing, Photosynthesis no longer triggers from others' HoTs.

**Evoker**
- Augmentation (Sep 22): Eruption +15%, Fire Breath +60%, Upheaval +40%, Blistering Scales +100%.
- Devastation (Sep 22): Pyre +10%, Unbound Flame +25%, Fire Breath +5%, Azure Strike/Sweep +50%, Shattering Star +10%; bigger buff to Flameshaper than Scalecommander per dev note.
- Preservation (Aug 25): Verdant Embrace +25%, Living Flame +20%, Dream Simulacrum +40% Verdant Embrace healing (was +30%).

**Hunter**
- Beast Mastery: Aug 18 4-set Cobra Shot gets Beast Cleave at 30%/stack (was 20%) or +20% damage/stack (was 15%); Aug 25 Wild Thrash +300% against 3+ targets (was +200%), Beast Cleave 70% (was 55%); Sep 1 +7% all damage.
- Marksmanship (Sep 22): Trick Shots ricochets 75% (was 60%), Volley +10%.
- Survival: +4% (Aug 25), +7% (Sep 1); Sep 22 Wildfire Bomb +20% damage but primary-target bonus 50% (was 80%); Oct 1 untalented Wildfire Bomb periodic +20%.

**Mage**
- Arcane: +3% (Aug 18); Venomous Abyss 2-set Arcane Missiles bonus 5% (was 20%); 4-set Cumulative Power 3% per stack (was 5%).
- Fire: +3% (Sep 1); Sep 22 Meteor DoT +100%; Frostfire Dualcasting Adept Flamestrike +15% (was 10%); Sunfury Burden of Power Flamestrike +6% (was 3%).
- Frost: Aug 25 Ice Barrier absorb 35% max health (was 30%), Blizzard +10%, Frostbite Shatter +10%, Frostfire Isothermic Core Meteor +25%; Sep 1 +6%; Sep 22 Frozen Orb +15%, Comet Storm +50%, Glacial Assault comet +50%, Frostbite Shatter +10%.

**Monk**
- Brewmaster: +3% and Celestial Brew/Infusion absorb +20% (Aug 25); Oct 6 Quick Sip purifies 8% Stagger per 3s Stagger duration gained (was 5%), Pretense of Instability 10% dodge for 8s (was 5s).
- Mistweaver: +8% healing and 4-set activation +33% (Aug 18); +5% healing and 4-set 25% (was 20%) (Sep 1); Sep 22 +5% healing, Vivify +15%, Sheilun's Gift +15%; Oct 6 Invigorating Mists +15%, Enveloping Mist +15%.
- Windwalker: +4% (Sep 1); Sep 22 melee auto-attack +25%, Dual Threat +20%, Rising Sun Kick +8%.

**Paladin**
- Protection: Sep 1 Blaze of Glory +150%, Consecration +30%, Divine Guidance +30%; Sep 22 +6% ability damage.
- Retribution: Aug 18 +6% ability damage (two entries, Aug 15 and Aug 18); Aug 25 4-set Divine Arbiter main target +150%, secondary +75%; Sep 22 Templar Hammer of Light +50%, Empyrean Hammer +12%.

**Priest**
- Discipline: Aug 18 -30% damage, Entropic Rift +20%, Atonement converts 46% of damage into healing (was 32%), Void Shield reflects 10% (was 15%); Sep 1 Shadow Mend mana -20%; Sep 22 Atonement healing +40% outside raid/battleground instances, Penance mana -20%.
- Holy (Aug 18): Enlightenment mana regen +25% (was +10%); Oracle: Words of the Wise +40% Holy Word Serenity/Sanctify (was +10%), Prompt Prognosis +55%, Preventive Measures +40% Prayer of Mending (was +15%).
- Shadow (Sep 22): Mind Blast, Void Blast, Shadow Word: Death, Shadow Word: Madness, Mind Flay, Mind Flay: Insanity each +15%; Psychic Link 20% (was 25%); Shadeburst -5%.

**Rogue**
- Assassination +4% (Aug 18). Subtlety +6% and Venomous Abyss 4-set effectiveness 60% (was 100%) (Aug 18).
- Subtlety Trickster: Sep 22 Unseen Blade +50%, Coup de Grace +30%; Oct 6 Fazed 7% (was 5%), Unseen Blade +15%, Coup de Grace +10%.

**Shaman**
- Enhancement: +5% (Aug 18); Oct 6 +4% all ability/auto-attack, Lava Lash +35%.
- Restoration Farseer: Natural Harmony bug fix, Nature's Guardian +10% not +20% (Sep 1).

**Warlock**
- Aug 25 all demons: Imp, Voidwalker, Sayaad, Felhunter +350%.
- Affliction (Aug 25): Unstable Affliction +15%, Hellcaller Blackened Soul +20%, Wrath of Nathreza +35%, Shadow of Nathreza +25%, Agony +20%, Corruption +15%, Hellcaller Wither +10%.
- Demonology: Aug 18 Venomous Abyss set bonus Wild Imp Implode 350% main target (was 250%), 315% others (was 225%); Aug 25 Shadow Bolt +35%, Demonbolt +30%, Wild Imp +20%, Summon Felguard +20%, Dominion of Argus demons +20%, Call Dreadstalkers +30%.
- Destruction: Rain of Fire +30% (Aug 25).

**Warrior**
- Fury: Aug 18 +6% all damage; 4-set Bloodthirst +10%, Recklessness crit bonus per Bloodthirst 3% up to 6% (was 5% up to 10%). Slayer Executioner double-value bug hotfixed before Aug 18 (dev note).
- Protection: Fight Through the Flames reduces Magic damage 8% (was 6%) (Aug 25).
- Mountain Thane (Fury and Protection, Sep 22): Lightning Strike +50%, Ground Current +50%.

**Cross-class mechanics/interface (non-tuning)**: Aug 20-Sep 10 Cooldown Manager tracking added for Dark Simulacrum, Flash Heal (Disc/Shadow), Stellar Amplification, Thistle Tea (both versions), Arms 4-set Winding Up buff, Rend, Prot 2-set Vengeful Shield buff; Bladestorm now an important nameplate aura. Balance Twin Moons range now scales with target combat reach (Sep 4).

### 12.1.5 (2026-10-13 → 2026-11-30)

#### Hotfixes and tuning, 2026-10-13 → 2026-11-30

##### Raids (The Venomous Abyss)
- 2026-10-13 Sszorak: time to reach 100 rage +5s on Mythic.
- 2026-10-13 The Coiled Altar (Mythic): Toxic Deluge Phase 1 initial orbs 10 → 8; Virulent Mutations Phase 1 5 → 4; Virulent Mutation / Mutagenic Venom radius 8 → 6 yd; Dreadmarch targets 4 → 3. All difficulties: Manifestations of Dread show red glow immediately on fixate, despawn if fixated target dies (no re-fixate), detection/stun angle +10 degrees; Eternal Nightfall cast +2s.
- 2026-11-05 Entombed Sentinels: max Blood Venom pool scale reduced (Heroic/Mythic); pool duration 5 min → 2 min (Mythic).
- 2026-11-05 Twin Fangs: Visceral Burst -40% (Mythic).
- 2026-11-05 The Coiled Altar: Axegrinder move speed -20% (all) and damage -20% (Mythic); Gloombomb -20% (Mythic); Venom Rupture -15% (Mythic); Malevolent Resonance -60% (all); Gravebound Soul Fragments +2s (Mythic); Spiteful Soulcoilers from Spiritcackle 2 → 1 (Mythic, matches Heroic).
- 2026-11-06 Vashnik, the Malignant: Malignance damage -37% (Mythic); Malignance DoT duration now 16s (Mythic).
- 2026-11-06 Ula'tek (went live 11-06, ahead of the hotfix post): LFR/Normal/Heroic health scaling reworked for smaller raids (Ula'tek, Blightscale Rawling/Viper/Shrieker, Weakened Doomscale; base health lowered). Ula'tek health -15% Heroic. Unchecked Rage -61% all. Caustic Waves impact -32% H/M; DoT -75% N / -61% H / -89% M. Malice -63% N/H, -45% M. Virulent Spit -46% LFR, -33% N/H, -36% M. Falling Debris -46% LFR, -33% N/H, -77% M. Viscous Echoes impact -53%, DoT -25% (all). Fewer eggs from Call of the Serpent (N/H); fewer Serpent's Bite targets (all); fewer Grasping Fangs targets (N/H). Heroic P2: 2 fewer eggs per side (8/side); Heroic P3: no extra Caustic Waves from Spectral Tails. Mythic: Noxious Splash initial -33%, DoT -84%; Putrid Membrane 30s → 20s.
- 2026-10-16 Coiled Altar achievement "Watch Out Behind You" fixed for raids over 20 players (achievement fix only).

##### Mythic+
- 2026-10-13 Dungeon tuning (health/damage cuts, S2 pool):
  - Altar of Fangs: Primal Serpent Piercing Hiss -25% dmg, +10% cooldown; Ravenous Descendant -9% HP; Twinfang Harrower -6% HP, Paralyzing Shot -20% periodic, duration 20s → 14s; Ritual Chieftain Blood Sacrifice absorb -12%; Rattling Writhe -6% HP, Rattle -25%; Bloodletter -5% HP; Ascendant Serpent -21% HP; Living Venom -25% HP, Venom Burst -50%; Rav'i Carrion Burst -10%; Zul'jan Axegrinder -15%; High Evolutionist Evolve more visible.
  - Murder Row: Zaen Bladesorrow Fire Bomb -33%. 2026-10-16: Murder in a Row barrels show a safe-radius visual; players must stand closer to a barrel to be protected (fix).
  - Ruby Life Pools: Earthbound Guardian imprint impact -21% / periodic -13%; Defier Draghar -27% HP; Primalist Cinderweaver Living Bomb now dispellable (no explosion); Storm Warrior Thunderous Stomp -18%; High Channeler Ryvati Tempest Stormshield absorb 20% → 15%; Melidrussa Infused Whelp Cold Claws cooldown up; Kokia Blazebound Firestorm -12.5% HP, Inferno impact -18%, periodic -14%.
  - Temple of Sethraliss: Static Anomaly Spark Step -25%.
  - The Blinding Vale: Sporeblight Belcher -11% HP, Spouting Floret -16%, Belch Sore -16%, projectiles/tick 5 → 3; Radiant Spellsower Light Bolt Volley -16%; Lightwarden Ruia Lightfire -15%, Pulverizing Strikes -12%; Ziekket Lightspawn Lasher -10% HP, Lightspore Shot -16%, Oozing Xylem -16%, Vicious Regrowth buff 30% → 20%.
  - Voidscar Arena: Feral Saberon Savage Leap cooldown +25%; Chitigoth Insidious Aura 10s → 8s; Brutal Overseer slam stacking 10% → 8%; Atroxus Poison Splash -11%, Toxic Aura -20%; Charonus Condensed Mass -20%.
- 2026-10-23 Den of Nalorakk Echoing Maul location and Murder Row Nibbles Fel Spray area fixed (no numbers).
- 2026-11-24 Ascendant Venomstones from Mythic Keystone: +10 = 1, +14 = 2, +18 = 3 (see Great Vault section).

##### Delves & Labyrinths
- 2026-11-24 Delve Bountiful Coffers (Tier 11) drop 1 Ascendant Venomstone.
- 2026-10-14 Dundun returned and hides in Bountiful delves again.
- 2026-10-14 Ancient Hash'ey Battle Art enchantment max item level 334 → 344. 2026-10-20: its glove enchants can be applied to Warbound Until Equipped items; 2026-10-14: effects no longer trigger outside delves and the Labyrinth of Kindo'jan.
- 2026-10-15 Labyrinth: Impressive Treasure Chest / Pile / Trove require level 80 to loot (was 90). 2026-10-21: "A Golden Opportunity" lever usable at level 80+.
- 2026-10-21 Labyrinth: players can hold up to 4 stacks of Carrying a Jan'alai Tear (was 1); Kinduru in De Empire's Rest antechamber lets you leave the labyrinth on the Kindo'jan scenario.
- 2026-10-16 Loa-Blessed Wayfarer mount and Loa-Blessed Victory toy are granted by speaking to Kinduru after completion if you left without looting the Ancestral Bounty chest.
- 2026-10-16 Labyrinth/delve creatures and bosses no longer over-scale health/damage in groups; Valeera Stagger fixed with a healer present.
- 2026-10-20 Spirit Conduit Loa powers can no longer be used during the Kindo'jan fight.
- 2026-10-27 Labyrinth scenarios now grant Great Vault credit (some were not).
- 2026-10-19/20 Achievement Fabled: Let Me Solo Him: Kindo'jan extended to weekly maintenance 2026-10-27.
- 2026-10-14 Quests: Ancient Foes in the Vaults of Atal'Utek now reward Primordial Venom Motes to players in raid groups.

##### Prey
- 2026-11-24 Nightmare Prey Equipment Caches drop 1 Ascendant Venomstone.

##### Great Vault / crests / item level / upgrades / Venomstones
- 2026-11-24 Ascendant Venomstone drops: Mythic raid boss 4, Heroic raid boss 2, M+ +10 = 1, +14 = 2, +18 = 3, Delve Tier 11 Bountiful Coffer 1, Nightmare Prey Equipment Cache 1.
- 2026-10-20 Ascendant Venomstones available after the quest "Ascending with Venomstones".
- 2026-10-23 Items upgraded with Ascendant Venomstones no longer get incorrect item levels (fix).
- 2026-10-20 Mistcrests are now uncapped.
- 2026-10-20 Conquest and Bloody Tokens uncapped; Spoils of War buff live (+50% Conquest, +40% Honor in BGs and Arenas); Venomous Equipment Chest purchasable from conquest quartermaster Irissa Bloodstar.
- 2026-10-20/21 Nebulous Voidcore: spending on any Season 2 bonus roll source completes "A Nebulous Endeavour"; bonus roll item preview display fix (display only).

##### Professions & crafting
- (none beyond the Hash'ey enchant ilvl cap under Delves & Labyrinths.)

##### Housing
- 2026-10-30 Botanist Gril'ka (Nagrand plant decor) source tracking fixed (no claim change).

##### Systems & currencies
- 2026-10-20 Quest "Not Quite Nalorakk" furbolgs restored; "To Be Changed" (Voidstorm) and Skardyn Behemoth "Draw Its Ire" fixed (quest bugs, listed for completeness only).

##### World events
- 2026-10-14 Aqir Invasions: final boss now randomizes among the three types (fix).
- 2026-10-26 Hallow's End (Neighborhoods): one chest per Shade of Seabreaker Skoloth capture; can exit combat with it (2026-10-23).

##### Classes (PvE only; effective 2026-10-27)
- Feral Druid: all damage +5%.
- Restoration Druid: Verdancy healing +60%, Regrowth +10%, Improved Swiftmend 30% → 40% Swiftmend healing (talent-value change; dev note: aimed at 5-man burst).
- Marksmanship Hunter: Trick Shots ricochet bonus on Aimed Shot / Rapid Fire 75% → 85% (talent value); Explosive Shot +10%, Volley +10%.
- Fire Mage: all damage +5%.
- Subtlety Rogue: all ability damage -8% (rolls back 12.1.5 compensation buff); Trickster hero tree: Fazed 7% → 5% damage increase.
- Affliction Warlock: Unstable Affliction +20%.
- Destruction Warlock: Rain of Fire +20%.
- Mistweaver Monk: Mistline now reliably heals the lowest-health target (fix).
- Fixes with no number changes: Guardian Druid (Rebirth mana in bear form, Heart of the Wild castable, Persistence armor), Resto Druid Nature's Bounty/Abundance (10-14); Enhancement Shaman Voltaic Blaze secondaries vs Ula'tek (10-26), Surging Elements on CDM (10-23); Warlock summon targeting and Cooldown Manager Summon Darkglare (10-23/26).
- PvP-only tuning (10-27) skipped.

##### Items & trinkets
- 2026-10-20 The Void Eruption effect on Kith'ix armor pieces can no longer hit targets you aren't in combat with.
- 2026-10-21 Jan'thrazet, the Soul Fang trigger reliability for healers fixed; Gebbo's Bottomless Bag Seriously Sharp Seashell no longer breaks stealth/invisibility.
- 2026-10-15 Faction-specific mounts visible in Mount Journal for opposite faction (fix).

### 12.1.7 (2026-12-01 → 2026-12-19)

Sources: Tier-1 blue-post thread "Midnight Hotfixes - December 15" (opened 2026-12-03), restore post (2026-12-08), two articles in patch-notes/12.1.7.md.

#### Hotfixes and posts, 2026-12-01 → 2026-12-19

##### Raids
- 2026-12-08 — The Nighthold / Gul'dan: The Demon Within could fail to cast Will of the Demon Within, blocking progression; fixed.
- 2026-12-07 — Venomous Abyss / Ula'tek (Mythic): Blightscale Spawn in Stage 02 could not be picked up after removing Hardened; fixed, "with weekly realm maintenance" (so live only after the next reset maintenance).
- 2026-12-07 — Vantus Runes can be reapplied after losing the buff (previously blocked).
- 2026-12-02 — Disconnects in Silvermoon City and the Venomous Abyss raid fixed.

##### Talebound (tuning; full detail)
- 2026-12-09 — Red Hollow tutorial and ALL Tales on Normal: enemy health -20%; enemy spell damage -33%; enemy auto-attack damage -33%.
- 2026-12-09 — Stagger duration vs normal enemies 1 s (was 0.75 s).
- 2026-12-09 — Witch: Winter Spiders large-spider damage +20%; Feline Communions' Stars +15%. Slayer: Shrapnel Round +10%; Minefield +12.5%; Explosive Shot +10% / +7.5% / +5% at empower 1/2/3. Inquisitor: Condemn periodic damage +30%.
- 2026-12-09 — Tales of Valor earned 50% faster. Scribe talents: with 3 power choices, at least one is a Scribe power while any unlocked Scribe talent remains; fully-unlocked class always gets 3 choices.
- 2026-12-11 — Power Glass Cannon: now reduces max Barrier by 50% (was flat 30).
- 2026-12-11 — Normal difficulty softened (CC removed / fewer adds / longer pauses) across Greenthistle Wood (Ylska, Granny — Grasping Vines now 2 vines, was 3; Mobog), Greywake's Expedition (Zzyg'th; Chathoa Gifts from Beyond 3x, was 4), Grove of the Night Court (Maernok, Tilywth). Guard now blocks Vampire Bat Wicked Dive CC, no longer blocks Konrad's Massed Push CC.
- 2026-12-11 — Grove of the Night Court: players no longer attacked immediately on entry; Darkhaven Alexandre Dozsenc reset bug fixed.
- 2026-12-15 — Each time an extra life is expended, the reviving player receives 4 additional potions.
- 2026-12-15 — Darkhaven Konrad Hymn of the Undying soft-lock fixed; Mobog Smash safe-location indicator, Maernok/Tilywth visual cues added.
- 2026-12-08 — End-of-tale portals repeat/missing fixed; Quillgrave library book visuals; Arcanist tutorial no longer needs "Alkahest" click; Konrad pulls players stuck behind Phalanx; Zzyg'th unattackable after Naga Shrines fixed; Fear of Heights feathers fixed.
- 2026-12-07 — GamePadEnabled now on by default; Talebound XP potions no longer require another potion.
- 2026-12-09 — Out-of-bounds stuck loop fixed; Konrad can no longer be pulled from outside the cathedral.

##### Omnium Folio (Systems)
- 2026-12-15 — Damage and healing runes +200%; Rune of Empowerment effect 50% (was 20%). Dev note: base tuning lifted because of the larger S1->S2 item-level jump; also raises the new Rune of Critical Mass; Empowerment was set lower in 12.1.7 than 12.1 and is brought up by a smaller amount.
- 2026-12-09 — Quest "Seeking Knowledge: Memories and Tales" no longer requires exactly 40 Imprinted Tales.
- 2026-12-08 — Rune of Critical Mass could pull an out-of-combat target into combat when Rune of Unleashed Fire procced; fixed. Damage dealers had fewer Folio procs than tanks/healers; fixed.
- 2026-12-07 — Rune of Unleashed Fire now triggers on targets with Rune of Lingering; failed procs no longer disturb Unleashed Fire's RPPM.
- 2026-12-04 — Runes could target out-of-combat creature if main target became immune; fixed.
- 2026-12-02 — Runic Archive Orb no longer drops from Echoes of the Worldcore questline for characters who haven't done the Folio intro; skip via Magister's Missive on the balcony leaving Silvermoon toward Isle of Quel'Danas.

##### Systems & currencies / Reputation
- 2026-12-15 — Nightfallen reputation reset bug fixed; affected characters restored to Exalted; newly created Nightborne characters auto-Exalted with Nightfallen for the duration of Echoes of the Worldcore.
- 2026-12-04 — Some reputations could reset when engaging older content; fixed.

##### Housing
- 2026-12-04 — Winter Veil Pine Tree decor can now be added to the catalog.
- 2026-12-08 — Runed Night Fae Font and Valdrakken Walkway Arch now have subcategories (blank, fences).

##### UI / settings
- 2026-12-04 — Bug that could lose macros, UI settings, or keybinds fixed (introduced by the Talebound launch).
- 2026-12-08 post — Account-wide keybindings, macros, Edit Mode layouts, CVars rolled back to the last backup before Echoes of the Worldcore during downtime Wed 2026-12-09 (Thu 12-10 EU/KR/TW). Recovery of post-update changes: copy .old files from a WTF backup, rename (macros-cache.old -> macros-cache.txt; bindings-cache.old -> bindings-cache.wtf; config-cache.old -> config-cache.wtf; edit-mode-cache-account.old -> edit-mode-cache-account.txt); leave cache.md5 alone; back up WTF before first login after recovery.
- 2026-12-07 — MSAA + DirectX 11 visual issue fixed.

##### Classes
- 2026-12-02 — Parry and Dodge were not being gained from stats; fixed. Death Knights could not Runeforge; fixed.
- 2026-12-07 — Hunter: Animal Companion talent now grants the bonus pet slot in the Stable UI.

##### Items / world / misc
- 2026-12-15 — Shadowbound Storybook can no longer be ridden indoors.
- 2026-12-07 — Primeval Skyfriend mount texture fixed.
- 2026-12-15 — Dreaming Festive Reindeer (Winter Veil) returned to ground level.
- 2026-12-02/07/04 — Lorewalking Jaina: Mount Hyjal->Theramore teleport and Vereesa dialog fixed; Turalyon visibility / Tyr-Brinthe scene fixes in "The Coreway Advance", "Access Granted", "Family Road Trip".

(Nothing in the input on Mythic+, Delves, Prey, Great Vault, crests/ilvl, or Professions beyond the articles below.)

#### Talebound rewards (article)
Source: worldofwarcraft.com/en-us/news/24317867, Tier-1, all LIVE in 12.1.7.
- **Bound Silver**: Warband-bound currency from quests, achievements, progress in Tales of the Storyteller. **Ducats**: collected during runs; convertible into Talebound progression resources and Bound Silver; after a tale is complete, trade Ducats at Quillgrave for Bound Silver and other rewards.
- Spend Bound Silver on transmog sets, weapons, mounts, housing decor, pets at the **Talebound store** (character select screen, Game Menu, or Nib in Quillgrave). Companion pets cost 2000 Bound Silver each (Bewitching Familiar, Hex-Cursed Manifestation, Inquisitor's Messenger, Zyg-ee, Slayer's Faithful Tracker). (Per-item transmog/mount/decor prices are in the verbatim article, not distilled.)
- **Traveling Raven** in Silvermoon City: achievement-linked Warband rewards. Gear/power-relevant ones:
  - Cache of Champion Treasures (Champion item, Vaults of Atal'Utek): any story on Normal. Cache of Heroic Treasures: any story on Veteran; any on Heroic; Final Confrontation with all 3 classes on Normal; same on Veteran. Cache of Mythic Treasures (Mythic item): Final Confrontation with all 3 classes on Heroic.
  - Mistcrest pouches (20 each): 100,000 Ducats earned = Champion; 200,000 and 300,000 = Hero; 400,000 and 500,000 = Myth.
  - Venomstone Cache (10 Ascendant Venomstones): Final Confrontation on each of Normal, Veteran, Heroic.
  - Nebulous Voidcache (1 Nebulous Voidcore): fully unlock Inquisitor / Slayer / Witch Scribe improvements (3 total).
  - Voidlight Marl: 2,500 (one puzzle), 5,000 (all puzzles), 5,000 (enable every Antiquarian relic).
  - Outfitter's Crate (armor fully upgraded), Packed Alchemy Crate (all Arcanist formulas), four Wisdom items (+10% XP 2 hrs, level 89 or below, Warband-bound) for all puzzles in each of Darkhaven / Greenthistle Woods / Graywake's Expedition / Court of Night.
  - Toys: Wood-Cursed Hearthstone (all tales + Final Confrontation any difficulty), Hexed Tiny Tome (hear all stories).
- Achievements: Final Confrontation unlocks "The Fate of Quillgrave" Warband Camp; Heroic Final Confrontation per class gives titles (Witch "of the Crooked Path", Slayer "Monster Hunter", Inquisitor "of the Sacred Flame"); "Stories to Share" title "Listener".

#### Season 2 reward retrospective (article)
Source: worldofwarcraft.com/en-us/news/24316984, Tier-1.

##### LIVE now (Season 2, 12.1.x / 12.1.7)
- Ascendant Mantlestone structure "has also been hotfixed to apply to Season 2" (replacing Venomstone acquisition). Quantities per source: Mythic raid boss 4; Heroic raid boss 2; M+ +10 = 1; +14 = 2; +18 = 3; Delve Bountiful Coffer (Tier 11) 1; Nightmare Prey Equipment Cache 1. Same functions as Venomstones. (Wording ambiguous: see Notes.)
- Review of 12.1 (historical, already live): early Great Vault Voidcores, valuable raid Vault rewards, secondary-stat inheritance on Catalyst class set armor; Heroic Ula'tek loot (cantrip items on final two bosses) judged too strong.

##### Planned for Eclipse (not live) — Eclipse is 12.2, PTR-only
- Season 3: **Fabled items**. Fabled Embers from Mythic raid bosses and 16+ Mythic keystones with a rising weekly cap; combine at the Catalyst into gear with Fabled stats (Chronosurge: haste 6 s; Critical Overpower: crit echo 50%; Readiness; Reaping: below 35% health; Grit: below 35%; Spirit; Vigilance; Warding: absorb for 10 s). ~4 Fabled items per season for consistent high-end players. Mythic raid bosses have a very low chance to drop Resplendent Fabled Ember (untradeable personal loot); Xal'atath always drops one Fabled Titan Framework on Mythic (group loot).
- Voidcore timing: weekly purchase and Great Vault Voidcores return to a later start — first available "with the release arriving after the Eclipse content update" (i.e. Season 3 start is without them).
- Worldcore raid in Eclipse: BiS spread across more bosses, fewer obvious Voidcore bonus-roll choices.
- Mythic+ itemization: from Eclipse, Versatility appears less often on M+ loot.
- Season 3: Ascendant Mantlestones unlock "eventually" (Venomstone successor, per-table amounts above apply to the S3 design too); Mantle Vault referenced; Fabled and Season 3 items testable on the Eclipse PTR.

## KB file impact map

CHANGED = a note, post or game-data diff names something the file states. NEW = create. Everything else not on 12.1.7 is RESTAMP (skimmed by folder), regenerated, or listed under Not swept.

| file | verdict | why |
|---|---|---|
| `endgame/mythic-plus/season-1-overview.md` | CHANGED | Final S1 M+ title cutoffs (Sep 15, Tier 1): NA Umbral Champion 3935 / Umbral Hero 4185 (KB says 3960/4211 'FINAL'). Other regions in the 12.1 archive. |
| `endgame/mythic-plus/rating-and-rewards.md` | CHANGED | S1 cutoffs 3960/4211 → NA 3935/4185 (+EU/KR/TW from the Sep 15 post). S2 Keystone Hero 'Insidious Venomstone … unverified' → Ascendant Venomstones drop from M+ +10/+14/+18 = 1/2/3 (hotfix 2026-11-24). Add Midnight Keystone Myth: Season 2 (3600 → 'the Venomous Contender' + Timelost Saddle). |
| `endgame/weekly-checklist.md` | CHANGED | S1 cutoffs 3960/4211 → 3935/4185. Turbulent Timeways is running again 2026-12-01 → ~2027-01-26 (12.1.7). Orin Straylight sells +1 Nebulous Voidcore/week (12.1.5). Ascendant Venomstones (10 → ilvl raise on max S2 weapon/trinket/neck). Crest cap lifted 2026-10-20. Prey catch-up live (12.1.5). |
| `classes/demon-hunter/devourer/gearing.md` | CHANGED | Tier 4-set: Soulburst generates 2 Soul Fragments (was 8), Reap +10% (was 20%) (Aug 18). Aqirbane Reliquary now grants smaller amounts of all secondaries rather than large Crit, so 'Mastery overtakes Crit once you hold Aqirbane' needs re-checking against the hotfix text. |
| `classes/warlock/demonology/gearing.md` | CHANGED | Tier set Implode effectiveness 350% main / 315% others (was 250/225) (Aug 18). The post calls it the 2-set; the KB's maxroll capture lists it under 4-set — resolve the label from the archive text. |
| `classes/demon-hunter/vengeance/builds.md` | CHANGED | Aldrachi Reaver Art of the Glaive enhanced casts +15% / +30% (was +10/+20); Reaver's Mark 8% (was 7%) (Sep 22). |
| `endgame/mythic-plus/murder-row.md` | CHANGED | Fingers of Gul'dan prefers non-tank players, 4 targets (was 5), 4 Wild Imps (was 3) (Aug 25). Zaen Bladesorrow Murder in a Row safe-spot fix (12.1.5). |
| `endgame/mythic-plus/altar-of-fangs.md` | CHANGED | Carrion Burst periodic damage -10% (Oct 12 post, with 12.1.5); read the archive for the Feeding Frenzy change. |
| `planning/activities/coiled-isle.md` | CHANGED | Curse Surges 'roughly hourly — Tier 3, unverified' → rotate every 30 minutes (was 45), Tier-1 hotfix Sep 15. |
| `endgame/raids/venomous-abyss.md` | CHANGED | Hall of Fame: Ula'tek is full and closed 2026-10-13 — 'Famed Slayer of Ula'tek' is no longer obtainable. Note the new single-boss raid beneath it, The Unbinding of Kith'ix (12.1.5), and Ascendant Venomstones from Heroic/Mythic bosses (Mythic 4, Heroic 2 per boss, 2026-11-24). |
| `endgame/raids/overview.md` | CHANGED | Hall of Fame (first 200 guilds) closed 2026-10-13. Add The Unbinding of Kith'ix (12.1.5): single-boss raid, Story/LFR/N/H/M, Mythic flex 15–25, with Lady Liadrin. |
| `endgame/dawncrests.md` | CHANGED | 'Cap machinery is back in Season 2' / Mistcrest holding cap 100 → 'Mistcrests are now uncapped' (hotfix 2026-10-20; notes: crest cap lifted week of Oct 20). Resolve the @verify-ingame cap markers this answers. Veteran Mistcrests are one of the three payment options for Orin's extra Voidcore. |
| `planning/activities/pvp-conquest.md` | CHANGED | Conquest and Bloody Tokens uncapped (2026-10-20); Spoils of War live (+50% Conquest, +40% Honor); Venomous Equipment Chest now sold by Irissa Bloodstar. |
| `endgame/mythic-plus/season-2-overview.md` | CHANGED | 'Insidious Venomstone … unverified' → Ascendant Venomstones: M+ +10/+14/+18 = 1/2/3 (2026-11-24); 10 raise the ilvl of a fully upgraded S2 Hero/Myth/max Tidal-crafted weapon, trinket or necklace at the Catalyst. Season 2 mid-season refresh is live (12.1.5, 2026-10-13); Midnight Keystone Myth S2 achievement (3600). |
| `systems/professions.md` | CHANGED | Ancient Hash'ey Battle Art enchant max ilvl 344 (was 334) (Oct 14) — edit only the enchant's ceiling, not the gear ladder. Sparks: max Sparks raised to 4 from the Aug 18 reset (Aug 14 post) — check the open Spark-cap @verify-ingame note against it. 12.1.7: Patron Orders for cooldown recipes no longer trigger the cooldown; Herbalism Bountiful Harvests / Mining Plentiful Ores give more Deftness. 12.1.5: recipe drop rates up in Delves; cheaper pre-Midnight crafted decor. |
| `endgame/prey.md` | CHANGED | The file says catch-up is NOT live in S2 (field observation 2026-08-27). 12.1.5 (2026-10-13) added it: below Rank 4, 4000 Journey (a full rank) per hunt, replacing the first-four-a-week bonus; Ranks 4–9: 2000 from each of the first four hunts a week. Afflicted/Tormented Souls no longer usable during a hunt. Nightmare Prey champion chests drop 1 Ascendant Venomstone (2026-11-24). Rewrite the claim; the old observation was true for 12.1.0 only. |
| `planning/activities/prey-weekly.md` | CHANGED | Same Prey catch-up (12.1.5) and the Soul-use restriction; Nightmare Prey champion chest → 1 Ascendant Venomstone. |
| `planning/activities/voidcores.md` | CHANGED | 12.1.5 mid-season refresh: after 'In the Catalyst's Shadow' (Decimus) → 'Prismatic Potential' → 'Umbral Blessings of the Catalyst', Orin Straylight sells one additional Nebulous Voidcore a week for gold, Voidlight Marl or Veteran Mistcrests (from the week of 2026-10-06). |
| `systems/void-forge.md` | CHANGED | Same Orin Straylight extra weekly Voidcore (12.1.5). Also the Ascendant Venomstone research chain at Orin ('Ancient Depths, Ancient Venom' → 'Ascending with Venomstones', 2026-10-20). |
| `endgame/raids/the-unbinding-of-kithix.md` | NEW | 12.1.5 single-boss raid 'The Unbinding of Kith'ix' (C'Thraxxi general, beneath the Venomous Abyss, with Lady Liadrin): difficulties, Mythic flex 15–25, campaign 'The Promise of Tomorrow'. Add every Kith'ix tuning/loot hotfix from patch-notes/12.1.5.md and 12.1.7.md. Model on endgame/raids/venomous-abyss.md's structure; leave boss-mechanic detail as a TODO naming sources if the archive lacks it. |
| `endgame/labyrinths.md` | NEW | 12.1.5 Labyrinth of Kindo'jan: Delve-like nine-chamber mega-dungeon, companion Valeera Sanguinar, own progression/unlocks, Mythic-track gear, wing-at-a-time. Add every Labyrinth hotfix in patch-notes/12.1.5.md and 12.1.7.md (e.g. treasure loot level, Jan'alai Tear stacks, Great Vault credit if stated). Link from endgame/delves/overview.md is optional. |
| `endgame/aqir-invasions.md` | NEW | 12.1.5 Aqir Invasions: zone-wide public events in Eversong or Zul'Aman, 10 minutes every hour, 6 scenario types (3 combat / 3 non-combat), 8 affixes (list them), ending in a boss. Add rewards and any hotfixes from the archives; rewards unknown → TODO naming sources. |
| `endgame/ascendant-venomstones.md` | NEW | 12.1.5 S2 upgrade currency. Unlock: Orin Straylight 'Ancient Depths, Ancient Venom' (2026-10-13) → 'Ascending with Venomstones' (2026-10-20). Use: 10 at the Silvermoon Catalyst raise the ilvl of a fully upgraded S2 Hero/Myth/max-quality Tidal-crafted weapon, trinket or necklace (the archive may say by how much). Drop table (hotfix 2026-11-24): Mythic raid boss 4, Heroic raid boss 2, M+ +10/+14/+18 = 1/2/3, Tier 11 Bountiful Coffer 1, Nightmare Prey champion cache 1. The 12.1.7 reward-retrospective article discusses 'Mantlestones' for Season 3 and says the structure was 'hotfixed to apply to Season 2' — do NOT rename the S2 currency without a Tier-1 source; flag it. |
| `classes/demon-hunter/devourer/builds.md` | CHANGED | 12.1.5: talents reshuffled — The Hunt and Eradicate move from the final gate to the middle gate. Void-Scarred: Demonic Intensity makes Collapsing Star reset The Hunt, empowered Hunt +30%; Violent Transformation now resets Soul Immolation and no longer resets/buffs The Hunt; Monster Rising +10% Int out of demon form (was 15%), +20% Collapsing Star (was 15%). Soulforged Blades 18%, Voidpurge 2.5 s. |
| `classes/demon-hunter/devourer/rotation.md` | CHANGED | 12.1.5 Collapsing Star: more range once the cast starts, no 5 s cooldown on cancel, Fury-drain slow capped at about 1.5 casts total. Void-Scarred: Collapsing Star resets The Hunt (Demonic Intensity); Violent Transformation resets Soul Immolation, not The Hunt. Check the refreshed simc-apl.md in the same folder. |
| `classes/hunter/marksmanship/builds.md` | CHANGED | 12.1.5: Unload removed (line ~97 lists it in the AoE cluster); new talent Blood Fletching (Aimed Shot crits apply the Master Marksman bleed at 20%, plus a 4 s extra-bleed window). |
| `classes/priest/holy/builds.md` | CHANGED | 12.1.5: Holy Celerity and Ultimate Serenity swapped positions — Ultimate Serenity moved up the tree, so its '(11,18)' coordinate and any 'deep in the tree' framing is stale. |
| `classes/rogue/outlaw/builds.md` | CHANGED | 12.1.5: Deft Maneuvers now raises Blade Flurry's Energy cost by 5 per target hit, up to 30 (was a flat +30). |
| `classes/warrior/protection/builds.md` | CHANGED | 12.1.5: Colossus Practiced Strikes now also reduces Execute and Revenge Rage cost by 10; Execute damage +30%. |
| `systems/omnium-folio.md` | CHANGED | Rune names/values marked 'datamined … verify on live' are now Tier-1: 12.1.7 adds two Motes of Omnial Inquiry and two runes — Rune of Empowerment (secondary-stat rune +20%, hotfixed to 50% on 2026-12-15) and Rune of Critical Mass (Core Rune procs: 3 Void orbs / a Fire blast). Damage/healing runes +200% (2026-12-15); proc-rate fix for damage dealers (2026-12-08). Resolve the TODO. |
| `planning/activities/omnium-folio.md` | CHANGED | Mirror the system file: two more Motes in 12.1.7, two new runes, the 12-08/12-15 rune hotfixes. |
| `systems/talebound.md` | NEW | 12.1.7 Talebound: PvE action-RPG game mode, 'Tales of the Storyteller', hub Quillgrave. Currencies: Bound Silver (warband-bound; cosmetics at the Talebound store from character select / Game Menu / Nib in Quillgrave) and Ducats (converted into Talebound progression resources and Bound Silver). Use the 'Macabre Rewards Await in Talebound' article in patch-notes/12.1.7.md and every Talebound hotfix there (Tales of Valor, Normal tuning, Mistcrest / Great Vault caches if stated). Note the 2026-12-09 keybind/macro/CVar restore after a Talebound bug. |
| `endgame/world-events.md` | CHANGED | 'Turbulent Timeways (12.0.7) — ENDED 2026-08-11' is history; Turbulent Timeways is running again from 12.1.7 (2026-12-01) for eight weeks (to ~2027-01-26): mount Markeet of the Infinite (Master of the Turbulent Timeways VI = Mastery in any 4 weeks), Knowledge of the Timeways 5%/dungeon → Mastery of Timeways (+30% XP) after 4, Aethas Sunreaver's Silvermoon TW quests give a Heroic-level Cache of Quel'Thalas Treasures, new decor on TW vendors. Also: Lorewalking (12.1.7, Li Li Stormstout, 4 storylines) if the file covers it; Hallow's End ran in October. |
| `planning/activities/turbulent-timeways.md` | CHANGED | Event is live again 2026-12-01 → ~2027-01-26 (12.1.7). Update the facets/dates and the reward (Markeet of the Infinite). |
| `systems/leveling-notes.md` | CHANGED | Known stale (issue #5): the 10–70 row says Chromie Time scales to 81 and its exit is disputed, while the '70 / Chromie Time ends' row and the symptom callout were never updated — reconcile within the file. Turbulent Timeways is running again (12.1.7) — Mastery of Timeways = +30% XP. Lorewalking (12.1.7) is level 10+ and repeatable. |
| `systems/zone-scaling.md` | CHANGED | Known stale (issue #5): the lede (~line 21) says Chromie Time 'scales to 80'; the body says 81. Make the lede agree with the body. |

### Not swept by this pass

- **Class prose (140 files)** — waits for the class-data regeneration (`wowkb.talents`,
  `gen_abilities`, `spec_inventory`), which needs the Blizzard API (`.env`) and the
  wago DB2 cache; neither is on the machine this pass ran on. The regen diff picks which
  specs' prose gets skimmed. The seven class files named in the impact map were edited.
  The `simc-apl.md` priority lists *were* refreshed (36 specs).
- **`_meta/`** — `moving-values.md`, `next-patch.md` and `game-version.md` are edited by
  hand in this pass (F5, F8); the rest are process docs or past ledgers.
- **Planned for Eclipse (12.2, PTR-only)** — `next-patch.md` only, never a live claim.

## Changelog

- 2026-12-19: created (pass 2026-12-19.1, issue #5).
