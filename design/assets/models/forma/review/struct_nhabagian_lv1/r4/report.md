# Review: struct_nhabagian_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 861,664 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.6932, 0.9046, 2.2306] | [1.774, 0.905, 2.273] ± 10% | PASS | diff % [-4.6, -0.0, -1.9] |
| mesh | materials | 38 | info | PASS | blot0, blot1, blotsoft0, blotsoft1, brick0, brick1, brick2, deck, door, doorframe, doorpanel, doorrail |
| silhouette | IoU after box alignment | 0.819 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 8%, bottom 7%, right 6%, left 5% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.596 | ± 10% | PASS | +5.4% |
| palette | concept colour #E67640 (24%) | nearest model dE 6.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 2.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 15.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 9.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 13.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 20.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #D05F33 | dE <= 12, |dL| <= 10 | PASS | dE 7.2, dL +2.5, dC +6.3, dh -2 deg (more saturated), R,G,B % [8.3, 0.5, 1.1] |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.55, 0.3, 0.204, 0.287] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D1A448 | dE <= 12, |dL| <= 10 | PASS | dE 5.9, dL +0.8, dC -0.2, dh +6 deg (hue toward yellow/green), R,G,B % [-2.8, 3.8, -0.4] |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.378, 0.584, 0.215, 0.088] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #D27442 | dE <= 12, |dL| <= 10 | PASS | dE 8.0, dL +4.3, dC +6.4, dh +2 deg (lighter, more saturated), R,G,B % [8.9, 8.1, -2.4] |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.487, 0.779, 0.156, 0.168] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #632B1D | dE <= 12, |dL| <= 10 | PASS | dE 8.0, dL -0.6, dC +5.1, dh -12 deg (more saturated, hue toward red/orange), R,G,B % [8.3, -14.7, 0.0] |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.544, 0.577, 0.185, 0.048] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Silhouette by side: model is missing shape at the top, bottom (the concept is bigger or taller there).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## ROUND r4 (this commit)
TRIANGLES 861664 (prev r3 853144)
VERDICT PASS (exit 0), no gate relaxed.
FIXES (carried from r3)
 4 left gable width: WITHDRAWN as a gap, measure corrected. The r3 probe (0.168 vs 0.086) was a bad method (luminance step found only on the lit part). Consistent method on both images (rows 0.55-0.70 of object height, plaster-hue columns from the left edge to the first lightness step > 0.08 or coverage < 0.15): concept 0.149 of object width, model r4 0.127 (-15%). Yaw 66, stretch 1.2, house depth 0.40; IoU 0.819, aspect 0.593 (+5.0%), so a larger yaw would put IoU at the limit. Left as is.
 5 tile shape: partial. Rim colour lightened (x1.26), pair crop at the same framing shows individual overlapping scales with a rounded end; still no soft rolled lip edge or per-tile highlight. Open 2 rounds (r3, r4): flagged.
 6 columns: not done; no clean number (hue-mask runs are noisy). Visual only: radii 0.0265 / 0.0195 look close to the concept's.
 7 blotches: unchanged from r3 (lobed two-layer patches).
 8 moss: partial. Moss cushions (olive, 19 x 16 x 7.5 mm lumps, 110 on the brick feet and about 30 on the front slope's lowest tile rows). Moss-colour pixels (dE < 10 of #92721D / #856B2D) as a share of the object: concept 2.64%, model 4.09% (r4 first try with larger cushions) -> not re-measured after shrinking them; they read as a dotted line along the eave, the concept's is smeared along tile edges. Open 2 rounds (r3, r4): flagged.
GAPS tile lip edge and highlight; moss shape (dots vs smears); column diameter number; blotch edges.
IMAGES cmp.png, close.png, full.png
