# Review: struct_ganmuop_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 755,230 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 755,230 | info: 100,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.1752, 0.853, 1.2315] | [1.175, 0.853, 1.232] ± 10% | PASS | diff % [0.0, 0.0, -0.0] |
| mesh | materials | 42 | info | PASS | dat_c, dat_e, dat_m, day_m, gan_la, gan_m, hoa_kho, hoa_m, la_duoi, la_m0, la_m1, lua10a |
| silhouette | IoU after box alignment | 0.828 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.852 model 0.846 | ± 10% | PASS | -0.6% |
| palette | concept colour #C18853 (27%) | nearest model dE 10.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 12.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 17.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 15.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 16.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 16.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #C98742 | dE <= 12, |dL| <= 10 | PASS | dE 6.2, dL -0.2, R,G,B % [3.5, -2.6, -11.7] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.488, 0.632, 0.623, 0.195] | ± 0.08 of width | PASS |  |
| colour | leaf | concept #727D3D model #4B6718 | dE <= 12, |dL| <= 10 | FAIL | dE 14.0, dL -10.3, R,G,B % [-33.6, -18.0, -59.2] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.49, 0.382, 0.536, 0.201] | ± 0.08 of width | FAIL |  |
| colour | soil | concept #976641 model #88522C | dE <= 12, |dL| <= 10 | PASS | dE 8.4, dL -7.3, R,G,B % [-9.9, -19.8, -31.3] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.512, 0.635, 0.557, 0.226] | ± 0.08 of width | PASS |  |
| colour | flower | concept #F7B62A model #FAB031 | dE <= 12, |dL| <= 10 | INFO | dE 5.7, dL -1.2, R,G,B % [1.0, -3.4, 16.6] (info only: small area, information only) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.511, 0.41, 0.336, 0.001] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. leaf: model #4B6718 vs concept #727D3D: make it brighter (dL -10.3). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
2. leaf: taller by 0.14 (fractions of plot width).
3. flower: sits lower by 0.15, taller by 0.15 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (giàn mướp r7 = orchestrator r6 list; images ../full.png, ../close.png, r7/cmp.png)
Triangles 755,230. Frame scaled to the measured concept extents: legs half-spread 0.28, height 0.62 (x1.25), ridge 1.00 and rails 0.96 long (x1.5 along the axis), poles at +-0.40, frame centred (DY 0), feet about 0.06 inside the slab edge; the earlier shift to the left is dropped.
- PASS silhouette IoU 0.828 (was 0.758), box height/width 0.846 vs 0.852 (-0.6 %).
- PASS leaf orientation: blade normal tilted 25 degrees up from the face normal (LEAF_UP=25; -25 tested and rendered darker with leaves turned down), leaves cluster along the ridge and upper rail.
- FAIL leaf colour dE 14.0, dL -10.3 even after re-orientation (mean pixel still dark: shaded layers inside the dense mass); leaf proportion area 0.20 vs 0.08 (too many leaves / too large a mass).
- FAIL gourd tip dried flower, flower petal outlines >= 12 segments, 2-3 moss patches on the rim: not done this round.
- PASS bamboo dE 6.2, soil dE 8.4; flower info dE 5.7.
- Spec size_m updated to the new bbox [1.175, 0.853, 1.232] (frame now defines it).
