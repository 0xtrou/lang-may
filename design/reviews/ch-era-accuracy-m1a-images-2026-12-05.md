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

---

## Round 6 (2026-12-05, after no-text rule and owner decisions)
Phạm vi: 4 ảnh sinh lại, agent `cultural-historian` mở xem từng ảnh ở độ phân giải đầy đủ. Đối chiếu: `design/material/material-bible.md` (dòng `owner` giữ nguyên), CLAUDE.md, các vòng trước, D-016 (cách điệu chấp nhận; NOTASSESSED giữ `[unsourced — stylized]`). Chưa tra thêm nguồn ngoài; mọi nhận định về hình thức nông cụ, nhà, dép đều dựa trên MB §2 và §3 hoặc ghi `[unsourced — stylized]`.

**Kiểm tra chữ, số, ký hiệu (cả 4 ảnh): đạt.** Không có chữ, chữ số, logo, watermark, biển hiệu, đồ thờ có chữ Hán; bàn thờ ở nhà lv3 chỉ có lọ, lư, chân đèn, hoa, không hoành phi câu đối.

| Ảnh | Verdict | Phát hiện | Sửa chính xác |
|---|---|---|---|
| `m1a/env_nhabagian_vang_lv3.png` | **FAIL** (trái quyết định owner "no tiered roof") | Mái gian giữa nhô cao hơn hai chái, có bậc rõ ở đường nóc và mép mái, đọc là mái hai tầng so le. Đạt: không đầu đao (đầu nóc thẳng), không chữ; ăng-ten râu chữ V trên cột tre đúng quyết định owner (MB §2 Điện, TV; cột tre: https://vietnamnet.vn/chiec-tivi-den-trang-manh-ky-uc-tuyet-voi-cua-the-he-8x-2178008.html); ngói vảy cá, rêu mép, tường vôi ve vàng, sân gạch, bậc đá, chum, cửa lim nhiều ô: khớp MB §5 (phần lớn `[unsourced]`); bàn thờ gian giữa: https://vjol.info.vn/tcxd/vi/article/download/249466/223061/397053 | Sinh lại với một đường nóc liên tục, cùng cao độ cho cả ba gian và hai chái, một mặt mái trước phẳng liền (hoặc chái chỉ thấp hơn bằng độ dốc, không bậc). Thêm negative: "no stepped roof, no raised central roof block, no tiered roof, no curved ridge ends". Giữ nguyên ăng-ten, bàn thờ, sân gạch |
| `m1a/ui_the_coixaythoc.png` | **PASS with stylized flag** | Thùng gỗ tròn đai tre trên đế gạch thấp, cần đẩy kéo treo dây thừng, nia/nong: đúng mô tả owner; không chữ, không lẫn hình thức Trung/Nhật. Cờ `[unsourced — stylized]`: hình dáng cối xay thóc Bắc Bộ (một đĩa đá trong thùng gỗ là cách điệu). Ghi chú nhẹ về tông: trụ đứng + xà ngang + dây thừng hình tam giác treo lơ lửng hơi giống giá treo; nếu chủ muốn tránh, rút ngắn xà, bỏ trụ cao, hoặc treo cần đẩy bằng dây thẳng từ giá chữ A | Không bắt buộc sửa. Đề xuất (owner quyết): đổi giá treo thành giá chữ A thấp |
| `scenes-v2/upgraded_one.png` | **PASS with stylized flag** | Đạt: chân trời phẳng không đồi; nhà một mái liền, không đầu đao cong vút, ngói vảy cá; ăng-ten râu chữ V trên nóc (ngắn, không phải cột tre cao, chấp nhận); một máy tuốt duy nhất; mèo hoạt hình hai chân, áo, đúng MB §2 Cư dân và Vật nuôi; lũy tre, sân gạch phơi thóc có cào, ao sen, đống rơm, xe đạp, chum, ống máng đồng; không smartphone, xe máy hiện đại, chảo, tôn, LED, chữ. Cờ `[unsourced — stylized]`: hình máy tuốt (dạng trống quay tay, không giống máy đạp chân MB ghi), cổng tre, ô đất rào dây, hình dáng áo xanh nhạt cổ đứng của mèo (hơi gợi áo cổ trụ, giữ mức cách điệu), mái nhà xa | Khuyến nghị (không chặn): dép trắng đục lỗ của mèo giống Crocs (MB §2 dép: "Never: Crocs"); khi sinh lại lần tới đổi sang dép quai ngang trơn hoặc chân đất, và thêm "no Crocs, no clogs" |
| `scenes-v2/sunset_one.png` | **PASS with stylized flag** | Như upgraded_one: chân trời phẳng, hàng cây thấp, không đồi; một máy tuốt; một mèo; ăng-ten râu; đèn bão trên ghế đẩu ở hiên (đúng MB §3 Đèn: https://vnexpress.net/nhung-vat-dung-tu-thap-nien-90-3585056.html), khói bếp, mặt trời lặn, không đèn LED, không chữ | Cùng khuyến nghị dép như trên, không chặn |

**Overall gate verdict (Round 6): FAIL** (1 ảnh FAIL, 3 ảnh PASS with stylized flag). Không có lỗi thời đại, lỗi vùng, hay lẫn Trung/Nhật; không có chữ ở bất kỳ ảnh nào. Điều kiện chuyển sang PASS: sinh lại `env_nhabagian_vang_lv3` theo hướng dẫn trên và chạy lại cổng cho riêng ảnh đó; ba ảnh còn lại dùng được với cờ cách điệu (D-016). Concept nội bộ, chưa ship.

NOT ASSESSED còn lại (`[unsourced — stylized]`): hình thức cối xay thóc và máy tuốt, cổng tre, cắt may áo, dáng dép, mái nhà xa.

---

## Round 7 (2026-12-05, regenerated `env_nhabagian_vang_lv3.png` only)
Agent `cultural-historian` mở xem ảnh ở độ phân giải đầy đủ.

| Ảnh | Verdict | Phát hiện |
|---|---|---|
| `m1a/env_nhabagian_vang_lv3.png` | **PASS with stylized flag** | Đạt: một đường nóc liên tục, một mặt mái trước liền, không bậc, không mái hai tầng (khớp quyết định owner). Không đầu đao; hai đầu hồi chỉ có bờ ngói bo nhẹ (không cong vút). Ăng-ten râu chữ V trên cột tre vàng, đúng quyết định owner. Không chữ, số, biển; bàn thờ gian giữa chỉ có lư, lọ hoa, nhang, không hoành phi câu đối. Ngói vảy cá, rêu mép, tường vôi ve vàng, sân gạch, bậc gạch, chum, cửa lim: khớp MB §2 và §5 (phần lớn `[unsourced]`). Cờ `[unsourced — stylized]`: dáng cột có chân tảng đá và đầu cột loe, bờ ngói hồi, cửa lim nhiều ô. Ghi chú nhỏ, không chặn: hai đầu hồi có đường viền ngói hơi cuộn ở mép dưới, giữ ở mức này |

*(Round 8 bên dưới đóng các ghi nhận không chặn nêu ở đây.)*

**Overall gate verdict (sau Round 7): PASS with stylized flags.** Bốn ảnh (nhà lv3, thẻ cối xay thóc, `upgraded_one`, `sunset_one`) đều PASS with stylized flag; không còn FAIL. Ghi nhận không chặn, để dành lần sinh lại cảnh kế tiếp: dép đục lỗ của mèo giống Crocs (MB §2 dép) → dép quai ngang trơn hoặc chân đất, thêm "no Crocs, no clogs"; tuỳ chọn đổi giá treo thẻ cối xay sang giá chữ A thấp (owner quyết). Vẫn là concept nội bộ, chưa ship.

---

## Round 8 (2026-12-05, regenerated after owner decisions: treadle thresher, strap dép, A-frame mill)
Agent `cultural-historian` mở xem 3 ảnh ở độ phân giải đầy đủ. Không có chữ, số, logo ở cả 3 ảnh.

| Ảnh | Verdict | Phát hiện |
|---|---|---|
| `scenes-v2/upgraded_one.png` | **PASS with stylized flag** | Mèo đi dép quai ngang trơn (không còn dạng clog đục lỗ, không Crocs). Máy tuốt có thanh đạp chân gỗ ở phía dưới, đọc là máy tuốt đạp chân (MB §2 Nông nghiệp, `[unsourced]`). Giữ: một máy, chân trời phẳng không đồi, ăng-ten râu, mái một lớp. Hình dáng chính xác của máy tuốt, áo mèo, cổng tre: `[unsourced — stylized]` |
| `scenes-v2/sunset_one.png` | **PASS with stylized flag** | Như trên; đèn bão nay treo trên tường hiên (vẫn đúng MB §3 Đèn: https://vnexpress.net/nhung-vat-dung-tu-thap-nien-90-3585056.html), khói bếp, hoàng hôn, chân trời phẳng |
| `m1a/ui_the_coixaythoc.png` | **PASS with stylized flag** | Giá treo nay là giá chữ A bằng hai cây tre buộc lạt, một sợi dây thẳng từ đỉnh xuống cần đẩy: hết hình giá treo cổ. Thùng gỗ đai tre trên đế gạch thấp, cần đẩy, nia: giữ. Hình dáng cối xay thóc: `[unsourced — stylized]` |

**Đóng ghi nhận:** (1) dép/Crocs: ĐÓNG. (2) loại máy tuốt (đạp chân): ĐÓNG ở mức cách điệu; hình thức máy thật vẫn NOT ASSESSED, cần ảnh tư liệu để APPROVE. (3) giá treo giống giá treo cổ: ĐÓNG.

**Overall gate verdict (sau Round 8): PASS with stylized flags.** Không còn FAIL hay ghi nhận chặn. Concept nội bộ, chưa ship.
