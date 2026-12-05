---
name: forma-asset-pipeline
description: Build one Làng Mây 3D asset (structure, house, prop, character) with Forma from kit parts, render it with the standard review viewer, and review it against its concept image with numbers (cmp sheet, 50% overlay, silhouette IoU, Lab colour per part, proportions, triangles, pivot) plus a visual checklist. Use for every new or reworked 3D model in M1a and later, and for reviewing a model someone else built.
---

# Forma asset pipeline (Làng Mây)

The process that produced the owner-approved rice paddy lv1 (D-022), written down so every
other asset goes through the same steps and the same review. Decision record: D-023.

**Canon to read first, by section:** `design/assets/baseline-3d.md` (budgets §1, kit §2,
group samples §3, order §4), `design/art/forma-style-guide.md` (§3 palette, §7 checklist,
§8 kit assembly, §10 rice, §11 Tripo fallback, §12 target-matching method),
`design/material/material-bible.md` (era rules), the asset's spec in `design/assets/specs/`.

## 0. Rules (non-negotiable)

1. **The viewer is fixed.** `scripts/viewer_standard.html` is the one lv1 was approved with:
   orthographic camera 45° azimuth and 30° down; ACES tone mapping, exposure 1.0; sun `#FFE2B8` at 4.8;
   hemisphere `#DDEBFF`/`#9C8AB0` at 0.5; sky env `#BFE3EE`→cream; GTAO 0.9; saturation 1.10,
   contrast 1.05; material `nuoc` becomes water `#7FA8B0` at opacity 0.30. To fix how a model
   looks, change its materials, never these values. Only framing (`--hw`, `--cy`) may change,
   and it goes in the log.
2. **Colours are sRGB in `kit_lib.py`.** `mat()` converts them to linear (`x ** 2.2`). Never
   pass sRGB straight into a material: that washes the colours out.
3. **Build from kit parts, then assemble** (D-018). Repeated parts are reused, never re-modelled. Shared kit:
   `design/assets/models/forma/kit/kit_lib.py`. New parts go into it as functions that
   return Forma-Pipe text at the origin (pivot at ground contact, Z-up, 1 unit = 1 m).
   Forma has no `load`; assemble with Python and `place()`.
4. **Triangles: at least 500k per object, never reduced (D-024, D-025).** Owner: "không giảm số poly
   nữa", then "anh muốn tăng lên 500k poly luôn, vì art hiện tại quá xấu". Every source model has ≥ 500,000 triangles. Spend them on real
   shape: curvature, veins, nodes, lashings, strand fringes. Flat cards don't count. Never cut
   detail to fit a ceiling. The baseline-3d §1 figures are floors for the source tier, not caps.
   Runtime reduction happens only after the 60 fps scene spike (ADR-0003), and the owner decides it.
5. **Era.** Nothing outside the 199x rules in the material bible. Props with no source are
   `[unsourced — stylized]` (D-016).
6. **Tripo is the fallback for parts only** (D-021). Use it for organic props and parts that
   still fail after **4 Forma rounds**. Build per part, then assemble and rig. Report before any
   batch of more than 20 generations. Log the credits used. Never print upload grants or signed
   URLs. The owner chose Forma for structures ("dùng forma đi em"). Tripo parts are reference
   until a review passes them.
7. **No repo-root `assets/` folder.** No sleep-polling: long renders run in the background.

## 1. Spec and concept

- Find the spec row (`ASSET-0xx`) and the concept image `design/concept/m1a/<name>.png`.
  If the owner gave a target image, it replaces the concept (as in §12 of the style guide).
- Create or update `production/asset-tasks/TASK-Axxx-<name>.md`, using `TASK-A008-ruong-lua.md`
  as the template: role, silhouette per level, states, parts list, budget, log.
- Measure the concept before modelling, in pixels converted to fractions of the object's width:
  height of each band, inset of each edge, count and spacing of repeated parts, and 5 to 8
  sampled colours with hex codes. Write these into the task. They become `measurements` and
  `classes` in the review spec.

## 2. Kit parts

- List every part the concept shows. Reuse a kit part where one exists (baseline §2).
- For each new part, add a function to `kit_lib.py`.
  - Make it deterministic: noise comes from `h(i, k)`.
  - Give materials sRGB values taken from the concept samples.
- Render each new part on its own with `viewer_kit.html` and check it before you assemble.

## 3. Assemble and export

```bash
python3 -I design/assets/models/forma/kit/assemble_<asset>.py full > <asset>.forma
npx forma-3d eval --scene --strict --out <asset>.glb <asset>.forma
```

