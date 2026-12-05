# Design Review: Lô nhà và ô đất (#2)

Ngày: 2026-12-05 · Chế độ: solo, workflow `minimal` (5 mục chuẩn là tư vấn) · Specialists: không (solo) · Re-review: không, lần đầu
Tài liệu: `design/gdd/lo-nha-va-o-dat.md` · Đã đối chiếu: `cap-va-mo-o.md`, `danh-muc-cong-trinh.md`, `san-xuat-idle.md`, `the-chon-1-trong-3.md`, `production/decisions.md` (D-008, D-009)

## Completeness
Có Overview, Detailed Design, Edge Cases, Dependencies, Acceptance Criteria (5/5 mục chuẩn). Thiếu Player Fantasy, Formulas, Tuning Knobs: tư vấn ở `minimal`; Formulas không cần vì hệ này không có công thức (số ô và số điểm đặt là hằng).

## Dependency graph
- ✓ danh-muc-cong-trinh.md, cap-va-mo-o.md, san-xuat-idle.md, the-chon-1-trong-3.md: có file.
- ✗ #6 Camera, #14 NPC, #22 Cửa hàng: chưa có GDD (Not Started trong systems index). Không chặn M1a.
- Hai chiều: #3, #10, #9 đều nhắc lại #2. #12 trước đây không liệt kê #2; đã sửa ở `the-chon-1-trong-3.md`.

## Registry
Không có `design/registry/entities.yaml`; đối chiếu bằng các GDD liên quan. Số 12 ô, 15 điểm đặt, id ô khớp `cap-va-mo-o.md` (L1…R4, F1…F4).

## Required before implementation (đã sửa trong lượt này)
1. **Mâu thuẫn với #10 về điều kiện mở ô.** #2 chỉ yêu cầu `cap` đủ; #10 thêm "ô đứng trước đã mở". Đã sửa bảng chuyển trạng thái, thêm AC 2b. Đã thêm bảng ánh xạ tên trạng thái (#10 dùng `Locked/Sẵn sàng/Trống/Occupied`).
2. **Mâu thuẫn về cách dựng công trình.** #2 nói "chỉ qua thẻ" và "trả `cost_tien[1]`"; #12 nói thẻ miễn `tien`; #10 nói có "dựng trực tiếp". Đã làm ba tài liệu cùng ghi giả định hiện hành (thẻ miễn, như balance-check mô phỏng) và đưa phần chưa quyết thành Open Question 5 cho chủ dự án. Không đổi quyết định nào của chủ dự án.
3. **Open Question 2 đã lỗi thời** (thứ tự mở ô đã chốt ở #10, D-009). Đã đánh dấu giải xong.

## Recommended
1. Open Question 1 (dỡ công trình, hoàn 50%): chủ dự án chưa duyệt; M1 không dỡ (#10 Edge Cases). Chốt trước M2.
2. AC 6 ("bất kỳ bản cập nhật nào ... không đổi") cần test dữ liệu cụ thể: một fixture lô lưu phiên bản cũ nạp bằng bản mới. Viết khi có story.
3. Open Question 4 (15 điểm đặt có đủ cho cửa hàng M2): chưa thể trả lời trước #22.

## Nice-to-have
Thêm Tuning Knobs (số điểm đặt) khi chuyển sang chế độ `standard`/`full`.

## Verdict: APPROVED (kèm concerns)
Cấu trúc rõ, quy tắc đủ chính xác để lập trình. Còn một câu hỏi chủ dự án (thẻ miễn hay không), không chặn tài sản M1a vì không đổi hình dạng ô hay công trình.
Scope signal: S (producer kiểm lại).
