# Sản xuất idle

> **Status**: Approved (design-review 2026-12-05, còn câu hỏi mở cho chủ dự án; xem design/reviews/san-xuat-idle-review.md)
> **Author**: economy-designer (agent) — chờ chủ dự án duyệt
> **Last Updated**: 2026-12-05
> **Implements**: brief core loop ("Ruộng và công trình tự làm ra thóc, tiền, exp, kể cả khi vắng mặt")

## Summary

- Mỗi công trình trên ô chạy chu kỳ riêng; chu kỳ xong thì sản lượng chờ trong kho nhỏ của công trình, người chơi chạm để thu (idle có chạm-thu).
- Kho có trần: đầy thì chu kỳ tạm dừng, không mất gì. Thu hoạch là lúc `tien` và `exp` vào ví (xem `tien-va-exp.md`).

> **Quick reference** — Layer: `Core` · Priority: `MVP (M1)` · Key deps: `Lô nhà và ô đất, Danh mục, Tiền và exp, Đồng hồ`

## Overview

- Áp dụng cho cả bốn nhóm: `ruong`, `cay_coi`, `may_moc`, `chuong_trai`; mọi công trình dùng cùng một luật, khác nhau ở số trong danh mục.
- Tính lười (lazy): không chạy bộ đếm từng giây; lưu mốc thời gian, tính số chu kỳ đã xong khi cần. Cùng hàm này dùng cho #13.
- Thóc chỉ là hiệu ứng: gặt thì hạt thóc bay thành `tien` và `exp`; không kho thóc ở M1.
- Cozy: không héo, không hỏng, không hạn chót; để lâu chỉ là đầy kho rồi chờ.

## Detailed Design

### Core Rules

