# Research Brief: Làng Mây

> Viết bởi `/game-research`, 2026-12-05. Là đầu vào của `/brainstorm`. Mỗi khẳng định có nguồn ở §8 hoặc gắn `[assumption]`. Tiêu đề mục giữ tiếng Anh theo template để các skill sau đọc được.

## 1. Question
- **Đang quyết định gì:** thể loại cozy idle farming 3D sa bàn trên mobile, mô hình F2P, phạm vi một làng quê Bắc Bộ thập niên 1990 với cư dân 12 con giáp, thăm làng bất đồng bộ.
- **Đã chốt (chủ dự án, 2026-12-05):**
  - Kiếm tiền: **free-to-play + IAP đồ trang trí**.
  - Thị trường: **quốc tế ngay từ đầu**.
  - Cảm giác số một: **tình làng nghĩa xóm** (sang chơi, giúp nhau, khoe nhà).
- **Điều sẽ làm đổi ý:**
  - Playtest cho thấy người chơi quốc tế không hiểu các chuyện vui 199x (phơi thóc giữa đường, cúp điện xem TV) nếu thiếu lời giải thích.
  - Tính năng thăm làng không làm người chơi quay lại nhiều hơn. Chưa có số liệu công bố riêng cho việc tặng quà và thăm nhà, xem §5.
  - Chi phí server cho multiplayer quá cao so với doanh thu IAP trang trí.

## 2. Target players
| Segment | Platform and session length | What they already play | What they pay for |
|---|---|---|---|
| Người chơi cozy mobile toàn cầu, phần lớn 25–45 tuổi `[assumption]` | Điện thoại, nhiều phiên 2–5 phút mỗi ngày (thu hoạch, đơn hàng) `[assumption]` | Hay Day, Township, Cats & Soup, Pocket Camp | Đồ trang trí, vé mùa, gói tiện ích |
| Fan Animal Crossing / Stardew thích khoe nhà | Mobile và Switch, phiên dài hơn vào cuối tuần `[assumption]` | Animal Crossing: New Horizons, Stardew Valley | Trang trí, tiện nghi; ghét gacha (xem Pocket Camp ở §3) |
| Người Việt và kiều bào nhớ làng quê | Mobile, Việt Nam và nước ngoài | Game F2P phổ biến; game indie Việt viral trên Steam | Đồ Tết, Trung thu, đồ hoài niệm (TV đen trắng, karaoke) `[assumption]`; giá cần theo khu vực |
| Người tò mò văn hoá châu Á | Mobile, Steam | Brother Hai's Phở, game có 12 con giáp (match-3, merge) | Nội dung độc đáo, câu chuyện |

