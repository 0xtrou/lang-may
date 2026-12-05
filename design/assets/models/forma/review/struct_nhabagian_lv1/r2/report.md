# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 583,356 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0014 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.515, 0.834, 1.8745] | [1.607, 0.891, 1.897] ± 10% | PASS | diff % [-5.7, -5.7, -1.2] |
| mesh | materials | 33 | info | PASS | blot0, blot1, brick0, brick1, brick2, deck, door, doorframe, doorpanel, doorrail, floor0, floor1 |
| silhouette | IoU after box alignment | 0.853 | >= 0.8 | PASS |  |
| silhouette | mismatch by side (share of box) | concept-only: bottom 6%, top 6%, right 5%, left 4% | model-only: none | info | INFO | concept-only = model is missing shape there; model-only = model has extra shape there |
| silhouette | box height / width | concept 0.542 model 0.635 | ± 10% | PASS | +9.3% |
| palette | concept colour #E67640 (24%) | nearest model dE 8.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 3.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 17.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 15.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 17.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 16.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #E16534 | dE <= 12, |dL| <= 10 | FAIL | dE 13.8, dL +6.2, dC +12.1, dh -2 deg (lighter, more saturated), R,G,B % [17.3, 6.3, 2.7] |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.538, 0.285, 0.209, 0.308] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D7AD56 | dE <= 12, |dL| <= 10 | PASS | dE 8.5, dL +4.1, dC -3.2, dh +8 deg (lighter, hue toward yellow/green), R,G,B % [0.2, 9.8, 19.0] |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.263, 0.54, 0.205, 0.052] | ± 0.08 of width | FAIL |  |
| colour | brick_floor | concept #C16C43 model #D77945 | dE <= 12, |dL| <= 10 | PASS | dE 9.4, dL +6.0, dC +6.8, dh +3 deg (lighter, more saturated), R,G,B % [11.7, 12.2, 2.5] |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.5, 0.792, 0.156, 0.175] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #5E231A | dE <= 12, |dL| <= 10 | INFO | dE 10.7, dL -3.3, dC +6.1, dh -16 deg (more saturated, hue toward red/orange), R,G,B % [2.8, -30.3, -12.7] (info only: doors sit in eave shadow in the model; info until the shadow level is matched) |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.547, 0.593, 0.196, 0.036] | ± 0.08 of width | INFO | info only (PASS if gated): doors sit in eave shadow in the model; info until the shadow level is matched |

## Fix list (automatic)

1. roof: model #E16534 vs concept #C05F33: model reads lighter, more saturated: fix hue/saturation (dC +12.1, dh -2 deg). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
2. plaster: shifted left by 0.18 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## ROUND r2 (this commit)
TRIANGLES 583356 (prev r1 631436; fewer: roof pitch 28 -> 25 degrees removed a tile row, rafter ends and fascia removed; floor 500k kept)
VERDICT FAIL (exit 1): roof dE 13.8 (lighter, more saturated), plaster proportion
FIXES (carried from the orchestrator list for r1 @ 3877c06)
 A gamma refactor: done (1041a98). lv1 v7, lv2, giàn r10: 215 materials within 0.002 linear, triangles unchanged, render diff = render noise. Lint passes (lv1/lv2/lv3 with --allow-low-segs _bump _ilobe, nhà clean).
 B r1b (same geometry, colours passed once): done. Dark share (V<0.35): 25.6% -> 9.5% (concept 5.0%), mean S 0.773 -> 0.525 (0.674), mean V 0.625 -> 0.789 (0.710); brick_floor dE 13.1 -> 11.7. The bug was most of the colour error. r2 colours are concept probe medians: roof #CF6234, plaster #F0B54A (lit) , brick #CB794E, floor #CF744A, doors #6B3B22, pillars #B1612D; then scaled down ~12% where the review showed lighter.
 C1 front wall hidden (plaster area 0.052 vs 0.119, centre x 0.26 vs 0.44): not done. Doors and the eave shadow still cover the front wall; the beam/eave height was not re-measured against the concept. Open for 2 rounds (r1, r2): flagged.
 C2 gable width (concept ~16%, r1 ~9%): partial. Yaw 62 -> 66; measured from cmp: model ~10%, concept ~16% (my pixel estimate, not a probe row). A bigger yaw makes the aspect worse (+9.3% now PASS, +11% at yaw 70).
 C3 dark barge boards and fascia: done (fascia, rafter ends removed, deck flush with the tiles).
 C4 tiles: curved section kept, rolled half-round lip added on every tile; tone spread matched: roof L mean 57.8 std 10.4 (concept 52.4 / 11.5). Done for tone; shape still reads flatter than the concept (scale tiles with moss).
 C5 wall blotches: soft pale-lime patches, only slightly lighter than the wall, smaller (probe: concept brightest core #F4E4C4): done in colour, shape is still round discs.
 C6 moss and irregular bricks: done in a first pass (moss tufts on the low tile rows 45%, 130 on brick feet; brick jitter +-2 mm, +-2 degrees, size +-8%). Probe numbers for moss: hue range 55-100 deg found no pixels (concept moss is low saturation), colour not measured: NOT MEASURED.
GAPS pillars thin; door panels dark (eave shadow); front wall plaster mostly hidden; moss colour not probed; gable width not probed; 4 tiles per colour only.
IMAGES r2/cmp.png, close.png, full.png
