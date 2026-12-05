# CH-ERA-ACCURACY trên ảnh concept M1a (2026-12-05)

Phạm vi: 29 ảnh trong `design/concept/m1a/` (sinh bằng Solo Engineer từ prompt đã qua cổng, 27 asset OK + ASSET-002, 003) + `design/concept/scenes-v2/upgraded_v2.png`. Agent `cultural-historian` mở xem cả 29 ảnh; ảnh sửa lại và `upgraded_v2.png` do người viết tự xem (chưa có lần agent thứ hai).

## Verdict: CONCERNS → 3 ảnh đã sinh lại; NOT ASSESSED còn lại
Không REJECT: đúng nơi, đúng thời, không lẫn Trung/Nhật. Không chữ, logo, watermark; không đầu đao, mái tôn, nhà ống, LED, monobloc, smartphone, xe, koi, pagoda; tiền không mệnh giá, chân dung, chữ "đồng", sao, polymer.

| Ảnh | Gate lần 1 | Xử lý |
|---|---|---|
| ui_icon_nhom_caycoi | CONCERNS: khung tre như torii, nhà tranh nền, lá tim gợi bồ đề | **Sinh lại**: cây ổi lá bầu dục + giàn tre chữ A, nền trơn, negative thêm "no torii, no thatched house". Tự xem: đạt |
| ui_the_ruongmau | CONCERNS nhẹ: nhà mái tranh nền | **Sinh lại**: ngô và khoai lang, nền trơn, không nhà. Tự xem: đạt |
| ui_icon_tien | CONCERNS: góc hồi văn và mây "như ý" gợi Trung Hoa | **Sinh lại**: viền lưới in, bông lúa và lá tre, không hồi văn. Tự xem: đạt. Lưu ý: lá tre ở giữa cạnh trên/dưới hơi giống lá cần sa; **chủ dự án/art-director xem** có đổi sang lá khác không |
| 26 ảnh còn lại | OK | Giữ. Ghi chú nhỏ: `env_nhabagian_vang_lv1` hai đầu nóc hơi vểnh (nên thẳng); `env_odat_trong_01` ra thêm nhà nhỏ, tường và chum (spec chỉ yêu cầu ô trống), dấu "+" là thập tự dày; `npc_suu` quai nón là dây thừng (`[unsourced]`); `pet_ca`, `pet_ga` hơi thực so với phong cách đồ chơi (lỗi phong cách, không phải thời đại) |
| upgraded_v2.png | (không qua gate) | Sửu đứng hai chân, áo cánh nâu, quần sẫm, nón lá, liềm: đúng MB §2 Vật nuôi/Cư dân. Vẫn chứa máy tuốt đạp chân (NOT ASSESSED) và có thể có chi tiết khác chưa kiểm; **chưa dùng trong demo hay artifact** |

## NOT ASSESSED (không đổi)
Hàng rào tre, tường rào gạch, trụ cổng có mũ, cổng tre (MB `[unsourced]`; `refs_open/ref_04` không cho cổng ngõ) · màu áo cánh 199x (nâu, chàm của Sửu, Hợi chỉ khớp art bible §5). 27 asset NOT ASSESSED ở cổng prompt (nông cụ, ao, chuồng gà, lũy tre, sơ mi 90, cổng ngõ...) **chưa sinh ảnh**.

## Điều kiện
Ảnh concept chỉ để tham khảo nội bộ; chưa được ship hay đăng. Chạy lại cổng trên ảnh mới nếu sinh lại bất kỳ ảnh nào.

---

## Vòng 2 (orchestrator, cùng ngày): 12 ảnh sinh lại, agent `cultural-historian` xem thật
Verdict: **CONCERNS (phong cách/spec và cắt may áo; không lỗi thời đại, không lẫn Trung/Nhật)**. OK: struct_ruongmau_lv1, struct_ganmuop_lv1 và lv2, struct_vuonchuoi_lv1–3, ui_icon_tien (xấp giấy trơn buộc lạt, không mệnh giá, chân dung, chữ, sao, hoa văn, lá). Công trình đứng riêng, không kèm nhà hay tường: đạt.

| Ảnh | Phát hiện | Xử lý |
|---|---|---|
| struct_ruonglua_lv1 | bờ ruộng giống tường đá | **Sinh lại** (bờ đất cỏ, một cọc tre góc); tự xem: đạt |
| env_odat_trong_01 | dấu "+" nổi như thập tự, cọc cao như võ đài, đất đỏ laterite | **Sinh lại** (luống song song, dấu "+" chìm nông, cọc thấp); tự xem: dấu "+" vẫn đọc như chữ thập và cọc vẫn cao, **chấp nhận vì art bible §4 đòi dấu "+"**; đề xuất đổi sang vạch ô vuông nếu thấy phân vân; đất đỏ vs phù sa nâu xám `[unsourced]` |
| struct_ruongmau_lv2 | có hàng rào tre buộc lạt (trái "no fence panels") | Giữ: cọc giàn cho khoai; chủ dự án quyết |
| struct_ganmuop_lv1 | quả mướp hơi ngắn giống bí | Ghi nhận; spec yêu cầu quả dài mảnh |
| char_nguoichoi_nam, _nu | nút vải tròn (không phải khuy cài kiểu Tàu) ✔, cổ tròn thấp ✔, tay dài ✔; **viền nẹp, xẻ tà và dép quai khoét chữ H gợi đường phục/dép hiệu**; áo nam nâu đất chìm trên đất đỏ và gần Sửu; áo nữ hơi tím | **Sinh lại cả hai**: cổ tròn trơn không viền, nút bọc phẳng, không xẻ tà, dép quai ngang trơn, áo nam nâu vàng sáng hơn, áo nữ xanh xám (không tím), quần nữ nâu đen. Tự xem: đạt (áo nam giờ giống henley ba nút; cắt may vẫn `[unsourced]`) |

