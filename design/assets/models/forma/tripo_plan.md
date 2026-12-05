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
