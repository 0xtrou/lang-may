# Review: struct_ganmuop_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 640,490 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 640,490 | info: 100,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.1948, 0.8648, 1.1519] | [1.195, 0.853, 1.152] ± 10% | PASS | diff % [-0.0, 1.2, -0.0] |
| mesh | materials | 32 | info | PASS | dat_c, dat_e, dat_e2, dat_m, day_m, gan_la, gan_m, hoa_kho, hoa_m, la_duoi, la_m0, la_m1 |
| silhouette | IoU after box alignment | 0.821 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.852 model 0.843 | ± 10% | PASS | -0.9% |
| palette | concept colour #C18853 (27%) | nearest model dE 6.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #825934 (21%) | nearest model dE 9.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #9EA145 (17%) | nearest model dE 11.8 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #5D6127 (15%) | nearest model dE 11.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #664D49 (11%) | nearest model dE 16.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E5B053 (9%) | nearest model dE 16.6 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | bamboo | concept #C28A4B model #C98D4C | dE <= 12, |dL| <= 10 | PASS | dE 2.5, dL +1.6, R,G,B % [3.5, 2.4, 1.3] |
| proportion | bamboo centre x,y / height / area | concept [0.558, 0.595, 0.617, 0.202] model [0.499, 0.634, 0.591, 0.273] | ± 0.08 of width | PASS |  |
| colour | leaf | concept #727D3D model #566B23 | dE <= 12, |dL| <= 10 | PASS | dE 10.0, dL -8.1, R,G,B % [-24.7, -14.5, -41.6] |
| proportion | leaf centre x,y / height / area | concept [0.476, 0.343, 0.393, 0.081] model [0.471, 0.289, 0.451, 0.136] | ± 0.08 of width | PASS |  |
| colour | soil | concept #976641 model #8D5C36 | dE <= 12, |dL| <= 10 | PASS | dE 4.0, dL -3.9, R,G,B % [-6.6, -9.6, -16.3] |
| proportion | soil centre x,y / height / area | concept [0.497, 0.659, 0.565, 0.208] model [0.513, 0.63, 0.549, 0.223] | ± 0.08 of width | PASS |  |
| colour | flower | concept #F7B62A model #FAB133 | dE <= 12, |dL| <= 10 | INFO | dE 5.5, dL -0.8, R,G,B % [1.2, -2.8, 21.4] (info only: small area, information only) |
| proportion | flower centre x,y / height / area | concept [0.558, 0.259, 0.189, 0.005] model [0.511, 0.353, 0.412, 0.002] | ± 0.08 of width | FAIL |  |

## Fix list (automatic)

1. flower: sits lower by 0.09, taller by 0.22 (fractions of plot width).

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (giàn mướp r9 = orchestrator r9 list; images ../full.png, ../close.png, r9/cmp.png)
1. PASS (partly) — vòng 820 cục viền đã bỏ. Mặt tấm phẳng tới mép; nhiễu ở mặt hông (đáy dịch 0,006) + 18 cục vụn chân + 220 vụn sát hông; rêu ở mép trên. GAP: vụn chân vẫn hơi giống sỏi rời ở cận cảnh.
2. PARTIAL — hoa: cánh elip 16 điểm, 3 hàng đỉnh, #F6C02E có tâm cam, nhuỵ tròn nhỏ, chấm đỏ lạ đã bỏ, to ×1,3; 2 hoa nâng lên tán trên. GAP: cận cảnh cánh vẫn còn mặt phẳng (faceted) ở bìa, chưa bo tròn như yêu cầu; chấm đỏ nhỏ còn thấy ở tâm hoa trái.
3. PASS — tán lá liên tục dọc nóc từ trái sang phải và rủ xuống hai mái; ~10 lá chuyển từ thanh dưới/đất lên nóc; 2 lá nằm trên đất đã xoá (còn 1–2 lá thấp sát thanh dưới bên phải, thuộc dây leo).
4. PASS — mướp (0,66, 0,76, 0,48), nhám 0,8; đầu hoa khô là nón nâu nhăn nhỏ, không còn bi cam.
5. PASS — IoU 0,821 (r8 0,800), cao/rộng −0,9%.
Còn FAIL tự động: proportion/flower (centre y 0,353 vs 0,259; area 0,002 vs 0,005): do 2 hoa nâng lên theo yêu cầu 2 nhưng 2 hoa còn lại thấp, nên trung tâm đi xuống; hoa là hạng mục INFO về diện tích. Lá: diện tích 0,136 vs 0,081 (PASS ±0,08 nhưng dày hơn concept).
Tam giác 640.490 (sàn 500k đạt).
