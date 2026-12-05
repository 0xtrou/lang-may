# ADR-0004: Lưu trữ cục bộ ở M1, đường chuyển lên server ở M2

## Status
Accepted (chủ dự án duyệt 2026-12-05, `production/decisions.md` D-010)
## Date
2026-12-05
## Last Verified
2026-12-05
## Decision Makers
technical-director (đề xuất); chủ dự án (quyết). Ràng buộc từ D-004 (đăng nhập ngay từ M2).

## Summary
M1 chơi một mình cần lưu tiến trình mà chưa có backend. Đề xuất: một file JSON có phiên bản, ghi nguyên tử, có checksum và bản sao `.bak`, nằm sau interface `ISaveRepository` để M2 thay bằng server mà không sửa logic game.

## Engine Compatibility
| Field | Value |
|-------|-------|
| **Engine** | Unity 6000.3.29f1 (URP 17.3 theo CLAUDE.md) |
| **Domain** | Core |
| **Layer** | Foundation |
| **Knowledge Risk** | HIGH (VERSION.md) |
| **References Consulted** | `VERSION.md`, `deprecated-apis.md`, `breaking-changes.md`, `current-best-practices.md` |
| **Post-Cutoff APIs Used** | Không dựa vào API mới. `Application.persistentDataPath`, `JsonUtility`, `OnApplicationPause`, `System.IO.File` là API cũ; **unverified — check https://docs.unity.com/en-us/engine/6000.3/** |
| **Verification Required** | (1) WebGL: persistentDataPath nằm trên IndexedDB, cần flush; ghi có sống qua đóng tab không. (2) `OnApplicationPause(true)` có gọi đủ trên Android/iOS khi bị thu nhỏ. (3) `File.Replace`/`File.Move` ghi đè trên WebGL. |

## ADR Dependencies
| Field | Value |
|-------|-------|
| **Depends On** | Không |
| **Enables** | Hệ thống #8, #9, #10, #13, #31 (M1); phần server của ADR-0001/0002 |
| **Blocks** | Checkpoint vào M1 (roadmap: ADR-0004 phải Accepted) |
| **Ordering Note** | Phần server chỉ là hợp đồng giao diện; backend thuộc ADR-0001/0002. Cập nhật ADR này khi hai ADR đó Accepted. |

