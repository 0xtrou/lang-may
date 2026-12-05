# Art Bible: Làng Mây

> **Status**: Draft
> **Owned By**: art-director
> **Last Updated**: 2026-12-05
> **Art Director Sign-Off (AD-ART-BIBLE)**: CONCERNS (accepted) 2026-12-05 — chạy trong phiên (solo, không spawn agent). Đã sửa: §3 khung UI theo §7; §4/§5 thẻ tên đổi từ lam sang nâu gỗ vì giữ tường xanh lơ (§6); §7 chốt màn hình ngang. Còn mở: §5 nhân vật chính: đã chốt là người chibi tại `/story-bible`; §8: đã có ngân sách ở ADR-0003 (Accepted 2026-12-05, 60 fps); texture 1024/512/256 vừa ngân sách, cần đo lại ở spike giữa M1a.
> **Canon:** `design/material/material-bible.md` (MB). Mọi luật về màu, trang phục, kiến trúc dẫn MB và không trái dòng `owner`. Ảnh concept chuẩn: `design/concept/scenes-v2/base.png`, `neighborhood_v2.png`.

`/art-bible` writes these nine sections in this order and replaces each
section's `[To be designed]` line as that section is approved. A section still
holding its placeholder is incomplete; a later run fills only those.

## 1. Visual Identity Statement

**Luật một dòng:** *Một sa bàn đồ chơi ấm nắng của làng Bắc Bộ 199x: hình thức phải đúng thời, khối thì tròn mềm như đồ chơi, và nhìn vào phải thấy ngay nhà mình vừa đẹp thêm.*

1. **Đúng thời trước, dễ thương sau.** Chỉ cách điệu tỉ lệ và độ bo, không đổi hình thức.
   - Gốc: hook "đồ vật đúng thời đại" (brief); MB §1; MB §2 Thời đại, Vùng (`owner`), Kiến trúc: nhà; MB §3.
   - Phép thử: khi một vật có thể vẽ theo dáng hiện đại hay ngoại lai cho dễ đọc, giữ hình thức Bắc Bộ 199x (mái ngói đỏ thấp chứ không mái cong vút; Cub chứ không xe ga). Muốn dễ đọc thì phóng to, bo tròn, viên ngói to đếm được.
2. **"Mỗi ngày một đẹp thêm" phải nhìn thấy được.** Tiến bộ hiện bằng khối và màu trong ô cố định. Ô trống đọc là "đang chờ" (đất nâu, cọc dây), không trơ trụi.
   - Gốc: câu cảm xúc trong brief; brief Look; `design/concept/layout-plan.md` luật ô 3–4; MB §5.
   - Phép thử: khi phân vân giữa thêm chi tiết nhỏ hay đổi bóng dáng, mảng màu, chọn thay đổi đọc ra được ở góc 45° trên điện thoại, kể cả nhìn từ lô hàng xóm.
3. **Xóm có người ở, cũ mà ấm.** Dấu sinh hoạt: thóc phơi, xe đạp dựng hiên, ăng-ten trên cột tre. Cư dân con giáp là điểm nhấn khung hình.
   - Gốc: "tình làng nghĩa xóm"; MB §2 Giọng, Vật nuôi (`owner`); MB §5 Ngói (rêu mép), Vôi ve (loang); MB §7 Nghèo khó.
   - Phép thử: giữa mới tinh và mòn cũ, chọn "cũ mà ấm": rêu mép ngói, vôi loang làm biến thiên màu, không bẩn, không tồi tàn. Khi người và vật dễ lẫn: cư dân luôn đứng hai chân, mặc áo; vật nuôi đi bốn chân.

**Quyết định của chủ dự án (2026-12-05):**
- **Rào lô:** tuỳ lô, người chơi chọn (tre, gạch, dâm bụt...). Rào là đồ trang trí; cổng ở vị trí cố định của mọi lô.
- **Sửu:** con trâu đội nón trong `upgraded.png` là cư dân Sửu và phải đứng hai chân, mặc áo như `withchar.png`. Ảnh đó cần sửa ở lần gen sau.
- **"Cũ mà ấm"** (nguyên tắc 3) thay cho "clean, no grime" trong `design/concept/scenes-v2/style.txt`.

## 2. Mood & Atmosphere

