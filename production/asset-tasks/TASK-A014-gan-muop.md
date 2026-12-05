# TASK-A014: Giàn mướp `gan_muop` lv1, model 3D (mẫu nhóm Cây cối)

> Trạng thái: **In progress** (r1) · Ngày: 2026-12-05 · Milestone: M1a · Spec gốc: ASSET-014 (`design/assets/specs/m1a-cong-trinh-assets.md`) · Quy trình: `.claude/skills/forma-asset-pipeline/SKILL.md` (D-023)
> Mẫu nhóm Cây cối: chủ dự án duyệt trước khi dựng lv2, lv3 và các cây khác.

## 1. Vai trò
Giàn tre thấp hình chữ A, dây mướp bò lên, vài hoa vàng, hai quả mướp xanh dài. NPC phụ trách: Hợi. Nằm gọn trong chân ô 1,0 × 1,0 (cùng chân ruộng lúa).

## 2. Concept và đo (`design/concept/m1a/struct_ganmuop_lv1.png`, 1254 px)
Đo theo tỉ lệ bề rộng ô W (cạnh đáy ô trong ảnh ≈ 1168 px):

| Phần | Số đo |
|---|---|
| Hộp bao cả vật (kể cả ô đất) | cao/rộng 0,85 (review_asset đo 0,852) |
| Hai đầu giàn | mỗi đầu hai cọc tre chéo nhau ở đỉnh, đầu cọc cắt phẳng, dây lạt buộc chéo ở chỗ giao |
| Thanh ngang | 3 thanh mỗi mái, tre vàng nối hai đầu, buộc dây lạt ở mỗi chỗ giao; thanh nóc trên chỗ giao |
| Quả mướp | 2 quả, dài ≈ 0,15 W, rộng ≈ 0,07 W, treo dưới thanh giữa, đầu cuống có hoa khô |
| Hoa | 3 hoa vàng 5 cánh, đường kính ≈ 0,05 W |
| Lá | 5 thuỳ tròn, rộng ≈ 0,10–0,15 W, xanh đậm nhạt xen, dày ở mái trước |
| Dây leo | thân mảnh xoắn lên cọc, vài tua cuốn xoắn |
| Ô đất | tấm vuông bo góc, đất nâu, rêu ở mép, vài mầm cỏ non |

Màu mẫu (hex, đo bằng review_asset, vùng lớn): tre `#C28A4B`, lá `#727D3D`, đất `#976641`, hoa `#F7B62A`.

## 3. Linh kiện (kit_lib.py)
`kit_doan_tre`, `kit_khop_buoc`, `kit_la_muop`, `kit_qua_muop`, `kit_hoa_muop`, `kit_day_leo` (baseline-3d §2). Ráp: `design/assets/models/forma/kit/assemble_ganmuop.py`. Cọc cây chéo 2 đầu, 3 thanh ngang x 2 mái, nóc, dây buộc, 26 lá, 3 hoa, 2 quả, 4 tua cuốn, 6 bụi cỏ non, 48 cụm rêu mép, 38 cục đất.

## 4. Ngân sách
`tri_max` = 100.000 (baseline-3d §1, công trình lv1 bản nguồn). Thực tế r1: 19.864 tam giác.

