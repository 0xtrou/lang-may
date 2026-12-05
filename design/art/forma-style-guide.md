# Hướng dẫn phong cách dựng model bằng Forma

> Dùng cho mọi model dựng bằng code (Forma) trong «Làng Mây». Bổ sung art bible §3 (khối mềm như đồ chơi), §4 (bảng màu), §8 và ADR-0003 (ngân sách).
> Nguồn: chủ dự án 2026-12-05 xem bản nháp ruộng lúa, nhận xét: "gen thô quá… cozy, 3d, mượt, tươi sáng, chứ không thô và nhọn cứng thế này".
> Trạng thái: Draft. Cập nhật sau khi chủ dự án duyệt mẫu ruộng lúa đầu tiên.

## 1. Cảm giác cần đạt

Cozy, đồ chơi gỗ sơn hoặc đất nặn, mượt, tươi sáng, ấm. Nhìn vào phải muốn chạm. Không có chi tiết nào nhọn, sắc hay gãy khúc.

**Phép thử trước khi gửi:** đặt ảnh chụp model cạnh ảnh concept cùng góc 45°. Nếu model trông "kỹ thuật", "CAD", "low-poly mảnh vụn" hơn ảnh concept thì chưa đạt.

## 2. Hình khối: luật cứng

1. **Không có đỉnh nhọn.** Cấm `cone(r, 0, …)` và cấm `r1` nhỏ hơn 40% `r0`. Lá, cỏ, bông lúa phải có **đầu tròn**: dùng loft hoặc sweep có đầu bo, hoặc capsule (cyl cộng hai sphere), hoặc `subsurf`.
2. **Bo mọi cạnh.**
   - Bán kính bevel ≥ 8% cạnh ngắn nhất của khối, `segs ≥ 3`. Khối lớn như nền và bờ dùng `bevel(all|vertical|top_rim, …, segs=3–4)`, sau đó `smooth(angle=40)`.
   - Cạnh trên của bờ phải **phồng như gối**, không vát phẳng 45°.
3. **Bề mặt mượt.**
   - Gọi `smooth()` cho mọi part hữu cơ (cỏ, lá, đất, rơm).
   - Chỉ dùng `flat()` cho đồ gỗ đẽo nếu cố ý.
   - Khối tròn dùng `subsurf(levels=1)` nếu ngân sách cho phép.
4. **Đầy đặn, không mảnh.**
   - Lá rộng ≥ 0,25 lần dài và hơi phồng, không dẹt như giấy.
   - Không part nào dày dưới 0,012 m: mỏng hơn sẽ nhấp nháy ở zoom mặc định.
5. **Chi tiết to, đếm được, ít.** Kém mà to vẫn hơn nhiều mà vụn. Ví dụ ruộng lv1 chỉ cần 9–16 khóm lúa to và rõ, không cần 36 khóm nhỏ.
6. **Hữu cơ, không lưới máy.** Khóm, cỏ, đá lệch vị trí ±15%, xoay ngẫu nhiên, cao thấp ±20%, nhưng vẫn đọc ra hàng lối (lúa cấy thẳng hàng).
7. **Tỉ lệ đồ chơi:**
   - nền đất dày 10–12% cạnh ô;
   - bờ cao, bè, rộng 12–14% cạnh ô;
   - cọc và trụ to gấp đôi tỉ lệ thật.
8. **Không có vật thừa trong bản giao.** Điểm `fx_anchor` là empty hoặc node rỗng, không phải khối màu. Không để lại khối debug màu hồng hay tím.

## 3. Màu: tươi sáng, ấm, ít mảng

- **Bão hoà vừa đến cao, sáng.** Tránh xanh rêu sẫm và xám.
- **Mỗi part một màu chính,** cộng tối đa một màu phụ (dải tối ở gốc hoặc sáng ở ngọn) bằng part con hoặc vertex colour.

