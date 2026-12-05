# Cấp và mở ô (System #10)

> **Status**: In Design
> **Author**: game-designer (agent) — chờ chủ dự án duyệt
> **Last Updated**: 2026-12-05

## Summary

Hệ thống sở hữu `cap` (cấp người chơi): đường cong exp lên cấp, cấp tối đa của M1, thứ tự và giá mở 11 ô đất còn lại, và quy tắc chọn giữa "mở rộng ruộng" với "xây công trình". Mỗi lần lên cấp phát một bộ thẻ (#12); mỗi ô mở ra là một khoảnh khắc thưởng có ánh sáng ấm. Không có thất bại: chọn chưa tối ưu chỉ làm chậm tiến độ.

> **Quick reference** — Layer: `Core` · Priority: `MVP (M1)` · Key deps: `Tiền và exp (#8), Lô nhà và ô đất (#2), Danh mục (#3), Thẻ 1 trong 3 (#12)`

## Overview

Hệ thống trả lời câu hỏi của brief: "mở khoá có vui không". Nó chỉ sở hữu: `cap`, `exp_to_next`, `max_cap`, trạng thái và giá của 11 ô (F1 có sẵn ruộng, không tính). Nó KHÔNG sở hữu tốc độ ra `tien`/`exp` (`tien-va-exp.md`, `san-xuat-idle.md`) và dữ liệu công trình `unlock_cap`, `cost_tien[lv]` (`danh-muc-cong-trinh.md`); chỉ tham chiếu. Bốn nhóm: `ruong`, `cay_coi`, `may_moc`, `chuong_trai`.

## Detailed Design

### Core Rules
1. Bắt đầu: `cap = 1`, `exp_cur = 0`. `max_cap` M1 = 15 *(guessed — tuning)*.
2. Khi #8 cộng exp: `exp_cur += x`. Lặp: nếu `cap < max_cap` và `exp_cur >= exp_to_next(cap)` thì `exp_cur -= exp_to_next(cap)`, `cap += 1`, phát `level_up`, thêm 1 bộ thẻ vào hàng chờ của #12. Phần dư được giữ.
3. Ở `max_cap`: không còn lên cấp, `exp_cur = 0`; exp vẫn cộng vào `total_exp` (thống kê) nhưng thanh exp hiện "Tối đa".
4. **Thứ tự mở ô** (cố định, đối xứng trái–phải–trước; chỉ mở theo thứ tự, ô k+1 chỉ "Sẵn sàng" khi ô k đã mở):

| k | Ô | unlock_cap | tien | k | Ô | unlock_cap | tien |
|---|---|---|---|---|---|---|---|
| 1 | L1 | 2 | 0 (tặng) | 7 | L3 | 8 | 385 |
| 2 | R1 | 3 | 60 | 8 | R3 | 9 | 558 |
| 3 | F2 | 4 | 87 | 9 | F4 | 10 | 809 |
| 4 | L2 | 5 | 126 | 10 | L4 | 11 | 1172 |
| 5 | R2 | 6 | 183 | 11 | R4 | 12 | 1700 |
| 6 | F3 | 7 | 265 | | | | |

   Giá và cấp sinh từ F2, tính lại bằng công thức, không gõ tay. Ô nào cũng nhận công trình bất kỳ nhóm (layout-plan: ô không gắn công trình).
5. Ô 1 (L1) tự mở, không tốn `tien`, ngay khi lên cấp 2 và trước khi hiện thẻ (để thẻ đầu có chỗ dựng; khớp "First minute" và E0).
6. Mở ô k ≥ 2: người chơi chạm cọc dây ở ô "Sẵn sàng", thấy giá, bấm "Mở"; trừ `tien` và đổi trạng thái là một giao dịch nguyên tử. Không đủ `tien`: nút xám, hiện giá, không âm thanh lỗi.
7. **Luật quyết định (brief, Challenge):** `tien` có hai chỗ tiêu, người chơi tự chọn, không có thứ tự bắt buộc:
   - *Mở rộng:* mở ô kế + dựng `ruong` lên ô trống để tăng thu nhập (chậm lời, lời lâu dài).
   - *Xây dựng:* nâng cấp hoặc dựng công trình khác nhóm (tiện ích, đẹp nhà, exp) với giá `cost_tien[lv]` của danh mục.
   Ràng buộc để không có đáp án thống trị *(guessed — tuning)*: thời gian hoàn vốn của `ruong` mới 3–6 phút, còn nhóm khác không hoàn vốn `tien` nhưng cho exp, tiện ích hoặc thẩm mỹ; không nhóm nào vừa lời vốn nhanh nhất vừa nhiều exp nhất.
8. Thẻ lên cấp (#12) miễn `tien`; đường trả `tien` (nâng cấp trực tiếp) luôn mở song song, để `tien` còn chỗ tiêu khi đã mở hết ô.

### States and Transitions
Ô đất (F1 khởi đầu `Occupied`, 11 ô còn lại `Locked`):

| Từ | Đến | Điều kiện | Hiệu ứng |
|---|---|---|---|
| Locked | Sẵn sàng | `cap >= unlock_cap(k)` và ô k-1 đã mở | cọc dây sáng nhẹ, hiện giá |
| Sẵn sàng | Trống (đã mở) | trả `tien` (k=1: tự động) | `plot_unlocked`, khoảnh khắc mở ô |
| Trống | Có công trình | chọn thẻ BUILD (#12) hoặc dựng trực tiếp | công trình mọc, NPC bước vào |

Không có bước quay lại (M1 không dỡ công trình, xem Open Questions). `cap` chỉ tăng.

**Khoảnh khắc mở ô** (art bible §2 trạng thái c): vầng sáng ~3500K rọi đúng ô; phần còn lại của lô tối đi ~20% trong 1–2 s; nảy, lấp lánh. Chạm để bỏ qua sau 0,5 s. Trình tự: `level_up` (HUD sáng 0,5 s) → ánh sáng ô (chỉ khi có ô vừa mở) → hiện thẻ (trạng thái d). Khi công trình mọc lên, lặp lại ánh sáng rồi **NPC con giáp bước vào làm**: Sửu cho `ruong`, Thân cho `may_moc`, Hợi cho `cay_coi`. `chuong_trai`: chưa có NPC ở M1 (xem Open Questions).

### Interactions with Other Systems
- **#8 Tiền và exp:** vào = exp cộng, `tien` trừ; ra = `cap`, `exp_cur`.
- **#2 Lô nhà:** đọc/ghi trạng thái 12 ô; bố cục không đổi.
- **#3 Danh mục:** đọc `unlock_cap`, `cost_tien[lv]`.
- **#12 Thẻ:** nhận `level_up`, `cap`, danh sách ô trống đã mở.
- **#14 NPC, #25 Onboarding, #29 HUD:** nhận sự kiện mở ô, hiển thị cấp/thanh exp/giá ô.
- **#33 Analytics:** phát `level_up`, `plot_unlocked` (tên sự kiện; tham số do #33 quyết).

## Formulas

**F1. exp lên cấp tiếp theo:** `exp_to_next(n) = round_half_up(E0 * g_e^(n-1))`, `n` ∈ [1, 14].

| Biến | Ý nghĩa | Giá trị |
|---|---|---|
| `n` | cấp hiện tại | 1–14 |
| `E0` | exp cần để lên cấp 2 | 12 *(guessed — tuning; đối chiếu 2026-12-05: hạ từ 50 để khớp "lên cấp 2 trong phút đầu" của brief, ruộng lv1 cho 4 exp/20 s)* |
| `g_e` | hệ số tăng | 1,55 *(balance-check 2026-12-05: 1,30 cho cấp 15 ở phút 15; 1,55 cho phút ~56–63, `design/balance/balance-check-m1-economy-2026-12-05.md`)* |

Bảng (`E0` = 12, `g_e` = 1,55): 12 · 19 · 29 · 45 · 69 · 107 · 166 · 258 · 400 · 620 · 961 · 1489 · 2308 · 3577; tổng tới cấp 15 = 10.060 exp.

**F2. giá mở ô:** `plot_cost(k) = 0 nếu k=1; ngược lại round_half_up(C0 * g_p^(k-2))`; `unlock_cap(k) = k + 1`, `k` ∈ [1, 11].

| Biến | Ý nghĩa | Giá trị |
|---|---|---|
| `k` | số thứ tự mở ô | 1–11 |
| `C0` | giá ô thứ 2 | 60 *(guessed — tuning)* |
| `g_p` | hệ số tăng | 1,45 *(guessed — tuning)* |

Ví dụ: k=5 → 60×1,45^3 = 182,9 → 183. Tổng 11 ô = 5345 `tien`. `g_p` > `g_e` có chủ ý: càng về sau càng phải mở rộng thu nhập.

**F3. nhịp mục tiêu (ràng buộc cho #8, #9; không phải số sản xuất):** `T(n) = T0 * g_t^(n-1)` phút giữa cấp n và n+1, `T0 = 1`, `g_t = 1,2` *(guessed — tuning)*. Đạt cấp 7 sau ~9,9 phút (đúng "phút 5–10" của brief), cấp 15 sau ~59 phút chơi.
Exp/s cần của người chơi hoạt động: `r_exp(n) = exp_to_next(n) / (60*T(n))` → với `E0` = 12: n=1: 0,2; n=5: 0,27; n=10: 0,41; n=14: 0,57 *(tính lại sau đối chiếu; cần `/balance-check`)*. Mô phỏng (người chơi tham lam, `design/balance/balance-check-m1-economy-2026-12-05.md`): cấp 7 ở phút 7,0; cấp 10 ở 17; cấp 15 ở 56; đủ 12 ô ở phút 33.
`tien`/s tối thiểu để mở ô trong một nhịp cấp: `r_tien(k) = plot_cost(k) / (60*T(k+1))` → k=2: 0,69; k=11: 3,81. Chưa tính nâng cấp, nên thu nhập thực phải cao hơn (Open Questions).

## Edge Cases
- **Nhiều cấp cùng lúc (exp lớn, vắng mặt):** lên cấp lần lượt, mỗi cấp phát `level_up` và một bộ thẻ vào hàng chờ; không mất cấp nào. Ánh sáng ô chỉ chiếu cho ô vừa mở, xếp hàng, không chồng.
- **Lên cấp khi đang xem thẻ/màn vắng mặt:** xếp hàng, hiện sau khi đóng.
- **Đạt `max_cap`:** exp dư bỏ khỏi thanh, vẫn cộng `total_exp`; thẻ ngừng phát; đường trả `tien` vẫn dùng được.
- **Đổi hằng số giữa các bản:** giữ `cap`, kẹp `exp_cur < exp_to_next(cap)`; cấp không bao giờ giảm.
- **Thoát giữa lúc mở ô:** giao dịch nguyên tử; hoặc đã trừ tiền và ô đã mở, hoặc chưa trừ gì.
- **Tiền = đúng giá:** mở được, `tien` về 0, không âm.
- **Số nguyên:** `tien`, `exp` lưu 64-bit; làm tròn half-up chỉ ở F1, F2.
- **Người chơi bỏ ô trống:** hợp lệ; không phạt, #12 vẫn có thẻ nâng cấp.
- **Chuyển giờ máy:** không ảnh hưởng `cap`; chống gian lận thu nhập vắng mặt thuộc ADR-0004.

## Dependencies
- **Phụ thuộc vào:** #8 (exp/`tien`), #2 (12 ô), #3 (`unlock_cap`, `cost_tien[lv]`).
- **Được dùng bởi:** #12 (cap, ô trống), #14 (NPC bước vào), #25 (E0 nhịp 2), #29 (HUD), #33 (sự kiện), #13/#31 (màn vắng mặt hiện cấp vừa lên).
- Phải khớp hai chiều với `tien-va-exp.md`, `san-xuat-idle.md`, `danh-muc-cong-trinh.md`, `the-chon-1-trong-3.md`.

## Acceptance Criteria
1. **Given** game mới, **When** gặt đủ 50 exp, **Then** `cap = 2`, phát `level_up`, L1 mở không trừ `tien`, phát `plot_unlocked`, rồi mới hiện thẻ.
2. **Given** `exp_cur=40`, **When** cộng 30, **Then** `cap=2`, `exp_cur=20`.
3. **Given** exp cộng đủ lên 3 cấp, **When** xử lý, **Then** có đúng 3 `level_up` theo thứ tự và 3 bộ thẻ chờ.
4. **Given** `cap=3`, `tien=59`, **When** chạm cọc R1, **Then** nút "Mở" bị xám và `tien` vẫn 59; **When** `tien=60` và bấm "Mở", **Then** `tien=0`, R1 `Trống`, có `plot_unlocked`.
5. **Given** `cap=12` và F2…L4 đã mở, **When** xem R4, **Then** giá hiện 1700.
6. **Given** `cap=15`, **When** cộng exp, **Then** `cap` vẫn 15, không `level_up`.
7. **Given** ô đang `Locked`, **When** `cap` đủ nhưng ô trước chưa mở, **Then** ô vẫn `Locked`.
8. **Given** một ô mở, **When** khoảnh khắc chạy, **Then** vầng sáng chiếu ô, phần còn lại tối ~20% trong 1–2 s, chạm sau 0,5 s bỏ qua được, và lô trở về sáng bình thường.
9. **Given** công trình `may_moc` vừa dựng, **Then** Thân bước vào làm; `ruong` là Sửu; `cay_coi` là Hợi.
10. **Given** 5 người chơi thử, **When** chơi 10 phút đầu, **Then** ≥4/5 đạt cấp ≥6 và mỗi người có ≥3 `level_up` và ≥2 `plot_unlocked` (đo bằng analytics; ngưỡng *(guessed — tuning)*).
11. **Given** bản ghi analytics, **Then** có đủ `level_up`, `plot_unlocked` để tính thời gian giữa hai cấp (so với F3 ±25%).

## Open Questions
1. Mở ô theo thứ tự cố định hay cho tự chọn ô (cùng giá theo thứ tự mở)? Mặc định: cố định, vì ô cùng kích thước và đối xứng.
2. Xác nhận: thẻ miễn `tien`, và nâng cấp trực tiếp bằng `tien` song song? Đây là chỗ tiêu `tien` chính sau khi mở hết ô.
3. `max_cap = 15` và nhịp ~1 giờ đủ cho M1 chưa? (chờ playtest)
4. Nhóm `chuong_trai` chưa có NPC (M1 chỉ Sửu, Thân, Hợi): để vật nuôi tự đứng hay mượn Sửu?
5. `economy-designer`: thu nhập `tien` có đạt `r_tien` cộng cả chi nâng cấp không?
6. Kill condition "quay lại hôm sau" cần sự kiện phiên chơi (ví dụ `session_start`), ngoài 4 sự kiện của hợp đồng; #33 quyết tên.
7. Dỡ công trình (layout-plan luật 5, guessed): ngoài M1; nếu có, hoàn bao nhiêu `tien`?
