# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 557,708 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0013 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.1564, 1.1691, 2.8622] | [2.1564, 1.1691, 2.8622] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 33 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorgroove, doorpanel, doorrail, floor0, floor1 |
| silhouette | IoU after box alignment | 0.805 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 8%, bottom 7%, right 6%, left 6% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.594 | ± 10% | PASS | +5.2% |
| palette | concept colour #E67640 (24%) | nearest model dE 1.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 12.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 15.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 16.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 12.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 17.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D56134 | dE <= 12, |dL| <= 10 | PASS | dE 7.2, dL +2.3, dC +6.4, dh -2 deg (more saturated), R,G,B % [7.7, -0.3, -0.1] |
| texture | roof fine 8px | concept 4.15 model 1.53 (L std) | ± 25% | FAIL | -63.1% |
| texture | roof coarse 32px | concept 2.37 model 3.61 (L std) | ± 25% | FAIL | +52.3% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.589, 0.246, 0.157, 0.218] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D3A74B | dE <= 12, |dL| <= 10 | PASS | dE 6.5, dL +1.8, dC -0.6, dh +7 deg (hue toward yellow/green), R,G,B % [-1.8, 5.6, 4.2] |
| texture | plaster fine 8px | concept 1.17 model 1.14 (L std) | ± 25% | PASS | -3.0% |
| texture | plaster coarse 32px | concept 8.61 model 9.08 (L std) | ± 25% | PASS | +5.5% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.387, 0.636, 0.196, 0.076] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #BB5E35 | dE <= 12, |dL| <= 10 | PASS | dE 6.5, dL -3.9, dC +4.9, dh -2 deg (close), R,G,B % [-2.8, -12.8, -20.5] |
| texture | brick_floor fine 8px | concept 2.59 model 4.13 (L std) | ± 25% | FAIL | +59.6% |
| texture | brick_floor coarse 32px | concept 5.91 model 4.56 (L std) | ± 25% | PASS | -22.8% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.49, 0.801, 0.161, 0.126] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #532119 | dE <= 12, |dL| <= 10 | PASS | dE 9.9, dL -5.9, dC +1.2, dh -17 deg (darker, hue toward red/orange), R,G,B % [-9.6, -34.6, -14.3] |
| texture | door_wood fine 8px | concept 3.06 model 2.52 (L std) | ± 25% | PASS | -17.8% |
| texture | door_wood coarse 16px | concept 3.15 model 2.24 (L std) | ± 25% | FAIL | -28.7% |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.56, 0.609, 0.177, 0.068] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: fine 8px surface variation -63.1% vs concept (too smooth).
3. roof: coarse 32px surface variation +52.3% vs concept (too busy).
4. brick_floor: fine 8px surface variation +59.6% vs concept (too busy).
5. door_wood: coarse 16px surface variation -28.7% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
