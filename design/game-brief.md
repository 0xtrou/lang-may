# Game Brief: Làng Mây

## In your words
- "trọng tâm là game xây nhà cho mình em nhé. confirm nếu em hiểu."
- "build sẵn ground có nhà, unlock thêm bằng exp và tiền cho các công trình phụ em nhé."
- "thiếu công trình rồi, em xem plan là có bao nhiêu công trình, khả năng mở rộng thế nao, tránh làm game bị đổi layout nhé"
- "không được cụ thể cây gì con gì nhé, chỉ là khoảnh đất đó, sau đó mới chọn công trình lên đó (máy móc, cây cối, chuồng trại, ...)"
- "cho anh 1 map khu phố luôn đi, thế giới mở luôn đi em, nhưng chỉ được modify nhà của mình thôi, sau anh muốn cho mua thêm đất, mua nhà ,..."
- Trả lời: hàng xóm là người chơi thật; điều khiển nhân vật đi bộ; realtime trong xóm.
- Lựa chọn ở `/game-research` (2026-12-05): F2P + IAP đồ trang trí (bán thẳng, không gacha; vé mùa; quảng cáo thưởng tự chọn); thị trường quốc tế ngay từ đầu; cảm giác số một là tình làng nghĩa xóm; phong cách sa bàn thu nhỏ (tilt-shift); làng đồng bằng Bắc Bộ thập niên 1990.
- Quyết định đã khoá trong `design/concept/vision.md`: cư dân 12 con giáp; thăm làng bất đồng bộ; mobile trước; 3D sa bàn có bóng đổ thật, vòng chơi idle, chọn 1 trong 3 thẻ nâng cấp.

**Pitch:** Dựng dần mảnh vườn nhà mình ở một làng quê Bắc Bộ thập niên 90: ruộng lúa tự làm ra tiền, mỗi cấp mở thêm một khoảnh đất để dựng máy móc, cây cối hay chuồng trại, và 12 con giáp hàng xóm ghé qua giúp một tay. *(guessed)*

**Genre:** cozy idle xây nhà và làm vườn trong một xóm thế giới mở, nhiều người chơi realtime.

**Controls:** joystick ảo điều khiển nhân vật đi bộ khắp xóm; chạm để thu hoạch, chọn công trình trong lô của mình; màn hình ngang (`owner` 2026-12-05). *(guessed: joystick)*

**Question:** Mở khoá từng công trình phụ bằng exp và tiền có đủ thoả mãn để người chơi quay lại mỗi ngày không? *(guessed)*

**Hooks:** khu vườn Bắc Bộ 199x có đồ vật đúng thời đại; hàng xóm là 12 con giáp, mỗi con một nghề; bạn bè ghé giúp kiểu "đổi công" ngày xưa. *(guessed)*

**Intent:** thất bại nhẹ hoặc không có thất bại (theo vision: chuyện vui, cozy). *(guessed)*

## Look and references
- Look: sa bàn 3D thu nhỏ kiểu tilt-shift, nắng ấm, bóng đổ thật. Mảnh đất vuông có lũy tre bao quanh, nhà ba gian lợp ngói đỏ, sân gạch. Bảng màu: xanh lúa, đỏ ngói, vàng rơm, nâu đất. Chi tiết riêng: mỗi công trình mở khoá "mọc lên" kèm một con giáp đang làm việc ở đó. Mọi thứ đều được vẽ, không emoji. *(guessed)*
- References: Hay Day (mục tiêu chung khu phố, vé mùa bán tiện nghi), Cats & Soup (xem động vật làm việc là nội dung), Animal Crossing (khoe nhà khi thăm nhau). Nguồn: `design/research/research-brief.md`.
- View: 3D · Camera: nhìn chéo từ trên xuống khoảng 45°, xoay và thu phóng, không đi tự do. *(guessed)*

## First minute
Mở game là thấy ngôi nhà ba gian giữa vườn, Sửu (trâu) đứng cạnh một thửa ruộng chín. Người chơi chạm để gặt, thóc bay ra thành tiền và exp. Lên cấp 2, ba thẻ hiện ra, mỗi thẻ một công trình khác nhóm. Một ô đất trống mở ra; người chơi chọn công trình đầu tiên đặt lên đó và nó mọc lên ngay. Đây là lúc cái hay của game lộ ra lần đầu. *(guessed)*

## Challenge
Từ phút 5–10, tiền và exp để mở công trình kế tiếp tăng dần; người chơi phải chọn giữa mở rộng ruộng (thêm thu nhập) hay xây công trình (tiện ích, đẹp nhà). Không thua; chọn chưa tối ưu chỉ làm chậm tiến độ. Về sau có thêm thời tiết (mưa thì phải cào thóc vào) và yêu cầu nhỏ từ hàng xóm. *(guessed)*

