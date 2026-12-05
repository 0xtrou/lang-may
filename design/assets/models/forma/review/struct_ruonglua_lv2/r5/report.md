# Review: struct_ruonglua_lv2

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,444,376 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 1,444,376 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.2572, 0.43, 1.2964] | [1.21, 0.38, 1.22] ± 10% | PASS | diff % [3.9, 5.0, 6.3] |
| mesh | materials | 83 | info | PASS | bump, bun, bun2, bun_c, bun_collar, bunuot, chin, cuong, da1, da2, da3, da4 |
| silhouette | IoU after box alignment | 0.873 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.757 model 0.627 | ± 10% | FAIL | -13.0% |
| palette | concept colour #BBB925 (21%) | nearest model dE 11.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8E5C35 (20%) | nearest model dE 18.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8A9520 (20%) | nearest model dE 8.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #93897C (16%) | nearest model dE 4.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #687026 (14%) | nearest model dE 6.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #D39D4E (9%) | nearest model dE 16.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #BA7C46 model #BF783E | dE <= 12, |dL| <= 10 | PASS | dE 5.8, dL -0.6, R,G,B % [2.8, -3.8, -12.2] |
| colour | wall_dark | concept #855736 model #663523 | dE <= 12, |dL| <= 10 | FAIL | dE 15.2, dL -13.2, R,G,B % [-22.8, -39.0, -35.3] |
| colour | moss_rim | concept #9A9E28 model #838523 | dE <= 12, |dL| <= 10 | FAIL | dE 12.0, dL -8.9, R,G,B % [-14.8, -15.3, -10.3] |
| proportion | moss_rim centre x,y / height / area | concept [0.477, 0.346, 0.557, 0.192] model [0.426, 0.396, 0.529, 0.182] | ± 0.08 of width | PASS |  |
| colour | rice | concept #8C9222 model #75821C | dE <= 12, |dL| <= 10 | PASS | dE 8.7, dL -6.7, R,G,B % [-16.8, -10.9, -15.7] |
| proportion | rice centre x,y / height / area | concept [0.476, 0.449, 0.338, 0.158] model [0.488, 0.467, 0.342, 0.16] | ± 0.08 of width | PASS |  |
| colour | water | concept #7F796C model #757368 | dE <= 12, |dL| <= 10 | INFO | dE 3.4, dL -2.8, R,G,B % [-8.0, -5.1, -3.9] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.528, 0.53, 0.24, 0.056] model [0.48, 0.537, 0.276, 0.066] | ± 0.08 of width | PASS |  |
| colour | bridge | concept #BC8045 model #C68744 | dE <= 12, |dL| <= 10 | INFO | dE 4.8, dL +2.9, R,G,B % [5.2, 5.5, -0.8] (info only: bridge region approximated in bbox fractions (concept x 0.59-0.82, y 0.55-0.68 of the image); info only until the region is calibrated) |
| proportion | bridge centre x,y / height / area | concept [0.759, 0.709, 0.138, 0.024] model [0.677, 0.666, 0.116, 0.006] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -13.0% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. wall_dark: model #663523 vs concept #855736: make it brighter (dL -13.2). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
3. moss_rim: model #838523 vs concept #9A9E28: fix hue/saturation (chroma concept 59, model 51). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
4. bridge: shifted left by 0.08 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (lv2 r5: surface pass on the outer bank; images ../full.png, ../close.png, r5/cmp.png)
Triangles 1,444,376.
- PASS  1 ridge ends: corner domes at both ends and two connector ridges running into the main wall foot; no exposed log caps. FAIL: the strata bands overhang the right end slightly.
- PASS  2 moss: ridge colour olive-green (0.70, 0.72, 0.42) and 110 tuft positions per side with n=10 (lv1 tuft call), ridge reads green. Outer lower face is soil. moss_rim dE 12.0 (limit 12), dL -8.9.
- PASS  3 soil faces: 3 strata bands, 120 scattered pebbles (0.5x scale), 2 soil tones; colour (0.78, 0.66, 0.54) / (0.72, 0.60, 0.49). wall_lit dE 5.8 PASS. FAIL: wall_dark dE 15.2, dL -13.2 (shadowed right face reads very dark); the surface still looks smooth in the pebble gaps.
- PASS  4 depth: base 0.13 high; channel bed 0.120, water 0.152, bridge at 0.200. FAIL: box height/width -13.0 % (0.627 vs 0.757) did not improve, so the aspect gap is not the bank depth: the bbox width is driven by the L channel.
- PASS  5 bridge class added to spec (info, region approximated): colour dE 4.8 PASS. FAIL proportion: the bridge is smaller and farther left than the concept (centre 0.677,0.666 vs 0.759,0.709; height 0.116 vs 0.138).
