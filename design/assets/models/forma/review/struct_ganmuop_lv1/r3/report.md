# Review: struct_ganmuop_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-024) | 231,038 | >= 100,000 | PASS |  |
| mesh | triangles vs old ceiling | 231,038 | info: 100,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0918, 0.8325, 1.0909] | [1.05, 0.66, 1.06] ± 10% | FAIL | diff % [4.0, 17.2, 2.9] |
| mesh | materials | 20 | info | PASS | co_m, dat_c, dat_m, dat_r, dat_t, day_m, gan_la, gan_m, hoa_kho, hoa_m, la_m0, la_m1 |
| silhouette | IoU after box alignment | 0.714 | >= 0.8 | FAIL |  |
| silhouette | box height / width | concept 0.852 model 0.744 | ± 10% | FAIL | -10.8% |
| palette | concept colour #C18853 (27%) | nearest model dE 11.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 16.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 11.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 8.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 18.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 24.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #C7803E | dE <= 12, |dL| <= 10 | PASS | dE 8.1, dL -2.1, R,G,B % [2.2, -7.3, -17.0] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.471, 0.653, 0.642, 0.18] | ± 0.08 of width | FAIL |  |
| colour | leaf | concept #727D3D model #55651D | dE <= 12, |dL| <= 10 | PASS | dE 11.0, dL -10.0, R,G,B % [-25.2, -18.9, -51.5] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.525, 0.467, 0.608, 0.125] | ± 0.08 of width | FAIL |  |
| colour | soil | concept #976641 model #995B31 | dE <= 12, |dL| <= 10 | PASS | dE 8.8, dL -2.6, R,G,B % [1.7, -10.6, -24.5] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.498, 0.659, 0.613, 0.295] | ± 0.08 of width | PASS |  |
| colour | flower | concept #F7B62A model #FAB133 | dE <= 12, |dL| <= 10 | INFO | dE 5.5, dL -0.8, R,G,B % [1.2, -2.8, 21.2] (info only: small area, information only) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.57, 0.436, 0.291, 0.003] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Size [1.0918, 0.8325, 1.0909] vs expected [1.05, 0.66, 1.06] (diff % [4.0, 17.2, 2.9]).
2. Silhouette IoU 0.71: see silhouette.png; red = concept only (missing in model), blue = model only (extra in model).
3. Overall height/width -10.8% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
4. bamboo: shifted left by 0.09 (fractions of plot width).
5. leaf: sits lower by 0.12, taller by 0.21 (fractions of plot width).
6. flower: sits lower by 0.18, taller by 0.10 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (round 3; images ../full.png, cmp.png, overlay.png, silhouette.png)

Triangles: 231,038 (floor 100,000 PASS).
- PASS  bamboo dE 8.1, leaf dE 11.0, soil dE 8.8 (soil moved from FAIL to PASS: lighter, less orange); flowers dE 5.5 (info).
- PASS  structure: tall A (leg splay 20 degrees, height 0.66 above plot), 3 rails per face, ridge, node bamboo, helix lashings, tendrils, vines wrapping legs.
- PASS  gourds: two visible under the ridge (leaves cleared around them), plus two extra gourds in group `ready_overlay` for the Ready state.
- PASS  flowers 2.6x (diameter about 0.08), three open 5-petal flowers on the front face.
- PASS  base: soft rounded slab with a ring of 170 rim stones, 90 moss tufts, pebbles, grass tufts, no inner recess.
- FAIL  silhouette IoU 0.714 (< 0.80) and box height/width -10.8 %: the concept frame sits left of centre and the slab is flatter; in the model the frame is centred and the A-ends read steeper than the concept's gentle splay.
- FAIL  leaves still one-sided on the front: bunched at the lower right of the front face; the concept spreads leaves evenly through the rails.
- FAIL  rim stones read as regular beads, not a chunky mossy earth edge like the concept.
Numbered fix list for r4: 1 shift the frame left/back by about 0.06 in model space and flatten the leg splay to 25 degrees; 2 spread leaves with a Poisson-like distribution over the whole front face; 3 replace the rim beads with irregular rounded chunks of varied size and a wider moss cover; 4 deepen leaf shade (dL -10, dE 11.0 is near the limit).
