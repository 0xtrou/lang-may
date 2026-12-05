# Baseline 3D cho mọi object M1a

> Chủ dự án 2026-12-05: "cần tăng số poly lên và làm baseline cho toàn bộ object luôn nha em". Quyết định D-019, thay trần tạm của D-017 và D-018.
> Baseline gồm ba thứ, áp cho mọi object 3D: **(1) ngân sách tam giác, (2) danh sách linh kiện, (3) thước đo chất lượng so với concept.**
> Mọi số là *(G)*. Phải đo ở scene spike 60 fps giữa M1a. Nếu spike không đạt: dừng sản xuất hàng loạt và hỏi chủ dự án; agent không tự hạ.
> UI (ASSET-039 đến 057) là ảnh 2D, không thuộc baseline này.

## 1. Ngân sách tam giác (LOD0)

| Nhóm | Asset | LOD0 | LOD1 | Ghi chú |
|---|---|---|---|---|
| Nhà ba gian lv1/lv2/lv3 | 001–003 | 40k / 50k / 60k | 40% | ngói đếm được từng viên, cột, cửa, hiên |
| Nền lô, sân, cổng | 004 | 30k | 40% | gạch sân là mảng, cổng có ngói |
| Lũy tre (mỗi đoạn mô-đun) | 005 | 15k | 30% | thân và cụm lá instance |
| Ô đất khoá / trống | 006, 007 | 5k / 6k | 50% | |
| Công trình lv1/lv2/lv3 | 008–031 | 30k / 40k / 50k | 35% | khóm, lá lặp lại thì dùng instance |
| Người chơi nam, nữ | 032, 058 | 15k | 6k | ≤ 60 xương; mặt và tay mượt |
| NPC con giáp | 033–036 | 15k | 6k | ≤ 60 xương |
| Gà mái | 037 | 5k | 2k | ≤ 25 xương |
| Cá | 038 | 3k | 1,2k | ≤ 12 xương |

**Trần cảnh** (sửa ADR-0003):
- **M1 một lô: ≤ 1,0 triệu tam giác trên màn.** Tính: 12 ô lv3 × 50k = 600k, nhà 60k, lô 30k, tre 45k, 5 nhân vật 75k, cộng dư.
- **M2 xóm: ≤ 1,5 triệu,** lô khác dùng LOD1 hoặc proxy.
- SetPass và draw call giữ như ADR-0003 (M1 ≤ 40 SetPass và ≤ 150 draw call), nhờ gộp mesh và instance.

Texture và vật liệu giữ như ADR-0003: 512 cho công trình, 1 vật liệu, không normal. Mức chi tiết mới nằm ở hình khối; texture chỉ là màu vẽ tay và AO.

## 2. Linh kiện dùng chung (kit)

Đường dẫn: `design/assets/models/forma/kit/`. Mỗi linh kiện dựng và duyệt riêng (forma-style-guide §8). Số tam giác là mức tham khảo cho mỗi bản.

| Linh kiện | Dùng cho | ~Tam giác |
|---|---|---|
| `kit_nen_banh_dat` | mọi ô, công trình | 1,5k |
| `kit_bo_dat_thang`, `kit_bo_dat_goc` (rêu thảm, thành cục đất) | ruộng lúa, ruộng màu, ao | 2k mỗi đoạn |
| `kit_cuc_dat` (3 biến thể) | thành bờ, nền | 150 |
| `kit_bui_co`, `kit_reu_tham`, `kit_cay_la_to` | bờ, sân, góc lô | 300–800 |
| `kit_mat_nuoc` (đáy bùn nhìn xuyên, gợn) | ruộng lúa, ao | 1k |
| `kit_la_lua`, `kit_khom_lua_xanh` (3), `kit_bong_lua_chin`, `kit_khom_lua_chin` | ruộng lúa, máy tuốt, ụ rơm | lá 60, khóm 600 |
| `kit_coc_tre`, `kit_doan_tre`, `kit_day_lat`, `kit_khop_buoc` | giàn mướp, chuồng gà, rào, lều, giá | 300–600 |
| `kit_van_go`, `kit_cot_go`, `kit_xa_go` | cầu ván, máy tuốt, cối xay, chuồng | 200–500 |
| `kit_ngoi_ta`, `kit_hang_ngoi`, `kit_bo_noc` | nhà, cổng, chuồng lv3 | viên 40 |
| `kit_gach_bat`, `kit_tuong_voi` | sân, tường, nhà | 100 mỗi viên hoặc mảng |
| `kit_mai_ra` | lều rạ, chuồng gà, cối xay lv3 | 2–4k |
| `kit_rom_bo`, `kit_u_rom` | ruộng lv3, máy tuốt | 1–3k |
| `kit_nong_nia`, `kit_ro_tre`, `kit_thung_go`, `kit_chum_vai` | đồ phụ (chỉ dùng khi spec ghi) | 400–1,2k |
| `kit_la_chuoi`, `kit_than_chuoi`, `kit_buong_chuoi` | vườn chuối | lá 150 |
| `kit_la_muop`, `kit_qua_muop`, `kit_hoa_muop`, `kit_day_leo` | giàn mướp | lá 80 |
| `kit_cay_ngo`, `kit_bap_ngo`, `kit_khom_khoai` | ruộng màu | 400–900 |
| `kit_la_sen`, `kit_hoa_sen`, `kit_beo` | ao lv3 | 100–600 |

## 3. Thước đo chất lượng (mỗi object)

1. Đặt ảnh model 45° cạnh ảnh concept cùng khung (`design/concept/m1a/<ten>.png`). Người xem phải thấy **cùng một vật**: bóng dáng, mật độ chi tiết, màu.
2. Đạt đủ 7 mục ở forma-style-guide §7.
3. Ghi số tam giác thực đo (gltf-transform), part, pivot vào task của object.
4. Mỗi nhóm có **một object mẫu được chủ dự án duyệt** làm chuẩn cho cả nhóm:

| Nhóm | Object mẫu |
|---|---|
| Ruộng | ruộng lúa lv1 |
| Cây cối | giàn mướp lv1 |
| Máy móc | máy tuốt lv1 |
| Chuồng trại | chuồng gà lv1 |
| Nhà | nhà lv1 |
| Nhân vật | Sửu |

## 4. Thứ tự làm

1. Linh kiện đất, bờ, nước, lúa → **ruộng lúa lv1** (mẫu nhóm Ruộng) → chủ dự án duyệt.
2. Linh kiện tre, gỗ, rạ → **giàn mướp lv1** và **máy tuốt lv1** → duyệt.
3. Linh kiện ngói, gạch, vôi → **nhà lv1**, nền lô, cổng → duyệt.
4. **Chuồng gà lv1**, ao lv1, ô đất khoá và trống → duyệt.
5. Các cấp còn lại của mọi công trình, lũy tre.
6. Nhân vật và vật nuôi. Chibi cần rig: dựng bằng Forma nếu được; nếu không đạt thì đề xuất cách khác cho chủ dự án (Tripo phải hỏi credit).
7. Scene spike: lắp 12 ô lv3, nhà và nhân vật, đo 60 fps trên máy tham chiếu, rồi chốt baseline (bỏ *(G)*).
