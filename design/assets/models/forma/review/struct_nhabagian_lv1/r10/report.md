# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: texture/door_wood coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 865,564 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.033, 1.0668, 2.7131] | [2.033, 1.0668, 2.7131] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 36 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorpanel, doorrail, floor0, floor1, lip0 |
| silhouette | IoU after box alignment | 0.82 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 7%, bottom 7%, right 6%, left 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.585 | ± 10% | PASS | +4.3% |
| palette | concept colour #E67640 (24%) | nearest model dE 4.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 12.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 13.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 12.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 6.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 8.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #CC5F33 | dE <= 12, |dL| <= 10 | PASS | dE 5.7, dL +1.8, dC +4.9, dh -2 deg (close), R,G,B % [6.3, -0.4, 0.8] |
| texture | roof fine 8px | concept 4.08 model 3.46 (L std) | ± 25% | PASS | -15.2% |
| texture | roof coarse 32px | concept 2.47 model 5.02 (L std) | ± 25% | FAIL | +103.7% |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.538, 0.288, 0.208, 0.286] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D5A544 | dE <= 12, |dL| <= 10 | PASS | dE 5.8, dL +1.6, dC +2.5, dh +5 deg (close), R,G,B % [-0.5, 4.4, -5.3] |
| texture | plaster fine 8px | concept 1.17 model 1.04 (L std) | ± 25% | PASS | -11.7% |
| texture | plaster coarse 32px | concept 8.61 model 8.46 (L std) | ± 25% | PASS | -1.7% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.423, 0.568, 0.204, 0.1] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #CF6F3F | dE <= 12, |dL| <= 10 | PASS | dE 7.2, dL +2.6, dC +6.7, dh +1 deg (more saturated), R,G,B % [7.2, 3.2, -6.1] |
| texture | brick_floor fine 8px | concept 2.59 model 3.17 (L std) | ± 25% | PASS | +22.6% |
| texture | brick_floor coarse 32px | concept 5.91 model 4.33 (L std) | ± 25% | FAIL | -26.8% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.482, 0.785, 0.158, 0.18] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #55231A | dE <= 12, |dL| <= 10 | PASS | dE 9.3, dL -5.1, dC +1.6, dh -16 deg (darker, hue toward red/orange), R,G,B % [-7.1, -31.3, -11.2] |
| texture | door_wood fine 8px | concept 3.06 model 1.93 (L std) | ± 25% | FAIL | -36.8% |
| texture | door_wood coarse 32px | windows concept 23 model 0 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.534, 0.565, 0.194, 0.053] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: coarse 32px surface variation +103.7% vs concept (too busy).
3. brick_floor: coarse 32px surface variation -26.8% vs concept (too smooth).
4. door_wood: fine 8px surface variation -36.8% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