## Context
- Không có `Packages/manifest.json` trong repo này (chưa có project Unity). Gói đang dùng lấy từ `VERSION.md`; không có gói lưu trữ hay JSON nào. Không thêm gói (CLAUDE.md luật 4).
- GDD chưa có (#1, #8, #13 Not Started); dữ liệu dưới đây dùng đúng tên chung: `tien`, `exp`, `cap`, ô L1–L4, R1–R4, F1–F4, nhóm `ruong`, `cay_coi`, `may_moc`, `chuong_trai`.

## Decision
### Định dạng
- JSON UTF-8, một file `save.json` trong `Application.persistentDataPath`; `JsonUtility` với lớp DTO dùng `List<T>` (không Dictionary). Không dùng Newtonsoft (cần gói, cần chủ dự án duyệt).
- Thời gian là `long` Unix giây UTC (`...Utc`), không dùng `DateTime`. Tiền, exp là `long`, không `float`.
- Bao ngoài: `{ "schema": 1, "checksum": "<sha256 của payload>", "payload": "<chuỗi JSON của GameSave>" }`. Checksum chỉ để phát hiện hỏng, **không** chống gian lận (không mã hoá ở M1).
- Mỗi DTO có `schema` (int, tăng 1 mỗi lần đổi). Di trú là chuỗi hàm thuần `Migrate_vN_to_vN1(GameSave)`; mỗi hàm có fixture test. File có `schema` lớn hơn bản build: chỉ đọc, không ghi đè, hiện thông báo "cập nhật game".

### Nội dung `GameSave` (v1)
| Nhóm | Trường |
|---|---|
| Hồ sơ | `saveId` (GUID, tạo một lần), `createdUtc`, `savedUtc`, `tien`, `exp`, `cap` |
| Ô đất | 12 mục `plots[]`: `plotId` (L1–L4, R1–R4, F1–F4), `unlocked`, `structureId` (snake_case, rỗng nếu trống), `level` (1–3) |
| Sản xuất | trong mỗi ô: `cycleStartUtc`, `readyStored` (số chu kỳ đã xong chưa thu, theo GDD #9) |
| Vắng mặt | `lastSeenUtc` |
| Thẻ | `pendingCardOffer[]` (id 3 thẻ đang chờ chọn, tránh đóng app để quay lại thẻ) |
| Onboarding | `onboardingFlags[]` (id cờ đã xong, ví dụ bước E0) |

- Nhóm (`ruong`, `cay_coi`, `may_moc`, `chuong_trai`), thời lượng chu kỳ, giá nâng cấp **không lưu**: lấy từ danh mục (#3) theo `structureId`. Lưu mốc bắt đầu chứ không lưu "giờ xong" để chỉnh cân bằng không làm sai timer.
- `settings.json` tách riêng: `language` (`vi`/`en`, xem ADR-0005), âm lượng. Lý do: save hỏng không làm mất ngôn ngữ; cài đặt thuộc thiết bị, không đi lên server ở M2 (trừ `language` nếu sau này muốn).

### Tần suất ghi
- Cờ `dirty` + ghi gộp tối đa 1 lần / 10 giây; ghi ngay khi: lên cấp, đặt hoặc nâng cấp công trình, mở ô, chọn thẻ, xong bước onboarding, `OnApplicationPause(true)`, mất focus, thoát.
- Đang chơi: tự lưu mỗi 30 giây để `lastSeenUtc` không cũ; mỗi lần ghi đặt `lastSeenUtc = max(now, lastSeenUtc)`. Thu hoạch chỉ đặt `dirty`.

### Ghi nguyên tử và hỏng file
1. Ghi `save.json.tmp` → đọc lại kiểm checksum → xoay `save.json` thành `save.bak.json` → đổi tên tmp thành `save.json`. Nếu nền tảng không cho ghi đè (WebGL, cần kiểm), dùng Copy rồi Delete và đọc lại xác nhận.
2. Khi tải: `save.json` → nếu parse hoặc checksum hỏng thì `save.bak.json` → nếu hỏng nữa thì game mới.
3. File hỏng **không bị xoá hay ghi đè**: đổi tên `save.corrupt-<unix>.json`, giữ tối đa 2. Người chơi thấy thông báo (khoá chuỗi `save.recovered_backup`, `save.new_game_after_corrupt`).
4. Sau khi tải: kiểm tính hợp lệ (`level` 1–3, `structureId` có trong danh mục, `tien`/`exp` ≥ 0, `cap` khớp bảng exp); id lạ giữ nguyên dưới dạng ô "không rõ" thay vì xoá, ghi log.

### Thu nhập vắng mặt và đồng hồ máy
- `delta = now - lastSeenUtc`, kẹp vào `[0, trần theo GDD #13]`. Đồng hồ lùi (`delta < 0`) thì `delta = 0` và **không** hạ `lastSeenUtc`.
- Rủi ro chỉnh giờ máy tiến để lấy tiền: **chấp nhận ở M1** (một người, không bảng xếp hạng, không tiền thật); thiệt hại bị giới hạn bởi trần vắng mặt. M1 không chặn thêm.
- M2: server là nguồn giờ duy nhất, tính thu nhập vắng mặt trên server (roadmap M2 mục "không gian lận được bằng cách chỉnh giờ máy"). Client chỉ hiển thị.

### Giao diện và chuyển M1 → M2
```
Game logic -> GameState (DTO) -> ISaveRepository
                                  |- LocalSaveRepository   (M1)
                                  |- RemoteSaveRepository  (M2, ADR-0001/0002)
```
- `ISaveRepository`: `Load`, `Save(GameSave)`, hoàn tất qua callback (hoặc Awaitable; chọn lúc triển khai, **unverified** trên 6.3). Logic game không gọi `System.IO` trực tiếp (must never).
- Trường tách hai loại ngay từ v1: *authoritative* (`tien`, `exp`, `cap`, ô, timer, `lastSeenUtc`) sẽ do server giữ ở M2; *client-only* (`onboardingFlags` cục bộ, settings) ở lại máy.
- Chuyển dữ liệu: lần đăng nhập đầu tiên ở M2, client gửi snapshot `GameSave` + `saveId` tới điểm nhập (`import`) **một lần cho mỗi tài khoản**. Server kiểm hợp lệ (schema, `cap` khớp `exp`, `tien` và `exp` không vượt mức tối đa có thể tích luỹ từ `createdUtc` theo công thức GDD, `lastSeenUtc` không ở tương lai), rồi đặt `lastSeen` = giờ server. Đạt thì dùng; vượt thì kẹp về mức tối đa, không từ chối cả save.
- Sau import: file cục bộ đổi tên `save.imported.json` làm bản sao lưu chỉ đọc; từ đó server là nguồn đúng. Nếu tài khoản đã có dữ liệu server: **mặc định server thắng**, hỏi người chơi trước khi bỏ bản cục bộ (chờ chủ dự án chốt, mục Cần chủ dự án).

## Alternatives Considered
| Phương án | Ưu | Nhược | Lý do loại |
|---|---|---|---|
| PlayerPrefs | Dễ nhất | Không cấu trúc, khó phiên bản, giới hạn, khó sao lưu, không kiểm checksum | Dữ liệu lồng nhau; di trú khó |
| SQLite / gói lưu trữ | Truy vấn | Cần gói, WebGL rủi ro | Thừa cho 12 ô; luật 4 |
| Binary + mã hoá | Khó sửa | Khó gỡ lỗi, mã hoá phía client vẫn bị bẻ | Chống gian lận thật phải ở server (M2) |
| Chờ có server mới lưu | Một đường | Chặn M1 vào ADR-0001 | Trái D-005 |
## Consequences
- Tốt: M1 không cần mạng; save đọc được bằng mắt, test bằng fixture; đổi backend chỉ thay một lớp.
- Xấu: gian lận giờ máy ở M1; hai nhánh code (local, remote); gỡ app là mất save (chưa có cloud).
## Risks
- WebGL mất ghi do tab đóng: ghi ngay ở sự kiện then chốt, kiểm trước build WebGL đầu.
## GDD Requirements Addressed
GDD chưa viết. Ràng buộc từ `systems-index.md`: #1 (lưu M1 cục bộ, có đường chuyển), #8 (tiền, exp), #10 (cấp, mở ô), #13 (thu nhập vắng mặt), #4 (đồng hồ cục bộ → server). Kiểm lại khi GDD #8, #9, #13 được duyệt.
## Performance Implications
CPU: ghi dưới 10 KB, không mỗi frame. Memory: một `GameSave`. Load: đọc một file nhỏ. Network: không (M1).
## Migration Plan
Chưa có code. Rollback: đổi `ISaveRepository` về bản trước; `.bak` và `.imported` giữ dữ liệu.
## Validation Criteria
- Test: ghi rồi tải bằng nhau; fixture mỗi schema; file cắt ngang khôi phục từ `.bak`; chỉnh giờ lùi/tiến đúng luật và trần.
- Android, iOS, WebGL: tắt app ngay sau lên cấp, mở lại vẫn đúng cấp.
## Related
- ADR-0001, ADR-0002, ADR-0003, ADR-0005; `production/roadmap.md` M1, M2; `production/decisions.md` D-004, D-005; `design/gdd/systems-index.md` #1, #4, #13.
## Cần chủ dự án
1. Accept ADR (cần trước M1). 2. Chính sách khi tài khoản M2 đã có dữ liệu mà máy có save cục bộ (server thắng, hỏi, hay gộp). 3. Có cảnh báo "mất dữ liệu nếu gỡ app" ở M1 không.
