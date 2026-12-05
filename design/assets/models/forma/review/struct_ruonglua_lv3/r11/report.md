# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 3,554,866 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 3,554,866 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.1334, 0.699, 1.1136] | [1.08, 0.64, 1.08] ± 10% | PASS | diff % [4.9, 5.9, 3.1] |
| mesh | materials | 74 | info | PASS | bump, bun, bun2, bun_collar, bunuot, chin, cuong, da1, da2, da3, da4, dat_san |
| silhouette | IoU after box alignment | 0.826 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.743 | ± 10% | FAIL | -16.3% |
| palette | concept colour #857C14 (25%) | nearest model dE 4.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 13.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 10.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 8.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #BE8238 | dE <= 12, |dL| <= 10 | PASS | dE 7.0, dL -5.7, R,G,B % [-10.6, -8.4, -16.4] |
| colour | wall_dark | concept #805335 model #663F1C | dE <= 12, |dL| <= 10 | PASS | dE 9.7, dL -9.1, R,G,B % [-20.3, -24.1, -47.1] |
| colour | moss_rim | concept #A0911A model #8C8A26 | dE <= 12, |dL| <= 10 | PASS | dE 9.8, dL -3.9, R,G,B % [-12.2, -5.2, 41.8] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.436, 0.538, 0.595, 0.115] | ± 0.08 of width | PASS |  |
| colour | rice | concept #BA9A16 model #AA8F24 | dE <= 12, |dL| <= 10 | PASS | dE 9.8, dL -4.5, R,G,B % [-8.6, -7.3, 61.9] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.494, 0.516, 0.403, 0.215] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #655A49 | dE <= 12, |dL| <= 10 | INFO | dE 15.4, dL -12.4, R,G,B % [-30.7, -22.8, -20.2] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.41, 0.512, 0.43, 0.006] | ± 0.08 of width | FAIL |  |
| colour | hut | concept #D99B4A model #CA9145 | dE <= 12, |dL| <= 10 | INFO | dE 5.0, dL -4.1, R,G,B % [-7.0, -6.2, -7.2] (info only: concept roof region x 0.66-0.92, y 0.11-0.24 of the image (median #F1AB53) used as bbox fractions; info until calibrated) |
| proportion | hut centre x,y / height / area | concept [0.767, 0.165, 0.099, 0.017] model [0.682, 0.234, 0.01, 0.0] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -16.3% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. water: sits lower by 0.13, shifted left by 0.17 (fractions of plot width).
3. hut: shifted left by 0.08, shorter by 0.09 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (lv3 r11 on the orchestrator r10 list; images ../full.png, ../close.png, r11/cmp.png)
Triangles 3,554,866.
- NOTE scarecrow: measured on the Tripo mesh: hat diameter 0.42 of total height 1.0 and 0.65 of arm span 0.64 (target 0.45 and 0.6), so I did not shrink the hat. Total height was not changed (visible height about 0.5 W vs target 0.27 W, conflict with the rice height 0.4 not resolved). Sink changed 0.09 to 0.03 (raised 0.06) so the torso and arms read above the rice; clump exclusion radius widened.
- PARTIAL 1 hut open: 4 posts with no walls; I could not confirm a dark closed back wall in the render (the dark patch under the roof is shadow plus the clearing edge); not changed.
- PASS  2 haystack: kit_u_rom moved to the dirt clearing on the hut's left (-0.12, 0.30), top near the hut ridge height; visible next to the hut. Height not measured against 1.0x.
- PASS  3 clearing: 0.62 x 0.40 x 0.05 soil pad (top 0.135), rice excluded for y > 0.06 and x > -0.24; no water next to the hut.
- PARTIAL 4 rim: tall corner plants removed (no ferns, no kit_bui_co); top grass reduced (moss n 2, 14 tufts), but the green grass blades on the wall top remain. moss_rim proportion now PASS.
- PASS  5 base +15 %: wall 0.195. Aspect -16.3 % unchanged.
- PASS  6 hut class added (info): dE 5.0. FAIL proportion (concept region in image fractions vs bbox fractions, not calibrated). Back corner post: bamboo colour lightened to (0.84, 0.74, 0.58).
Review: IoU 0.826, wall 7.0/9.7, moss 9.8, rice 9.8 PASS; FAIL: box height/width, water proportion, hut proportion.
