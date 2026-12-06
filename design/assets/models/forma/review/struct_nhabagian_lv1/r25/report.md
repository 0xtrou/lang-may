# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 542,888 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.1544, 1.1866, 2.853] | [2.1544, 1.1866, 2.853] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 33 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorgroove, doorpanel, doorrail, floor0, floor1 |
| silhouette | IoU after box alignment | 0.813 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 8%, bottom 7%, right 6%, left 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.599 | ± 10% | PASS | +5.6% |
| palette | concept colour #E67640 (24%) | nearest model dE 5.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 8.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 14.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 16.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 9.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 21.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #D56234 | dE <= 12, |dL| <= 10 | PASS | dE 6.9, dL +2.3, dC +6.1, dh -2 deg (more saturated), R,G,B % [7.6, 0.2, 0.2] |
| texture | roof fine 8px | concept 4.15 model 2.13 (L std) | ± 25% | FAIL | -48.7% |
| texture | roof coarse 32px | concept 2.37 model 3.51 (L std) | ± 25% | FAIL | +47.9% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.588, 0.244, 0.157, 0.225] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D2A74C | dE <= 12, |dL| <= 10 | PASS | dE 6.8, dL +1.8, dC -1.4, dh +7 deg (hue toward yellow/green), R,G,B % [-2.1, 5.7, 6.2] |
| texture | plaster fine 8px | concept 1.17 model 1.20 (L std) | ± 25% | PASS | +2.7% |
| texture | plaster coarse 32px | concept 8.61 model 8.09 (L std) | ± 25% | PASS | -6.0% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.381, 0.62, 0.196, 0.072] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #BC5E36 | dE <= 12, |dL| <= 10 | PASS | dE 6.6, dL -3.9, dC +5.1, dh -2 deg (more saturated), R,G,B % [-2.5, -12.9, -20.4] |
| texture | brick_floor fine 8px | concept 2.59 model 2.77 (L std) | ± 25% | PASS | +7.0% |
| texture | brick_floor coarse 32px | concept 5.91 model 4.83 (L std) | ± 25% | PASS | -18.3% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.487, 0.8, 0.158, 0.132] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #805033 model #7A3420 | dE <= 12, |dL| <= 10 | FAIL | dE 14.6, dL -7.7, dC +9.5, dh -13 deg (darker, more saturated, hue toward red/orange), R,G,B % [-4.4, -34.7, -37.2] |
| texture | door_wood fine 8px | concept 3.42 model 6.16 (L std) | ± 25% | FAIL | +80.1% |
| texture | door_wood coarse 16px | concept 3.96 model 1.90 (L std) | ± 25% | FAIL | -51.9% |
| proportion | door_wood centre x,y / height / area | concept [0.559, 0.786, 0.162, 0.036] model [0.545, 0.733, 0.178, 0.054] | ± 0.08 of width | PASS |  |
| colour | door_wood_oldmask | concept #5B331D model #532119 | dE <= 12, |dL| <= 10 | INFO | dE 9.7, dL -5.7, dC +1.2, dh -16 deg (darker, hue toward red/orange), R,G,B % [-9.4, -33.9, -13.8] (info only: not gated) |
| proportion | door_wood_oldmask centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.563, 0.606, 0.177, 0.068] | ± 0.08 of width | INFO | info only (PASS if gated): not gated |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).
2. roof: fine 8px surface variation -48.7% vs concept (too smooth).
3. roof: coarse 32px surface variation +47.9% vs concept (too busy).
4. door_wood: model #7A3420 vs concept #805033: model reads darker, more saturated, hue toward red/orange: fix hue/saturation (dC +9.5, dh -13 deg). Edit the sRGB value in kit_lib (Forma converts sRGB to linear once), never the viewer.
5. door_wood: fine 8px surface variation +80.1% vs concept (too busy).
6. door_wood: coarse 16px surface variation -51.9% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
