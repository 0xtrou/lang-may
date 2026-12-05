# Roadmap: Làng Mây

> Tạo 2026-12-05 theo yêu cầu chủ dự án: "Ghi cụ thể tất cả roadmap, để agents không được quên. Mỗi milestone phải có checklist và checkpoint kỹ. Nếu bỏ hay revert phải có decisions và adrs."
> Nguồn: `design/game-brief.md`, `design/gdd/systems-index.md`, `design/narrative/story-bible.md`, `design/concept/layout-plan.md`.
> Ngày đích: **chưa đặt.** Chủ dự án chưa cho timeline và quy mô đội (PR-SCOPE: NOT ASSESSED — timeline, team size).

## Luật của roadmap (mọi agent phải theo)
1. **Đọc file này trước** khi lập sprint, viết story, viết GDD hay code. Mục đang làm là milestone đầu tiên chưa qua checkpoint.
2. **Không tự bỏ.** Muốn bỏ, cắt, hoãn, đổi thứ tự hay revert một mục trong roadmap thì phải:
   - ghi một dòng vào `production/decisions.md`: mã D-xxx, lý do, ai quyết, thay thế bằng gì;
   - nếu là việc kỹ thuật (package, backend, render, lưu trữ, mạng, kiến trúc), viết thêm ADR ở `docs/architecture/adr-NNNN-*.md` (`/architecture-decision`), hoặc đánh dấu ADR cũ là Superseded;
   - cần chủ dự án đồng ý. Agent không tự quyết.
3. **Revert code** đã merge cũng làm như luật 2. Commit revert phải ghi mã D-xxx.
4. **Checkpoint là cổng.** Chưa tích đủ checklist "Thoát" thì không bắt đầu milestone sau, trừ khi có D-xxx cho phép làm song song.
5. **Mục `owner` bị khoá.** Mục khoá trong material bible, art bible, story bible chỉ chủ dự án được đổi; đổi thì ghi D-xxx.
6. Sau mỗi milestone: chạy `/milestone-review`, cập nhật cột Status ở systems index, ghi kết quả vào mục "Nhật ký checkpoint" cuối file.

## ADR bắt buộc (chưa viết)
| ADR | Chủ đề | Cần trước | Ghi chú |
|---|---|---|---|
| ADR-0001 | Backend realtime cho xóm (dịch vụ, số người mỗi xóm, chi phí) | M2 | Phải hỏi chủ dự án trước khi chọn (CLAUDE.md). Netcode for GameObjects và Unity Multiplayer Services đã có trong project |
| ADR-0002 | Đăng nhập: nhà cung cấp (Apple, Google, Unity Authentication…), tài khoản khách | M2 | Chủ dự án chọn "đăng nhập ngay" (D-004) |
| ADR-0003 | Ngân sách hiệu năng mobile và cài đặt URP (shadow cascades, SSAO) | Cuối M1 | Art bible §8 NOT ASSESSED vì chưa có số này |
| ADR-0004 | Lưu trữ: cục bộ ở M1, server từ M2, chuyển dữ liệu, chống gian lận thu nhập vắng mặt | M1 (cục bộ), M2 (server) | |
| ADR-0005 | Bản địa hoá: bảng chuỗi, font Be Vietnam Pro Regular/Thin, VI/EN | M1 | Sửa mâu thuẫn ở `technical-preferences.md` (đang ghi chỉ tiếng Việt) |
| ADR-0006 | Nhập GLB: thêm glTFast và meshopt.decompress | Khi dùng lại GLB | Thêm package phải hỏi chủ dự án |

---

## M0. Tiền sản xuất (tài liệu)
**Mục tiêu:** đủ tài liệu nền để thiết kế hệ thống.

Checklist:
- [x] Research brief (`design/research/research-brief.md`)
- [x] Game brief (`design/game-brief.md`)
- [x] Quy hoạch lô và xóm (`design/concept/layout-plan.md`)
- [x] Material bible (CH-ERA: CONCERNS, tự kiểm)
- [x] Art bible (AD-ART-BIBLE: CONCERNS, đã chấp nhận)
- [x] Story bible (CH-ERA, CD: CONCERNS; chủ dự án chấp nhận 2026-12-05)
- [x] Systems index (`design/gdd/systems-index.md`)
- [x] Roadmap này và `production/decisions.md`
- [x] Sửa các chỗ còn lệch: vision.md (async → realtime, "TV ắc quy"); technical-preferences.md (chỉ tiếng Việt → VI/EN); game brief (tài khoản đã vào phạm vi)
- [x] Thêm font Be Vietnam Pro Thin vào repo (`.claude/skills/lang-may-scene-video/fonts/`, kèm OFL.txt)

