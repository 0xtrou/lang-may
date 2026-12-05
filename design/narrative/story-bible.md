# Story Bible: Làng Mây

> Viết bởi `/story-bible` ngày 2026-12-05, sau art bible, trước `/map-systems`. Chế độ duyệt: solo, nên mỗi cổng do phiên này tự kiểm theo checklist của cổng, không spawn agent duyệt.
> - **CH-ERA-ACCURACY:** CONCERNS, tự kiểm (solo). NOT ASSESSED: trang phục Dần (công an xã 1993–97, MB §8 câu 1); trang phục Mão (cán bộ xã, MB §2 `[unsourced]`); đồ Tết (bánh chưng, câu đối, cành đào, MB §2 `[unsourced]`); truyện "vì sao Mão là mèo" của Thìn (chưa có nguồn dân gian).
> - **ND-CONSISTENCY:** APPROVE, tự kiểm (solo). Giọng 13 nhân vật không trùng nhau; Dậu (tin chính thức qua loa) và Tý (tin đồn ngõ) được tách rõ.
> - **CD-NARRATIVE:** CONCERNS, tự kiểm (solo). Truyện phục vụ trụ "xây nhà mình" qua mốc "mở sân đón xóm". Rủi ro: các sự kiện xóm cần realtime và backend chưa có ADR (layout-plan), nên ngoài MVP chỉ có chương 0 và 0b.
> - NOT ASSESSED không phải là qua cổng. Chủ dự án chấp nhận thì mới bàn giao cho `/map-systems`.

## 1. Premise and theme
- **Logline:** Một người trẻ dọn về lô nhà ba gian còn trống ở một xóm đồng bằng sông Hồng giữa thập niên 90. Từng mùa vụ, từng đêm cúp điện, từng cái Tết, nhà dần đầy lên, và người lạ dần thành người trong xóm. (`owner`: "Người mới dọn đến xóm")
- **Chủ đề:** *Nhà là nơi có hàng xóm.* Ngôi nhà chỉ thành "nhà" khi có người sang chơi, nhờ việc, mời mâm. (`owner`)
- **Giọng:** ấm, hài nhẹ, kiểu truyện tuổi thơ (`owner`).
  - Tham chiếu: *Cho tôi xin một vé đi tuổi thơ* (Nguyễn Nhật Ánh), lấy cái nghịch ngợm hồn nhiên; phim *Thương nhớ đồng quê* (Đặng Nhật Minh, 1995), lấy nhịp chậm và ánh sáng đồng quê.
  - Tránh: bi kịch nghèo khó, chuyện tình bi, phim truyền hình éo le. Bám MB §2 Giọng `owner` và MB §7 Nghèo khó.
- **Nhân vật người chơi** (`owner` 2026-12-05): **người**, dáng chibi ấm áp, 3D theo phong cách chung của game. Người chơi **chọn nam hoặc nữ, cả hai khoảng 18 tuổi** (D-014, `owner` 2026-12-05); hai biến thể chung một bộ xương và animation, khác nhau ở bảng tên, quần áo, phụ kiện (AB §5). 12 con giáp là NPC.

## 2. World frame
Xem `design/material/material-bible.md` §1: làng hư cấu, đồng bằng sông Hồng, 1993–1997. Bổ sung riêng cho truyện:
- **Xóm Mây** là một xóm trong làng: có đình, ao, chợ phiên, cổng làng, đường liên xã (layout-plan, phần xóm thế giới mở).
- **Thế giới dùng chung, nhịp truyện riêng.** Giờ, thời tiết, cúp điện, lễ hội diễn ra cùng lúc cho mọi lô (AB §2). Mỗi người chơi đi qua các chương mở đầu theo nhịp của mình. Không có "người được chọn": người chơi nào cũng là người mới của chính mình.
- **Không ai ác.** Truyện không có phản diện. Vướng mắc chỉ là trời mưa, mất điện, cái máy hỏng, bài karaoke chưa dứt.

## 3. Cast
"Muốn" là điều nhân vật nói ra; "cần" là điều chủ đề trả lời. Cột ngoại hình chỉ trỏ tới dòng MB, không tả trang phục tự do. Cư dân con giáp đứng hai chân, mặc quần áo; vật nuôi đi bốn chân, không quần áo (MB §2 Vật nuôi `owner`).

