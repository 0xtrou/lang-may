# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 4,013,718 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 4,013,718 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.1334, 0.642, 1.1537] | [1.08, 0.64, 1.08] ± 10% | PASS | diff % [4.9, 0.2, 6.8] |
| mesh | materials | 88 | info | PASS | bump, bun, bun2, bun_collar, bunuot, chin, co, cuong, da1, da2, da3, da4 |
| silhouette | IoU after box alignment | 0.841 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.744 | ± 10% | FAIL | -16.3% |
| palette | concept colour #857C14 (25%) | nearest model dE 9.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 7.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 16.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 17.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 11.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #B97D33 | dE <= 12, |dL| <= 10 | PASS | dE 8.7, dL -7.7, R,G,B % [-13.2, -12.3, -22.9] |
| colour | wall_dark | concept #805335 model #643D1B | dE <= 12, |dL| <= 10 | PASS | dE 10.4, dL -9.9, R,G,B % [-22.2, -26.1, -48.7] |
| colour | moss_rim | concept #A0911A model #8B8A26 | dE <= 12, |dL| <= 10 | PASS | dE 10.4, dL -3.8, R,G,B % [-13.0, -4.8, 44.3] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.435, 0.565, 0.598, 0.122] | ± 0.08 of width | FAIL |  |
| colour | rice | concept #BA9A16 model #AB9026 | dE <= 12, |dL| <= 10 | PASS | dE 9.6, dL -4.0, R,G,B % [-7.9, -6.4, 69.8] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.494, 0.511, 0.405, 0.215] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #7D7058 | dE <= 12, |dL| <= 10 | INFO | dE 8.0, dL -3.4, R,G,B % [-14.1, -4.0, -3.3] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.425, 0.511, 0.427, 0.011] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -16.3% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: sits lower by 0.10 (fractions of plot width).
3. water: sits lower by 0.13, shifted left by 0.15 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (lv3 r10 on the orchestrator list; images ../full.png, ../close.png, r10/cmp.png)
Triangles 4,013,718 (rice 10x10 clumps at 1.8x blade size; runtime LOD is required).
- PARTIAL 1 haystack: a straw heap (kit_u_rom) exists beside the hut but is mostly hidden by the rice and smaller than 1.0x hut height; the chong (bamboo bed) is the hut's deck. Not made taller.
- PASS  2 hut: open thatch roof on 4 posts, no walls (deck between posts). Eaves ratio not measured against 0.55.
- PARTIAL 3 clearing: soil clearing box under the hut (0.40 x 0.30, colour (0.76, 0.58, 0.42)), clump exclusion zone widened. Water still visible just left of the hut.
- PARTIAL 4 density: 10x10 clumps (was 8x8), taller; little grey water left at the front-left; saturation not increased.
- PARTIAL 5 rim: moss mat removed (14 tufts instead of 120, soil-coloured bumps); the rim still reads green because of the grass blades on the wall top; moss_rim proportion still FAIL.
- NOT DONE 6 scarecrow scale: your target (hat 1.4x shoulders, height 0.75x post height) conflicts with the earlier owner-approved 1/3 plot width; left at 0.624. Needs your call.
- PASS  7 rice taller by about 20 %: aspect -21.9 % to -16.3 % (still FAIL).
- NOT DONE 8 back corner post: unchanged (kit_coc_tre, orange).
- Hut colour: no dE yet, hut class is not in the spec; not measured.
Review: IoU 0.841, wall 8.7/10.4, moss dE 10.4, rice dE 9.6 PASS; FAIL: box height/width, moss_rim and water proportions.
