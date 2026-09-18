# Smart Glo — backlog

**What this file is for:** what is not yet established, and the ordered work list.
`README.md` owns the design and why it is shaped the way it is.

`## Now` is the work list for the addon as WE use it; `## Publishing` is the separate, ordered
road to a build a stranger could install from CurseForge. The two overlap — an item in `## Now`
that is also a public-release blocker is named from `## Publishing` rather than copied into it.

**It does not inventory what works.** A "what is built" list restates the code less accurately
than the code does, and goes stale on the next commit; `Status` was deleted for that reason.
The thing code cannot tell you is whether a built thing has ever been seen to WORK in the
client, so that is what `## Unproven` keeps.

The live addon version comes from `wowkb.addon list`, never from prose here.

**Measurements do not live here.** A fact this addon establishes about the client belongs in
`knowledge/addon-dev/`, where the KB's gates apply and the next reader will actually find it. A
line here may say a thing is unproven; what a flight then establishes is a claim in a topic
file, and discharging the line means deleting it, not writing the finding into it.

**An item here has to keep earning its place.** If its premise stopped being true, rewrite it or
delete it — never leave it standing with a note underneath.

## Unproven

**It records what is NOT established.** Every line is a claim a flight or a measurement can
discharge — when one does, delete the line. What is built and working is in the code, and the
code does not go stale; this section is not an inventory of it.

- **Whether a glow survives its icon being rebound to a different spell.** This is the question
  the attach path was built to answer, and nothing has forced a rebind or a re-layout under a
  live overlay. Edit Mode has not been opened with one attached and the icon-size slider has not
  been moved. Until then rebuild-on-flush is reasoning, not measurement.
- **Whether an override swap re-resolves.** `COOLDOWN_VIEWER_SPELL_OVERRIDE_UPDATED` marks
  dirty: a proc that swaps a row's spell keeps its cooldownID, so `OnCooldownIDSet` is silent
  for it and the bound map would go on naming the base spell. Ruination over Hand of Gul'dan
  and Infernal Bolt over Shadow Bolt both depend on it, and both are in the shipped Diabolist
  profile — a report that one of them never lights is most likely this.
- **`<resource>.after_cast` has never been seen to move.** The `UNIT_SPELLCAST_START` ledger
  and the cost/gain arithmetic are exercised offline, but no eyeball has watched a mark change
  mid-cast.
- **Whether the Cooldown Manager's Wild Imp buff is genuinely continuously present.** It is
  load-bearing: band 0 draws, so an absent aura means no button, no occluder, and a mark that
  reads as six (`rule-language.md` §6.4).
- **Whether the occluder's `+1.2` x trim is a constant in units or a fraction of the draw.**
  One icon size cannot tell them apart, and it is the whole durability question — move the Edit
  Mode icon-size slider and look again. If it still lands the constant is right; if it drifts it
  belongs in the source as a ratio.
  ⚠ It cannot be settled arithmetically. Both ends of an occluder quantise, so a drawn size
  almost never lands on its crop; a search minimising that residual picked `0.78125` over the
  measured `0.82` and **visibly resized the icon**. The residual is a diagnostic the probe
  prints, not an objective — nothing models what governs an inline escape's apparent scale.
  `/sg tune crop|x|y` changes the live occluder by eye. ⚠ **The probe takes the overlay's
  scale**, so a replica at a different scale rounds differently from the row it stands in for;
  that is how a probe reading and a live reading came apart once already.
- **`affordable()` and the `power` bind family are built and have never run in the client.**
  Both grammars parse them, both checkers accept them, the Lua and Python ASTs were compared
  equal, and `rules/havoc-felscarred.sg` uses both — none of which is a pixel.
  `affordable()`'s evidence is a `[client 2026-08-03]` READ of `C_Spell.IsSpellUsable` from a
  probe, not this term inside a glow, so what is unflown is the wiring: at low Fury the
  spenders must go dark while Felblade and Immolation Aura stay lit. `fury% < 80` is the first
  power bind ever armed and its diagnostic is the capture log — `power <subject> fury% < 80 ->
  <secret>` is the client owning the alpha, a plain NUMBER means the curve domain is not
  [0, 1]. ⚠ With the domain wrong a `<` curve lights ALWAYS rather than never, so a mark that
  is on at full Fury is the first thing to suspect.