> Ánh sáng là của chung cả xóm (realtime, `owner` 2026-12-05): giờ trong ngày, mưa, cúp điện đổi cho mọi lô cùng lúc. Hiệu ứng thưởng và menu chỉ là lớp cục bộ của máy người chơi, không đổi đèn của xóm.

| Trạng thái | Cảm xúc | Ánh sáng | Không khí | Nhịp | Vật mang mood |
|---|---|---|---|---|---|
| (a) Sáng, ngày trong lô mình | Thong thả, tự hào nhỏ ("nhà mình đây") | Nắng vàng nhạt ~5000K, bóng xanh tím nhạt, tương phản vừa; ít cam hơn `base.png` để khác hoàng hôn | Trong trẻo, nắng hanh, gió lay tre, yên | Thấp | Bóng tre lốm đốm trên sân gạch, thóc phơi (MB §2 Nông nghiệp: công cụ, phơi) |
| (b) Đi trong xóm, có người chơi khác | Tò mò, rôm rả, "sang chơi nhà hàng xóm" | Như (a); tilt-shift mạnh hơn, camera lùi xa, nhiều lô cùng hiện | Đông vui, tiếng người, khói bếp, đường đất | Vừa | Loa truyền thanh trên cột (MB §2 Âm thanh), xe đạp qua lại (MB §2 Xe cộ), bảng tên người chơi |
| (c) Mở ô, dựng công trình | Vỡ oà, hãnh diện (§1 nguyên tắc 2) | Vầng sáng ấm ~3500K rọi đúng ô; phần còn lại của lô tối đi ~20% trong 1–2 giây; tương phản cao nhất game | Nảy, lấp lánh, thóc bay, mọc lên | Đỉnh, ngắn | Công trình mọc khỏi đất, cư dân con giáp bước vào làm việc (brief Look) |
| (d) Thẻ 1 trong 3, cửa hàng, menu | Cân nhắc, không vội | Thế giới mờ và nhạt màu ~40%; UI giấy trắng ngà, phẳng, không tilt-shift | Gọn, yên, như lật tờ lịch | Thấp | Thẻ như tờ lịch bloc, tấm bìa kẻ tay (MB §2 Chữ, biển: lịch) |
| (e) Chiều tà, hết ngày | Mãn nguyện, "về nhà" | ~3000K, bóng dài, trời cam tím, viền sáng trên mái, tương phản cao | Khói bếp, ráng chiều, đèn bão vừa thắp | Thấp dần | Đèn bão ở hiên (MB §2 Đồ vật; `sunset.png`), khói bếp rơm |
| (f) Đêm cúp điện | Ấm vì có nhau, hơi tinh nghịch (MB §2 Điện, TV `owner`; MB §7 Nghèo khó) | Trăng xanh lam ~8000K, rất tối; vài vũng ấm ~1900K từ đèn dầu, đèn bão; một sân sáng nhất (nhiều đèn dầu) là nơi cả xóm tụ lại, không có TV | Tối dịu, đom đóm, quây quần, xì xào | Vừa, gom về một điểm | Dòng cư dân cầm đèn đi về một sân; ngồi chiếu kể chuyện, hát, chờ điện. Không được đọc như thiếu thốn |
| (g) Tết, ngày lễ | Trang trọng mà vui | Se lạnh, mưa phùn (`owner` 2026-12-05; khí hậu [unsourced]): ánh sáng tán ~6000K, tương phản thấp để đào hồng, câu đối, lá dong nổi lên | Se lạnh, tươm tất, sum vầy, thơm hương | Vừa | Cờ đỏ sao vàng đúng mẫu (MB §2 Cờ `owner`), cành đào, bánh chưng (MB §2 Ăn uống, lễ hội) |
| (h) Mưa, cào thóc | Cuống quýt mà buồn cười (MB §2 Giọng `owner`) | Âm u ~7000K, xanh xám; gạch ướt sẫm và bóng; tương phản thấp; đống thóc vàng là mảng ấm duy nhất | Mây kéo, gió lật lá tre, lộp độp, khẩn trương | Cao, ngắn | Bóng mây quét qua sân trước khi mưa, cái cào |

**Quyết định của chủ dự án (2026-12-05):** đêm cúp điện **không có TV**: cả xóm ngồi đèn dầu kể chuyện (thay cho "TV chạy ắc quy" trong `design/concept/vision.md`). Tết se lạnh, mưa phùn. Giờ trong ngày, thời tiết, cúp điện chung cả xóm.

## 3. Shape Language

