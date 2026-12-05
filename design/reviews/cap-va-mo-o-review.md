# Design Review: Cấp và mở ô (#10)

Ngày: 2026-12-05 · Chế độ: solo, workflow `minimal` · Specialists: không (solo) · Re-review: không
Tài liệu: `design/gdd/cap-va-mo-o.md` · Đã đối chiếu: `tien-va-exp.md`, `lo-nha-va-o-dat.md`, `danh-muc-cong-trinh.md`, `the-chon-1-trong-3.md`, balance-check, D-009, D-011

## Completeness
5/5 mục chuẩn + Formulas (F1–F3). Thiếu Player Fantasy, Tuning Knobs (tư vấn).

## Dependency graph
✓ tien-va-exp, lo-nha, danh-muc, the-chon. ✗ #14, #25, #29, #33, #31 chưa có GDD. Hai chiều: #13 nhắc lại #10 (đã thêm).

## Kiểm công thức
F1 dãy 12…3577, tổng 10.060 ✓ (xem review #8). F2 giá mở ô 60, 87, 126, 183, 265, 385, 558, 809, 1172, 1700, tổng 5.345 ✓. `unlock_cap(k) = k+1` khớp bảng quy tắc 4.

## Required before implementation (đã sửa trong lượt này)
1. **AC 1 và AC 2 dùng `E0` = 50 cũ** (gặt đủ 50 exp; `exp_cur`=40 + 30). Với `E0` = 12 các AC này sai/không kiểm được. Đã viết lại: 12 exp lên cấp 2; `exp_total` 8 + 10 → cấp 2, `exp_cur` 6.
2. **Quy tắc 7 mâu thuẫn bảng danh mục**: "ruộng hoàn vốn 3–6 phút, nhóm khác không hoàn vốn `tien`" trong khi balance-check đặt cấp 1 ≈ 9 phút cho mọi công trình, và mọi công trình đều ra `tien`. Đã viết lại theo số hiện hành.
3. **Sự kiện lên cấp và mô hình exp không khớp #8** (xem review #8): đã thống nhất `exp_total` là nguồn duy nhất, `level_up` tách từng cấp.
4. **Tuất bị bỏ sót** (D-009): "chuong_trai chưa có NPC", Open Question 4, AC 9. Đã sửa theo D-009.
5. **Trạng thái ô tên khác #2**: đã thêm bảng ánh xạ.

## Recommended
1. **AC 11 (±25% so với F3)**: trước khi sửa `unlock_cap` của máy tuốt (xem review #3), mô phỏng lệch −26% ở cấp 5 và −29% ở cấp 7, tức fail. Sau sửa lệch lớn nhất −22%. Giữ AC; nếu chủ dự án hoàn lại thay đổi ở #3, AC này cần nới.
2. AC 10 (≥4/5 người chơi đạt cấp ≥ 6 trong 10 phút đầu): mô phỏng cho cấp 6 ở phút 6,0; có dư. Giữ.
3. Open Question 6 ("session_start" cho kill condition): chuyển cho #33 viết, nhưng đây là điều kiện đo của checkpoint M1b, cần có trước playtest.
4. Open Question 2/3/7 vẫn chờ chủ dự án (thẻ miễn; `max_cap` 15; dỡ công trình).

## Verdict: APPROVED (kèm concerns)
Sau khi bỏ số cũ, tài liệu nhất quán với F1/F2 và balance-check. Concerns đều là câu hỏi cân bằng cho chủ dự án, không chặn M1a.
Scope signal: M (producer kiểm lại).
