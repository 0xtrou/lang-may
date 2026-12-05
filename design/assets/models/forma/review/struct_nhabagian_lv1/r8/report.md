# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: texture/door_wood coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 869,304 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.0738, 0.8867, 2.3696] | [2.0738, 0.8867, 2.3696] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 38 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorpanel, doorrail, floor0, floor1, floor2 |
| silhouette | IoU after box alignment | 0.846 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: bottom 7%, right 6%, top 5%, left 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.631 | ± 10% | PASS | +8.9% |
| palette | concept colour #E67640 (24%) | nearest model dE 7.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 10.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 14.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 8.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 10.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 9.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #CD5F33 | dE <= 12, |dL| <= 10 | PASS | dE 6.1, dL +2.2, dC +5.3, dh -2 deg (more saturated), R,G,B % [7.1, 0.5, 1.3] |
| texture | roof fine 8px | concept 4.08 model 3.36 (L std) | ± 25% | PASS | -17.7% |
| texture | roof coarse 32px | concept 2.47 model 3.55 (L std) | ± 25% | FAIL | +43.8% |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.502, 0.272, 0.21, 0.286] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D4A344 | dE <= 12, |dL| <= 10 | PASS | dE 5.2, dL +1.0, dC +2.0, dh +5 deg (close), R,G,B % [-1.1, 3.4, -5.6] |
| texture | plaster fine 8px | concept 1.17 model 0.94 (L std) | ± 25% | PASS | -20.0% |
| texture | plaster coarse 32px | concept 8.61 model 7.40 (L std) | ± 25% | PASS | -14.1% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.387, 0.515, 0.178, 0.073] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #D37342 | dE <= 12, |dL| <= 10 | PASS | dE 8.1, dL +4.1, dC +7.0, dh +1 deg (lighter, more saturated), R,G,B % [9.6, 6.4, -1.5] |
| texture | brick_floor fine 8px | concept 2.59 model 2.97 (L std) | ± 25% | PASS | +15.0% |
| texture | brick_floor coarse 32px | concept 5.91 model 3.63 (L std) | ± 25% | FAIL | -38.7% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.519, 0.783, 0.157, 0.181] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #633621 | dE <= 12, |dL| <= 10 | PASS | dE 2.8, dL +1.9, dC +1.4, dh -3 deg (close), R,G,B % [8.1, 5.4, 13.3] |
| texture | door_wood fine 8px | concept 3.06 model 3.25 (L std) | ± 25% | PASS | +6.3% |
| texture | door_wood coarse 32px | windows concept 23 model 0 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.508, 0.524, 0.166, 0.028] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the bottom, right (the concept is bigger or taller there).
2. roof: coarse 32px surface variation +43.8% vs concept (too busy).
3. brick_floor: coarse 32px surface variation -38.7% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