## 3. Reference games (5–10)
| Game | Year · engine · price | Genre tags | Core loop | What we take | What we avoid | Source |
|---|---|---|---|---|---|---|
| Hay Day (Supercell) | 2012 iOS · không rõ engine · F2P + IAP, Farm Pass từ 12/2020 | nông trại, chuỗi sản xuất, giao dịch, xã hội | Trồng, thu hoạch, chế biến, giao đơn, mở rộng; khu phố tới 30 người, Derby hằng tuần | Mục tiêu chung của khu phố làm lý do quay lại; vé mùa bán tiện nghi, không bán sức mạnh | Bạn bè không có mục đích rõ: người mới không biết kết bạn để làm gì. Phải cho thấy lợi ích của việc giúp và thăm ngay phiên đầu | [S1][S2][S3][S4] |
| Animal Crossing: Pocket Camp (Nintendo) | 2017 · Unity · F2P + IAP, thuê bao, hộp may mắn Fortune Cookie; server đóng 28/11/2024, thay bằng bản offline trả phí | cư dân động vật, trang trí, sưu tầm | Làm việc vặt cho cư dân động vật, nhận nguyên liệu, chế tạo, trang trí, thăm trại bạn | Cư dân động vật nhờ việc và thân dần; trang trí chính là phần thưởng | Hộp may mắn trùng đồ; phụ thuộc server: khi đóng thì mất phần xã hội, người chơi trả tiền lần nữa cho bản ít tính năng hơn | [S5][S6][S7][S8] |
| Township (Playrix) | 2013 · không rõ engine · F2P + IAP | nông trại + xây thị trấn, sự kiện match-3 | Trồng trọt, nhà máy, giao đơn bằng tàu, máy bay, thuyền; xây thị trấn | Ruộng và làng trong cùng một khung nhìn; đơn hàng chở bằng xe cộ tạo dòng chảy nhìn thấy được trong làng | Áp lực sự kiện liên tục, ghép thêm thể loại khác vào | [S9][S10][S11] |
| Cats & Soup (Hidea) | 2021 · không rõ engine · F2P + IAP, quảng cáo `[assumption]` | idle, sưu tầm động vật, cozy | Động vật tự nấu, người chơi thu tiền, nâng cấp quầy, mở khoá con mới, trang trí | Vòng idle có động vật làm việc đạt quy mô toàn cầu (50 triệu lượt tải 10/2023); xem các con vật làm việc chính là nội dung | Idle mà không có lựa chọn: thẻ chọn 1 trong 3 của mình phải luôn có ý nghĩa `[assumption]` | [S12][S13] |
| Usagi Shima (một người làm) | 2023 · Godot · F2P + IAP `[assumption]` | idle, sưu tầm, trang trí đảo | Đặt đồ trang trí, thỏ ghé thăm rồi dọn đến ở | Game nhỏ có bản sắc hình ảnh mạnh vẫn có khán giả toàn cầu; trang trí thu hút cư dân | Phải tính việc bảo trì engine và SDK từ đầu để app không bị gỡ khỏi store `[assumption]` | [S14][S15] |
| Tsuki Adventure (HyperBeard) | 2018 `[assumption]` · không rõ engine · F2P + IAP | idle thụ động, làng nhỏ | Ghé xem nhân vật tự sống trong làng, mua đồ cho nhân vật | Nhịp "ghé xem": làng vẫn sống khi người chơi vắng mặt | Kiếm tiền yếu: các game cùng hãng ước dưới 10 nghìn USD mỗi tháng dù hàng triệu lượt cài | [S16][S17] |
| Stardew Valley (lân cận: life sim) | 2016 · premium | life sim nông trại, quan hệ dân làng | Làm ruộng ban ngày, kết thân dân làng, lễ hội | Dân làng có lịch sinh hoạt và lễ hội làm làng ấm áp; hơn 50 triệu bản, nhu cầu làng quê lâu bền | Không phải mô hình F2P; độ sâu và phiên chơi dài của bản PC không hợp mobile | [S18][S19] |
| Animal Crossing: New Horizons (lân cận: trang trí và thăm nhà) | 2020 · premium Switch | life sim, trang trí nhà và đảo, thăm nhà | Thu thập, chế tạo, trang trí, mời cư dân, thăm đảo bạn | Khoe nhà đẹp thúc đẩy chia sẻ; thăm nhau để khoe chứ không phải để thi đấu; 50,29 triệu bản | Thăm nhà cùng lúc theo thời gian thực quá nặng cho mobile; mình dùng ảnh chụp làng bất đồng bộ `[assumption]` | [S20] |
| Brother Hai's Phở Restaurant (game Việt) | 2025 · Godot · miễn phí trên Steam | nấu ăn, kinh dị, văn hoá Việt | Bán phở, sự kiện kinh dị theo cốt truyện | Đời sống Việt thường ngày (món ăn, phố xá) hút khán giả quốc tế: Very Positive trên Steam; Bánh Mì Bách Khoa bán hơn 10.000 bản trong hai tuần | Tông kinh dị; viral một lần mà không có kế hoạch dài hạn | [S21][S22][S23][S24] |

