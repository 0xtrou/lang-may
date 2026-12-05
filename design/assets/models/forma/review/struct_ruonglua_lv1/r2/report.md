# Review: struct_ruonglua_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 597,852 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0715, 0.38, 1.0704] | [1.07, 0.38, 1.07] ± 10% | PASS | diff % [0.1, 0.0, 0.0] |
| mesh | materials | 73 | info | PASS | bump, bun, bun2, bunuot, chin, cuong, da1, da2, da3, da4, day, fern10c |
| silhouette | IoU after box alignment | 0.925 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.756 model 0.683 | ± 10% | PASS | -7.3% |
| palette | concept colour #AA998E (23%) | nearest model dE 12.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B6BE33 (20%) | nearest model dE 13.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8B9835 (16%) | nearest model dE 14.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #76773F (14%) | nearest model dE 15.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #AD7E42 (14%) | nearest model dE 9.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #6D4D42 (13%) | nearest model dE 15.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #B07840 model #BA7C34 | dE <= 12, |dL| <= 10 | PASS | dE 8.8, dL +1.9, R,G,B % [5.3, 3.1, -19.0] |
| colour | wall_dark | concept #714B38 model #68401D | dE <= 12, |dL| <= 10 | PASS | dE 11.3, dL -4.5, R,G,B % [-7.7, -14.5, -47.6] |
| colour | moss_rim | concept #989D34 model #8E912F | dE <= 12, |dL| <= 10 | PASS | dE 5.3, dL -4.4, R,G,B % [-6.7, -7.8, -10.1] |
| proportion | moss_rim centre x,y / height / area | concept [0.444, 0.519, 0.483, 0.116] model [0.5, 0.524, 0.479, 0.149] | ± 0.08 of width | PASS |  |
| colour | rice | concept #96A138 model #7F9C28 | dE <= 12, |dL| <= 10 | PASS | dE 9.2, dL -3.0, R,G,B % [-15.0, -2.7, -27.8] |
| proportion | rice centre x,y / height / area | concept [0.499, 0.49, 0.338, 0.134] model [0.499, 0.493, 0.346, 0.137] | ± 0.08 of width | PASS |  |
| colour | water | concept #9E9079 model #787264 | dE <= 12, |dL| <= 10 | INFO | dE 13.5, dL -12.2, R,G,B % [-24.0, -20.8, -17.4] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.49, 0.516, 0.292, 0.099] model [0.5, 0.524, 0.3, 0.102] | ± 0.08 of width | PASS |  |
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

## Visual checklist (lv1 v4, after orchestrator close-up review; images ../close.png --hw 0.25, ../full.png, ../green.png)

Triangles 597,852. All from visible fidelity: stones (20 sides, 12-point profile), moss blades (6-point section, 4 segments), blade length segments; no tubes.
- PASS  1 leaves are thin flat ribbons with a shallow V fold (0.0008 thick, 6-point open profile), 12 colour parts x 2 length segments (24), no round section.
- PASS  2 colour is a smooth 12-step gradient (anchors interpolated, no 3 to 4 hard stripes). FAIL: steps are still faintly visible as fine bands up close.
- PASS  3 tips taper to a point (width to 0.02 hw at the end, no per-piece twist, so no hook or arrowhead).
- PASS  4 ready ears: gold (0.98, 0.86, 0.35) and ear v2 (short arc, chunky, spindle grains), no more orange.
- PASS  5 water: hard white reflection streaks removed; mud mounds 24 sides, pebbles 16 sides, no hexagon tiles (soft ovals).
- FAIL  6 clump bases still show a blue-grey stub under the water (the base colour is now olive; the stub tint comes from the water plane); no flare added.
- PASS  7 count from fidelity: 597,852; rice dE 9.2 (dL -3.0), moss 7.7, IoU 0.925, review PASS.
