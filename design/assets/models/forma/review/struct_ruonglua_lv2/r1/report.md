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
| silhouette | box height / width | concept 0.757 model 0.661 | ± 10% | PASS | -9.5% |
| palette | concept colour #BBB925 (21%) | nearest model dE 14.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8E5C35 (20%) | nearest model dE 20.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8A9520 (20%) | nearest model dE 10.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #93897C (16%) | nearest model dE 3.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #687026 (14%) | nearest model dE 15.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #D39D4E (9%) | nearest model dE 22.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #BA7C46 model #C87531 | dE <= 12, |dL| <= 10 | FAIL | dE 14.0, dL -0.0, R,G,B % [7.6, -5.5, -30.4] |
| colour | wall_dark | concept #855736 model #81431E | dE <= 12, |dL| <= 10 | FAIL | dE 12.3, dL -5.7, R,G,B % [-2.8, -22.6, -44.7] |
| colour | moss_rim | concept #9A9E28 model #7E8624 | dE <= 12, |dL| <= 10 | FAIL | dE 12.3, dL -9.1, R,G,B % [-18.2, -14.8, -9.3] |
| proportion | moss_rim centre x,y / height / area | concept [0.477, 0.346, 0.557, 0.192] model [0.434, 0.354, 0.516, 0.161] | ± 0.08 of width | PASS |  |
| colour | rice | concept #8C9222 model #667F1B | dE <= 12, |dL| <= 10 | FAIL | dE 13.2, dL -8.8, R,G,B % [-27.0, -13.2, -20.7] |
| proportion | rice centre x,y / height / area | concept [0.476, 0.449, 0.338, 0.158] model [0.492, 0.46, 0.33, 0.16] | ± 0.08 of width | PASS |  |
| colour | water | concept #7F796C model #756F64 | dE <= 12, |dL| <= 10 | INFO | dE 4.4, dL -4.1, R,G,B % [-7.9, -8.6, -7.1] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.528, 0.53, 0.24, 0.056] model [0.479, 0.525, 0.271, 0.056] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. wall_lit: model #C87531 vs concept #BA7C46: fix hue/saturation (chroma concept 43, model 57). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
2. wall_dark: model #81431E vs concept #855736: fix hue/saturation (chroma concept 31, model 41). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
3. moss_rim: model #7E8624 vs concept #9A9E28: fix hue/saturation (chroma concept 59, model 51). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.
4. rice: model #667F1B vs concept #8C9222: fix hue/saturation (chroma concept 57, model 53). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (lv2 r1 on orchestrator list; images ../full.png, ../close.png, rendered with --bg raw)

DIAGNOSIS of the white speckle streaks on lv2/lv3 blades: NOT geometry, NOT normals, NOT specular, NOT the gradient. A single lv2 blade rendered alone is clean. Raising blade thickness 0.0008 to 0.0022 and darkening the palette did not change it. The streaks vanish with `render_asset.py --bg raw`: `--bg cream` replaces every pixel within 26 (sum of |dRGB|) of the corner background colour, and the lit crease and edge pixels of bright blades land inside that tolerance, so they are overwritten with cream. lv1 is darker and unaffected. Fix: do not key by colour distance; either flood-fill the background from the image border (connected region only) or use `--bg raw`. All lv2/lv3 close-ups since the new blades were wrongly keyed; images in this round use --bg raw. The full.png used for review_asset is rendered with the default keying (needed by the review script).
- PASS  1 blades clean in --bg raw close-up (no streaks).
- PASS  2 bridge: 6 planks with 0.004 gaps, random height +-2 mm and twist +-2 deg, 2 battens stick out 0.01 past the deck, 4 corner knots, deck 0.27 x 0.176 (0.25 W x 0.15 W), light tan (0.80, 0.68, 0.48) resting on both banks. FAIL: still reads orange-tan next to the bank; no concept colour class measured for the bridge.
- FAIL  3 outer tier: not rebuilt (still a flat plate with rounded top); the half-round ridge + single soil body build is not done.
- FAIL  4 rice colour: dE 13.2, dL -8.8 (as expected, the model is darker and greener than the concept). Wall dE 14.0/12.3 and moss dE 12.3 also FAIL for lv2.
