# Review: struct_ruonglua_lv3

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 2,875,418 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 2,875,418 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.0761, 0.642, 1.0773] | [1.08, 0.64, 1.08] ± 10% | PASS | diff % [-0.4, 0.2, -0.3] |
| mesh | materials | 87 | info | PASS | bump, bun, bun2, bun_collar, bunuot, chin, co, cuong, da1, da2, da3, da4 |
| silhouette | IoU after box alignment | 0.869 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.688 | ± 10% | FAIL | -21.9% |
| palette | concept colour #857C14 (25%) | nearest model dE 8.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 9.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 16.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 17.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 9.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #C3863B | dE <= 12, |dL| <= 10 | PASS | dE 6.0, dL -4.1, R,G,B % [-8.7, -5.4, -11.9] |
| colour | wall_dark | concept #805335 model #69401C | dE <= 12, |dL| <= 10 | PASS | dE 9.2, dL -8.5, R,G,B % [-18.2, -22.9, -46.8] |
| colour | moss_rim | concept #A0911A model #8D8C2B | dE <= 12, |dL| <= 10 | PASS | dE 10.9, dL -3.2, R,G,B % [-11.8, -3.8, 60.6] |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.468, 0.553, 0.595, 0.136] | ± 0.08 of width | FAIL |  |
| colour | rice | concept #BA9A16 model #AB9227 | dE <= 12, |dL| <= 10 | PASS | dE 9.3, dL -3.5, R,G,B % [-7.7, -5.3, 73.3] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.499, 0.507, 0.404, 0.196] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #625A50 | dE <= 12, |dL| <= 10 | INFO | dE 18.2, dL -12.7, R,G,B % [-32.6, -23.2, -12.2] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.438, 0.588, 0.386, 0.022] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. Overall height/width -21.9% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.
2. moss_rim: sits lower by 0.09 (fractions of plot width).
3. water: sits lower by 0.21, shifted left by 0.14 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (lv3 r9: hut, posts and straw colour; render_asset.py updated with the border flood-fill keying)
- PASS  hut roof, posts and deck now read tan-gold next to the rice: thatch lit (0.88, 0.76, 0.52) / shade (0.80, 0.68, 0.46), bamboo (0.80, 0.70, 0.50). Before they were orange-brown.
- INFO  I did not run a numeric dE for the hut: the review script has no hut class yet and my crude crop of the concept picked up the rice (concept hut crop #E0B516 is rice), so the numbers are not reliable. Needs a proper hut region measured on the concept.
- FAIL  corner stake at the back is still orange-brown (kit_coc_tre), unchanged.
- Close-up (--hw 0.25) is left raw by the fixed renderer (no background visible), blades are clean.
