# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 2,860,506 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 2,860,506 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0761, 0.642, 1.0773] | [1.08, 0.64, 1.08] ± 10% | PASS | diff % [-0.4, 0.2, -0.3] |
| mesh | materials | 85 | info | PASS | bump, bun, bun2, bunuot, chin, co, cuong, da1, da2, da3, da4, day |
| silhouette | IoU after box alignment | 0.869 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.686 | ± 10% | FAIL | -22.0% |
| palette | concept colour #857C14 (25%) | nearest model dE 5.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 8.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 15.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 14.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 9.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #C98B3B | dE <= 12, |dL| <= 10 | PASS | dE 4.6, dL -2.3, R,G,B % [-5.7, -2.2, -11.4] |
| colour | wall_dark | concept #805335 model #6C411B | dE <= 12, |dL| <= 10 | PASS | dE 9.1, dL -7.7, R,G,B % [-15.3, -21.9, -48.3] |
| colour | moss_rim | concept #A0911A model #8D8C2B | dE <= 12, |dL| <= 10 | PASS | dE 11.0, dL -3.2, R,G,B % [-11.9, -3.8, 61.2] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.466, 0.554, 0.592, 0.135] | ± 0.08 of width | FAIL |  |
| colour | rice | concept #BA9A16 model #AB9226 | dE <= 12, |dL| <= 10 | PASS | dE 9.3, dL -3.7, R,G,B % [-8.0, -5.6, 68.7] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.499, 0.51, 0.404, 0.195] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #645D52 | dE <= 12, |dL| <= 10 | INFO | dE 17.1, dL -11.3, R,G,B % [-31.1, -20.0, -10.0] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.427, 0.585, 0.383, 0.022] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -22.0% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: sits lower by 0.09 (fractions of plot width).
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

## Visual checklist (round 8: flat V-fold blades with 12-step gradient applied to lv3 and lv2; images ../close.png, ../full.png, ../lv2_close.png, ../lv2_full.png)

Triangles lv3 2,860,506, lv2 1,323,248 (both incl. Tripo parts). Clump placements are now merged into one inst set per variant and colour part (clump_multi) to stay under Forma's 4096-statement limit; a stale-GLB bug in build_ruong_tripo.sh (eval error hidden, old GLB merged) is fixed: the script now stops on ERR.
- PASS  blades are thin flat V-fold ribbons with smooth gradient and clean tips in lv3 and lv2 (no tubes).
- PASS  ear v3 kept as the standard (accepted by orchestrator).
- FAIL  hut roof, posts and scarecrow still read orange next to the gold rice (colour re-measure pending).
- FAIL  cao/rộng aspect unchanged.