## Core loop
- Ruộng và công trình tự làm ra thóc, tiền, exp, kể cả khi vắng mặt.
- Quay lại, thu hoạch, tiêu tiền.
- Lên cấp thì chọn 1 trong 3 thẻ để mở hoặc nâng cấp công trình phụ; vườn đẹp và giàu thêm.
- Ghé làng bạn xem nhà, giúp một tay, nhận "tình cảm" để mở đồ đặc biệt. *(guessed)*

## Goal & fail state
- Mục tiêu: dựng đủ một khu vườn hoàn chỉnh quanh ngôi nhà. Một phiên chơi trọn vẹn khi mở được hoặc nâng cấp được ít nhất một công trình. Không có thất bại. *(guessed)*

## Features
- [ ] Khu đất dựng sẵn có nhà chính, camera sa bàn xoay và thu phóng
- [ ] Ruộng lúa idle: thu hoạch ra tiền và exp, có thu nhập khi vắng mặt
- [ ] 12 ô đất cố định (`design/concept/layout-plan.md`): mở ô bằng cấp (exp) và tiền, rồi chọn công trình đặt lên ô (máy móc, cây cối, chuồng trại...)
- [ ] Thẻ chọn 1 trong 3 khi lên cấp
- [ ] Hàng xóm con giáp làm việc ở công trình: 4 con trong bản đầu: Sửu, Thân, Hợi, Tuất (thin stand-in; D-009)
- [ ] Xóm thế giới mở: đi bộ giữa các lô, thấy người chơi khác realtime; chỉ sửa được lô của mình
- [ ] Cửa hàng đồ trang trí, chưa có thanh toán thật (thin stand-in)

## Your systems
- xây nhà, mở khoá công trình phụ · in the slice
- exp và tiền · in the slice
- ruộng lúa idle · in the slice *(guessed)*
- thẻ chọn 1 trong 3 · in the slice *(guessed)*
- 12 con giáp hàng xóm · thin stand-in *(guessed)*
- xóm thế giới mở, realtime · in the slice *(guessed)*
- mua thêm đất, mua nhà · later
- IAP đồ trang trí, vé mùa, quảng cáo thưởng · later *(guessed)*

## Keep
-

## Avoid
- Gacha, hộp may mắn trùng đồ ("bán thẳng, không gacha")
- Đồ chỉ có thời bao cấp (trước 1989) trừ khi là đồ cũ; smartphone, xe hơi hiện đại, nhà kiểu 2010 (CLAUDE.md)
- Chế giễu cái nghèo (CLAUDE.md)

## Out of scope
- Tự đặt tường, phòng tự do; công trình chiếm nhiều ô; dời nhà hay đổi bố cục khu đất
- Mua thêm đất, mua nhà (để sau, xóm đã chừa lô trống)
- Thông báo đẩy
- ~~Tài khoản~~: đã vào phạm vi, đăng nhập ngay từ M2 (`owner` 2026-12-05, `production/decisions.md` D-004)
- Sự kiện xóm (cúp điện với đèn dầu, không TV; karaoke; phơi thóc giữa đường): để sau MVP, nằm trong roadmap M3–M4 (`production/roadmap.md`)
- Đủ 12 con giáp: bản đầu chỉ có 4 con (D-009)
- Thanh toán thật, vé mùa, quảng cáo

## Build order
1. Khu đất, nhà chính, một thửa ruộng idle, mở được ô đất đầu tiên bằng exp và tiền rồi đặt một công trình lên đó. Đây là phần cần chứng minh trước: mở khoá có vui không.
2. Thẻ chọn 1 trong 3 khi lên cấp, thêm 4–5 công trình.
3. Thu nhập khi vắng mặt và màn hình "trong lúc bạn đi vắng".
4. 3 hàng xóm con giáp làm việc ở công trình.
5. Xóm: đi bộ giữa các lô, hai người chơi thấy nhau realtime (cần ADR backend trước).
6. Cửa hàng đồ trang trí, chưa có thanh toán.

---
**Kill condition:** sau hai vòng chỉnh, việc mở công trình mới vẫn không làm người chơi thử muốn quay lại hôm sau. *(guessed)*

**Who it's for / what they feel:** người chơi cozy mobile toàn cầu; cảm giác tình làng nghĩa xóm, nhà mình mỗi ngày một đẹp thêm.

**Games you love / don't:** chưa có (Hay Day, Cats & Soup, Animal Crossing là tham khảo từ research).
