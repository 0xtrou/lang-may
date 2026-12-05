# Thẻ chọn 1 trong 3 (System #12)

> **Status**: Approved (design-review 2026-12-05, còn câu hỏi mở cho chủ dự án; xem design/reviews/the-chon-1-trong-3-review.md)
> **Author**: game-designer (agent) — chờ chủ dự án duyệt
> **Last Updated**: 2026-12-05

## Summary

Mỗi lần lên cấp (`level_up`), hiện 3 thẻ, mỗi thẻ một nhóm công trình khác nhau khi có thể. Thẻ đề nghị "dựng công trình X lên một ô trống" hoặc "nâng công trình Y lên cấp n". Chọn một thẻ cho **đúng một** thay đổi (sửa lỗi demo: một thẻ làm hiện ba công trình). Không gacha, không mất tiền để đổi thẻ.

> **Quick reference** — Layer: `Feature` · Priority: `MVP (M1)` · Key deps: `Cấp và mở ô (#10), Danh mục công trình (#3)`

## Overview

Thẻ biến "lên cấp" thành một lựa chọn có nghĩa (Autonomy) thay cho phần thưởng tự động. Mọi thẻ đều có ích và người chơi thấy trước kết quả; ngẫu nhiên chỉ quyết định thẻ nào được hiện, không quyết định thứ người chơi nhận. Nhóm: `ruong`, `cay_coi`, `may_moc`, `chuong_trai`. Cấp và mở ô do `cap-va-mo-o.md` sở hữu; dữ liệu `unlock_cap`, `cost_tien[lv]` do `danh-muc-cong-trinh.md`.

## Detailed Design

### Core Rules
1. Mỗi `level_up` thêm một bộ thẻ vào hàng chờ. Bộ thẻ được **sinh khi mở lần đầu** (tự động hiện ngay khi lên cấp) rồi lưu lại, nên mở lại luôn thấy đúng 3 thẻ đó.
2. Có hai loại thẻ:
   - **BUILD(X):** công trình X (lv1) dựng lên một ô trống đã mở. Chỉ sinh khi có ≥1 ô trống đã mở và `X.unlock_cap <= cap`.
   - **UPGRADE(Y, n):** Y đã dựng ở lv n-1 lên lv n, với n ≤ cấp tối đa của Y (M1: 3). Chỉ sinh khi `Y.unlock_cap <= cap`.