- **Whether the Cooldown Manager lays out an Eclipse row at all on Elune's Chosen.** The
  balance inventory flags exactly one Eclipse id as a CDM row, `solar_eclipse` 1233346, with
  `lunar_eclipse` 1233272 and the bare `eclipse` 1239669 carrying none — and Lunar Calling, an
  Elune's Chosen node, DISABLES Solar Eclipse. Two rungs in `rules/balance-eluneschosen.sg`
  ride that row. If the row is absent or is the Lunar id instead, they never light and nothing
  says why, because a subject with no viewer row is indistinguishable from a gate reading F.
- **Whether `aura(eclipse)` 1239669 is the row that carries under Lunar Calling.** The buff you
  hold is `eclipse_lunar` 48518. The Force of Nature and Wild Mushroom rungs gate on the
  generic id; if both stay dark inside Eclipse, that is the swap to make.
- **Whether `UnitPowerPercent` on a power the player does not have returns a plain number, a
  nil, or raises.** `Power.lua` handles all three the same way — dark, with the class logged —
  and deliberately compiles no class-to-power table, so a `fury%` rule on a Paladin is a
  runtime dark rather than an authoring refusal. Which of the three happens is unmeasured.
- **`C_Traits.GetNodeInfo` is unmeasured**, so `talent()` rests on an unverified read. Every
  call is `pcall`ed and every unrecognised shape reads UNKNOWN, so a refusal costs a glow and
  can never invent one. Two specifics are open: whether `activeRank` / `activeEntry` stay
  readable under combat restriction, and what a node in a subtree you are NOT in answers — a
  refusal, or a table reading rank 0. `ReadTalent` asks every candidate node and believes a
  `true` over a `false` so that either behaviour is safe.
- **`wasSetFromAura` / `auraInstanceID` are Tier-3** (`mined-pending-verification.md` E2,
  `@verify-ingame`). A client without them makes the aura latch's cooldown-viewer half silent
  and the edge latch carries it exactly as before.
- **The rule grammar exists in two languages, and the test covers one corpus.**
  `tools/tests/check_smartglo.py` runs a fixed corpus through both — asserting accept/reject
  parity and identical rendered text, and printing each refusal side by side — which is what
  caught `essence_break.up` in `## Now` below. It does NOT compare refusal wording (the two
  spell the dash differently on purpose) and it only knows the forms somebody wrote into the
  corpus, so a family added without a corpus entry is still untested. The capture log remains
  the detector for anything the corpus does not name.
- **Auto-load has never run in the client SUCCESSFULLY.** `/sg enable` reads the spec through
  `C_SpecializationInfo.GetSpecializationInfo` and the hero tree through
  `C_ClassTalents.GetActiveHeroTalentSpec`. The first flight refused every character it was
  tried on — the tree half read the keystone talent's `ranksPurchased`, and every keystone is
  a *granted* node, so it reads 0 on a character fully in that tree. That is fixed and the
  fix is itself unflown: `GetActiveHeroTalentSpec` returning a SubTreeID our table knows is
  source-read, not measured. The path that matters (log in, watch the right profile arrive)
  has still not been walked, and the per-character `SmartGloCharDB` file has never been
  written or read back either.
- **Whether a plate that TURNS reads differently from one that sits still.** The black plate
  was reverted for reading as a hole punched in the row rather than as a ground under the mark;
  the theory is that a still plate is scenery while one turning in step with the mark is part of
  the same object. That is a theory about why something looked wrong, and only a look confirms
  it.
