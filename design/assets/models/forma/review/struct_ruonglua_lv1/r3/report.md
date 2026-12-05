# Review: struct_ruonglua_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 660,572 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0715, 0.38, 1.0704] | [1.07, 0.38, 1.07] ± 10% | PASS | diff % [0.1, 0.0, 0.0] |
| mesh | materials | 73 | info | PASS | bump, bun, bun2, bunuot, chin, cuong, da1, da2, da3, da4, day, fern10c |
| silhouette | IoU after box alignment | 0.925 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.756 model 0.683 | ± 10% | PASS | -7.3% |
| palette | concept colour #AA998E (23%) | nearest model dE 6.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B6BE33 (20%) | nearest model dE 16.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8B9835 (16%) | nearest model dE 10.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #76773F (14%) | nearest model dE 22.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #AD7E42 (14%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #6D4D42 (13%) | nearest model dE 15.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #B07840 model #B97C34 | dE <= 12, |dL| <= 10 | PASS | dE 8.6, dL +1.9, R,G,B % [5.1, 3.1, -18.8] |
| colour | wall_dark | concept #714B38 model #68401D | dE <= 12, |dL| <= 10 | PASS | dE 11.3, dL -4.5, R,G,B % [-7.5, -14.4, -47.7] |
| colour | moss_rim | concept #989D34 model #8E922F | dE <= 12, |dL| <= 10 | PASS | dE 5.0, dL -4.1, R,G,B % [-6.2, -7.3, -9.5] |
| proportion | moss_rim centre x,y / height / area | concept [0.444, 0.519, 0.483, 0.116] model [0.5, 0.522, 0.482, 0.15] | ± 0.08 of width | PASS |  |
| colour | rice | concept #96A138 model #7E9B27 | dE <= 12, |dL| <= 10 | PASS | dE 9.3, dL -3.6, R,G,B % [-16.0, -3.7, -29.4] |
| proportion | rice centre x,y / height / area | concept [0.499, 0.49, 0.338, 0.134] model [0.5, 0.491, 0.347, 0.132] | ± 0.08 of width | PASS |  |
| colour | water | concept #9E9079 model #776E61 | dE <= 12, |dL| <= 10 | INFO | dE 14.7, dL -13.6, R,G,B % [-24.2, -23.9, -19.8] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.49, 0.516, 0.292, 0.099] model [0.5, 0.521, 0.3, 0.108] | ± 0.08 of width | PASS |  |
| proportion | wall height / plot width | concept 0.17 model 0.17 | ± 10% | PASS | +0.0% |

## Fix list (automatic)

(none)

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (lv1 v5; orchestrator three fixes; images ../close.png --hw 0.25, ../full.png, ../green.png)

Triangles 660,572. All from fidelity: blade pieces now 3 segments x 12 parts (36 along the length), ear v3 for young rice, round stones and moss.
- PASS  1 blades 25 % narrower (half-width 0.0120 to 0.0090), outer blades bend out about 30 to 50 degrees, one or two per clump droop; smooth curve with no 2-segment kink. Root cause of the kinks: a sweep path near +z has an unstable start frame so every piece twisted slightly; blades are now swept along +x and rotated to +z.
- FAIL  1 minor: a tiny notch is still visible at some piece joints on the outer edge.
- PASS  2 ready ears: ear v3 chunky curved (grain scale 0.8, 14 stations, 4 rows), gold; no thin bead stalks.
- FAIL  3 teal stubs: clumps raised to 0.150 (water surface 0.155) so the submerged part is only 5 mm, stubs are much smaller but still visible as a faint teal tint; no flare added.
- PASS  mud pebbles vary in size and shape (0.006 to 0.022 wide), colour contrast lowered.
- PASS  review verdict PASS: IoU 0.925, rice dE 9.3, moss dE 5.0, wall 8.6/11.3.
