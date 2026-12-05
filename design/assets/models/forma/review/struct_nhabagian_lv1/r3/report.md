# Review: struct_nhabagian_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 853,144 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.7366, 0.9046, 2.1985] | [1.737, 0.905, 2.199] ± 10% | PASS | diff % [-0.0, -0.0, -0.0] |
| mesh | materials | 35 | info | PASS | blot0, blot1, blotsoft0, blotsoft1, brick0, brick1, brick2, deck, door, doorframe, doorpanel, doorrail |
| silhouette | IoU after box alignment | 0.836 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: top 7%, bottom 6%, right 5%, left 4% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.590 | ± 10% | PASS | +4.8% |
| palette | concept colour #E67640 (24%) | nearest model dE 6.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 2.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 16.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 11.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 10.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #D26134 | dE <= 12, |dL| <= 10 | PASS | dE 7.7, dL +3.1, dC +6.7, dh -2 deg (more saturated), R,G,B % [9.4, 2.0, 2.6] |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.548, 0.299, 0.205, 0.308] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D2A449 | dE <= 12, |dL| <= 10 | PASS | dE 5.6, dL +1.2, dC -0.2, dh +6 deg (close), R,G,B % [-2.1, 4.1, 0.9] |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.386, 0.583, 0.202, 0.084] | ± 0.08 of width | PASS |  |
| colour | brick_floor | concept #C16C43 model #D27542 | dE <= 12, |dL| <= 10 | PASS | dE 8.2, dL +4.3, dC +6.6, dh +2 deg (lighter, more saturated), R,G,B % [9.1, 8.2, -2.5] |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.485, 0.784, 0.159, 0.182] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #632B1E | dE <= 12, |dL| <= 10 | PASS | dE 8.1, dL -0.5, dC +5.2, dh -12 deg (more saturated, hue toward red/orange), R,G,B % [8.7, -14.4, 0.5] |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.54, 0.579, 0.176, 0.047] | ± 0.08 of width | PASS |  |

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

## ROUND r3 (this commit)
TRIANGLES 853144 (prev r2 583356)
VERDICT PASS (exit 0), no gate relaxed (door_wood gate and aspect gate on)
Framing: full.png hw 1.2 cy 0.30 (was hw 1.0: the longer house no longer fit), close.png hw 0.42 cy 0.50.
FIXES
 1 plaster area / enclosed end bays: done. Crops confirm the two end bays are enclosed rooms whose front wall sits on the porch column line (single door flush, thin post at the wall edge on a stone foot); only the middle three bays are a recessed porch. Built: end bay blocks forward to y -0.34, side return faces, gable from the new corner. Plaster class: centre x 0.30 -> 0.386 (concept 0.441), height 0.20 vs 0.255, area 0.052 -> 0.084 (0.119): PASS (tolerance 0.08).
 2 façade dark share: done. Dark (V<0.35): 9.1% -> 2.8% overall (concept 5.0%); façade band 9.1% -> 1.1% (concept 3.0%). Causes found with a magenta mask of V<0.35: (a) door leaves in the eave shadow, (b) dark deck underside strip under the tiles, (c) dark deck seen through the tile gaps. Fixed: door colour #B... leaf (0.70, 0.44, 0.26), deck terracotta (0.60, 0.30, 0.17), short eave (-0.34, flush with the porch line), doors narrower. door_wood dE 8.1 PASS.
 3 roof dE 13.8 -> 7.7 (dL +3.1, dC +6.7, dh -2): done. Tile colours scaled from the dL/dC numbers; roof L std not re-measured this round (r2: 10.4 vs concept 11.5).
 4 left gable width: NOT DONE. Probe (plaster hue run left of the first luminance step, fraction of object width): concept 0.168, model 0.086 (r2 about 0.10). At this camera a deeper house or a bigger yaw raises the aspect: aspect now +4.8% (limit 10%) and IoU 0.836 (limit 0.80), so yaw 64 -> 70 would cost IoU (0.826 at 66). Open for 3 rounds (r1, r2, r3): flagged.
 5 tile shape: partial. Tiles now: curved cross-section (sag 9 mm, 20 segments), rounded end (intersected with a rounded outline), a thick ring-shaped lip (extrude of a rim polygon on each tile's end), width 0.070 : exposed length 0.050, 21 columns, 14 rows (concept: about 21 across). Pair crop at the same framing: individual overlapping scales now read; still missing: tile corners and lip edges are blocky, no highlight on the lip, no lighter edge. Triangles 853k.
 6 columns: partial/NOT MEASURED well. Pillar width runs measured with a hue mask were noisy (concept big pillar 0.026 of object width, model about 0.0105); r3 radius set from the visual comparison (0.0265 big, 0.0195 thin); no clean number.
 7 blotches: done in shape (irregular lobed outline with 3 sine terms, two layers: wider half-strength skirt under a smaller pale core). Still flat-coloured, no soft edge in the texture sense.
 8 moss: NOT DONE. Probe (hue 40-100, S >= 0.15): roof moss #92721D, plinth moss #856B2D; coverage concept 1.4% of the lower roof strip and 7.4% of the foot band. Model moss colour set to those values but the tufts (n=3, scale 0.4) are almost hidden: 0 px at the probe threshold.
GAPS gable width; lip highlight and rounded corners; moss coverage; column diameter number; blotches have no soft texture edge.
IMAGES cmp.png, close.png, full.png, overlay.png, silhouette.png, palette.png