- **Whether `purple` at 35% is the right value for the plate.** Full `purple` would hand back
  the 15% luminance swing the black↔yellow cycle exists to undo; 35% keeps the hue at a Michelson
  0.60 under the bright phase. The arithmetic says it works and nothing has judged whether it
  still reads as purple at 40px rather than as a dark blur.
- **Whether `black` at 0.02 is an absence or a grey stroke.** The same swing shipped once with
  its dark end at 30% of `yellow` and was reported as grey. 0.02 is far past the 15% that
  corrected it, and against the plate the dark phase is now the mark going *darker than its own
  ground* — a different reading from disappearing, and an unjudged one.
- **Two mismatches the occluder cannot hide, both accepted.** The overlay sits at item level +5
  and `RefreshIconColor` tints the real icon while our copy is untinted, so out-of-range and
  not-usable would show as a patch. Both are readable (`C_Spell.IsSpellInRange`,
  `C_Spell.IsSpellUsable`) if they turn out to matter in play — which nothing has tested.
- **What a non-enUS client does with a rule is unknown.** Every rule token is an English slug
  resolved through `Symbols.names`, and `Names.lua` reads `GetLocale` and has a message about
  ids rather than client text — but no rule has been parsed on a deDE or frFR client. A clean
  refusal naming the locale is an acceptable answer and a silent nothing is not, and which one
  happens has never been looked at. It is unproven rather than parked because the addon already
  contains the check.
- **Nothing has ever measured what this addon costs.** The evaluation loop is event-driven by
  design, but sealed duration leaves re-arm on a 10 Hz ticker and each banded element carries
  an occluder, so the per-frame cost is an argument and not a number. Any addon that decorates
  the Cooldown Manager is measured against WeakAuras' reputation whether or not it deserves to
  be, and a figure is worth more than the architecture paragraph. The number, once taken, is a
  claim for `knowledge/addon-dev/`; this line is only the admission that there isn't one.

## Now

### A `remains` bind can only watch the target

`bind <aura>.remains < <n>s` hardcodes the container to `target` / `HARMFUL|PLAYER`, because
the family exists for a DoT you are maintaining and the grammar carries no unit. A `remains`
bind named on a **self-buff** therefore matches nothing, arms no occluder, and leaves the mark
bright whenever the implicit presence gate passes — the mirror of the hazard `count` carries
for a target debuff, and the same shape §6.4 describes. The presence family already solved
this with `[on <unit>] [mine]`; the question is whether `remains` should take the same tail or
whether its unit should be inferred from the aura's own row.

### The two grammars disagree about what an aura BIND may name, and a shipped rule is caught in it

`rules/havoc-felscarred.sg:185` — `bind essence_break.up on target mine` — **does not load in
the addon.** `Parse.ResolveAura` resolves in the aura namespace with no fallback, and Essence
Break has no tracked row, so line 185 is a refusal and the whole file is rejected. The Python
tool used to accept it by falling back to the ability inventory; that fallback is gone now
(the two grammars agree), which is what made the breakage visible.

The design question underneath is real and unanswered: `aura()` genuinely needs a CDM row
(it rides the alert edges), but a **container bind does not** — `Presence.lua` reads through
`C_UnitAuras.GetUnitAuraInstanceIDs` and reaches any aura on any unit. So the aura table may
be the wrong universe for the three container families, and the refusal string is wrong for
them too: it says "an aura() term reads through a Cooldown Manager row" about a bind. Either
the container binds get a wider namespace, or that rung needs a different form.

### A builder, as one more rendering of the AST

`rule-language.md` §7 makes the AST canonical and text, the `SG1:` wire string and a builder
**co-equal renderings** of it. Two of the three exist. A builder — predicate dropdown, number
spinner, subject picker, emitting into the same AST — is the third, and it is a `## Now` item
rather than a `## Publishing` one because it does not block a CurseForge build: completion and
correction already carry the stranger who has to type a rule.

