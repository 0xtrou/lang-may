# Review: struct_ruonglua_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 674,972 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0715, 0.38, 1.0704] | [1.07, 0.38, 1.07] ± 10% | PASS | diff % [0.1, 0.0, 0.0] |
| mesh | materials | 73 | info | PASS | bump, bun, bun2, bun_collar, bunuot, chin, cuong, da1, da2, da3, da4, day_m |
| silhouette | IoU after box alignment | 0.926 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.756 model 0.684 | ± 10% | PASS | -7.2% |
| palette | concept colour #AA998E (23%) | nearest model dE 11.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B6BE33 (20%) | nearest model dE 11.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8B9835 (16%) | nearest model dE 11.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #76773F (14%) | nearest model dE 15.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #AD7E42 (14%) | nearest model dE 9.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #6D4D42 (13%) | nearest model dE 14.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #B07840 model #B97A33 | dE <= 12, |dL| <= 10 | PASS | dE 8.5, dL +1.4, R,G,B % [4.8, 1.6, -20.2] |
| colour | wall_dark | concept #714B38 model #69401D | dE <= 12, |dL| <= 10 | PASS | dE 11.4, dL -4.3, R,G,B % [-7.0, -14.2, -47.7] |
| colour | moss_rim | concept #989D34 model #8E922F | dE <= 12, |dL| <= 10 | PASS | dE 5.1, dL -4.2, R,G,B % [-6.2, -7.4, -9.7] |
| proportion | moss_rim centre x,y / height / area | concept [0.444, 0.519, 0.483, 0.116] model [0.5, 0.524, 0.479, 0.149] | ± 0.08 of width | PASS |  |
| colour | rice | concept #96A138 model #7D9A26 | dE <= 12, |dL| <= 10 | PASS | dE 9.4, dL -3.8, R,G,B % [-16.1, -3.9, -31.8] |
| proportion | rice centre x,y / height / area | concept [0.499, 0.49, 0.338, 0.134] model [0.498, 0.49, 0.348, 0.131] | ± 0.08 of width | PASS |  |
| colour | water | concept #9E9079 model #746B5F | dE <= 12, |dL| <= 10 | INFO | dE 16.0, dL -14.7, R,G,B % [-26.3, -25.7, -21.1] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.49, 0.516, 0.292, 0.099] model [0.499, 0.524, 0.296, 0.102] | ± 0.08 of width | PASS |  |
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

## Visual checklist (lv1 v7; images ../close.png, ../full.png, ../green.png)
Triangles 674,972. Review PASS, IoU 0.926.
- FAIL  1 collar sparkles: collar top moved 3 mm above the water surface (top 0.162 vs 0.159), the white specks at the rims are still visible in close.png (they look like GTAO/edge artefacts around the collar rather than z-fighting); not solved.
- PARTIAL 2 blade joints: each piece now overlaps the next by 1.5 % so the end cap is buried; the stepped edge is reduced, but faint colour-step bands remain (12 colour parts).
- PASS  3 post 1.3x thicker (r 0.0208) with a wider lashing; colour kept as the orchestrator confirmed.
