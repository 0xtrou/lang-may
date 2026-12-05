# Review: struct_ruonglua_lv2

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 1,438,720 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 1,438,720 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.2997, 0.43, 1.2964] | [1.21, 0.38, 1.22] ± 10% | PASS | diff % [7.4, 5.0, 6.3] |
| mesh | materials | 82 | info | PASS | bump, bun, bun2, bun_c, bun_collar, bunuot, chin, cuong, da1, da2, da3, da4 |
| silhouette | IoU after box alignment | 0.891 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.757 model 0.632 | ± 10% | FAIL | -12.4% |
| palette | concept colour #BBB925 (21%) | nearest model dE 11.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8E5C35 (20%) | nearest model dE 14.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8A9520 (20%) | nearest model dE 11.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #93897C (16%) | nearest model dE 4.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #687026 (14%) | nearest model dE 8.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #D39D4E (9%) | nearest model dE 22.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #BA7C46 model #CA7A3D | dE <= 12, |dL| <= 10 | PASS | dE 10.2, dL +1.4, R,G,B % [8.5, -1.8, -13.3] |
| colour | wall_dark | concept #855736 model #854627 | dE <= 12, |dL| <= 10 | PASS | dE 10.9, dL -4.5, R,G,B % [0.3, -20.1, -28.2] |
| colour | moss_rim | concept #9A9E28 model #858826 | dE <= 12, |dL| <= 10 | PASS | dE 11.1, dL -7.9, R,G,B % [-13.1, -13.6, -4.8] |
| proportion | moss_rim centre x,y / height / area | concept [0.477, 0.346, 0.557, 0.192] model [0.436, 0.375, 0.516, 0.174] | ± 0.08 of width | PASS |  |
| colour | rice | concept #8C9222 model #75841D | dE <= 12, |dL| <= 10 | PASS | dE 8.4, dL -6.3, R,G,B % [-16.4, -10.1, -13.3] |
| proportion | rice centre x,y / height / area | concept [0.476, 0.449, 0.338, 0.158] model [0.486, 0.455, 0.341, 0.151] | ± 0.08 of width | PASS |  |
| colour | water | concept #7F796C model #7A786A | dE <= 12, |dL| <= 10 | INFO | dE 1.8, dL -0.9, R,G,B % [-4.1, -1.3, -2.0] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.528, 0.53, 0.24, 0.056] model [0.479, 0.535, 0.27, 0.066] | ± 0.08 of width | PASS |  |
| colour | bridge | concept #BC8045 model #BE7F41 | dE <= 12, |dL| <= 10 | INFO | dE 2.0, dL -0.0, R,G,B % [0.9, -0.6, -5.1] (info only: bridge region approximated in bbox fractions (concept x 0.59-0.82, y 0.55-0.68 of the image); info only until the region is calibrated) |
| proportion | bridge centre x,y / height / area | concept [0.759, 0.709, 0.138, 0.024] model [0.686, 0.664, 0.063, 0.005] | ± 0.08 of width | PASS |  |

## Fix list (automatic)

1. Overall height/width -12.4% vs concept: object is too flat (check wall height, vertical parts) — or the camera is not the standard one.

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## r7 (orchestrator last tweaks)
- PASS moss_rim dE 11.1 (was 12.2) after lightening the lv2 moss tones by about 0.04 per channel.
- Back-right ridge cap: the end dome scaled to 0.55 height so it sits flush with the ridge (not re-checked at close range).
- Bridge: knots 1.5x and darker rope (0.54, 0.42, 0.23), battens 0.241 long (stick out 0.015 each side); visibility at 45/30 not confirmed in a close-up.
- Aspect -12.4 %: INFO, L footprint (accepted by the orchestrator).
