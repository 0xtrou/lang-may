# Review: npc_suu

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 4,855,574 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [0.3792, 0.4, 0.3969] | [0.3792, 0.4, 0.3969] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 1 | info | PASS | tripo_material_01a24920-c03c-7734-b44c-4f3bd2564feb |
| silhouette | model foreground source | render sidecar mask | info | INFO | sidecar = true background from render_asset keying |
| silhouette | IoU after box alignment | 0.803 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: right 5%, left 5%, bottom 5%, top 4% | model-only: left 4%, top 3% | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 1.296 model 1.202 | ± 10% | PASS | -7.3% |
| palette | concept colour #6D3D29 (22%) | nearest model dE 4.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #352521 (21%) | nearest model dE 9.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #925637 (18%) | nearest model dE 6.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #59403A (17%) | nearest model dE 8.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #876C67 (14%) | nearest model dE 19.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C7A797 (8%) | nearest model dE 11.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | shirt_brown | concept #7D462F model #8A4B2E | dE <= 12, |dL| <= 10 | PASS | dE 6.0, dL +2.8, dC +5.2, dh +1 deg (more saturated), R,G,B % [9.9, 5.9, -1.9] |
| texture | shirt_brown fine 8px | concept 1.19 model 1.63 (L std) | ± 25% | INFO | +36.6% info only (FAIL if gated): set texture_gate true |
| texture | shirt_brown coarse 32px | concept 4.10 model 4.95 (L std) | ± 25% | INFO | +20.8% info only (PASS if gated): set texture_gate true |
| proportion | shirt_brown centre x,y / height / area | concept [0.6, 0.526, 0.4, 0.155] model [0.519, 0.576, 0.393, 0.112] | ± 0.08 of width | FAIL |  |
| colour | pants_dark | concept #352521 model #402521 | dE <= 12, |dL| <= 10 | PASS | dE 6.5, dL +1.5, dC +6.1, dh -9 deg (more saturated, hue toward red/orange), R,G,B % [21.8, -1.1, 1.2] |
| texture | pants_dark fine 8px | concept 0.74 model 0.59 (L std) | ± 25% | INFO | -15.1% info only (PASS if gated): set texture_gate true |
| texture | pants_dark coarse 32px | windows concept 80 model 0 | >= 10 | INFO | not measured (info row): too few windows inside the class mask: render a close-up of this surface |
| proportion | pants_dark centre x,y / height / area | concept [0.552, 0.792, 0.245, 0.071] model [0.583, 0.732, 0.31, 0.006] | ± 0.08 of width | PASS |  |
| colour | skin_grey | concept #6D5858 model #5F4C4C | dE <= 12, |dL| <= 10 | PASS | dE 5.2, dL -5.2, dC -0.6, dh -0 deg (darker), R,G,B % [-12.7, -13.5, -13.4] |
| texture | skin_grey fine 8px | concept 1.76 model 1.37 (L std) | ± 25% | INFO | -22.5% info only (PASS if gated): set texture_gate true |
| texture | skin_grey coarse 32px | windows concept 35 model 5 | >= 10 | INFO | not measured (info row): too few windows inside the class mask: render a close-up of this surface |
| colour | hat_straw | concept #C7A595 model #E3C0A8 | dE <= 12, |dL| <= 10 | PASS | dE 10.8, dL +9.9, dC +2.8, dh +11 deg (lighter, hue toward yellow/green), R,G,B % [14.1, 16.6, 12.3] |
| texture | hat_straw fine 8px | concept 2.86 model 1.74 (L std) | ± 25% | INFO | -39.2% info only (FAIL if gated): set texture_gate true |
| texture | hat_straw coarse 32px | windows concept 7 model 109 | >= 10 | INFO | not measured (info row): too few windows inside the class mask: render a close-up of this surface |
| proportion | hat_straw centre x,y / height / area | concept [0.564, 0.114, 0.202, 0.023] model [0.557, 0.13, 0.21, 0.08] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. shirt_brown: shifted left by 0.08 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