What it must not become is a *second grammar*. It renders the AST the parser already produces
and reads back the AST the text box produces; the moment it can express a rule the text cannot,
or refuse one the text accepts, §5's guarantee moves into the widget — and §5 is kept by the
two bowls, not by a UI.

Worth building when someone who is not us asks for it. Nobody has yet.

### Subject → frame resolution

A glow attaches to its subject's **cooldown row, and to zero or one of them**. Essential and
Utility are mutually exclusive placements of the same row rather than two frames — the drag
table moves rather than copies, and `GetValidAssignmentCategories` only offers categories from
the tab currently open `[T1 src @12.1.0: CooldownViewerSettings.lua]`. The aura-family row a
spell may separately carry answers a different question and is out of scope for v1
(`cooldown-manager.md` §1.1).

**A subject with no frame must read UNKNOWN in `/sg why`, never silently nothing.**
`GetCooldownViewerCategorySet` is a *superset* of the rows the viewers lay out, so resolution
has to distinguish a subject that has a frame from one that does not, and say which. Glowing
nothing while reporting success is the single most likely way this addon lies to its user.

⚠ The picker is still built by *enumerating live item frames* rather than by walking the
category set, so it cannot **discover** a frameless subject. It now offers the ones it can
already name: `Config.lua` lists the subjects a loaded rule mentions that no laid-out row
carries, under a divider and labelled `" — no row"`. So a rule that arrived by paste or from a
profile is representable in the dropdown; a spell in the category set that no rule mentions is
not. The UNKNOWN path above is what covers the rest, and `Attach.Report` is where it surfaces.

### One rule, end to end

**Soul Shards `>=` N on one hand-picked subject, glowing a real CDM icon** (Demonology is the
target spec). The point is the attach path, not the vocabulary: a secondary resource is a plain
`UnitPower` read, so the rule carries **no sealed binding, no band table and no refresh tick**,
and what the flight actually tests is the attachment. `cdm-rider-patterns.md` §4.2's rebind hook
is the seam, and **whether a glow survives an icon being rebound to a different spell** is the
question the first flight answers.

The overlay is **our own texture on our own frame** — parented to `UIParent`, two-point
**anchored** (`TOPLEFT`/`BOTTOMRIGHT`) to the item frame, never *parented* to it, which would
break Blizzard's pandemic-frame anchor chain (`cooldown-manager.md` §4.1). Being an
anchor-*follower* rather than an anchor-*setter* is what makes it cheap: Blizzard's `Layout`
moves the icon and the overlay follows in the same frame, with no hook and no reassert — so
§4.6.1's reassert seam and its two-riders hazard, which are about addons that *move* item
frames, do not apply.

### Which mark actually survives the periphery

`site/styles.html` carries seven candidates and one of them has been built, released, flown and
reverted: the mark shrunk over a **translucent black plate**, the cycle swinging one hue
dark↔bright instead of purple→yellow, and `urgent` moved off the size channel onto a **bounce**
run 18% faster than a plain glow. Offline it won everything — `tool/measure_motion.py` put its
urgent rate and swing above every other row, and under the lab's blur it survived backdrops the
bare hexagon disappears against.

It lost as a whole and was then taken apart, and three of its four ideas are shipping: the
**smaller mark** (`FRACTION` 0.53), the **dark end of the swing** (`alarm` is black↔yellow), and
the **plate** — purple rather than black, and turning in step with the mark rather than sitting
still under it. A still black plate read as a hole punched in the Cooldown Manager row; whether
turning it fixes that is `## Unproven`'s to answer. The **bounce** did not come back: beside
icons that were not moving it read as fidgeting, and `urgent` is a pop again.

⚠ **The lesson is about the measurement, not the candidates.** Every offline axis this project
has — blur, rate, swing — ranked the whole package first, and could not tell which of its parts
were carrying it. They rule a candidate *out*; they cannot pick the winner, and a row at the top
of `measure_motion.py` is a reason to go and look, never a reason to ship. The retired entries
stay in the lab so the next session finds that already written down.