**Khoảng trống:**
- Không tìm thấy game làng cozy nào có cư dân là 12 con giáp. Các game con giáp hiện có là match-3, idle RPG và merge [S25].
- Game nông trại chủ đề Việt duy nhất tìm thấy là một game pixel về miền Tây trên Steam, dự kiến ra 8/2026 [S26].

## 4. Genre map
- **Thể loại lân cận và vị trí của mình:**
  - Mình nằm giữa ba nhóm: idle-incremental (Cats & Soup), farming social F2P (Hay Day, Township) và life sim trang trí (Animal Crossing).
  - Ít chuỗi sản xuất hơn Township, nhiều "người" hơn Cats & Soup.
  - Thăm nhà bất đồng bộ, không theo thời gian thực như Animal Crossing.
- **Những gì người chơi chờ đợi sẵn (theo `.claude/genres/chipsets/`):**
  - *idle-incremental:* thu nhập khi vắng mặt, kèm màn hình "trong lúc bạn đi vắng"; mua gì cũng thấy ngay trên màn; mốc thưởng luôn ở ngay trước mặt.
  - *farming-life-sim:* ruộng nhìn là biết đã làm gì; cây không chết khi lỡ tưới, chỉ chờ thêm; có hàng xóm nhớ món quà người chơi tặng.
  - *async-multiplayer:* không vội; người chơi nhận được lời cảm ơn khi giúp; màn hình đầu cho biết bạn bè đã làm gì trong lúc mình vắng mặt.
- **Khoảng trống chưa ai làm:**
  - Một làng quê Việt 199x có thật về đồ vật và phong tục.
  - Cư dân là 12 con giáp, mỗi con một nghề.
  - Chuyện vui cả xóm biến thành sự kiện chơi cùng nhau: cúp điện kéo sang nhà có TV, hát karaoke đối đáp, cào thóc giúp hàng xóm. Các game tham khảo chỉ có thăm nhà và tặng quà chung chung.

## 5. Market and platform
- **Store, thiết bị, điều khiển:**
  - iOS và Google Play trước, chơi dọc bằng một tay `[assumption]`.
  - Steam sau (ghi trong `docs/engine-reference/unity/VERSION.md`). Ghi chú cũ đó nói WebGL trước; nay chủ dự án chọn mobile trước, cần thống nhất trong ADR.
- **Giá và cách kiếm tiền đã thấy:**
  - F2P + IAP là chuẩn của nhóm nông trại mobile.
  - Vé mùa của Hay Day làm chi tiêu tăng 62% so với tháng trước [S4].
  - Giá theo khu vực, chặn tặng quà từ vùng giá rẻ sang vùng giá cao [S27].
  - Hộp may mắn trùng đồ bị chê [S6].
  - Đóng server rồi bán bản offline 19,99 USD bị phản ứng [S8].
  - Game cozy thiếu mô hình kiếm tiền rõ thì doanh thu rất thấp [S17].
- **Tín hiệu thị trường:**
  - Nông trại mobile năm 2025: 955 triệu USD (giảm 2%), 317 triệu lượt tải; Township chiếm hơn 42% doanh thu IAP của nhóm, nên thị trường tập trung và đã bão hoà [S28].
  - Township: hơn 2,1 tỷ USD trọn đời, khoảng 45 triệu USD mỗi tháng [S11][S29].
  - Pocket Camp: hơn 250 triệu USD trọn đời, 67% từ Nhật [S30].
  - Cats & Soup: 50 triệu lượt tải [S13].
  - Khoảng 375 game gắn thẻ cozy ra mắt trên Steam năm 2024, rất đông [S31].
  - Có các ước tính "thị trường game cozy ~1 tỷ USD" nhưng không rõ phương pháp, độ tin cậy thấp [S32].
  - Steam có đợt "Viet Indie Week" [S33]; game Việt viral nhưng chưa thành thương hiệu lâu dài [S24].
