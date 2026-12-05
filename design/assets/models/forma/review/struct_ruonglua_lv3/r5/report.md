# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-024) | 383,746 | >= 100,000 | PASS |  |
| mesh | triangles vs old ceiling | 383,746 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0764, 0.5027, 1.0777] | [1.08, 0.5, 1.08] ± 10% | PASS | diff % [-0.3, 0.3, -0.2] |
| mesh | materials | 54 | info | PASS | bump, bun, bun2, bunuot, chin, co, cuong, da1, da2, da3, da4, day |
| silhouette | IoU after box alignment | 0.823 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.687 | ± 10% | FAIL | -22.0% |
| palette | concept colour #857C14 (25%) | nearest model dE 6.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 11.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 6.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 8.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 11.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #C28233 | dE <= 12, |dL| <= 10 | PASS | dE 5.9, dL -5.2, R,G,B % [-8.8, -8.3, -23.5] |
| colour | wall_dark | concept #805335 model #683E1A | dE <= 12, |dL| <= 10 | PASS | dE 9.8, dL -9.1, R,G,B % [-18.8, -25.3, -49.5] |
| colour | moss_rim | concept #A0911A model #87882B | dE <= 12, |dL| <= 10 | FAIL | dE 13.4, dL -4.9, R,G,B % [-15.6, -6.8, 61.1] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.488, 0.569, 0.577, 0.124] | ± 0.08 of width | FAIL |  |
| colour | rice | concept #BA9A16 model #A98C28 | dE <= 12, |dL| <= 10 | FAIL | dE 12.4, dL -5.5, R,G,B % [-8.9, -9.5, 79.4] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.492, 0.511, 0.407, 0.185] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #696253 | dE <= 12, |dL| <= 10 | INFO | dE 14.9, dL -9.6, R,G,B % [-27.8, -16.3, -9.4] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.414, 0.537, 0.402, 0.029] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -22.0% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: model #87882B vs concept #A0911A: fix hue/saturation (chroma concept 59, model 49). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
3. moss_rim: sits lower by 0.11 (fractions of plot width).
4. rice: model #A98C28 vs concept #BA9A16: fix hue/saturation (chroma concept 65, model 54). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
5. water: sits lower by 0.15, shifted left by 0.16 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (round 5: Tripo bù nhìn and gàu sòng merged, D-024/D-021; images ../full.png, ../close.png, ../lv2_full.png)

Triangles: lv3 383,746 (Tripo scarecrow 145,510), lv2 358,136 (Tripo scoop 146,624). Both far above the 100,000 floor.
- PASS  scarecrow (Tripo): nón lá cone with ribs, straw head bundle, neck rope, bulging torso, waist rope, flared skirt, bamboo cross-bar with rope rings and broom-like straw ends, bare pole sunk 0.09 into the mud; scale 0.48, placed front-left (-0.14, -0.28), yaw 200 toward the iso camera. FAIL: arms are only slightly above the rice tops in the iso view.
- PASS  scoop (Tripo): deep woven conical basket lashed to the bamboo handle, rope from the handle to the rim, opening toward the camera; leaning on the front-left bank top at (-0.15, -0.455), scale 0.26.
- PASS  silhouette IoU 0.823 (was 0.82 with Forma props). FAIL box height/width -22 % (rice height, owner decision pending). Rice dE 12.4, moss_rim dE 13.4 FAIL (unchanged).
- INFO  hut roof, straw heap restored to the richer strand counts (D-024).
