---
name: game-research
description: "Top-down research before any concept: target players, reference games, genre map, market and platform, style and material candidates. Writes design/research/research-brief.md, which /brainstorm reads. Use when starting a game, choosing a genre or style, or asked to research comparable games."
argument-hint: "[idea or genre hint] [--refresh]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, WebSearch, WebFetch, Agent, AskUserQuestion
model: sonnet
---

# Game Research

First step of the top-down harness (`.claude/docs/top-down-harness.md`):
**research → genre → style → material → story → systems → assets → production.**
Nothing here designs the game. It gathers what the later steps decide from.

## Phase 0: Context
- If `design/research/research-brief.md` exists and `--refresh` is absent, list its
  section headings (Grep `^## `) and ask which sections to redo. Do not rewrite the rest.
- Read the hint typed after the command and any existing `design/gdd/game-concept.md`
  or `design/game-brief.md` (headings first, then only the sections needed).
- Read `.claude/genres/` file names. If a chipset matches the hint (for example
  `detective.md`, `hidden-object.md`), read it: it lists the genre's expectations.

## Phase 1: Frame the question
Ask the owner at most three questions with the question tool, only for what the hint does
not answer: platform and form factor, price model, and the one thing the game must feel
like. Write their answers to §1 and §2.

## Phase 2: Reference games
- Find 5–10 reference games with WebSearch: direct genre peers, one adjacent genre, one
  from the same culture or art medium if any exists.
- For each, record year, engine, price, core loop, what to take, what to avoid, and the
  source URL. Facts without a source get `[assumption]`.
- For 8 or more references, you may spawn one `general-purpose` agent to fill the table;
  give it the template section and the list, and ask for the table only.

## Phase 3: Genre map, market, style and material candidates
Fill §4–§6 of `.claude/docs/templates/research-brief.md`. For §6, offer 2–4 style
candidates and 2–4 material candidates (culture, era, legend corpus). Name the visual
source of each (a craft, a painter school, a period) — not a game to copy.

## Phase 4: Decisions
Present §7 as a short list and ask the owner to pick genre, platform, style shortlist and
material shortlist. Record the picks verbatim. Unpicked items stay in the brief as
"considered".

## Phase 5: Write
Write `design/research/research-brief.md` from the template. Keep every source URL in §8.
Then tell the owner the next step: `/brainstorm` (it reads this brief), then
`/material-bible`.

## Rules
- Original game only: references are for learning, never for copying names, characters,
  levels or art.
- Do not download copyrighted images into the repo here; `/material-bible` handles the
  reference library and its licence column.
- No credit spend (Tripo, ElevenLabs, image APIs) in this skill.
