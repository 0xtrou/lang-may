# Review: struct_ganmuop_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 631,197 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 631,197 | info: 100,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.1368, 0.8654, 1.1336] | [1.14, 0.84, 1.13] ± 10% | PASS | diff % [-0.3, 2.5, 0.3] |
| mesh | materials | 22 | info | PASS | co_m, dat_c, dat_m, dat_r0, dat_r1, dat_r2, day_m, gan_la, gan_m, hoa_kho, hoa_m, la_duoi |
| silhouette | IoU after box alignment | 0.78 | >= 0.8 | FAIL |  |
| silhouette | box height / width | concept 0.852 model 0.773 | ± 10% | PASS | -7.9% |
| palette | concept colour #C18853 (27%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 12.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 11.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 10.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 18.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 20.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #C88542 | dE <= 12, |dL| <= 10 | PASS | dE 6.3, dL -0.7, R,G,B % [3.0, -3.9, -12.1] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.489, 0.652, 0.63, 0.192] | ± 0.08 of width | PASS |  |
| colour | leaf | concept #727D3D model #5A6A1B | dE <= 12, |dL| <= 10 | PASS | dE 11.0, dL -8.0, R,G,B % [-21.1, -15.0, -54.7] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.475, 0.448, 0.638, 0.173] | ± 0.08 of width | FAIL |  |
| colour | soil | concept #976641 model #8A532C | dE <= 12, |dL| <= 10 | PASS | dE 8.0, dL -6.6, R,G,B % [-8.5, -18.1, -31.0] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.513, 0.647, 0.607, 0.207] | ± 0.08 of width | PASS |  |
| colour | flower | concept #F7B62A model #F9B031 | dE <= 12, |dL| <= 10 | INFO | dE 5.8, dL -1.3, R,G,B % [1.0, -3.6, 16.1] (info only: small area, information only) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.498, 0.429, 0.24, 0.001] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Silhouette IoU 0.78: see silhouette.png; red = concept only (missing in model), blue = model only (extra in model).
2. leaf: sits lower by 0.11, taller by 0.24 (fractions of plot width).
3. flower: sits lower by 0.17 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (round 4 = orchestrator "r3" list, D-025 floor 500k; images ../full.png with margins, cmp.png, overlay.png, silhouette.png)

Triangles: 631,197 (floor 500,000 PASS). Spent on: 32-sided bamboo with smooth node bulges (5 to 8 nodes per pole), 3-strand twisted rope lashings, 64-sided gourds with 10 ribs, leaves with 140-point wavy outlines, 48-segment dome shell, underside skin and 15 veins each, helix tendrils, 190 irregular rim chunks, 90 flat clods, 110 moss tufts. No inner or duplicate geometry.
- PASS  1 framing: whole object with margin in full.png (hw 0.80).
- PASS  2 ridge angle: measured 16.2 degrees rise on screen with a calibration scene (concept about 15); model ROT 73.3.
- PASS  3 leaves: rounded wavy 5-lobe blades, domed, mixed orientations (-45..+40 degrees away from the face), drooping petioles, lighter underside skin, yellow-green veins; colour dE 11.0 (limit 12, dL -8). FAIL: leaf mass still thinner than the concept along the ridge, only about 1.5 layers.
- PASS  4 gourds: two ribbed gourds hang in the open under the upper rail, bottoms at about 44 % of ridge height, length 0.15; two extra in `ready_overlay`.
- PASS  5 vines hug legs and rails; no free-standing strands; five helix tendrils.
- PASS  6 flowers: broad rounded petals, orange centre, d 0.058. FAIL: still small against the concept.
- PASS  7 soil: colour dE 8.0 PASS, inner recess line removed, flat irregular clods, thick irregular rim chunks with moss. FAIL: rim reads smoother than the concept's cracked earth edge.
- PASS  8 grass: 12 small light sprouts (6 blades each) scattered inside; FAIL: dark moss tufts along the edge still read as a dark fringe.
- PASS  9 bamboo: lighter and less orange (dE 6.3, dL -0.7).
- FAIL  silhouette IoU 0.78 (< 0.80): the concept frame is lower and wider with a thicker mossy slab; model frame still narrower.

Fix list for the next round: 1 lower the frame (HGT 0.60) and widen the leg splay to 28 degrees; 2 more overlapping leaves along the ridge (3 layers); 3 flower size x1.4; 4 replace dark moss fringe with olive-yellow moss; 5 add cracks/ridges to the rim chunks.
