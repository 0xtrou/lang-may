# Review: struct_ruonglua_lv2

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,355,144 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 1,355,144 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.2572, 0.43, 1.2269] | [1.21, 0.38, 1.22] ± 10% | PASS | diff % [3.9, 5.0, 0.6] |
| mesh | materials | 78 | info | PASS | bump, bun, bun2, bun_c, bun_collar, bunuot, chin, cuong, da1, da2, da3, da4 |
| silhouette | IoU after box alignment | 0.892 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.757 model 0.660 | ± 10% | PASS | -9.7% |
| palette | concept colour #BBB925 (21%) | nearest model dE 10.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8E5C35 (20%) | nearest model dE 23.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8A9520 (20%) | nearest model dE 9.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #93897C (16%) | nearest model dE 3.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #687026 (14%) | nearest model dE 7.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #D39D4E (9%) | nearest model dE 27.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #BA7C46 model #C2622A | dE <= 12, |dL| <= 10 | FAIL | dE 18.8, dL -5.2, R,G,B % [4.2, -20.9, -39.8] |
| colour | wall_dark | concept #855736 model #6C2F19 | dE <= 12, |dL| <= 10 | FAIL | dE 17.1, dL -13.8, R,G,B % [-18.7, -45.4, -53.3] |
| colour | moss_rim | concept #9A9E28 model #838724 | dE <= 12, |dL| <= 10 | PASS | dE 11.1, dL -8.3, R,G,B % [-14.5, -14.0, -8.9] |
| proportion | moss_rim centre x,y / height / area | concept [0.477, 0.346, 0.557, 0.192] model [0.432, 0.353, 0.513, 0.162] | ± 0.08 of width | PASS |  |
| colour | rice | concept #8C9222 model #75851C | dE <= 12, |dL| <= 10 | PASS | dE 8.0, dL -6.0, R,G,B % [-16.5, -9.5, -18.1] |
| proportion | rice centre x,y / height / area | concept [0.476, 0.449, 0.338, 0.158] model [0.491, 0.461, 0.333, 0.162] | ± 0.08 of width | PASS |  |
| colour | water | concept #7F796C model #756E63 | dE <= 12, |dL| <= 10 | INFO | dE 4.4, dL -4.2, R,G,B % [-7.8, -8.9, -7.6] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.528, 0.53, 0.24, 0.056] model [0.48, 0.519, 0.227, 0.054] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. wall_lit: model #C2622A vs concept #BA7C46: fix hue/saturation (chroma concept 43, model 59). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
2. wall_dark: model #6C2F19 vs concept #855736: make it brighter (dL -13.8). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (lv2 r2; images ../full.png, ../close.png --bg raw)
- NOTE white blade streaks: cause is `render_asset.py --bg cream` keying (see r1 report), not the GTAO artefact: they vanish with `--bg raw` and the single blade is clean. No model fix needed.
- PASS  rice, wall and moss palette lifted toward the concept (see numbers above).
- PARTIAL outer tier: flat plate replaced by one soil body (two bevelled boxes) plus two rounded ridge boxes along the outer edge, moss tufts raised to 0.128. It still reads as a red plinth with straight faces; the half-round swept ridge, sloping channel side and one continuous soil body from the concept are NOT done.
- PASS  bridge: planks, gaps, knots (r1).