## Publishing

The road to a build a stranger could install from CurseForge, in order. It is a separate list
from `## Now` because it is a separate goal: `## Now` makes the addon better for the person who
wrote the rules, and this makes it usable by someone who has never read `rule-language.md`.

**The gate is in `## Unproven`, not here.** Two lines up there are release blockers on a
stranger's machine and no amount of packaging substitutes for them: whether a glow survives its
icon being rebound, and whether auto-load has ever succeeded. None of P1–P6 matters before
those are pixels.

There were three. The Tracked Buffs row — the player-side checkbox an `aura()` term needs and
nothing told the player to tick — was the worst of them, because its failure mode was silent:
installed, nothing glowed, uninstalled, no bug report. `Attach.AuraLevel` now returns a remedy
string alongside the level, and `/sg why`'s `?` rows, the once-per-flush log and the trace all
name the missing row. The line is gone from `## Unproven` rather than annotated there.

Two items in `## Now` are also public-release blockers and stay there rather than being copied:
**the `remains` bind that can only watch the target** (a rung named on a self-buff leaves the
mark bright, which reads as a broken addon) and **the shipped Havoc rule that does not load**
(a profile the addon rejects outright is the first thing a Havoc player would try).

### P1 — A store shape that can be published

`Store.lua` initialises `SmartGloDB.glows` and `SmartGloDB.settings` and carries **no version
field**, and there is **one applied rule set account-wide** with a per-character switch in
`SmartGloCharDB`. Both are fine for a known set of alts and neither survives contact: two
characters on different specs overwrite each other's rules, which is a functional bug and not a
simplification once someone else owns the alts.

So: a `version` on the saved table, rules keyed by **spec** rather than one applied set, and the
switch following from that.

⚠ **This is first because what is LEFT of P2 is written against it.** Named rule sets are the
same `Store.lua` change, and a dialog built over the account-wide shape has to be rewritten when
the shape moves. P2's authoring half did not wait — it touches no `Store.lua` keying and has
already shipped — so this gates rule-set management alone, not the whole of P2.
⚠ And a schema with no version is only cheap to fix while we are the only people who have data
in it — migration retrofitted after a public release is lossy, and the ten lines that avoid that
cannot be added retroactively.

### P2 — The dialog manages rule sets

**The authoring half of this item is built** — see the note below. What is left is rule-set
management, and that half alone still waits on P1.

`/sg profile <name>` reaches built-ins only, so a user cannot save, name, copy or delete a set
of their own — and people keep two variants of their own rules before they keep anyone else's.
This is P1's shape with a UI on it: named sets are the same `Store.lua` change, and a dialog
built over the account-wide shape has to be rewritten when the shape moves.

⚠ The `SG1:` paste string is the strongest community feature this addon has and it is already
designed. It is only worth anything if the format and the grammar are **publicly documented** —
which they now are, at `docs/rule-language.md`.

#### What shipped instead of a builder

The diagnosis was right and stands: `Config.lua`'s box is the right surface for someone who
wrote the language; for a stranger it is *a blank field that refuses input for reasons
documented in a 48 KB file they have never seen*. The cure was wrong. It named a **predicate
dropdown and a number spinner that GENERATE the text**, and a builder does not fix that
sentence — the blocking problem is not the text box, it is **name discoverability**: the player
cannot find out what `demonic_core` is called, and a dropdown that hides the grammar teaches
them nothing they can then type.

So the text box got better instead, in three parts:

- **Completion.** `Suggest.lua` computes what may go at the caret and `Complete.lua` shows it,
  ranked, capped at ten with the real total always stated. The grammar's **position** names the
  vocabulary — `on` wants an ability, `color` a colour, `when` opens the readable bowl and
  `bind` the sealed one — so this is a dispatch, not an NLP problem.
