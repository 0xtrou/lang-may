# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,837,286 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0013 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.1047, 1.1691, 2.7878] | [2.1047, 1.1691, 2.7878] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 33 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorgroove, doorpanel, doorrail, floor0, floor1 |
| silhouette | IoU after box alignment | 0.819 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 7%, bottom 7%, left 5%, right 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.588 | ± 10% | PASS | +4.6% |
| palette | concept colour #E67640 (24%) | nearest model dE 5.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 7.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 14.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 16.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 8.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 22.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D86435 | dE <= 12, |dL| <= 10 | PASS | dE 7.4, dL +3.2, dC +6.4, dh -2 deg (more saturated), R,G,B % [8.9, 2.5, 2.4] |
| texture | roof fine 8px | concept 4.15 model 2.62 (L std) | ± 25% | FAIL | -37.0% |
| texture | roof coarse 32px | concept 2.37 model 2.78 (L std) | ± 25% | PASS | +17.4% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.587, 0.24, 0.159, 0.227] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D5A84C | dE <= 12, |dL| <= 10 | PASS | dE 6.7, dL +2.5, dC -0.4, dh +7 deg (hue toward yellow/green), R,G,B % [-0.9, 6.7, 5.6] |
| texture | plaster fine 8px | concept 1.17 model 1.16 (L std) | ± 25% | PASS | -0.8% |
| texture | plaster coarse 32px | concept 8.61 model 7.19 (L std) | ± 25% | PASS | -16.5% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.381, 0.621, 0.207, 0.083] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #BB5E35 | dE <= 12, |dL| <= 10 | PASS | dE 6.4, dL -3.9, dC +4.9, dh -2 deg (close), R,G,B % [-2.9, -12.8, -20.5] |
| texture | brick_floor fine 8px | concept 2.59 model 3.76 (L std) | ± 25% | FAIL | +45.6% |
| texture | brick_floor coarse 32px | concept 5.91 model 4.94 (L std) | ± 25% | PASS | -16.5% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.495, 0.799, 0.159, 0.128] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #542219 | dE <= 12, |dL| <= 10 | PASS | dE 9.6, dL -5.5, dC +1.5, dh -16 deg (darker, hue toward red/orange), R,G,B % [-8.5, -33.4, -13.5] |
| texture | door_wood fine 8px | concept 3.06 model 2.35 (L std) | ± 25% | PASS | -23.1% |
| texture | door_wood coarse 16px | concept 3.15 model 2.96 (L std) | ± 25% | PASS | -6.0% |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.568, 0.601, 0.183, 0.07] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: fine 8px surface variation -37.0% vs concept (too smooth).
3. brick_floor: fine 8px surface variation +45.6% vs concept (too busy).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