| Vật | Màu chính | Màu phụ |
|---|---|---|
| Lúa non | `#8DB84A` (art bible §4) | ngọn sáng `#B5D86A`, gốc `#6F9440` |
| Lúa chín | `#E2B23A` | hạt `#F0C85A` |
| Cỏ bờ | `#9CC45A` (sáng hơn lúa để tách bờ) | mặt trên `#B2D46E` |
| Đất nền | `#B9764A` (nâu đỏ sáng, ấm) | đáy `#8A5B3C` |
| Bùn đáy ruộng | `#7D5A3E` | — |
| Nước ruộng | `#9FD3D0` (ngọc nhạt, sáng); alpha 0,55–0,7, roughness 0,05 | ven bờ `#C9E8DF` |
| Tre | `#D9B26A` | đốt `#B88B45` |
| Rơm | `#E8C26A` | — |
| Gỗ | `#8A5A3A` | — |

- Không dùng đen thuần; bóng để renderer lo.
- Roughness 0,6–0,9 cho mọi thứ trừ nước. Metallic 0.

## 4. Công thức từng thành phần

- **Nền ô ("bánh đất"):**
  - `box(1.0, 1.0, 0.11) | bevel(vertical, 0.10, segs=4) | bevel(top_rim, 0.035, segs=3) | smooth()`.
  - Góc tròn rộng, mặt trên hơi phồng.
- **Bờ ruộng:**
  - Vòng bờ bằng `loft` hoặc `sweep` một tiết diện **hình bán nguyệt**, rộng 0,12, cao 0,06, chạy theo hình vuông bo góc. Cách khác: hộp ngoài trừ hộp trong, rồi bevel rim lớn `segs ≥ 3` cộng `smooth()`.
  - Mép trong và mép ngoài đều tròn.
- **Khóm lúa:**
  - 5–7 lá; mỗi lá là `sweep` hoặc `loft` tiết diện elip dẹt (rộng 0,018, dày 0,008), cong ra ngoài theo đường cong, **đầu bo tròn**.
  - Gốc khóm là khối tròn nhỏ chụm lại; cao 0,14–0,18.
  - Dùng `inst()` để mọi khóm chung một mesh.
- **Bông lúa chín** (`ready_overlay`): chuỗi 5–7 hạt elip nối dọc một cuống cong rũ xuống; 1–2 bông mỗi khóm; màu §3.
- **Cỏ trên bờ:** búi tròn kiểu "đám mây" (3 sphere dẹt chồng nhau) hoặc lá ngắn đầu tròn. Không dùng lá nhọn dựng đứng.
- **Nước:** tấm phẳng rất mỏng, góc bo theo lòng ruộng, nằm thấp hơn mép bờ 0,02. Có thể thêm 2–3 vệt sáng elip `#EAF7F3` nổi trên mặt để gợi phản chiếu.
- **Cọc tre:**
  - Thân `cyl(segs ≥ 10)`, đầu trên bo tròn.
  - Đốt là `torus` nhỏ phồng ra, không phải đĩa phẳng.
  - Cắm hơi nghiêng 3–5°; dây buộc là torus màu rơm.
- **Đá, đất vụn (nếu có):** sphere dẹt `smooth`, nhóm 2–3 viên.

## 5. Ngân sách và kỹ thuật (D-017)

- **Chỉ dùng hình khối thật.** Lá lúa, cỏ, bông chín, cục đất, rêu đều là mesh, không dùng thẻ alpha. Chủ dự án đã từ chối hướng lai, 2026-12-05.
- Ngân sách công trình lv1, lv2, lv3: theo `design/assets/baseline-3d.md` (D-019): **bản nguồn 100.000 / 130.000 / 160.000 tam giác** (D-020; runtime giảm lưới, xem baseline-3d §1). Dùng đủ ngân sách để giống concept:
  - lá cong mảnh có ngọn tròn (loft hoặc revolve đủ cạnh);
  - bờ rậm cỏ, thành đất có cục đất và đá tròn;
  - mặt nước có gợn nhẹ;
  - 25–36 khóm như concept.
- Dùng `inst()` cho khóm lặp lại để GPU instancing. Đạt độ giống concept trước, sau đó mới tối ưu.
- Đo tam giác sau khi export GLB bằng `npx gltf-transform inspect`, không dùng số F của Forma.
- LOD1 khoảng 35% cho ô xa camera.
- Pivot ở tâm chân ô, z = 0. Tách part theo TASK của từng asset.

## 6. Cách chụp xem trước (để đánh giá đúng)

Dùng `design/assets/models/forma/preview_view.html` (three.js), nâng cấp như sau:

