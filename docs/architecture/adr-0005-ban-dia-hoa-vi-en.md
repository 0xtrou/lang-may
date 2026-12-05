# ADR-0005: Bản địa hoá VI/EN từ M1 (bảng chuỗi tự viết, font Be Vietnam Pro)

## Status
Accepted (chủ dự án duyệt 2026-12-05, `production/decisions.md` D-010)
## Date
2026-12-05
## Last Verified
2026-12-05
## Decision Makers
technical-director (đề xuất); chủ dự án (quyết). Font và thị trường quốc tế: art bible §7 (`owner`), research brief §7.

## Summary
Mọi chữ người chơi thấy phải qua khoá chuỗi, có hai ngôn ngữ VI và EN từ M1, đổi được trong cài đặt không cần khởi động lại. Đề xuất bảng chuỗi tự viết nhẹ (không thêm gói), font Be Vietnam Pro Regular và Thin, số và tiền định dạng bằng bộ định dạng riêng.

## Engine Compatibility
| Field | Value |
|-------|-------|
| **Engine** | Unity 6000.3.29f1 (URP 17.3 theo CLAUDE.md) |
| **Domain** | UI |
| **Layer** | Foundation |
| **Knowledge Risk** | HIGH (VERSION.md) |
| **References Consulted** | `VERSION.md`, `deprecated-apis.md` (dòng WebGL + font tiếng Việt, UNVERIFIED), `breaking-changes.md`, `current-best-practices.md` |
| **Post-Cutoff APIs Used** | Không dựa vào API mới. `Application.systemLanguage`, `TextAsset`, `JsonUtility`, uGUI `Text`, `string.Normalize` là API cũ; **unverified — check https://docs.unity.com/en-us/engine/6000.3/** |
| **Verification Required** | (1) Component chữ: `Text` cũ hay TextMeshPro (có trong `com.unity.ugui 2.0.0`? **unverified**), cái nào hiển thị đúng dấu tiếng Việt với font dynamic trên WebGL và mobile. (2) `string.Normalize(NFC)` còn chạy ở IL2CPP/WebGL. (3) Kích thước build WebGL khi nhúng font. (4) Mọi chuỗi mẫu ở mục Kiểm thử hiển thị không vỡ dấu. |

## ADR Dependencies
| Field | Value |
|-------|-------|
| **Depends On** | Không |
| **Enables** | Hệ thống #5, #25 (thoại), #29 (HUD), #31; ADR-0004 (`language` trong `settings.json`) |
| **Blocks** | Checkpoint vào M1 (roadmap: ADR-0005 phải Accepted) |
| **Ordering Note** | Chọn component chữ (`Text` hay TMP) thuộc unity-ui-specialist, xác minh trước khi dựng HUD. Thư viện không thêm, nên không cần duyệt gói. |

## Context
- Không có `Packages/manifest.json` trong repo (chưa có project Unity). `VERSION.md` liệt kê gói đang dùng: **không có `com.unity.localization`**.
- **Mâu thuẫn đã giải quyết:** `.claude/docs/technical-preferences.md` từng ghi chỉ tiếng Việt; nay dòng Platform Notes đã ghi VI/EN từ M1 và chờ ADR này. Quyết định: **VI + EN từ M1**. Còn lệch cần chủ dự án sửa (agent không sửa ở lượt này): art bible §7 dòng "Lệch…" vẫn mô tả mâu thuẫn cũ; mục `Architecture Decisions Log` chưa liệt ADR; `Rendering: Built-in`, `Input: legacy`, `Touch: None` trong file ấy mâu thuẫn CLAUDE.md (URP, mobile first). Chúng ngoài phạm vi ADR này.
- Art bible §7: **chỉ Be Vietnam Pro, nét Regular và Thin** (`owner`). Repo có `BeVietnamPro-Regular.ttf`, `-Thin.ttf`, `-Bold.ttf`, `OFL.txt` ở `.claude/skills/lang-may-scene-video/fonts/`. Bold **không** được vào build game.
- Ngôn ngữ nguồn là VI (tác giả viết trước); EN là bản dịch.

