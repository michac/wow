---
title: How a claim is written in this KB — the current-state rule
patch: 12.1.7
fetched: 2026-12-19
reviewed: 2026-12-19
sources:
  - knowledge/addon-dev/README.md   # §7, where this rule was written and proven first
confidence: high
---

# How a claim is written here — the current-state rule

**A knowledge file states what is true now. It never states what it used to say.**

This is doctrine for **all of `knowledge/**`**. It was written for
`knowledge/addon-dev/` and enforced there by `wowkb.kblint` for months before it was
promoted; that subtree keeps four extra rules of its own (§8 below).

## Why this exists

An agent reading a file top-down, or grepping one line out of it, must get the **current**
answer. A correction written as an *append* — the old claim left standing, a ⚠ note added
below saying it is wrong — defeats both. The reader who stops early, or who greps the
line the stale number lives on, gets the wrong answer with no signal that a correction
exists 20 lines further down. This is the single most common way this KB has misled its
own tooling, and it is entirely self-inflicted: the correct value was known at the moment
the wrong one was left in place.

Measured 2026-08-17, before the first sweep: **45 findings across 31 files**, in 26
directories. The sweep drove that to **zero**, which is where `--all` must stay.

## The rules

1. **Correcting a claim means rewriting the claim.** Edit the sentence, the table cell,
   the number, in place. Do **not** leave the old text standing under a correction note.
   If a reader can get the wrong answer by reading top-down or by grepping a single line,
   the edit is not finished.
2. **History goes in one place or nowhere.** If the *fact that we were wrong* is itself
   worth keeping — because it would otherwise be re-derived, or because it cost real work
   — it is **one line** in a `## Changelog` at the bottom of the file:
   `2026-08-17 — rank-9 helm is Veteran (279), not Champion/246, and re-issues per season.`
   Cap: 20 entries or 2 KB, whichever comes first; drop entries older than two patches.
   Anything longer belongs in `_meta/changelog-<patch>.md`.
3. **The lede is the current answer.** Everything between the front matter and the first
   `##` heading states what is true, flatly. No hedges, no correction notes, no "but see
   below". A reader who quits after the first screen must not be wrong — only incomplete.
4. **Dates belong to provenance, not to prose about ourselves.** `fetched:`/`reviewed:`,
   a citation stamp, an evidence tag, the `## Changelog`, and **the game's own calendar**
   (a patch's live date, a season's start, an event window) all carry dates legitimately.
   *"We said X on 2026-08-11 and corrected it on 2026-08-17"* does not — that is rule 2's
   one line, or nothing. The game's calendar is written as an absolute date (rule 8).
5. **No numbered "findings" list in a reference body.** A finding is merged into the
   section it amends. Out-of-order ordinals are the signature of a file being appended to
   instead of edited.
6. **Unsettled findings do not go in a knowledge file at all.** They go in a queue. A
   knowledge file asserts; a queue file asks. The queues are `_meta/kb-inbox.md` (the
   free-form parking lot), `@verify-ingame` markers (drained by `wowkb.gen_verify`),
   `discovered-weeklies.json`, and `addon-dev`'s own three.
7. **A temporal correction is not a source conflict.** CLAUDE.md's *provenance precedence*
   rule — keep the Tier-1 value, flag the disagreement — governs **two live sources
   disagreeing now**. When *we* were simply wrong and now know better, there is no
   disagreement to preserve: delete the old claim and write the new one. Confusing these
   two is the specific mistake that produces append-style corrections.
8. **Dates are absolute, never relative.** Write *"Season 2 opened 2026-08-18"*, not
   *"S2 opens Aug 18"*, *"this week"*, *"upcoming"*, *"not live yet"* or *"pre-season"*.
   A relative claim is true the day it is written and false some later day, with no
   patch or blue post to signal it. That one wording habit, not missed patch notes, is
   what left most of the KB stale after 12.1: nearly every file the 12.1.7 pass flagged
   said "opens Aug 18", "this week" or "pre-season". An absolute claim stays true after
   the date passes, so nothing needs flipping when a season starts. For PTR content, name
   the build: *"on the 12.2 PTR as of build 72001"*, not *"upcoming"*. Volatile state
   (this week's affix, this reset's vault) is never written into a knowledge file at all
   (CLAUDE.md staleness doctrine 6).

## §8 — the four extra rules `knowledge/addon-dev/` keeps

They are domain rules, not general ones, and they stay in that subtree's README §7:

- **A measurement is a claim plus a tag, not a story** — present tense, `[client YYYY-MM-DD]`,
  one sentence of method only if the method is load-bearing.
- **No date in prose at all** — stricter than rule 4 above, which permits the game's own
  calendar. There, a date lives only in front matter, a citation, an evidence tag or the
  Changelog.
- **A claim is scoped to the API, not the call site** — if a fact is only true of one addon,
  one spec or one build, it is not a KB fact.
- **Long-form history goes to `projects/<addon>/docs/`**, not `_meta/changelog-<patch>.md`.

`addon-dev` also runs three gates the rest of the KB does not (dates in prose, unqualified
negatives, citation circles), because its evidence classes are stricter.

## The gates

`wowkb.kblint` enforces what is mechanically checkable. Rules 1 and 5 are **gate 1**
(retrospective prose outside a Changelog), rule 3 is **gate 6** (a hedged lede), a
section corrected by a later part of the same file is **gate 3**, and rule 8 is **gate 7**
(relative date language: "this week", "opens <date>", "upcoming", "not live yet",
"pre-season"; a URL or a quoted title is skipped). Gates 1, 3, 6 and 7 run over **all
of `knowledge/**`** except the verbatim `patch-notes/` archive, `changelog-*`, the
queues and `characters/`; gates 2, 4 and 5 remain `addon-dev`-only.

**Gate 7 is warning-only for now.** It reports, but never fails the run: on 2026-12-19 it
found about 300 lines in 84 files. Issue #8 rewrites them and then makes it an error
like the others (`WARN_GATES` in `kblint.py`). Don't add new hits in the meantime.

```bash
uv run python -m wowkb.kblint                 # addon-dev, all 6 gates, exit 1 on any hit
uv run python -m wowkb.kblint --all           # the whole KB
uv run python -m wowkb.kblint --all --warn    # report the backlog without failing
uv run python -m wowkb.kblint --all --counts  # per-file table only
```

⚠ **`--warn` is scaffolding, not a setting.** It existed so the first backlog could be
burned down without a permanently red gate. **That backlog is now zero and the flag should
not be passed** — a gate that never fails is not a gate. If a sweep ever reopens a large
backlog, use it again and drive it back to zero.

## Changelog

2026-12-19 — rule 8 (absolute dates) and gate 7, warning-only until the backlog is rewritten (#8).
2026-08-17 — promoted from `addon-dev/README.md` §7 to KB-wide doctrine; added rules 3
(lede), 4 (game dates are legitimate) and 7 (temporal correction ≠ source conflict).