| Mục | Cài đặt |
|---|---|
| Tone mapping | `ACESFilmic`, exposure khoảng 1,1 |
| Ánh sáng chính | ấm, khoảng 5000K (`#FFF1D6`), góc cao 45°, cường độ 2,5, có bóng: `PCFSoftShadowMap`, bán kính mềm |
| Ánh sáng nền | `HemisphereLight` trời `#DDEBFF`, đất `#C9A27A`, cường độ 1,2 (bóng hơi xanh tím, art bible §2) |
| Nền | `#F3E7C9` |
| Bóng đổ | tấm sàn nhận bóng, mờ |
| Kích thước ảnh | 1200 × 900; góc 45° là ảnh chính, cộng 3 góc phụ |

Renderer của Forma (`--render`) chỉ để kiểm hình học, không dùng để chấm thẩm mỹ.

## 7. Bảng chấm trước khi gửi (mỗi mục đạt hoặc chưa)

1. Không có đỉnh nhọn hay cạnh sắc nào nhìn thấy ở góc 45°.
2. Màu sáng, ấm, giống ảnh concept; không xám, không tối.
3. Bóng dáng đọc được ở 64 px.
4. Chi tiết to, ít, có nhịp (hàng lúa thẳng nhưng không máy móc).
5. Trong ngân sách tam giác.
6. Không có khối debug, không có chữ.
7. Đặt cạnh ảnh concept: model trông "cozy" ngang hoặc hơn ảnh concept.

## 8. Dựng theo linh kiện rồi lắp ráp (chủ dự án 2026-12-05)

Chủ dự án: "tách từng object luôn đi em, bờ đất, cây gỗ, từng cọng lúa,... rồi sau đó gộp lại".

1. **Thư viện linh kiện** ở `design/assets/models/forma/kit/`:
   - mỗi linh kiện một file `kit_<ten>.forma`, cùng `.glb` và một ảnh xem trước 45° đặt cạnh crop tương ứng của ảnh concept;
   - mỗi linh kiện đứng riêng, pivot ở gốc (chỗ chạm đất).
2. **Linh kiện cho ruộng lúa** (dùng lại cho công trình khác):
   - Đất và nền: `kit_nen_banh_dat`, `kit_bo_dat_thang` (đoạn bờ thẳng), `kit_bo_dat_goc` (góc bờ bo), `kit_cuc_dat`, `kit_da_tron`.
   - Nước và cỏ: `kit_mat_nuoc`, `kit_bui_co`.
   - Lúa:
     - `kit_la_lua`: một cọng, có 3 biến thể cong;
     - `kit_khom_lua_xanh`: 3 biến thể, ghép từ `kit_la_lua`;
     - `kit_bong_lua_chin`: chuỗi hạt trên cuống cong;
     - `kit_khom_lua_chin`.
   - Tre và gỗ: `kit_coc_tre`, `kit_doan_tre`, `kit_day_lat`, `kit_van_go`.
   - Đồ lv2–lv3: `kit_cau_van`, `kit_gau_tre`, `kit_leu_ra`, `kit_u_rom`, `kit_bu_nhin`.
3. **Duyệt từng linh kiện trước khi lắp:**
   - Mỗi linh kiện phải đạt §2–§3 ở cỡ cận cảnh.
   - Linh kiện lá lúa, khóm lúa, bờ đất gửi chủ dự án duyệt trước, vì chúng quyết định độ giống concept.
4. **Lắp ráp:**
   - `struct_<id>_lvN.forma` chỉ gồm lệnh `load` hoặc `inst` linh kiện cộng biến đổi vị trí, không dựng hình mới;
   - cấp cao hơn dùng lại linh kiện của cấp thấp và thêm linh kiện.
5. **Khi xuất cho engine:**
   - gộp các linh kiện tĩnh của một công trình thành một mesh, một vật liệu (ADR-0003: 1 vật liệu, ít draw call);
   - khóm lúa lặp lại để dạng instance;
   - các part theo TASK (`base`, `rice_green`, `ready_overlay`, `fx_anchor`) vẫn tách riêng.
6. **Đặt tên và tái dùng:** linh kiện dùng chung cho mọi công trình. Ví dụ `kit_coc_tre` và `kit_doan_tre` dùng lại cho giàn mướp, chuồng gà, hàng rào. Sửa một linh kiện thì mọi công trình dùng nó đổi theo.