3. Thẻ hiện: nhóm (biểu tượng), tên công trình, dòng hành động ("Dựng ... lên một ô trống" / "Nâng ... lên cấp n"), tác dụng lấy từ danh mục.
4. **Chọn thẻ miễn `tien`** (phần thưởng lên cấp). Nâng cấp trả `tien` trực tiếp vẫn có ở #10/#3, nên thẻ không phải đường duy nhất.
5. **Chọn đúng một:** chốt là một giao dịch nguyên tử: áp dụng đúng 1 thay đổi (+1 công trình hoặc +1 cấp của một công trình), đánh dấu bộ thẻ đã dùng, phát `card_picked`. Khoá nhập sau chạm đầu tiên; chốt idempotent theo `set_id`.
6. **BUILD chọn ô:** nếu có đúng 1 ô trống đã mở thì đặt tự động; nếu nhiều, các ô trống phát sáng và người chơi chạm chọn ô. Huỷ trước khi xác nhận thì quay lại 3 thẻ, chưa mất gì (thẻ chưa chốt).
7. **Không có ô trống đã mở:** không sinh BUILD; bộ thẻ chỉ gồm UPGRADE. Nếu có ô "Sẵn sàng" (#10), chân thẻ ghi "Mở ô kế để có chỗ dựng" (gợi ý giao diện, không phải thẻ).
8. **Bỏ qua ("Để sau"):** đóng giao diện, bộ thẻ giữ nguyên, hiện huy hiệu số bộ chờ ở HUD; mở lại bất kỳ lúc nào, bộ cũ nhất trước; không hết hạn, không mất thẻ. Không có nút "bỏ thẻ".
9. **Đổi thẻ (reroll): không có ở M1.** Đề xuất sau M1: tối đa 1 lần miễn phí mỗi bộ, không bao giờ trả tiền hoặc xem quảng cáo (brief, Avoid).
10. **Kiểm lại khi mở:** thẻ không còn hợp lệ (ô đã đầy, Y đã nâng bằng `tien`, X đã hết chỗ) được thay riêng ô đó bằng cùng luật chọn, không trùng thẻ đang hiện.
11. **Bộ đầu tiên (`cap = 2`, kịch bản E0):** L1 vừa tự mở; 3 thẻ đều BUILD, gồm `may_moc` (Thân dựng máy đầu tiên) và 2 nhóm khác lấy theo luật chung. Với danh mục hiện hành ở `cap` 2 chỉ có đúng 3 ứng viên BUILD, mỗi nhóm một: `ruong_lua` (bản thứ hai), `gian_muop`, `may_tuot_dap_chan` (đòi `unlock_cap` của máy = 2; đối chiếu 2026-12-05).
12. **Không gacha:** không độ hiếm, không tỷ lệ trúng, không thẻ trùng thành mất, không tiền hay quảng cáo cho đổi thẻ.

### States and Transitions
| Trạng thái | Sang | Khi |
|---|---|---|
| Chờ (chưa sinh) | Đang hiện | mở lần đầu: sinh, lưu, `card_offered` |
| Đang hiện | Hoãn | "Để sau" |
| Hoãn | Đang hiện | mở lại từ HUD (kiểm lại hợp lệ) |
| Đang hiện | Chọn ô | chọn thẻ BUILD, có ≥2 ô trống |
| Đang hiện / Chọn ô | Đã chốt | chọn thẻ UPGRADE, hoặc xác nhận ô; áp dụng, `card_picked` |
| Chọn ô | Đang hiện | huỷ chọn ô |

Thoát app khi "Chọn ô": về "Đang hiện", chưa chốt gì.

**Giao diện (art bible §2 d):** thế giới mờ và nhạt màu ~40%; thẻ như tờ lịch bloc, giấy trắng ngà, phẳng, không tilt-shift; nhịp thấp, không giục. **Sau khi chốt:** công trình mọc lên với vầng sáng ấm trên ô (art bible §2 c), rồi NPC con giáp bước vào làm: Sửu cho `ruong`, Thân cho `may_moc`, Hợi cho `cay_coi`, Tuất cho `chuong_trai` (D-009). UPGRADE: công trình lớn lên tại chỗ, vầng sáng ngắn hơn *(guessed — tuning)*.

### Interactions with Other Systems
- **#10 Cấp và mở ô:** nhận `level_up` và `cap`; đọc danh sách ô trống đã mở; ghi trạng thái ô.
- **#3 Danh mục:** đọc nhóm, `unlock_cap`, cấp tối đa, tác dụng.
- **#9 Sản xuất idle:** công trình mới/nâng cấp bắt đầu sản xuất ngay khi chốt.
- **#14 NPC, #25 Onboarding (E0 nhịp 2), #29 HUD (huy hiệu bộ chờ), #1 lưu cục bộ (bộ thẻ đã sinh).**
- **#33 Analytics:** phát `card_offered`, `card_picked`.

## Formulas

**F1. Chọn nhóm cho 3 ô thẻ.** `miss[c]` = số bộ liên tiếp mà nhóm c có ứng viên nhưng không được hiện.
1. Nhóm "bắt buộc" = nhóm có `miss[c] >= M_pity`. Xếp theo `miss` giảm dần, hoà thì ngẫu nhiên có seed; lấy tối đa 3.
2. Ô còn lại: chọn đều (xác suất bằng nhau) trong các nhóm có ứng viên chưa chọn.
3. Nếu <3 nhóm có ứng viên: lấy ứng viên thứ hai của nhóm đã có (khác công trình hoặc khác loại thẻ). Nếu ít hơn 3 ứng viên khác nhau: hiện ít thẻ hơn, tối thiểu 1.

| Biến | Ý nghĩa | Giá trị |
|---|---|---|
| `M_pity` | số bộ bỏ lỡ tối đa trước khi nhóm bắt buộc | 2 *(guessed — tuning)* |
| `miss[c]` | bộ đếm của nhóm c, cập nhật sau mỗi bộ | 0–3 |

Hệ quả: nhóm có ứng viên xuất hiện sau tối đa 3 bộ liên tiếp (với 4 nhóm, mỗi bộ bỏ 1 nhóm).

**F2. Chọn thẻ trong nhóm.** `P(card) = w(card) / Σ w` trên ứng viên của nhóm.

| Loại ứng viên | `w` |
|---|---|
| BUILD công trình chưa có | 3 *(guessed — tuning)* |
| UPGRADE | 2 *(guessed — tuning)* |
| BUILD công trình đã có (bản kế tiếp, tới `max_copies`) | 1 *(guessed — tuning)* |

Ví dụ: nhóm `may_moc` có BUILD máy mới (3) và UPGRADE máy đã có (2) → P = 0,6 / 0,4.

**F3. Cân bằng loại thẻ.** Nếu toàn bộ ứng viên có cả BUILD và UPGRADE nhưng bộ chọn ra chỉ một loại, thay thẻ có `w` thấp nhất bằng ứng viên loại thiếu cùng nhóm (nếu có). Không áp dụng cho bộ đầu (E0).

**F4. Seed.** `seed = hash(save_id, cap, set_index)`; cùng seed và cùng trạng thái cho cùng bộ thẻ (để test lặp lại được).

## Edge Cases
- **Không ô trống đã mở:** chỉ UPGRADE (xem Core Rules 7).
- **Không có ứng viên nào** (mọi công trình max, hoặc mọi nhóm hết): bộ gồm 1 thẻ "Quà lên cấp" cho `tien` = `round(0.5 * plot_cost(k kế))`, hoặc 100 nếu đã mở hết ô *(guessed — tuning)*; phát `card_picked` với loại bonus. Chờ chủ dự án duyệt (Open Questions).
- **Lên nhiều cấp cùng lúc:** các bộ xếp hàng, hiện lần lượt; mỗi bộ sinh khi tới lượt nên thấy đúng trạng thái ô lúc đó.
- **Hai bộ chờ cùng đề nghị một BUILD:** bộ thứ hai kiểm lại khi mở; ô đã đầy thì thay thẻ đó.
- **Chạm đúp nhanh:** chỉ chốt một lần (khoá nhập, idempotent); công trình không bao giờ nhân ba.
- **Thoát app giữa chốt:** giao dịch nguyên tử; hoặc đã chốt hoặc chưa chốt, không nửa chừng.
- **Bỏ qua mãi:** huy hiệu ghi số bộ chờ, không phạt, không hết hạn.
- **Một nhóm thống trị (chọn mãi `ruong`):** hợp lệ; F1 vẫn đảm bảo các nhóm khác xuất hiện.
- **Cấp 15 (`max_cap`):** không còn bộ mới; bộ chờ vẫn dùng được.
- **Công trình đã nâng bằng `tien` làm thẻ UPGRADE lỗi thời:** thay khi mở (Core Rules 10).

## Dependencies
- **Phụ thuộc vào:** #10 (`level_up`, `cap`, ô trống đã mở, trạng thái ô), #3 (nhóm, `unlock_cap`, `max_copies`, cấp tối đa), #2 Lô nhà (`lo-nha-va-o-dat.md`: danh sách ô `empty`, ghi `built(1)` cho đúng một ô).
- **Được dùng bởi:** #9 (công trình mới sản xuất), #14 (NPC), #25 (onboarding E0), #29 (HUD), #33 (sự kiện).
- Dữ liệu cần từ #3: ≥3 nhóm có công trình `unlock_cap <= 2`, trong đó có `may_moc` (để bộ đầu có 3 nhóm khác nhau, quy tắc 11), ≥5 công trình, mỗi công trình 3 cấp. (Câu cũ "mỗi nhóm" sai với danh mục: `chuong_trai` bắt đầu ở `unlock_cap` 4.)
- Phải khớp hai chiều với `cap-va-mo-o.md` và `danh-muc-cong-trinh.md`.

## Acceptance Criteria
1. **Given** bộ có BUILD X và ≥2 ô trống đã mở, **When** chọn thẻ và chạm ô P, **Then** đúng 1 công trình X xuất hiện trên P, tổng công trình +1, các ô khác không đổi (sửa lỗi demo: không phải ba).
2. **Given** UPGRADE(Y, 2), **When** chọn, **Then** Y lv1→lv2 và không công trình nào khác đổi.
3. **Given** chạm thẻ hai lần trong 0,3 s, **Then** chỉ một thay đổi áp dụng và chỉ một `card_picked`.
4. **Given** lên cấp 2 (E0), **Then** L1 đã mở, 3 thẻ đều BUILD, 3 nhóm khác nhau, có `may_moc`.
5. **Given** ≥3 nhóm có ứng viên, **When** sinh 1000 bộ với seed khác nhau, **Then** mọi bộ có 3 nhóm khác nhau.
6. **Given** mô phỏng 1000 bộ liên tiếp, **Then** không nhóm có ứng viên nào vắng quá 3 bộ liên tiếp (F1).
7. **Given** không có ô trống đã mở, **Then** bộ không chứa BUILD; có UPGRADE thì hiện ≥1 thẻ.
8. **Given** không còn ứng viên, **Then** hiện đúng 1 thẻ "Quà lên cấp".
9. **Given** bấm "Để sau" rồi thoát và mở lại game, **Then** huy hiệu còn số bộ chờ và mở ra đúng 3 thẻ cũ.
10. **Given** thẻ BUILD đã hết ô trống trong lúc hoãn, **When** mở lại, **Then** thẻ đó được thay bằng thẻ hợp lệ, không trùng.
11. **Given** chọn thẻ, **Then** `tien` không đổi.
12. **Given** cùng `seed` và trạng thái, **Then** hai lần sinh cho cùng bộ thẻ.
13. **Given** giao diện thẻ mở, **Then** thế giới mờ ~40%, thẻ phẳng, không tilt-shift.
14. **Given** bản ghi analytics của ≥5 người chơi thử, **Then** mỗi `level_up` có `card_offered` tương ứng (trừ bộ chưa mở), mỗi `card_picked` khớp một `card_offered`, thời gian giữa hai sự kiện có trung vị ≤20 s, và không nhóm nào chiếm >60% số thẻ được chọn *(guessed — tuning)*.

## Open Questions
1. Xác nhận thẻ miễn `tien` và nâng cấp trực tiếp bằng `tien` song song (cùng câu hỏi ở #10 Q2 và `lo-nha-va-o-dat.md` Q5). Balance-check mô phỏng thẻ miễn; trả lời "không miễn" thì phải chạy lại.
2. Thẻ "Quà lên cấp" (loại thứ ba, ngoài hợp đồng "build hoặc upgrade") có chấp nhận không? Phương án khác: không hiện gì.
3. ~~Giới hạn số bản~~: đã có, `max_copies` (D-008; `danh-muc-cong-trinh.md` quy tắc 6).
4. Có cần cổng `cap` cho từng cấp nâng cấp (lv2, lv3) hay chỉ `unlock_cap` của công trình?
5. Reroll miễn phí 1 lần mỗi bộ có đưa vào sau M1 không?
6. Bộ chờ có đồng bộ lên server ở M2 không (ADR-0004)?
7. ~~`chuong_trai` chưa có NPC~~: đã giải, Tuất (D-009).
