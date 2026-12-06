---
name: forma-asset-pipeline
description: Build one Làng Mây 3D asset (structure, house, prop, character) with Forma from kit parts, render it with the standard review viewer, and review it against its concept image with numbers (cmp sheet, 50% overlay, silhouette IoU and mismatch by side, Lab colour per part with direction, proportions, triangles, pivot) plus a visual checklist. Use for every new or reworked 3D model in M1a and later, and for reviewing a model someone else built.
---

# Forma asset pipeline (Làng Mây)

The process that produced the owner-approved rice paddy lv1 v7 and luffa trellis lv1 r10 (D-022,
D-026), written down so every other asset goes through the same steps and the same review.
Decision record: D-023.

The M1a rice and trellis took 7 to 13 rounds each. Most rounds were not spent on art. They went on:

- a colour bug (double gamma);
- build faults that shipped an old GLB;
- review instructions written by eye that turned out wrong;
- fixes that were lost between rounds.

§0 rules 2, 8 and 9, §3 (lint), §6 (measure first) and §6b (round protocol) exist to stop those.

**Canon to read first, by section:**

- `design/assets/baseline-3d.md`: budgets §1, kit §2, group samples §3, order §4.
- `design/art/forma-style-guide.md`: §3 palette, §7 checklist, §8 kit assembly, §10 rice,
  §11 Tripo fallback, §12 target-matching method.
- `design/material/material-bible.md`: era rules.
- The asset's spec in `design/assets/specs/`.

## 0. Rules (non-negotiable)

1. **The viewer is fixed.** Use `scripts/viewer_standard.html`, the one lv1 was approved with:
   - orthographic camera, 45° azimuth and 30° down;
   - ACES tone mapping, exposure 1.0;
   - sun `#FFE2B8` at 4.8;
   - hemisphere `#DDEBFF`/`#9C8AB0` at 0.5;
   - sky env `#BFE3EE`→cream;
   - GTAO 0.9;
   - saturation 1.10, contrast 1.05;
   - material `nuoc` becomes water `#7FA8B0` at opacity 0.30.

   To fix how a model looks, change its materials, never these values. Only framing (`--hw`,
   `--cy`) may change, and it goes in the log.
2. **Colours: pass the concept's sRGB once.** Forma 0.4.5 converts `mat(color=...)` from sRGB to
   linear on export. This was verified: `color=(0.5,0.5,0.5)` exports baseColorFactor 0.214.
   - Never convert again in Python.
   - `kit_lib.mat()` used to apply `x ** 2.2` as well, so every colour was converted twice
     (≈ x^4.8). That caused the "too orange / too red / too dark and saturated" rounds on rice
     lv2, lv3 and the trellis.
   - The refactor "pass sRGB colours to Forma once" removes it.
   - Until that commit is in your checkout, check `kit_lib.py` for `_lin` before you blame a material.
   - Pin the exporter: `npx forma-3d@0.4.5`. A new Forma version may change this, so re-run the
     0.5 → 0.214 check after any upgrade.
3. **Build from kit parts, then assemble** (D-018). Repeated parts are reused, never re-modelled.
   - The shared kit is `design/assets/models/forma/kit/kit_lib.py`.
   - New parts go into it as functions that return Forma-Pipe text at the origin: pivot at
     ground contact, Z-up, 1 unit = 1 m.
   - Forma has no `load`; assemble with Python and `place()`.
   - A fix to a shared part applies to every asset that uses it. Re-render those assets and
     say so in the log.
4. **Triangles: at least 500k per object, never reduced (D-024, D-025).** The owner said
   "không giảm số poly nữa", then "anh muốn tăng lên 500k poly luôn, vì art hiện tại quá xấu".
   - Every source model has ≥ 500,000 triangles.
   - Spend them on real shape: curvature, veins, nodes, lashings, strand fringes.
   - Flat cards don't count. Padding doesn't count either: no tube leaves, hidden subdivisions
     or extra instances added to reach the number.
   - Never cut detail to fit a ceiling. The baseline-3d §1 figures are floors for the source
     tier, not caps.
   - Runtime reduction happens only after the 60 fps scene spike (ADR-0003), and the owner decides it.
