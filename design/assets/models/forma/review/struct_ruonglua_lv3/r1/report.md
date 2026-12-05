# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles | 229,800 | <= 230,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0764, 0.505, 1.0777] | [1.08, 0.505, 1.08] ± 10% | PASS | diff % [-0.3, 0.0, -0.2] |
| mesh | materials | 51 | info | PASS | bump, bun, bun2, bunuot, chin, co, cuong, da1, da2, da3, da4, dau |
| silhouette | IoU after box alignment | 0.822 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.687 | ± 10% | FAIL | -22.0% |
| palette | concept colour #857C14 (25%) | nearest model dE 10.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 8.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 18.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 10.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 11.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #C28031 | dE <= 12, |dL| <= 10 | PASS | dE 6.2, dL -5.8, R,G,B % [-9.1, -9.8, -26.8] |
| colour | wall_dark | concept #805335 model #683E1A | dE <= 12, |dL| <= 10 | PASS | dE 9.7, dL -9.1, R,G,B % [-18.6, -25.2, -49.2] |
| colour | moss_rim | concept #A0911A model #86872A | dE <= 12, |dL| <= 10 | FAIL | dE 13.5, dL -5.2, R,G,B % [-15.9, -7.3, 59.5] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.485, 0.563, 0.576, 0.13] | ± 0.08 of width | FAIL |  |
| colour | rice | concept #BA9A16 model #A28723 | dE <= 12, |dL| <= 10 | FAIL | dE 13.5, dL -7.5, R,G,B % [-12.6, -12.4, 57.8] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.477, 0.522, 0.408, 0.18] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #505047 | dE <= 12, |dL| <= 10 | INFO | dE 24.0, dL -17.7, R,G,B % [-45.1, -31.8, -21.7] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.441, 0.539, 0.363, 0.025] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -22.0% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: model #86872A vs concept #A0911A: fix hue/saturation (chroma concept 59, model 49). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
3. moss_rim: sits lower by 0.10 (fractions of plot width).
4. rice: model #A28723 vs concept #BA9A16: fix hue/saturation (chroma concept 65, model 54). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
5. water: sits lower by 0.16, shifted left by 0.14 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
