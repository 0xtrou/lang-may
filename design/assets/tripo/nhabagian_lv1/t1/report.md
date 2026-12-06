# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 4,997,972 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [3.1922, 1.3111, 3.3231] | [3.1923, 1.3111, 3.3231] ± 10% | PASS | diff % [-0.0, 0.0, 0.0] |
| mesh | materials | 1 | info | PASS | tripo_material_01a2490a-34bb-7a6a-9505-107fe416366e |
| silhouette | model foreground source | render sidecar mask | info | INFO | sidecar = true background from render_asset keying |
| silhouette | IoU after box alignment | 0.909 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: none | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.653 | ± 10% | FAIL | +11.1% |
| palette | concept colour #E67640 (24%) | nearest model dE 4.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 6.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 11.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 12.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 5.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 26.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C66234 model #DD7740 | dE <= 12, |dL| <= 10 | PASS | dE 8.8, dL +7.9, dC +2.0, dh +3 deg (lighter), R,G,B % [11.6, 22.0, 22.0] |
| texture | roof fine 8px | concept 4.15 model 2.90 (L std) | ± 25% | INFO | -30.3% info only (FAIL if gated): set texture_gate true |
| texture | roof coarse 32px | concept 2.37 model 2.47 (L std) | ± 25% | INFO | +4.3% info only (PASS if gated): set texture_gate true |
| proportion | roof centre x,y / height / area | concept [0.546, 0.213, 0.161, 0.239] model [0.546, 0.214, 0.161, 0.165] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #E0A74A | dE <= 12, |dL| <= 10 | PASS | dE 4.4, dL +3.3, dC +2.5, dh +2 deg (close), R,G,B % [4.3, 5.9, 3.5] |
| texture | plaster fine 8px | concept 1.17 model 0.61 (L std) | ± 25% | INFO | -48.0% info only (FAIL if gated): set texture_gate true |
| texture | plaster coarse 32px | concept 8.61 model 6.09 (L std) | ± 25% | INFO | -29.2% info only (FAIL if gated): set texture_gate true |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.423, 0.553, 0.298, 0.107] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #C96C3C | dE <= 12, |dL| <= 10 | PASS | dE 6.4, dL +1.2, dC +6.0, dh +2 deg (more saturated), R,G,B % [4.2, 0.7, -11.5] |
| texture | brick_floor fine 8px | concept 2.59 model 2.41 (L std) | ± 25% | INFO | -6.9% info only (PASS if gated): set texture_gate true |
| texture | brick_floor coarse 32px | concept 5.91 model 2.75 (L std) | ± 25% | INFO | -53.4% info only (FAIL if gated): set texture_gate true |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.546, 0.813, 0.156, 0.116] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #805033 model #723D22 | dE <= 12, |dL| <= 10 | PASS | dE 8.0, dL -6.9, dC +3.4, dh -4 deg (darker), R,G,B % [-10.5, -23.4, -33.7] |
| texture | door_wood fine 8px | concept 3.42 model 2.49 (L std) | ± 25% | INFO | -27.3% info only (FAIL if gated): set texture_gate true |
| texture | door_wood coarse 16px | windows concept 57 model 7 | >= 10 | INFO | not measured (info row): too few windows inside the class mask: render a close-up of this surface |
| proportion | door_wood centre x,y / height / area | concept [0.559, 0.786, 0.162, 0.036] model [0.527, 0.816, 0.142, 0.01] | ± 0.08 of width | PASS |  |
| colour | door_wood_oldmask | concept #5B331D model #50241A | dE <= 12, |dL| <= 10 | INFO | dE 8.4, dL -5.5, dC -1.1, dh -14 deg (darker, hue toward red/orange), R,G,B % [-11.9, -28.6, -10.4] (info only: not gated) |
| proportion | door_wood_oldmask centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.529, 0.634, 0.168, 0.07] | ± 0.08 of width | INFO | info only (FAIL if gated): not gated |

## Fix list (automatic)

1. Overall height/width +11.1% vs concept: object is too tall (check wall height, vertical parts) — or the camera is not the standard one.

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