| Nhân vật | Vai | Muốn / cần | Ngoại hình đúng thời (trỏ MB) | Giọng một dòng |
|---|---|---|---|---|
| **Người mới** (người chơi, chibi người, nam hoặc nữ ~18 tuổi, D-014) | Chủ lô mới | Muốn: dựng nhà cho ra nhà. Cần: được xóm coi là người nhà | MB §2 Trang phục: dân làng; MB §2 Trang phục: dép, mũ, trẻ con (dép); MB §5 Lá nón. Đồ thay lấy từ cửa hàng (AB §5) | Ít lời, hay hỏi, hay cảm ơn: "Cháu mới về, bác chỉ giúp cháu với." |
| Tý (chuột) | Chủ quán tạp hoá đầu ngõ | Muốn: biết tin trước cả loa xã. Cần: tin của mình giúp được người, không làm ai ngượng | MB §2 Trang phục: dân làng; biển quán theo MB §2 Chữ, biển, ký hiệu (biển kẻ tay) | Nhanh, thì thào: "Nghe đâu tối nay lại cúp điện đấy nhá." |
| **Sửu (trâu)** ★MVP | Nông dân, chỉ việc ruộng | Muốn: ruộng nhà ai cũng tốt. Cần: có người nối nghề, và người đó là người mới | MB §2 Trang phục: dân làng; MB §5 Lá nón; công cụ theo MB §2 Nông nghiệp: công cụ, phơi (trâu cày là vật nuôi) | Chậm, chắc: "Từ từ. Lúa nó biết đợi." |
| Dần (hổ) | Công an xã | Muốn: đường làng thông thoáng. Cần: được xóm thương, không phải sợ | **MB §2 Trang phục: công an, chưa có nguồn 1993–97 (MB §8 câu 1). Chưa vẽ đồng phục.** Xử lý theo MB §7 Công an xã | Gầm to rồi dịu ngay: "Thóc nhà ai đây? ...Thôi, để chú cào vào giúp." |
| Mão (mèo) | Kế toán hợp tác xã dịch vụ | Muốn: sổ sách tròn trịa. Cần: thôi coi người mới là một dòng trong sổ | MB §2 Trang phục: cán bộ xã (`[unsourced]`) | Kỹ tính, ghét mưa: "Ghi vào sổ rồi nhé. Ơ, trời lại mưa à?" |
| Thìn (rồng) | Ông từ trông đình | Muốn: chuyện làng có người nghe. Cần: truyền chuyện cho đời sau | MB §2 Trang phục: dân làng; đình theo MB §2 Kiến trúc: đình; MB §7 Đình | Trầm, kể như ru: "Ngày xưa, khi làng còn chưa có tên..." |
| Tỵ (rắn) | Bà lang thuốc nam | Muốn: ai cũng khoẻ. Cần: được cảm ơn bằng một chén trà | MB §2 Trang phục: dân làng; MB §5 Sành, gốm; MB §5 Nhôm, gang, đồng | Khẽ, ân cần: "Hắt hơi rồi kìa. Về xông nồi lá đi con." |
| Ngọ (ngựa) | Thồ hàng ra chợ phiên | Muốn: kịp mọi phiên chợ. Cần: học cách dừng lại ngồi chơi | MB §2 Trang phục: dân làng; xe đạp thồ theo MB §2 Xe cộ (Cub chỉ là ước mơ, không phải xe thường ngày) | Lúc nào cũng hụt hơi: "Nhanh lên, nhanh lên, chợ sắp tan rồi!" |
| Mùi (dê) | Thợ may | Muốn: được hát. Cần: xóm vỗ tay, không đóng cửa | MB §2 Trang phục: dân làng; máy khâu theo MB §2 Đồ vật, nội thất; dàn loa theo MB §2 Âm thanh, karaoke, loa | Hát lạc tông, cười to: "Bài này nữa thôi! Bài cuối thật đấy!" |
| **Thân (khỉ)** ★MVP | Thợ sửa đài, máy tuốt, ăng-ten; **mặc sơ mi cộc tay** (D-014) | Muốn: cái gì hỏng cũng sửa được. Cần: được tin, kể cả khi tháo ra rồi không lắp lại được | MB §2 Trang phục: dân làng; MB §2 Nông nghiệp: công cụ, phơi (máy tuốt); MB §5 Tre (cột ăng-ten) | Lém lỉnh, tự tin quá: "Dễ ợt! ...Ơ, con ốc này ở đâu ra?" |
| Dậu (gà) | Người đọc loa truyền thanh xã | Muốn: cả xóm nghe kịp mọi tin. Cần: có người đáp lời mình | MB §2 Trang phục: dân làng; loa theo MB §2 Âm thanh, karaoke, loa | Dõng dạc, đúng giờ: "Alô alô, bà con chú ý: chiều nay có mưa rào." |
| Tuất (chó) | Bảo vệ kho thóc hợp tác xã, tuần đêm; chỉ việc chuồng trại *(guessed)*; **mặc sơ mi cộc tay** (D-014) | Muốn: không mất một hạt thóc. Cần: nhận người mới là người nhà | MB §2 Trang phục: dân làng; đèn bão theo MB §2 Đồ vật, nội thất | Cảnh giác rồi mừng rỡ: "Ai đấy? À, nhà mới! Vào đi, vào đi!" |
| **Hợi (lợn)** ★MVP | Đầu bếp nấu cỗ, giữ vườn rau | Muốn: mâm nào cũng đủ người. Cần: kéo người mới vào mâm | MB §2 Trang phục: dân làng; MB §5 Nhôm, gang, đồng (mâm, nồi) | Hồn hậu, giục ăn: "Ngồi xuống đã, đói thì sao mà làm." |

