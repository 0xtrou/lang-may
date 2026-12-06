---
name: tripo-asset-pipeline
description: Build one Làng Mây 3D asset (house, structure, prop) with Tripo from its concept image in about 10 minutes - upload, image_to_model HD v3.5, then one local command that fixes normals, yaw, scale and pivot, grades colours to the concept and reviews it in the standard viewer. Default flow for every remaining M1a asset since D-031; Forma is the fallback.
---

# Tripo asset pipeline (D-031)

Target: **about 10 minutes per model** from concept to reviewed GLB:
- about 6 min of Tripo generation;
- about 1 min for the local command;
- 2–3 min to look at the images and write the verdict.

Do not spend extra rounds on a model. If it fails, use one of the two exits in step 5.

Rules from CLAUDE.md still apply: era per the material bible, never print upload grants or signed URLs, no sleep-polling, no repo-root `assets/`.

## 1. Inputs (1 min)
- Concept image: `design/concept/m1a/<asset>.png`. One clean 3/4 view on a plain background, the same image the review compares against.
- Review spec: reuse the asset's `review_spec.json` if one exists, otherwise `forma-asset-pipeline/templates/review_spec.json`.
  - Keep `regions_px.concept`. The pipeline maps the model boxes itself.
  - Remove `size_m`.
- Set `"texture_gate": false` in the spec (D-031, owner-confirmed).
- `--long` (buildings, props) or `--height` (characters, total height with hat/horns): the asset's longest horizontal side in metres. Take it from `design/assets/baseline-3d.md`, or from the Forma model if one exists (nhà ba gian lv1: 2.589).

## 2. Generate (≈6 min, Tripo MCP)
1. Upload the image:
   - call `tripo_create_image_upload_grant` (`image/png`, exact byte size);
   - PUT the file with the returned headers;
   - print only the HTTP status. Never echo the URL.
2. Call `tripo_image_to_model` with:
   - `family hd`, `model_version v3.5-20261108`;
   - `geometry_quality detailed`, `texture true`, `pbr true`, `texture_quality detailed`;
   - no `face_limit` (D-024/D-025: the 500k triangle floor);
   - `idempotency_key` `langmay-<asset>-img2model-v35-<yyyymmdd>`, one per intent. Never retry with a new key to "try again".
3. Do not poll in a loop. Schedule a single check-in about 6 min later with `send_later`, or do other work. Then read `tripo_get_model_task`, then `tripo_get_model_asset`.
4. Download `model_url` with `curl -sS -o raw.glb`. The URL is signed: do not print it.

## 3. Local pipeline (≈1 min, one command)
```bash
python3 .claude/skills/tripo-asset-pipeline/scripts/tripo_pipeline.py raw.glb \
  --concept design/concept/m1a/<asset>.png --spec review_spec.json --long <m> --out <dir>
```
What it does, in order:
- **unmeshopt:** removes Tripo's meshopt compression.
- **Auto yaw:** projects the mesh in the locked viewer camera (ortho, az 45, el 30) every 5°. It scores silhouette IoU, colour match and the overlap of dark features. The dark-feature score separates front from back.
- **Normals:** recomputes vertex normals. Tripo ships about 20% flipped normals, which render as lavender patches.
- **Placement:** a `yaw_root` node, a uniform scale to `--long`, and the pivot at the bottom centre.
- **Render and review:** renders in the standard viewer and runs `review_asset.py` (`review_fix/`).
- **Grade:** moves each colour class's texels by concept/render mean RGB, then renders and reviews again (`review_graded/`).
  - Overlapping masks go to the nearest class.
  - Classes limited by `regions_px` (doors) are not graded.

Outputs in `<dir>`:
- `graded.glb`, `fixed.glb`;
- `pipeline.json`: yaw table, scale, size, per-step seconds and the grade log;
- review folders with `cmp.png`, `overlay.png`, `silhouette.png` and `report.md`.

Exit codes:
- `2`: a step could not run. That is NOT ASSESSED, never a pass.
- Otherwise the code is review_asset's.

Check `cmp.png` first. A wrong auto yaw is obvious (back wall facing the camera). Re-run with `--yaw <deg>` (≈50 s).

## 4. Verdict (2–3 min)
**Gates, from review_asset:**
- triangles ≥ 500k;
- pivot at ground;
- silhouette IoU ≥ 0.80;
- colour dE ≤ 12 and |dL| ≤ 10 per class;
- aspect ±10%. The camera-elevation exception still applies: the concept is shot at about 16–24°, the viewer at 30°.

**Texture rows (fine 8 px, coarse 32 px) are INFO in this flow** (owner-confirmed, D-031). They were calibrated on Forma's procedural textures. A Tripo texture is painted from the concept itself, so they would fail most Tripo models on numbers alone. The visual checklist replaces them:
- the part counts the concept shows (columns, doors, steps, tile rows), counted on `cmp.png`;
- no flipped or holed surfaces;
- no lavender patches;
- era per the material bible.

Then send the owner `cmp.png` and one close-up.

`qa_asset.py` node-name tests do not apply: Tripo returns one unnamed mesh. Count the parts on the image instead and write the counts in the verdict.

## 5. When it fails
- **Shape or count wrong:** one `image_to_model` retry is allowed. Use a new key with the suffix `-r2`, and a cleaner input: crop the concept tighter or remove the ground shadow. Do not do a third.
- **Still wrong:** fall back to `forma-asset-pipeline` for that asset, or to Tripo per part (D-021).

## 6. Store
- `design/assets/tripo/<asset>/`:
  - the raw Tripo GLB (meshopt, ≈35 MB). **Check that it is tracked by Git LFS** (`git check-attr filter`) before committing;
  - `pipeline.json`;
  - the review folder;
  - a README with the task id and the exact command.
- The graded GLB is rebuilt from these by the same command. Do not commit the uncompressed 130 MB file.
- The runtime mesh (LOD, decimation) is a separate step after the scene spike (ADR-0003).

## Files
- `scripts/tripo_pipeline.py`: the local pipeline.
- `scripts/unmeshopt.mjs`: meshopt decoder wrapper. The decoder path is filled in at run time from the viewer's three cache.
- It reuses `forma-asset-pipeline/scripts/render_asset.py` and `review_asset.py`.

## Measured on nhà ba gian lv1 (T1, 2026-12-06)
- Tripo generation: 6 min 14 s.
- Pipeline: 51 s. Auto yaw −30° (hand-tuned −27°).
- Review: IoU 0.892; colours all PASS (roof dE 9.0, plaster 4.0, floor 6.3, door 9.1).
- Aspect +11.1%: the camera-elevation exception (Forma r27 was +6.6 to 8.6%).
