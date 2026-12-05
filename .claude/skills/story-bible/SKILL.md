---
name: story-bible
description: "Author the Story Bible after the art bible and before /map-systems: premise, theme, cast, structure, cases or episodes, mystery-logic check, and the narrative hooks systems must support. Gates: CD-NARRATIVE, ND-CONSISTENCY, CH-ERA-ACCURACY. Use when writing or revising the game's story, cases or cast."
argument-hint: "[case or chapter to focus] [--review full|lean|solo]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Agent, AskUserQuestion
model: sonnet
---

# Story Bible

Step "story" of the top-down harness (`.claude/docs/top-down-harness.md`). It comes
**before** systems so mechanics serve the story, not the reverse.

## Phase 0: Inputs (required)
- `design/gdd/game-concept.md` (or `design/game-brief.md`): pillars, fantasy.
- `design/material/material-bible.md`: setting lock, era rules, source corpus. If absent,
  stop and name `/material-bible`.
- `design/art/art-bible.md`: tone and visual rules (headings only unless needed).
- Existing drafts (case folders, storyboards, the design artifact). If
  `design/narrative/story-bible.md` exists, author only incomplete sections.

## Phase 1: Premise, theme, tone (§1)
Offer 2–3 options per item with the question tool; the owner picks.

## Phase 2: Cast and structure (§3–§4)
Spawn `narrative-director` with the template `.claude/docs/templates/story-bible.md`, the
three input paths and the owner's picks; ask for §3–§4 only. Every character's look must
point to a material-bible row, not describe costume freely.

## Phase 3: Cases or episodes (§5–§6)
- One block per case. Each case names its source in the material bible's corpus.
- Mystery games: fill §6 honestly. Every deduction answer must be reachable from clues the
  player sees; list unfair leaps and fix them before the gate.
- For world lore beyond the cases, spawn `world-builder` for that section only.

## Phase 4: Systems hooks and canon (§7–§8)
List every mechanic the story needs. `/map-systems` reads §7 as input.

## Phase 5: Gates
Per `.claude/docs/director-gates.md` and the resolved review mode:
1. CH-ERA-ACCURACY (`cultural-historian`): costume, places, objects, names, customs.
2. ND-CONSISTENCY (`narrative-director`): voices, lore, tone.
3. CD-NARRATIVE (`creative-director`): fit with pillars.
Pass each agent its gate file path, not the gate text. Fix CONCERNS, re-run once. Record
each gate's verdict at the top of the bible; a gate that did not run (solo mode, missing
input) is written as `not run — <reason>`, never omitted. NOT ASSESSED blocks the hand-off
until the owner accepts it.

## Phase 6: Write
Write `design/narrative/story-bible.md`. Next: `/map-systems`, which must cover §7.
