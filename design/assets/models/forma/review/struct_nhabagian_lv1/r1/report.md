# Review: struct_nhabagian_lv1

**Automatic verdict: FAIL** (FAIL > NOT ASSESSED > PASS)

| Group | Check | Value | Threshold | Verdict | Note |
|---|---|---|---|---|---|
| mesh | triangles (source floor, D-025) | 631,436 | >= 500,000 | PASS |  |
| mesh | pivot at ground | min y -0.0018 | |min y| <= 0.01 m | PASS |  |
| mesh | size m (x, y-up, z) | [1.6067, 0.8707, 1.8966] | [1.607, 0.891, 1.897] ± 10% | PASS | diff % [-0.0, -2.0, -0.0] |
| mesh | materials | 31 | info | PASS | blot0, blot1, blot2, brick0, brick1, brick2, deck, door, doorframe, doorpanel, doorrail, floor0 |
| silhouette | IoU after box alignment | 0.869 | >= 0.8 | PASS |  |
| silhouette | box height / width | concept 0.542 model 0.623 | ± 10% | PASS | +8.1% |
| palette | concept colour #E67640 (24%) | nearest model dE 6.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #B65D35 (19%) | nearest model dE 9.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #8D552B (17%) | nearest model dE 16.7 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #613822 (16%) | nearest model dE 18.1 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #DB9F49 (16%) | nearest model dE 10.4 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| palette | concept colour #C39972 (8%) | nearest model dE 19.2 | info (dE <= 10 good, > 20 wrong hue) | PASS |  |
| colour | roof | concept #C05F33 model #B65025 | dE <= 12, |dL| <= 10 | PASS | dE 6.0, dL -4.6, R,G,B % [-4.8, -15.9, -25.6] |
| proportion | roof centre x,y / height / area | concept [0.541, 0.248, 0.209, 0.285] model [0.527, 0.276, 0.206, 0.223] | ± 0.08 of width | PASS |  |
| colour | plaster | concept #D79E48 model #D59E3E | dE <= 12, |dL| <= 10 | PASS | dE 4.5, dL -0.2, R,G,B % [-0.8, 0.3, -13.7] |
| proportion | plaster centre x,y / height / area | concept [0.441, 0.563, 0.255, 0.119] model [0.299, 0.572, 0.212, 0.036] | ± 0.08 of width | FAIL |  |
| colour | brick_floor | concept #C16C43 model #D06633 | dE <= 12, |dL| <= 10 | FAIL | dE 13.1, dL +1.0, R,G,B % [8.2, -4.9, -24.0] |
| proportion | brick_floor centre x,y / height / area | concept [0.549, 0.807, 0.156, 0.148] model [0.512, 0.808, 0.153, 0.173] | ± 0.08 of width | PASS |  |
| colour | door_wood | concept #5B331D model #591F18 | dE <= 12, |dL| <= 10 | INFO | dE 12.0, dL -5.2, R,G,B % [-2.6, -39.7, -18.6] (info only: doors sit in eave shadow in the model; info until the shadow level is matched) |
| proportion | door_wood centre x,y / height / area | concept [0.571, 0.55, 0.179, 0.083] model [0.546, 0.565, 0.202, 0.028] | ± 0.08 of width | INFO | info only (PASS if gated): doors sit in eave shadow in the model; info until the shadow level is matched |

## Fix list (automatic)

1. plaster: shifted left by 0.14 (fractions of plot width).
2. brick_floor: model #D06633 vs concept #C16C43: fix hue/saturation (chroma concept 48, model 61). Edit the sRGB value in kit_lib (mat() converts to linear), never the viewer.

## Visual checklist (reviewer fills; each line PASS / FAIL + reason)

- [ ] Silhouette reads as the same object as the concept at the 45° camera: NOT ASSESSED
- [ ] Every concept part present (list missing ones as fixes): NOT ASSESSED
- [ ] No floating or detached parts (roofs, hats, discs, leaves): NOT ASSESSED
- [ ] Parts face the right way (baskets open side up, roofs pitched down): NOT ASSESSED
- [ ] Detail density matches (no bare flat areas the concept fills): NOT ASSESSED
- [ ] Era check: nothing outside material-bible 199x rules: NOT ASSESSED
- [ ] Kit reuse: repeated parts come from kit_lib, not re-modelled: NOT ASSESSED

Images: cmp.png, overlay.png, silhouette.png, palette.png

## Visual checklist (nhà ba gian lv1 r1; images ../full.png, ../close.png, r1/cmp.png)
Tam giác 631.436 (sàn 500k đạt). File `struct_nhabagian_lv1_v1.glb`, build `kit/build_nha.sh OUT 62` (assemble_nha.py + yaw_glb.py, yaw 62 độ để thấy hồi trái + mặt trước như concept).
1. Bố cục: hồi trái, mặt trước dài, thềm gạch có 2 bậc giữa, 4 cột trên chân tảng đá, 3 cửa đôi + 2 cửa đơn ở chái, mái 2 nước, nóc ngói úp: PASS về bố cục; IoU 0,869, cao/rộng +8,1% PASS.
2. Mái ngói: 2 mặt × 9 hàng × 16 viên, mỗi viên cong lòng máng có đầu tròn, xen kẽ 4 màu, nóc úp nửa tròn có gờ, rêu thưa ở hàng thấp: PARTIAL. GAP: viên còn phẳng, thiếu gờ cuộn mũi hài và dày mép như concept; khe tối giữa các viên hơi to; rêu mép ngói quá ít.
3. Móng gạch 5 hàng, tường gạch chân 3 hàng, sàn gạch lát vuông 4 hàng, bậc thềm: PASS về cấu trúc. GAP: gạch quá đều và sạch, màu cam hơn concept (brick_floor dE 13,1, FAIL nhẹ), thiếu rêu chân tường.
4. Tường vôi vàng: PASS màu (dE 6,9), nhưng tường mặt trước chủ yếu bị cửa che và nằm trong bóng mái nên plaster proportion FAIL (tâm 0,30 vs 0,44, diện tích 0,036 vs 0,119). Vết loang vôi là mảng tròn trơn, chưa giống loang concept.
5. Cửa: khung + 2 cánh + 6 ô nổi + nẹp, tay nắm: có, nhưng nằm trong bóng nên tối; concept cửa lộ rõ ô nổi.
6. Thiếu so với concept: consol (rường) chạm ở 4 chỗ đã có dạng đơn giản; chân cột có rêu: chưa.
Tự động: FAIL (plaster proportion, brick_floor colour); PASS: tam giác, pivot, IoU, aspect, mái dE 5,9, plaster dE 6,9.
