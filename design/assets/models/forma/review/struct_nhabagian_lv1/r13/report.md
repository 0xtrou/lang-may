# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: texture/door_wood coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 859,196 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.8883, 1.0905, 2.6426] | [1.8883, 1.0905, 2.6426] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 36 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorpanel, doorrail, floor0, floor1, lip0 |
| silhouette | IoU after box alignment | 0.811 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 8%, bottom 7%, left 6%, right 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.567 | ± 10% | PASS | +2.5% |
| palette | concept colour #E67640 (24%) | nearest model dE 1.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 10.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 15.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 15.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 8.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 14.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D05F34 | dE <= 12, |dL| <= 10 | PASS | dE 5.4, dL +0.9, dC +4.6, dh -3 deg (close), R,G,B % [4.8, -2.7, -1.0] |
| texture | roof fine 8px | concept 4.15 model 3.19 (L std) | ± 25% | PASS | -23.3% |
| texture | roof coarse 32px | concept 2.37 model 3.13 (L std) | ± 25% | FAIL | +32.1% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.598, 0.242, 0.157, 0.217] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D3A343 | dE <= 12, |dL| <= 10 | PASS | dE 5.5, dL +0.8, dC +2.2, dh +5 deg (close), R,G,B % [-1.7, 3.1, -7.2] |
| texture | plaster fine 8px | concept 1.17 model 0.93 (L std) | ± 25% | PASS | -21.0% |
| texture | plaster coarse 32px | concept 8.61 model 7.91 (L std) | ± 25% | PASS | -8.1% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.427, 0.607, 0.214, 0.107] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C5663A | dE <= 12, |dL| <= 10 | PASS | dE 6.1, dL -0.7, dC +6.0, dh -0 deg (more saturated), R,G,B % [2.2, -5.1, -14.2] |
| texture | brick_floor fine 8px | concept 2.59 model 3.45 (L std) | ± 25% | FAIL | +33.5% |
| texture | brick_floor coarse 32px | concept 5.91 model 2.86 (L std) | ± 25% | FAIL | -51.7% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.496, 0.796, 0.158, 0.141] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #502119 | dE <= 12, |dL| <= 10 | PASS | dE 10.1, dL -6.5, dC +0.2, dh -17 deg (darker, hue toward red/orange), R,G,B % [-12.5, -35.7, -15.3] |
| texture | door_wood fine 8px | concept 3.06 model 1.91 (L std) | ± 25% | FAIL | -37.6% |
| texture | door_wood coarse 32px | windows concept 23 model 2 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.558, 0.578, 0.198, 0.063] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: coarse 32px surface variation +32.1% vs concept (too busy).
3. brick_floor: fine 8px surface variation +33.5% vs concept (too busy).
4. brick_floor: coarse 32px surface variation -51.7% vs concept (too smooth).
5. door_wood: fine 8px surface variation -37.6% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
