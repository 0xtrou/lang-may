# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: texture/door_wood coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,484,976 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.0995, 1.1692, 2.7878] | [2.0995, 1.1692, 2.7878] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 33 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorpanel, doorrail, floor0, floor1, footmoss |
| silhouette | IoU after box alignment | 0.824 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: bottom 7%, top 7%, left 5%, right 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.585 | ± 10% | PASS | +4.3% |
| palette | concept colour #E67640 (24%) | nearest model dE 0.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 9.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 16.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 13.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 11.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 12.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D26034 | dE <= 12, |dL| <= 10 | PASS | dE 5.6, dL +1.5, dC +4.9, dh -2 deg (close), R,G,B % [5.7, -1.2, 0.3] |
| texture | roof fine 8px | concept 4.15 model 3.58 (L std) | ± 25% | PASS | -13.8% |
| texture | roof coarse 32px | concept 2.37 model 1.79 (L std) | ± 25% | PASS | -24.7% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.586, 0.239, 0.159, 0.23] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D2A64D | dE <= 12, |dL| <= 10 | PASS | dE 6.2, dL +1.6, dC -1.9, dh +6 deg (hue toward yellow/green), R,G,B % [-2.0, 5.2, 7.3] |
| texture | plaster fine 8px | concept 1.17 model 1.10 (L std) | ± 25% | PASS | -5.8% |
| texture | plaster coarse 32px | concept 8.61 model 7.02 (L std) | ± 25% | PASS | -18.4% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.396, 0.626, 0.208, 0.08] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C86B3E | dE <= 12, |dL| <= 10 | PASS | dE 5.2, dL +0.8, dC +5.1, dh +0 deg (more saturated), R,G,B % [3.9, -0.6, -8.0] |
| texture | brick_floor fine 8px | concept 2.59 model 3.76 (L std) | ± 25% | FAIL | +45.4% |
| texture | brick_floor coarse 32px | concept 5.91 model 3.31 (L std) | ± 25% | FAIL | -44.1% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.506, 0.806, 0.157, 0.128] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #54221A | dE <= 12, |dL| <= 10 | PASS | dE 9.4, dL -5.4, dC +1.4, dh -16 deg (darker, hue toward red/orange), R,G,B % [-8.3, -32.5, -12.9] |
| texture | door_wood fine 8px | concept 3.06 model 1.88 (L std) | ± 25% | FAIL | -38.7% |
| texture | door_wood coarse 32px | windows concept 23 model 2 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.564, 0.6, 0.187, 0.074] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. brick_floor: fine 8px surface variation +45.4% vs concept (too busy).
3. brick_floor: coarse 32px surface variation -44.1% vs concept (too smooth).
4. door_wood: fine 8px surface variation -38.7% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
