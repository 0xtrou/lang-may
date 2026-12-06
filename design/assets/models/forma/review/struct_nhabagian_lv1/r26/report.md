# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 543,176 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.1494, 1.202, 2.8522] | [2.1544, 1.1866, 2.853] ± 10% | PASS | diff % [-0.2, 1.3, -0.0] |
| mesh | materials | 33 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorgroove, doorpanel, doorrail, floor0, floor1 |
| silhouette | IoU after box alignment | 0.827 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 7%, bottom 7%, right 5%, left 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.628 | ± 10% | PASS | +8.6% |
| palette | concept colour #E67640 (24%) | nearest model dE 2.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 11.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 15.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 9.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 9.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 20.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D36034 | dE <= 12, |dL| <= 10 | PASS | dE 6.5, dL +1.7, dC +5.8, dh -2 deg (more saturated), R,G,B % [6.5, -1.5, -0.9] |
| texture | roof fine 8px | concept 4.15 model 2.66 (L std) | ± 25% | FAIL | -36.0% |
| texture | roof coarse 32px | concept 2.37 model 3.08 (L std) | ± 25% | FAIL | +29.9% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.572, 0.243, 0.154, 0.232] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D0A44A | dE <= 12, |dL| <= 10 | PASS | dE 6.3, dL +0.9, dC -1.5, dh +7 deg (hue toward yellow/green), R,G,B % [-3.2, 4.0, 3.3] |
| texture | plaster fine 8px | concept 1.17 model 1.08 (L std) | ± 25% | PASS | -8.1% |
| texture | plaster coarse 32px | concept 8.61 model 10.39 (L std) | ± 25% | PASS | +20.7% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.392, 0.603, 0.202, 0.079] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C26339 | dE <= 12, |dL| <= 10 | PASS | dE 6.1, dL -1.7, dC +5.7, dh -1 deg (more saturated), R,G,B % [1.0, -7.8, -15.0] |
| texture | brick_floor fine 8px | concept 2.59 model 2.79 (L std) | ± 25% | PASS | +8.0% |
| texture | brick_floor coarse 32px | concept 5.91 model 6.45 (L std) | ± 25% | PASS | +9.1% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.493, 0.807, 0.154, 0.127] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #805033 model #753321 | dE <= 12, |dL| <= 10 | FAIL | dE 14.2, dL -8.8, dC +7.0, dh -15 deg (darker, more saturated, hue toward red/orange), R,G,B % [-8.2, -36.4, -34.6] |
| texture | door_wood fine 8px | concept 3.42 model 2.18 (L std) | ± 25% | FAIL | -36.3% |
| texture | door_wood coarse 16px | concept 3.96 model 4.64 (L std) | ± 25% | PASS | +17.2% |
| proportion | door_wood centre x,y / height / area | concept [0.559, 0.786, 0.162, 0.036] model [0.544, 0.737, 0.188, 0.041] | ± 0.08 of width | PASS |  |
| colour | door_wood_oldmask | concept #5B331D model #53221A | dE <= 12, |dL| <= 10 | INFO | dE 9.8, dL -5.6, dC +1.2, dh -17 deg (darker, hue toward red/orange), R,G,B % [-8.9, -33.7, -12.7] (info only: not gated) |
| proportion | door_wood_oldmask centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.55, 0.594, 0.187, 0.072] | ± 0.08 of width | INFO | info only (PASS if gated): not gated |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: fine 8px surface variation -36.0% vs concept (too smooth).
3. roof: coarse 32px surface variation +29.9% vs concept (too busy).
4. door_wood: model #753321 vs concept #805033: model reads darker, more saturated, hue toward red/orange: fix hue/saturation (dC +7.0, dh -15 deg). Edit the sRGB value in kit_lib (Forma converts sRGB to linear once), never the viewer.
5. door_wood: fine 8px surface variation -36.3% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
