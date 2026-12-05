# Thu nhập khi vắng mặt

> **Status**: Approved (re-review 2026-12-05 sau D-013 `eff_off` 0,04; xem design/reviews/thu-nhap-vang-mat-review.md)
> **Author**: economy-designer (agent) — chờ chủ dự án duyệt
> **Last Updated**: 2026-12-05
> **Implements**: brief core loop ("kể cả khi vắng mặt"; build order 3 "màn trong lúc bạn đi vắng")

## Summary

- Khi người chơi quay lại sau một lúc, vườn đã làm ra thêm: kho các công trình đầy theo tốc độ thường, và phần vượt kho được cộng thêm một gói `tien` ở tốc độ thấp, tối đa 8 giờ.
- Một màn "trong lúc bạn đi vắng" (#31) tóm tắt và gom hết bằng một chạm. Hàm tính độc lập đồng hồ máy để M2 chuyển lên server.

> **Quick reference** — Layer: `Feature` · Priority: `MVP (M1)` · Key deps: `Sản xuất idle, Đồng hồ, Tiền và exp`

## Overview

- Thu nhập vắng mặt = (a) kho công trình (luật của #9, tốc độ 100%, tối đa `store_s`) + (b) gói bù `offline_pack` (tốc độ `eff_off`, thời gian tối đa `T_cap`).
- Gói bù chỉ có `tien`; `exp` chỉ đến từ kho (exp là "tay nghề", phải tự tay làm). *(guessed — tuning)*
- Cozy: không phạt vắng lâu, không hối thúc; vắng quá trần chỉ là "kho đã đầy", giọng ấm.
- M1: đồng hồ máy cục bộ. M2: server tính, client chỉ xin nhận.

## Detailed Design

### Core Rules

1. Ghi `last_seen_ts` (UTC) khi app vào nền/thoát, và mỗi 30 s lúc đang mở *(guessed — tuning)* để phòng tắt đột ngột.
2. Khi app mở/trở lại: `away_s = clamp(now - last_seen_ts, 0, T_cap)`. Nếu `now - last_seen_ts < away_min_s` thì không tạo gói, không hiện màn.
3. Với mỗi công trình: chốt kho bằng `Settle` của #9 (F6); tính gói bù theo F8. Cộng tổng thành `offline_pack_tien` lưu bền vào save trước khi hiện màn (không mất nếu app bị tắt giữa chừng).
4. Màn #31 hiện một lần mỗi lần mở. Bấm "Nhận" (hoặc chạm ngoài vùng màn): `Credit(gói + toàn bộ kho)`, thóc bay vào HUD, rồi xoá gói. Không có nút bỏ qua làm mất thưởng.
5. Gói bù không có nhân đôi bằng quảng cáo ở M1 (M5 mới bàn, cần creative-director duyệt).
6. Công trình dựng/nâng trong lúc vắng: không có (chỉ làm khi mở app), nên dùng thông số lúc rời đi, không cần xử lý thay đổi giữa chừng.
7. Chỉ tính công trình có trong save lúc rời đi; ô trống không đóng góp.
8. **Yêu cầu màn #31 (UX chi tiết ở ux-designer):**
   - Ngang, phủ mờ sa bàn, một thẻ giấy nâu-ngà vẽ tay giữa màn; chữ Be Vietnam Pro (ADR-0005), không emoji.
   - Dòng đầu: thời gian vắng ("Bạn đi vắng 7 giờ 30 phút") qua chuỗi bản địa hoá có số nhiều (#5).
   - Danh sách tối đa 4 dòng công trình (icon vẽ + `tien` thu được), phần còn lại gộp "và vài nơi khác"; một dòng tổng `tien`, một dòng `exp`.
   - Nếu `away >= T_cap`: câu ấm, ví dụ "Vườn đã gom đủ cho một đêm dài", không dùng lời trách, không đếm phần mất.
   - Một nút lớn "Nhận" (≥ 48 dp); Sửu (trâu) có thể ló ra như hoạt cảnh (#14), không chặn.
   - Hiện trong ≤ 1 s sau khi vào game; không hiện lúc onboarding phút đầu (không có gì để nhận).

### States and Transitions

| Trạng thái | Điều kiện | Chuyển |
|---|---|---|
| `Khong_co` | không có gói | mở app sau ≥ `away_min_s` thì `Cho_nhan` |
| `Cho_nhan` | gói đã lưu bền, màn #31 hiện | bấm Nhận thì `Khong_co`; app tắt giữa chừng thì giữ `Cho_nhan` |

### Interactions with Other Systems

- **#9:** hàm `Settle(structure, now)` và `rate_tien`, `store_s`; **#8:** `Credit` một lần; **#4:** `now` UTC.
- **#31:** nhận dữ liệu (`away_s`, danh sách dòng, tổng) và trả sự kiện "Nhận". **#29 HUD:** đích của thóc bay.
- **#1 / ADR-0004:** M1 lưu `last_seen_ts` và `offline_pack` cục bộ; M2 server giữ cả hai.
- **#33:** ghi sự kiện `away_claimed` (away_s, tien, exp) để đo độ lệch giữa thiết kế và thực tế.

## Formulas

**F8 — Gói bù theo công trình i:** `extra_i = floor(eff_off * rate_tien_i * max(0, away_s - store_s_i))`; `offline_pack_tien = Σ extra_i`.

| Biến | Ý nghĩa | Khoảng | Mặc định |
|---|---|---|---|
| `T_cap` | trần giây vắng được tính | 3600–86400 | 28.800 (8 giờ) *(guessed — tuning)* |
| `away_min_s` | vắng tối thiểu để có màn | 30–600 | 60 *(guessed — tuning)* |
| `eff_off` | tỉ lệ tốc độ sau khi kho đầy | 0–0,5 | 0,04 *(chủ dự án D-013: vắng mặt ≈ 50% thu nhập ngày đầu)* |
| `rate_tien_i` | tien/s của công trình (F7 #9) | ≥ 0 | ruộng lv1: 0,30 |
| `store_s_i` | giây kho thực tế của công trình i = `stack_max_i × cycle_s_i` (F5 #9; do làm tròn lên và sàn 3 chu kỳ nên khác `store_s` = 600: `ao_ca` 720, `vuon_chuoi` 630, `gian_muop` 630, ruộng lúa 600) | 120–3600 | 600 cho ruộng lúa *(guessed — tuning)* |
| `away_s` | `clamp(now - last_seen_ts, 0, T_cap)` | 0–`T_cap` | — |

**Tổng thu vắng mặt** = kho (`pend_*` sau `Settle`, ≤ `store_s` sản xuất, tốc độ 100%) + `offline_pack_tien`.

Mẫu (chỉ F1 ruộng lv1, kho rỗng lúc đi):
- Vắng 10 phút (600 s): kho vừa đầy = 180 tien + 120 exp; gói = 0.
- Vắng 2 giờ (7.200 s): kho 180 tien + 120 exp; gói = floor(0,04 × 0,30 × 6.600) = 79 → **259 tien, 120 exp**.
- Vắng 8 giờ (28.800 s): kho 180 + 120 exp; gói = floor(0,04 × 0,30 × 28.200) = 338 → **518 tien, 120 exp**.
- Vắng 20 giờ: `away_s` bị trần 8 giờ → như 8 giờ (518 tien).

Tỉ trọng ước tính (ruộng lv1, người chơi 3 lần ghé/ngày + 1 đêm): ghé chủ động ≈ 3 × 180 = 540; qua đêm ≈ 518 → vắng mặt ≈ 49% thu nhập ngày đầu (518 / 1.058) *(guessed — tuning; `eff_off` 0,10 cũ cho 65%, vượt mục tiêu)*. Mục tiêu 40–60%; nếu ra ngoài khoảng này thì chỉnh `eff_off`.

## Edge Cases

- Giờ máy lùi (`now < last_seen_ts`): `away_s=0`, không gói, ghi `clock_back` vào analytics; `last_seen_ts = now`.
- Giờ máy nhảy tiến (cố ý): M1 chấp nhận, mỗi lần nhận tối đa một gói trần 8 giờ; thiệt hại chỉ nằm ở single-player. Không khoá, không chê người chơi.
- Đổi múi giờ/DST: dùng UTC nên không ảnh hưởng.
- App tắt đột ngột mà không ghi `last_seen_ts` lúc thoát: dùng lần ghi định kỳ (≤ 30 s sai số), người chơi chỉ thiệt thòi tối đa 30 s.
- Mở app khi đang ở màn `Cho_nhan` (tắt giữa chừng): hiện lại đúng gói đã lưu, không tính gói mới chồng; `last_seen_ts` cập nhật sau khi nhận.
- Save mới, chưa có `last_seen_ts`: không có màn.
- Gói bằng 0 và kho rỗng: không hiện màn. Vắng ≥ `away_min_s` mà tổng vẫn 0 chỉ xảy ra khi không công trình nào hoàn thành được một chu kỳ trong `away_s` (ruộng lúa chu kỳ 20 s nên bình thường không xảy ra; ví dụ thật: danh sách công trình lỗi dữ liệu); khi đó không hiện màn.
- Cập nhật game đổi thông số trong lúc vắng: tính theo thông số hiện tại lúc nhận.
- `exp` từ kho đủ để lên cấp: `Credit` chạy bình thường, `LevelUp` hiện sau khi thóc bay xong, không chồng lên màn #31.
- Danh sách công trình rỗng (chỉ có ruộng F1 bị lỗi dữ liệu): tổng 0, không màn.

## Dependencies

- Phụ thuộc: #9 Sản xuất idle, #4 Đồng hồ, #8 Tiền và exp.
- Được dùng bởi: #31 Màn vắng mặt, #33 Analytics, #1 (lưu `last_seen_ts`, `offline_pack`).
- Liên quan: #10 Cấp và mở ô (exp từ kho có thể làm lên cấp; `LevelUp` hiện sau màn #31, xem Edge Cases).
- M2: ADR-0004 phần server cần nhận F8 như hàm thuần, cùng đầu vào (`last_seen`, `now`, snapshot công trình).

## Acceptance Criteria

- **Given** F1 lv1 kho rỗng lúc rời, **when** quay lại sau 2 giờ, **then** màn #31 hiện 259 tien và 120 exp; bấm Nhận thì ví tăng đúng số đó.
- **Given** vắng 20 giờ, **then** `away_s` = 28.800 và tổng = 518 tien (ruộng lv1 một mình).
- **Given** vắng 30 s, **then** không có màn và ví không đổi.
- **Given** `now < last_seen_ts`, **then** không có gói, không crash, có sự kiện `clock_back`.
- **Given** màn #31 đang hiện, **when** tắt app rồi mở lại, **then** màn hiện lại đúng gói, nhận chỉ một lần (ví không cộng đôi).
- **Given** bấm Nhận hai lần nhanh, **then** ví chỉ cộng một lần.
- **Given** vắng ≥ 8 giờ, **then** câu hiển thị trung tính, không có từ trách móc hay số "đã mất".
- **Given** cùng đầu vào, **when** gọi hàm tính hai lần (và trên hai máy), **then** kết quả giống hệt (hàm thuần, kiểm bằng unit test).
- **Given** ngôn ngữ EN và VI, **then** màn hiển thị đầy đủ không cắt chữ trong màn hình ngang 16:9 và 20:9.

## Open Questions

- Mẫu trên (đã tính lại với `eff_off` 0,04, D-013) tính `away_s - store_s_i` như thể kho rỗng lúc rời. Nếu người chơi rời khi kho đang đầy dở, kho chỉ cần ít thời gian hơn để đầy nên gói bù bị tính thấp hơn lẽ công bằng (đúng hơn: trừ thời gian còn thiếu để đầy kho). Đổi cách tính là đổi cân bằng, chờ economy-designer và chủ dự án.
- Mục tiêu tỉ trọng vắng mặt 40–60% (Formulas) nhưng mẫu đang cho ~65% với `eff_off` 0,10; chính doc ghi "nếu cao hơn thì hạ `eff_off`" mà chưa hạ. ~~Giữ hay hạ?~~ Chủ dự án chọn ~50% → `eff_off` 0,04 (D-013). Balance-check ghi NOT ASSESSED.
- Chống chỉnh giờ trong M1: chấp nhận (đề xuất), hay thêm giới hạn "một gói mỗi 15 phút thực"? Quyết trước khi ADR-0004 khoá M2 (server giờ là nguồn duy nhất).
- `T_cap` 8 giờ, `eff_off` 0,04: có hợp với thói quen người chơi cozy (ngủ, đi làm)? Đo bằng `away_claimed`.
- Gói bù không có `exp`: có làm người chơi mới thấy "về mà không lên cấp" thiếu thưởng không? Phương án: `eff_off_exp` nhỏ (0,03).
- Nhân đôi bằng quảng cáo thưởng ở M5: chờ creative-director.
- Màn có nên cho phép Sửu "đọc" tóm tắt bằng thoại (#25)? Thuộc writer.
