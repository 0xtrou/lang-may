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
7. **Trụ nằm ngang:** trong Forma, `cyl(axis="x")` hoặc `axis="y"` bỏ qua toạ độ z của `at` và lấy `z0` làm độ cao. Nếu quên, xà, thanh mái, tay bù nhìn rơi xuống sát đất (lỗi mái lều "lơ lửng" ở ruộng lv3, vòng 1 D-023). Luôn dùng `hcyl()` trong `kit_lib.py`, hàm này đặt `z0 = z - bán kính`.

## 9. Bờ ruộng "đá ráp" (chủ dự án 2026-12-05)

Chủ dự án duyệt bản 100k ("được rồi đó"), nhưng bờ phải làm "theo dạng đá ráp lại, cho giống ảnh reference" (`design/concept/m1a/struct_ruonglua_lv1.png`).

**Concept có:** thành bờ là một bức tường thấp xếp khan bằng các viên đất đá tròn. Mặt tường thẳng, hơi nghiêng vào trong, không bậc. Viên xếp so le như xây gạch, khe giữa các viên tối. Nóc bờ là đất có rêu phủ thành từng búi, rêu rủ xuống phần trên của tường. Còn thấy mép trên của nhiều viên đá.

**Bản 100k đang sai:**
1. Cục đất xếp thành 3 vành bậc thang chồng lên nhau, vành dưới loe ra, nhìn như bánh tầng hay ruộng bậc thang.
2. Mỗi vành là một dải liên tục các mặt lục giác, góc cạnh, cùng cỡ, cùng màu.
3. Nóc bờ là tấm xanh liền.
4. Lá quạt nhọn phủ kín bờ, che hết thành.

### Linh kiện `kit_da_rap` (viên đá hoặc cục đất)

- **Dáng:** viên cuội dẹt bo tròn, giống cái gối nhỏ.
  - Dựng bằng `box` bevel bán kính khoảng 40% cạnh ngắn, `segs ≥ 4`, rồi `smooth(angle=60)`. Hoặc dùng `sphere` scale (1,4 : 1 : 0,75).
  - Không thấy cạnh lục giác ở góc 45°.
- **Cỡ:** dài 0,05–0,09 m, cao 0,035–0,05 m, sâu 0,04–0,06 m. 5 biến thể khác tỉ lệ; mỗi viên xoay ngẫu nhiên ±8° và nghiêng ±5°.
- **Màu** (mỗi viên một tông, ngẫu nhiên):
  - cam đất `#C98A4E`, `#D49A5A`, `#B97A44`, `#C2824C`;
  - mặt trên sáng hơn khoảng 12% (`#E0A565`);
  - không dùng đá xám.
- **Tam giác:** khoảng 120–180 mỗi viên.

### Cách xếp tường

1. **Lõi tối:** một khối bờ bo tròn màu nâu sẫm `#6B4127` nằm phía sau các viên, để khe giữa các viên đọc thành bóng tối.
2. **Mặt ngoài:**
   - 2 hàng viên so le kiểu "chạy mạch": hàng trên lệch nửa viên so với hàng dưới;
   - khe giữa các viên 3–6 mm;
   - mặt tường **phẳng thẳng một mặt**, nghiêng vào trong 6–8°, không có bậc, không loe ở chân;
   - ở góc thêm vài viên nhỏ chêm cho kín.
3. **Mặt trong (phía nước):** 1 hàng viên nhỏ hơn khoảng 70%, xuống tới mặt nước; chân viên chìm 1 cm dưới nước.
4. **Góc:** các viên chạy theo cung bo bán kính khoảng 0,08 m, viên ở góc hơi hình nêm. Không có khối vuông ở góc.
5. **Chân tường:** ngồi trên `kit_nen_banh_dat` mỏng, mép nền thò ra 1–2 cm, không loe thành vành.

### Nóc bờ và rêu

- **Nóc bờ:** đất bo tròn màu `#A86A3C`, rộng khoảng 0,10 m.
- **Rêu (`kit_reu_tham`):**
  - búi gồm 12–20 lá nhỏ răng cưa hoặc lá thon xếp quạt;
  - 3 tông vàng xanh: `#9CC45A`, `#B5D86A`, `#7FA845`.
- **Rải rêu:**
  - phủ khoảng 70% chiều dài nóc, thành từng cụm, có chỗ hở thấy đất;
  - mép ngoài rủ xuống che khoảng 1/3 hàng đá trên, không che hàng dưới;
  - để lộ mép trên của khoảng 50% số viên hàng trên.
- **Cây lá to** (`kit_cay_la_to`, lá tròn bản rộng):
  - 4–6 cây rải ở mép ngoài, nhất là gần góc;
  - không dùng lá quạt nhọn dài phủ kín.
