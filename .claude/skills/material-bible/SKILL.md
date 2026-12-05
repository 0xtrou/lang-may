---
name: material-bible
description: "Author the Material Bible: the cultural and historical ground truth (setting lock, era do/never rules, anachronism watchlist, source corpus, craft vocabulary, reference library). Runs after the game concept, before /art-bible. Gate: CH-ERA-ACCURACY. Use for any game set in a real culture, era or legend corpus, or when asked to fix era mistakes."
argument-hint: "[--review full|lean|solo]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, WebSearch, WebFetch, Agent, AskUserQuestion, Bash(python3 *), Bash(ls *)
model: sonnet
---

# Material Bible

Step "material" of the top-down harness (`.claude/docs/top-down-harness.md`). The art
bible says how the game looks; the material bible says **what is true** about the world it
draws from. Art, story, asset specs and every generation prompt read it.

## Phase 0: Context
- Read `design/research/research-brief.md` §6–§7 (material shortlist) and
  `design/gdd/game-concept.md` (or `design/game-brief.md`) by section.
- If `design/material/material-bible.md` exists, list headings and placeholders
  (`[TBD]`, empty tables) and author only those sections.
- Owner corrections already given in conversation, in `CLAUDE.md` or in a skill's era
  rules are **locked facts**: copy them into §2 first and mark them `owner`.

## Phase 1: Setting lock (§1)
Ask the owner to confirm place, era and the one-sentence rule. Do not continue without it:
every other section depends on it.

## Phase 2: Research (§2–§5)
Spawn `cultural-historian` with: the setting lock, the template path
`.claude/docs/templates/material-bible.md`, the research brief path, and this instruction:
"Fill §2–§5. Prefer official museum, heritage-site and government cultural sources, then
academic sources. Every row needs a source. Mark anything you could not source `[unsourced]`."
Review its draft yourself against the setting lock: any row from another era or region
goes back to the agent once.

## Phase 3: Reference library (§6)
- Collect reference images only from the sources the historian cited. Save them under the
  project's design folder (for example `design/<game>/cases/refs_official/`), never a
  repo-root `assets/` folder.
- Record each file in a `SOURCES.md` beside it and in §6 with its licence. Official photos
  are **reference only**: never shipped, never published in artifacts.
- Build one labelled contact sheet per domain (architecture, costume, objects) with PIL;
  these sheets are passed to image generation as extra reference images.

## Phase 4: Sensitivities and open questions (§7–§8)
Draft both; ask the owner about any open question that blocks art or story.

## Phase 5: Gate
Run CH-ERA-ACCURACY per `.claude/docs/director-gates.md`: spawn `cultural-historian` with
the gate file path `.claude/docs/director-gates/ch-era-accuracy.md` and the material bible
path. In `solo` review mode, apply the gate's checklist yourself and say so in the bible's
header. Fix CONCERNS and re-run once; a REJECT returns to Phase 2. NOT ASSESSED is not a
pass: write the unassessed domains into §8 and tell the owner before handing off.

## Phase 6: Write and hand off
Write `design/material/material-bible.md`. Next steps: `/art-bible` (it must cite §2 and
§5), then `/story-bible`.
