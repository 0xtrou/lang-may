# Review: struct_nhabagian_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,054,984 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.8033, 0.8898, 2.0841] | [1.804, 0.89, 2.084] ± 10% | PASS | diff % [-0.0, -0.0, 0.0] |
| mesh | materials | 38 | info | PASS | blot0, blot1, blotsoft0, blotsoft1, brick0, brick1, brick2, deck, door, doorframe, doorpanel, doorrail |
| silhouette | IoU after box alignment | 0.867 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: bottom 6%, left 5%, top 4%, right 4% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.630 | ± 10% | PASS | +8.8% |
| palette | concept colour #E67640 (24%) | nearest model dE 4.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 6.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 19.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 10.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 13.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 23.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #CF5F34 | dE <= 12, |dL| <= 10 | PASS | dE 7.2, dL +2.5, dC +6.1, dh -3 deg (more saturated), R,G,B % [8.3, 0.2, 2.1] |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.544, 0.286, 0.215, 0.324] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D4A84C | dE <= 12, |dL| <= 10 | PASS | dE 6.8, dL +2.2, dC -0.6, dh +7 deg (hue toward yellow/green), R,G,B % [-1.4, 6.4, 5.6] |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.376, 0.578, 0.228, 0.087] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #D17341 | dE <= 12, |dL| <= 10 | PASS | dE 7.7, dL +3.8, dC +6.4, dh +2 deg (more saturated), R,G,B % [8.3, 6.7, -3.6] |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.513, 0.787, 0.159, 0.174] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #62291C | dE <= 12, |dL| <= 10 | PASS | dE 9.0, dL -1.4, dC +5.6, dh -13 deg (more saturated, hue toward red/orange), R,G,B % [6.9, -19.9, -4.0] |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.559, 0.601, 0.177, 0.033] | ± 0.08 of width | PASS |  |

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

## ROUND r6 (this commit): item 9 aged textures
TRIANGLES 1054984 (prev r5 1057384; floor tiles are thinner)
VERDICT PASS (exit 0), no gate relaxed. Colour dE per class after texturing: roof 7.2, plaster 6.8, brick_floor 7.7, door_wood 9.0 (r5, flat: 8.2, 6.4, 7.7, 9.0): the textures are multipliers around 1.0, so colour did not move.
METRIC (new, 8x8 px windows fully inside the class mask, median std of L; same class masks as the review, plaster mask loosened to V >= 0.40 so that darker mottles stay in the region):
 region        concept   flat (r5)   textured (r6)   target (+-25% of concept)
 roof tiles    3.82      1.40        3.79            2.87 - 4.78   PASS
 plaster       1.30      1.21        1.16            0.98 - 1.63   PASS (already inside before; the mottling is mostly low-frequency)
 door wood     2.88      1.64        2.95            2.16 - 3.60   PASS (14-16 windows only: the doors are small in the render)
 brick/floor   2.46      2.94        3.27            1.85 - 3.08   +6% ABOVE the bound (geometry joints and moss lumps dominate; brick/floor texture amplitude is set to 0, so the extra 0.3 is not from the texture; not understood)
 (render-to-render noise of this metric: +-0.05)
HOW (deviation from the suggested approach, reason): Forma `unwrap()` packs an atlas per part, so a wall and a small gable would get different texel sizes; instead `texture_glb.py` writes TEXCOORD_0 itself by box projection of the mesh-space positions (dominant normal axis, one texel size everywhere; tile and brick protos use their own local frame) and bakes procedural textures with numpy + PIL: plaster 512 (multi-scale mottling, vertical damp streaks, ochre/lime tint drift), roof tiles and lips 256 (per-tile tone, speckle wear, darker lower edge), wood 256 (grain along the vertical axis, rings, knots), brick and floor 256 (edge, chips; amplitude 0 here). Art bible s8: house texture 1024; this uses 5 families x <= 512^2 = 0.52 M texels (< 1024^2). Deterministic (seeded). Pipeline: `build_nha.sh` runs it before the yaw (`NHA_TEXTURE=0` gives the flat file).
Not done in this round: geometry weathering (chipped brick corners, cracked or slipped tiles, plaster spalls at the wall foot) and its count against the concept; roof tile amplitude is high enough that the lower edge reads as dirty smudges on close crops; the wall-corner close crop could not be framed (render_asset has no horizontal offset), so r6/texture_pair.png shows the porch and eave instead of the wall corner.
OPEN: 8 moss (dots), 5 tile lip highlight and rounded corners, 6 columns (profile across the column), 7 blotches into the plaster texture, geometry weathering, brick/floor variation +6%.
IMAGES cmp.png, close.png, full.png, texture_pair.png