- **Cư dân con giáp** (MB §2 Cư dân, Vật nuôi `owner`; §1 nguyên tắc 3): khối đứng dọc hình quả lê, đầu to (đầu : thân ~1 : 1,5), hai chân, luôn mặc áo, quần sẫm (MB §2 Trang phục: dân làng): áo cánh cho Sửu, Hợi và phần lớn cư dân; **sơ mi cộc tay cho Thân và Tuất** (D-014). Mỗi con một nét đầu riêng: Mão tai tam giác nhọn; Mùi sừng cong ra sau, chòm râu; Sửu sừng lưỡi liềm rộng và nón lá (MB §5 Lá nón).
- **Vật nuôi:** khối nằm ngang, bốn chân, không áo, màu da lông tự nhiên, bão hoà thấp hơn cư dân. Trâu cày khác cư dân Sửu ở ba điểm: ngang/dọc, áo, nón.
- **Đọc được trên điện thoại:** cư dân cao ≥ 40 px ở zoom mặc định *(provisional)*. Phép thử: bóng dáng tô đen ở 64 px vẫn đoán đúng con nào. Áo là mảng màu sạch duy nhất trên người.
- **Môi trường** (§1 nguyên tắc 1): giữ hình thức thật, chỉ bo cạnh và phóng tỉ lệ. Nhà ba gian mái thấp, viên ngói to đếm được (MB §2 Kiến trúc: nhà; MB §5 Ngói ta). Đình đầu đao cong vừa (MB §2 Kiến trúc: đình). Cấm mái cong vút, mái tôn, nhà ống (MB §3).
- **Khối mềm như đồ chơi:** vát cạnh tròn, không góc sắc; cột có chân tảng; cây là chùm tròn; tre là nhịp đường dọc gộp thành mảng.
- **Ô đất đọc thành lưới** (`design/concept/layout-plan.md` luật 1–4): 12 ô vuông bằng nhau, viền cọc tre buộc dây giống hệt nhau. Công trình và mọi cấp nâng cấp nằm gọn trong ô, không tràn viền. Ô trống: đất nâu, cọc dây, "đang chờ".
- **Rào và cổng:** rào lô do người chơi chọn, chỉ chạy theo mép lô, không đè viền ô. Cổng cùng một chỗ ở mọi lô để khi thăm nhà khác vẫn định hướng được.
- **Ngữ pháp UI:** chữ nhật bo góc vừa, dáng tấm biển gỗ kẻ tay, tờ lịch bloc, con tem (MB §2 Chữ, biển). Viền nâu gỗ dày ở menu, thẻ, cửa hàng; HUD khi đi bộ viền mỏng (§7, `owner`). Không bo kiểu viên thuốc bóng bẩy, không kính mờ. Icon vẽ tay, không emoji (brief).
- **Chính và phụ:**
  - Chính: bóng dáng mái nhà mình (nâng cấp phải đổi bóng dáng, không chỉ thêm chi tiết), công trình trong ô, cư dân. Tương phản và bão hoà cao nhất.
  - Phụ: lũy tre, ruộng ngoài lô, nhà xa (mờ tilt-shift). Độ sáng trung bình, bão hoà thấp, không điểm nhấn.

## 4. Color System

**Bảng màu chính** (hex là màu mục tiêu cho sa bàn):

| Màu | Hex | Vai trò | Nguồn |
|---|---|---|---|
| Đỏ ngói | `#C65A3A` | Mái, dấu hiệu "nhà"; hue mạnh nhất | MB §5 Ngói ta |
| Đỏ gạch | `#A9563F` | Sân, tường; sẫm hơn ngói một bậc để mái tách khỏi sân | MB §5 Gạch bát, gạch chỉ |
| Vàng vôi ve | `#E9C77E` | Tường nhà; loang ố được ("cũ mà ấm") | MB §5 Vôi ve; §1 nguyên tắc 3 |
| Vàng rơm/thóc | `#E2A93A` | Thu hoạch, thưởng; ấm nhất | MB §5 Rơm rạ |
| Xanh tre | `#6F9440` | Nền phụ, lùi lại | MB §5 Tre (sống) |
| Nâu đất | `#8A5B3C` | Ô trống, đường làng | MB §5 Đất nện, bùn |
| Nâu gỗ | `#5A3A28` | Khung, cột, viền UI | MB §5 Gỗ xoan, gụ |

