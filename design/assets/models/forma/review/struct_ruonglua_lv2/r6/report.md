# Review: struct_ruonglua_lv2

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,438,720 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 1,438,720 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.2997, 0.43, 1.2964] | [1.21, 0.38, 1.22] ± 10% | PASS | diff % [7.4, 5.0, 6.3] |
| mesh | materials | 82 | info | PASS | bump, bun, bun2, bun_c, bun_collar, bunuot, chin, cuong, da1, da2, da3, da4 |
| silhouette | IoU after box alignment | 0.891 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.757 model 0.632 | ± 10% | FAIL | -12.4% |
| palette | concept colour #BBB925 (21%) | nearest model dE 11.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8E5C35 (20%) | nearest model dE 13.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8A9520 (20%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #93897C (16%) | nearest model dE 4.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #687026 (14%) | nearest model dE 6.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #D39D4E (9%) | nearest model dE 24.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #BA7C46 model #CA7A3D | dE <= 12, |dL| <= 10 | PASS | dE 10.2, dL +1.4, R,G,B % [8.5, -1.8, -13.3] |
| colour | wall_dark | concept #855736 model #864627 | dE <= 12, |dL| <= 10 | PASS | dE 11.0, dL -4.4, R,G,B % [0.6, -19.9, -28.1] |
| colour | moss_rim | concept #9A9E28 model #838524 | dE <= 12, |dL| <= 10 | FAIL | dE 12.2, dL -8.9, R,G,B % [-14.8, -15.3, -9.1] |
| proportion | moss_rim centre x,y / height / area | concept [0.477, 0.346, 0.557, 0.192] model [0.437, 0.375, 0.516, 0.173] | ± 0.08 of width | PASS |  |
| colour | rice | concept #8C9222 model #74821C | dE <= 12, |dL| <= 10 | PASS | dE 8.9, dL -6.8, R,G,B % [-17.3, -11.1, -15.9] |
| proportion | rice centre x,y / height / area | concept [0.476, 0.449, 0.338, 0.158] model [0.486, 0.455, 0.341, 0.152] | ± 0.08 of width | PASS |  |
| colour | water | concept #7F796C model #7A7769 | dE <= 12, |dL| <= 10 | INFO | dE 2.0, dL -1.2, R,G,B % [-4.5, -1.7, -2.3] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.528, 0.53, 0.24, 0.056] model [0.479, 0.536, 0.27, 0.067] | ± 0.08 of width | PASS |  |
| colour | bridge | concept #BC8045 model #BE7F41 | dE <= 12, |dL| <= 10 | INFO | dE 2.0, dL -0.1, R,G,B % [0.7, -0.8, -5.4] (info only: bridge region approximated in bbox fractions (concept x 0.59-0.82, y 0.55-0.68 of the image); info only until the region is calibrated) |
| proportion | bridge centre x,y / height / area | concept [0.759, 0.709, 0.138, 0.024] model [0.686, 0.665, 0.065, 0.005] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Overall height/width -12.4% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: model #838524 vs concept #9A9E28: fix hue/saturation (chroma concept 59, model 51). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (lv2 r6; images ../full.png, ../close.png, r6/cmp.png)
Triangles 1,438,720.
- PASS  1 base: raised strata geometry removed; three flush layers with soft colour steps (about +-4 L), vertical corners r 0.06; reads as one earth block (no plank seams).
- PASS  2 pebbles: 40 flattened pebbles (z scale 0.002 to 0.004) half-embedded, soil colour -0.05, lower 40 % of the face.
- PASS  3 base soil (0.80, 0.66, 0.52), the right face uses the same material (no darker soil_d): wall_dark dE 11.0 dL -4.4 PASS, wall_lit dE 10.2 PASS.
- PASS  4 ridge back-right end trimmed to the connector; dome at the end; no overshoot cap.
- PASS  5 bridge enlarged 1.2x (deck 0.324 x 0.211) and moved to (0.600, -0.30); bridge colour dE 2.0; bridge proportion class PASS (centre 0.686, 0.665 vs 0.759, 0.709).
- INFO  6 base 0.16: aspect -12.4 % (0.632 vs 0.757): not closed. Reason: the bbox width is driven by the L footprint, not the base depth, as agreed.
- FAIL  moss_rim dE 12.2 (limit 12), dL -8.9.
