# Tiền và exp

> **Status**: In Design
> **Author**: economy-designer (agent) — chờ chủ dự án duyệt
> **Last Updated**: 2026-12-05
> **Implements**: brief core loop ("Quay lại, thu hoạch, tiêu tiền" và "Lên cấp thì chọn 1 trong 3 thẻ")

## Summary

- Hai đơn vị tiền tệ của M1: `tien` (Tiền, Coins) để tiêu, `exp` (Kinh nghiệm, XP) chỉ để lên cấp. Cả hai chỉ vào ví khi người chơi chạm thu hoạch.
- Doc này giữ sổ cái (ledger), đường cong exp mặc định, dạng công thức giá/sản lượng mà danh mục điền số, và bảng nguồn–hố (faucet/sink).

> **Quick reference** — Layer: `Core` · Priority: `MVP (M1)` · Key deps: `Tài khoản/lưu trữ (M1 cục bộ), Danh mục công trình, Sản xuất idle`

## Overview

- `tien`: tiền giấy vẽ tay màu gợi tờ cotton 199x; không tái hiện tờ thật, không in mệnh giá thật, không polymer/xu (material-bible `owner`).
- `exp`: đo "tay nghề" của vườn nhà; lên cấp mở ô và hiện 3 thẻ (#10, #12).
- Thóc chỉ là hiệu ứng trong M1: thóc bay rồi hoá số `tien`/`exp`; không có kho thóc.
- Không thất bại: ví không bao giờ âm, không có phạt, không có tiền cao cấp (premium) ở M1 (M5).

## Detailed Design

### Core Rules

1. Ví lưu `tien` (số nguyên ≥ 0) và `exp_total` (số nguyên ≥ 0, chỉ tăng). Cấp hiện tại suy ra từ `exp_total` bằng bảng `cum_exp(L)` để không lệch.
2. **Nguồn vào duy nhất:** (a) chạm thu hoạch một công trình (#9); (b) nhận gói vắng mặt (#13). Chu kỳ xong mà chưa chạm thì chưa vào ví.
3. **Hố tiêu `tien` (M1):** dựng công trình (`cost_tien[1]`), nâng cấp (`cost_tien[2..3]`), mở ô (giá do #10 giữ; mặc định đề xuất ở Formulas). `exp` không có hố tiêu; chỉ là ngưỡng.
4. Chi tiêu nguyên tử: đủ `tien` thì trừ và áp dụng cùng một lần ghi; không đủ thì nút xám, hiện còn thiếu bao nhiêu, không chặn, không phạt.
5. Lên cấp: khi `exp_total >= cum_exp(L+1)` thì cấp tăng; một lần nhận có thể lên nhiều cấp, phát một sự kiện `LevelUp(L_cu, L_moi)` cho #10 và #12 (mỗi cấp mới = một lượt thẻ, #12 quyết).
6. Cấp tối đa `L_max` do `cap-va-mo-o.md` giữ. Ở `L_max`, `exp_total` vẫn tăng nhưng không đổi cấp (thanh đầy, hiện "Đủ cấp").
7. Hiển thị: dấu chấm ngăn nghìn ở VI, dấu phẩy ở EN (qua #5); từ 1.000.000 trở lên rút gọn "1,2 Tr"/"1.2M"; không emoji, biểu tượng vẽ tay. Tiền thiếu/đủ không đổi màu cảnh báo đỏ gắt, dùng nâu đất dịu.
8. Mọi lần đổi ví ghi một dòng sổ (nguồn, lượng, thời điểm) để analytics tối thiểu (#33) và để chuyển lên server ở M2.

### States and Transitions

| Trạng thái | Điều kiện | Chuyển |
|---|---|---|
| `Binh_thuong` | cấp < `L_max` | nhận exp đủ ngưỡng thì giữ trạng thái, phát `LevelUp`; đạt `L_max` thì sang `Du_cap` |
| `Du_cap` | cấp = `L_max` | `exp_total` tăng tiếp; nếu `cap-va-mo-o` nâng `L_max` ở bản sau thì về `Binh_thuong` |

### Interactions with Other Systems

- **#9 Sản xuất idle:** gọi `Credit(tien, exp, nguon)` khi chạm thu hoạch; đọc `output_*`, `cycle_s`.
- **#13 Thu nhập vắng mặt:** gọi `Credit` một lần khi người chơi bấm "Nhận".
- **#10 Cấp và mở ô:** gọi `TrySpend(tien)`; nhận `LevelUp`; giữ `L_max` và giá mở ô.
- **#3 Danh mục:** điền `output_tien[lv]`, `output_exp[lv]`, `cost_tien[lv]` theo dạng ở Formulas; có thể ghi đè từng công trình.
- **#12 Thẻ:** nhận `LevelUp`. **#22 Cửa hàng (M2):** thêm hố tiêu `tien`. **#1:** M1 lưu cục bộ, M2 server giữ ví (ví thuộc server, client chỉ hiển thị).

## Formulas

**F1 — Exp lên cấp:** `exp_to_next(L) = round(E0 * g_exp^(L-1))`; `cum_exp(L) = Σ_{k<L} exp_to_next(k)` (`cum_exp(1)=0`).

| Biến | Ý nghĩa | Khoảng | Mặc định |
|---|---|---|---|
| `E0` | exp cần để từ cấp 1 lên 2 | 6–30 | 12 *(guessed — tuning)* |
| `g_exp` | hệ số tăng mỗi cấp | 1.3–1.7 | 1.55 *(chủ sở hữu: `cap-va-mo-o.md` F1; balance-check 2026-12-05)* |
| `L` | cấp hiện tại | 1–`L_max` | — |

Giá trị và `L_max` = 15 lấy theo `cap-va-mo-o.md` F1 (nguồn duy nhất): 12 · 19 · 29 · 45 · 69 …; tổng tới cấp 15 = 10.060 exp. Phút đầu: F1 cho 4 exp mỗi lần gặt, 3 lần gặt = 12 exp = lên cấp 2 (~60 s).

**F2 — Sản lượng theo cấp công trình:** `output_tien[lv] = round(output_tien[1] * g_out^(lv-1))`, `output_exp[lv]` tương tự; `cycle_s[lv] = cycle_s[1]` (mặc định không đổi).

| Biến | Ý nghĩa | Khoảng | Mặc định |
|---|---|---|---|
| `g_out` | hệ số sản lượng mỗi cấp | 1.4–2.2 | 1.8 *(guessed — tuning)* |
| `output_tien[1]`, `output_exp[1]` | sản lượng một chu kỳ cấp 1 | ≥ 1 | ruộng lúa: 6 tien, 4 exp *(guessed — tuning)* |
| `cycle_s[1]` | giây một chu kỳ | 10–600 | ruộng lúa: 20 *(guessed — tuning)* |

Mẫu ruộng lúa (F1): lv1 6 tien/4 exp (0,30 tien/s) · lv2 11/7 (0,55/s) · lv3 19/13 (0,97/s).

**F3 — Giá dựng và nâng cấp:** `cost_tien[lv] = round(cost_tien[1] * g_cost^(lv-1))`; `cost_tien[1] = round(rate_ref * payback_min[1] * 60)` với `rate_ref = output_tien[1]/cycle_s[1]`.

| Biến | Ý nghĩa | Khoảng | Mặc định |
|---|---|---|---|
| `g_cost` | hệ số giá mỗi cấp | 1.4–2.0 | 1.6 *(balance-check 2026-12-05: 2.0 làm hoàn vốn nâng cấp 42–107 phút)* |
| `payback_min[1]` | phút thu nhập liên tục để hoàn vốn lúc dựng | 6–15 | 9 *(balance-check 2026-12-05)* |

Hoàn vốn nâng cấp: `payback_min[lv] = cost_tien[lv] / (60 * (rate[lv] - rate[lv-1]))`. Ruộng lúa (dựng sẵn ở F1): lv2 240 → 16 phút; lv3 384 → 16 phút. Các công trình khác: lv2, lv3 khoảng 18–23 phút. Mục tiêu 10–25 phút *(guessed — tuning)*.

**F4 — ~~Giá mở ô đề xuất~~ (thay bằng `cap-va-mo-o.md` F2: `60 × 1,45^(k-2)`, tổng 5345 tien; đề xuất cũ giữ để tham khảo):** `unlock_cost(n) = round(U0 * g_unl^(n-1))`, `U0 = 150`, `g_unl = 1.6` *(guessed — tuning)*. Giá: 150 · 240 · 384 · 614 · 983 · 1.573 · 2.517 · 4.027 · 6.444 · 10.308 · 16.493; tổng 43.733 tien.

**Cân đối nguồn–hố (ước tính, không phải mô phỏng):**
- Hố hữu hạn M1: mở ô 43.733 + dựng/nâng 11 công trình (~7 × `cost_tien[1]` ≈ 1.260 mỗi cái ≈ 13.900) + nâng ruộng F1 1.080 ≈ **59.000 tien** *(guessed — tuning)*.
- Nguồn: ruộng lv1 0,30 tien/s; cả 12 ô ở lv2 trung bình ≈ 6,6 tien/s lúc tay-liên-tục, thực tế thấp hơn nhiều do kho đầy sau 10 phút và gói vắng mặt (xem #9, #13).
- Đích: lên đủ cấp (15.518 exp) và hết hố tiền cùng thời điểm ±30% *(guessed — tuning)*; kiểm bằng mô phỏng bảng tính trước khi khoá.
- **Hố sau khi mua hết: chưa có.** Hết 59.000 tien thì `tien` tích luỹ vô hạn. Chưa cân bằng cho giai đoạn cuối; chờ #22 (M2), #27 (mua lô).

## Edge Cases

- Nhận exp vượt nhiều ngưỡng: lên tất cả cấp liên tiếp, phát một `LevelUp(L_cu, L_moi)`; #12 xếp hàng các lượt thẻ.
- `tien` đạt trần hiển thị 999.999.999 *(guessed — tuning)*: phần vượt bị bỏ, hiện "Kho đầy" trung tính; không xảy ra trong M1 theo ước tính.
- Chi tiêu khi `tien` thiếu: không trừ, không lỗi, nút xám; hai lần chạm liên tiếp chỉ trừ một lần (khoá nguyên tử).
- Ghi lưu hỏng giữa chừng: giao dịch chi tiêu chỉ có hiệu lực khi ghi xong; mất điện/tắt máy không để lại trạng thái nửa trừ nửa chưa dựng.
- `exp_total` ghi tay thấp hơn cấp đã lưu: cấp luôn tính lại từ `exp_total`; không bao giờ giảm cấp đã mở ô (ô đã mở giữ nguyên).
- Đổi `E0`/`g_exp` ở bản cập nhật: cấp tính lại chỉ được tăng, nếu sẽ giảm thì giữ cấp cũ.

## Dependencies

- Phụ thuộc: #1 Tài khoản/lưu trữ, #3 Danh mục (dữ liệu giá, sản lượng), #9 Sản xuất idle (nguồn vào).
- Được dùng bởi: #9, #10, #12, #13, #22, #27, #29 HUD, #31, #33.
- Cần `cap-va-mo-o.md` ghi `L_max`, giá mở ô, và chấp nhận "cấp suy ra từ `exp_total`".

## Acceptance Criteria

- **Given** ví mới, **when** vào game, **then** `tien`=0 *(guessed — tuning)*, `exp_total`=0, cấp 1, F1 có ruộng lv1.
- **Given** F1 chín, **when** chạm thu hoạch, **then** ví tăng đúng `output_tien[1]`=6 và `output_exp[1]`=4, thóc bay xong trước khi số trên HUD đổi.
- **Given** `exp_total`=8, **when** nhận 4 exp, **then** cấp thành 2 và phát đúng một `LevelUp(1,2)`.
- **Given** nhận 100 exp ở cấp 1, **then** cấp = 4 (`cum_exp(4)`=78 ≤ 100 < 160) và `LevelUp(1,4)` phát một lần.
- **Given** `tien`=100, **when** mua thứ giá 150, **then** ví vẫn 100, không lỗi, UI báo thiếu 50.
- **Given** `tien`=150, **when** chạm "mở ô" hai lần nhanh, **then** chỉ trừ 150 một lần.
- **Given** cấp = `L_max`, **when** nhận exp, **then** `exp_total` tăng, cấp không đổi, không phát `LevelUp`.
- **Given** tắt app lúc đang chi tiêu, **when** mở lại, **then** ví và công trình khớp nhau (cả hai áp dụng hoặc cả hai không).
- **Then** icon `tien` không chứa mệnh giá thật hay chữ "đồng" kèm số mẫu 1994; không có emoji (kiểm tay theo material-bible).

## Open Questions

- `E0`, `g_exp`, `g_cost`, `g_out`, giá mở ô đều là số giả định; cần bảng tính mô phỏng trước M1 playtest (owner: economy-designer).
- Hố tiêu sau khi mua hết 12 ô: chờ chủ dự án quyết hướng (cửa hàng trang trí M2, mua lô M5, hay tiêu cho hàng xóm).
- Mỗi lượt lên cấp có luôn cho 1 thẻ miễn phí tien không, hay thẻ vẫn tốn `tien`? (thuộc #12; ảnh hưởng nặng đến tổng hố).