- Riêng góc có cọc tre: một búi rêu to hơn quanh chân cọc.

### Ngân sách (bản nguồn ≤ 100k cho cả lv1)

| Phần | Cách tính | Tam giác |
|---|---|---|
| Viên đá | khoảng 220 viên × 150 | ~33k |
| Rêu và lá | | ~15k |
| Lúa | 49 khóm | ~45–50k |
| Nước, nền, cọc | | ~3k |

Nếu vượt thì giảm số lá mỗi khóm trước, không giảm số viên đá.

## 10. Khóm lúa và bố cục trong ruộng (chủ dự án 2026-12-05: "agent design lúa sai luôn rồi")

So sánh `preview_kit/compare_concept_green_ready.png` và `kit/preview/kit_khom_lua_xanh_vs_concept.png` với concept.

### Đang sai
1. **Khóm khép kín thành bó.** Mỗi khóm chỉ có 3–4 bản lá rộng, phẳng, dựng đứng sát nhau như một cột. Đầu lá bị cắt nhọn và gãy góc, trông như lá cờ chứ không phải lúa.
2. **Không xòe.** Concept có hình chiếc bình hoặc đài phun nước: gốc hẹp, lá tỏa ra, lá ngoài cong xuống. Bản hiện tại thẳng đứng.
3. **Quá cao và quá dày.** Lúa che kín ruộng, không thấy nước. Thảm cỏ xanh của bờ lấn vào gần hết lòng ruộng.
4. **Lá phẳng 2 mặt, một màu.** Không có nếp gấp ở gân giữa, không chuyển màu từ gốc lên ngọn.

### Cần làm (`kit_la_lua`)
- **Lá thon dài:** dài 0,10–0,16, rộng tối đa 0,008–0,012 ở khoảng 1/3 từ gốc, thon dần tới ngọn.
- **Đầu lá tròn mềm**, không nhọn sắc (luật §2). Dùng sweep với profile thu nhỏ còn khoảng 15% ở đầu, rồi bo tròn.
- **Nếp gấp chữ V ở gân giữa**, góc khoảng 140°. Profile 3 điểm là đủ để lá có sáng tối hai nửa.
- **Cong theo đường bezier:** gốc gần thẳng đứng, uốn ra ngoài, ngọn rủ xuống. Có 3 mức cong:
  - thẳng: lệch ngọn khoảng 10°;
  - vừa: khoảng 35°;
  - rủ: khoảng 60°, ngọn chúc xuống thấp hơn điểm cao nhất của lá.
- Lá hơi xoắn 10–20° dọc chiều dài.
- **Màu theo vertex colour dọc chiều dài lá:**
  - gốc `#4E8A2A`;
  - giữa `#7DBA3A`;
  - ngọn `#C9DE5E` (vàng chanh nhạt, đúng ánh nắng trong concept).
- Khoảng 8–14 đoạn dọc lá, khoảng 50–110 tam giác mỗi lá.

### Cần làm (`kit_khom_lua_xanh`, 3 biến thể)
- **Số lá:** 9–13 lá mỗi khóm.
  - 2–3 lá giữa thẳng và cao nhất.
  - 4–5 lá vòng giữa cong vừa.
  - 3–5 lá ngoài rủ.
  - Lá xoay đều quanh trục (góc vàng ≈137,5°), lệch ngẫu nhiên ±15°.
- **Gốc:** chụm hẹp, đường kính 0,015–0,02, cắm **xuống dưới mặt nước khoảng 0,02** (xem `water-reference.md` §2). Ở chỗ thân cắt mặt nước không có đế, không có đĩa.
- **Hình dáng tổng:**
  - cao 0,13–0,17 so với mặt nước;
  - độ xòe ở đỉnh khoảng 0,8 lần chiều cao;
  - bóng dáng là hình chiếc quạt hay bình hoa, không phải cột.
- **Ba biến thể khác nhau** về số lá, độ cao và một lá rủ hẳn sang một bên. Khi đặt mỗi khóm xoay ngẫu nhiên và scale 0,9–1,1.

### Bố cục trong ruộng lv1
- **Lòng ruộng:** nước chiếm khoảng 80% bề rộng. Mặt bờ (rêu, đất) chỉ rộng khoảng 10% mỗi bên. Không phủ thảm xanh vào lòng ruộng.
- **Lưới khóm:**
  - 7×7 thẳng hàng theo cạnh ruộng; khoảng cách đều, lệch ngẫu nhiên ±10% để không cứng.
  - Khoảng cách giữa hai khóm khoảng 1,2–1,4 lần độ xòe của khóm, để **giữa các khóm luôn thấy nước và bùn** (khoảng 50% diện tích lòng ruộng nhìn thấy nước ở góc 45°).
