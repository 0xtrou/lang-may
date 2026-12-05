# Lô nhà và ô đất (System #2)

> **Status**: Approved (design-review 2026-12-05, còn câu hỏi mở cho chủ dự án; xem design/reviews/lo-nha-va-o-dat-review.md)
> **Author**: systems-designer (agent) — chờ chủ dự án duyệt
> **Last Updated**: 2026-12-05
> **Nguồn**: `design/concept/layout-plan.md` (luật ô đất 1–6), `design/game-brief.md`

## Summary

Lô nhà là khuôn cố định gồm 12 ô đất cùng cỡ và 4 nhóm điểm đặt trang trí; nhà, sân gạch, lối vào, lũy tre không phải ô. Mỗi ô đi qua các trạng thái khoá → mở được → trống → có công trình (cấp 1–3), và không bao giờ đổi vị trí. Hệ thống này chỉ giữ cấu trúc và trạng thái; luật mở ô thuộc #10, dữ liệu công trình thuộc #3.

> **Quick reference** — Layer: Foundation · Priority: MVP (M1) · Key deps: không có (được #3, #6, #9, #10, #12, #14, #22 phụ thuộc)

## Overview

Người chơi sở hữu một lô. Lô dùng chung khuôn cho mọi người chơi (layout-plan, "xóm thế giới mở"), nên nội dung mới chỉ là lựa chọn mới cho ô và điểm đặt có sẵn. Ô là khoảnh đất chung chung, không gắn cây hay con cụ thể (`owner`). Bắt đầu: F1 có `ruong_lua` cấp 1, 11 ô còn lại khoá, cắm cọc dây. Mục tiêu thiết kế: bố cục không bao giờ phải dời, nên mọi thứ khác (công trình, trang trí, nâng cấp nhà) phải nằm gọn trong ô hoặc điểm đặt đã có.

## Detailed Design

### Core Rules

1. **12 ô, cùng kích thước:** `L1–L4` (trái), `R1–R4` (phải), `F1–F4` (hàng trước). Id ô là hằng số, không đổi qua mọi bản cập nhật. *(provisional: số ô và vị trí, theo layout-plan)*
2. **Phần cố định, không phải ô:** nhà ba gian (nâng 3 cấp tại chỗ, giữ nền, giữ 15 điểm đặt; luật nâng ở `nang-cap-nha.md`, D-013), sân gạch, lối vào, lũy tre. Không thể đặt công trình lên các phần này.
3. **Một ô chứa tối đa một công trình; một công trình chiếm đúng một ô.** Không công trình hai ô.
4. **Mỗi ô lưu:** `plot_id`, `state`, `structure_id` (rỗng nếu chưa có), `level` (0 nếu chưa có, 1–3 khi có).
5. **Khởi tạo lô mới:** `F1 = built(ruong_lua, 1)`; `F2–F4, L1–L4, R1–R4 = locked`.
6. **Cùng một `structure_id` được dựng trên nhiều ô** (mỗi bản là một công trình riêng, mỗi bản đúng một ô) *(đối chiếu 2026-12-05: cho phép nhiều ô cùng loại công trình; luật layout là "một công trình chiếm đúng một ô", không phải "mỗi loại một ô"; brief muốn mở rộng ruộng. Chủ dự án xác nhận 2026-12-05, D-008)*. Mỗi loại có thể có trần số bản `max_copies` trong danh mục.
7. **Nâng cấp tại chỗ:** `level` 1→2→3 trong cùng ô; hình dựng lớn hơn nhưng nằm trong chân ô. Không có cấp 4 ở M1.
8. **Đặt công trình lên ô trống** qua thẻ BUILD của chọn 1 trong 3 (#12), thẻ miễn `tien` *(D-013: chủ dự án xác nhận)*; mỗi thẻ được chọn tạo đúng **một** công trình trên đúng **một** ô (sửa lỗi demo). Mở ô và chọn công trình là hai bước riêng. Đường dựng trực tiếp trả `cost_tien[1]` (`cap-va-mo-o.md` quy tắc 7) tồn tại song song với thẻ (D-013).
9. **Điểm đặt trang trí (cố định, 15 điểm *(guessed — tuning)*):**

| Nhóm | Id | Số điểm | Vị trí |
|---|---|---|---|
| Hiên | `sk_hien_1..3` | 3 | hiên nhà chính |
| Sân | `sk_san_1..4` | 4 | sân gạch |
| Trong nhà | `sk_nha_1..4` | 4 | gian giữa, hai chái |
| Ven lối đi | `sk_loi_1..4` | 4 | hai bên lối vào |

**Điểm đặt mở theo cấp nhà (D-014, *(guessed — tuning)*):** cả 15 id và toạ độ có từ cấp nhà 1 và không bao giờ đổi; mỗi điểm có `unlock_house_lv`. Cấp nhà 1 dùng được 11 điểm (`sk_hien_1`, `sk_nha_1..2`, `sk_san_1..4`, `sk_loi_1..4`); cấp 2 mở thêm `sk_hien_2` và `sk_nha_3` (13 điểm); cấp 3 mở thêm `sk_hien_3` và `sk_nha_4` (15 điểm). Điểm chưa mở không hiện dấu và không lắp được; mỗi điểm lưu cờ `open` (bật lúc nâng nhà, không bao giờ tắt, kể cả khi bản sau đổi `unlock_house_lv`). **Bảng này là nguồn chính thức** của số điểm mỗi cấp; luật nâng ở `nang-cap-nha.md`.

10. **Luật điểm đặt:** mỗi điểm giữ tối đa một vật phẩm; vật phẩm của cửa hàng (#22) có `socket_group` và chỉ lắp được vào điểm cùng nhóm; lắp vật mới vào điểm đã có vật thì vật cũ về kho (không mất). Vật mới là mẫu khác cho điểm cũ, không bao giờ cần điểm mới.
11. **Chỉ chủ lô sửa lô.** Khách (M2) chỉ xem và emote.

### States and Transitions

| Trạng thái | Hiển thị | Ghi chú |
|---|---|---|
| `locked` | đất cắm cọc dây | chưa đủ điều kiện cấp |
| `unlockable` | cọc dây sáng, có giá | đủ yêu cầu `cap`, chưa trả `tien` |
| `empty` | đất trống đã dọn | chờ chọn công trình |
| `built(1..3)` | công trình + con giáp phụ trách (nếu có) | cấp 1, 2, 3 |

| Từ | Đến | Điều kiện |
|---|---|---|
| `locked` | `unlockable` | `cap` ≥ yêu cầu của ô **và ô đứng trước trong thứ tự mở đã mở** (thứ tự và số do #10 quyết) |
| `unlockable` | `empty` | trả `tien` mở ô (số do #10 quyết); riêng L1 mở tự động ở `cap` 2, không tốn `tien` |
| `empty` | `built(1)` | chọn thẻ BUILD (#12, miễn `tien`), hoặc dựng trực tiếp trả `cost_tien[1]` (#3) (D-013) |
| `built(n)` | `built(n+1)` | n < 3, đủ `cap` và `cost_tien[n+1]` |
| `built(n)` | `empty` | **đề xuất, chờ duyệt:** dỡ công trình (xem Open Questions 1) |

Không có chuyển ngược `empty → locked`. `cap` không giảm nên `unlockable` không quay về `locked`.

Tên trạng thái ở `cap-va-mo-o.md` khác tên ở đây; bảng ánh xạ (tên ở đây là chuẩn): `Locked` = `locked`; `Sẵn sàng` = `unlockable`; `Trống (đã mở)` = `empty`; `Occupied` / `Có công trình` = `built(1..3)`.

### Interactions with Other Systems

- **#10 Cấp và mở ô:** sở hữu yêu cầu `cap`, `tien`, thứ tự mở. Lô nhà chỉ lưu `state`.
- **#3 Danh mục:** cung cấp `structure_id`, cấp, giá; lô nhà kiểm tra trần `max_copies`.
- **#9 Sản xuất idle:** đọc ô `built` để tính sản lượng; ô khác trạng thái không sản xuất.
- **#12 Thẻ:** thẻ build chỉ ra khi có ô `empty`; thẻ chọn xong ghi `built(1)` cho một ô.
- **#14 NPC:** con giáp đứng ở ô `built` thuộc nhóm mình phụ trách.
- **#2b Nâng cấp nhà (`nang-cap-nha.md`):** đổi mô hình nhà trên cùng nền; không đổi `state` của ô hay vị trí điểm đặt.
- **#22 Cửa hàng (M2):** lắp vật vào điểm đặt. **#6 Camera:** khung ngắm cố định theo khuôn lô.
- **#1/#4 Lưu trữ:** M1 lưu cục bộ 12 bản ghi ô và 15 bản ghi điểm đặt.

## Edge Cases

- Không còn ô `empty` khi lên cấp: thẻ build không ra; chỉ ra thẻ nâng cấp. Nếu không có cả hai, cấp vẫn lên và không phát thẻ (không báo lỗi).
- Đủ `tien` cho ô nhưng thiếu `cap`: ô giữ `locked`, hiện yêu cầu còn thiếu.
- Mọi công trình của danh mục đã dựng mà vẫn còn ô `empty`: ô giữ trống (xem Open Questions 3).
- Thoát game giữa lúc đã trả tiền mở ô nhưng chưa chọn công trình: ô lưu `empty`; thẻ build sẽ ra ở lần chọn kế.
- Lưu hỏng hoặc thiếu bản ghi ô: ô thiếu đọc là `locked`; riêng `F1` thiếu thì khôi phục `built(ruong_lua,1)`.
- Công trình cũ bị bỏ khỏi danh mục ở bản sau: giữ id, không xoá khỏi ô đang dựng (không đổi layout).
- Lắp vật vào điểm đặt sai nhóm: từ chối, vật không rời kho.

## Dependencies

| Hệ thống | Hướng | Ghi chú |
|---|---|---|
| #3 Danh mục | lô nhà dùng | id, cấp, giá |
| #10 Cấp và mở ô (`cap-va-mo-o.md`) | hai chiều | #10 ghi `state`; lô nhà cung cấp danh sách ô |
| #9 Sản xuất idle (`san-xuat-idle.md`) | #9 phụ thuộc | đọc `built` |
| #2b Nâng cấp nhà (`nang-cap-nha.md`) | hai chiều | nhà nâng tại chỗ trên nền cố định |
| #12 Thẻ; #14 NPC; #22 Cửa hàng; #6 Camera | họ phụ thuộc | xem trên |

## Acceptance Criteria

1. **Given** lô mới, **when** vào game, **then** `F1=built(ruong_lua,1)` và đúng 11 ô `locked`.
2. **Given** ô `locked`, `cap` đủ và ô đứng trước trong thứ tự mở đã mở, **when** kiểm tra, **then** ô thành `unlockable`; **when** trả đủ `tien`, **then** thành `empty`.
2b. **Given** ô `locked`, `cap` đủ nhưng ô đứng trước chưa mở, **when** kiểm tra, **then** ô vẫn `locked`.
3. **Given** ô `empty`, **when** chọn một thẻ build, **then** đúng một ô thành `built(1)` và đúng một công trình được tạo.
4. **Given** số bản của `structure_id` trong lô đã bằng `max_copies`, **when** mở thẻ build, **then** id đó không xuất hiện.
5. **Given** `built(3)`, **when** nâng cấp, **then** bị từ chối.
6. **Given** bất kỳ bản cập nhật nào, **when** tải lô cũ, **then** vị trí 12 ô và 15 điểm đặt không đổi.
6b. **Given** cấp nhà 1, **when** thử lắp vật vào `sk_hien_2`, **then** bị từ chối (chưa mở); **when** nhà lên cấp 2, **then** `sk_hien_2` và `sk_nha_3` lắp được; ở cấp 3 đủ 15 điểm.
7. **Given** điểm `sk_san_1` đã có vật, **when** lắp vật khác nhóm `san`, **then** vật cũ về kho, điểm giữ vật mới.
8. **Given** người chơi khác (M2), **when** chạm ô của lô này, **then** không có thao tác sửa.

## Open Questions

1. **Dỡ công trình (layout-plan luật 5, guessed):** đề xuất cho dỡ công trình để đặt cái khác; hoàn 50% tổng `tien` đã chi *(guessed — tuning)*, mất cấp, có hộp xác nhận, không dỡ được lúc đang có tiền chưa thu. Chủ dự án duyệt hay bỏ?
2. ~~Thứ tự mở ô~~: đã chốt cố định L1, R1, F2, L2, R2, F3, L3, R3, F4, L4, R4 (`cap-va-mo-o.md` quy tắc 4; D-009 ghi "thứ tự mở ô cố định").
3. ~~8 công trình cho 12 ô~~: đã giải bằng quy tắc 6 mới (cho nhiều bản). Chủ dự án xác nhận (D-008).
4. Số điểm đặt trang trí 3/4/4/4 có đủ cho cửa hàng M2 không?
5. ~~Thẻ BUILD miễn `tien` và đường dựng trực tiếp~~: đã chốt D-013 (2026-12-05): thẻ miễn, **và** có đường dựng trực tiếp trả `cost_tien[1]` song song; khớp mô phỏng balance-check.
