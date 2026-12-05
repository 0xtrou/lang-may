# Design Review: Nâng cấp nhà ba gian (#2b)

Ngày: 2026-12-05 · Chế độ: solo, workflow `minimal` · Specialists: không (solo) · Re-review: không, lần đầu
Tài liệu: `design/gdd/nang-cap-nha.md` · Đã đối chiếu: `lo-nha-va-o-dat.md`, `tien-va-exp.md`, `cap-va-mo-o.md`, `design/assets/specs/m1a-lo-nha-assets.md`, balance sim và addendum, D-013, D-014
Lưu ý: tài liệu do cùng phiên này viết trong lượt trước; review không độc lập như đợt đầu. Nên có một lần review `full` với agent khác trước M1b.

## Completeness
Đủ 7 mục theo yêu cầu của chủ dự án (Summary, Overview, Detailed Design, Formulas, Edge Cases, Dependencies, Acceptance Criteria) + Open Questions. Player Fantasy, Tuning Knobs: tư vấn.

## Dependency graph
✓ lo-nha, tien-va-exp, cap-va-mo-o. ✗ #14, #22, #25, #29, #33 chưa có GDD. Hai chiều: #2 và #10 trỏ về #2b; **#8 chưa liệt kê #2b trong "Được dùng bởi" (đã sửa)**.

## Kiểm công thức và số
F1: 1.200 → 3.000 (1.200 × 2,5) ✓, khoảng `H0` 600–3000 và `g_nha` 1,6–3,0 không cho giá âm hay vô hạn; cực trị 3000 × 3 = 9.000 vẫn mua được trước phút 60 với thu nhập 15,9 tien/s. F2: cổng 7 và 12, `max_cap` 15 ✓. Bảng sim khớp lần chạy (`none/last/first`).

## Required before implementation
1. **D-014 mâu thuẫn với "15 điểm cố định" của #2.** D-014 mở thêm điểm đặt theo cấp nhà, trong khi `lo-nha-va-o-dat.md` quy tắc 9–10 và AC 6 nói 15 điểm không đổi và "không bao giờ cần điểm mới". **Đã giải:** giữ 15 id và toạ độ bất biến, thêm `unlock_house_lv` (cấp 1: 11 điểm, cấp 2: 13, cấp 3: 15), cập nhật #2 (quy tắc 9, AC 6b) và #2b (6b, AC 9b). Số điểm mỗi cấp là *(guessed)*.
2. Thiếu #2b ở Dependencies của #8: đã thêm.

## Recommended
1. AC 13 dựa vào kết quả script cân bằng, không phải hành vi game: đã viết lại thành lệnh cụ thể với ngưỡng; thay bằng test chơi ở M1b.
2. Điểm đặt chưa mở "không hiện dấu": UX #29 cần quyết có gợi ý "cấp 2 mở thêm 2 chỗ" hay không (đã đưa vào hộp thông tin, chờ ux-designer).
3. Hệ thống trang trí nhà (kho đồ, cửa hàng, vật đặt) chưa có GDD; M1 chỉ là dữ liệu. Cần trước M2 (#22).
4. `H0`, `g_nha`, cổng cấp đều là giả định; sim hai chính sách mua cho chênh ≤ 1,3 phút nên chưa có đáp án thống trị.
5. Ba mô hình nhà phải khớp toạ độ 15 điểm đặt (AC 8): cần script kiểm khi import (M1a).

## Verdict: APPROVED (kèm concerns)
Quy tắc rõ, không làm đổi sản lượng đã cân bằng, khớp ngân sách ADR-0003 và D-013, D-014. Scope signal: S (producer kiểm lại).