- **Trên bờ:** chỉ có rêu và 4–6 cây lá tròn to (§9). Không đặt khóm lá nhọn cao kiểu dứa hay dương xỉ ở góc.
- **Trạng thái chín (`kit_bong_lua_chin`):**
  - Bông cong trĩu xuống từ giữa khóm; hạt là chuỗi hạt bầu dục nhỏ, màu vàng rơm `#E2B550` → `#C9973A`.
  - Lá ở trạng thái chín ngả vàng xanh.
  - Không dùng vòng hạt tròn to như chuỗi hạt cườm.

### Ngân sách
49 khóm × khoảng 11 lá × khoảng 80 tam giác ≈ 43k, nằm trong mức "Lúa ~45–50k" của §9.

### Kiểm tra trước khi gửi
1. Chụp riêng một khóm, góc ngang và góc 45°, đặt cạnh crop concept. Phải thấy bóng dáng xòe kiểu bình hoa.
2. Chụp ruộng ở góc 45°. Giữa các khóm phải thấy nước và bùn; lúa không che kín ruộng.
3. Chụp cận một gốc lúa để thấy gốc chìm dưới nước.

## 11. Dự phòng: Tripo sinh từng phần, agent ráp và rig (D-021)

Quy trình này chỉ áp dụng khi lượt Forma kế tiếp không đạt §7, §9, §10 và `water-reference.md` §4. Orchestrator là người quyết định chuyển sang Tripo.

### 1. Ảnh nguồn cho từng linh kiện
- Mỗi linh kiện một ảnh: cắt từ concept `design/concept/m1a/`, hoặc sinh bằng Solo Engineer (miễn phí).
- Yêu cầu ảnh:
  - một vật duy nhất, nền trơn sáng;
  - góc 3/4, ánh sáng đều;
  - đúng màu §3; không có chữ.
- Linh kiện cho ruộng lúa:
  - khóm lúa xanh (3 biến thể) và khóm lúa chín;
  - viên đá ráp (3–5 biến thể);
  - cụm rêu thảm, cây lá tròn to;
  - cọc tre có dây lạt.
- Đáy bùn và mặt nước vẫn dựng bằng Forma, theo water-reference §2, vì đó là mặt phẳng đơn giản.

### 2. Sinh bằng Tripo
- Dùng bản **HD** (`family: hd`, ví dụ `v3.1-20260211`). Không dùng Smart Mesh Nexus v2: bản đó đã cho kết quả xấu (TASK-A008 §11).
- Bật texture, khai báo `face_limit` rõ ràng cho từng linh kiện:

  | Linh kiện | face_limit |
  |---|---|
  | Khóm lúa | 1,5–3k |
  | Viên đá | 500–800 |
  | Cụm rêu | 1–2k |
  | Cọc | khoảng 2k |

- Một `idempotency_key` cố định cho mỗi linh kiện. Không gửi lại để "thử lại miễn phí".
- **Phiên cloud không có công cụ Tripo:** chuẩn bị ảnh và bảng thông số, gửi cho orchestrator để orchestrator chạy. Có công cụ thì tự chạy và ghi credit đã dùng.
- Không in URL đã ký hay upload grant.

### 3. Ráp
- Chuẩn hoá từng linh kiện:
  - 1 đơn vị = 1 m;
  - pivot ở gốc;
  - Y-up;
  - gỡ meshopt bằng skill `blender-cli`.
- Ráp bằng Python hoặc Blender headless theo bố cục §9 và §10 (lưới 7×7, xoay và scale ngẫu nhiên).
- Gộp texture thành một atlas 512, một material cho mỗi công trình (ADR-0003).

### 4. Rig
- **Công trình** (ruộng lúa):
  - Gió lay do shader xử lý, dùng vertex colour R làm mặt nạ gió.
  - Các clip `build`, `harvest`, `upgrade_pop`… (TASK-A008) dùng transform của các nhóm `base` / `rice_green` / `ready_overlay`.
  - Chỉ thêm xương (một chuỗi 2–3 xương mỗi khóm) khi clip cần uốn khóm lúa.
- **Nhân vật và vật nuôi:**
  - Dùng `tripo_rig_model` hoặc Blender, tối đa 60 xương.
  - Gộp rig với các clip đã retarget thành một GLB (skill `blender-cli`).

### 5. Duyệt
Duyệt như bản Forma:
- ảnh 45° đặt cạnh concept;
- 7 mục ở §7;
- số tam giác bản nguồn và runtime theo `design/assets/baseline-3d.md`.

## 12. Khớp ảnh mục tiêu của chủ dự án (2026-12-05, sau báo cáo #22)

Ảnh mục tiêu là `design/concept/m1a/struct_ruonglua_lv1_target_owner.webp`. Chủ dự án nói: "vẫn chưa được. anh muốn hình như thế này". Từ giờ, ảnh này là thước đo duy nhất cho ruộng lúa lv1.

