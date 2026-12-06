# Làng Mây

Cozy idle farming game, stylized 3D diorama, set in a **Vietnamese countryside village in the 1990s**. Residents are the **12 Vietnamese zodiac animals** (Mão is the cat, Mùi is the goat). Mobile first, async multiplayer (visit friends' villages), house decoration.

## Stack (proposed, not yet decided by the owner)
- Unity 6000.3.29f1, URP 17.3, C#. Mobile settings (shadow cascades, SSAO) to be decided in an ADR.
- Async multiplayer backend: undecided. Ask the owner before adding packages or services.
- Engine notes: @docs/engine-reference/unity/VERSION.md

## Rules
1. **Original game.** Genre references are for learning; never copy another game's names, characters, art or levels.
2. **Era: Vietnam 199x.** `design/material/material-bible.md` is the canon. Rows marked `owner` are locked. No smartphones, no modern cars, no 2010s buildings; no ration-coupon era (pre-1989) props unless as old relics.
3. **Tone: cheerful and kind.** Village annoyances (rice drying on the road, loud karaoke, power cuts) are played for warm comedy, never mockery of poverty.
4. **Ask the owner before spending** paid credits (Tripo, ElevenLabs) and before project-wide changes (packages, render pipeline, backend).
5. **Never create a repo-root `assets/` folder** (same folder as Unity `Assets/` on macOS).
6. **No sleep-polling.** Long jobs run in the background.
7. Never print API keys, upload grants or signed URLs.

## Workflow
Top-down harness: `.claude/docs/top-down-harness.md` (`/game-research` → `/brainstorm` → `/material-bible` → `/art-bible` → `/story-bible` → `/map-systems`). Scene art and 10 s demos: `.claude/skills/lang-may-scene-video/`. Every 3D model: `.claude/skills/tripo-asset-pipeline/` (D-031); Forma `.claude/skills/forma-asset-pipeline/` is the fallback.

**Roadmap:** `production/roadmap.md` (milestones M0–M5, each with entry/exit checklists) and `design/gdd/systems-index.md`. Read the roadmap before planning or building. Never drop, cut, defer, reorder or revert a roadmap item on your own: log it in `production/decisions.md` (D-xxx, owner's approval) and, if technical, write or supersede an ADR in `docs/architecture/`.

## Commits
Conventional Commits, enforced by commitlint (Husky locally, GitHub Action in CI). Run `pnpm install` once after cloning.

## Layout
- `design/concept/`: vision, scene prompts and images, storyboard, demo video, artifact page.
- `design/research/`, `design/material/`: harness documents.
- `.claude/`: CCGS studio template (MIT) plus the top-down harness.