## Decision
### Cách làm: bảng chuỗi tự viết (không dùng Unity Localization)
- Một file CSV `Assets/Localization/strings.csv`: cột `key,vi,en,note` (note = ngữ cảnh cho người dịch). Đọc lúc khởi động thành `Dictionary<string,string>` mỗi ngôn ngữ.
- API: `Loc.T("hud.level_up")`, `Loc.T("npc.suu.greet", ("name", playerName))`, `Loc.Plural("farm.harvested", n)`; sự kiện `Loc.OnLanguageChanged`. Thành phần `LocalizedLabel` đăng ký sự kiện, đổi chữ ngay khi chuyển ngôn ngữ (không nạp lại cảnh).
- Khoá: chữ thường, `snake_case`, tiền tố theo hệ thống, ví dụ `hud.tien`, `card.title`, `onboarding.e0.line_01`, `structure.<structureId>.name`, `plot.<plotId>.name`. Tên công trình, NPC, nhóm (`ruong`, `cay_coi`, `may_moc`, `chuong_trai`) cũng là khoá, không ghép từ id ở code.
- Tham số có tên `{name}`, `{count}` (không `{0}`), vì thứ tự từ khác nhau giữa VI và EN. Số nhiều: hậu tố `_one`/`_other`; VI chỉ cần `_other`.
- Must never: chuỗi hiển thị viết cứng trong code, prefab, scene (trừ chuỗi debug ẩn trong bản phát hành). Must: chuỗi trong prefab dùng `LocalizedLabel` với khoá.

### Dự phòng (fallback)
`ngôn ngữ đang chọn → vi → hiện "!key!"` (và log một lần mỗi khoá). Bản phát hành không bao giờ để trống. Kiểm thử trong editor: mọi khoá `vi` phải có `en`, đủ cùng tham số; thiếu thì test fail.

### Ngôn ngữ mặc định và chuyển đổi
- Lần chạy đầu: `Application.systemLanguage` là Vietnamese → `vi`, còn lại → `en`. Lưu `language` vào `settings.json` (ADR-0004).
- Cài đặt có nút chuyển VI/EN, áp dụng ngay. Tên ngôn ngữ hiển thị bằng chính ngôn ngữ đó ("Tiếng Việt", "English"), không dịch.

### Dấu tiếng Việt
- Mọi chuỗi lưu ở dạng Unicode **NFC (dựng sẵn)**; test trong editor từ chối chuỗi không phải NFC. CSV lưu UTF-8.
- Font là Be Vietnam Pro tĩnh (Regular và Thin là hai file riêng), nhập thành hai font asset; cả hai phải hiển thị được dải Latin cơ bản và Latin mở rộng của tiếng Việt (U+00C0–U+1EF9, gồm Đ, Ă, Ơ, Ư và dấu thanh xếp chồng). Chế độ dynamic để không phải liệt kê ký tự, **chưa xác minh** trên WebGL (xem `deprecated-apis.md`).
- Thin chỉ dùng cho chữ lớn, tiêu đề; chữ thân HUD nhỏ dùng Regular (nét Thin dưới cỡ nhỏ trên màn hình mobile dễ khó đọc; chủ dự án và ux-designer xác nhận khi dựng HUD).
- Khung chữ phải chịu được chữ dài thêm (art bible §7): nút và thẻ co giãn hoặc cắt dòng, không cắt dấu (dòng cao đủ cho dấu chồng như "ệ"). Thử bằng chuỗi giả dài +40%.
- Cắt xén font (subset Latin + Việt) để giảm dung lượng WebGL: làm sau khi đo, theo ADR-0003. OFL cho phép nhúng; giữ `OFL.txt` trong bản build/credits.

