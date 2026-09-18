# Smart Glo — what gets gathered, and on which character

**You do not execute this file.** There is no session to run and nothing to answer in prose.
Play whoever you feel like playing; the addon records what that character can settle, and I read
it afterwards with `wowkb.capture sg attach`, `wowkb.capture sg shots` and `wowkb.shot`.

The only thing this file is for is knowing **what a given character is worth** — so if you have a
free half hour and no preference, you can glance at it and pick the one that covers something.

**The two latencies, neither of which is a problem.** A UI state is only photographed if you
happen to open it, and nothing reaches disk until `/reload` or logout. So coverage fills in
raggedly over days. That is the trade: a wait instead of a question, and the wait costs you
nothing.

---

## Gathers itself, on any character

No commands. These are already on the tape, event-driven, and were used to find a real bug
before this file was rewritten.

| What | Where it comes from |
|---|---|
| Profile load / resync — did auto-load pick the right spec + hero tree | `Store.lua:96` |
| Every layout flush: frame count, subjects bound, and **per-subject reasons** for the rest | `Attach.lua:571` |
| **Every verdict change, with the full per-term trace** — the `T`/`F`/`?` of each rule | `Note()`, `Attach.lua:624` |
| `?` terms — an aura with no Cooldown Manager row, named | the trace, same place |
| Bind armed / unavailable, per family | `Health` · `Power` · `Count` · `Presence` · `Remains` · `Duration` |
| Every Blizzard proc-alert refusal | `Procs.lua` |
| Edit Mode enter/exit, spec change, combat transitions | `Attach.lua:787`, `Core.lua:145` |
| `wasSetFromAura` per laid-out row | the rows dump — **new**, see Prot Paladin below |
| Pictures of whatever UI you open — dialog, candidate panel, overflowing detail, settings | `probes/Shot.lua`, once per build per state |

---

## Per character

### Protection Paladin — the readable path, and one open question

`holy_power` is a **secondary** resource, so nothing here is sealed: this is the one character
where the whole chain is readable end to end, and the tape shows it working.

**Open, and it answers itself:** five defensives were dark because the guard tested
`aura(holy_bulwark_432607)`, which nothing tracks, so the term read `?` and took the whole rule
with it. The clause is gone and the five glows are restored. The better fix is
`active(holy_bulwark)` — how Sentinel is carried in the same guard — but that row is the rotating
two-charge Holy Armaments button, and whether `wasSetFromAura` follows the absorb on it has never
been measured. **The rows dump now records that field**, so simply playing this character decides
it.

### Warlock, Demonology / Diabolist — the override swap

The likeliest cause of "a glow that never lights" anywhere in this addon. Ruination replaces Hand
of Gul'dan and Infernal Bolt replaces Shadow Bolt mid-combat; a row whose spell swaps keeps its
cooldownID, so `OnCooldownIDSet` stays silent and the bound map would go on naming the base
spell. Both are in the shipped profile. The tape records the swap and every verdict either side
of it.

Also here: the Wild Imp count band (does it read as six when you have none), and shard
`after_cast` — has a mark ever moved *during* a cast rather than after it landed.

### Demon Hunter, Havoc / Fel-Scarred — the only sealed-curve profile we ship

Worth the most of any character, because **two whole rule families have never run in any
client**: `affordable()` and the `power` bind family. Fury is a **primary** resource, so it is
secret, and this is the only shipped profile that exercises the curve path at all. The tape
records whether the profile loads (the backlog claims it is rejected outright; the offline
checker now accepts all 19 glows, so one of those is wrong) and every arm/refusal underneath.

⚠ The one thing to say out loud if you see it: **a mark lit at full Fury that should only appear
below 80%.** A `<` curve with the wrong domain lights *always* instead of never, and that is the
first thing to suspect.

### Ret Paladin, Templar — the refusal path

Thirty seconds and it needs no pull. The shipped Retribution profile is Herald of the Sun, so
this character is the wrong-hero-tree refusal a stranger actually hits. The tape records what
auto-load decided.

---

## The short list that genuinely needs your eyes

Everything above is an instrument reading. These are not, and no screenshot settles them.

→ **Does `/sg why copy` still preselect for Ctrl+C?** The copy box moved to
`ScrollingEditBoxTemplate` and `HighlightText()` now goes through `:GetEditBox()`. This dialog is
the addon's **only** copy surface — WoW has no clipboard API — so losing Ctrl+C here is worse
than every feature it shipped alongside. If it is not preselected, say so and I will revert the
swap.

→ **The look bundle**, from whichever pull you did. Three shipped values have never been judged
by eye, and they are judgments about motion at icon size, which a still frame cannot answer:
does the turning purple plate read as a ground the mark sits on, or still as a hole punched in
the row; at icon size does `purple` at 35% read as purple or as a dark blur; does the dark end
of the cycle (`black` at 0.02) read as the mark *going away*, or as it turning into a grey
stroke. "Fine" is a complete answer to any of them.