**Màu có nghĩa:**
- Tiền: icon tờ tiền tự vẽ nền xanh xám nhạt `#8FA88A`, hoa văn lưới in, giấy mềm gấp mép. Không chép tờ đồng thật, không polymer (MB §2 Tiền trên UI `owner`; MB §7).
- Exp: hạt thóc vàng rơm. Thưởng: vàng rơm và ánh trắng ngà, không bao giờ đỏ.
- Lúa đang lớn `#8DB84A`; lúa chín `#E2B23A` kèm bông cong rũ, icon liềm nảy, hạt lấp lánh, tiếng "sột".
- Ô khoá: đất nhạt, dây chùng, biển gỗ ghi số cấp. Ô đã mở, trống: đất xới sẫm, **viền ô vuông vạch nhạt**, cọc tre thấp ở bốn góc, không nối dây (đổi từ dấu "+" vì dấu "+" đọc như chữ thập; orchestrator 2026-12-05).
- Người chơi khác (`owner` 2026-12-05, sau cổng AD): **thẻ tên nền nâu gỗ `#5A3A28`, chữ trắng ngà `#F3E7C9`**, dáng thẻ gỗ treo. Thẻ sẫm nổi trên nền làng sáng; không dùng lam vì tường vôi xanh lơ được giữ (§6).
- Lô của mình: viền lô trắng ngà `#F3E7C9` và icon mái nhà, chỉ máy mình thấy.
- Cảnh báo mưa: xanh xám `#5D7486`, icon mây và giọt nước, gió lay tre; không dùng đỏ.

**Nhiệt độ màu theo trạng thái** (xem §2): ngày nắng ấm, bóng lạnh; hoàng hôn tất cả ấm, ngói gần cam cháy; đêm cúp điện ≥ 90% khung hình là lam, chỉ đèn dầu ấm, tre gần đen; Tết nền trung tính lạnh, chỉ đồ Tết bão hoà cao; mưa lạnh, bão hoà −30%, thóc giữ ấm.

**UI so với thế giới:** nền giấy trắng ngà `#F3E7C9`, chữ nâu sẫm `#3B2618` (tương phản ~12:1); phẳng, không đổ bóng, không tilt-shift; nút chính màu đỏ ngói. UI không đổi màu theo giờ trong ngày.

**Cờ và các màu đỏ** (MB §2 Cờ `owner`; MB §7):
- Đỏ cờ `#DA251D`, sao vàng `#FFFF00` [hex: unsourced] chỉ dành cho lá cờ đúng mẫu, treo trên cột hoặc ở cổng vào ngày lễ.
- Cờ do **hệ thống** tự treo vào ngày lễ; không bán, người chơi không tự đặt; không xuất hiện trong UI, phần thưởng, hiệu ứng.
- Ngói đỏ cam, sơn son đỏ trầm `#9E3A2C` (MB §5 Sơn ta), câu đối đỏ son: không trùng đỏ cờ.
- Không vật trang trí nào có nền đỏ kèm sao vàng năm cánh. UI không dùng icon sao năm cánh; xếp hạng dùng bông lúa.

**Mù màu và cách bù:**
- Lúa xanh và lúa chín (deutan, protan): dáng bông, icon liềm, chuyển động, âm thanh.
- Cờ và mái đỏ (protan): dáng vải bay trên cột, ngôi sao sáng.
- Tường vôi xanh lơ và cảnh báo mưa xanh xám (tritan): cảnh báo luôn có icon mây và chuyển động, không chỉ màu.
- Mọi màn kiểm bằng bộ lọc mô phỏng mù màu trước khi chốt.

## 5. Character Design Direction

- **Nhân vật người chơi** (`owner` 2026-12-05, D-014): **người chơi chọn nam hoặc nữ, cả hai khoảng 18 tuổi**, chung một bộ xương và animation; 12 con giáp là NPC. Người chơi khác nhau ở giới, bảng tên, quần áo, phụ kiện. Nhân vật chính là **người**, dáng chibi ấm, 3D theo phong cách game (`owner` 2026-12-05, xem story bible §1).
- **Phân biệt ở một cái nhìn:**
  - Người chơi: đi tự do, thẻ tên nâu gỗ chữ trắng ngà (§4).
  - Con giáp NPC: không bảng tên; gắn với ô, nhà hoặc điểm chung (đình, chợ); lặp động tác nghề đọc được từ bóng dáng (cày, cào thóc, đạp máy tuốt).
  - Vật nuôi: bốn chân, không áo, bão hoà thấp (§3; MB §2 Vật nuôi `owner`).
