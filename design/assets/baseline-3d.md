# Baseline 3D cho mọi object M1a

> Chủ dự án 2026-12-05: "cần tăng số poly lên và làm baseline cho toàn bộ object luôn nha em". Quyết định D-019, thay trần tạm của D-017 và D-018.
> Baseline gồm ba thứ, áp cho mọi object 3D: **(1) ngân sách tam giác, (2) danh sách linh kiện, (3) thước đo chất lượng so với concept.**
> Bản nguồn theo D-020; runtime *(G)*. Mọi số runtime là *(G)*. Phải đo ở scene spike 60 fps giữa M1a. Nếu spike không đạt: dừng sản xuất hàng loạt và hỏi chủ dự án; agent không tự hạ.
> UI (ASSET-039 đến 057) là ảnh 2D, không thuộc baseline này.

## 1. Ngân sách tam giác (D-020)

> **D-025 (chủ dự án, 2026-12-05):** "anh muốn tăng lên 500k poly luôn. vì art hiện tại quá xấu." **Sàn bản nguồn của mọi object nâng lên 500.000 tam giác**, áp cho cả các bản đã duyệt (ruộng lúa lv1–3 phải làm lại cho đủ). Thay mức sàn 100k của D-024; các quy tắc khác của D-024 giữ nguyên.

> **D-024 (chủ dự án, 2026-12-05):** "không giảm số poly nữa, tất cả phải 100k min em nhé". **Mọi object bản nguồn tối thiểu 100.000 tam giác.** Số trong cột "Bản nguồn" từ nay là **mức sàn**, không phải trần. Agent không cắt chi tiết để vừa ngân sách. Phần tam giác dư dùng cho hình khối thật (độ cong lá, gân, đốt tre, dây buộc, tua rơm), không dùng thẻ phẳng. Linh kiện sinh bằng Tripo dùng chế độ tam giác, không đặt `face_limit` thấp. Bản runtime chỉ giảm lưới sau scene spike 60 fps, và do chủ dự án quyết.

Chủ dự án 2026-12-05: "vẫn chưa được. thử 100k poly đi em. lập mức baseline luôn nhé". Từ D-020 tách hai mức:

- **Bản nguồn (baseline chất lượng):** dựng ở mức này cho giống concept. Đây là chuẩn để chủ dự án duyệt.
- **Bản chạy trong game (runtime):** giảm lưới (`decimate` QEM của Forma, hoặc Blender) từ bản nguồn. Số cụ thể chốt sau scene spike 60 fps. Mục tiêu tạm: LOD0 runtime khoảng 30% bản nguồn, LOD1 khoảng 10%.

| Nhóm | Asset | Bản nguồn | Runtime LOD0 *(G)* | Runtime LOD1 *(G)* | Ghi chú |
|---|---|---|---|---|---|
| Công trình lv1 / lv2 / lv3 | 008–031 | **100k / 130k / 160k** | 30k / 40k / 50k | 10k / 13k / 16k | khóm, lá lặp lại dùng instance |
| Nhà ba gian lv1 / lv2 / lv3 | 001–003 | 130k / 160k / 200k | 40k / 50k / 60k | 13k / 16k / 20k | ngói đếm được từng viên |
| Nền lô, sân, cổng | 004 | 100k | 30k | 10k | |
| Lũy tre (mỗi đoạn) | 005 | 50k | 15k | 5k | |
| Ô đất khoá / trống | 006, 007 | 15k / 20k | 5k / 6k | 2k | |
| Người chơi nam, nữ | 032, 058 | 50k | 15k | 6k | ≤ 60 xương; rig làm trên bản runtime |
| NPC con giáp | 033–036 | 50k | 15k | 6k | ≤ 60 xương |
| Gà mái / cá | 037 / 038 | 15k / 10k | 5k / 3k | 2k / 1,2k | |

**Trần cảnh runtime** (ADR-0003 Amendment D-019, giữ nguyên): M1 1,0 triệu, M2 1,5 triệu tam giác *(G)*. Nếu spike cho thấy máy tham chiếu chịu được nhiều hơn, chủ dự án có thể nâng runtime gần bản nguồn hơn. Agent không tự nâng hay hạ.

**Quy tắc giảm lưới:**
- Giữ bóng dáng và các chi tiết đọc được ở góc 45°.
- Bỏ tam giác ở mặt khuất (đáy, mặt trong) trước.
- Lá dưới 4 đoạn thì cho phép thay bằng bản lá ít đoạn của linh kiện, không decimate tự động.
- So ảnh runtime với ảnh bản nguồn cùng góc. Mất độ giống thì trả lại.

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
| Ruộng | ruộng lúa lv1: **đã duyệt** (D-022, Forma #32, 168k bản nguồn) |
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
