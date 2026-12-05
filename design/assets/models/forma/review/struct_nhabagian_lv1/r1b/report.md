# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 631,436 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0018 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.6067, 0.8707, 1.8966] | [1.607, 0.891, 1.897] ± 10% | PASS | diff % [-0.0, -2.0, -0.0] |
| mesh | materials | 31 | info | PASS | blot0, blot1, blot2, brick0, brick1, brick2, deck, door, doorframe, doorpanel, doorrail, floor0 |
| silhouette | IoU after box alignment | 0.861 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 5%, left 5%, bottom 4%, right 3% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.622 | ± 10% | PASS | +7.9% |
| palette | concept colour #E67640 (24%) | nearest model dE 22.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 6.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 11.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 6.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 13.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 11.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #A55634 | dE <= 12, |dL| <= 10 | FAIL | dE 12.0, dL -5.9, dC -10.4, dh -1 deg (darker, duller), R,G,B % [-14.0, -9.7, 3.4] |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.613, 0.37, 0.195, 0.053] | ± 0.08 of width | FAIL |  |
| colour | plaster | concept #D79E48 model #E7B970 | dE <= 12, |dL| <= 10 | FAIL | dE 13.2, dL +8.8, dC -9.6, dh +3 deg (lighter, duller), R,G,B % [7.8, 17.1, 55.3] |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.503, 0.333, 0.296, 0.317] | ± 0.08 of width | FAIL |  |
| colour | brick_floor | concept #C16C43 model #A36340 | dE <= 12, |dL| <= 10 | PASS | dE 11.7, dL -6.0, dC -9.8, dh +3 deg (darker, duller), R,G,B % [-15.3, -7.8, -5.0] |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.469, 0.73, 0.149, 0.044] | ± 0.08 of width | FAIL |  |
| colour | door_wood | concept #5B331D model #572E24 | dE <= 12, |dL| <= 10 | INFO | dE 7.4, dL -1.8, dC -4.0, dh -14 deg (hue toward red/orange), R,G,B % [-4.9, -9.5, 23.7] (info only: doors sit in eave shadow in the model; info until the shadow level is matched) |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.556, 0.591, 0.138, 0.078] | ± 0.08 of width | INFO | info only (PASS if gated): doors sit in eave shadow in the model; info until the shadow level is matched |

## Fix list (automatic)

1. roof: model #A55634 vs concept #C05F33: model reads darker, duller: fix hue/saturation (dC -10.4, dh -1 deg). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
2. roof: sits lower by 0.12 (fractions of plot width).
3. plaster: model #E7B970 vs concept #D79E48: model reads lighter, duller: fix hue/saturation (dC -9.6, dh +3 deg). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
4. plaster: sits higher by 0.23 (fractions of plot width).
5. brick_floor: shifted left by 0.08 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
