# TASK-A001 — Nhà ba gian lv1 (ASSET-001, mẫu nhóm Nhà)
Concept: `design/concept/m1a/env_nhabagian_vang_lv1.png`. Spec: `design/assets/specs/m1a-lo-nha-assets.md`. Build: `kit/assemble_nha.py` + `kit/build_nha.sh OUT YAW` (yaw 62).
Thông số: nền 1,60 x 0,96 (gạch + thềm), cao tổng ≈0,87 m, mái dốc 28 độ, ngói 9 hàng x 16 viên mỗi mái, cột 4 (2 to), cửa 3 đôi + 2 đơn, bậc 2.
## Nhật ký
- r1 (2026-12-05): 631.436 tam giác. IoU 0,869, cao/rộng +8,1% PASS, mái dE 5,9, vôi dE 6,9 PASS; FAIL: plaster proportion, brick_floor dE 13,1. GAP: ngói phẳng, gạch quá đều/sạch, cửa trong bóng, thiếu rêu. File `struct_nhabagian_lv1_v1.glb`.
- r1b (2026-12-05): same geometry, colours passed once (gamma refactor): dark share 25.6% -> 9.5%, mean S 0.773 -> 0.525, brick_floor dE 13.1 -> 11.7. File `struct_nhabagian_lv1_v1b.glb`.
- r2 (2026-12-05): 583.356 tam giác, colours = concept probe medians, roof lip, no fascia/rafters/barge, yaw 66, pitch 25, softer blotches, moss, irregular bricks. IoU 0,853, aspect +9,3% PASS; FAIL roof dE 13,8, plaster proportion. File `struct_nhabagian_lv1_v2.glb`. Open 2 rounds: C1 front wall plaster hidden, C2 gable width.
- Ghi chú log (2026-12-05, orchestrator): B đúng, double gamma gây tối r1 (dark 25,6% → 9,5% khi truyền màu sRGB một lần); rút lại lời rút.
- OPEN r3 (không build, dự án TẠM DỪNG chờ chủ duyệt): C1 tường mặt trước. Hướng (cần xác minh bằng concept_probe trước r3): hai gian đầu (cửa đơn trái/phải) là phòng kín, tường nằm TRƯỚC ở hàng cột hiên; chỉ 3 gian giữa là hiên lõm. Cửa đơn trái thấp hơn cửa đôi kề ≈50 px nên gian đó nhô ra. Sẽ bù diện tích vôi (0,052 vs 0,119) và dịch tâm x. C2 hồi trái ≈10% vs ≈16% (chưa probe). Mở từ r1: cờ.