- **Trang phục** (MB §2 Trang phục: dân làng; MB §3): áo cánh, quần sẫm, nón lá, dép nhựa; Thân và Tuất mặc **sơ mi cộc tay** cổ bẻ, khuy thường (D-014; sơ mi 1993–97: `[unsourced]`). Áo tứ thân, khăn mỏ quạ chỉ ngày hội. Không áo bà ba, không áo dài khi làm việc. Chưa vẽ công an xã cho tới khi MB §8 câu 1 được chốt.
- **Màu áo:** nâu non, trắng ngà, chàm sẫm, xanh cốm nhạt [unsourced: màu áo cánh 199x]. **Áo mặc định của người chơi** (orchestrator 2026-12-05, theo ảnh tham khảo áo làm đồng `design/material/refs_open/ref_10`, tối màu, tay dài): **nam sơ mi cổ bẻ tay dài xắn tay màu nâu non (D-016, 2026-12-05), nữ áo cánh chàm nhạt**; áo trắng ngà không có nguồn nên không làm mặc định. Không trùng đỏ gạch, vàng thóc, nâu gỗ của thẻ tên, để nhân vật nổi trên nền mức bão hoà trung bình (§3 Chính và phụ).
- **Biểu cảm, tư thế:** mắt chấm, miệng đơn giản; 3 biểu cảm cơ bản (vui, ngạc nhiên, ngái ngủ). Tư thế phóng đại, co giãn kiểu đồ chơi. Mọi động tác nghề phải đọc được khi tô đen bóng dáng.
- **LOD theo camera:**
  - Zoom mặc định (40–60 px): chỉ cần bóng dáng, nét đầu, mảng màu áo. Không hoa văn vải nhỏ.
  - Nhìn cả xóm: bỏ phụ kiện nhỏ, giữ nón và màu áo.

## 6. Environment Design Language

- **Kiến trúc** (MB §2 Kiến trúc: nhà, đình, sân/cổng/giếng/ao/lũy tre; MB §3): nhà ba gian ngói đỏ, sân gạch, cổng ngõ, giếng khơi, đình và cây đa, ao sen, lũy tre. Nhà khác nhau ở màu tường vôi (vàng, trắng ngà, xanh lơ nhạt [unsourced]), rào người chơi chọn, đồ trang trí. Mọi lô dùng chung lưới 12 ô (`design/concept/layout-plan.md`). Địa danh chung (đình, chợ, ao, sân bóng, cổng làng, loa xã) cố định, không ai sửa.
- **Chất liệu bề mặt:** stylized vẽ tay, không PBR kiểu ảnh thật. Albedo vẽ tay, AO bake, vertex colour. Rêu, vôi loang là biến thiên màu, không phải decal bẩn (§1 nguyên tắc 3; MB §5). Lý do: hợp nét đồ chơi và nhẹ cho mobile (chi tiết kỹ thuật ở §8).
- **Mật độ đồ vật:**
  - Lô của mình: dày, nhưng chỉ trong ô và điểm đặt cố định (hiên, sân, trong nhà, ven lối đi).
  - Đường làng: vừa (xe đạp, rổ, thóc phơi; MB §2 Xe cộ, Nông nghiệp).
  - Đình, chợ: chi tiết nhất.
  - Đồng ruộng, rìa làng: thưa, gộp thành mảng lớn (§3 Chính và phụ).
- **Kể chuyện không cần chữ:** thóc trên sân là nhà vừa gặt; đống rơm cao là được mùa; khói bếp là có người ở nhà; ăng-ten trên cột tre là nhà có TV (MB §2 Điện, TV).
- **Đề xuất chờ quyết:** chủ nhà online thì xe đạp dựng ở hiên và cửa mở, offline thì cửa khép.

## 7. UI/HUD Visual Direction

