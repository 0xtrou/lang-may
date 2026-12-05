# Danh mục công trình và vật phẩm (System #3)

> **Status**: Approved (design-review 2026-12-05, còn câu hỏi mở cho chủ dự án; xem design/reviews/danh-muc-cong-trinh-review.md)
> **Author**: systems-designer (agent) — chờ chủ dự án duyệt
> **Last Updated**: 2026-12-05
> **Nguồn**: `design/concept/layout-plan.md`, `design/material/material-bible.md` §2–§3, `design/narrative/story-bible.md` §3

## Summary

Danh mục là bảng dữ liệu các công trình đặt lên ô đất: 4 nhóm, 8 công trình ở M1, mỗi công trình 3 cấp với giá, sản lượng tiền, exp và chu kỳ. Danh mục cũng định nghĩa vật phẩm trang trí (khung dữ liệu) cho điểm đặt cố định. Công thức tính sản xuất thuộc #9; mọi số ở đây là *(guessed — tuning)*.

> **Quick reference** — Layer: Foundation · Priority: MVP (M1) · Key deps: không có (được #9, #12, #14, #22 phụ thuộc)

## Overview

Ô đất là chung chung (`owner`); danh mục quyết định thứ gì mọc lên. Công trình mới ở bản cập nhật sau chỉ là dòng mới trong bảng, không cần ô mới. Mọi công trình đúng thời 1993–97 Bắc Bộ, vật nuôi là thú không áo, không nói (MB §2 Vật nuôi). Mỗi công trình có một con giáp phụ trách (NPC, #14) để câu chuyện "con giáp làm việc ở công trình" có chỗ đứng.

## Detailed Design

### Core Rules

1. **Nhóm (`category`):** `ruong`, `cay_coi`, `may_moc`, `chuong_trai`. Thêm nhóm mới cần duyệt vì đổi tập NPC phụ trách.
2. **Trường mỗi công trình:** `id` (snake_case, không đổi), `name_vi`, `name_en`, `category`, `unlock_cap`, và với `lv` ∈ {1,2,3}: `cost_tien[lv]`, `output_tien[lv]`, `output_exp[lv]`, `cycle_s[lv]`, `supervisor`; tuỳ chọn: `max_copies` (mặc định theo quy tắc 6), `stack_max` (mặc định tính từ F5 của `san-xuat-idle.md`).
3. **`cost_tien[1]`** là giá dựng lên ô `empty`; `cost_tien[2..3]` là giá nâng cấp lên cấp đó. Phí mở ô là của #10, không nằm ở đây.
4. **Chỉ số tăng theo cấp** (`output_*[lv]` không giảm; `cycle_s` không tăng theo cấp).
5. **`unlock_cap`:** công trình chỉ vào kho thẻ (#12) khi `cap` ≥ `unlock_cap`. `ruong_lua` là ngoại lệ: có sẵn ở F1.
6. **Một id có thể dựng trên nhiều ô, tối đa `max_copies` bản** (mặc định: `ruong` 4, nhóm khác 2 *(guessed — tuning)*) *(đối chiếu 2026-12-05: cho phép nhiều ô cùng loại công trình; luật layout là "một công trình chiếm đúng một ô", không phải "mỗi loại một ô"; brief muốn mở rộng ruộng. Chủ dự án xác nhận 2026-12-05, D-008)*. Mỗi thẻ build chọn tạo đúng một công trình.
7. **Người phụ trách (`supervisor`):** Sửu = `ruong`, Thân = `may_moc`, Hợi = `cay_coi`. `chuong_trai` = Tuất (có ở M1, `owner` D-009).
8. **Vật nuôi** hiện trong `chuong_trai` đi bốn chân hoặc là thú không áo, không nói; không dùng hình con giáp cư dân cho vật nuôi. Gà trong chuồng là vật nuôi, khác hẳn Dậu (cư dân hai chân, mặc áo).
9. **Vật phẩm trang trí (khung):** `item_id`, `name_vi`, `name_en`, `socket_group` ∈ {`hien`, `san`, `nha`, `loi`}, `unlock_cap`, `price_tien`. Cửa hàng #22 bán; lắp vào điểm đặt `sk_*` cùng nhóm (`lo-nha-va-o-dat.md`). Mỗi vật phải đi qua bảng MB §2 Đồ vật trước khi thêm. Ví dụ hợp thời *(chưa vào bảng M1)*: chum vại sành, ghế đẩu gỗ, đèn bão, phản gỗ, quạt nan, lịch bloc.

### States and Transitions

Danh mục là dữ liệu tĩnh, không có trạng thái chạy. Mỗi công trình trên một ô đi theo trạng thái của ô (`lo-nha-va-o-dat.md`): `built(1) → built(2) → built(3)`. Đối với một người chơi, mỗi công trình có ba trạng thái hiển thị trong thẻ: *chưa tới cấp* (không hiện) → *sẵn sàng* (vào kho thẻ) → *đã dựng* (vào kho nâng cấp tới cấp 3; còn ở kho build tới khi đạt `max_copies`).

### Interactions with Other Systems

- **#9 Sản xuất idle:** đọc `output_*` và `cycle_s`; công thức do #9 sở hữu.
- **#8 Tiền và exp:** F2 và F3 của `tien-va-exp.md` là dạng công thức sinh `output_*` và `cost_tien`; bảng Data ở đây là nguồn chính thức, có thể lệch F2 (ví dụ `ruong_mau` lv3 = 60, F2 cho 65).
- **#12 Thẻ:** kho thẻ build = công trình có `unlock_cap` ≤ `cap`, chưa dựng; kho nâng cấp = công trình đã dựng có `level` < 3. Mỗi thẻ: đúng một công trình.
- **#14 NPC:** theo `supervisor`. **#22 Cửa hàng:** theo khung vật phẩm. **#5 Bản địa hoá:** `name_vi/en` là khoá chuỗi.
- **#10 Cấp và mở ô:** nguồn của `cap`; danh mục chỉ cung cấp `unlock_cap`.

## Data

Mỗi ô là `cấp1 / cấp2 / cấp3`. Đơn vị: `tien`, `exp`, giây. *(guessed — tuning)*

| id | name_vi / name_en | nhóm | unlock_cap | cost_tien | output_tien | output_exp | cycle_s | NPC |
|---|---|---|---|---|---|---|---|---|
| `ruong_lua` | Ruộng lúa / Rice paddy | ruong | 1 (có sẵn F1) | 0 / 240 / 384 | 6 / 11 / 19 | 4 / 7 / 13 | 20 / 20 / 20 | Sửu |
| `ruong_mau` | Ruộng màu (ngô, khoai) / Field crops | ruong | 3 | 180 / 290 / 460 | 20 / 34 / 60 | 8 / 13 / 22 | 60 / 60 / 60 | Sửu |
| `gian_muop` | Giàn mướp / Loofah trellis | cay_coi | 2 | 140 / 220 / 360 | 12 / 20 / 34 | 5 / 8 / 14 | 45 / 45 / 45 | Hợi |
| `vuon_chuoi` | Vườn chuối / Banana grove | cay_coi | 4 | 240 / 380 / 610 | 40 / 66 / 110 | 14 / 22 / 36 | 90 / 90 / 90 | Hợi |
| `may_tuot_dap_chan` | Máy tuốt lúa đạp chân / Foot-pedal thresher | may_moc | 2 | 270 / 430 / 690 | 30 / 50 / 84 | 10 / 16 / 27 | 60 / 60 / 60 | Thân |
| `coi_xay_thoc` | Cối xay thóc / Rice mill | may_moc | 5 | 290 / 460 / 740 | 64 / 104 / 170 | 20 / 32 / 52 | 120 / 120 / 120 | Thân |
| `chuong_ga` | Chuồng gà / Chicken coop | chuong_trai | 4 | 260 / 420 / 670 | 36 / 60 / 100 | 12 / 19 / 32 | 75 / 75 / 75 | Tuất |
| `ao_ca` | Ao cá / Fish pond | chuong_trai | 6 | 330 / 530 / 840 | 110 / 180 / 290 | 30 / 48 / 78 | 180 / 180 / 180 | Tuất |

**Mục tiêu cân bằng (căn cứ cho các số trên):** thời gian hoàn vốn cấp 1 = `cost_tien[1] / (output_tien[1] × 60 / cycle_s[1])` phút, nhắm ~9 phút; cột `cost_tien` cân lại theo F3 của `tien-va-exp.md` (`g_cost` 1,6) ở balance-check 2026-12-05, `design/balance/balance-check-m1-economy-2026-12-05.md`; `cycle_s` giữ nguyên qua các cấp, nên nâng cấp tăng sản lượng chứ không tăng nhịp. #9 và economy-designer chỉnh lại khi có công thức. Trần `cap` tối đa do #10 quyết; `unlock_cap` 1–6 là giả định.

**Đối chiếu 2026-12-05 (design-review):** `may_tuot_dap_chan.unlock_cap` hạ 3 → 2. Lý do: `the-chon-1-trong-3.md` quy tắc 11 và kịch bản E0 (story bible: Thân dựng máy đầu tiên) đòi bộ thẻ đầu ở `cap` 2 có 3 nhóm khác nhau gồm `may_moc`; với 3, ở `cap` 2 chỉ có `ruong_lua` (bản thứ hai) và `gian_muop`, không có `may_moc`. Chạy lại `sim_m1_economy.py` với đúng một thay đổi này: cấp 7 ở phút 8,0 (trước 7,0; mục tiêu 9,9), cấp 10 ở 17,0 (không đổi), cấp 15 ở 53 (trước 56; mục tiêu 59), đủ 12 ô ở 31,5 (trước 33). Mọi cấp 2–15 nằm trong −25% so với mục tiêu F3 (trước đổi: cấp 5 lệch −26% và cấp 7 lệch −29%, ngoài AC 11 của `cap-va-mo-o.md`; sau đổi lệch lớn nhất −22%). Không đổi `g_e`, `g_cost`, `cost_tien`, `output_*`. Chủ dự án xác nhận hoặc hoàn lại (câu hỏi 1 trong báo cáo review).

**Chốt 2026-12-05 (D-028):** `may_tuot_dap_chan.unlock_cap` = 2 đã được chủ dự án duyệt (qua uỷ quyền). Các `unlock_cap` khác vẫn là giả định.

**Kiểm tra thời đại (MB §2, §3):**

| id | Ghi chú | Kết quả |
|---|---|---|
| `ruong_lua` | đồng bằng phẳng, hai vụ (chiêm, mùa) | Đạt, không bậc thang |
| `ruong_mau` | ngô, khoai là cây phổ biến ở đồng bằng | Đạt |
| `gian_muop` | giàn tre, mướp | Đạt (tre: MB §5) |
| `vuon_chuoi` | chuối vườn nhà Bắc Bộ | Đạt |
| `may_tuot_dap_chan` | MB §2 Nông nghiệp: công cụ `[unsourced]`; không dùng máy gặt đập liên hợp | Đạt, nguồn chưa có |
| `coi_xay_thoc` | cối xay quay tay hoặc cối gỗ; không động cơ hiện đại | Đạt, hình dáng cần art kiểm |
| `chuong_ga` | chuồng tre, mái rạ hoặc ngói; không lồng sắt công nghiệp | Đạt |
| `ao_ca` | ao trước nhà, bờ gạch hoặc đất (MB §2 sân, ao) | Đạt, không bể xi măng hiện đại |

Không công trình dùng mái tôn, LED, smartphone, xe máy đời sau; không có công trình đòi cờ hay khẩu hiệu.

## Edge Cases

- Đủ `cap` cho công trình nhưng không còn ô `empty`: không hiện thẻ build; thẻ nâng cấp vẫn ra.
- Kho thẻ build có ít hơn 3 công trình hợp lệ: thẻ hiện số có (1–2); không điền thẻ trùng hay thẻ rỗng. Không có thẻ nào: bỏ qua lượt (không lỗi).
- Chọn thẻ build: tạo đúng một công trình; nhấn đúp hay chạm lại không tạo bản thứ hai.
- Không đủ `tien` cho `cost_tien[lv]`: chỉ áp dụng cho đường trả `tien` trực tiếp (nâng cấp; dựng trực tiếp nếu được duyệt): nút xám, hiện còn thiếu bao nhiêu, không phạt. Thẻ BUILD/UPGRADE của #12 miễn `tien` nên không bị chặn bởi giá (cùng giả định ở `lo-nha-va-o-dat.md` Open Questions 5).
- Danh mục thiếu một id đã lưu (bản cập nhật bỏ dòng): giữ dữ liệu cũ, hiện công trình bằng mô hình thay thế, không xoá ô.
- Hai bản ghi cùng `id`: chỉ lấy bản ghi đầu; báo lỗi dữ liệu khi build.

## Dependencies

| Hệ thống | Hướng | Ghi chú |
|---|---|---|
| #2 Lô nhà (`lo-nha-va-o-dat.md`) | hai chiều | ô chứa `structure_id`; danh mục cấp id và cấp |
| #9 Sản xuất idle (`san-xuat-idle.md`) | #9 phụ thuộc | đọc `output_*`, `cycle_s`; sở hữu công thức |
| #8 Tiền và exp (`tien-va-exp.md`) | hai chiều | #8 giữ F2, F3 (dạng công thức giá và sản lượng); danh mục giữ số chính thức |
| #10 Cấp và mở ô (`cap-va-mo-o.md`) | hai chiều | `cap` ↔ `unlock_cap` |
| #12 Thẻ; #14 NPC; #22 Cửa hàng; #5 Bản địa hoá | họ phụ thuộc | xem trên |

## Acceptance Criteria

1. **Given** bảng Data, **when** nạp, **then** có ≥5 công trình, đủ cả 4 nhóm, mọi id duy nhất và snake_case.
2. **Given** mỗi công trình, **when** kiểm tra, **then** `output_tien`, `output_exp`, `cost_tien` không giảm theo cấp và `cycle_s` > 0.
3. **Given** `cap` = 2 và L1 là ô trống duy nhất, **when** mở bộ thẻ build, **then** mỗi thẻ là một công trình có `unlock_cap` ≤ 2 (`ruong_lua` bản thứ hai, `gian_muop`, `may_tuot_dap_chan`; không có `ruong_mau`, `vuon_chuoi`, `coi_xay_thoc`, `chuong_ga`, `ao_ca`).
4. **Given** người chơi chọn một thẻ build, **when** xác nhận, **then** đúng một công trình được dựng.
5. **Given** `chuong_ga` đã dựng, **when** vào game, **then** chuồng sản xuất và Tuất làm việc ở đó.
6. **Given** vật phẩm `socket_group=san`, **when** lắp vào `sk_hien_1`, **then** từ chối.
7. **Given** mọi mô hình công trình, **when** art review, **then** không có đồ trong danh sách negatives của MB §3.

## Open Questions

1. ~~8 công trình cho 12 ô~~: giải bằng `max_copies` (quy tắc 6). Thêm trường tuỳ chọn `stack_max` (sức chứa) theo `san-xuat-idle.md`. Số liệu các công trình khác `ruong_lua` chưa khớp công thức F2 của `tien-va-exp.md`: chạy `/balance-check`.
2. ~~Chuồng trại không có NPC ở M1~~: đã giải, Tuất phụ trách `chuong_trai` (D-009).
3. Gà là chim, "vật nuôi bốn chân" trong MB §2 có áp dụng cho gà? Đề xuất: gà là vật nuôi không áo, không nói (art-director xác nhận dáng).
4. Ao cá xếp `chuong_trai` hay nhóm riêng "ao"?
5. Cối xay thóc: quay tay hay có trâu kéo (trâu là vật nuôi)? Cần art kiểm.
6. Số cấp tối đa của `cap` và thang `unlock_cap` do #10 chốt.