**Checkpoint thoát M0:** mọi ô trên đã tích; `/gate-check systems-design` không còn FAIL.

---

## M1a. Tài sản cho M1 (D-007: tài sản trước, code sau)
**Mục tiêu:** có đủ hình ảnh và model cho M1 trước khi viết code.

**Checkpoint vào:**
- [x] GDD #2, #3 (danh mục công trình chốt danh sách) đã duyệt (`/design-review` 2026-12-05: APPROVED kèm concerns, `design/reviews/`; `unlock_cap` máy tuốt = 2 đã chốt, D-028)
- [x] Art bible §8: chuẩn texture vừa ngân sách; ADR-0003 Accepted (60 fps, D-012)

**Checklist thoát:**
- [x] `/asset-spec` cho: nhà ba gian (3 cấp nếu có), lô đất và sân, lũy tre, 8 công trình × 3 cấp, nhân vật chibi chung, Sửu, Thân, Hợi, Tuất, vật nuôi (gà, cá), icon thẻ, icon tiền và exp, khung UI
- [x] Ảnh concept từng tài sản (pipeline `lang-may-scene-video`, gen.py); mỗi ảnh qua CH-ERA-ACCURACY (58/58 ảnh ở `design/concept/m1a/`; 27 asset cách điệu `[unsourced — stylized]` theo D-016, chưa có nguồn ảnh; CH-ERA ảnh: CONCERNS phong cách, không lỗi thời đại; xem `design/reviews/ch-era-accuracy-m1a-images-2026-12-05.md`)
  - *Cập nhật 2026-12-05 (D-014, D-015):* spec = 58; CH-ERA prompt lần 2: 29 OK, 2 CONCERNS (032, 058: màu áo), 27 NOT ASSESSED (chờ nguồn); đã sinh 29 ảnh concept ở `design/concept/m1a/` (CH-ERA ảnh: CONCERNS, 3 ảnh đã sinh lại; `design/reviews/ch-era-accuracy-m1a-images-2026-12-05.md`). Còn 29 asset chưa có ảnh concept.
  - *Ghi chú 2026-12-05:* đã viết 57 spec ở `design/assets/specs/` (manifest `design/assets/asset-manifest.md`); chưa tích mục `/asset-spec` ở trên vì CH-ERA-ACCURACY chưa chạy và chủ dự án chưa duyệt spec.
- [ ] Sprite 2D, icon, UI xuất đúng chuẩn art bible §7, §8
- [ ] Model 3D: **hỏi chủ dự án trước mỗi đợt dùng credit Tripo**; rig và animation cho nhân vật và 4 NPC
- [ ] Import thử vào Unity (ADR-0006 Accepted, D-029: glTFast, chưa thêm meshopt)
- [x] Sửa ảnh `upgraded.png`: Sửu đi hai chân, mặc áo
  - *Cập nhật (D-016):* đã dựng lại cảnh hoàng hôn và video 10 s (`design/concept/video/lang_may_m1a_10s.mp4`, animatic từ ảnh AI) từ `upgraded_one.png`/`sunset_one.png` đã qua CH-ERA. (`design/concept/scenes-v2/upgraded_v2.png`, 2026-12-05; chưa qua CH-ERA trên ảnh, `sunset.png` và video chưa dựng lại)

## M1b. MVP-1 code: chơi một mình ("mở khoá có vui không")
**Mục tiêu:** trả lời câu hỏi của brief: mở khoá công trình bằng exp và tiền có đủ vui để quay lại hôm sau không. Build order 1–4. Không mạng, lưu cục bộ.

