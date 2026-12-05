# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: texture/door_wood coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,402,052 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.8926, 1.0905, 2.6394] | [1.8926, 1.0905, 2.6394] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 38 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorpanel, doorrail, floor0, floor1, footdamp |
| silhouette | IoU after box alignment | 0.812 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 8%, bottom 7%, left 6%, right 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.568 | ± 10% | PASS | +2.6% |
| palette | concept colour #E67640 (24%) | nearest model dE 5.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 6.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 15.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 12.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 9.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 19.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D56234 | dE <= 12, |dL| <= 10 | PASS | dE 6.6, dL +2.4, dC +5.8, dh -2 deg (more saturated), R,G,B % [7.4, 0.8, 0.6] |
| texture | roof fine 8px | concept 4.15 model 3.09 (L std) | ± 25% | FAIL | -25.6% |
| texture | roof coarse 32px | concept 2.37 model 2.00 (L std) | ± 25% | PASS | -15.9% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.595, 0.24, 0.158, 0.217] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D0A34B | dE <= 12, |dL| <= 10 | PASS | dE 5.8, dL +0.8, dC -1.9, dh +6 deg (close), R,G,B % [-3.0, 3.7, 4.5] |
| texture | plaster fine 8px | concept 1.17 model 1.30 (L std) | ± 25% | PASS | +10.9% |
| texture | plaster coarse 32px | concept 8.61 model 7.27 (L std) | ± 25% | PASS | -15.5% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.412, 0.606, 0.215, 0.08] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C8693C | dE <= 12, |dL| <= 10 | PASS | dE 6.5, dL +0.4, dC +6.5, dh -0 deg (more saturated), R,G,B % [4.1, -2.6, -11.6] |
| texture | brick_floor fine 8px | concept 2.59 model 3.94 (L std) | ± 25% | FAIL | +52.5% |
| texture | brick_floor coarse 32px | concept 5.91 model 3.73 (L std) | ± 25% | FAIL | -36.9% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.506, 0.803, 0.157, 0.131] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #522219 | dE <= 12, |dL| <= 10 | PASS | dE 9.4, dL -5.8, dC +0.7, dh -16 deg (darker, hue toward red/orange), R,G,B % [-10.2, -33.2, -14.3] |
| texture | door_wood fine 8px | concept 3.06 model 2.32 (L std) | ± 25% | PASS | -24.2% |
| texture | door_wood coarse 32px | windows concept 23 model 0 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.566, 0.592, 0.194, 0.082] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: fine 8px surface variation -25.6% vs concept (too smooth).
3. brick_floor: fine 8px surface variation +52.5% vs concept (too busy).
4. brick_floor: coarse 32px surface variation -36.9% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
