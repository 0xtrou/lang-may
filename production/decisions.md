# Nhật ký quyết định: Làng Mây

> Mọi việc bỏ, cắt, hoãn, đổi thứ tự hay revert trong `production/roadmap.md`, và mọi thay đổi mục `owner`, phải có một dòng ở đây. Nếu là việc kỹ thuật thì kèm ADR ở `docs/architecture/`. Agent không tự quyết; cột "Ai quyết" phải là chủ dự án.
> Quyết định trước ngày 2026-12-05 nằm trong các bible (dòng `owner`) và game brief; file này ghi từ lúc lập roadmap.

| Mã | Ngày | Quyết định | Lý do | Ai quyết | Thay thế / ảnh hưởng | ADR |
|---|---|---|---|---|---|---|
| D-001 | 2026-12-05 | Giữ tên game **«Làng Mây»** | Tra khẩu hiệu thập niên 90 không ra tên nào hay hơn; chưa thấy game trùng tên | Chủ dự án ("giữ làng Mây em nhé") | Tên khẩu hiệu chỉ là gợi ý, chưa khoá (`design/research/village-events-1990s.md`). Trước khi phát hành phải tra App Store, Google Play, Steam và nhãn hiệu | — |
| D-002 | 2026-12-05 | Không làm chọi trâu; thay bằng **hội thi trâu khoẻ, trâu đẹp** | Chọi trâu ngoài đời có mổ cả trâu thắng lẫn trâu thua; Sửu là cư dân trâu; giọng cozy | Chủ dự án | Hệ thống #21, M5 | — |
| D-003 | 2026-12-05 | **Tết có pháo nổ** | Chủ dự án chọn, dù Chỉ thị 406/TTg (8/8/1994) cấm đốt pháo từ Tết 1995 | Chủ dự án | Tết trong game lấy không khí 1993–94. Ghi vào MB §2 dòng `owner`. Cần lưu ý an toàn, không làm pháo thành trò nguy hiểm | — |
| D-004 | 2026-12-05 | **Đăng nhập ngay** từ bản xóm realtime, không dùng ID khách | Chủ dự án chọn | Chủ dự án | Brief từng ghi tài khoản ngoài phạm vi, nay đã đưa vào. Hệ thống #1 | ADR-0002 (chưa viết) |
| D-005 | 2026-12-05 | Tách MVP thành **M1 chơi một mình** và **M2 xóm realtime** | MVP gộp có 19 hệ thống, mà mạng realtime đang chờ ADR backend; M1 trả lời câu hỏi của brief trước | Chủ dự án ("Oke em nhé", 2026-12-05) | `production/roadmap.md` M1, M2 | — |
| D-006 | 2026-12-05 | Thêm hệ thống: lao động chung (đổi công, hộ đê, công ích), lịch lễ Bắc Bộ, hội thi trâu | Chủ dự án: "thêm việc đi đắp đê, đi lao động công ích, đi tham gia chọi trâu,... các lễ lớn bắc bộ" | Chủ dự án | Hệ thống #19, #20, #21 | — |
| D-007 | 2026-12-05 | **Tài sản trước, code sau:** M1 tách thành M1a (asset-spec, ảnh concept, sprite, model 3D) và M1b (code) | Chủ dự án: "phải gen ảnh, sprites, models trước chứ. Code vội thế?" | Chủ dự án | `production/roadmap.md` M1a, M1b. Tripo tốn credit, phải hỏi trước từng đợt (CLAUDE.md quy tắc 4) | — |
