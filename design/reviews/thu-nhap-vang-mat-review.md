# Design Review: Thu nhập khi vắng mặt (#13)

Ngày: 2026-12-05 · Chế độ: solo, workflow `minimal` · Specialists: không (solo) · Re-review: không
Tài liệu: `design/gdd/thu-nhap-vang-mat.md` · Đã đối chiếu: `san-xuat-idle.md`, `tien-va-exp.md`, `cap-va-mo-o.md`, balance-check ("Values That Need Attention")

## Completeness
5/5 mục chuẩn + Formulas (F8). Thiếu Player Fantasy, Tuning Knobs (tư vấn; các knob `T_cap`, `away_min_s`, `eff_off` đã có khoảng trong bảng biến).

## Dependency graph
✓ san-xuat-idle, tien-va-exp, cap-va-mo-o. ✗ #4, #1, #31, #33 chưa có GDD. #10 đã thêm vào mục Liên quan.

## Kiểm công thức
Mẫu 2 giờ (378 tien, 120 exp), 8 giờ (1.026 tien) và trần 20 giờ đúng với `eff_off` 0,10, ruộng lúa lv1. Hàm thuần, không chia cho 0.

## Required before implementation
1. **Doc vi phạm mục tiêu của chính nó, chưa quyết.** Tỉ trọng vắng mặt mẫu ≈ 65% (1.026 / (540 + 1.026)), mục tiêu ghi 40–60%, và chính doc nói "nếu cao hơn thì hạ `eff_off`" nhưng giữ 0,10. Hạ xuống 0,06 cho ~56%, 0,04 cho ~49%. Đây là số cân bằng; theo luật của task này không tự đổi. **Chủ dự án quyết** (câu hỏi 3). Đến khi quyết, doc chưa thể "đóng".
2. **`store_s_i` lệch thực tế** (đã sửa): F8 dùng `store_s` = 600 cho mọi công trình, trong khi kho thực tế = `stack_max × cycle_s` = 600–720 s. Đã định nghĩa `store_s_i = stack_max_i × cycle_s_i`.

## Recommended
1. **Công bằng khi rời lúc kho đang đầy dở**: gói bù đếm từ `away_s − store_s_i` như thể kho rỗng, nên người rời khi kho đầy 90% mất ~9 phút sản xuất bù. Cách đúng là trừ thời gian còn thiếu để đầy kho. Đổi là đổi cân bằng, đã ghi vào Open Questions cho economy-designer.
2. **AC "câu trung tính, không có từ trách móc"** chủ quan; viết lại: "chuỗi VI/EN của màn vắng mặt không chứa từ trong danh sách cấm (mất, lãng phí, bỏ lỡ, lost, wasted, missed), kiểm bằng script trên bảng chuỗi". Chưa sửa vì cần ux-designer chốt danh sách.
3. **Edge case "vắng 90 s, tổng 0" sai với ruộng lúa** (chu kỳ 20 s luôn cho > 0). Đã sửa ví dụ.
4. Vắng mặt chưa có exp từ gói bù: để chờ playtest (Open Questions có `eff_off_exp` 0,03).
5. Không có AC cho "không hiện màn lúc onboarding phút đầu" (quy tắc 8); thêm AC khi viết #25.

## Verdict: NEEDS REVISION
Chỉ vì quyết định cân bằng chưa có (mục 1); không có lỗi cấu trúc nào còn lại. Sau khi chủ dự án chốt `eff_off` (hoặc chấp nhận 65% và sửa mục tiêu), chuyển Approved. Không chặn M1a (không có tài sản nào phụ thuộc); chặn M1b entry (#13 phải Approved).
Scope signal: M (producer kiểm lại).

---

## Re-review 2026-12-05 (sau D-013: `eff_off` 0,04)
Chế độ: solo, workflow `minimal` · Specialists: không · Tài liệu đã đổi: `eff_off` 0,10 → 0,04 (chủ dự án chọn ~50%)

**Prior verdict resolved: Có.** Mục "Required 1" (tỉ trọng vượt mục tiêu) đã được chủ dự án quyết.
- Tính lại bằng tay (ruộng lúa lv1, kho 600 s): vắng 2 giờ = 180 + floor(0,04 × 0,30 × 6.600) = 180 + 79 → **259 `tien`**, 120 exp; vắng 8 giờ = 180 + floor(0,04 × 0,30 × 28.200) = 180 + 338 → **518 `tien`**; vắng 20 giờ bị trần 8 giờ → 518. Tỉ trọng 518 / (540 + 518) = **49%**, trong mục tiêu 40–60%. Mẫu, AC 1, AC 2 và mục "Tỉ trọng ước tính" đã sửa theo số mới (trước đó còn 378, 1.026, 65%).
- Hàm vẫn thuần, không chia cho 0; `store_s_i = stack_max_i × cycle_s_i` giữ nguyên.

Còn lại (recommended, không chặn): (1) công bằng khi rời lúc kho đang đầy dở (gói bù đếm như kho rỗng): đổi cân bằng, để economy-designer; (2) AC "câu trung tính, không từ trách móc" cần danh sách từ cấm do ux-designer chốt; (3) chưa có AC cho "không hiện màn lúc onboarding phút đầu".

### Verdict (re-review): APPROVED (kèm concerns)
Systems index: #13 `In Review` → `Approved`. Scope signal: M.
