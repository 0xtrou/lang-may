# Review: struct_ganmuop_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 580,388 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 580,388 | info: 100,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.129, 0.7354, 1.0679] | [1.13, 0.74, 1.07] ± 10% | PASS | diff % [-0.1, -0.5, -0.2] |
| mesh | materials | 19 | info | PASS | co_m, dat_c, dat_m, day_m, gan_la, gan_m, hoa_kho, hoa_m, la_duoi, la_m0, la_m1, nhuy_m |
| silhouette | IoU after box alignment | 0.785 | >= 0.8 | FAIL |  |
| silhouette | box height / width | concept 0.852 model 0.759 | ± 10% | PASS | -9.3% |
| palette | concept colour #C18853 (27%) | nearest model dE 8.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 7.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 11.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 10.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 20.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 17.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #CB8844 | dE <= 12, |dL| <= 10 | PASS | dE 6.1, dL +0.4, R,G,B % [4.4, -1.5, -9.2] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.464, 0.63, 0.621, 0.218] | ± 0.08 of width | FAIL |  |
| colour | leaf | concept #727D3D model #5A691C | dE <= 12, |dL| <= 10 | PASS | dE 10.6, dL -8.5, R,G,B % [-21.0, -16.0, -53.5] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.484, 0.428, 0.549, 0.161] | ± 0.08 of width | FAIL |  |
| colour | soil | concept #976641 model #89542D | dE <= 12, |dL| <= 10 | PASS | dE 7.9, dL -6.6, R,G,B % [-8.8, -17.9, -30.7] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.535, 0.599, 0.59, 0.192] | ± 0.08 of width | PASS |  |
| colour | flower | concept #F7B62A model #F9B031 | dE <= 12, |dL| <= 10 | INFO | dE 5.8, dL -1.2, R,G,B % [1.0, -3.6, 16.8] (info only: small area, information only) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.497, 0.344, 0.275, 0.001] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Silhouette IoU 0.78: see silhouette.png; red = concept only (missing in model), blue = model only (extra in model).
2. bamboo: shifted left by 0.09 (fractions of plot width).
3. leaf: sits lower by 0.08, taller by 0.16 (fractions of plot width).
4. flower: sits lower by 0.09, taller by 0.09 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (giàn mướp r5 = orchestrator r4 list; images ../full.png, ../close.png --hw 0.25, r5/cmp.png)
Triangles 580,388 (floor 500k). Items by number:
1. A-frame depth: leg half-spread 0.31, height 0.54, legs 1.2x longer so the tops cross and protrude; PARTIAL: the model's frame is still far larger than the concept (spans the whole plot), the concept frame is lower and sits left of centre.
2. Leaf mass: leaves 24+30 attached to vines; FAIL: leaves still cluster on the front face rather than a mound on the ridge; a few still float above the ridge top-left.
3. Leaf colour: palette darkened (0.66, 0.72, 0.40) / (0.54, 0.60, 0.32); dE 10.6 (not 8), keeps the pointed lobes with veins.
4. Gourds: longer and slender (0.20 x r 0.026, L:D about 4), hung lower under the upper rail; still visible but one overlaps a flower.
5. Flowers: x1.45 (d about 0.075), 3 on the front face; still small against the concept (0.07 W).
6. Border: the ring of rim chunks REMOVED; slab with straight sides is replaced by a rounded-top slab with 40 small moss tufts; the slab is still too thin and smooth (the concept has a thick earth block with an uneven edge).
7. Grass: 12 sprouts but still dark spiky. Not changed this round.
Review: FAIL IoU 0.785 (just below 0.80); PASS box 0.759, bamboo dE 6.1, leaf 10.6, soil 7.9.
