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
| D-008 | 2026-12-05 | **Cho nhiều ô cùng một loại công trình**, có trần `max_copies` (ruộng 4, nhóm khác 2, guessed) | Gỡ mâu thuẫn giữa GDD; 8 loại lấp đủ 12 ô; brief muốn mở rộng ruộng | Chủ dự án | `lo-nha-va-o-dat.md` quy tắc 6, `danh-muc-cong-trinh.md` quy tắc 6 | — |
| D-009 | 2026-12-05 | **Thêm Tuất vào M1** (phụ trách chuồng trại); M1 có 4 NPC. Thứ tự mở ô cố định | Nhóm chuồng trại không có con giáp | Chủ dự án | Brief (3 → 4 con), story bible §3, roadmap M1a/M1b, systems index #14 | — |
| D-010 | 2026-12-05 | Duyệt ADR-0004 (lưu cục bộ M1) và ADR-0005 (bản địa hoá VI/EN, bảng chuỗi tự làm) | Điều kiện vào M1 | Chủ dự án | Không thêm package | ADR-0004, ADR-0005 Accepted |
| D-011 | 2026-12-05 | Chấp nhận M1 **không có chỗ tiêu tiền** sau khi mọi công trình đạt cấp 3 (~60–70 phút); sửa ưu tiên 1–2 của balance check (`g_e` 1,55, `g_cost` 1,6, giá danh mục) | M1 là bài thử 1 giờ; cửa hàng #22 ở M2 là chỗ tiêu | Chủ dự án | `design/balance/balance-check-m1-economy-2026-12-05.md` | — |
| D-012 | 2026-12-05 | **URP** chốt; **60 fps**; duyệt ADR-0003 (máy tham chiếu Android tầm trung 2021, iPhone 11/12) | Chủ dự án chọn 60 fps thay đề xuất 30 fps của agent; technical-preferences còn ghi Built-in | Chủ dự án | Ngân sách cảnh siết lại (M1: SetPass ≤ 40, draw call ≤ 150, 120k tam giác); 30 fps khi không chạm và tuỳ chọn tiết kiệm pin | ADR-0003 Accepted |