| # | Ảnh mục tiêu | Bản #22 đang làm | Phải sửa |
|---|---|---|---|
| 1 | **Không có đế phẳng.** Tường đá chính là mép ngoài và chạm thẳng xuống nền. | Có tấm đế bánh đất cam phẳng, bo tròn, chìa ra ngoài tường. | **Bỏ `kit_nen_banh_dat`** khỏi bản lắp. Mép dưới hàng đá thấp nhất là đáy model. |
| 2 | **Tường đất đá liền một khối**, màu nâu cam đậm và bão hoà (`#B9733A`, mặt trên viên `#C98A4E`, bóng `#7A4A26`). Viên đá chỉ là các u lồi mềm trên khối, khe rất mờ. | Từng viên rời, màu be nhạt, khe rõ. | Đẩy viên đá lún vào lõi khoảng 40% thể tích. Lõi cùng tông nâu cam, không dùng nâu sẫm. Đổi màu viên sang tông đậm hơn. Tường cao khoảng **17%** bề rộng ruộng (đo lại sau #25: 65 px ÷ 0,866 so với 600 px ÷ 1,414). Nóc bờ khoảng 9% mỗi bên, lòng nước khoảng 82%. Rêu chỉ rủ xuống tối đa 1/3 tường. |
| 3 | **Rêu là một dải liên tục dày**, như bờm cỏ mịn: vàng xanh `#A8C23A`, chân tối `#6E8E2A`. Phủ gần kín nóc và rủ thành tua dài qua mép, xuống khoảng 1/3 đến 1/2 tường. Có vài **búi dương xỉ nhỏ xòe** ở góc và dọc bờ, cùng vài **cây lá tròn nhỏ** bám mặt ngoài tường. | Đĩa tròn phẳng lốm đốm, để lộ đất đỏ ở nhiều khe. | Mỗi đoạn bờ dùng dải rêu liên tục: 60–100 búi lá nhỏ (§11 rêu) xếp sát nhau, cộng một hàng tua rủ ở mép ngoài và mép trong. Khôi phục **3–4 búi dương xỉ nhỏ** (cao khoảng 0,05, lá xẻ mềm, không phải cây dứa to). Gắn 3–5 cây lá tròn nhỏ lên mặt ngoài tường. |
| 4 | **Nước sáng, bóng, phản chiếu trời**: lớp trên xanh lơ nhạt, có ánh xanh ngọc; nhìn xuyên thấy bùn nâu cam; có vệt phản chiếu sáng dịu nằm ngang. | Xám, đục, gần như không thấy. | Preview phải có env map trời sáng (gradient xanh lơ `#BFE3EE` → kem). Mặt nước `roughness` 0,05, `transmission` 0,85, attenuation `#7CC7C0`. Đáy bùn sáng hơn: `#A8744A` → `#8C6040`. |
| 5 | **Khóm lúa gọn, dựng đứng hình chữ V**, 7–9 lá, xanh tươi bão hoà (gốc `#4E9A2E`, ngọn `#B8DA48`). Lá nghiêng ra ±15–30°, chỉ 1–2 lá ngoài hơi cong. Khóm tách bạch, rõ hàng. Có **6×7 khóm**. | Lá mảnh, nhiều, nhạt và rối như cỏ. | Lá rộng hơn (0,010–0,014), mỗi khóm 7–9 lá, độ rủ nhẹ. Màu đậm và tươi hơn. Lưới 6 hàng × 7. Mỗi khóm cao khoảng 1,3 lần chiều cao tường nhìn từ trong lòng ruộng. |
| 6 | **Cọc tre** đặt ở **góc sau**, trên nóc bờ, cao khoảng 2,5 lần chiều cao tường, buộc dây lạt. | Nằm lơ lửng ngoài ruộng bên phải. | Đặt lại vị trí và chiều cao. |
| 7 | Ánh sáng ấm, tương phản vừa, bóng tím nhạt dưới chân, màu bão hoà. | Preview nhạt, phẳng. | Đèn preview: nắng ấm `#FFE2B8` cường độ cao hơn, ambient thấp hơn, bóng mềm. Tone mapping ACES, exposure khoảng 1,1. |

**Cách kiểm tra bắt buộc:**

1. Chụp model **cùng góc camera và cùng khung** với ảnh mục tiêu: isometric, xoay 45°, nhìn xuống khoảng 30°, ruộng chiếm khoảng 85% chiều ngang.
2. Ghép hai ảnh cạnh nhau, rồi ghép thêm một ảnh chồng mờ 50%.
3. Mỗi mục từ 1 đến 7 ghi đạt hoặc chưa, kèm lý do.
