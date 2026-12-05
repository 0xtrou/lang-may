# Review: struct_ruonglua_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 674,972 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0715, 0.38, 1.0704] | [1.07, 0.38, 1.07] ± 10% | PASS | diff % [0.1, 0.0, 0.0] |
| mesh | materials | 73 | info | PASS | bump, bun, bun2, bun_collar, bunuot, chin, cuong, da1, da2, da3, da4, day_m |
| silhouette | IoU after box alignment | 0.925 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.756 model 0.682 | ± 10% | PASS | -7.3% |
| palette | concept colour #AA998E (23%) | nearest model dE 10.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B6BE33 (20%) | nearest model dE 13.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8B9835 (16%) | nearest model dE 14.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #76773F (14%) | nearest model dE 14.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #AD7E42 (14%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #6D4D42 (13%) | nearest model dE 13.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #B07840 model #B87A33 | dE <= 12, |dL| <= 10 | PASS | dE 8.3, dL +1.3, R,G,B % [4.5, 1.5, -20.1] |
| colour | wall_dark | concept #714B38 model #68401D | dE <= 12, |dL| <= 10 | PASS | dE 11.3, dL -4.5, R,G,B % [-7.7, -14.6, -47.8] |
| colour | moss_rim | concept #989D34 model #8E922F | dE <= 12, |dL| <= 10 | PASS | dE 5.1, dL -4.1, R,G,B % [-6.1, -7.4, -9.5] |
| proportion | moss_rim centre x,y / height / area | concept [0.444, 0.519, 0.483, 0.116] model [0.5, 0.52, 0.482, 0.15] | ± 0.08 of width | PASS |  |
| colour | rice | concept #96A138 model #7D9A27 | dE <= 12, |dL| <= 10 | PASS | dE 9.2, dL -3.9, R,G,B % [-16.2, -4.1, -30.6] |
| proportion | rice centre x,y / height / area | concept [0.499, 0.49, 0.338, 0.134] model [0.498, 0.49, 0.348, 0.132] | ± 0.08 of width | PASS |  |
| colour | water | concept #9E9079 model #746B5F | dE <= 12, |dL| <= 10 | INFO | dE 16.1, dL -14.8, R,G,B % [-26.6, -25.8, -21.2] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.49, 0.516, 0.292, 0.099] model [0.499, 0.523, 0.296, 0.104] | ± 0.08 of width | PASS |  |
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

## Visual checklist (lv1 v6; images ../close.png, ../full.png, ../green.png)
Triangles ~675k. Review verdict PASS.
- PASS  1 mud collar per clump (instanced disc, top 1 mm above... see note): the blue-grey sleeve is gone, a brown collar shows at each base. FAIL: a few white sparkle pixels at the collar rim (z-fight with the water plane).
- PASS  2 ready ears arc over and hang (all ears azimuth set so the arc shows in profile, droop from the neck); no upright cobs in close.png.
- FAIL  3 blade joint notches: not fixed this round (3 sweep pieces per colour part still joined; needs welded vertices or one sweep per blade).
- FAIL  4 corner post: now a bamboo kit part with node rings and a rope lashing, colour set to (0.79, 0.64, 0.37), but it still renders orange-brown in full.png; dE vs the concept post not measured.