5. **Era.** Nothing outside the 199x rules in the material bible. Props with no source are
   `[unsourced — stylized]` (D-016).
6. **Tripo is the fallback for parts only** (D-021).
   - Use it when a part fails **on shape** after **4 Forma rounds**, for organic parts: flowers,
     fruit, cloth, figures.
   - A colour or surface failure is fixed in Forma: materials, the gamma rule above.
   - Structures stay in Forma; the owner said "dùng forma đi em".
   - Build per part, then assemble and rig.
   - Report to the owner before any batch of more than 20 generations, and log the credits used.
   - Never print upload grants or signed URLs.
   - A Tripo part is reference until a review passes it. Once it passes, it goes into the
     accepted-parts registry (§2) and is reused.
7. **No repo-root `assets/` folder.** No sleep-polling: long renders and exports run in the background.
8. **Measure before you instruct.** No fix item, review comment or approval may rest on "looks".
   Every claim about colour, size, position or count carries a number from `concept_probe.py`,
   the review report or `glb_stats.py`. M1a had eight wrong instructions written by eye:
   - "the post is pale straw" (the concept measures `#CC8B32`);
   - "the scarecrow is 0.75× the post";
   - "the hut has closed walls" (it was shadow);
   - "the trellis is 0.62 W left of centre";
   - "a soil mound" (it was sunlight);
   - wall height 10% (it is 17%);
   - rounded gourd lobes;
   - "GTAO causes white speckles" (it was the background keying).

   Each one cost a round.
9. **Exceptions are written down or decided by the owner.** If a check cannot pass for a stated
   reason (for example an aspect difference forced by an owner lock), record it in the task log
   with the number and the reason, and set `aspect_gate: false` plus `aspect_note` (or
   `gate: false` plus `why` for a class) so the report shows it as INFO. Approving past an
   unrecorded failing check is not allowed.

## 1. Spec and concept

- Find the spec row (`ASSET-0xx`) and the concept image `design/concept/m1a/<name>.png`.
  If the owner gave a target image, it replaces the concept (style guide §12).
- Create or update `production/asset-tasks/TASK-Axxx-<name>.md`, using `TASK-A008-ruong-lua.md`
  as the template: role, silhouette per level, states, parts list, budget, log.
- **Find the object's frame in the concept first.** Measure where the object's box is in the
  image, and its width in pixels, before any other number. The trellis frame was misjudged at
  ×1.5 wider and ×1.25 taller than it is, and every proportion built on that guess was wrong.
- **The viewer is orthographic at el 30° / az 45°, and both are locked.** Under that projection
  the camera elevation only scales vertical extents: a ratio of two horizontal widths (gable
  width to front length) does not change with el, so a footprint mismatch is never a camera
  problem. Fix it in the true geometry (depth, length), not with el, yaw or a stretch. To read
  the concept's camera, use two ground edges at right angles: the product of their screen
  slopes is sin²(el), and you can check the method on your own render (it gives 0.25 at 30°).
  Nhà lv1 r17 tested this one factor at a time and disproved the "el compensation" guess.