### Số và tiền trong game
- `tien` là tiền vẽ trong game (icon tờ tiền xanh xám, art bible §4), **không** dùng ký hiệu ₫ hay mã VND, tránh nhầm với tiền thật. `exp`, `cap` hiển thị bằng khoá (`hud.exp`, `hud.cap`); tên EN của `tien` (ví dụ "cash") do chủ dự án/narrative chọn, ghi ở bảng chuỗi.
- Bộ định dạng riêng `NumberFormat.Format(long)`, **không** dựa `CultureInfo` (dữ liệu văn hoá có thể bị cắt ở WebGL/IL2CPP, **unverified**):
  - VI: ngăn nghìn `.`, thập phân `,` (`12.345`; gọn `12,5k`, `3,2tr`).
  - EN: ngăn nghìn `,`, thập phân `.` (`12,345`; gọn `12.5K`, `3.2M`).
  - Dạng gọn chỉ khi HUD chật (từ 10.000 trở lên); màn thu nhập vắng mặt (#31) hiện số đầy đủ. Ngưỡng và hậu tố là đề xuất, ux-designer chốt.
- Số lưu là `long`, chỉ định dạng ở lớp hiển thị. Giá tiền thật (M5, IAP) dùng chuỗi giá do cửa hàng trả, không qua bộ định dạng này.
- Ngày giờ và lịch (âm lịch, #4/#20): ngày hiển thị qua khoá có tham số, không dùng định dạng văn hoá hệ thống.

## Alternatives Considered
### Unity Localization package (`com.unity.localization`)
- Ưu: công cụ editor, bảng Smart Strings, số nhiều theo CLDR, asset theo ngôn ngữ, quy trình dịch (CSV/XLIFF).
- Nhược: **cần thêm gói mới — needs owner approval before adding (CLAUDE.md rule 4)**; tương thích với 6000.3 và WebGL **unverified — check https://docs.unity.com/en-us/engine/6000.3/**; Addressables kéo theo, tăng dung lượng và độ phức tạp; thừa cho hai ngôn ngữ ở M1.
- Công sức: nhiều hơn lúc cài, ít hơn nếu sau này có 5+ ngôn ngữ.
- Lý do chưa chọn: chưa cần; giao diện `Loc` giữ ổn định nên đổi sang gói về sau chỉ thay bên trong. Nếu chủ dự án muốn gói ngay: viết ADR thay thế (Superseded), kiểm 6.3 và WebGL trước.
### Chuỗi viết cứng + bản dịch sau
Loại: dịch muộn tốn gấp nhiều lần, trái hệ thống #5 "từ ngày đầu".

## Consequences
- Tốt: không thêm gói; đổi ngôn ngữ trực tiếp; test bắt thiếu bản dịch; thêm ngôn ngữ chỉ thêm cột.
- Xấu: tự bảo trì số nhiều, tham số, CSV, bộ định dạng số. Nếu đổi sang gói sau này, khoá và CSV nhập được.

## Risks
- Dấu vỡ trên WebGL/font: kiểm chuỗi mẫu trước HUD (xem Validation Criteria). Dự phòng: font tĩnh có sẵn glyph.
- Chữ EN và VI dài khác nhau làm vỡ khung: thử chuỗi giả dài, khung co giãn.

## GDD Requirements Addressed
GDD chưa viết. Ràng buộc từ `systems-index.md`: #5 (VI/EN, bảng chuỗi M1), #25, #29, #31; roadmap M1 "Chuỗi VI/EN đổi được trong cài đặt"; M5 `/localize` đủ VI/EN.
## Performance Implications
- CPU: tra Dictionary, không đáng kể; định dạng số không cấp phát nhiều ở HUD (lưu cache chuỗi khi giá trị không đổi).
- Memory: hai bảng chuỗi trong RAM (vài trăm KB); hai font asset.
- Load Time: đọc CSV lúc khởi động; đo ở ADR-0003.
- Network: không.
## Migration Plan
Chưa có code. Rollback: đổi lớp `Loc` sang gói Unity Localization (cần duyệt gói) mà giữ API.

## Validation Criteria
- Chuỗi mẫu hiển thị đúng ở Regular và Thin trên Android, iOS, WebGL: "Ưu tiên nghỉ ngơi", "Nguyễn Thị Thuỷ", "Đường làng ở Hải Dương", "Ngựa ọ ẹ ỵ ặ ẳ ữ ừ Ở".
- Đổi VI↔EN không khởi động lại, mọi màn đổi đủ; test khoá và tham số đạt.
- Không có chuỗi viết cứng (quét code và prefab trong CI).
## Related
- ADR-0004 (`settings.json`), ADR-0003 (kích thước font).
- `.claude/docs/technical-preferences.md`, `design/art/art-bible.md` §4, §7, `production/roadmap.md` M1.

## Cần chủ dự án
1. Accept ADR (cần trước M1). 2. Xác nhận bảng chuỗi tự viết (không gói). Nếu muốn Unity Localization: duyệt thêm gói trước (luật 4). 3. Cập nhật art bible §7 và technical-preferences (mâu thuẫn còn lại). 4. Tên EN của `tien`.
