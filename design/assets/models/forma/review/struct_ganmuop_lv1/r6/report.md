# Review: struct_ganmuop_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 563,174 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 563,174 | info: 100,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0857, 0.7523, 1.0865] | [1.13, 0.74, 1.07] ± 10% | PASS | diff % [-3.9, 1.2, 1.5] |
| mesh | materials | 42 | info | PASS | dat_c, dat_e, dat_m, day_m, gan_la, gan_m, hoa_kho, hoa_m, la_duoi, la_m0, la_m1, lua10a |
| silhouette | IoU after box alignment | 0.758 | >= 0.8 | FAIL |  |
| silhouette | box height / width | concept 0.852 model 0.745 | ± 10% | FAIL | -10.7% |
| palette | concept colour #C18853 (27%) | nearest model dE 10.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 17.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 18.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 22.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 16.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 15.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #CA8743 | dE <= 12, |dL| <= 10 | PASS | dE 6.2, dL -0.1, R,G,B % [3.8, -2.5, -10.7] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.466, 0.62, 0.568, 0.216] | ± 0.08 of width | FAIL |  |
| colour | leaf | concept #727D3D model #4A6518 | dE <= 12, |dL| <= 10 | FAIL | dE 14.2, dL -11.1, R,G,B % [-34.7, -19.6, -60.2] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.506, 0.427, 0.512, 0.124] | ± 0.08 of width | FAIL |  |
| colour | soil | concept #976641 model #8D552E | dE <= 12, |dL| <= 10 | PASS | dE 7.9, dL -5.7, R,G,B % [-6.1, -16.5, -29.2] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.53, 0.629, 0.528, 0.223] | ± 0.08 of width | PASS |  |
| colour | flower | concept #F7B62A model #F9B031 | dE <= 12, |dL| <= 10 | INFO | dE 5.7, dL -1.3, R,G,B % [0.9, -3.6, 16.8] (info only: small area, information only) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.554, 0.4, 0.34, 0.002] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Silhouette IoU 0.76: see silhouette.png; red = concept only (missing in model), blue = model only (extra in model).
2. Overall height/width -10.7% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
3. bamboo: shifted left by 0.09 (fractions of plot width).
4. leaf: model #4A6518 vs concept #727D3D: make it brighter (dL -11.1). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
5. leaf: sits lower by 0.08, taller by 0.12 (fractions of plot width).
6. flower: sits lower by 0.14, taller by 0.15 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (giàn mướp r6 = orchestrator r5 list; images ../full.png, ../close.png, r6/cmp.png)
Triangles ~563k. By number:
1. PASS poles thicker (r 0.030, was 0.022), tops protrude, ridge 0.56, rails reduced to ridge + 1 mid per face + 1 low on the front; rope lashings (4 wraps) at every joint; node rings kept (5 per pole). FAIL: frame is shifted -0.10 (screen-left) but still larger than the concept; no hollow-ring cut ends.
2. PARTIAL veins now thin (r 0.0007) and darker than the blade (still extruded sticks, not recessed: no vertex colours in Forma); leaf colour (0.62,0.72,0.34)/(0.50,0.60,0.27); leaves cluster toward the ridge (u^3). dE see report table.
3. PASS gourds: 0.17 long, r 0.033 (L:D 2.6), 7 shallow ribs, light green (0.50,0.63,0.29), hung from the ridge, with a stalk; FAIL: tip is a small brown nub, not a dried flower remnant.
4. PARTIAL flowers: 4 on the front, 5 petals, d about 0.06; petals still look angular at close range.
5. PASS 5 helix tendrils (41 points each).
6. PARTIAL base: slab 0.09 thick; 130 irregular edge lumps at 0.4x scale; dead-bug sprigs removed; upright 2 to 3 leaf sprouts (8); moss tufts reduced to 40 x3 and lighter; soil colour unchanged (dE 7.9). FAIL: rim still smooth between the lumps, no moss patches.
Review: FAIL IoU 0.76 (frame larger and farther right than the concept); box 0.745 vs 0.852.
