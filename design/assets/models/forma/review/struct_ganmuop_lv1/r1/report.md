# Review: struct_ganmuop_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles | 19,864 | <= 100,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0417, 0.7689, 1.0507] | [1.04, 0.75, 1.05] ± 10% | PASS | diff % [0.2, 1.9, 0.1] |
| mesh | materials | 19 | info | PASS | co_m, dat_c, dat_m, dat_t, day_m, gan_m, hoa_kho, hoa_m, la_m0, la_m1, nhuy_m, qua_m |
| silhouette | IoU after box alignment | 0.672 | >= 0.8 | FAIL |  |
| silhouette | box height / width | concept 0.852 model 0.769 | ± 10% | PASS | -8.3% |
| palette | concept colour #C18853 (27%) | nearest model dE 26.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 21.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 21.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 21.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 24.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 17.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #E38F30 | dE <= 12, |dL| <= 10 | FAIL | dE 21.7, dL +4.7, R,G,B % [16.9, 3.2, -36.0] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.514, 0.417, 0.625, 0.071] | ± 0.08 of width | FAIL |  |
| colour | leaf | concept #727D3D model #52711D | dE <= 12, |dL| <= 10 | FAIL | dE 13.9, dL -6.5, R,G,B % [-27.6, -9.9, -52.3] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.434, 0.49, 0.602, 0.165] | ± 0.08 of width | FAIL |  |
| colour | soil | concept #976641 model #893D22 | dE <= 12, |dL| <= 10 | FAIL | dE 19.5, dL -11.8, R,G,B % [-8.7, -39.7, -47.7] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.485, 0.783, 0.334, 0.21] | ± 0.08 of width | FAIL |  |
| colour | flower | concept #F7B62A model #FAB234 | dE <= 12, |dL| <= 10 | INFO | dE 5.4, dL -0.6, R,G,B % [1.4, -2.4, 23.4] (info only: small area, information only) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.251, 0.48, 0.065, 0.0] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Silhouette IoU 0.67: see silhouette.png; red = concept only (missing in model), blue = model only (extra in model).
2. bamboo: model #E38F30 vs concept #C28A4B: fix hue/saturation (chroma concept 44, model 65). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
3. bamboo: sits higher by 0.18 (fractions of plot width).
4. leaf: model #52711D vs concept #727D3D: fix hue/saturation (chroma concept 37, model 48). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
5. leaf: sits lower by 0.15, taller by 0.21 (fractions of plot width).
6. soil: model #893D22 vs concept #976641: make it brighter (dL -11.8). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
7. soil: sits lower by 0.12, shorter by 0.23 (fractions of plot width).
8. flower: sits lower by 0.22, shifted left by 0.31, shorter by 0.12 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (round 1; images ../full.png, cmp.png, overlay.png, silhouette.png)

- PASS  structure: A-frame with two crossed end poles, three bars per slope with lashings, ridge bar, two gourds hanging under the middle bar (readable at 45 degrees).
- FAIL  silhouette: IoU 0.67; concept frame is more upright and the front end A-frame is taller; the plot slab is flatter and wider than the frame footprint.
- FAIL  bamboo colour: dE 21.7, too saturated orange (chroma 65 vs 44): lower saturation of BAM and node rings, add shade variation.
- FAIL  leaves: flat, hard-edged cut-outs with uniform colour; concept leaves are larger, cupped, with visible veins and yellow-green mottling; dE 13.9 (too dark and too saturated).
- FAIL  soil: too red and dark (dE 19.5, dL -11.8): desaturate, lighten, add rim stones and moss like the concept.
- FAIL  flowers: three yellow cone blobs, not readable as 5-petal flowers.
- INFO  ready_overlay (extra gourds) not built yet.

Numbered fix list: 1 bamboo sRGB (0.88,0.70,0.38) -> about (0.80,0.66,0.42) with a darker node tone; 2 leaves: cupped 5-lobe blade with 2 tones per leaf, size 0.12-0.16; 3 soil sRGB -> about (0.62,0.45,0.32) and lighter; 4 flowers: open 5 rounded petals facing outward, size x2; 5 raise end A-frames, shrink plot footprint to 0.9 W; 6 add ready_overlay gourds in group.
Triangles: 19,864 (<= 100,000).