Hệ thống (#systems-index): 2 Lô nhà, 3 Danh mục, 4 Đồng hồ (cục bộ), 5 Bản địa hoá (bảng chuỗi), 6 Camera, 7 Nhân vật, 8 Tiền và exp, 9 Sản xuất idle, 10 Cấp và mở ô, 12 Thẻ 1 trong 3, 13 Thu nhập vắng mặt, 14 NPC (Sửu, Thân, Hợi, Tuất), 25 Onboarding E0, 29 HUD, 31 Màn vắng mặt, 33 Analytics tối thiểu (sự kiện cục bộ).

**Checkpoint vào:**
- [ ] M0 thoát; M1a thoát
- [x] ADR-0004 (lưu cục bộ), ADR-0005 (chuỗi, font) đã Accepted (D-010)
- [ ] GDD đã duyệt (`/design-review`) cho #2, #3, #8, #9, #10, #12, #13

**Checklist thoát:**
- [ ] Lô dựng sẵn: nhà ba gian, sân gạch, lũy tre, 12 ô đúng layout-plan; F1 có ruộng lúa
- [ ] Gặt F1 ra tiền và exp, có hiệu ứng thóc bay
- [ ] Mở ô bằng cấp và tiền; ô mở ra thì chọn công trình theo nhóm (máy móc, cây cối, chuồng trại, ruộng…)
- [ ] Lên cấp thì hiện 3 thẻ; chọn 1 thì đúng **một** công trình mọc lên (sửa lỗi của demo: một thẻ làm hiện ba công trình)
- [ ] Ít nhất 5 công trình, mỗi cái 3 cấp, nâng cấp nằm gọn trong ô
- [ ] Ra khỏi game rồi quay lại thì có màn "trong lúc bạn đi vắng" với thu nhập đúng công thức GDD, có trần
- [ ] 4 NPC làm việc ở công trình đúng nhóm: Sửu (ruộng), Thân (máy), Hợi (cây, vườn), Tuất (chuồng trại, D-009). Sửu đi hai chân, mặc áo (MB §2 Vật nuôi)
- [ ] Onboarding E0 chạy từ đầu đến "bữa cơm ra mắt"
- [ ] Đi bộ bằng joystick, màn hình ngang, camera sa bàn xoay và thu phóng
- [ ] Chuỗi VI/EN đổi được trong cài đặt
- [ ] Không có đồ sai thời (CH-ERA-ACCURACY trên ảnh chụp màn hình bản build)
- [ ] Chạy được trên một máy Android và một máy iOS tầm trung; đạt ngân sách ADR-0003
- [ ] Chơi thử: ít nhất 5 người, có `/playtest-report`
- [ ] Không còn bug S1, S2

**Checkpoint quyết định (kill condition của brief):** sau tối đa hai vòng chỉnh mà người chơi thử vẫn không muốn quay lại hôm sau, thì ghi D-xxx: pivot hoặc dừng. Không được lặng lẽ đi tiếp sang M2.

---

## M2. MVP-2: xóm realtime
**Mục tiêu:** hai người chơi thật thấy nhau trong một xóm, sang nhà nhau được. Build order 5–6.

Hệ thống: 1 Tài khoản và lưu trữ server, 4 Đồng hồ (chuyển lên server), 11 Mạng realtime, 15 Thăm nhà, emote và nhà vắng chủ, 22 Cửa hàng (bản tạm, chưa thanh toán), **22b Kho đồ trang trí nhà (D-016: đi cùng cửa hàng; vật đã mua lắp vào điểm đặt mở theo cấp nhà)**, 23 Bảng tên cơ bản, 25 Onboarding E0b.

**Checkpoint vào:**
- [ ] M1 thoát và qua checkpoint quyết định
- [ ] ADR-0001, ADR-0002 Accepted; ADR-0004 cập nhật phần server
- [ ] Chủ dự án trả lời các câu hỏi mở của layout-plan: số lô mỗi xóm, số người cùng lúc, người lạ hay chỉ bạn bè, nhà vắng chủ hiện thế nào
- [ ] `/security-audit` cho thiết kế tài khoản và lưu trữ

**Checklist thoát:**
- [ ] Đăng nhập được; dữ liệu M1 chuyển sang tài khoản không mất
- [ ] Bản đồ xóm cố định: đường làng, đình, ao, chợ, cổng làng; chỉ sửa được lô của mình
- [ ] Hai máy thật thấy nhau đi bộ realtime; bảng tên nâu gỗ `#5A3A28` chữ ngà (AB §4)
- [ ] Sang nhà người khác: xem được, emote được, không sửa được
- [ ] Nhà vắng chủ vẫn hiện đúng, đèn bão sáng ban đêm
- [ ] Giờ và thời tiết giống nhau trên mọi máy trong xóm
- [ ] Onboarding E0b: mang rau sang nhà bên
- [ ] Cửa hàng bán đồ trang trí vào các điểm đặt cố định, chưa có tiền thật
- [ ] Kho đồ trang trí nhà (22b): vật mua về vào kho, lắp vào điểm đặt đã mở theo cấp nhà; vật cũ về kho khi lắp vật khác; GDD và duyệt trước khi code (chưa viết)
- [ ] Thu nhập vắng mặt tính trên server, không gian lận được bằng cách chỉnh giờ máy
- [ ] Đạt ngân sách mạng và hiệu năng ghi trong ADR-0001 và ADR-0003
- [ ] Không còn bug S1, S2

---

## M3. Vertical Slice: một xóm "sống"
**Mục tiêu:** trải nghiệm trọn chủ đề "nhà là nơi có hàng xóm" trong một xóm.

Hệ thống: 16 Tình làng nghĩa xóm, 17 Nhờ việc, 18 Sự kiện xóm (cúp điện, mưa cào thóc), 23 Tủ đồ, 30 Loa xã, 32 Âm thanh, 33 Analytics đầy đủ.

**Checkpoint vào:**
- [ ] M2 thoát
- [ ] GDD đã duyệt cho #16, #17, #18; `/ux-design` cho Loa xã và Tủ đồ
- [ ] CH-ERA-ACCURACY cho kịch bản E1, E2 (story bible §5)

**Checklist thoát:**
- [ ] Đêm cúp điện (E1): không TV; đèn dầu; cả xóm tụ về một sân; Thìn kể chuyện, Mùi hát; người chơi mở được sân nhà mình
- [ ] Mưa cào thóc (E2): cào giúp nhà bên thì được cộng tình làng; offline không mất thóc (story bible §6)
- [ ] Nhờ việc từ NPC và hàng xóm, ghi điểm vào tình làng nghĩa xóm
- [ ] Loa xã báo trước sự kiện bằng giọng ấm, không nhại
- [ ] Tủ đồ cho nhân vật chibi chung (AB §5)
- [ ] Âm thanh môi trường theo giờ và thời tiết
- [ ] Analytics đo: quay lại ngày 1 và ngày 7, số lần thăm nhà, số lần giúp
- [ ] `/team-qa` đi đủ một vòng
- [ ] Không còn bug S1, S2

---

## M4. Alpha: một năm ở làng
**Mục tiêu:** đủ vòng một năm âm lịch, mọi hệ thống có mặt ở dạng thô.

Hệ thống: 18 Sự kiện xóm (phơi thóc, karaoke), 19 Lao động chung (đổi công, hộ đê mùa lũ, mười ngày công ích), 20 Lịch lễ Bắc Bộ và treo cờ, 24 Chợ phiên, 26 Kho truyện Thìn; đủ 12 con giáp.

**Checkpoint vào:**
- [ ] M3 thoát
- [ ] Material bible có dòng nguồn cho: hộ đê, lao động công ích, lễ (xem `design/research/village-events-1990s.md`); các câu hỏi §8 liên quan đã được trả lời
- [ ] Trang phục công an xã (Dần) có nguồn, hoặc có D-xxx cho cách thay thế

**Checklist thoát:**
- [ ] Đủ 12 con giáp, mỗi con một nghề (story bible §3)
- [ ] Lịch lễ: ông Công ông Táo, Tết (se lạnh, mưa phùn, **có pháo nổ**: D-003), hội đình, Thanh minh, Đoan ngọ, Rằm tháng Bảy, Trung thu, cơm mới; Hội Lim, Gióng, Chùa Hương là chuyến đi trẩy hội
- [ ] Cờ chỉ do hệ thống treo, đúng mẫu, trang trọng (MB §2 `owner`)
- [ ] Tết: vòng chúc Tết là mốc thuộc về, không bán bằng tiền
- [ ] Hộ đê mùa lũ (khoảng tháng 6–10 dương lịch): trực điếm canh, gánh đất; không vỡ đê, không có thương vong
- [ ] Mười ngày công ích: được thuê người làm thay hoặc nộp tiền công; miễn cho người già, bà bầu (giọng nhân hậu)
- [ ] Phơi thóc ra đường: không thưởng hành vi lấn đường (MB §7)
- [ ] Chợ phiên mua bán, trao đổi
- [ ] CH-ERA-ACCURACY cho toàn bộ nội dung lễ và sự kiện
- [ ] `/content-audit`: số nội dung kế hoạch so với đã làm

---

## M5. Full Vision, Beta
Hệ thống: 21 Hội thi trâu khoẻ, trâu đẹp (D-002: thay chọi trâu), 27 Mua thêm lô, 28 Kiếm tiền (bán thẳng, không gacha, vé mùa, quảng cáo thưởng tự chọn).

**Checkpoint vào:**
- [ ] M4 thoát
- [ ] ADR kiếm tiền (cửa hàng, chính sách store), ADR mua lô
- [ ] Hỏi chủ dự án: lô bán bằng tiền trong game hay IAP

**Checklist thoát:**
- [ ] Hội thi trâu: trâu vật nuôi bốn chân; chấm dáng, lông, sức kéo; Sửu làm giám khảo; không chọi, không mổ
- [ ] Mua lô bên cạnh mà lô cũ không đổi layout
- [ ] Không có gacha, không có hộp may mắn (brief, phần Avoid)
- [ ] `/release-checklist`, `/security-audit`, `/localize` đủ VI/EN

---

## Nhật ký checkpoint
| Ngày | Milestone | Kết quả | Ghi chú |
|---|---|---|---|
| 2026-12-05 | M0 | **Thoát.** `/gate-check systems-design` PASS (`production/gate-checks/2026-12-05-systems-design.md`); stage = Systems Design | D-005 đã được xác nhận; đã sửa vision, technical-preferences, thêm font Thin |
