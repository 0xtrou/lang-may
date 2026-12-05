# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: texture/door_wood coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,007,228 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.8883, 1.0905, 2.6426] | [1.8883, 1.0905, 2.6426] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 38 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorpanel, doorrail, floor0, floor1, footdamp |
| silhouette | IoU after box alignment | 0.812 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 8%, bottom 7%, left 6%, right 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.567 | ± 10% | PASS | +2.5% |
| palette | concept colour #E67640 (24%) | nearest model dE 2.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 11.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 13.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 9.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 20.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D06034 | dE <= 12, |dL| <= 10 | PASS | dE 5.1, dL +1.3, dC +4.4, dh -2 deg (close), R,G,B % [5.1, -1.3, -0.1] |
| texture | roof fine 8px | concept 4.15 model 3.14 (L std) | ± 25% | PASS | -24.3% |
| texture | roof coarse 32px | concept 2.37 model 2.87 (L std) | ± 25% | PASS | +21.1% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.596, 0.241, 0.158, 0.215] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #CFA249 | dE <= 12, |dL| <= 10 | PASS | dE 5.5, dL +0.3, dC -1.3, dh +6 deg (close), R,G,B % [-3.5, 2.7, 1.0] |
| texture | plaster fine 8px | concept 1.17 model 1.05 (L std) | ± 25% | PASS | -10.6% |
| texture | plaster coarse 32px | concept 8.61 model 6.93 (L std) | ± 25% | PASS | -19.4% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.441, 0.611, 0.213, 0.1] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C5663A | dE <= 12, |dL| <= 10 | PASS | dE 6.1, dL -0.7, dC +6.0, dh -0 deg (more saturated), R,G,B % [2.1, -5.1, -14.3] |
| texture | brick_floor fine 8px | concept 2.59 model 3.47 (L std) | ± 25% | FAIL | +34.4% |
| texture | brick_floor coarse 32px | concept 5.91 model 2.87 (L std) | ± 25% | FAIL | -51.5% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.498, 0.797, 0.158, 0.14] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #502119 | dE <= 12, |dL| <= 10 | PASS | dE 9.9, dL -6.3, dC +0.1, dh -16 deg (darker, hue toward red/orange), R,G,B % [-12.1, -34.8, -14.7] |
| texture | door_wood fine 8px | concept 3.06 model 1.93 (L std) | ± 25% | FAIL | -36.8% |
| texture | door_wood coarse 32px | windows concept 23 model 1 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.553, 0.575, 0.201, 0.068] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. brick_floor: fine 8px surface variation +34.4% vs concept (too busy).
3. brick_floor: coarse 32px surface variation -51.5% vs concept (too smooth).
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