- **Correction.** Every refusal now runs ambiguity → wrong-namespace-but-known → nearest name →
  discovery route, so a near miss is told what it nearly was rather than only that it failed.
- **A printable vocabulary.** `/sg names`, `/sg help rules [term]` and `/sg link`, plus
  `docs/rule-language.md` **emitted** from the shipped symbol tables by `tool/gen_rule_doc.py`
  — a hand-written page would drift from the addon within a release.

⚠ **This does not retire the builder**, and it is not a doctrinal ruling against one.
`rule-language.md` §7 makes the **AST** canonical with text, wire string and builder as
co-equal renderings, so investing in text first and deferring the builder is sequencing. The
builder now sits in `## Now` as what §7 licenses — a rendering — and not as a release blocker,
because it does not block a CurseForge build.

⚠ What must survive any version of this is §5: *a rule that cannot be evaluated must be
impossible to author.* The defence is **the two bowls, not the widget** — which is why
completion never crossing the `when`/`bind` boundary is a machine-checked assertion in
`tools/tests/check_smartglo.py` and not a property of the UI.

⚠ **Only this half is blocked by P1.** The authoring work touches no `Store.lua` keying, which
is why it could ship first — and it changes the road order: P3 and the authoring surface were
never behind the store shape, and only rule-set management is.

### P3 — An entry point that is not a slash command — **built, unflown**

The whole surface used to be `/sg`, so the first thing someone did after installing from
CurseForge — open Esc → Options → AddOns — found no trace of what they installed.

`Panel.lua` now registers a vertical-layout category with three proxy settings (auto-load,
`marks`, `procs`) and two buttons, and the `.toc` carries `IconAtlas`, `Category-enUS`,
`X-Website` and the three `AddonCompartmentFunc*` handlers. The settings are **proxied onto the
same writers the slash commands use** — `Procs.SetMode`, `Auto.SetEnabled`, `Attach.SetMarks` —
so the panel and the command cannot disagree, which was the real hazard in a second surface.

⚠ Two client behaviours here are reasoned, not measured, and they are on the flight list: that
`SettingsPanel:Close(true)` then `Config.Show()` opens the dialog **without taint**, and that
`Procs.Mode()` reading a custom level back as `dim` does not clobber a `/sg procs 40` — the
setter writes only on a real change, so the finer setting survives until someone actively picks
something else.

### P4 — The public build is not this build

Things that are correct to ship to ourselves and wrong to ship to strangers:

- **`probes/Occluder.lua`**, and with it `/sg probe` and `/sg tune crop|x|y`. That last one lets
  a user visibly resize their own Cooldown Manager icons by eye, which is a support thread with
  no upside. The `.toc` already calls the probes "delete on close"; a public build is that close.
- **`Capture.lua` writing by default.** Every recorder writes `SmartGloDB.captures.<stream>` and
  `wowkb.capture` — a tool only this workspace has — is the only reader. Shipped as-is, every
  stranger accumulates a growing SavedVariables file that nobody on earth can read. Off by
  default, and bounded when on.
- **`addon/CLAUDE.md`**, which is an internal document sitting in the packaged repo root.

The packager's `@debug@` / `@non-debug@` keyword stripping and `.pkgmeta` ignores are built for
exactly this, so it is a packaging change and not a source fork. ⚠ It does mean the released
build stops being the build we fly, which is a new way for the two to disagree — the same shape
as `Profiles.lua` and `rules/*.sg` before there was an emitter. Whatever strips the probes wants
to be the one door, run from `wowkb.addon`, not a step someone remembers.

### P5 — Tag to CurseForge

`wowkb.addon release sg` cuts a GitHub release and `ghaddons` installs from it. CurseForge needs
a second pipe on the same tag: a **`.pkgmeta`**, the BigWigs packager action, a `CF_API_KEY`
secret and the CurseForge project id. That pipe also uploads to Wago and WoWInterface for free,
which is worth taking.