- **Bằng chứng cho tính năng xã hội:**
  - Tính năng xã hội là yếu tố dự báo giữ chân mạnh nhất ở giai đoạn cuối game, nhưng số liệu từ game PC, không phải mobile [S34].
  - Meta nói người có bạn trong game ở lại lâu hơn, nhưng không đưa con số [S35].
  - Giá trị của tặng quà và thăm nhà vẫn là giả thuyết, cần tự đo bằng analytics `[assumption]`.

## 6. Style and material candidates
**Phong cách**

| Candidate | Visual and cultural source | Fits the genre because | Risk |
|---|---|---|---|
| **Sa bàn thu nhỏ (tilt-shift)** (**chọn**) | Mô hình sa bàn, nhiếp ảnh tilt-shift, nắng và bóng đổ thật | Cả làng nằm gọn trong một khung hình điện thoại; idle cần nhìn thấy làng lớn dần; khớp với ảnh concept hiện có | Dễ lẫn với nhiều game cozy 3D khác; nét riêng phải đến từ đồ vật 199x và 12 con giáp |
| Tò he / đồ chơi dân gian (đã cân nhắc) | Tò he bột gạo, đồ chơi Trung thu | Nhân vật mềm, màu tươi, rất Việt | Không được chọn lần này |
| Bảng màu tranh Đông Hồ (đã cân nhắc) | Màu khoáng trên giấy dó | Hợp UI, thẻ, sự kiện Tết | Hơi cổ so với 199x; không được chọn |
| Ảnh phim màu 199x (đã cân nhắc) | Ảnh phim, lịch treo tường thập niên 90 | Hoài niệm, đúng thời đại | Không được chọn; có thể dùng làm gợi ý chỉnh màu ánh sáng |

**Chất liệu**

| Candidate | Visual and cultural source | Fits the genre because | Risk |
|---|---|---|---|
| **Đồng bằng Bắc Bộ thập niên 1990** (**chọn**) | Lũy tre, đình làng, ao, giếng, cổng làng, nhà ba gian, hai vụ chiêm–mùa, Tết có mùa đông | Khớp vision; mùa vụ rõ cho vòng nông trại; nhiều lễ hội cho sự kiện theo mùa | Cần nguồn chuẩn cho đồ vật 199x để không lẫn với thời bao cấp (trước 1989) |
| Miền Tây Nam Bộ (đã cân nhắc) | Kênh rạch, xuồng, chợ nổi | Màu tươi, nắng quanh năm | Có thể làm bản mở rộng sau |
| Pha trộn nhiều vùng (đã cân nhắc) | — | — | Mất tính nhất quán |
| Kho truyện: tích 12 con giáp Việt (Mèo thay Thỏ), cổ tích Việt | Truyện dân gian | Cho mỗi con giáp một chuyện và lý do có mặt trong làng | Phải kiểm nguồn ở `/material-bible`, `/story-bible` |

## 7. Findings → decisions to carry into /brainstorm
- **Genre:** cozy idle farming kèm thăm làng bất đồng bộ; chọn 1 trong 3 thẻ nâng cấp (chủ dự án đã khoá ở vision.md).
- **Platform:** mobile trước (iOS, Android), thị trường quốc tế ngay từ đầu; Steam sau.
- **Style direction (shortlist):** sa bàn thu nhỏ (tilt-shift), 3D có bóng đổ thật.
- **Material shortlist:** đồng bằng Bắc Bộ thập niên 1990; kho truyện 12 con giáp Việt.
- **Monetization:**
  - Bán thẳng đồ trang trí, không gacha.
  - Vé mùa theo lễ, Tết (bán tiện nghi và đồ trang trí, không bán sức mạnh).
  - Quảng cáo thưởng do người chơi tự chọn.
  - Giá theo khu vực: đã cân nhắc, chưa chọn.
- **Ghi chú cho /brainstorm (rút ra từ research, chưa phải quyết định):**
  - Cho người chơi thấy lợi ích của việc giúp và thăm bạn ngay phiên đầu (bài học từ Hay Day).
  - Có đường lui chơi offline khi tắt server (bài học từ Pocket Camp).
  - Chuyện vui 199x cần một câu giải thích nhẹ nhàng cho người chơi quốc tế.

