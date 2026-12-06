# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: mesh/size m (set size_m in the spec)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 4,997,972 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m | [3.0503, 1.3111, 3.2621] | size_m not set | NOT ASSESSED | set size_m in the spec |
| mesh | materials | 1 | info | PASS | tripo_material_01a2490a-34bb-7a6a-9505-107fe416366e |
| silhouette | IoU after box alignment | 0.876 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 5%, left 5%, bottom 4% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.655 | ± 10% | FAIL | +11.2% |
| palette | concept colour #E67640 (24%) | nearest model dE 5.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 8.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 12.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 11.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 6.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 26.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #DD6D37 | dE <= 12, |dL| <= 10 | PASS | dE 8.8, dL +5.7, dC +6.5, dh +1 deg (lighter, more saturated), R,G,B % [11.5, 11.8, 4.5] |
| texture | roof fine 8px | concept 4.15 model 2.86 (L std) | ± 25% | FAIL | -31.2% |
| texture | roof coarse 32px | concept 2.37 model 3.35 (L std) | ± 25% | FAIL | +41.2% |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.564, 0.23, 0.156, 0.172] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #DBA146 | dE <= 12, |dL| <= 10 | PASS | dE 3.0, dL +1.4, dC +2.6, dh +1 deg (close), R,G,B % [2.2, 2.2, -3.3] |
| texture | plaster fine 8px | concept 1.17 model 0.55 (L std) | ± 25% | FAIL | -53.3% |
| texture | plaster coarse 32px | concept 8.61 model 4.53 (L std) | ± 25% | FAIL | -47.3% |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.366, 0.566, 0.266, 0.1] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C76636 | dE <= 12, |dL| <= 10 | PASS | dE 8.2, dL -0.5, dC +8.2, dh +0 deg (more saturated), R,G,B % [3.2, -5.4, -19.6] |
| texture | brick_floor fine 8px | concept 2.59 model 2.40 (L std) | ± 25% | PASS | -7.2% |
| texture | brick_floor coarse 32px | concept 5.91 model 5.46 (L std) | ± 25% | PASS | -7.7% |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.565, 0.811, 0.155, 0.127] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #805033 model #5D2D1C | dE <= 12, |dL| <= 10 | FAIL | dE 15.5, dL -14.4, dC -1.6, dh -11 deg (darker, hue toward red/orange), R,G,B % [-27.5, -43.8, -44.7] |
| texture | door_wood fine 8px | concept 3.42 model 1.23 (L std) | ± 25% | FAIL | -64.2% |
| texture | door_wood coarse 16px | concept 3.96 model 3.48 (L std) | ± 25% | PASS | -12.2% |
| proportion | door_wood centre x,y / height / area | concept [0.559, 0.786, 0.162, 0.036] model [0.588, 0.715, 0.191, 0.044] | ± 0.08 of width | PASS |  |
| colour | door_wood_oldmask | concept #5B331D model #4F2117 | dE <= 12, |dL| <= 10 | INFO | dE 9.2, dL -6.6, dC -0.2, dh -14 deg (darker, hue toward red/orange), R,G,B % [-13.9, -34.4, -20.5] (info only: not gated) |
| proportion | door_wood_oldmask centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.559, 0.626, 0.156, 0.097] | ± 0.08 of width | INFO | info only (PASS if gated): not gated |

## Fix list (automatic)

1. Overall height/width +11.2% vs concept: object is too tall (check wall height, vertical parts) — or the camera is not the standard one.
2. roof: fine 8px surface variation -31.2% vs concept (too smooth).
3. roof: coarse 32px surface variation +41.2% vs concept (too busy).
4. plaster: fine 8px surface variation -53.3% vs concept (too smooth).
5. plaster: coarse 32px surface variation -47.3% vs concept (too smooth).
6. door_wood: model #5D2D1C vs concept #805033: make it brighter (dL -14.4); model reads darker, hue toward red/orange. Edit the sRGB value in kit_lib (Forma converts sRGB to linear once), never the viewer.
7. door_wood: fine 8px surface variation -64.2% vs concept (too smooth).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
