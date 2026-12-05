# Linh kiện Tripo cho ruộng lúa (D-021)

> **Cập nhật 2026-12-05:** chủ dự án nhắn thẳng cho phiên cloud: "dùng forma đi em". Ruộng lúa tiếp tục làm bằng Forma. Các GLB Tripo ở đây chỉ dùng **tham khảo hình dáng**, không đưa vào bản lắp. Tám lượt sinh đã gửi trước khi có tin này.

Cách làm kết hợp, quyết định 2026-12-05 sau báo cáo Forma #21:

- **Giữ Forma:** khung ruộng, gồm tường đá ráp, nền, đáy bùn với mặt nước, và bố cục 7×7.
- **Dùng Tripo:** các linh kiện hữu cơ mà Forma không làm mượt được, gồm khóm lúa xanh (3 kiểu), khóm lúa chín, rêu, cây lá to và cọc tre.

## Cấu hình sinh

| Thông số | Giá trị |
|---|---|
| Model | Tripo HD v3.1-20260211 |
| Texture | standard 2K, delight |
| Lưới khóm lúa và các phần hữu cơ | tam giác, face_limit 20000 (mức tối thiểu của HD dạng tam giác) |
| Lưới viên đá thử | quad, face_limit 800 |
| Ảnh nguồn | `design/concept/m1a/tripo_src/` (nhánh `claude/m1a-review-assets`) |

GLB tải về có nén meshopt. Khi ráp phải:

- gỡ nén meshopt;
- giảm khóm lúa còn khoảng 1–1,5k tam giác mỗi khóm, để 49 khóm vào được bản nguồn khoảng 100k;
- gộp texture thành atlas 512.

## Bảng linh kiện

| Linh kiện | Task | Kết quả |
|---|---|---|
| khom_lua_xanh_a | 01a24613-2fbb | Đạt: dáng xòe kiểu bình hoa, lá cong rủ, đúng concept |
| da_rap_1 (quad) | 01a24613-4513 | Dùng được nhưng nhẵn và cam đậm; **giữ đá Forma** vì tường đá Forma đã đạt |
| khom_lua_xanh_b | 01a24616-69e7 | đang chạy |
| khom_lua_xanh_c | 01a24616-8bdb | đang chạy |
| khom_lua_chin | 01a24616-96cd | đang chạy |
| reu_tham | 01a24616-a340 | đang chạy |
| cay_la_to | 01a24616-bb3a | đang chạy |
| coc_tre | 01a24616-c78d | đang chạy |

Đã dùng 8 lượt sinh, dưới ngưỡng 20 lượt phải báo trước theo D-021.
