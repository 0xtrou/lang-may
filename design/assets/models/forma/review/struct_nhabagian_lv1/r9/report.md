# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: texture/door_wood coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 860,240 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.9392, 1.0669, 2.6771] | [1.9392, 1.0669, 2.6771] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 38 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorpanel, doorrail, floor0, floor1, floor2 |
| silhouette | IoU after box alignment | 0.808 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 8%, bottom 8%, right 6%, left 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.578 | ± 10% | PASS | +3.6% |
| palette | concept colour #E67640 (24%) | nearest model dE 2.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 11.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 14.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 14.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 9.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 25.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #CC5F33 | dE <= 12, |dL| <= 10 | PASS | dE 5.8, dL +1.9, dC +5.0, dh -2 deg (more saturated), R,G,B % [6.5, -0.2, 1.0] |
| texture | roof fine 8px | concept 4.08 model 3.36 (L std) | ± 25% | PASS | -17.5% |
| texture | roof coarse 32px | concept 2.47 model 4.89 (L std) | ± 25% | FAIL | +98.4% |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.547, 0.29, 0.208, 0.291] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D5A444 | dE <= 12, |dL| <= 10 | PASS | dE 5.8, dL +1.5, dC +2.5, dh +5 deg (close), R,G,B % [-0.6, 4.3, -5.5] |
| texture | plaster fine 8px | concept 1.17 model 0.96 (L std) | ± 25% | PASS | -18.1% |
| texture | plaster coarse 32px | concept 8.61 model 7.15 (L std) | ± 25% | PASS | -16.9% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.429, 0.583, 0.209, 0.105] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C7693C | dE <= 12, |dL| <= 10 | PASS | dE 5.5, dL +0.2, dC +5.5, dh +0 deg (more saturated), R,G,B % [3.1, -2.4, -10.8] |
| texture | brick_floor fine 8px | concept 2.59 model 3.83 (L std) | ± 25% | FAIL | +48.0% |
| texture | brick_floor coarse 32px | concept 5.91 model 3.46 (L std) | ± 25% | FAIL | -41.5% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.466, 0.788, 0.158, 0.148] | ± 0.08 of width | FAIL |  |
| colour | door_wood | concept #5B331D model #55231A | dE <= 12, |dL| <= 10 | PASS | dE 9.4, dL -5.1, dC +1.7, dh -16 deg (darker, hue toward red/orange), R,G,B % [-7.0, -31.7, -11.5] |
| texture | door_wood fine 8px | concept 3.06 model 1.90 (L std) | ± 25% | FAIL | -38.0% |
| texture | door_wood coarse 32px | windows concept 23 model 0 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.546, 0.573, 0.195, 0.055] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: coarse 32px surface variation +98.4% vs concept (too busy).
3. brick_floor: fine 8px surface variation +48.0% vs concept (too busy).
4. brick_floor: coarse 32px surface variation -41.5% vs concept (too smooth).
5. brick_floor: shifted left by 0.08 (fractions of plot width).
6. door_wood: fine 8px surface variation -38.0% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
