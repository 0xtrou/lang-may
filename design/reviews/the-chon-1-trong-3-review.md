# Design Review: Thẻ chọn 1 trong 3 (#12)

Ngày: 2026-12-05 · Chế độ: solo, workflow `minimal` · Specialists: không (solo) · Re-review: không
Tài liệu: `design/gdd/the-chon-1-trong-3.md` · Đã đối chiếu: `cap-va-mo-o.md`, `danh-muc-cong-trinh.md`, `lo-nha-va-o-dat.md`, `san-xuat-idle.md`, balance-check, story bible E0

## Completeness
5/5 mục chuẩn + Formulas (F1–F4). Thiếu Player Fantasy, Tuning Knobs (tư vấn; `M_pity`, các trọng số `w` đã có trong bảng biến).

## Dependency graph
✓ cap-va-mo-o, danh-muc, san-xuat, lo-nha (đã thêm #2 vào "Phụ thuộc vào" vì thẻ ghi `built(1)` cho đúng một ô). ✗ #14, #25, #29, #33 chưa có GDD.

## Kiểm công thức / thử biên
- F1: 4 nhóm, 3 ô, `M_pity` = 2: mỗi bộ bỏ một nhóm nên nhóm bị bỏ 2 bộ sẽ bị ép vào bộ thứ 3 ✓; nhiều nhóm cùng `miss` ≥ 2 vẫn vừa 3 ô ✓.
- Biên: 0 nhóm, 1 nhóm, 2 nhóm có ứng viên đều có nhánh xử lý (bước 3, Edge Cases) ✓. Không có chia cho 0 (`Σw` ≥ 1 khi có ứng viên).
- F2 trọng số 3/2/1: máy mới 0,6 / nâng 0,4 ✓.

## Required before implementation (đã sửa trong lượt này)
1. **Bộ thẻ đầu (quy tắc 11, AC 4) không thể thoả với danh mục cũ**: `may_moc` đầu tiên có `unlock_cap` 3 nên ở `cap` 2 không có máy để làm thẻ, và `chuong_trai` bắt đầu ở cap 4. Phụ thuộc "mỗi nhóm có ≥1 công trình `unlock_cap ≤ 2`" vừa sai vừa thừa. Đã sửa ở #3 (`may_tuot_dap_chan` → 2) và viết lại phụ thuộc thành "≥3 nhóm, gồm `may_moc`". Cần chủ dự án xác nhận (xem review #3).
2. Tuất bị bỏ sót (D-009) ở phần giao diện và Open Question 7: đã sửa.
3. Open Question 3 (giới hạn số bản) đã có đáp án (D-008, `max_copies`); trọng số "bản thứ hai" đã đổi thành "bản kế tiếp".
4. Thiếu #2 trong Dependencies: đã thêm.

## Recommended
1. **Thẻ miễn `tien`** (Open Question 1) là giả định xuyên suốt: balance-check mô phỏng thẻ miễn. Cần chủ dự án xác nhận; nếu thẻ phải trả `cost_tien`, chạy lại `/balance-check`.
2. Thẻ "Quà lên cấp" (Open Question 2) là loại thứ ba ngoài hợp đồng "build hoặc upgrade"; AC 8 kiểm đúng hành vi hiện tại. Chủ dự án quyết giữ hay bỏ.
3. AC 6 và F1 nói "xuất hiện sau tối đa 3 bộ" nhưng AC đo "vắng quá 3": thực tế là vắng tối đa 2 bộ liên tiếp. Siết AC 6 thành "không vắng quá 2 bộ liên tiếp" khi viết test.
4. Open Question 4 (cổng `cap` cho nâng cấp lv2, lv3): hiện chỉ `unlock_cap` của công trình; mô phỏng không dùng cổng thêm. Nếu thêm cổng thì chạy lại balance.
5. AC 13 (mờ ~40%) và AC 14 là đo được; AC 14 cần #33 và 5 người chơi (đưa vào M1b).

## Verdict: APPROVED (kèm concerns)
Luật thẻ rõ, deterministic theo seed, có xử lý biên. Sau sửa dữ liệu bộ đầu, không còn xung đột với #3.
Scope signal: M (producer kiểm lại).
