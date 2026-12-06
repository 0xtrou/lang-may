# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 543,176 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.1494, 1.202, 2.8522] | [2.1544, 1.1866, 2.853] ± 10% | PASS | diff % [-0.2, 1.3, -0.0] |
| mesh | materials | 33 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorgroove, doorpanel, doorrail, floor0, floor1 |
| silhouette | IoU after box alignment | 0.828 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 7%, bottom 7%, right 5%, left 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.628 | ± 10% | PASS | +8.6% |
| palette | concept colour #E67640 (24%) | nearest model dE 4.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 8.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 12.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 12.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 9.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 19.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D36034 | dE <= 12, |dL| <= 10 | PASS | dE 6.5, dL +1.7, dC +5.8, dh -2 deg (more saturated), R,G,B % [6.5, -1.6, -0.9] |
| texture | roof fine 8px | concept 4.15 model 2.66 (L std) | ± 25% | FAIL | -36.0% |
| texture | roof coarse 32px | concept 2.37 model 3.08 (L std) | ± 25% | FAIL | +29.9% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.572, 0.243, 0.154, 0.232] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D0A44A | dE <= 12, |dL| <= 10 | PASS | dE 6.2, dL +0.8, dC -1.4, dh +7 deg (hue toward yellow/green), R,G,B % [-3.2, 3.9, 2.9] |
| texture | plaster fine 8px | concept 1.17 model 1.07 (L std) | ± 25% | PASS | -8.6% |
| texture | plaster coarse 32px | concept 8.61 model 10.33 (L std) | ± 25% | PASS | +20.0% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.39, 0.6, 0.205, 0.08] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C4653A | dE <= 12, |dL| <= 10 | PASS | dE 6.1, dL -1.1, dC +5.9, dh -1 deg (more saturated), R,G,B % [1.9, -6.3, -13.6] |
| texture | brick_floor fine 8px | concept 2.59 model 2.79 (L std) | ± 25% | PASS | +7.9% |
| texture | brick_floor coarse 32px | concept 5.91 model 5.86 (L std) | ± 25% | PASS | -1.0% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.498, 0.809, 0.154, 0.123] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #805033 model #723A24 | dE <= 12, |dL| <= 10 | PASS | dE 9.7, dL -7.7, dC +3.0, dh -9 deg (darker, hue toward red/orange), R,G,B % [-10.6, -27.6, -29.2] |
| texture | door_wood fine 8px | concept 3.42 model 3.36 (L std) | ± 25% | PASS | -1.9% |
| texture | door_wood coarse 16px | concept 3.96 model 6.90 (L std) | ± 25% | FAIL | +74.4% |
| proportion | door_wood centre x,y / height / area | concept [0.559, 0.786, 0.162, 0.036] model [0.543, 0.731, 0.185, 0.045] | ± 0.08 of width | PASS |  |
| colour | door_wood_oldmask | concept #5B331D model #4F2A1D | dE <= 12, |dL| <= 10 | INFO | dE 6.8, dL -4.2, dC -4.1, dh -8 deg (darker, hue toward red/orange), R,G,B % [-13.0, -17.3, -0.9] (info only: not gated) |
| proportion | door_wood_oldmask centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.543, 0.597, 0.177, 0.093] | ± 0.08 of width | INFO | info only (PASS if gated): not gated |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: fine 8px surface variation -36.0% vs concept (too smooth).
3. roof: coarse 32px surface variation +29.9% vs concept (too busy).
4. door_wood: coarse 16px surface variation +74.4% vs concept (too busy).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