- **MVP thêm Tuất** (chuồng trại, D-009, 2026-12-05). **Vì sao 3 con MVP ban đầu** (brief: 3 NPC trong MVP): mỗi con chỉ việc một nhóm công trình trong lô. Sửu lo ruộng (F1 có sẵn), Thân lo máy móc, Hợi lo cây cối và vườn. Cả ba làm việc ngay trong lô người chơi, nên MVP kể được chuyện khi chưa có bản đồ xóm.
- **Không con giáp nào chăn chính loài mình.** Hợi không nuôi lợn, Dậu không nuôi gà, nên chuồng trại do Tuất chỉ việc *(guessed)*.
- **Trẻ con:** chỉ là NPC nền (con giáp nhỏ), không có tên riêng trong bible này.

## 4. Structure
Game sống, không có kết. Mạch chủ đề của mỗi người chơi: **người lạ → được nhờ → được mời → được chúc Tết → mở sân đón xóm.**

| Chương / sự kiện | Nhịp truyện | Nơi | Động từ mới |
|---|---|---|---|
| **0. Ngày đầu về xóm** (MVP) | Người mới về lô nhà ba gian còn trống. Sửu chỉ gặt thửa F1, Thân dựng công trình máy đầu tiên, Hợi mời "bữa cơm ra mắt" ngay trong lô | Lô nhà (F1, ô L/R đầu) | gặt; mở ô và đặt công trình; chọn 1 trong 3 thẻ |
| **0b. Chào xóm** (MVP, sau bước 5 của build order) | Hợi nhờ mang rau sang nhà bên. Lần đầu đi bộ trong xóm, thấy người chơi khác | Đường làng, lô hàng xóm | đi bộ; chào (emote); ghé nhà người khác |
| 1. Vụ mùa | Mưa rào bất chợt; nhờ nhau mà quen nhau | Ruộng, sân gạch | cào thóc khi mưa; giúp nhà bên (đổi công) |
| 1b. Trung thu | Trẻ con rước đèn ông sao, Thìn kể chuyện, Hợi bày mâm phá cỗ | Sân đình | làm và treo đèn; góp món vào mâm chung |
| 2. Vụ chiêm | Gieo mạ trong rét đầu vụ; Tỵ đi phát lá xông | Ruộng, nhà Tỵ | che mạ; tặng quà hàng xóm |
| 2b. Tết (se lạnh, mưa phùn) | Cả xóm gói bánh chưng. Hệ thống treo cờ trang trọng. **Mốc thuộc về:** tên người mới có trong vòng chúc Tết của các con giáp | Sân đình, các lô | góp lá, gạo; chúc Tết từng nhà; dán câu đối |
| Lặp lại: Cúp điện | Dậu báo qua loa. Cả xóm cầm đèn dầu về một sân, không có TV; Thìn kể chuyện, Mùi hát, ngồi chờ điện | Sân đình, về sau là sân của một người chơi | thắp đèn; trải chiếu; mở sân nhà mình đón xóm |
| Lặp lại: Phơi thóc | Sân chật thì lấn ra đường; Dần nhắc khéo rồi cào giúp. Không thưởng việc lấn đường (MB §7) | Đường liên xã | phơi, dọn gọn; cào giúp nhà khác |
| Lặp lại: Karaoke | Mùi mở loa thùng, hai nhà hát đối | Lô Mùi, lô người chơi | hát đối; vỗ tay |
| Lặp lại: Chợ phiên | Ngọ thồ hàng; Tý buôn tin | Chợ | bán, đổi nông sản; nhận việc vặt |

