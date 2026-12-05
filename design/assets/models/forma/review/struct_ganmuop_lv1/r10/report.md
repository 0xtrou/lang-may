# Review: struct_ganmuop_lv1

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 986,168 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 986,168 | info: 100,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.1948, 0.8648, 1.1519] | [1.195, 0.853, 1.152] ± 10% | PASS | diff % [-0.0, 1.2, -0.0] |
| mesh | materials | 31 | info | PASS | dat_c, dat_e, dat_e2, dat_m, day_m, gan_la, gan_m, hoa_kho, la_duoi, la_m0, la_m1, lua10a |
| silhouette | IoU after box alignment | 0.824 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.852 model 0.842 | ± 10% | PASS | -1.0% |
| palette | concept colour #C18853 (27%) | nearest model dE 4.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 12.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 13.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 22.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 15.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 4.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #C88D4C | dE <= 12, |dL| <= 10 | PASS | dE 2.0, dL +1.3, R,G,B % [2.9, 1.9, 1.5] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.498, 0.64, 0.582, 0.268] | ± 0.08 of width | PASS |  |
| colour | leaf | concept #727D3D model #586D24 | dE <= 12, |dL| <= 10 | PASS | dE 9.6, dL -7.2, R,G,B % [-22.7, -12.7, -40.4] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.471, 0.291, 0.46, 0.135] | ± 0.08 of width | PASS |  |
| colour | soil | concept #976641 model #8D5C36 | dE <= 12, |dL| <= 10 | PASS | dE 3.9, dL -3.8, R,G,B % [-6.4, -9.4, -16.0] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.513, 0.63, 0.543, 0.224] | ± 0.08 of width | PASS |  |
| colour | flower | concept #F7B62A model #EAB42C | dE <= 12, |dL| <= 10 | INFO | dE 5.4, dL -1.9, R,G,B % [-5.2, -1.3, 5.3] (info only: class mask also catches dried gourd tips/soil; flower dE 4.9 PASS (owner-orchestrator r10)) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.549, 0.282, 0.222, 0.002] | ± 0.08 of width | INFO | info only (PASS if gated): class mask also catches dried gourd tips/soil; flower dE 4.9 PASS (owner-orchestrator r10) |

## Fix list (automatic)

(none)

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (giàn mướp r10 = orchestrator r10 list; images ../full.png, ../close.png, r10/cmp.png)
1. Hoa = Tripo (SKILL rule 6): 1 lần sinh `ganmuop-hoa-v1` (hd v3.1-20260211, triangle, face_limit 150k, texture 2K), ảnh nguồn là hoa cắt sạch từ concept. Bản gốc 149.428 tam giác; cắt phần cuống/lá răng cưa thừa phía dưới (y<-0,06) và bỏ các mảnh rời nhỏ: 119.274 tam giác (`ganmuop_hoa_v1_clean.glb`). 3 bản (khớp 3 hoa concept) trên mái trước, mặt hoa theo pháp tuyến mái, xoay/scale ±12%, đường kính ≈0,12 m. Cánh bo tròn có gân, nhuỵ tròn, gradient vàng→cam, hết chấm đỏ: PASS.
2. Mô đất/dốc: mảng nắng trên tấm (orchestrator xác nhận), giữ nguyên.
3. Tam giác 986.168 (sàn 500k đạt); IoU 0,824 PASS; flower proportion INFO (0,551/0,284/0,223 vs 0,558/0,259/0,189, PASS nếu gate); màu hoa dE 5,5 INFO. Automatic verdict: PASS.
GAP: lượt đo trước (cùng số khi 4 hoa và 3 hoa) chưa rõ nguyên nhân; lượt này dùng file mới.