1. Một ô có 0 hoặc 1 công trình. Ô trống không sản xuất. F1 có `ruong_lua` lv1 từ đầu.
2. Mỗi công trình lưu: `lv`, `t0` (mốc bắt đầu chu kỳ đang chạy), `pend_cycles` (số chu kỳ đã chốt, chờ thu; số nguyên, lưu riêng), `pend_tien`, `pend_exp` (số đã hoá thành lượng chờ thu). `pend_cycles` không suy từ `pend_tien` vì sản lượng đổi khi nâng cấp.
3. Số chu kỳ xong chưa chốt: `n = min(stack_max - pend_cycles, floor((now - t0)/cycle_s[lv]))`. Chốt thì cộng `n*output_*[lv]` vào `pend_*`, `t0 += n*cycle_s`.
4. **Kho:** trần `stack_max` chu kỳ mỗi công trình, mặc định đủ 10 phút sản xuất (Formulas F5). Kho đầy thì `t0` bị giữ ở `now` mỗi lần tính (chu kỳ dừng, không tích nợ).
5. **Thu:** chạm công trình có `pend_* > 0` thì `Credit(pend_tien, pend_exp)`, `pend_*=0`. Nếu kho chưa đầy, tiến độ chu kỳ dở giữ nguyên; nếu kho đầy, chu kỳ mới bắt đầu từ lúc chạm.
6. Một lần chạm thu một công trình. M1 chưa có nút "gom hết" trên HUD; màn vắng mặt (#13) gom hết một lần.
7. **Nâng cấp:** trước khi đổi `lv`, chốt `pend_*` theo số cấp cũ; lên cấp mới thì `t0 = now` và chu kỳ chạy theo `cycle_s`/`output_*` mới. Nâng không làm mất lượng chờ.
8. **Dựng mới:** công trình mọc lên với kho rỗng, `t0 = now`, chạy ngay. **Dỡ để đổi:** nếu chủ dự án duyệt luật 5 của layout-plan, thu hết `pend_*` vào ví trước khi dỡ (Open Questions).
9. Phản hồi: kho rỗng không hiện gì; có hàng chờ hiện bong bóng vẽ tay trên công trình (icon thóc, không số); kho đầy bong bóng "đầy" (nâu đất dịu). Số hạt thóc bay khi thu: `clamp(ceil(pend_cycles), 3, 12)` hạt *(guessed — tuning)*.
10. Con giáp (#14) chỉ trang trí/hoạt cảnh ở M1; không đổi sản lượng. Thêm hiệu ứng tăng sản lượng là thay đổi cân bằng, phải qua doc này.

### States and Transitions

| Trạng thái | Điều kiện | Chuyển |
|---|---|---|
| `Trong` | ô không có công trình | dựng xong thì `Dang_chay` |
| `Dang_chay` | `pend_cycles = 0`, kho chưa đầy | chu kỳ xong thì `San_sang` |
| `San_sang` | `0 < pend_cycles < stack_max` | chạm thu thì `Dang_chay`; đủ `stack_max` thì `Day` |
| `Day` | `pend_cycles = stack_max` | chạm thu thì `Dang_chay`; chu kỳ dừng |

### Interactions with Other Systems

- **#8 Tiền và exp:** `Credit(tien, exp)` khi thu; công thức sản lượng/giá ở F2–F3 của `tien-va-exp.md`.
- **#3 Danh mục:** cung cấp `output_tien[lv]`, `output_exp[lv]`, `cycle_s[lv]`, `cost_tien[lv]`; đề xuất thêm trường `stack_max` (mặc định tính từ F5, danh mục ghi đè được).
- **#2 Lô nhà:** biết ô nào có công trình nào; **#10:** nâng cấp/dựng gọi hàm "Build/Upgrade" ở đây.
- **#4 Đồng hồ:** nguồn `now` (UTC, cục bộ ở M1, server ở M2).
- **#13:** dùng lại hàm `Settle(structure, now)` để tính kho khi người chơi vắng mặt.

## Formulas

**F5 — Trần kho:** `stack_max = max(3, ceil(store_s / cycle_s[lv]))`.

| Biến | Ý nghĩa | Khoảng | Mặc định |
|---|---|---|---|
| `store_s` | giây sản xuất tối đa kho giữ | 120–3600 | 600 *(guessed — tuning)* |
| `cycle_s[lv]` | giây một chu kỳ | 10–600 | theo danh mục (ruộng lv1: 20 *(guessed — tuning)*) |

Mẫu ruộng lúa lv1: `ceil(600/20)` = 30 chu kỳ → kho tối đa 180 tien, 120 exp.

**F6 — Chốt chu kỳ (lazy):** `n = min(stack_max - pend_cycles, floor(max(0, now - t0) / cycle_s[lv]))`; `pend_tien += n*output_tien[lv]`; `pend_exp += n*output_exp[lv]`; `t0 += n*cycle_s[lv]` (nếu đầy thì `t0 = now`).

| Biến | Ý nghĩa | Khoảng | Mặc định |
|---|---|---|---|
| `now`, `t0` | giây UTC | số nguyên | — |
| `pend_cycles` | số chu kỳ đang chờ (trường lưu riêng, quy tắc 2) | 0–`stack_max` | 0 |

Mẫu: ruộng lv1, bỏ 90 s: `n = floor(90/20) = 4` → 24 tien, 16 exp chờ, `t0` dịch 80 s, còn dở 10 s.

**F7 — Tốc độ tham chiếu:** `rate_tien[lv] = output_tien[lv] / cycle_s[lv]`; dùng cho giá (F3 trong `tien-va-exp.md`) và #13. Ruộng lúa: 0,30 · 0,55 · 0,97 tien/s ở lv1–3.

**Nhịp thu mong đợi:** kho 10 phút nghĩa là người chơi chủ động ghé mỗi ~10 phút sẽ không phí; ghé thưa hơn thì thành gói vắng mặt (#13) ở tốc độ thấp hơn. Đây là cơ chế chính khiến "quay lại" có thưởng.

## Edge Cases

- Giờ máy lùi (`now < t0`): coi `n=0`, đặt `t0 = now`; không trừ, không thưởng.
- Giờ máy nhảy tiến lớn: `n` bị trần `stack_max` nên một công trình không quá 10 phút sản lượng; phần lớn hơn nằm ở #13 (xem Open Questions chống gian lận).
- Chạm thu khi `pend_* = 0`: không làm gì, chỉ rung nhẹ công trình; không tiêu chu kỳ dở.
- Nâng cấp lúc kho đầy (`Day`): chốt kho theo cấp cũ, `pend_*` và `pend_cycles` giữ nguyên, `t0 = now`; công trình vẫn `Day` tới khi người chơi chạm thu (`cycle_s` không đổi theo cấp nên `stack_max` không đổi); không mất lượng chờ.
- Danh mục đổi `cycle_s` hoặc `output_*` ở bản cập nhật: lượng chờ đã chốt giữ nguyên; chu kỳ dở tính theo thông số mới.
- Công trình `pend_cycles > stack_max` do `stack_max` giảm: không cắt lượng đã có, chỉ chặn tích thêm.
- Hai thu cùng lúc (chạm đôi): lần thứ hai thấy `pend_*=0`, không cộng đôi (Credit chỉ chạy khi `pend>0`, đọc-và-xoá nguyên tử).
- Ô không có công trình hợp lệ trong danh mục (id lạ sau cập nhật): ô giữ nguyên, không sản xuất, không lỗi; ghi log.

## Dependencies

- Phụ thuộc: #2 Lô nhà, #3 Danh mục, #8 Tiền và exp, #4 Đồng hồ.
- Được dùng bởi: #13 Thu nhập vắng mặt, #10 Cấp và mở ô, #12 Thẻ (công trình mới/nâng cấp sản xuất ngay khi chốt, qua hàm Build/Upgrade ở #10), #14 NPC (hoạt cảnh), #24 Chợ phiên (sau).
- Danh mục đã có trường `stack_max` (tuỳ chọn, `danh-muc-cong-trinh.md` quy tắc 2) và ghi cấp 1–3 cho cả 4 nhóm.

## Acceptance Criteria

- **Given** F1 ruộng lv1 `t0=T`, **when** `now=T+90 s`, **then** `pend_tien=24`, `pend_exp=16`, ví chưa đổi.
- **Given** kho ruộng lv1 có 30 chu kỳ, **when** `now` tăng thêm 1 giờ, **then** `pend_cycles` vẫn 30 và trạng thái `Day`.
- **Given** `pend_tien=24`, **when** chạm thu, **then** ví +24 tien +16 exp, `pend=0`, 3–12 hạt thóc bay, chu kỳ dở không mất.
- **Given** ruộng lúa lv1 có `pend_cycles=8`, `pend_tien=48`, **when** nâng lv2, **then** `pend_cycles` vẫn 8, `pend_tien` vẫn 48 và chạm thu cho đúng 48 tien.
- **Given** `now < t0`, **when** tính kho, **then** không có lỗi, `pend` không đổi, `t0=now`.
- **Given** chạm thu hai lần trong cùng khung hình, **then** ví chỉ tăng một lần.
- **Given** ô trống, **when** chạm, **then** không cộng gì (mở UI chọn công trình do #10 xử lý).
- **Given** công trình 4 nhóm trong danh mục, **then** cả bốn dùng cùng hàm F6 (kiểm bằng unit test với dữ liệu mẫu).

## Open Questions

- `store_s`=600 và nhịp thu 10 phút có đủ "chạm cho vui" mà không làm người chơi lo phải về đúng giờ? (playtest M1)
- Có thêm nút "gom hết" trên HUD không? (#29; giảm chạm nhưng giảm cảm giác gặt từng ô)
- Dỡ công trình để đổi (layout-plan luật 5): hoàn lại bao nhiêu `tien`? Gợi ý 0% hoàn nhưng thu hết hàng chờ; chờ chủ dự án.
- Chống gian lận đồng hồ máy: xem `thu-nhap-vang-mat.md`.
- Chu kỳ khác nhau giữa các nhóm (máy móc nhanh/ít, cây cối chậm/nhiều): do danh mục quyết; doc này chỉ khoá dạng công thức.
