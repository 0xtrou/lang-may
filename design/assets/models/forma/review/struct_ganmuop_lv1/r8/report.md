# Review: struct_ganmuop_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 574,794 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 574,794 | info: 100,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.1948, 0.853, 1.1519] | [1.195, 0.853, 1.152] ± 10% | PASS | diff % [-0.0, 0.0, -0.0] |
| mesh | materials | 32 | info | PASS | dat_c, dat_e, dat_e2, dat_m, day_m, gan_la, gan_m, hoa_kho, hoa_m, la_duoi, la_m0, la_m1 |
| silhouette | IoU after box alignment | 0.8 | >= 0.8 | FAIL |  |
| silhouette | box height / width | concept 0.852 model 0.812 | ± 10% | PASS | -4.0% |
| palette | concept colour #C18853 (27%) | nearest model dE 6.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 13.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 12.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 10.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 15.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 15.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #C48848 | dE <= 12, |dL| <= 10 | PASS | dE 2.2, dL -0.4, R,G,B % [1.0, -1.7, -3.6] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.483, 0.618, 0.596, 0.22] | ± 0.08 of width | PASS |  |
| colour | leaf | concept #727D3D model #627A28 | dE <= 12, |dL| <= 10 | PASS | dE 10.1, dL -2.5, R,G,B % [-13.5, -2.8, -33.9] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.473, 0.366, 0.485, 0.139] | ± 0.08 of width | FAIL |  |
| colour | soil | concept #976641 model #8B5934 | dE <= 12, |dL| <= 10 | PASS | dE 5.1, dL -4.9, R,G,B % [-7.7, -12.6, -19.3] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.504, 0.64, 0.536, 0.267] | ± 0.08 of width | PASS |  |
| colour | flower | concept #F7B62A model #FAB032 | dE <= 12, |dL| <= 10 | INFO | dE 5.7, dL -1.1, R,G,B % [1.1, -3.2, 18.7] (info only: small area, information only) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.511, 0.409, 0.337, 0.001] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Silhouette IoU 0.80: see silhouette.png; red = concept only (missing in model), blue = model only (extra in model).
2. leaf: taller by 0.09 (fractions of plot width).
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

## Visual checklist (giàn mướp r8 = orchestrator r7 list; images ../full.png, ../close.png, r8/cmp.png)
Triangles 574,794 (floor 500k). Note: a bug found and fixed: the pebble instance set reused the proto name `_edge` and overwrote the rim lump set (Forma keys instance sets by proto name); the lip lumps were silently missing in the first renders.
1. Leaves: count about halved (21 front, 23 back); material (0.66,0.74,0.48) lit / (0.56,0.63,0.40) shade, underside (0.62,0.70,0.44) (same family as the top, not a darker separate material); leaf dE and area: see the table (leaf proportion area still 0.14 vs 0.08).
2. Gourds: 2 pale (0.70,0.82,0.48) smooth gourds 0.26 and 0.275 long, r 0.04, 7 faint ribs, hung from the RIDGE at mid-length on the front side, with a stalk and a larger yellow dried flower remnant at the tip. PARTIAL: they reach about 45 % of the frame height only for the front pair; the right pair is partly hidden by the pole.
3. Base: edge is now a continuous rough lip of 820 overlapping small crumbs (scale 0.55-1.0 x) plus 12 half-buried pebbles; soil colour desaturated (0.80,0.70,0.58): soil dE 4.0; sprouts: 10 clumps of 3 upright leaves (0.032 tall), bright; FAIL: the lip is puffy and uniform, not noise-displaced with crumbs; sprouts are tiny and few visible.
4. Flowers: petal outline is a 16-point ellipse (smooth) on a 12-segment sweep; 4 flowers; flower proportion class still FAIL (concept flower is larger and higher).
5. Moss: 3 patches (7 tuft positions each) on the rim; only 2 are visible at this zoom.
