# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,634,882 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 1,634,882 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0764, 0.642, 1.0777] | [1.08, 0.64, 1.08] ± 10% | PASS | diff % [-0.3, 0.2, -0.2] |
| mesh | materials | 54 | info | PASS | bump, bun, bun2, bunuot, chin, co, cuong, da1, da2, da3, da4, day |
| silhouette | IoU after box alignment | 0.863 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.694 | ± 10% | FAIL | -21.3% |
| palette | concept colour #857C14 (25%) | nearest model dE 5.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 10.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 17.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 16.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 12.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #C6883A | dE <= 12, |dL| <= 10 | PASS | dE 5.0, dL -3.2, R,G,B % [-7.0, -4.0, -13.7] |
| colour | wall_dark | concept #805335 model #6A3F1B | dE <= 12, |dL| <= 10 | PASS | dE 9.4, dL -8.4, R,G,B % [-17.1, -23.5, -48.5] |
| colour | moss_rim | concept #A0911A model #8A8929 | dE <= 12, |dL| <= 10 | PASS | dE 11.6, dL -4.2, R,G,B % [-13.5, -5.7, 54.9] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.471, 0.569, 0.568, 0.131] | ± 0.08 of width | FAIL |  |
| colour | rice | concept #BA9A16 model #9F851F | dE <= 12, |dL| <= 10 | FAIL | dE 13.7, dL -8.4, R,G,B % [-14.5, -13.8, 40.0] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.497, 0.513, 0.406, 0.192] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #655F53 | dE <= 12, |dL| <= 10 | INFO | dE 17.0, dL -10.8, R,G,B % [-30.8, -18.7, -9.0] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.421, 0.572, 0.411, 0.023] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -21.3% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: sits lower by 0.11 (fractions of plot width).
3. rice: model #9F851F vs concept #BA9A16: fix hue/saturation (chroma concept 65, model 54). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
4. water: sits lower by 0.19, shifted left by 0.16 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (round 6: ripe rice ear and blade rebuild, owner flagged "lúa chín render sai"; images ../full.png, ../close.png at --hw 0.25)

Triangles 1,634,882 (floor 500k PASS; includes Tripo scarecrow 145.5k). Root causes fixed in kit_bong_lua_chin v2 and leaf_parts:
- Grain: 4-sided bipyramid replaced by a 9-point spindle profile, 8 sides, smooth(60), ratio 4.7:1 before the 0.0021 radius (about 2.4:1 for the visible length), size taper 1.0 to 0.65.
- Rachis: 4-point diamond section and 4 segments replaced by an 8-sided round section and 16 segments (smooth arc, scale_end 0.55).
- Layout: 2 rows replaced by 4 rows around the rachis (0/90/180/270 with jitter), 10 stations, grains tilted 25 degrees outward and pointing to the tip; the ear droops in one arc, grains packed over the lower 0.04 to 0.07.
- Blades: cross-section 4 points to 8 points (rounded), 16 segments along the blade (4 per colour part), width 0.0072, length 0.225.
- Rice height per concept: clump scale 1.50 (blade 0.225), ears raised; model aspect 0.694 vs 0.907 (still FAIL, was 0.687; the box also includes the stake and slab).
- PASS  IoU 0.863; moss_rim dE 11.6 PASS (was 13.4); rice dE 13.7 FAIL (dL -8.4: the canopy is darker because of shadowed blades).
- FAIL  close.png: ears are long thin bare arcs with grains only at the end; canopy is still a little sparse in the lower part (water visible in dark gaps).
- Scarecrow scaled 1.3x (0.624), sink 0.09, moved 0.03 inward.
