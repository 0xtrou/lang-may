# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles | 229,556 | <= 230,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0764, 0.4884, 1.0777] | [1.08, 0.505, 1.08] ± 10% | PASS | diff % [-0.3, -1.7, -0.2] |
| mesh | materials | 56 | info | PASS | bump, bun, bun2, bunuot, chin, co, cuong, da1, da2, da3, da4, dau |
| silhouette | IoU after box alignment | 0.821 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.687 | ± 10% | FAIL | -22.0% |
| palette | concept colour #857C14 (25%) | nearest model dE 13.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 8.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 13.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 7.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 10.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #C58433 | dE <= 12, |dL| <= 10 | PASS | dE 5.4, dL -4.4, R,G,B % [-7.7, -6.8, -23.1] |
| colour | wall_dark | concept #805335 model #693F1B | dE <= 12, |dL| <= 10 | PASS | dE 9.5, dL -8.8, R,G,B % [-18.0, -24.4, -48.8] |
| colour | moss_rim | concept #A0911A model #87882B | dE <= 12, |dL| <= 10 | FAIL | dE 13.4, dL -5.0, R,G,B % [-15.6, -6.8, 61.0] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.487, 0.566, 0.578, 0.125] | ± 0.08 of width | FAIL |  |
| colour | rice | concept #BA9A16 model #A88B27 | dE <= 12, |dL| <= 10 | FAIL | dE 12.2, dL -5.8, R,G,B % [-9.5, -9.9, 73.1] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.488, 0.509, 0.407, 0.187] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #605B4E | dE <= 12, |dL| <= 10 | INFO | dE 18.1, dL -12.6, R,G,B % [-34.0, -22.1, -14.2] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.426, 0.546, 0.358, 0.029] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -22.0% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: model #87882B vs concept #A0911A: fix hue/saturation (chroma concept 59, model 49). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
3. moss_rim: sits lower by 0.11 (fractions of plot width).
4. rice: model #A88B27 vs concept #BA9A16: fix hue/saturation (chroma concept 65, model 54). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
5. water: sits lower by 0.16, shifted left by 0.15 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (round 4, LAST Forma round for bù nhìn and gàu; images ../full.png, ../close.png, ../lv2_full.png, ../lv2_close.png)

Colour table (props alone, standard viewer, lit / shade means vs concept, Lab dE):
| Prop | concept lit / shade | model lit / shade | dE lit / shade | verdict |
|---|---|---|---|---|
| lều | #E8AA4C / #956531 | #EDB152 / #8C572B | 2.6 / 6.5 | PASS |
| gàu | #BA913E / #7A5F34 | #C79B6E / #804418 | 19.7 / 19.8 | FAIL |
| rơm | #F0B44C / #A5722D | #E7A03F / #97521A | 8.6 / 14.9 | FAIL (shade) |
| bù nhìn | (no concept numbers) | not measured | | n/a |

- PASS  hut colour (desaturated straw/bamboo per orchestrator values).
- PASS  hut eaves: strand fringe hangs below the slab edge so no flat edge shows (item 2). INFO: gable boards shortened to 0.160 and ridge pole to 0.292, so nothing passes the gable plane (item 3); the stepped row ends of the back slope are still visible from the right.
- PASS  scarecrow order top to bottom: hat, head bundle (visible, 0.036 under the brim), neck tie, bulging torso (r 0.030 vs neck 0.020, 1.5x), waist tie, skirt, bare pole (items 4). FAIL: head is small and mostly straw-coloured against the torso, reads weakly.
- FAIL  scarecrow arm brushes: strands now only cone around the bar axis (half-angle 20-25 degrees), but the brush facing the camera still reads as a starburst because the end points at the camera (item 5).
- PASS  scarecrow in lv3 moved to front-left (-0.14, -0.28), Z0 0.07 so hat and arms are at or just above the rice tops (item 6). FAIL: still not clearly above, about 0.31 vs rice top ~0.30.
- FAIL  scoop: rotated 200 degrees so the open side faces the camera with the handle on the left, but in the lv2 frame it is tiny and hard to read; colour dE ~20 (items 7, 8). Weave checker now +-2 % contrast.
- PASS  heap: solid core added so no background shows, strands thinner (scale 0.65-1.10) and longer (items 9). FAIL: shade dE 14.9.

Triangles: lv3 229,556 (<= 230,000), lv2 215,948.
After this round bù nhìn and gàu have failed 4 Forma rounds: Tripo per-part fallback prepared (tripo_plan.md, section for bù nhìn and gàu sòng), NOT started.
