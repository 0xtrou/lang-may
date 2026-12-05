# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: texture/door_wood coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,837,522 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0013 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.1047, 1.1691, 2.7878] | [2.1047, 1.1691, 2.7878] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 33 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorgroove, doorpanel, doorrail, floor0, floor1 |
| silhouette | IoU after box alignment | 0.812 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 7%, bottom 7%, left 6%, right 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.588 | ± 10% | PASS | +4.6% |
| palette | concept colour #E67640 (24%) | nearest model dE 2.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 15.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 16.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 10.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 12.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D66335 | dE <= 12, |dL| <= 10 | PASS | dE 7.1, dL +2.7, dC +6.2, dh -2 deg (more saturated), R,G,B % [8.1, 1.1, 1.6] |
| texture | roof fine 8px | concept 4.15 model 3.07 (L std) | ± 25% | FAIL | -26.1% |
| texture | roof coarse 32px | concept 2.37 model 2.54 (L std) | ± 25% | PASS | +7.2% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.588, 0.24, 0.159, 0.229] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D5A546 | dE <= 12, |dL| <= 10 | PASS | dE 5.7, dL +1.5, dC +1.6, dh +6 deg (close), R,G,B % [-0.9, 4.5, -2.9] |
| texture | plaster fine 8px | concept 1.17 model 1.07 (L std) | ± 25% | PASS | -8.6% |
| texture | plaster coarse 32px | concept 8.61 model 7.03 (L std) | ± 25% | PASS | -18.4% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.387, 0.629, 0.209, 0.071] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #BC5E36 | dE <= 12, |dL| <= 10 | PASS | dE 6.5, dL -3.7, dC +5.2, dh -2 deg (more saturated), R,G,B % [-2.4, -12.4, -20.3] |
| texture | brick_floor fine 8px | concept 2.59 model 3.94 (L std) | ± 25% | FAIL | +52.4% |
| texture | brick_floor coarse 32px | concept 5.91 model 4.05 (L std) | ± 25% | FAIL | -31.5% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.498, 0.8, 0.158, 0.135] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #542219 | dE <= 12, |dL| <= 10 | PASS | dE 9.5, dL -5.3, dC +1.7, dh -16 deg (darker, hue toward red/orange), R,G,B % [-7.7, -32.8, -13.1] |
| texture | door_wood fine 8px | concept 3.06 model 2.43 (L std) | ± 25% | PASS | -20.5% |
| texture | door_wood coarse 32px | windows concept 23 model 0 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.567, 0.602, 0.183, 0.071] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: fine 8px surface variation -26.1% vs concept (too smooth).
3. brick_floor: fine 8px surface variation +52.4% vs concept (too busy).
4. brick_floor: coarse 32px surface variation -31.5% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
