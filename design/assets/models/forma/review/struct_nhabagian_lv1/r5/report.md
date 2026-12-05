# Review: struct_nhabagian_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,057,384 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.8044, 0.8898, 2.0841] | [1.804, 0.89, 2.084] ± 10% | PASS | diff % [0.0, -0.0, 0.0] |
| mesh | materials | 38 | info | PASS | blot0, blot1, blotsoft0, blotsoft1, brick0, brick1, brick2, deck, door, doorframe, doorpanel, doorrail |
| silhouette | IoU after box alignment | 0.865 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: bottom 6%, left 5%, top 4%, right 4% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.625 | ± 10% | PASS | +8.3% |
| palette | concept colour #E67640 (24%) | nearest model dE 5.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 6.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 11.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 9.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 10.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 19.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #D15F33 | dE <= 12, |dL| <= 10 | PASS | dE 8.2, dL +2.7, dC +7.1, dh -3 deg (more saturated), R,G,B % [9.3, 0.1, 1.4] |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.541, 0.286, 0.215, 0.323] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D2A64A | dE <= 12, |dL| <= 10 | PASS | dE 6.4, dL +1.7, dC -0.6, dh +7 deg (hue toward yellow/green), R,G,B % [-2.0, 5.3, 3.5] |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.374, 0.581, 0.23, 0.087] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #D17442 | dE <= 12, |dL| <= 10 | PASS | dE 7.7, dL +4.1, dC +6.2, dh +2 deg (lighter, more saturated), R,G,B % [8.5, 7.8, -2.5] |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.516, 0.787, 0.158, 0.163] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #63291D | dE <= 12, |dL| <= 10 | PASS | dE 9.0, dL -1.0, dC +5.9, dh -13 deg (more saturated, hue toward red/orange), R,G,B % [8.2, -18.3, -2.8] |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.561, 0.604, 0.178, 0.035] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the bottom (the concept is bigger or taller there).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## ROUND r5 (this commit; owner items 0 and depth, crossed with r3/r4)
TRIANGLES 1057384 (prev r4 861664)
VERDICT PASS (exit 0), no gate relaxed.
Framing: full.png hw 1.3 cy 0.30 (deeper house), close.png hw 0.65 cy 0.30.
FIXES
 0 beams and brackets (owner: "đòn thừa và mất cân đối"): done.
   Before (r4): 2 porch beams (1.62 long: 0.040 x 0.034 and 0.030 x 0.026), 4 corbels at x -0.53, -0.183, 0.183, 0.53 each 0.022 wide, projecting 0.085, 0.050 tall (they jutted far from the column tops), none at the wall corners; ridge cap and tile grid not centred (ridge pieces -0.80..+0.82, tile rows ended at +0.717 on the right of even rows).
   Concept (crops of the eave, 1:1 px): one thin dark beam directly under the tile edge, and small stepped corbels at: the two end-bay outer corners, the two thin posts, the two big pillars (6, symmetric); each about 30 x 38 px of the 1536 px image = 0.021 x 0.027 of the object width (about 0.050 wide x 0.062 tall in model units, 0.028 deep).
   After: 1 beam (1.62 x 0.030 x 0.026), 6 stepped corbels 0.050 x 0.028 x 0.062 at x -0.725, -0.53, -0.183, 0.183, 0.53, 0.725 (end-bay corners at the wall front plane); removed the second beam, rafter ends and fascia; ridge cap centred (14 pieces at +-0.751 .. 0.1155 pitch, 15 lips), tile grid centred (even rows 21 tiles, odd rows 22), deck 1.64.
   Pair crop: r5/eave_pair.png (concept left, model right, same scale).
 4 depth: done with numbers. House depth 0.40 -> 0.62 (wall to wall 0.87), stretch 1.2 -> 1.05, wall 0.44 -> 0.38, pitch 28 -> 24, doors 0.14 wide (plaster centre needs more front wall). Gable fraction (rows 0.55-0.70, same method both images): concept 0.149, model 0.121 (r4 0.127). IoU 0.865 (r4 0.819), aspect +8.3%, plaster centre 0.374 (0.441), roof dE 8.2. Experiments (same gates): depth 0.62 / stretch 1.0 / wall 0.44 / pitch 28: gable 0.149 but aspect +14.6% FAIL; depth 0.62 / stretch 1.1: aspect +10.9% FAIL; every deeper variant with wall 0.44 failed the aspect gate; lowering the wall to 0.38 cost gable (0.121). So gable 0.149 and aspect <= +10% are not both reachable at the fixed camera; picked aspect/IoU.
OPEN (next round): 9 aged textures, 8 moss (dots), 5 tile lip, 6 columns (profile across the column), 7 blotches (go into the plaster texture).
IMAGES cmp.png, close.png, full.png, eave_pair.png
