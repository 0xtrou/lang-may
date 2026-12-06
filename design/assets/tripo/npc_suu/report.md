# Review: npc_suu

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

Not assessed: mesh/size m (set size_m in the spec); texture/pants_dark coarse 32px (too few windows inside the class mask: render a close-up of this surface); texture/skin_grey coarse 32px (too few windows inside the class mask: render a close-up of this surface); texture/hat_straw coarse 32px (too few windows inside the class mask: render a close-up of this surface)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 4,855,574 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m | [0.3792, 0.4, 0.3969] | size_m not set | NOT ASSESSED | set size_m in the spec |
| mesh | materials | 1 | info | PASS | tripo_material_01a24920-c03c-7734-b44c-4f3bd2564feb |
| silhouette | IoU after box alignment | 0.629 | >= 0.8 | FAIL |  |
| silhouette | mismatch by side (share of box) | concept-only: top 13%, left 4%, right 4% | model-only: left 10%, bottom 7%, right 6%, top 5% | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 1.296 model 1.138 | ± 10% | FAIL | -12.2% |
| palette | concept colour #6D3D29 (22%) | nearest model dE 10.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #352521 (21%) | nearest model dE 11.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #925637 (18%) | nearest model dE 3.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #59403A (17%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #876C67 (14%) | nearest model dE 5.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C7A797 (8%) | nearest model dE 7.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | shirt_brown | concept #7D462F model #8B4B2F | dE <= 12, |dL| <= 10 | PASS | dE 6.5, dL +3.2, dC +5.6, dh +1 deg (more saturated), R,G,B % [11.2, 6.9, -0.7] |
| texture | shirt_brown fine 8px | concept 1.19 model 1.41 (L std) | ± 25% | INFO | +18.5% info only (PASS if gated): set texture_gate true |
| texture | shirt_brown coarse 32px | concept 4.10 model 4.84 (L std) | ± 25% | INFO | +18.2% info only (PASS if gated): set texture_gate true |
| proportion | shirt_brown centre x,y / height / area | concept [0.6, 0.526, 0.4, 0.155] model [0.507, 0.6, 0.374, 0.106] | ± 0.08 of width | FAIL |  |
| colour | pants_dark | concept #352521 model #412622 | dE <= 12, |dL| <= 10 | PASS | dE 6.3, dL +1.9, dC +5.8, dh -8 deg (more saturated, hue toward red/orange), R,G,B % [22.8, 1.5, 3.9] |
| texture | pants_dark fine 8px | concept 0.74 model 0.80 (L std) | ± 25% | INFO | +5.5% info only (PASS if gated): set texture_gate true |
| texture | pants_dark coarse 32px | windows concept 80 model 0 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | pants_dark centre x,y / height / area | concept [0.552, 0.792, 0.245, 0.071] model [0.552, 0.754, 0.284, 0.006] | ± 0.08 of width | PASS |  |
| colour | skin_grey | concept #6D5858 model #675254 | dE <= 12, |dL| <= 10 | PASS | dE 2.6, dL -2.4, dC +0.1, dh -5 deg (close), R,G,B % [-5.5, -6.8, -5.2] |
| texture | skin_grey fine 8px | concept 1.76 model 1.70 (L std) | ± 25% | INFO | -3.8% info only (PASS if gated): set texture_gate true |
| texture | skin_grey coarse 32px | windows concept 35 model 4 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | skin_grey centre x,y / height / area | concept [0.501, 0.237, 0.334, 0.046] model [0.618, 0.338, 0.213, 0.012] | ± 0.08 of width | FAIL |  |
| colour | hat_straw | concept #C7A595 model #D7B6A1 | dE <= 12, |dL| <= 10 | PASS | dE 6.5, dL +5.9, dC +1.3, dh +8 deg (lighter, hue toward yellow/green), R,G,B % [8.0, 10.0, 7.4] |
| texture | hat_straw fine 8px | concept 2.86 model 1.56 (L std) | ± 25% | INFO | -45.2% info only (FAIL if gated): set texture_gate true |
| texture | hat_straw coarse 32px | windows concept 7 model 54 | >= 10 | NOT ASSESSED | too few windows inside the class mask: render a close-up of this surface |
| proportion | hat_straw centre x,y / height / area | concept [0.564, 0.114, 0.202, 0.023] model [0.591, 0.157, 0.265, 0.07] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette IoU 0.63: see silhouette.png; red = concept only (missing in model), blue = model only (extra in model).
2. Silhouette by side: model is missing shape at the top (the concept is bigger or taller there). model has extra shape at the bottom, left.
3. Overall height/width -12.2% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
4. shirt_brown: shifted left by 0.09 (fractions of plot width).
5. skin_grey: sits lower by 0.10, shifted right by 0.12, shorter by 0.12 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