- **MVP chỉ có chương 0 và 0b.** Mọi sự kiện xóm nằm ngoài MVP, đúng như brief.
- **Lịch** *(guessed)*: lễ (Trung thu, Tết) theo âm lịch thật, cả server cùng lúc. Vụ lúa trong lô là vòng idle nén ngắn; "vụ mùa / vụ chiêm" chỉ là mùa trang trí và mùa sự kiện. `/map-systems` chốt.
- **Người mới có lô thế nào** *(guessed)*: dọn về một lô có sẵn nhà ba gian và không kể chi tiết chuyện mua. Như vậy tránh phải dựng cốt truyện gia đình, dễ hiểu với người chơi quốc tế, và khớp với "mua thêm lô" sau này.

## 5. Cases / episodes
Game không có vụ án; mỗi khối dưới đây là một **tập sự kiện**. Mỗi khối ghi: nguồn (MB), bối cảnh, điều xảy ra, điều người chơi thấy đầu tiên, các nhịp và cái kết ấm.

**E0. Ngày đầu về xóm** (MVP)
- Nguồn: MB §2 Kiến trúc: nhà (nhà ba gian); MB §2 Nông nghiệp: mùa vụ.
- Thấy đầu tiên: lô có nhà, sân gạch, thửa F1 lúa chín, 11 ô cắm cọc dây. Sửu đứng ở bờ ruộng.
- Nhịp:
  1. Sửu dạy gặt.
  2. Có tiền và kinh nghiệm thì mở ô; Thân dựng máy đầu tiên, tháo ra lắp vào một lần cho vui.
  3. Hợi bê mâm sang: "bữa cơm ra mắt" ở hiên.
- Kết: hiên nhà mình lần đầu có khách.

**E0b. Chào xóm** (MVP)
- Nguồn: MB §2 Kiến trúc: sân, cổng, giếng, ao, lũy tre; MB §2 Xe cộ.
- Thấy đầu tiên: Hợi đưa rổ rau, chỉ ra cổng ngõ.
- Nhịp:
  1. Ra đường làng, xe đạp đi qua, loa cột vọng tin.
  2. Đến lô hàng xóm (người chơi thật, hoặc nhà vắng chủ).
  3. Chào bằng emote.
- Kết: hàng xóm, hoặc NPC thay mặt khi chủ vắng, đáp lễ một món nhỏ.

**E1. Đêm cúp điện**
- Nguồn: MB §2 Điện, TV (`owner`); MB §4 bài hồi ức báo chí; AB §2(f).
- Thấy đầu tiên: điện tắt cả xóm, Dậu nói qua loa pin *(guessed: loa xã có chạy được khi cúp điện không cần kiểm)*.
- Nhịp:
  1. Thắp đèn dầu.
  2. Mọi người cầm đèn về sân đông đèn nhất.
  3. Thìn kể chuyện con giáp.
  4. Mùi hát mộc.
- Kết: điện có lại, cả xóm "ồ" lên. Không có TV, không có cảnh thiếu thốn.

**E2. Mưa rào, cào thóc**
- Nguồn: MB §2 Nông nghiệp: công cụ, phơi; AB §2(h).
- Thấy đầu tiên: bóng mây quét qua sân, Mão kêu "mưa à?".
- Nhịp:
  1. Cào thóc của mình.
  2. Chạy sang cào giúp nhà bên.
- Kết: tạnh mưa, hai nhà cười vì ướt hết. Giúp nhà bên được cộng tình cảm, kể cả khi không cứu kịp hạt nào.

**E3. Phơi thóc ra đường**
- Nguồn: MB §2 Nông nghiệp: công cụ, phơi; MB §7 Phơi thóc.
- Thấy đầu tiên: Dần đứng giữa đường, nón trên tay *(chưa vẽ đồng phục)*.
- Nhịp:
  1. Dần nhắc khéo.
  2. Người chơi dọn gọn vào sân.
  3. Dần cào giúp.
- Kết: đường thông. Không có thưởng cho việc lấn đường.

**E4. Karaoke**
- Nguồn: MB §2 Âm thanh, karaoke, loa.
- Thấy đầu tiên: loa thùng nhà Mùi rung, lá tre rung theo.
- Nhịp:
  1. Mùi mời hát.
  2. Hai nhà hát đối.
  3. Tuất sủa theo nhịp.
- Kết: "Bài cuối thật đấy!" Lại thêm một bài nữa.

**E5. Trung thu**
- Nguồn: MB §2 Ăn uống, lễ hội.
- Thấy đầu tiên: trẻ con cầm đèn ông sao đi qua ngõ.
- Nhịp:
  1. Làm và treo đèn ở hiên.
  2. Góp món vào mâm chung ở sân đình.
  3. Phá cỗ trông trăng.
- Kết: mâm có thêm món của người mới.

