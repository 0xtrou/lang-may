# Review: struct_ruonglua_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 504,828 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0712, 0.38, 1.0702] | [1.07, 0.38, 1.07] ± 10% | PASS | diff % [0.1, 0.0, 0.0] |
| mesh | materials | 42 | info | PASS | bump, bun, bun2, bunuot, chin, cuong, da1, da2, da3, da4, day, fern1c |
| silhouette | IoU after box alignment | 0.924 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.756 model 0.683 | ± 10% | PASS | -7.3% |
| palette | concept colour #AA998E (23%) | nearest model dE 13.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B6BE33 (20%) | nearest model dE 5.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8B9835 (16%) | nearest model dE 9.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #76773F (14%) | nearest model dE 18.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #AD7E42 (14%) | nearest model dE 10.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #6D4D42 (13%) | nearest model dE 14.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #B07840 model #BA7C33 | dE <= 12, |dL| <= 10 | PASS | dE 9.0, dL +1.8, R,G,B % [5.2, 2.8, -20.3] |
| colour | wall_dark | concept #714B38 model #68401D | dE <= 12, |dL| <= 10 | PASS | dE 11.2, dL -4.6, R,G,B % [-7.9, -14.7, -47.7] |
| colour | moss_rim | concept #989D34 model #8B8D2D | dE <= 12, |dL| <= 10 | PASS | dE 7.1, dL -5.7, R,G,B % [-8.1, -10.2, -13.4] |
| proportion | moss_rim centre x,y / height / area | concept [0.444, 0.519, 0.483, 0.116] model [0.499, 0.521, 0.479, 0.151] | ± 0.08 of width | PASS |  |
| colour | rice | concept #96A138 model #798921 | dE <= 12, |dL| <= 10 | PASS | dE 9.6, dL -9.4, R,G,B % [-19.0, -14.9, -40.7] |
| proportion | rice centre x,y / height / area | concept [0.499, 0.49, 0.338, 0.134] model [0.5, 0.491, 0.345, 0.147] | ± 0.08 of width | PASS |  |
| colour | water | concept #9E9079 model #716D61 | dE <= 12, |dL| <= 10 | INFO | dE 16.1, dL -14.3, R,G,B % [-28.4, -24.2, -19.5] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.49, 0.516, 0.292, 0.099] model [0.5, 0.526, 0.301, 0.093] | ± 0.08 of width | PASS |  |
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

## Visual checklist (rice paddy lv1 rebuilt for D-025, same layout/colours/proportions as the approved #32; images ../full.png, ../green.png, ../close.png --hw 0.25)

Triangles 504,828 (floor 500k). All added triangles are blade curvature: every blade now has an 8-point rounded cross-section and 12 bezier segments per colour part (48 along the length), and the ripe-state ears use the v2 spindle grains. No hidden or duplicate geometry.
- PASS  layout, proportions, colours unchanged: IoU 0.924, wall height 0.17, moss dE 7.1, rice dE 9.6, wall dE 9.0 / 11.2, water proportions PASS.
- PASS  blades curve smoothly, no kinks (close.png).
- FAIL  visual: the stone wall and moss rim are unchanged in faceting; remaining smoothing budget should go there if the owner wants more.