It wants a **`CHANGELOG.md`**, which the packager turns into the release notes. There isn't one,
and `git log` here is written for us — *"a renaming override needs its own rung"* is the right
commit subject and the wrong thing to show a stranger.

⚠ `wowkb.addon release sg` must keep working unchanged, because it is how a build gets flown. The
question is whether the CurseForge upload rides the same tag or a separate one, and the answer
decides whether every flight becomes a public release.

### P6 — What the store page claims

One decision and one thing to write, and the decision is not ours to guess.

**The decision: what is this addon for.** Five spec-and-hero profiles ship — Demonology
Diabolist, Retribution Herald of the Sun, Havoc Fel-Scarred, Balance Elune's Chosen, Protection
Lightsmith — out of roughly 120 spec x tree pairs. A Fire Mage installs it, `/sg enable`
correctly refuses, and there is nothing there. Either the product is **"bring your own rules,
here are five worked examples"**, which makes P2 the entire roadmap — its authoring half is
built, so that road is already half-open — and lets other people fill the matrix, or it commits to **profile breadth**, which is a per-patch content treadmill for one
person. Both are answerable; the store page cannot be written until one is chosen, and leaving
it ambiguous is worse than either, because a page that implies breadth earns refund-grade
disappointment on the first spec it does not cover.

**The thing to write: the taint defence, before it is needed.** Anything riding Cooldown Manager
frames collects "Interface action failed because of an AddOn" reports it did not cause. This
addon is in unusually good shape to answer that — anchor-*follower* rather than parent, so
Blizzard's pandemic-frame anchor chain is untouched; no `SetBinding`; the binding only declares
a key; `pcall` discipline throughout — and none of it is written anywhere a user or a reviewer
can read it. The claim is cheap to make now and expensive to assemble in a thread.

## Parked

### The vocabulary the APLs want and we do not have

From §10's exercise, in priority order: **enemy count** (by far the most wanted — it is the
difference between "Implosion at 6 imps" and the APL's real condition), GCD remaining, time in
combat, and guardian-active. `fight_remains` / `target.time_to_die` and `raid_event.*` are
unreachable rather than missing.

**Protection's "Consecration to refresh, nothing else up", which `<aura>.remains` does not
reach.** The rung should fire in the last few seconds of the field and instead fires whenever
the builders are down. The `remains` family cannot answer it: the Consecration aura a rule can
name is `188370`, the *standing in it* flag, whose `SpellDuration.Duration` is `-1` — a
presence marker with no clock. The 12s field lives on the cast, `26573`. So this one needs a
source neither the duration nor the remains family offers, and scoping it should start by
establishing whether the CDM hands out a duration object for that row at all.

### Rule classes beyond resource thresholds

Aura present/absent, stacks, charges, target count. All plausible, none scoped. The v1
vocabulary is deliberately one class wide so the attach path is what gets proven.

⚠ `rule-language.md` §1 now says which of these are **gates** and which are **bindings**, and
they are not the same kind of work. Aura presence and "on cooldown at all" are ordinary
readable gates. Stacks are a binding whose only sink is a leaf FontString — so what the client
draws for a stack count is an inline texture laid out as text rather than a ring around the
icon, which is a product decision hiding inside what looks like a rule class. An escape takes
alpha and no geometric transform, so the way to a mark that moves is the **occluder**: band 0
hides our own spinning Texture and the threshold reveals it. The motion still cannot vary per
band. Charge COUNT is neither gate nor binding and must be refused outright.

### Blizzard's own next-cast suggestion as a rule input

`C_AssistedCombat.GetNextCastSpell` is readable and `cdm-rider-patterns.md` §8 documents the
rider, so "glow the icon the client would suggest next" is available as a rule predicate
whenever we want it. Parked for the same reason every other rule class is: v1 proves the
attach path with one predicate. Recorded so the capability is not rediscovered as a novelty.
No position taken here on how far toward rotation advice the addon should go — that is a
call to make against a concrete request, not one to pre-decide in the backlog.
