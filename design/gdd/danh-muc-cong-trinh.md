# Danh mục công trình và vật phẩm (System #3)

> **Status**: In Design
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
2. **Trường mỗi công trình:** `id` (snake_case, không đổi), `name_vi`, `name_en`, `category`, `unlock_cap`, và với `lv` ∈ {1,2,3}: `cost_tien[lv]`, `output_tien[lv]`, `output_exp[lv]`, `cycle_s[lv]`, `supervisor`.
3. **`cost_tien[1]`** là giá dựng lên ô `empty`; `cost_tien[2..3]` là giá nâng cấp lên cấp đó. Phí mở ô là của #10, không nằm ở đây.
4. **Chỉ số tăng theo cấp** (`output_*[lv]` không giảm; `cycle_s` không tăng theo cấp).
5. **`unlock_cap`:** công trình chỉ vào kho thẻ (#12) khi `cap` ≥ `unlock_cap`. `ruong_lua` là ngoại lệ: có sẵn ở F1.
6. **Một id có thể dựng trên nhiều ô, tối đa `max_copies` bản** (mặc định: `ruong` 4, nhóm khác 2 *(guessed — tuning)*) *(đối chiếu 2026-12-05: cho phép nhiều ô cùng loại công trình; luật layout là "một công trình chiếm đúng một ô", không phải "mỗi loại một ô"; brief muốn mở rộng ruộng. Chờ chủ dự án xác nhận)*. Mỗi thẻ build chọn tạo đúng một công trình.
7. **Người phụ trách (`supervisor`):** Sửu = `ruong`, Thân = `may_moc`, Hợi = `cay_coi`. `chuong_trai` thuộc Tuất *(guessed, story-bible §3)* nhưng Tuất không có ở M1: công trình `chuong_trai` dựng được, chạy bình thường, **không có con giáp đứng** cho tới khi Tuất vào game.
8. **Vật nuôi** hiện trong `chuong_trai` đi bốn chân hoặc là thú không áo, không nói; không dùng hình con giáp cư dân cho vật nuôi. Gà trong chuồng là vật nuôi, khác hẳn Dậu (cư dân hai chân, mặc áo).
9. **Vật phẩm trang trí (khung):** `item_id`, `name_vi`, `name_en`, `socket_group` ∈ {`hien`, `san`, `nha`, `loi`}, `unlock_cap`, `price_tien`. Cửa hàng #22 bán; lắp vào điểm đặt `sk_*` cùng nhóm (`lo-nha-va-o-dat.md`). Mỗi vật phải đi qua bảng MB §2 Đồ vật trước khi thêm. Ví dụ hợp thời *(chưa vào bảng M1)*: chum vại sành, ghế đẩu gỗ, đèn bão, phản gỗ, quạt nan, lịch bloc.

### States and Transitions

Danh mục là dữ liệu tĩnh, không có trạng thái chạy. Mỗi công trình trên một ô đi theo trạng thái của ô (`lo-nha-va-o-dat.md`): `built(1) → built(2) → built(3)`. Đối với một người chơi, mỗi công trình có ba trạng thái hiển thị trong thẻ: *chưa tới cấp* (không hiện) → *sẵn sàng* (vào kho thẻ) → *đã dựng* (vào kho nâng cấp tới cấp 3; còn ở kho build tới khi đạt `max_copies`).

### Interactions with Other Systems

- **#9 Sản xuất idle:** đọc `output_*` và `cycle_s`; công thức do #9 sở hữu.
- **#12 Thẻ:** kho thẻ build = công trình có `unlock_cap` ≤ `cap`, chưa dựng; kho nâng cấp = công trình đã dựng có `level` < 3. Mỗi thẻ: đúng một công trình.
- **#14 NPC:** theo `supervisor`. **#22 Cửa hàng:** theo khung vật phẩm. **#5 Bản địa hoá:** `name_vi/en` là khoá chuỗi.
- **#10 Cấp và mở ô:** nguồn của `cap`; danh mục chỉ cung cấp `unlock_cap`.

## Data

Mỗi ô là `cấp1 / cấp2 / cấp3`. Đơn vị: `tien`, `exp`, giây. *(guessed — tuning)*

| id | name_vi / name_en | nhóm | unlock_cap | cost_tien | output_tien | output_exp | cycle_s | NPC |
|---|---|---|---|---|---|---|---|---|
| `ruong_lua` | Ruộng lúa / Rice paddy | ruong | 1 (có sẵn F1) | 0 / 120 / 500 | 6 / 11 / 19 | 4 / 7 / 13 | 20 / 20 / 20 | Sửu |
| `ruong_mau` | Ruộng màu (ngô, khoai) / Field crops | ruong | 3 | 300 / 700 / 1600 | 20 / 34 / 60 | 8 / 13 / 22 | 60 / 60 / 60 | Sửu |
| `gian_muop` | Giàn mướp / Loofah trellis | cay_coi | 2 | 200 / 450 / 1000 | 12 / 20 / 34 | 5 / 8 / 14 | 45 / 45 / 45 | Hợi |
| `vuon_chuoi` | Vườn chuối / Banana grove | cay_coi | 4 | 600 / 1300 / 2800 | 40 / 66 / 110 | 14 / 22 / 36 | 90 / 90 / 90 | Hợi |
| `may_tuot_dap_chan` | Máy tuốt lúa đạp chân / Foot-pedal thresher | may_moc | 3 | 400 / 900 / 2000 | 30 / 50 / 84 | 10 / 16 / 27 | 60 / 60 / 60 | Thân |
| `coi_xay_thoc` | Cối xay thóc / Rice mill | may_moc | 5 | 900 / 1900 / 4000 | 64 / 104 / 170 | 20 / 32 / 52 | 120 / 120 / 120 | Thân |
| `chuong_ga` | Chuồng gà / Chicken coop | chuong_trai | 4 | 500 / 1100 / 2400 | 36 / 60 / 100 | 12 / 19 / 32 | 75 / 75 / 75 | Tuất (chưa có M1) |
| `ao_ca` | Ao cá / Fish pond | chuong_trai | 6 | 1200 / 2500 / 5200 | 110 / 180 / 290 | 30 / 48 / 78 | 180 / 180 / 180 | Tuất (chưa có M1) |

**Mục tiêu cân bằng (căn cứ cho các số trên):** thời gian hoàn vốn cấp 1 = `cost_tien[1] / (output_tien[1] × 60 / cycle_s[1])` phút, nhắm 8–20 phút *(guessed)*; `cycle_s` giữ nguyên qua các cấp, nên nâng cấp tăng sản lượng chứ không tăng nhịp. #9 và economy-designer chỉnh lại khi có công thức. Trần `cap` tối đa do #10 quyết; `unlock_cap` 1–6 là giả định.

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
- Không đủ `tien` cho `cost_tien[lv]`: thẻ vẫn chọn được nhưng nút xác nhận bị khoá và giữ lượt chọn tới khi đủ tiền *(guessed, #12 quyết cuối)*.
- Công trình `chuong_trai` khi Tuất chưa có: sản xuất bình thường, vị trí NPC để trống; khi Tuất vào bản sau thì NPC xuất hiện, không đổi dữ liệu.
- Danh mục thiếu một id đã lưu (bản cập nhật bỏ dòng): giữ dữ liệu cũ, hiện công trình bằng mô hình thay thế, không xoá ô.
- Hai bản ghi cùng `id`: chỉ lấy bản ghi đầu; báo lỗi dữ liệu khi build.

## Dependencies

| Hệ thống | Hướng | Ghi chú |
|---|---|---|
| #2 Lô nhà (`lo-nha-va-o-dat.md`) | hai chiều | ô chứa `structure_id`; danh mục cấp id và cấp |
| #9 Sản xuất idle (`san-xuat-idle.md`) | #9 phụ thuộc | đọc `output_*`, `cycle_s`; sở hữu công thức |
| #10 Cấp và mở ô (`cap-va-mo-o.md`) | hai chiều | `cap` ↔ `unlock_cap` |
| #12 Thẻ; #14 NPC; #22 Cửa hàng; #5 Bản địa hoá | họ phụ thuộc | xem trên |

## Acceptance Criteria

1. **Given** bảng Data, **when** nạp, **then** có ≥5 công trình, đủ cả 4 nhóm, mọi id duy nhất và snake_case.
2. **Given** mỗi công trình, **when** kiểm tra, **then** `output_tien`, `output_exp`, `cost_tien` không giảm theo cấp và `cycle_s` > 0.
3. **Given** `cap` = 1, **when** mở thẻ build, **then** chỉ công trình có `unlock_cap` ≤ 1 xuất hiện (và `ruong_lua` không xuất hiện vì đã dựng ở F1).
4. **Given** người chơi chọn một thẻ build, **when** xác nhận, **then** đúng một công trình được dựng.
5. **Given** `chuong_ga` đã dựng và M1 không có Tuất, **when** vào game, **then** chuồng sản xuất và không có con giáp nào được sinh.
6. **Given** vật phẩm `socket_group=san`, **when** lắp vào `sk_hien_1`, **then** từ chối.
7. **Given** mọi mô hình công trình, **when** art review, **then** không có đồ trong danh sách negatives của MB §3.

## Open Questions

1. ~~8 công trình cho 12 ô~~: giải bằng `max_copies` (quy tắc 6). Thêm trường tuỳ chọn `stack_max` (sức chứa) theo `san-xuat-idle.md`. Số liệu các công trình khác `ruong_lua` chưa khớp công thức F2 của `tien-va-exp.md`: chạy `/balance-check`.
2. Chuồng trại không có NPC ở M1: chấp nhận ô trống người, hay nhờ Hợi/Sửu tạm giữ? Cần chủ dự án quyết.
3. Gà là chim, "vật nuôi bốn chân" trong MB §2 có áp dụng cho gà? Đề xuất: gà là vật nuôi không áo, không nói (art-director xác nhận dáng).
4. Ao cá xếp `chuong_trai` hay nhóm riêng "ao"?
5. Cối xay thóc: quay tay hay có trâu kéo (trâu là vật nuôi)? Cần art kiểm.
6. Số cấp tối đa của `cap` và thang `unlock_cap` do #10 chốt.