## 8. Sources
- [S1] https://wikipedia.com/wiki/Hay_Day
- [S2] https://apps.apple.com/app/id506627515
- [S3] https://gamedeveloper.com/business/game-monetization-design-analysis-of-hay-day
- [S4] https://gameworldobserver.com/2021/04/15/sensor-tower-on-revenue-increases-in-mobile-games-following-battle-pass-season-pass-implementation
- [S5] https://nintendoeverything.com/animal-crossing-pocket-camp-made-with-unity/
- [S6] https://imore.com/animal-crosssing-pocket-camps-slow-revenue-gains-means-were-not-being-forced-pay-play
- [S7] https://gamedeveloper.com/business/animal-crossing-pocket-camp-is-shutting-down-in-november-then-reopening-as-a-paid-game
- [S8] https://gamesradar.com/games/animal-crossing/im-still-not-over-new-horizons-and-now-nintendo-is-ending-support-for-another-animal-crossing-game-in-favor-of-a-new-paid-version-with-fewer-features
- [S9] https://apps.apple.com/us/app/township/id638689075
- [S10] https://gamedevreports.substack.com/p/appmagic-mobile-casual-games-in-h125
- [S11] https://mobilegamer.biz/playrixs-township-is-10-and-still-growing-after-2-1bn-revenue-600m-downloads/
- [S12] https://www.pocketgamer.com/cats-soup/idle-game-make-soup-with-cats-5m-downloads
- [S13] https://www.pocketgamer.com/cats-soup/50m/
- [S14] https://godotengine.org/showcase/usagi-shima
- [S15] https://apps.apple.com/us/app/id1632728038
- [S16] https://apps.apple.com/app/id1436776211
- [S17] https://appgoblin.info/apps/com.hyperbeard.odyssey
- [S18] https://www.vgchartz.com/article/467162/stardew-valley-sales-top-50-million-units/
- [S19] https://www.gamedaily.biz/?p=2086
- [S20] https://www.shacknews.com/article/150276/animal-crossing-new-horizons-50-million-units-sold
- [S21] https://store.steampowered.com/app/4247820
- [S22] https://www.notebookcheck.net/A-new-free-to-play-horror-game-with-retro-graphics-enjoyed-by-85-of-players-is-now-available-on-Steam.1199699.0.html
- [S23] https://www.gamedeveloper.com/press-release/the-hust-banhmi-b-nh-m-b-ch-khoa-is-now-serving-on-steam
- [S24] https://vietnamnet.vn/en/why-vietnam-s-game-industry-still-lacks-a-lasting-global-hit-2527824
- [S25] https://www.gosugamers.net/entertainment/news/74229-here-are-5-games-featuring-the-chinese-zodiac-to-celebrate-year-of-the-snake-2025
- [S26] https://store.steampowered.com/app/4980280/
- [S27] https://supercell.com/en/games/hayday/blog/news/upgrading-global-pricing-for-hay-day
- [S28] https://mobidictum.com/appmagic-casual-games-report-2025-summary/
- [S29] https://www.gamerefinery.com/how-playrix-turned-township-into-a-45m-month-engine-a-two-a-half-gamers-episode-with-gamerefinery/
- [S30] https://sensortower.com/blog/animal-crossing-pocket-camp-250-million-revenue
- [S31] https://respawn.outlookindia.com/gaming/gaming-guides/small-teams-huge-margins-cozy-games-are-2025s-stable-bet
- [S32] https://www.intelmarketresearch.com/online-cozy-game-market-6937
- [S33] https://www.dlcompare.com/gaming-news/viet-indie-week-on-steam-brings-a-wave-of-standout-vietnamese-indie-hits-75774
- [S34] https://arxiv.org/abs/1702.08005
- [S35] https://developers.facebook.com/documentation/games/retain/building-social-games
