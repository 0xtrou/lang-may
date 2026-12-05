# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: texture/door_wood coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 952,684 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.8883, 1.0905, 2.6432] | [1.8883, 1.0905, 2.6432] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 36 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorpanel, doorrail, floor0, floor1, lip0 |
| silhouette | IoU after box alignment | 0.803 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 8%, bottom 8%, right 6%, left 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.568 | ± 10% | PASS | +2.5% |
| palette | concept colour #E67640 (24%) | nearest model dE 1.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 7.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 14.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 16.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 10.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 25.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #CF6034 | dE <= 12, |dL| <= 10 | PASS | dE 6.6, dL +2.4, dC +5.6, dh -2 deg (more saturated), R,G,B % [7.8, 0.8, 2.5] |
| texture | roof fine 8px | concept 4.08 model 3.28 (L std) | ± 25% | PASS | -19.5% |
| texture | roof coarse 32px | concept 2.47 model 3.54 (L std) | ± 25% | FAIL | +43.7% |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.552, 0.291, 0.208, 0.291] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D2A142 | dE <= 12, |dL| <= 10 | PASS | dE 5.2, dL +0.4, dC +2.1, dh +5 deg (close), R,G,B % [-2.1, 2.3, -8.1] |
| texture | plaster fine 8px | concept 1.17 model 0.96 (L std) | ± 25% | PASS | -18.2% |
| texture | plaster coarse 32px | concept 8.61 model 7.53 (L std) | ± 25% | PASS | -12.5% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.423, 0.599, 0.209, 0.105] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C4663A | dE <= 12, |dL| <= 10 | PASS | dE 5.8, dL -0.7, dC +5.7, dh -0 deg (more saturated), R,G,B % [2.0, -5.0, -13.5] |
| texture | brick_floor fine 8px | concept 2.59 model 3.64 (L std) | ± 25% | FAIL | +40.7% |
| texture | brick_floor coarse 32px | concept 5.91 model 3.65 (L std) | ± 25% | FAIL | -38.3% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.468, 0.791, 0.157, 0.152] | ± 0.08 of width | FAIL |  |
| colour | door_wood | concept #5B331D model #522119 | dE <= 12, |dL| <= 10 | PASS | dE 9.7, dL -5.9, dC +0.8, dh -17 deg (darker, hue toward red/orange), R,G,B % [-10.1, -33.9, -13.1] |
| texture | door_wood fine 8px | concept 3.06 model 1.77 (L std) | ± 25% | FAIL | -42.2% |
| texture | door_wood coarse 32px | windows concept 23 model 4 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.55, 0.571, 0.202, 0.062] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: coarse 32px surface variation +43.7% vs concept (too busy).
3. brick_floor: fine 8px surface variation +40.7% vs concept (too busy).
4. brick_floor: coarse 32px surface variation -38.3% vs concept (too smooth).
5. brick_floor: shifted left by 0.08 (fractions of plot width).
6. door_wood: fine 8px surface variation -42.2% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