- **Count repeated parts before the first build**: tiles per row, rows per slope, floor tiles,
  brick courses, steps. Nhà lv1 ran 22 rounds with every repeated part about 1.85× too small
  (36 tiles a row against the concept's 19), and the roof read busy the whole time. The count
  is a shape measurement: fix it before any texture work. It does not explain texture numbers
  on its own (r23: bigger tiles lowered roof fine), so test that separately.
- Measure the concept with `concept_probe.py` (§6) and convert pixels to fractions of the
  object's width. Measure:
  - the height of each band;
  - the inset of each edge;
  - the count and spacing of repeated parts;
  - 5 to 8 sampled colours, each with its region and HSV mask.

  Write the numbers **and the commands** into the task. They become `measurements` and
  `classes` in the review spec.

### 1b. Write the QA tests first (TDD)

Before the first build, turn every concept measurement and every owner decision into a test in
`design/assets/qa/<asset>.qa.json`. The example is `struct_nhabagian_lv1.qa.json`. Each test
holds:
- `hypothesis`: the claim, in one line;
- `source`: the measurement command, or the owner's words with the date;
- `expect`: the target and its tolerance.

Test kinds:
- `glb_stat` reads the triangle count, pivot and size.
- `clusters` counts repeated parts: tiles per row, rows, courses, steps.
- `extent`, `diff` and `ratio` measure node boxes in the house frame: porch depth over door
  width, eave past the columns, base over column diameter, door recess.
- `report` takes a row of review_asset's report: colour, texture, IoU, aspect.
- `measurement` takes a value from a measuring script.

Name the nodes in the `.forma` file so that a regex can find each part (`pil1`, `wfront`,
`tilef…`). Then run it:

```bash
python3 -I .claude/skills/forma-asset-pipeline/scripts/qa_asset.py design/assets/qa/<asset>.qa.json   # red: all NOT ASSESSED
python3 -I .claude/skills/forma-asset-pipeline/scripts/qa_asset.py design/assets/qa/<asset>.qa.json \
    --glb <model.glb> --report <review>/r<N>/report.json [--measurements meas.json] --out <review>/r<N>/qa.md
```

- Run it after every export. It is part of the round report: put the `qa.md` table under
  VERDICT.
- A round is green only when `qa_asset.py` exits 0 **and** review_asset passes.
- **Never edit a test to turn it green.** A test changes only with a new concept measurement or
  an owner decision; add that to a `history` field on the test.
- Nhà lv1 shows why: written after r26, the tests caught a regression nobody had seen. The
  front roof had 5 tile rows, while the concept has 7–8.

## 2. Kit parts and the accepted-parts registry

- List every part the concept shows.
- **Check the registry below first.** A part that already passed review is reused, scaled or
  recoloured, never rebuilt. Rebuilding a passed part re-opens rounds that are already closed.
- For each new part, add a function to `kit_lib.py`.
  - Make it deterministic: noise comes from `h(i, k)`.
  - Give materials the concept's sRGB samples (rule 2).
- **Never scale an assembled asset non-uniformly** (a "stretch" to fit length). It widens every
  tile, column and door, and can flip normals. Nhà lv1 ran stretch 1.5 for many rounds: the tiles
  came out wider than long, which explained why the roof never read right. Build at true length
  with more repeats.
- Render each new part on its own with `viewer_kit.html` and check it before you assemble. This is
  not optional for repeated parts. On nhà lv1 a 3×3 proto render found two bugs that 12 roof
  rounds had missed:
  - concave tiles: an arc sign flip under rotation;
  - a straight sweep path that Forma collapsed to two sections.
  - Do a close-up at `--hw 0.25`.
  - Check its section and segment counts against §4.

**Accepted parts** (passed in an approved asset; reuse them):

| Part | Where | Passed in |
|---|---|---|
| Rice clump with mud collar (collar top 3 mm above water, one collar per clump) | `kit_lib` rice clump | rice lv1 v7 (D-026) |
| Ripe ear v3 (≥ 8-sided grains, curved rachis) | `kit_lib` ear | rice lv3 r12 (automatic PASS; lv3 not yet approved) |
| Blade: flat V-fold, 3–5 points across, ≥ 16 segments along | `kit_lib` blade | rice lv1 v7 |
| Outer bank `kit_dat_bac` | `kit_lib` | rice lv1 v7 |
| Haystack `kit_dong_rom` | `kit_lib` | rice lv2 r7 |
| Thatch hut roof (`kit_leu_ra` thatch) | `kit_lib` | rice lv2 r7 |
| Trellis bamboo frame and lashings | `assemble` for giàn mướp | giàn mướp lv1 r10 (D-026) |
| Luffa flower, Tripo `ganmuop-hoa-v1`, instanced 3× | Tripo part, merged with `merge_glb_multi.py` | giàn mướp lv1 r10 (D-026) |
| Bù nhìn and gàu sòng | Tripo parts | rice lv2/lv3 props |

Add a row when a part passes. Remove one only with a D-xxx entry.

**Forma gotchas** (each cost at least one round):

- **The 4096-statement limit.** Batch repeats into `inst(_proto, at=[...])` sets (`clump_multi`).
- **Inst sets are named after their proto.** Instancing the same proto twice replaces the first
  set: 49 rice clumps collapsed, and the trellis edge lumps vanished. Give every proto a unique name.
- **`cyl(axis=x|y, at=(x, y, z))` ignores z** and sits the bar on the ground. Use `kit_lib.hcyl()`.
- **Sweep along +x, then rotate.** A sweep path that starts vertical has an unstable start frame,
  and the profile twists.
- **There is no vertex colour.** A gradient is several pieces with separate materials.
- **Sections are not round by default.** `revolve(..., segs=4)` is a diamond, which looked like
  cubes up close. Use ≥ 8 sides for anything round.
- **Blades are the exception to closed sections.** A leaf is an open, flat V-fold. A closed tube
  leaf looks like a straw and wastes triangles.

## 3. Assemble, lint and export

```bash
set -euo pipefail
python3 -I design/assets/models/forma/kit/assemble_<asset>.py full > <asset>.forma
python3 -I .claude/skills/forma-asset-pipeline/scripts/lint_forma.py <asset>.forma
rm -f <asset>.glb
npx forma-3d@0.4.5 eval --scene --strict --out <asset>.glb <asset>.forma
python3 -I .claude/skills/forma-asset-pipeline/scripts/glb_stats.py <asset>.glb
```

- One assembly script per asset family, for example `assemble_rice.py` for lv1, lv2 and lv3.
- Also produce a `green` variant (no ready-state overlay) when the asset has states.
- `postprocess_glb.py` adds the `fx_anchor` node.
- **Lint before export.** `lint_forma.py` fails on:
  - more than 4096 statements;
  - a proto instanced twice;
  - an inst of an undefined proto;
  - a round primitive with fewer than 8 sides;
  - a horizontal `cyl` with a z offset;
  - error text in the file.

  It warns on a name that is redefined harmlessly. A part that is deliberately low-sided
  (a 6-sided lump a few mm across) is listed with `--allow-low-segs NAME`, with the reason in
  the task log. Exit 0 PASS, 1 FAIL, 2 NOT ASSESSED.
- **A failed export must stop the build.**
  - Past 4096 statements, `forma-3d eval` prints an error and writes no new GLB, and a script
    that ignores the error ships the previous GLB.
  - Use `set -euo pipefail` (a pipe such as `| head -2` hides the exit code without
    `pipefail`) and delete the old `.glb` first.
  - Compare the triangle count with the previous build: an unexplained change of more than 10%
    means a part vanished or doubled.

## 4. Render (standard viewer)

```bash
python3 -I .claude/skills/forma-asset-pipeline/scripts/render_asset.py <asset>.glb full.png --hw 0.86 --cy 0.15
```

- **Framing check.** The object must not touch the image border. A box touching the border hides
  silhouette errors and breaks IoU. Widen `--hw` and log it.
- **Mandatory close-up.** Render with `--hw 0.25`, centred on the densest detail (rice ears,
  leaves, thatch). Paste it next to a concept crop at the same scale
  (`concept_probe.py --pair`). At 45° the full view hides primitive shapes: 4-sided grains
  passed every full-view check. Check every repeated small part:
  - its cross-section has ≥ 8 sides (blades: flat V-fold, §2);
  - its profile has ≥ 7 points;
  - its curves have ≥ 12 segments (blades ≥ 16 along the length);
  - it reads as the concept shape at close range.
- Make extra angles for the log with `--az 135`, `--el 60` or `--el 5`. These never replace the 45°/30° shot.
- Close-ups of a corner or one wall: `--cx` and `--cz` move the look-at point on the ground (metres).
  They change framing only, never the lighting.
- **Cream background keying.**
  - `--bg cream` replaces only background pixels connected to the image border (flood fill).
  - In a close-up with no visible background it replaces nothing, and the output line says
    `background NOT keyed`.
  - Before 2026-12-05 it replaced every pixel near the corner colour. That put cream speckles on
    bright blade creases and pale water in close-ups (rice lv1 v7, lv2).
  - If you see white speckles, first check the render line for the keying note and compare with
    `--bg raw`, before changing the model. Never change `viewer_standard.html`'s normal shot.
- **Silhouette mask sidecar (2026-12-06).** With `--bg cream`, `render_asset.py` also renders
  `<shot>.mask.png`: the viewer's `mask=1` mode draws the model flat white and unlit on black (no
  floor, no shadow, same camera). `review_asset.py` reads the model foreground from it instead of a
  colour threshold, and its report row "model foreground source" says which was used. This fixed
  pale parts lost against the cream background (npc_suu's hat: IoU 0.745 → 0.803). The mask pass
  is added after the normal shot's code path and leaves the normal shot unchanged. Delete or
  regenerate the sidecar with the shot: a stale mask is removed on every render.
- **Know the render noise floor.** Two renders of the same GLB are not identical: in M1a, 22% of
  pixels differed, with mean dE about 1.1 and p95 about 4.5. A before/after check finer than that
  cannot be measured from renders. To prove a refactor changed nothing, compare the GLBs:
  - each material's baseColorFactor;
  - the triangles.

  Use renders only as a second check.
- **Don't name a cause, or withdraw one, without a test that changes only that factor.** On nhà
  lv1 r1 the reviewer first blamed the gamma bug, then withdrew that because the refactor changed
  nothing on screen. The withdrawal was the mistake: the refactor deliberately preserved the old,
  double-converted output, so it could not test the cause. The real test was to re-render the same
  geometry with the concept's sRGB passed once. That cut dark pixels from 25.6% to 9.5% (concept
  5.0%), so the gamma bug was the cause. Name or withdraw a cause only after that kind of test.
