# Kế hoạch dự phòng Tripo cho linh kiện ruộng lúa (D-021, forma-style-guide §11)

Chưa chạy Tripo, chưa tiêu credit. Chờ orchestrator báo chuyển phương án. Ảnh nguồn sinh bằng Solo Engineer (miễn phí), nền kem trơn, một vật, góc 3/4, không chữ. Ảnh chỉ dùng nội bộ.

| Linh kiện | Ảnh nguồn (`design/concept/m1a/tripo_src/`) | `family` | `face_limit` | Ghi chú |
|---|---|---|---|---|
| Khóm lúa xanh, biến thể 1 | `khom_lua_xanh_a.png` | hd | 2.500 | 11 lá, gốc cắt phẳng |
| Khóm lúa xanh, biến thể 2 | `khom_lua_xanh_b.png` | hd | 3.000 | 13 lá, một lá rủ lệch |
| Khóm lúa xanh, biến thể 3 | `khom_lua_xanh_c.png` | hd | 2.000 | 9 lá, xoè hơn |
| Khóm lúa chín | `khom_lua_chin.png` | hd | 3.000 | bông trĩu có chuỗi hạt |
| Viên đá ráp (3 biến thể) | `da_rap_1.png`, `da_rap_2.png`, `da_rap_3.png` | hd | 600 / 800 / 500 | mỗi ảnh một viên |
| Cụm rêu thảm | `reu_tham.png` | hd | 1.500 | búi 16 lá nhỏ |
| Cây lá to bản tròn | `cay_la_to.png` | hd | 1.500 | 5 lá |
| Cọc tre có dây lạt | `coc_tre.png` | hd | 2.000 | 2 đốt |

Đáy bùn và mặt nước vẫn dựng bằng Forma (`kit_mat_nuoc`). Mỗi linh kiện một `idempotency_key` cố định, không gửi lại để thử lại. Không dùng Smart Mesh. Ráp bằng Python hoặc Blender: 1 đơn vị = 1 m, pivot ở gốc, Y-up, atlas 512, một vật liệu cho công trình.

## Dự phòng Tripo cho bù nhìn và gàu sòng (chuẩn bị sau Forma r4, CHƯA chạy, CHƯA tiêu credit)

Điều kiện chạy: orchestrator báo (forma-style-guide §11, D-021). Mỗi linh kiện một ảnh nguồn, cắt từ concept (không sinh mới, không tốn gì):

| Linh kiện | Ảnh nguồn | Ghi chú |
|---|---|---|
| bù nhìn | `design/concept/m1a/tripo_src/bu_nhin_crop.png` (cắt từ struct_ruonglua_lv3.png) | nền còn lúa, cần cắt sạch hoặc làm nền trơn trước khi gửi |
| gàu sòng | `design/concept/m1a/tripo_src/gau_song_crop.png` (cắt từ struct_ruonglua_lv2.png) | nền có nước và bờ, cần làm nền trơn |

Thông số: bản HD (`family: hd`, v3.1-20260211), texture bật, `face_limit` bù nhìn 3k, gàu sòng 2k, một `idempotency_key` cố định cho mỗi linh kiện (`ruong-bunhin-v1`, `ruong-gau-v1`). Chuẩn hoá sau khi sinh: 1 đơn vị = 1 m, pivot ở gốc, Y-up, gỡ meshopt bằng skill `blender-cli`; bù nhìn cao ~0,30, gàu sòng dài ~0,26; một material, atlas 512.
Ước credit: chưa biết giá theo gói; hai mô hình HD có texture, mỗi mô hình một lần sinh, không sinh lại. Cần orchestrator xác nhận con số hoặc mức trần trước khi chạy. Không in URL đã ký hay upload grant.

## Đã chạy: hoa mướp (2026-12-05, orchestrator duyệt, D-021)
`ganmuop-hoa-v1`: ảnh `design/concept/m1a/tripo_src/hoa_muop_clean.png`, hd v3.1-20260211, triangle, face_limit 150000, texture standard (2K), 1 lần sinh, 0 retry. Task `01a24701-f5b1-79fa-bd17-f9250fb7eba5`, kết quả 149.428 tam giác (`tripo/ganmuop_hoa_v1.glb`, bản cắt `ganmuop_hoa_v1_clean.glb`). Credit: MCP không trả số credit (tham khảo: 1 lượt HD có texture); tổng số lượt Tripo đã dùng cho dự án: bù nhìn 1, gàu sòng 1, hoa mướp 1 = 3.
