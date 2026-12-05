# Review: struct_nhabagian_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 869,304 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [2.0738, 0.8867, 2.3696] | [2.0738, 0.8867, 2.3696] ± 10% | PASS | diff % [0.0, 0.0, 0.0] |
| mesh | materials | 36 | info | PASS | brick0, brick1, brick2, brickm1, deck, door, doorframe, doorpanel, doorrail, floor0, floor1, lip0 |
| silhouette | IoU after box alignment | 0.844 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: bottom 7%, right 6%, top 5%, left 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.632 | ± 10% | PASS | +9.0% |
| palette | concept colour #E67640 (24%) | nearest model dE 4.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 4.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 17.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 10.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 6.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 9.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #CA5E33 | dE <= 12, |dL| <= 10 | PASS | dE 5.3, dL +1.4, dC +4.6, dh -2 deg (close), R,G,B % [5.5, -1.0, -0.0] |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.513, 0.281, 0.212, 0.298] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D4A444 | dE <= 12, |dL| <= 10 | PASS | dE 5.5, dL +1.2, dC +2.2, dh +5 deg (close), R,G,B % [-1.0, 3.7, -5.7] |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.383, 0.515, 0.178, 0.071] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #DC7E48 | dE <= 12, |dL| <= 10 | PASS | dE 10.8, dL +7.8, dC +6.8, dh +4 deg (lighter, more saturated), R,G,B % [14.1, 17.0, 7.3] |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.506, 0.775, 0.158, 0.209] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #622A1D | dE <= 12, |dL| <= 10 | PASS | dE 8.7, dL -1.0, dC +5.4, dh -13 deg (more saturated, hue toward red/orange), R,G,B % [7.7, -17.5, -1.0] |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.499, 0.518, 0.166, 0.028] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the bottom, right (the concept is bigger or taller there).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png