- **Render after every export.** The review refuses a render older than its GLB (NOT ASSESSED).
- Exit code 2 means the render failed. Report NOT ASSESSED, not an old image.

## 5. Automatic review

```bash
cp .claude/skills/forma-asset-pipeline/templates/review_spec.json design/assets/models/forma/review/<asset>/
# edit: concept, renders, glb, tri_min (default 500000), size_m, classes (HSV + regions), measurements
python3 -I .claude/skills/forma-asset-pipeline/scripts/review_asset.py \
    --spec design/assets/models/forma/review/<asset>/review_spec.json \
    --out  design/assets/models/forma/review/<asset>/r<N>
```

The script writes:

- `cmp.png`: concept | renders.
- `overlay.png`: 50% blend with the bounding boxes aligned.
- `silhouette.png`: red where only the concept has shape, blue where only the model does.
- `palette.png`: the 6 dominant colours of each image.
- `report.md` and `report.json`.

It checks:

| Check | Pass |
|---|---|
| triangles (`glb_stats.py`, counts instances) | ≥ `tri_min` (500k, D-025) |
| pivot | lowest point y = 0 ± 0.01 m |
| size | `size_m` ± 10% |
| silhouette IoU after box alignment | ≥ 0.80 |
| box height/width | ± 10% of the concept (`aspect_gate: false` + `aspect_note` = INFO, rule 9) |
| each colour class | Lab dE ≤ 12 and abs(dL) ≤ 10 |
| each class's centre, height and area | ± 0.08 of object width |
| reviewer measurements | each ± `tol_pct`; needs `model_source`, else NOT ASSESSED |
| surface variation per class (aged look) | std of L in 8 px windows (grain) and across 32 px blocks (mottling), ± `texture_tol_pct` (25%); gated when `texture_gate: true`, which every new asset sets |