**Góc nhìn art:**
- HUD trên màn hình (screen-space): tiền, exp, cấp trên các tấm nhỏ ở góc màn hình. Gắn vào thế giới (diegetic): bong bóng "sẵn sàng thu hoạch" trên ô đất, bảng tên trên đầu người chơi (§4).
- **Khung** (`owner` 2026-12-05): HUD khi đi bộ viền mỏng, nhỏ; viền gỗ dày, dáng tờ lịch bloc, biển kẻ tay chỉ ở menu, thẻ 1 trong 3, cửa hàng (§3 Ngữ pháp UI).
- **Chữ** (`owner` 2026-12-05): **chỉ Be Vietnam Pro** (OFL), dùng nét **Regular và Thin**. Nét "biển kẻ tay" lấy từ khung và icon, không từ font. Repo hiện chỉ có Regular và Bold (`.claude/skills/lang-may-scene-video/fonts/`); cần thêm file Thin.
- **UI tách khỏi thế giới 3D** (`owner` 2026-12-05): tranh thẻ `ui_the_*` và icon giữ nét mực phẳng, ngôn ngữ vẽ tay riêng; không bắt phải khớp kiểu 3D mềm của `struct_*`. Khung thẻ là giấy dó trơn, không dải đỏ, không lỗ treo.
- **Icon:** vẽ tay, viền nâu dày, tô phẳng, không emoji (§3).
- **Chuyển động:** 150–250 ms, nảy nhẹ: lật tờ lịch, đóng con dấu, biển gỗ đung đưa.

**Góc nhìn UX:**
- **Màn hình ngang** (`owner` 2026-12-05). Joystick dưới trái, nút hành động dưới phải; HUD (tiền, exp, cấp) ở mép trên, không che hai vùng này. Vùng chạm ≥ 44 pt.
- Chữ nội dung ≥ 14 sp (không dưới 12). Nét Thin chỉ an toàn ở cỡ lớn (khoảng ≥ 24 sp) và trên nền tương phản cao; cỡ nhỏ dùng Regular. *(Khuyến nghị UX, chủ dự án chưa quyết riêng điểm này.)*
- Không thông tin nào chỉ dựa vào màu (§4). Hiệu ứng thưởng (§2 c) không nháy nhanh.
- Bong bóng trên ô và bảng tên giữ cỡ tối thiểu trên màn hình khi camera lùi ra nhìn cả xóm.
- Thị trường quốc tế (research brief §7): font phải đủ dấu tiếng Việt và Latin; UI chịu được chữ dài thêm khi dịch. **Lệch:** `.claude/docs/technical-preferences.md` ghi "All player-facing text is Vietnamese"; cần cập nhật khi chọn ngôn ngữ ra mắt.
- Phản hồi: mỗi lần chạm có phản hồi trong 100 ms (âm, nảy, số bay); thu hoạch luôn hiện số tiền, exp nhận được.

## 8. Asset Standards

**Góc nhìn art:**
- Định dạng: model FBX hoặc GLB; texture PNG.
- Đặt tên: `[nhóm]_[tên]_[biến thể]_[cấp]`, chữ thường không dấu, ví dụ `env_nhabagian_vang_lv1`, `char_mao_idle`, `prop_xedap_01`. Nhóm: `char`, `npc`, `pet` (vật nuôi), `env`, `struct` (công trình trên ô), `prop`, `deco` (đồ trang trí, IAP), `ui`, `vfx`.
- **Texture** (`owner` 2026-12-05: chuẩn lý tưởng, texture riêng): nhà chính 1024; công trình, nhân vật 512; đồ nhỏ 256.
- LOD: nhà 3 mức; công trình, nhân vật 2 mức; đồ nhỏ 1 mức.
- **Không chữ trong asset** (`owner` 2026-12-05: "ảnh assets thì đừng gen có chữ, chữ là texture riêng"): ảnh concept, model và texture asset không chứa chữ, số, ký hiệu tiền hay chữ ký. Biển gỗ, tờ tiền, bao tải, khung thẻ để trơn. Tên, mệnh giá, khẩu hiệu là texture hoặc decal chữ riêng, có spec riêng (`design/assets/specs/m2-text-textures.md`), đi qua bảng chuỗi VI/EN (ADR-0005). Mọi prompt có "no text, no letters, no numbers, no writing, no signage text, no watermark".
- Mỗi công trình có đủ các cấp nâng cấp trong cùng kích thước ô (§3; `design/concept/layout-plan.md` luật 3–4).