- One assembly script per asset family, for example `assemble_rice.py` for lv1, lv2 and lv3.
- Also produce a `green` variant (no ready-state overlay) when the asset has states.
- `postprocess_glb.py` adds the `fx_anchor` node.
- **A failed export must stop the build.** A Forma file holds at most 4096 statements; past that,
  `forma-3d eval` prints an error and writes no new GLB, and a build script that ignores the error
  ships the previous GLB. Run with `set -e` (or check the exit code and stderr for `ERR`), delete the old
  `.glb` before exporting, and batch repeated parts with instancing (`clump_multi`) to stay under the limit.

## 4. Render (standard viewer)

```bash
python3 -I .claude/skills/forma-asset-pipeline/scripts/render_asset.py <asset>.glb full.png --hw 0.86 --cy 0.15
```

- **Mandatory close-up:** render with `--hw 0.25` centred on the densest detail (rice ears, leaves,
  thatch). Paste it next to a concept crop at the same scale. At 45° the full view hides
  primitive shapes: the ripe rice grains were 4-sided diamonds (`revolve(..., segs=4)`) and looked
  like cubes up close, but passed every full-view check. Check every repeated small part:
  - its cross-section has ≥ 8 sides;
  - its profile has ≥ 7 points;
  - its curves have ≥ 12 segments;
  - it reads as the concept shape at close range.
- Make extra angles for the log with `--az 135`, `--el 60` or `--el 5`. These never replace the 45°/30° shot.
- **Cream background keying.** `--bg cream` replaces only background pixels connected to the image
  border (flood fill). In a close-up with no visible background it replaces nothing, and the
  output line says `background NOT keyed`. Before 2026-12-05 it replaced every pixel near the corner colour,
  which put cream speckles on bright blade creases and pale water in close-ups (rice lv1 v7, lv2).
  If you see white speckles, first check the render line for the keying note, and compare with
  `--bg raw`, before changing the model. Never change `viewer_standard.html`.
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
| box height/width | ± 10% of the concept |
| each colour class | Lab dE ≤ 12 and abs(dL) ≤ 10 |
| each class's centre, height and area | ± 0.08 of object width |
| reviewer measurements | each ± `tol_pct` |

Calibration: the approved lv1 scores dE 5.8–11.7 and dL ≥ -9.3. The script passes it and fails
a copy 25% darker (dL -12 to -22) and a copy 20% flatter (aspect -22%).

Exit code and verdict:

- **0 PASS:** every check passed.
- **1 FAIL:** at least one check failed.
- **3 NOT ASSESSED:** at least one check could not run (missing glb, `size_m` or
  colour classes, a class not found, an LFS pointer instead of an image, or a render older than
  the glb). The report names each reason. After a fresh checkout, file times can be out of order:
  re-render, then review.

FAIL outranks NOT ASSESSED, which outranks PASS. NOT ASSESSED is never sent as a pass: supply the
input and run again.

## 6. Visual review and fix list

The script's verdict is half of the review. The reviewer opens `cmp.png`, `overlay.png` and
`silhouette.png` and fills the visual checklist at the bottom of `report.md`.

- Each line gets PASS or FAIL and a reason.
- Also go through forma-style-guide §7 items 1–7.
- For assets with an owner target, go through the per-point table in §12.

Then write **one numbered fix list** that merges the automatic fixes with the visual ones. Each item says:

- what is wrong;
- the measured value against the target;
- which function or value to change.

Examples:

- "3. Hut roof back slope floats 0.04 above the ridge: `kit_leu_ra` second slope z −0.04."
- "5. Moss dL −14: MOSS `(0.47, 0.69, 0.25)` → about `(0.55, 0.76, 0.30)`."

Iterate. Each round adds `r<N>/` and a log line: round, changes, verdict, triangles, images.
After **4 rounds** still failing on a part, propose the Tripo fallback for that part (rule 6).

## 7. Approval and hand-off

- **Group samples need the owner** (baseline §3). These are:
  - giàn mướp lv1 (Cây cối);
  - máy tuốt lv1 (Máy móc);
  - chuồng gà lv1 (Chuồng trại);
  - nhà lv1 (Nhà);
  - Sửu (Nhân vật).

  Send `cmp.png` and the fix-list status. Record approval as a D-xxx entry.
- **Other assets:** the orchestrator approves when the automatic verdict is PASS, every visual
  line is PASS, and the asset is at least as close to its concept as the group sample is to its
  own. Send the images to the owner anyway, as they arrive.
- **Commit:** `.forma`, `.glb`, `review_spec.json`, the latest `r<N>/` folder and the task log.
  Use Conventional Commits; images go through LFS.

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
- `scripts/render_asset.py`: GLB → PNG with the standard viewer.
- `scripts/review_asset.py`: automatic review, as in §5.
- `scripts/glb_stats.py`: triangles, size and pivot. Needs no packages.
- `templates/review_spec.json`: the spec with the lv1 values.
