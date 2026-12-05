# Design Review: Sản xuất idle (#9)

Ngày: 2026-12-05 · Chế độ: solo, workflow `minimal` · Specialists: không (solo) · Re-review: không
Tài liệu: `design/gdd/san-xuat-idle.md` · Đã đối chiếu: `tien-va-exp.md`, `danh-muc-cong-trinh.md`, `thu-nhap-vang-mat.md`, `the-chon-1-trong-3.md`, `lo-nha-va-o-dat.md`

## Completeness
5/5 mục chuẩn + Formulas (F5–F7, có biến, khoảng, mẫu). Thiếu Player Fantasy, Tuning Knobs (tư vấn).

## Dependency graph
✓ lo-nha, danh-muc, tien-va-exp, thu-nhap, cap-va-mo-o, the-chon. ✗ #4 Đồng hồ, #14 NPC, #24 Chợ phiên chưa có GDD. Hai chiều: #12 dùng #9 nhưng #9 không liệt kê #12; đã thêm.

## Kiểm công thức
F5: `stack_max = max(3, ceil(600/cycle_s))` cho ra: ruộng lúa 30, ruộng màu 10, giàn mướp 14, vườn chuối 7, máy tuốt 10, cối xay 5, chuồng gà 8, ao cá 4. Kho thực tế (= `stack_max × cycle_s`) là 600, 600, 630, 630, 600, 600, 600, 720 giây. Mẫu F6 (90 s → 4 chu kỳ, 24 tien, 16 exp, còn dở 10 s) đúng. Không có chia cho 0 (`cycle_s` ≥ 10).

## Required before implementation (đã sửa trong lượt này)
1. **`pend_cycles` suy ra từ `pend_tien / output hiện hành` bị sai sau khi nâng cấp** (ví dụ chờ 48 tien ở lv1 = 8 chu kỳ; sang lv2 thành 4,4 chu kỳ, làm sai F6 và trạng thái `Day`). Đã lưu `pend_cycles` thành trường riêng (quy tắc 2) và sửa bảng biến.
2. **Edge case "nâng cấp lúc kho đầy: kho rỗng" mâu thuẫn quy tắc 7** ("nâng không làm mất lượng chờ"). Đã viết lại: giữ `pend_*` và `pend_cycles`, `t0 = now`, vẫn `Day` đến khi chạm thu.
3. **AC ví dụ không khả thi** (`pend_tien` = 50 ở ruộng lúa lv1, mỗi chu kỳ 6). Đã đổi thành 48 (8 chu kỳ).
4. Dependencies thiếu #12; mô tả "danh mục cần thêm `stack_max`" đã xong, cập nhật.

## Recommended
1. Hai AC mô tả "chạm hai lần trong cùng khung hình" không kiểm được trên thiết bị thật; viết lại theo unit test: gọi `Collect` hai lần liên tiếp, tổng ví chỉ tăng một lần.
2. Kho thực tế của `ao_ca` là 720 s, dài hơn mục tiêu "10 phút" của F5; `thu-nhap-vang-mat.md` đã chuyển sang dùng kho thực tế. Nếu muốn đúng 600 s, đặt `stack_max` ghi đè = 3 (540 s) hoặc đổi chu kỳ thành 150 s với `stack_max` 4; để balance quyết.
3. Open Question "gom hết" cho HUD: M1 giữ như đã viết, chờ playtest.
4. Giờ máy nhảy tiến (cheat) nằm ở ADR-0004; ổn cho M1.

## Verdict: APPROVED (kèm concerns)
Sau khi sửa trường `pend_cycles`, quy tắc đủ chính xác để cài đặt bằng một hàm thuần `Settle` có test.
Scope signal: M (producer kiểm lại).