**Góc nhìn kỹ thuật:**
- **Chưa có ngân sách hiệu năng:** `project.yaml` không có `performance.*`; `.claude/docs/technical-preferences.md` để fps, frame budget, draw call, memory là `[TO BE CONFIGURED]`. Không đặt số poly, draw call, bộ nhớ ở đây cho tới khi có đo đạc trên máy mục tiêu.
- **Rủi ro chính:** xóm realtime nhiều lô × 12 ô × nhiều người chơi → draw call. Mỗi ô đổi độc lập nên không gộp mesh cả lô được (gộp giảm draw call nhưng mỗi lần đổi ô phải dựng lại). Hướng: vật liệu dùng chung, SRP Batcher, GPU instancing cho nhân vật và cây cỏ. *(unverified với Unity 6.3: xem `docs/engine-reference/unity/`)*
- **Texture riêng** (lựa chọn của chủ dự án) tăng bộ nhớ và số vật liệu so với atlas dùng chung; cần đo trên máy mobile tầm trung trước khi sản xuất hàng loạt. Nếu vượt, phương án dự phòng: atlas 256 + vertex colour, chỉ nhà chính 512.
- **Model Tripo:** thường nhiều poly, phải giảm lưới trước khi nhập. GLB có thể nén meshopt; project chưa thêm glTFast và meshopt.decompress (`docs/engine-reference/unity/VERSION.md`). Thêm package phải hỏi chủ dự án (CLAUDE.md).
- **Bóng đổ, SSAO, tilt-shift, bloom trên mobile:** chờ ADR render (CLAUDE.md "Mobile settings to be decided in an ADR").
- 1 vật liệu mỗi mesh là mặc định; nhiều hơn phải có lý do.

## 9. Reference Direction

> Mỗi nguồn chỉ dùng cho đúng một việc, không hai nguồn trùng việc. Không nguồn nào vào game, artifact hay prompt dưới dạng ảnh gốc, trừ ảnh concept của dự án (MB §6; CLAUDE.md luật 1).

| Nguồn | Lấy gì | Tránh gì | Status |
|---|---|---|---|
| Ảnh concept đã duyệt `design/concept/scenes-v2/base.png`, `neighborhood_v2.png` | Bố cục và tỉ lệ: camera 45°, cả lô gọn trong khung, viên ngói to đếm được, nhịp lô cạnh lô khi nhìn cả xóm (§3, §6) | Độ cam của `base.png` (ngày theo §2 a); "clean, no grime" của `style.txt` (dùng "cũ mà ấm", §1); Sửu bốn chân trong `upgraded.png` (§1) | reference only (ảnh nội bộ, chuẩn hình) |
| Ảnh hồi ức 199x trên báo Việt (VnExpress, VietnamNet; `design/material/refs_official/`, MB §4, §6) | Hình khối đồ vật: dáng, tỉ lệ thật của xe đạp, TV vỏ đỏ, máy khâu, cột ăng-ten tre, dép Tiền Phong; giữ dáng rồi mới bo tròn (§1 nguyên tắc 1) | Màu, độ nhoè, chất ảnh thật; không đồ lại, không chép bố cục ảnh. Ảnh Albert Kahn quá sớm, chỉ xem dáng áo | reference only |
| Ảnh phim màu gia đình, lịch treo tường thập niên 90 (research brief §6) | Grading cho chiều tà (§2 e) và Tết (§2 g): vùng sáng ngả ấm, vùng tối hơi nâng, xanh lá ngả vàng | Hạt phim, viền tối, nâu hoài cổ phủ mọi trạng thái; đêm và mưa giữ nhiệt độ riêng (§2); UI không grading (§4) | reference only |
| Cats & Soup (research brief §3) | Vòng động tác làm nghề ngắn, lặp, đọc được khi tô đen bóng dáng; xem con vật làm việc là nội dung (§5) | Thân tròn không áo, bảng pastel, thiết kế nhân vật và quầy của họ; cư dân mình đứng hai chân, áo cánh, nghề Bắc Bộ (§3, §5) | reference only |
| Hay Day (research brief §3) | Đọc trạng thái cây từ xa: mỗi giai đoạn đổi chiều cao, mật độ và màu (§4 lúa xanh/chín, bông rũ) | Cỏ xanh bão hoà cao, UI bóng kiểu nhựa, bố trí trại, nhân vật, vật nuôi của họ; lưới 12 ô và UI biển gỗ là của mình (§3, §7) | reference only |

- Không nguồn nào ở trên là licensed; đưa ảnh vào game hay tài liệu công khai phải xin phép.
- Tranh Đông Hồ, tò he đã cân nhắc ở research brief §6 nhưng không chọn.
