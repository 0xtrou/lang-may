# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles | 228,164 | <= 230,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0764, 0.505, 1.0777] | [1.08, 0.505, 1.08] ± 10% | PASS | diff % [-0.3, 0.0, -0.2] |
| mesh | materials | 56 | info | PASS | bump, bun, bun2, bunuot, chin, co, cuong, da1, da2, da3, da4, dau |
| silhouette | IoU after box alignment | 0.821 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.687 | ± 10% | FAIL | -22.0% |
| palette | concept colour #857C14 (25%) | nearest model dE 15.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 8.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 11.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 10.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 10.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #C28232 | dE <= 12, |dL| <= 10 | PASS | dE 6.0, dL -5.4, R,G,B % [-8.9, -8.6, -24.7] |
| colour | wall_dark | concept #805335 model #683D1A | dE <= 12, |dL| <= 10 | PASS | dE 9.8, dL -9.2, R,G,B % [-18.8, -25.8, -49.4] |
| colour | moss_rim | concept #A0911A model #87872A | dE <= 12, |dL| <= 10 | FAIL | dE 13.3, dL -5.1, R,G,B % [-15.7, -7.2, 59.1] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.481, 0.563, 0.576, 0.13] | ± 0.08 of width | FAIL |  |
| colour | rice | concept #BA9A16 model #A48925 | dE <= 12, |dL| <= 10 | FAIL | dE 13.1, dL -6.8, R,G,B % [-11.6, -11.4, 65.6] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.483, 0.518, 0.409, 0.181] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #555449 | dE <= 12, |dL| <= 10 | INFO | dE 21.9, dL -15.9, R,G,B % [-41.5, -28.4, -19.6] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.441, 0.528, 0.402, 0.027] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -22.0% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: model #87872A vs concept #A0911A: fix hue/saturation (chroma concept 59, model 49). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
3. moss_rim: sits lower by 0.10 (fractions of plot width).
4. rice: model #A48925 vs concept #BA9A16: fix hue/saturation (chroma concept 65, model 54). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
5. water: sits lower by 0.15, shifted left by 0.14 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (round 2, props rebuilt per orchestrator review r1; lv3 owner-accepted)

- FAIL  hut roof: rounded scalloped rows now (no sharp points) and both slopes meet at the ridge, but straw is still flat strips, not drooping tufts (item 1 partly).
- PASS  hut battens: ridge pole + 1 thin mid batten per slope with rope lashings (item 2).
- PASS  hut deck: continuous panel with weave relief, edge rails and 4 short legs, between the posts (items 3, 4).
- FAIL  hut posts: 4 posts yellow-brown with node rings and lashings, but colour still reads orange-brown in render, not #D2A85A yellow (items 4, 5).
- PASS  scarecrow hat: true cone with pointed apex, d 0.116 (2.5x head), tilted 6 degrees (item 6).
- FAIL  scarecrow body: strand bundle with rope at neck and waist, but strands are thin and sparse, torso reads like a brown cylinder (item 7).
- PASS  scarecrow arms: horizontal bar through the shoulders, rope rings, tufts at both ends; pole bare below the skirt (items 8, 9).
- FAIL  scarecrow scale in lv3: about 0.28 tall, concept is about 1/3 of plot width and arms clear the rice; position not moved (item 10).
- PASS  scoop (lv2): deep hollow basket, open mouth to camera, handle lashed at the lower end with node rings and ropes (items 11, 12, 14). FAIL: colour darker than #C99A55 straw and weave contrast still checkerboard (item 13).
- FAIL  straw heap: tones softened (HEAP_Dk), still harsh blades; no change in shape (item 16).