**NOT ASSESSED**: cắt may áo cánh trẻ 1993–97 và khuy vải (MB `[unsourced]`, `ref_10` là áo làm đồng 2010); dáng dép Tiền Phong; đất đỏ vs phù sa; hình mướp; ao và bờ ruộng đồng bằng.
Các ảnh sinh lại ở vòng này chưa qua lần agent thứ hai (chỉ tự xem).

---

## Vòng 3 (orchestrator): agent xem lần hai 5 ảnh sinh lại
Verdict: **CONCERNS (nhẹ; không lỗi thời đại, không lẫn văn hoá láng giềng, không REJECT)**. Agent ghi nhận chỉ đối chiếu nhanh MB và art bible, chưa đọc đủ spec ASSET-007, 008, 032, 053, 058.

| Ảnh | Kết quả | Còn lại |
|---|---|---|
| struct_ruonglua_lv1 | OK | vân đất hơi "xếp đá" ở mặt hông (phong cách) |
| env_odat_trong_01 | CONCERNS nhẹ | hết dấu "+"; 4 cọc nối dây ở 3 cạnh vẫn hơi giống võ đài (nên dây mảnh/chùng hoặc bỏ dây 1–2 cạnh); đất nâu đỏ vs phù sa `[unsourced]` |
| char_nguoichoi_nam | CONCERNS nhẹ | còn khe xẻ nhỏ ở sườn trái dưới gấu áo (gợi đường phục); nẹp ba nút dọc ngực đọc như henley; cắt may `[unsourced]` |
| char_nguoichoi_nu | OK (ghi chú) | dáng áo giống henley, cùng mức `[unsourced]` |
| ui_icon_quatien | OK | viền góc tròn mây nhẹ, gần "như ý" (đã nêu ở icon tiền lần trước); dải lụa vàng thóc đúng art bible (không đỏ); tia sáng không phải sao năm cánh |

NOT ASSESSED: cắt may áo cánh trẻ 1993–97, dáng dép Tiền Phong, đất nâu đỏ vs phù sa.
Đề nghị (chủ quyết): bỏ khe xẻ sườn áo nam, giảm dây cọc ô trống, quyết cắt may áo cánh khi có ảnh 199x.

---

## Vòng 4 (orchestrator): lượt sinh lại nhỏ cuối
`char_nguoichoi_nam`: áo cài suốt từ cổ xuống vạt (6 nút vải bọc), không còn kiểu henley; còn một khấc rất nhỏ ở gấu áo bên trái. **Rủi ro mới (tự xem, chưa qua agent):** cổ tròn không ve cộng hàng nút suốt thân có thể gợi đường phục/áo cổ trụ Trung Hoa hơn lần trước; cắt may áo cánh trẻ 1993–97 vẫn `[unsourced]`. `env_odat_trong_01`: bỏ dây nối, chỉ còn 4 cọc tre thấp và viền vạch nhạt. Hai ảnh này chưa chạy lại cổng; theo orchestrator đây là lượt cuối, các ảnh chỉ là concept nội bộ, không ship.

---

## Vòng 5 (D-016): 28 asset cách điệu + cảnh demo
**Prompt (agent, 28 asset):** CONCERNS → đã sửa prompt (xung đột negatives của mẫu công trình, chặn Tàu/Nhật cho cổng, cối, chuồng, ao, giàn mướp; sơ mi Thân/Tuất/người chơi nam). **Ảnh (agent, 28 ảnh mới):** không lỗi thời đại hay văn hoá nặng; CONCERNS phong cách: ruộng lv2 bờ hai tầng (sinh lại → OK), cối lv2 sàn cao (sinh lại → OK, hình dáng cối NOT ASSESSED), chuồng gà lv1 (sinh lại → OK), chuồng gà lv2 vẫn sàn cao có lan can (**sinh lại lần nữa → chuồng sát đất, vách phên kín, dốc nhỏ, rào phên; tự xem: đạt**), ao lv3 bể nổi (sinh lại, rồi lần nữa → ao đào chìm, bờ đất dốc cỏ, bến gạch đá; tự xem: đạt), tranh thẻ cối vẽ nhầm cối giã (sinh lại → OK; lưu ý dạng đĩa chồng khác dạng thùng gỗ của struct, nên thống nhất).
**Cảnh demo (agent):** `upgraded_one.png` OK, `sunset_one.png` OK (hai ảnh dựng animatic); `upgraded_v3.png`, `sunset_v3.png` OK (chỉ so sánh). Ghi chú nhỏ: ăng-ten vẽ kiểu xương cá (MB ghi "râu"), ống máng đồng ở hiên, dải đồi xa ở chân trời, gạch sân hình chữ nhật (cách điệu); mèo thực hơn kiểu hoạt hình.
**NOT ASSESSED còn lại** (D-016: cách điệu, `[unsourced — stylized]`): hình thức máy tuốt đạp chân, cối xay Bắc Bộ, chuồng gà, ao làng, cổng ngõ, nông cụ, sơ mi 90, màu áo. Muốn APPROVE thật cần ảnh tư liệu có nguồn; chưa có. Hai ảnh sinh lại cuối (chuồng gà lv2, ao lv3) chưa qua agent lần hai.
**Video:** `design/concept/video/lang_may_m1a_10s.mp4` (animatic từ ảnh AI, một thẻ → một công trình, tiền là tờ giấy vẽ). Cảnh dựng bằng `upgraded_one` và `sunset_one` (đã qua cổng).