## 5. Nhật ký
- r1 (2026-12-05): dựng khung A (HALF 0,30, cao 0,60), 3 thanh ngang, 26 lá, 3 hoa, 2 quả mướp treo ở mái sau. review_asset: FAIL, IoU 0,672, cao/rộng 0,769 vs 0,852 PASS, màu bamboo dE 21,7, leaf 13,9, soil 19,5. File: `design/assets/models/forma/struct_ganmuop_lv1_v1.forma/.glb`, review `design/assets/models/forma/review/struct_ganmuop_lv1/r1/`.
- r2 (2026-12-05, D-024): triangles 201.508 (sàn 100k đạt). Quay khung 90 độ, tre có đốt phình, dây buộc xoắn thật, lá cong có gân nổi, quả mướp 10 gân, hoa 5 cánh cong, tua cuốn xoắn, đất bo tròn có sỏi và rêu. review_asset: FAIL (IoU 0,728, cao/rộng -11,8%, soil dE 12,4; bamboo 11,8 và leaf 9,6 PASS). File: `struct_ganmuop_lv1_v2.forma/.glb`, review `design/assets/models/forma/review/struct_ganmuop_lv1/r2/`.
- r3 (2026-12-05, D-024): 231.038 tam giác. bamboo dE 8,1, leaf 11,0, soil 8,8 PASS; IoU 0,714 FAIL, cao/rộng 0,744 vs 0,852. Quả mướp cho `ready_overlay` đã có nhóm riêng. File `struct_ganmuop_lv1_v3.forma/.glb`, review `design/assets/models/forma/review/struct_ganmuop_lv1/r3/`.
- r4 (2026-12-05, D-025): 631.197 tam giác (sàn 500k đạt). Ridge 16,2 độ trên màn hình (đo bằng cảnh hiệu chuẩn). bamboo dE 6,3, leaf 11,0, soil 8,0 PASS; IoU 0,78 FAIL. File `struct_ganmuop_lv1_v4.forma/.glb`, review `design/assets/models/forma/review/struct_ganmuop_lv1/r4/`.
- r5 (2026-12-05, D-025): 580.388 tam giác. Bỏ vòng cục đất viền, khung chữ A xoè rộng hơn (0,31 x 0,54), quả mướp dài mảnh, hoa x1,45, lá tối hơn. review: IoU 0,785 FAIL; bamboo 6,1, leaf 10,6, soil 7,9 PASS. File `struct_ganmuop_lv1_v5.forma/.glb`, review `design/assets/models/forma/review/struct_ganmuop_lv1/r5/`.
- r7 (2026-12-05): 755.230 tam giác. Khung nhân đúng số đo concept (x1,5 dọc trục, x1,25 cao), lá hướng lên 25 độ. review: IoU 0,828, cao/rộng 0,846 PASS; leaf dE 14,0 FAIL. File `struct_ganmuop_lv1_v7.forma/.glb`.
- r9 (2026-12-05): 640.490 tam giác. Bỏ vòng cục viền: mặt phẳng, nhiễu ở hông + vụn chân, rêu mép. Hoa elip 16 điểm, #F6C02E tâm cam, ×1,3, 2 hoa lên tán; tán lá liên tục dọc nóc; mướp (0,66, 0,76, 0,48) nhám 0,8, đầu hoa khô nón nâu. IoU 0,821 PASS, cao/rộng −0,9% PASS, màu bamboo/leaf/soil PASS; FAIL: proportion hoa (info). Còn: cánh hoa vẫn faceted. File `struct_ganmuop_lv1_v9.glb`.
- r10 (2026-12-05): 999.029 tam giác. Hoa thay bằng Tripo `ganmuop-hoa-v1` (hd v3.1, triangle, 150k, texture 2K, 1 lần sinh, cắt mảnh thừa), 3 bản trên mái trước. IoU 0,824 PASS. Mô đất = mảng nắng, giữ nguyên (orchestrator). Còn FAIL: proportion/flower (đo cả pixel cam khác). File `struct_ganmuop_lv1_v10.glb`, build `kit/build_ganmuop_tripo.py` + `kit/merge_glb_multi.py`.
- r10 cập nhật (2026-12-05): bỏ mảnh rời của hoa, 986.168 tam giác, review_asset cho gate:false hiện INFO có lý do; Automatic verdict PASS. TRẠNG THÁI: chờ owner duyệt (mẫu nhóm Cây cối).
- Duyệt (2026-12-05): chủ dự án duyệt giàn mướp lv1 r10 ("Oke anh thấy ok"), D-026: approved by owner, D-026.
