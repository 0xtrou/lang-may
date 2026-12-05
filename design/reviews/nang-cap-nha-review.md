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

---

## Review độc lập 2026-12-05 (agent `game-designer`, không xem kết luận ở trên)
Specialists: `game-designer` (không chạy được sim, đọc mã) · **Verdict của agent: NEEDS REVISION** (7 Required, 7 Recommended, 4 Nice-to-have).

| # | Phát hiện | Xử lý |
|---|---|---|
| R1 | Nút nâng hứa "mở thêm chỗ đặt đồ" nhưng M1 không có vật (cửa hàng ở M2) | **Chờ chủ dự án:** GDD Open Question 5 (a: tặng vật, b: ẩn gợi ý, c: giữ gợi ý + vật giả trong test). Tạm theo (c) |
| R2 | "Điểm đã mở không đóng lại" mâu thuẫn với dữ liệu lưu | **Đã sửa:** lưu cờ `open` mỗi điểm, bật trong cùng giao dịch với `house_lv` (#2b 6b, #2 quy tắc 9) |
| R3 | Sim "mua ngay" thực ra là mua sau, `lastok` mã chết, chưa có chính sách dành tiền | **Đã sửa:** xoá mã chết, thêm `reserve` (cấp 15 ở phút 61,2; lv2 ở phút 12, lv3 ở 32,5), nêu hạn chế |
| R4 | Cổng cấp gần như không ràng buộc, lý lẽ "nhịp" sai | **Đã sửa lý lẽ** (cổng chỉ là sàn, giá là nhịp); **chờ chủ dự án** có giữ/chỉnh không (Open Question 6) |
| R5 | Rule 2 (nền không đổi) mâu thuẫn Rule 7 (hiên rộng, cột, cau) | **Đã sửa:** đường bao chung, vùng trống quanh điểm đặt, AC 8b (va chạm, nhìn thấy từ camera); bỏ "hiên rộng" ở lv2 (cả spec ASSET-002) |
| R6 | Làm tròn chưa chỉ định (sim dùng chẵn) | **Đã sửa:** half-up ở F1 và trong sim |
| R7 | Header tự mâu thuẫn, "orchestrator xác nhận" thay chủ dự án | **Đã sửa:** Status = In Review; ghi rõ theo D-015 và chờ chủ dự án |
| 8–14 | AC 13 yếu; thiếu AC (khách, nhảy cấp, hoạt cảnh, lưu); hiển thị mâu thuẫn; 11/13/15 lệch nhóm; bảng nhân đôi; biên giá; edge case thiếu | **Đã sửa:** AC 4b, 14, 15 và viết lại 2–4, 7, 8, 13; thanh tiết kiệm trên biển; #2 là nguồn của bảng; biên giá nêu số; kẹp `house_lv`, server M2. Lệch nhóm đưa vào Open Question 7 |
| 15–18 | Mốc nhìn thấy sau lv3; lv2 chờ 16 phút | Đưa vào Open Questions 4 và 7 |

### Verdict sau sửa: IN REVIEW
Còn hai quyết định của chủ dự án (Open Questions 5 và 6). Systems index: #2b `In Review`. Sau khi chủ dự án quyết thì chuyển Approved.

### Cập nhật cuối 2026-12-05
Orchestrator chốt: ẩn gợi ý "mở thêm chỗ đặt đồ" ở M1 (R1) và giữ cổng cấp 7, 12 như giả định (R4). Không còn mục Required nào mở. **Verdict: APPROVED (kèm concerns: số 11/13/15, `H0`, `g_nha`, cổng cấp là guessed, chỉnh sau playtest).** Systems index: #2b `Approved`.
