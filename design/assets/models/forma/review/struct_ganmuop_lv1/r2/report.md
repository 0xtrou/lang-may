# Review: struct_ganmuop_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-024) | 201,508 | >= 100,000 | PASS |  |
| mesh | triangles vs old ceiling | 201,508 | info: 100,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0514, 0.7549, 1.0572] | [1.05, 0.66, 1.06] ± 10% | PASS | diff % [0.1, 9.5, -0.3] |
| mesh | materials | 19 | info | PASS | co_m, dat_c, dat_m, dat_t, day_m, gan_la, gan_m, hoa_kho, hoa_m, la_m0, la_m1, nhuy_m |
| silhouette | IoU after box alignment | 0.728 | >= 0.8 | FAIL |  |
| silhouette | box height / width | concept 0.852 model 0.734 | ± 10% | FAIL | -11.8% |
| palette | concept colour #C18853 (27%) | nearest model dE 15.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 18.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 11.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 20.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 29.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #C0792F | dE <= 12, |dL| <= 10 | PASS | dE 11.8, dL -4.6, R,G,B % [-1.2, -12.2, -37.7] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.468, 0.476, 0.548, 0.043] | ± 0.08 of width | FAIL |  |
| colour | leaf | concept #727D3D model #5D6E20 | dE <= 12, |dL| <= 10 | PASS | dE 9.6, dL -6.7, R,G,B % [-18.0, -12.3, -47.0] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.525, 0.455, 0.664, 0.174] | ± 0.08 of width | FAIL |  |
| colour | soil | concept #976641 model #9B552E | dE <= 12, |dL| <= 10 | FAIL | dE 12.4, dL -3.9, R,G,B % [2.8, -16.8, -28.1] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.507, 0.695, 0.522, 0.287] | ± 0.08 of width | PASS |  |
| colour | flower | concept #F7B62A model #FAB132 | dE <= 12, |dL| <= 10 | INFO | dE 5.6, dL -1.0, R,G,B % [1.1, -3.0, 19.7] (info only: small area, information only) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.564, 0.47, 0.267, 0.002] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Silhouette IoU 0.73: see silhouette.png; red = concept only (missing in model), blue = model only (extra in model).
2. Overall height/width -11.8% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
3. bamboo: sits higher by 0.12, shifted left by 0.09 (fractions of plot width).
4. leaf: sits lower by 0.11, taller by 0.27 (fractions of plot width).
5. soil: model #9B552E vs concept #976641: fix hue/saturation (chroma concept 33, model 43). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
6. flower: sits lower by 0.21 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (round 2, D-024: real 3D shape, floor 100k; images ../full.png, cmp.png, overlay.png, silhouette.png)

Triangles: 201,508 (source floor 100,000 PASS).
- PASS  orientation: frame rotated 90 degrees, A-ends now at front-left and back-right, ridge from front-left to back-right (item 0).
- FAIL  proportions: model frame steeper and narrower than before (legs 22 degrees, ridge 0.76, height 0.55), closer to the concept but IoU 0.73, box height/width -11.8 %; the concept slab is thicker with a mossy chunky edge and the frame sits a little left of centre.
- PASS  bamboo: revolve poles with node bulges every about 0.12 W, flat cut ends, rope lashings as real helix wraps (two crossing turns plus a knot) at leg crossings and rail joints; bamboo dE 11.8 (PASS, G low -12 %).
- PASS  leaves: curved domed 5-lobe shells with thickness, 7 raised veins, curved petiole, two tones, 42 leaves (15 front, 27 back); colour dE 9.6.
- FAIL  leaves layout: still reads as large flat clumps on the back face; the front face has only 15 leaves but they hide the second gourd; the concept has smaller leaves scattered through the rails.
- PASS  gourds: two ribbed gourds (24 sides, 10 raised ribs, dried yellow blossom tip) hang under the ridge; FAIL: only one is clearly visible from the camera.
- PASS  flowers: three open 5-petal curved yellow flowers (dE 5.6, info); FAIL: still small compared with the concept.
- PASS  tendrils: six helix tubes (2.6 turns, tapered), vines wrap the legs as helices.
- PASS  base: single rounded slab (inner recess removed), 260 pebbles, 90 moss tufts, 8 grass tufts; FAIL soil colour dE 12.4 (too red/orange, G -17 %) and the slab edge has no chunky mossy rim like the concept.

Numbered fix list for r3: 1 reduce leaf size to 0.055-0.085 and scatter through the rails, keep both gourds free; 2 flowers x1.5; 3 soil sRGB less orange (raise G/B about 15 %); 4 thicker slab edge with mossy chunk (ridges, noise bevel); 5 shift frame centre -0.04 in x and widen the leg splay slightly to 25 degrees; 6 add ready_overlay gourds in its own group.
