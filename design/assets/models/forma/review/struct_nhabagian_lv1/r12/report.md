# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: texture/door_wood coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 940,072 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.8883, 1.0905, 2.6432] | [1.8883, 1.0905, 2.6432] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 36 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorpanel, doorrail, floor0, floor1, lip0 |
| silhouette | IoU after box alignment | 0.804 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 8%, bottom 7%, right 6%, left 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.568 | ± 10% | PASS | +2.5% |
| palette | concept colour #E67640 (24%) | nearest model dE 4.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 7.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 13.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 16.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 5.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 24.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #CC5D33 | dE <= 12, |dL| <= 10 | PASS | dE 4.3, dL -0.0, dC +3.3, dh -3 deg (close), R,G,B % [2.8, -4.4, -1.7] |
| texture | roof fine 8px | concept 4.15 model 4.10 (L std) | ± 25% | PASS | -1.4% |
| texture | roof coarse 32px | concept 2.37 model 2.96 (L std) | ± 25% | PASS | +24.7% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.592, 0.241, 0.157, 0.216] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D2A142 | dE <= 12, |dL| <= 10 | PASS | dE 5.1, dL +0.3, dC +2.1, dh +5 deg (close), R,G,B % [-2.1, 2.2, -8.3] |
| texture | plaster fine 8px | concept 1.17 model 0.96 (L std) | ± 25% | PASS | -18.0% |
| texture | plaster coarse 32px | concept 8.61 model 7.45 (L std) | ± 25% | PASS | -13.5% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.423, 0.599, 0.209, 0.105] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C5673A | dE <= 12, |dL| <= 10 | PASS | dE 5.9, dL -0.5, dC +5.9, dh -0 deg (more saturated), R,G,B % [2.4, -4.5, -13.3] |
| texture | brick_floor fine 8px | concept 2.59 model 3.44 (L std) | ± 25% | FAIL | +32.9% |
| texture | brick_floor coarse 32px | concept 5.91 model 3.41 (L std) | ± 25% | FAIL | -42.4% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.466, 0.792, 0.157, 0.152] | ± 0.08 of width | FAIL |  |
| colour | door_wood | concept #5B331D model #502119 | dE <= 12, |dL| <= 10 | PASS | dE 10.0, dL -6.4, dC +0.3, dh -17 deg (darker, hue toward red/orange), R,G,B % [-11.9, -35.4, -14.9] |
| texture | door_wood fine 8px | concept 3.06 model 1.76 (L std) | ± 25% | FAIL | -42.3% |
| texture | door_wood coarse 32px | windows concept 23 model 5 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.549, 0.572, 0.199, 0.064] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. brick_floor: fine 8px surface variation +32.9% vs concept (too busy).
3. brick_floor: coarse 32px surface variation -42.4% vs concept (too smooth).
4. brick_floor: shifted left by 0.08 (fractions of plot width).
5. door_wood: fine 8px surface variation -42.3% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
