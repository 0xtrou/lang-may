# Review: struct_ruonglua_lv2

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,356,176 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 1,356,176 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.2572, 0.43, 1.2814] | [1.21, 0.38, 1.22] ± 10% | PASS | diff % [3.9, 5.0, 5.0] |
| mesh | materials | 80 | info | PASS | bump, bun, bun2, bun_c, bun_collar, bunuot, chin, cuong, da1, da2, da3, da4 |
| silhouette | IoU after box alignment | 0.865 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.757 model 0.630 | ± 10% | FAIL | -12.7% |
| palette | concept colour #BBB925 (21%) | nearest model dE 10.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8E5C35 (20%) | nearest model dE 15.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8A9520 (20%) | nearest model dE 9.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #93897C (16%) | nearest model dE 4.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #687026 (14%) | nearest model dE 7.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #D39D4E (9%) | nearest model dE 17.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #BA7C46 model #C1793B | dE <= 12, |dL| <= 10 | PASS | dE 7.3, dL -0.1, R,G,B % [3.7, -2.9, -16.3] |
| colour | wall_dark | concept #855736 model #794224 | dE <= 12, |dL| <= 10 | PASS | dE 9.7, dL -7.2, R,G,B % [-8.5, -24.6, -33.0] |
| colour | moss_rim | concept #9A9E28 model #838823 | dE <= 12, |dL| <= 10 | PASS | dE 10.8, dL -8.2, R,G,B % [-14.8, -13.8, -11.0] |
| proportion | moss_rim centre x,y / height / area | concept [0.477, 0.346, 0.557, 0.192] model [0.402, 0.33, 0.501, 0.139] | ± 0.08 of width | PASS |  |
| colour | rice | concept #8C9222 model #76851D | dE <= 12, |dL| <= 10 | PASS | dE 7.8, dL -5.8, R,G,B % [-15.7, -9.3, -15.3] |
| proportion | rice centre x,y / height / area | concept [0.476, 0.449, 0.338, 0.158] model [0.487, 0.457, 0.329, 0.156] | ± 0.08 of width | PASS |  |
| colour | water | concept #7F796C model #767267 | dE <= 12, |dL| <= 10 | INFO | dE 3.7, dL -3.1, R,G,B % [-7.5, -6.2, -4.0] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.528, 0.53, 0.24, 0.056] model [0.484, 0.534, 0.278, 0.063] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Overall height/width -12.7% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (lv2 r4: outer bank rebuilt with kit_dat_bac; images ../full.png, ../close.png, ../bank_el5.png, ../bank_el30.png)
Triangles 1,356,176.
- PASS  1 base: two rounded boxes (L footprint), height 0.09, vertical edges r 0.04, top edges r 0.02, soil colour of the wall; PARTIAL: no strata/pebble detail on the side faces yet (plain soil colour).
- PASS  2 ridge: 9-point half-ellipse (width 0.07, height 0.045) extruded along the front and right sides on the base top, outer side flush with the base face (bank-alone renders at el 5 and 30 show no ledge). Moss tufts on the ridge top.
- PASS  3 channel: bed at 0.080-0.102 (base top 0.09), water plane at 0.112, so the water is about 0.02 above the bed and about half-way up the ridge.
- PASS  wall_dark dE 9.7 (dL -7.2), wall_lit dE 7.3, rice dE 7.8, IoU 0.865.
- FAIL  box height / width -12.7 % (model 0.630 vs concept 0.757): the bank is lower than the concept's thick soil body and the main wall's side is partly hidden.
- FAIL  bridge colour class not added; bridge now (0.80, 0.70, 0.54).
