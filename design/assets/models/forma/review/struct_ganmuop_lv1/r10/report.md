# Review: struct_ganmuop_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 999,029 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 999,029 | info: 100,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.1948, 0.8648, 1.1519] | [1.195, 0.853, 1.152] ± 10% | PASS | diff % [-0.0, 1.2, -0.0] |
| mesh | materials | 31 | info | PASS | dat_c, dat_e, dat_e2, dat_m, day_m, gan_la, gan_m, hoa_kho, la_duoi, la_m0, la_m1, lua10a |
| silhouette | IoU after box alignment | 0.824 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.852 model 0.841 | ± 10% | PASS | -1.0% |
| palette | concept colour #C18853 (27%) | nearest model dE 9.5 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 13.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 13.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 20.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 13.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 12.9 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #C88D4C | dE <= 12, |dL| <= 10 | PASS | dE 2.1, dL +1.3, R,G,B % [3.0, 1.9, 1.4] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.498, 0.641, 0.584, 0.264] | ± 0.08 of width | PASS |  |
| colour | leaf | concept #727D3D model #586E24 | dE <= 12, |dL| <= 10 | PASS | dE 9.5, dL -7.1, R,G,B % [-22.6, -12.5, -40.2] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.47, 0.29, 0.46, 0.135] | ± 0.08 of width | PASS |  |
| colour | soil | concept #976641 model #8C5C36 | dE <= 12, |dL| <= 10 | PASS | dE 4.0, dL -3.9, R,G,B % [-6.7, -9.6, -16.2] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.514, 0.63, 0.543, 0.222] | ± 0.08 of width | PASS |  |
| colour | flower | concept #F7B62A model #EBB32C | dE <= 12, |dL| <= 10 | INFO | dE 4.9, dL -2.0, R,G,B % [-4.8, -1.6, 5.1] (info only: small area, information only) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.439, 0.388, 0.411, 0.003] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. flower: sits lower by 0.13, shifted left by 0.12, taller by 0.22 (fractions of plot width).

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
1. Hoa = Tripo (SKILL rule 6): 1 lần sinh `ganmuop-hoa-v1` (hd v3.1-20260211, triangle, face_limit 150k, texture 2K), ảnh nguồn là hoa cắt sạch từ concept (`tripo_src/hoa_muop_clean.png`). Bản gốc 149.428 tam giác có 1 mảnh cuống/lá viền răng cưa thừa phía dưới, đã cắt các tam giác dưới mặt phẳng y<-0,06 (`ganmuop_hoa_v1_clean.glb`, 123.561 tam giác); còn vài mảnh nhỏ li ti. Đặt 3 bản (khớp 3 hoa của concept; bản thứ 4 thấp bên trái bỏ) trên mái trước, mặt hoa theo pháp tuyến mái (nghiêng 65,7 độ), xoay tự quay và scale ±12%, đường kính ≈0,12 m. Cánh bo tròn, gân cánh, nhuỵ tròn, gradient vàng→cam: PASS. Chấm đỏ: hết.
2. Mô đất/dốc: orchestrator xác nhận là mảng nắng trên tấm, giữ nguyên: PASS (không đổi).
3. Số tam giác 999.029 (sàn 500k đạt); IoU 0,824 PASS; màu hoa dE 4,9 (INFO).
Còn FAIL tự động: proportion/flower (model [0,439, 0,388, 0,411, 0,003] vs concept [0,558, 0,259, 0,189, 0,005]); số không đổi khi bỏ hoa thứ 4 nên chỉ số này có vẻ đo cả pixel cam khác (đầu quả khô, đất), không do hoa Tripo.
GAP: tiêu 1 lượt Tripo (hết hạn mức), credit không hiện trong MCP.