It also reports, for writing fixes:

- **Silhouette mismatch by side.** This is the share of concept-only and model-only pixels in
  the top, bottom, left and right thirds. For example: "concept-only: top 8%, right 8%" means
  the model is missing shape at the top right.
- **Colour direction** for every class: dL, dC and dh in words ("darker, more saturated, hue
  toward red/orange"). Write the fix from these, not from the swatch.

Calibration: the approved lv1 scores dE 5.8–11.7 and dL ≥ -9.3. The script passes it and fails
a copy 25% darker (dL -12 to -22) and a copy 20% flatter (aspect -22%).

Exit code and verdict:

- **0 PASS:** every check passed.
- **1 FAIL:** at least one check failed.
- **3 NOT ASSESSED:** at least one check could not run. The report names each reason. The
  reasons are:
  - a missing GLB, `size_m` or colour classes;
  - a class not found;
  - an LFS pointer instead of an image;
  - a render older than the GLB;
  - a measurement without `model_source`.

  After a fresh checkout, file times can be out of order: re-render, then review.

FAIL outranks NOT ASSESSED, which outranks PASS. NOT ASSESSED is never sent as a pass: supply the
input and run again.

**Aged surfaces (owner, nhà lv1: "quá trơn").** Forma gives one flat colour per material, so
plaster, tiles, brick and wood read as plastic.
- `unwrap()` packs a separate atlas per part, which gives uneven texel density. Instead,
  `kit/texture_glb.py` writes box-projected UVs and bakes seeded procedural multiplier textures
  (mean ≈ 1.0, so colour dE holds).
- Measure both scales. An 8 px metric alone passed plaster whose large lime patches were missing,
  and missed roof tiles whose dark per-tile smudges read as dirt (coarse +48%).

## 6. Visual review: measure first

The script's verdict is half of the review. The reviewer opens `cmp.png`, `overlay.png` and
`silhouette.png` and fills the visual checklist at the bottom of `report.md`.

- Each line gets PASS or FAIL and a reason.
- Also go through forma-style-guide §7 items 1–7.
- For assets with an owner target, go through the per-point table in §12.

**Before writing any item, measure it** (rule 8):

```bash
# colour and extent of a part in the concept (fractions of the image; HSV mask drops neighbours)
python3 -I .claude/skills/forma-asset-pipeline/scripts/concept_probe.py concept.png --region 0.66 0.92 0.11 0.24 --hsv 25 45 0.35 0.5
# the same part on the render, then a side-by-side crop pair for the log
python3 -I .claude/skills/forma-asset-pipeline/scripts/concept_probe.py full.png --region 0.60 0.85 0.15 0.30 --hsv 25 45 0.35 0.5
python3 -I .claude/skills/forma-asset-pipeline/scripts/concept_probe.py concept.png --pair close.png --region 0.6 0.9 0.1 0.3 --region2 0.3 0.7 0.2 0.6 --out pair.png
```

- Exit 2 means nothing matched the mask. Fix the region or mask; never write a colour from it.
- Before calling something a shape ("walls", "a mound"), crop it at the same scale in both
  images. Dark areas may be shadow and bright areas may be sun. Check the shape on the
  `--el 60` render as well.

Then write **one numbered fix list** that merges the automatic fixes with the visual ones. Each
item says:

- what is wrong;
- the measured value against the target, with the command or report row;
- which function or value to change.

Examples:

- "3. Hut roof back slope floats 0.04 above the ridge (el 60 render): `kit_leu_ra` second slope z −0.04."
- "5. Moss dL −14, dC +9, hue toward red (report row moss_rim): MOSS `(0.47, 0.69, 0.25)` → about `(0.55, 0.76, 0.30)`."
- "7. Silhouette concept-only top 8%: the haystack is 0.06 W too short; `kit_dong_rom` height 0.21 → 0.27."

## 6b. Round protocol (builder and reviewer)

- **One round = one commit.** Each review names the round and commit it reviewed (`r12 @ ba19457`).
  Messages cross; a review of an older commit is marked stale and not acted on.
- **The fix list carries over.** Each round's list starts with the previous list, and every item
  is marked:
  - `done` (with the measured value now);
  - `not done` (with the reason);
  - `withdrawn` (with the measurement that disproved it).

  An item open for **2 rounds** is flagged. Either the instruction is wrong (re-measure it), or
  the part needs a different approach (rule 6).
- **Builder's report format:**

  ```
  ROUND r<N> @ <commit>
  TRIANGLES <n> (prev <n>)
  VERDICT <PASS|FAIL|NOT ASSESSED> (exit <code>)
  FIXES 1 done … | 2 not done: <why> | …
  GAPS <anything not built, not measured or not rendered>
  IMAGES cmp.png, close.png, …
  ```

- **Withdrawing is allowed and expected.** When a measurement shows a review instruction was
  wrong, withdraw it in the next list with the number, so the builder does not keep chasing it.
- **Owner questions are batched.** Collect open owner decisions (an aspect exception, a level's
  height) in one list in the task log, and ask once. Don't repeat the question every round.

Iterate. Each round adds `r<N>/` and a log line: round, changes, verdict, triangles, images.
After **4 rounds** still failing on a part's shape, propose the Tripo fallback for that part (rule 6).

- **Never game a gate.** Every geometry change must cite a concept measurement. On nhà lv1 r7, the
  front terrace was made three times deeper than the concept to pass the aspect gate, and the house
  looked wrong. When concept-true proportions cannot meet a gate at the fixed camera, record a
  rule 9 exception with the numbers. A gate number never outranks the concept.

## 7. Approval and hand-off

- **Group samples need the owner** (baseline §3). These are:
  - giàn mướp lv1 (Cây cối), approved in D-026;
  - máy tuốt lv1 (Máy móc);
  - chuồng gà lv1 (Chuồng trại);
  - nhà lv1 (Nhà);
  - Sửu (Nhân vật).

  Send `cmp.png`, the close-up pair and the fix-list status. Record approval as a D-xxx entry
  that quotes the owner.
- **Other assets:** the orchestrator approves when all of these hold:
  - the automatic verdict is PASS, with exceptions recorded as INFO (rule 9);
  - every visual line is PASS;
  - the asset is at least as close to its concept as the group sample is to its own.

  Send the images to the owner anyway, as they arrive.
- **Commit:** `.forma`, `.glb`, `review_spec.json`, the latest `r<N>/` folder and the task log.
  Use Conventional Commits; images go through LFS. Add newly accepted parts to the §2 registry.

## 8. Order (baseline-3d §4)

1. Giàn mướp lv1 and máy tuốt lv1, with bamboo, wood and thatch parts. Also the Ruộng props
   (gàu sòng, lều rạ, đống rơm, bù nhìn), which were weak in Forma.
2. Nhà lv1, nền lô, cổng (tile, brick and lime parts).
3. Chuồng gà lv1, ao lv1, ô đất khoá and trống.
4. Every remaining level, and lũy tre.
5. Characters and animals: ≤ 60 bones; rig on the runtime mesh.
6. Scene spike at 60 fps. Then fix runtime budgets.

Changing this order needs a D-xxx entry and the owner's approval.

## Files

- `scripts/viewer_standard.html`: frozen review viewer (three r187).
- `scripts/shot.cjs`: headless render of the viewer (Playwright).
- `scripts/render_asset.py`: GLB → PNG with the standard viewer; flood-fill background keying.
- `scripts/lint_forma.py`: pre-export lint of a `.forma` file (§3).
- `scripts/concept_probe.py`: colour and extent of a region, and crop pairs (§6).
- `scripts/review_asset.py`: automatic review (§5).
- `scripts/glb_stats.py`: triangles, size and pivot. Needs no packages.
- `scripts/qa_asset.py`: the test-first QA (§1b). `scripts/test_qa_asset.py` holds its
  self-tests, which watch every gate fail on a synthetic GLB:
  `python3 -m pytest -q -p no:cacheprovider .claude/skills/forma-asset-pipeline/scripts/test_qa_asset.py`.
- `templates/review_spec.json`: the spec with the lv1 v7 values.
