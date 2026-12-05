# TASK-A001 — Nhà ba gian lv1 (ASSET-001, mẫu nhóm Nhà)
Concept: `design/concept/m1a/env_nhabagian_vang_lv1.png`. Spec: `design/assets/specs/m1a-lo-nha-assets.md`. Build: `kit/assemble_nha.py` + `kit/build_nha.sh OUT YAW` (yaw 62).
Thông số: nền 1,60 x 0,96 (gạch + thềm), cao tổng ≈0,87 m, mái dốc 28 độ, ngói 9 hàng x 16 viên mỗi mái, cột 4 (2 to), cửa 3 đôi + 2 đơn, bậc 2.
## Nhật ký
- r1 (2026-12-05): 631.436 tam giác. IoU 0,869, cao/rộng +8,1% PASS, mái dE 5,9, vôi dE 6,9 PASS; FAIL: plaster proportion, brick_floor dE 13,1. GAP: ngói phẳng, gạch quá đều/sạch, cửa trong bóng, thiếu rêu. File `struct_nhabagian_lv1_v1.glb`.
