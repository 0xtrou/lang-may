# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles | 229,528 | <= 230,000 | PASS |  |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0764, 0.4948, 1.0777] | [1.08, 0.505, 1.08] ± 10% | PASS | diff % [-0.3, -1.0, -0.2] |
| mesh | materials | 55 | info | PASS | bump, bun, bun2, bunuot, chin, co, cuong, da1, da2, da3, da4, dau |
| silhouette | IoU after box alignment | 0.823 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.687 | ± 10% | FAIL | -22.0% |
| palette | concept colour #857C14 (25%) | nearest model dE 3.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 8.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 15.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 11.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 9.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #C78231 | dE <= 12, |dL| <= 10 | PASS | dE 5.5, dL -4.6, R,G,B % [-6.6, -8.2, -26.8] |
| colour | wall_dark | concept #805335 model #6A3E1A | dE <= 12, |dL| <= 10 | PASS | dE 9.6, dL -8.7, R,G,B % [-17.0, -24.9, -49.2] |
| colour | moss_rim | concept #A0911A model #86872A | dE <= 12, |dL| <= 10 | FAIL | dE 13.4, dL -5.2, R,G,B % [-15.8, -7.2, 59.1] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.48, 0.567, 0.576, 0.128] | ± 0.08 of width | FAIL |  |
| colour | rice | concept #BA9A16 model #A48824 | dE <= 12, |dL| <= 10 | FAIL | dE 13.1, dL -7.0, R,G,B % [-11.8, -11.8, 61.2] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.482, 0.523, 0.409, 0.177] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #504F47 | dE <= 12, |dL| <= 10 | INFO | dE 23.9, dL -17.7, R,G,B % [-44.8, -31.9, -21.8] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.444, 0.534, 0.417, 0.026] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -22.0% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: model #86872A vs concept #A0911A: fix hue/saturation (chroma concept 59, model 49). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
3. moss_rim: sits lower by 0.11 (fractions of plot width).
4. rice: model #A48824 vs concept #BA9A16: fix hue/saturation (chroma concept 65, model 54). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
5. water: sits lower by 0.15, shifted left by 0.13 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (round 3, props per orchestrator r2 review; lv3 owner-accepted; images: ../full.png, ../close.png, ../lv2_full.png)

Colour table (lit / shade means, standard viewer, prop rendered alone): lều concept #E8AA4C / #956531, model #EAA855 / #954E21. Gàu concept #BA913E / #7A5F34, model #CA9868 / #844117. Rơm concept #F0B44C / #A5722D, model #F4AD3F / #A25716. Bù nhìn not measured (no concept numbers given).

- PASS  colour hut lit (dE small); FAIL hut shade G too low (#954E21 vs #956531); FAIL gàu (lit B too high, shade G low); PASS heap lit, FAIL heap shade G low (items colour).
- PASS  hut roof: each row is a fringe of thin strands (width 0.006, length 0.010-0.017 with +-20 % variation), rows overlap, no flat board face (item 1). FAIL: width 0.006, not yet 0.003-0.005, and strands are flat strips, not drooping.
- FAIL  hut gable: added bargeboards on both gables, but the stepped row ends are still visible below the bargeboard (item 2).
- PASS  hut deck: light straw colour, gaps about 1/4 slat width, cross-weave relief (item 3).
- PASS  hut posts: bamboo (0.84, 0.66, 0.34) with node rings and rope (item 4).
- PASS  scarecrow hat: no rings, pointed apex 117 degrees, #E8D9A8 lit, thin brim (item 5). FAIL: no radial ribs.
- FAIL  scarecrow head: head bundle (d 0.060, 0.6x hat) sits under the hat but is mostly hidden by the torso strands in the iso view (item 6).
- PASS  scarecrow torso: bulging core widest mid (r 0.027, 1.3x neck), strand bundle, ropes at neck and waist, flared skirt (item 7). FAIL: skirt flare about 1.6x waist not measured.
- FAIL  scarecrow arm tufts: now a bound fan of 20 strands along the bar axis, but the end facing the camera reads as a starburst (item 8).
- FAIL  scarecrow in lv3: raised by 0.025 (Z0 0.06) so arms clear the rice, but not moved to front-left and still below 1/3 plot width (item 9).
- PASS  scoop weave: 8 bands x 48 sectors (about 4x finer), +-4 % brightness contrast (item 10). Handle colour per table (item 11).
- PASS  heap shape: bell with widest r 0.101 at 25 % height, 4 tiers with fringe, tied neck and top tuft (item 12). FAIL: height 0.27 vs hut ridge 0.248 (about equal).
- INFO  rice grains are cubes up close (item 13), not touched.

Triangles: lv3 229,528 (<= 230,000), lv2 215,948 (lv2 accepted around 212k; +3.7k from the finer scoop weave and 8x48 cells).
