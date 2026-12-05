# Review: struct_ruonglua_lv3

**Automatic verdict: PASS** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 3,165,354 | >= 500,000 | PASS |  |
| mesh | triangles vs old ceiling | 3,165,354 | info: 400,000 | INFO | D-024: source is not trimmed to a ceiling |
| mesh | pivot at ground | min y 0.0 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.1334, 0.699, 1.1136] | [1.08, 0.64, 1.08] ± 10% | PASS | diff % [4.9, 5.9, 3.1] |
| mesh | materials | 72 | info | PASS | bump, bun, bun2, bun_collar, bunuot, chin, cuong, da1, da2, da3, da4, dat_san |
| silhouette | IoU after box alignment | 0.83 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.907 model 0.746 | ± 10% | INFO | -16.1% info only (FAIL if gated): pending owner (lv3 rice height); INFO per orchestrator 2026-12-05 |
| palette | concept colour #857C14 (25%) | nearest model dE 8.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0BF26 (20%) | nearest model dE 8.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #E0A219 (20%) | nearest model dE 16.0 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #774F34 (16%) | nearest model dE 17.3 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C68142 (15%) | nearest model dE 13.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | wall_lit | concept #D58E43 model #C17937 | dE <= 12, |dL| <= 10 | PASS | dE 8.4, dL -7.5, R,G,B % [-9.3, -14.6, -17.3] |
| colour | wall_dark | concept #805335 model #74441F | dE <= 12, |dL| <= 10 | PASS | dE 7.9, dL -5.8, R,G,B % [-9.3, -18.2, -40.5] |
| colour | moss_rim | concept #A0911A model #9A8E23 | dE <= 12, |dL| <= 10 | INFO | dE 4.3, dL -1.3, R,G,B % [-3.4, -2.1, 31.6] (info only: r12: rim is bare soil per orchestrator; class mask mostly catches rice leaves outside the centre) |
| proportion | moss_rim centre x,y / height / area | concept [0.456, 0.461, 0.623, 0.128] model [0.299, 0.406, 0.579, 0.051] | ± 0.08 of width | INFO | info only (FAIL if gated): r12: rim is bare soil per orchestrator; class mask mostly catches rice leaves outside the centre |
| colour | rice | concept #BA9A16 model #B09226 | dE <= 12, |dL| <= 10 | PASS | dE 8.4, dL -3.1, R,G,B % [-5.3, -5.4, 70.6] |
| proportion | rice centre x,y / height / area | concept [0.493, 0.517, 0.382, 0.216] model [0.481, 0.5, 0.39, 0.176] | ± 0.08 of width | PASS |  |
| colour | water | concept #92755B model #635D51 | dE <= 12, |dL| <= 10 | INFO | dE 17.5, dL -11.6, R,G,B % [-31.9, -20.5, -10.8] (info only: water is a URP shader in game (D-022)) |
| proportion | water centre x,y / height / area | concept [0.578, 0.383, 0.428, 0.003] model [0.51, 0.495, 0.405, 0.011] | ± 0.08 of width | INFO | info only (FAIL if gated): water is a URP shader in game (D-022) |
| colour | hut | concept #D99B4A model #D9A14A | dE <= 12, |dL| <= 10 | INFO | dE 3.8, dL +1.5, R,G,B % [0.2, 3.8, -0.2] (info only: concept roof region x 0.66-0.92, y 0.11-0.24 of the image (median #F1AB53) used as bbox fractions; info until calibrated) |
| proportion | hut centre x,y / height / area | concept [0.767, 0.165, 0.099, 0.017] model [0.681, 0.231, 0.015, 0.001] | ± 0.08 of width | INFO | info only (FAIL if gated): concept roof region x 0.66-0.92, y 0.11-0.24 of the image (median #F1AB53) used as bbox fractions; info until calibrated |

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

## Visual checklist (ruộng lúa lv3 r12; images ../full.png, ../close.png, r12/cmp.png; lv2 close ../../struct_ruonglua_lv2/close_r12.png)
Tam giác 3.165.354 (sàn 500k đạt), file `struct_ruonglua_lv3_v4.glb`, build `kit/build_ruong_tripo.sh 3`.
1. Đống rơm cao (`kit_dong_rom`): cao ≈0,34 m ≈ ngang nóc lều (nóc ≈0,47 tuyệt đối), đáy rộng ≈0,52× cao, 4 tầng bậc thang có tua rơm rủ 2 lớp, đai dây trên cổ, búi rơm đứng trên đỉnh: PASS về chiều cao/số tầng. GAP: tua rơm ở mép tầng còn ngắn và tối, nhìn cận cảnh giống vảy khía hơn là tua dày; chưa dùng thêm lớp tua lớn.
2. Mái lều: dải lợp dày 0,018 (trước 0,010), tua mép 130/ bên dài 0,058: PASS (dày, mép xơ). GAP: vẫn là dải scalloped, chưa có lớp rơm xù bao quanh như concept.
3. Khoảng trống 0,08 trước sân đất (hut_zone y>0,02) và khóm cạnh sân thấp 30% (khóm 5 phần tử, tai theo chiều cao): PASS. GAP: dải trống lộ lớp nước xanh xám, concept là đất/lúa.
4. Viền bờ: đất trần (0,74, 0,60, 0,46), bỏ tua rêu rủ, ~6 chùm rêu mỗi cạnh (N=8): PASS. Đất viền màu đỏ cam hơn concept một chút.
5. Lớp hut chuyển sang bbox fractions (đã có): INFO; aspect −16,1% INFO "pending owner (lv3 rice height)" (review_asset có `aspect_gate:false`); moss_rim proportion INFO vì viền không còn rêu theo yêu cầu.
Tự động: PASS, IoU 0,830. lv2 dựng lại bằng kit mới: 1.438.720 tam giác, giống bản đã duyệt; close_r12.png là cận cảnh lv2 sau segs. lv1 không đổi (674.972).