**E6. Tết** (mốc thuộc về)
- Nguồn: MB §2 Ăn uống, lễ hội (`[unsourced]`); MB §2 Cờ, khẩu hiệu (`owner`); AB §2(g).
- Thấy đầu tiên: mưa phùn, hệ thống treo cờ đúng mẫu ở các lô.
- Nhịp:
  1. Góp lá, gạo gói bánh chưng.
  2. Các con giáp đi chúc Tết từng nhà, và nhà người mới có trong vòng.
  3. Dán câu đối.
- Kết: Hợi nói "nhà mình". Chủ đề khép một vòng.

**E7. Chợ phiên**
- Nguồn: MB §2 Ăn uống, lễ hội (chợ phiên); MB §2 Xe cộ.
- Thấy đầu tiên: Ngọ thồ hàng vội qua cổng.
- Nhịp:
  1. Bán, đổi nông sản.
  2. Tý kể tin.
  3. Nhận việc vặt.
- Kết: Ngọ chịu ngồi uống chén nước chè.

## 6. Mystery logic check
Không phải game trinh thám nên không có suy luận. Thay vào đó là bảng kiểm "công bằng sự kiện" cho game realtime:

| Tập | Người chơi offline có bị phạt? | Cần trả tiền mới tham gia? | Xử lý |
|---|---|---|---|
| E1 Cúp điện | Không; nhà vắng chủ vẫn sáng đèn bão | Không | Mốc "mở sân" có thể đạt ở lần sau |
| E2 Mưa | Không mất thóc khi offline *(guessed)* | Không | Mưa chỉ làm chậm phơi, không xoá sản lượng |
| E5, E6 Lễ | Lễ kéo dài nhiều ngày | Không; đồ IAP chỉ là trang trí | Mốc thuộc về không bán bằng tiền |
| E0, E0b | Chơi một mình được | Không | NPC thay hàng xóm khi xóm vắng |

## 7. Narrative → systems hooks
`/map-systems` đọc danh sách này.
1. **Thoại NPC ngắn** (một hai câu, bong bóng) và kịch bản onboarding E0, E0b.
2. **Nhờ việc** (việc vặt từ NPC và hàng xóm): mang đồ, cào giúp, góp món.
3. **Tình làng nghĩa xóm:** chỉ số thân thiết theo từng NPC và từng hàng xóm; chi tiết là của systems.
4. **Đồng hồ, thời tiết, cúp điện dùng chung** cho cả xóm (server), có báo trước qua **loa xã** (UI thông báo).
5. **Điểm tụ họp:** một sân (đình hoặc lô người chơi) làm nơi tụ khi có sự kiện; cờ "mở sân".
6. **Mâm chung, nồi chung:** góp vật phẩm vào việc chung của xóm.
7. **Emote** (chào, vỗ tay, hát) và **thăm nhà** người khác.
8. **Hiển thị nhà vắng chủ** (câu hỏi còn mở ở layout-plan).
9. **Tủ đồ** cho nhân vật người chơi; **bảng tên** (AB §4).
10. **Lịch lễ** theo âm lịch, kèm **hệ thống treo cờ** (chỉ hệ thống đặt, AB §4).
11. **Chợ phiên:** bán, đổi.
12. **Bản địa hoá** VI và EN, vì đã chọn thị trường quốc tế (xung đột với `technical-preferences.md` ghi chỉ có tiếng Việt).
13. **Kho truyện của Thìn:** đoạn kể ngắn, mở dần qua các đêm cúp điện.

## 8. Canon log
- Người chơi là **người**, chibi, một thiết kế chung; 12 con giáp là NPC (Mão mèo, Mùi dê, Sửu trâu).
- Tết có pháo nổ (D-003). Không có chọi trâu; thay bằng hội thi trâu khoẻ, trâu đẹp (D-002).
- Không có phản diện. Công an xã (Dần) hiền và hay giúp.
- Không con giáp nào chăn chính loài mình; vật nuôi là thú bốn chân, không nói.
- Cúp điện: không có TV, chỉ đèn dầu, kể chuyện, hát.
- Tết: se lạnh, mưa phùn. Cờ chỉ do hệ thống treo, trang trọng.
- Mốc thuộc về là **vòng chúc Tết**; không bán được bằng tiền.
- Giờ, thời tiết, lễ là chung cả xóm; nhịp truyện là riêng từng người.
- MVP có 4 NPC: Sửu (ruộng), Thân (máy), Hợi (cây, vườn), Tuất (chuồng trại; D-009).
- Đồng phục công an chưa được vẽ cho tới khi MB §8 câu 1 có nguồn. Chưa dùng ảnh trả phí cho Dần.
