# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 737,448 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.1544, 1.2866, 2.853] | [2.1544, 1.1866, 2.853] ± 10% | PASS | diff % [0.0, 8.4, 0.0] |
| mesh | materials | 34 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorgroove, doorpanel, doorrail, floor0, floor1 |
| silhouette | IoU after box alignment | 0.819 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 8%, bottom 7%, left 6%, right 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.620 | ± 10% | PASS | +7.8% |
| palette | concept colour #E67640 (24%) | nearest model dE 1.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 9.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 12.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 9.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 7.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 10.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D05F33 | dE <= 12, |dL| <= 10 | PASS | dE 5.8, dL +1.0, dC +5.1, dh -2 deg (more saturated), R,G,B % [5.1, -2.9, -2.2] |
| texture | roof fine 8px | concept 4.15 model 3.52 (L std) | ± 25% | PASS | -15.3% |
| texture | roof coarse 32px | concept 2.37 model 3.99 (L std) | ± 25% | FAIL | +68.4% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.591, 0.242, 0.156, 0.221] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D1A44A | dE <= 12, |dL| <= 10 | PASS | dE 6.0, dL +1.0, dC -1.1, dh +6 deg (hue toward yellow/green), R,G,B % [-2.8, 4.0, 2.7] |
| texture | plaster fine 8px | concept 1.17 model 1.03 (L std) | ± 25% | PASS | -12.2% |
| texture | plaster coarse 32px | concept 8.61 model 9.42 (L std) | ± 25% | PASS | +9.4% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.406, 0.607, 0.205, 0.083] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C3653B | dE <= 12, |dL| <= 10 | PASS | dE 5.3, dL -1.3, dC +5.1, dh -1 deg (more saturated), R,G,B % [1.1, -6.3, -12.9] |
| texture | brick_floor fine 8px | concept 2.59 model 2.96 (L std) | ± 25% | PASS | +14.4% |
| texture | brick_floor coarse 32px | concept 5.91 model 5.87 (L std) | ± 25% | PASS | -0.8% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.512, 0.815, 0.15, 0.114] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #805033 model #6C3925 | dE <= 12, |dL| <= 10 | PASS | dE 10.0, dL -8.8, dC +0.0, dh -9 deg (darker, hue toward red/orange), R,G,B % [-15.2, -28.6, -27.3] |
| texture | door_wood fine 8px | concept 3.42 model 4.31 (L std) | ± 25% | FAIL | +26.0% |
| texture | door_wood coarse 16px | concept 3.96 model 5.59 (L std) | ± 25% | FAIL | +41.3% |
| proportion | door_wood centre x,y / height / area | concept [0.559, 0.786, 0.162, 0.036] model [0.55, 0.718, 0.165, 0.047] | ± 0.08 of width | PASS |  |
| colour | door_wood_oldmask | concept #5B331D model #542F20 | dE <= 12, |dL| <= 10 | INFO | dE 4.7, dL -2.0, dC -3.8, dh -4 deg (close), R,G,B % [-7.9, -7.1, 7.3] (info only: not gated) |
| proportion | door_wood_oldmask centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.551, 0.61, 0.16, 0.075] | ± 0.08 of width | INFO | info only (PASS if gated): not gated |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom, left (the concept is bigger or taller there).
2. roof: coarse 32px surface variation +68.4% vs concept (too busy).
3. door_wood: fine 8px surface variation +26.0% vs concept (too busy).
4. door_wood: coarse 16px surface variation +41.3% vs concept (too busy).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
