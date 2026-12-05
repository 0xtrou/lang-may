# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 2,855,490 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 2,855,490 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0764, 0.642, 1.0777] | [1.08, 0.64, 1.08] ± 10% | PASS | diff % [-0.3, 0.2, -0.2] |
| mesh | materials | 54 | info | PASS | bump, bun, bun2, bunuot, chin, co, cuong, da1, da2, da3, da4, day |
| silhouette | IoU after box alignment | 0.87 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.687 | ± 10% | FAIL | -22.0% |
| palette | concept colour #857C14 (25%) | nearest model dE 15.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 10.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 12.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 16.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 10.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #C88A3B | dE <= 12, |dL| <= 10 | PASS | dE 4.8, dL -2.6, R,G,B % [-6.2, -2.7, -12.2] |
| colour | wall_dark | concept #805335 model #6B401B | dE <= 12, |dL| <= 10 | PASS | dE 9.2, dL -8.0, R,G,B % [-16.2, -22.6, -48.3] |
| colour | moss_rim | concept #A0911A model #8E8D2C | dE <= 12, |dL| <= 10 | PASS | dE 10.7, dL -2.7, R,G,B % [-10.9, -3.1, 64.6] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.469, 0.562, 0.58, 0.133] | ± 0.08 of width | FAIL |  |
| colour | rice | concept #BA9A16 model #AF9327 | dE <= 12, |dL| <= 10 | PASS | dE 8.2, dL -2.8, R,G,B % [-5.7, -4.5, 72.5] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.499, 0.511, 0.403, 0.197] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #645D51 | dE <= 12, |dL| <= 10 | INFO | dE 17.2, dL -11.5, R,G,B % [-31.5, -20.2, -10.9] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.428, 0.584, 0.385, 0.021] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -22.0% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: sits lower by 0.10 (fractions of plot width).
3. water: sits lower by 0.20, shifted left by 0.15 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (round 7: chunky ear, orchestrator list 1 to 5; images ../full.png, ../close.png --hw 0.25)

Triangles 2,855,490 (floor 500k; ears about 8.3k each x 5 to 6 per clump x 64 clumps; note: far above the floor, runtime LOD must reduce it).
- PASS  1 ear is the curve: peduncle shortened, tight arc (radius about 0.07), grains over the last 62 % of the curve; visible bare stalk is short.
- PASS  2 ear chunkier: 4 rows, grains 1.2x bigger, offset 0.0034, 18 stations; reads 3 to 4 grains across.
- FAIL  2 side branches near the base: not added.
- FAIL  3 blades: width taper exists (0.62 to 1.0 to 0.2) but no extra outward bend or twist added this round.
- PASS  4 canopy closes in the full view; small dark gaps remain only at the lowest front row.
- PASS  5 colour: rice dE 8.2 (was 13.7), dL -2.8; IoU 0.870.
- FAIL  box height/width -22 % (model 0.687 vs 0.907, includes stake and slab).
