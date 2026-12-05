# Nâng cấp nhà ba gian (System #2b)

> **Status**: Approved (viết theo D-013, D-014; `/design-review` 2026-12-05: APPROVED kèm concerns, xem design/reviews/nang-cap-nha-review.md)
> **Author**: systems-designer (agent) — chờ chủ dự án duyệt
> **Last Updated**: 2026-12-05
> **Nguồn**: D-013 (nhà ba gian nâng 3 cấp trong M1); `design/concept/layout-plan.md` ("Nhà chính nâng cấp tại chỗ, giữ nguyên nền"); `lo-nha-va-o-dat.md` quy tắc 2; `design/art/art-bible.md` §3, §6; `design/material/material-bible.md` §2–§3; ADR-0003 (bảng tài sản: nhà lv1/lv2/lv3)

## Summary

Nhà ba gian của người chơi có 3 cấp (`house_lv` 1–3). Cấp 1 có sẵn từ đầu. Cấp 2 và 3 mua bằng `tien` khi đủ cấp người chơi (`cap`); nhà đổi hình tại chỗ trên cùng nền, cùng trục, cùng 15 điểm đặt trang trí, không đổi layout lô. Ở M1 nhà **không sản xuất** `tien` hay `exp`: nó là chỗ tiêu `tien`, là bằng chứng nhìn thấy được của "nhà mình mỗi ngày một đẹp thêm", và mỗi cấp **mở thêm điểm đặt trang trí** ở hiên và trong nhà (D-014).

> **Quick reference** — Layer: Feature · Priority: MVP (M1) · Key deps: Lô nhà (#2), Tiền và exp (#8), Cấp và mở ô (#10); được #14 NPC, #25 Onboarding, #29 HUD, #33 Analytics dùng

## Overview

Brief hứa "nhà mình mỗi ngày một đẹp thêm"; lô có 12 ô cho công trình, nhưng chính ngôi nhà là bóng dáng chính của lô (art bible §3 Chính và phụ). Hệ thống này cho ngôi nhà một đường tiến bộ riêng, tách khỏi thẻ 1 trong 3 (thẻ chỉ dựng và nâng công trình trên ô). Nâng nhà là một lựa chọn trả `tien` trực tiếp, không phải thẻ, không chiếm ô, không bị trần `max_copies`. Mọi thứ bất biến của lô được giữ: vị trí 12 ô, 15 điểm đặt, sân gạch, lối vào, lũy tre (`lo-nha-va-o-dat.md`).

## Detailed Design

### Core Rules

1. **Một nhà mỗi lô, 3 cấp.** Trạng thái lưu: `house_lv` ∈ {1, 2, 3}, mặc định 1. Không có cấp 4 ở M1.
2. **Nâng tại chỗ:** nền (footprint), trục, cửa chính, đường vào hiên và toạ độ 15 điểm đặt (`sk_hien_1..3`, `sk_nha_1..4` và các điểm sân, lối) không đổi ở mọi cấp. Mô hình mới thay mô hình cũ trong cùng chân nhà. Cấp nhà chỉ quyết **điểm nào dùng được**, không bao giờ thêm hay dời điểm.
3. **Điều kiện nâng lên cấp n (n = 2, 3):** `cap` ≥ `house_cap[n]` **và** `tien` ≥ `house_cost[n]`. Giá và cổng ở Formulas. Nâng theo thứ tự: không nhảy cấp.
4. **Đường mua duy nhất là `tien` trực tiếp** (D-013: thẻ miễn phí, mua trực tiếp bằng `tien` cũng có; nhà không nằm trong kho thẻ của #12). Không thẻ nâng nhà ở M1.
5. **Chi tiêu nguyên tử** (cùng luật `tien-va-exp.md` quy tắc 4): đủ `tien` thì trừ và đổi `house_lv` trong cùng một lần ghi; không đủ thì nút xám, hiện còn thiếu bao nhiêu `tien` hoặc cấp nào, không phạt, không chặn.
6. **Nhà không sản xuất, không đổi sản lượng, không đổi giá, không đổi exp** của công trình nào ở M1 (D-014: chỉ mở điểm đặt). Thay đổi này là thay đổi cân bằng và phải qua `san-xuat-idle.md`.
6b. **Điểm đặt mở theo cấp nhà (D-014, *(guessed — tuning)*):**

| Cấp nhà | Điểm mở thêm | Tổng dùng được |
|---|---|---|
| 1 | `sk_hien_1`, `sk_nha_1`, `sk_nha_2`, `sk_san_1..4`, `sk_loi_1..4` | 11 |
| 2 | `sk_hien_2`, `sk_nha_3` (hiên, gian nhà) | 13 |
| 3 | `sk_hien_3`, `sk_nha_4` | 15 |

   Mốc 11/13/15 giữ tổng 15 điểm cố định của `lo-nha-va-o-dat.md` (id và toạ độ bất biến); điểm đã mở không bao giờ đóng lại; vật đã lắp không bao giờ rời. Mô hình nhà mọi cấp phải có sẵn chỗ cho cả 15 toạ độ (điểm chưa mở không hiện dấu). Cửa hàng #22 (M2) là nơi bán vật để lắp; M1 chưa có vật nên chỉ là dữ liệu và dòng trên hộp thông tin ("Cấp 2 mở thêm 2 chỗ đặt đồ").
7. **Mỗi cấp đổi bóng dáng mái và hiên** (art bible §1 nguyên tắc 2, §3: nâng cấp phải đổi bóng dáng, không chỉ thêm chi tiết). Đúng thời 1993–97 Bắc Bộ (MB §2, §3):

| Cấp | Mô hình (`env_nhabagian_vang_lvN`) | Thay đổi nhìn thấy | Căn cứ thời đại |
|---|---|---|---|
| 1 | nhà ba gian hai chái, mái ngói ta đỏ thấp, tường vôi vàng loang, cửa gỗ, hiên nhỏ, thềm gạch bát | khởi điểm | MB §2 Kiến trúc: nhà; MB §5 ngói, gạch bát, vôi ve |
| 2 | hiên rộng thêm, diềm ngói và bờ nóc đắp vữa, cửa bức bàn gỗ, bậc thềm hai chái, cây cau nhỏ ở mép hiên | mái thêm lớp diềm, hiên rộng | như trên; cửa bức bàn: MB §5 gỗ |
| 3 | gian giữa mái nâng, bờ nóc thẳng đắp vữa (không đầu đao: đầu đao chỉ của đình), hiên mở với hàng cột gỗ, cửa bức bàn, bàn thờ thấy qua cửa gian giữa, ăng-ten chữ V trên cột tre cạnh nhà | mái nâng ở gian giữa, có ăng-ten | MB §2 Kiến trúc: nhà; MB §2 Điện, TV (TV đen trắng, ăng-ten cột tre); CH-ERA-ACCURACY 2026-12-05 |

   Cấm ở mọi cấp (MB §3): mái cong vút, mái tôn, nhà ống bê tông, kính cường lực, chảo vệ tinh, đèn LED, biển bạt in. Nhà vẫn là nhà nông thôn, không thành biệt thự. Đàn thờ trên bàn thờ: không đồ đùa, không nhân vật trèo lên (MB §7).
8. **Khoảnh khắc nâng nhà** (art bible §2 trạng thái c, rút gọn): bấm "Nâng" → vầng sáng ấm ~3500K rọi nhà, phần còn lại của lô tối ~20% trong ≤ 1,5 s, mô hình đổi giữa khoảnh khắc (ngói bay vào, bụi vàng thóc), chạm để bỏ qua sau 0,5 s. Hợi bê mâm sang chúc mừng (hoạt cảnh, không chặn; hệ thống #14 quyết) *(guessed — tuning)*.
9. **Hiển thị:** HUD có một biển gỗ nhỏ trên nhà "Nâng nhà" khi đủ cả hai điều kiện (cùng ngôn ngữ bong bóng của #9); chưa đủ thì chạm nhà mở hộp thông tin hiện giá, cấp cần, cấp hiện tại (#29).
   Nút nâng nhà **luôn hiện gợi ý số chỗ đặt đồ mở thêm** (ví dụ "Cấp 2: mở thêm 2 chỗ đặt đồ", theo bảng 6b) *(guessed — UX, orchestrator xác nhận 2026-12-05; #29 chốt chữ và vị trí)*.
10. **Chỉ chủ lô nâng nhà.** Khách (M2) thấy nhà ở cấp hiện tại, không sửa được.

### States and Transitions

| Trạng thái | Điều kiện | Chuyển |
|---|---|---|
| `Nha_lv1` | mặc định | đủ `cap` và `tien` cho lv2 thì nâng được → `Nha_lv2` |
| `Nha_lv2` | đã trả `house_cost[2]` | đủ `cap` và `tien` cho lv3 → `Nha_lv3` |
| `Nha_lv3` | đã trả `house_cost[3]` | cuối; nút nâng không còn |

Không có chuyển ngược (không hạ cấp, không dỡ nhà).

### Interactions with Other Systems

- **#2 Lô nhà:** nhà là phần cố định, không phải ô; nâng không đổi `state` của 12 ô hay toạ độ 15 điểm đặt; #2 giữ `unlock_house_lv` của từng điểm. `lo-nha-va-o-dat.md` quy tắc 2 và 9 trỏ về đây.
- **#8 Tiền và exp:** `TrySpend(tien)` cho `house_cost`; nhà không gọi `Credit`.
- **#10 Cấp và mở ô:** nguồn của `cap`; `house_cap` nằm ở đây, #10 không giữ.
- **#12 Thẻ:** không liên quan (nhà không phải thẻ; nâng nhà không tạo hay tiêu thẻ).
- **#22 Cửa hàng (M2):** chỉ lắp được vào điểm đã mở theo `house_lv`; hiện số điểm còn khoá và cấp nhà cần.
- **#14 NPC:** hoạt cảnh chúc mừng (tuỳ chọn); NPC chỉ trang trí, không đổi số.
- **#25 Onboarding:** E0 không đòi nâng nhà (cấp 7 sớm nhất); E0 có thể chỉ ngôi nhà lv1.
- **#29 HUD, #33 Analytics:** biển "Nâng nhà"; sự kiện `house_upgraded(lv)` (tham số do #33 quyết).
- **#1/ADR-0004:** M1 lưu `house_lv` cục bộ (một số nguyên mỗi lô).
- **Tài sản:** ASSET-001/002/003 trong `design/assets/specs/m1a-lo-nha-assets.md` (cả ba **bắt buộc**, D-013). Ngân sách tam giác 6k/8k/10k, texture 1024, LOD 3 mức (ADR-0003).

## Formulas

**F1 — Giá nâng nhà:** `house_cost[n] = round(H0 * g_nha^(n-2))`, n ∈ {2, 3}.

| Biến | Ý nghĩa | Khoảng | Mặc định |
|---|---|---|---|
| `H0` | giá nâng lên cấp 2 | 600–3000 | 1.200 *(guessed — tuning)* |
| `g_nha` | hệ số giá cấp 3 so với cấp 2 | 1,6–3,0 | 2,5 *(guessed — tuning; nhà đắt hơn công trình thường, `g_cost` = 1,6 của `tien-va-exp.md`)* |
| `n` | cấp nhà đích | 2 hoặc 3 | — |

Ví dụ: `house_cost[2]` = 1.200; `house_cost[3]` = round(1.200 × 2,5) = **3.000**. Tổng 4.200 `tien`.

**F2 — Cổng cấp:** `house_cap[2]` = 7, `house_cap[3]` = 12 *(guessed — tuning)*. Căn cứ: cấp 7 là mốc "phút 5–10" của brief (mô phỏng: phút 8,0), cấp 12 là lúc 11 ô đã mở (mô phỏng: phút 27) nên nhà là phần thưởng giữa và cuối bài, không tranh vốn với mở ô đầu bài (ô thứ 11 mở ở phút 25). Ràng buộc: `house_cap[2]` ≥ 6 và `house_cap[3]` ≥ 10.

**Mô phỏng** (`design/balance/sim_m1_economy.py`, người chơi tham lam, thẻ miễn, thu ngay; chạy `python3 -I design/balance/sim_m1_economy.py none|last|first`):

| Chính sách | Nhà lv2 | Nhà lv3 | Cấp 7 | Cấp 15 | Đủ 12 ô | `tien` dư ở phút 60 |
|---|---|---|---|---|---|---|
| Không có nhà (D-011 cũ) | không | không | 8,0 | 53,0 | 31,5 | 19.519 |
| Nhà mua **cuối** (chỉ khi không còn gì khác mua được) | phút 42 | phút 45 | 8,0 | 53,0 | 31,5 | 15.319 |
| Nhà mua **ngay khi đủ** `cap` và `tien` | phút 24 | phút 46 | 8,0 | 54,3 | 33,0 | 13.860 |

Nhà thêm 4.200 `tien` vào hố tiêu (13.069 → 17.269 với mỗi công trình một bản). Cấp 15 vẫn trong −10% mục tiêu 59 phút của `cap-va-mo-o.md` F3. Hai chính sách chỉ chênh ≤ 1,3 phút nên không có đáp án thống trị; người chơi tự chọn (đúng luật quyết định của #10 quy tắc 7).

## Edge Cases

- **Đủ `tien` nhưng thiếu `cap`:** nút xám, hiện "Cần cấp N". Ngược lại đủ `cap` thiếu `tien`: hiện còn thiếu bao nhiêu. Không âm thanh lỗi, không phạt.
- **Tiền đúng bằng giá:** nâng được, `tien` về 0.
- **Chạm "Nâng" hai lần nhanh:** chỉ trừ một lần, chỉ lên một cấp (khoá nhập, idempotent theo `house_lv` hiện tại).
- **Thoát app giữa lúc nâng:** giao dịch nguyên tử; hoặc đã trừ `tien` và `house_lv` đã tăng, hoặc chưa trừ gì; hoạt cảnh không lặp lại khi mở app, nhà hiện đúng cấp đã lưu.
- **Lên nhiều cấp cùng lúc** (exp lớn): `cap` đủ cho cả hai mốc không nâng nhà tự động; mỗi lần nâng là một hành động của người chơi.
- **Đã lv3:** không có nút nâng, hộp thông tin hiện "Đã đủ cấp" (giọng ấm, không chê).
- **Lô cũ thiếu `house_lv` trong lưu:** đọc là 1; không bao giờ giảm cấp đã lưu.
- **Danh mục đổi `house_cost` hoặc `house_cap` ở bản sau:** cấp đã mua giữ nguyên, không hoàn, không thu thêm.
- **Điểm đặt đã có vật:** nâng nhà không làm vật rời điểm đặt (vị trí 15 điểm không đổi); vật cũ vẫn đúng chỗ trên mô hình mới. Điểm đã mở không bao giờ đóng lại, kể cả khi bản sau đổi `unlock_house_lv`. Mô hình mới phải khớp toạ độ điểm đặt của mô hình cũ (kiểm bằng script import).
- **Khách đang thăm (M2) lúc chủ nâng:** khách thấy mô hình mới ở khung hình kế tiếp; hoạt cảnh chỉ chiếu cho chủ, khách không bị làm tối màn hình (ánh sáng xóm là của chung, art bible §2).
- **Hiệu năng:** đổi mô hình nhà là một lần đổi mesh trong một khung hình; LOD và vật liệu theo ADR-0003; không dựng lại mesh cả lô.

## Dependencies

| Hệ thống | Hướng | Ghi chú |
|---|---|---|
| #2 Lô nhà (`lo-nha-va-o-dat.md`) | hai chiều | nhà là phần cố định; #2 đã trỏ về đây |
| #8 Tiền và exp (`tien-va-exp.md`) | #2b phụ thuộc | `TrySpend`; #8 đã ghi nhà là một hố tiêu |
| #10 Cấp và mở ô (`cap-va-mo-o.md`) | #2b phụ thuộc | nguồn `cap`; #10 ghi nhà là hố tiêu song song |
| #3 Danh mục, #12 Thẻ | không phụ thuộc | nhà không nằm trong danh mục công trình hay kho thẻ |
| #22 Cửa hàng (M2) | họ phụ thuộc | điểm đặt mở theo cấp nhà |
| #14 NPC, #25 Onboarding, #29 HUD, #33 Analytics | họ phụ thuộc | hoạt cảnh, biển nâng nhà, sự kiện `house_upgraded` (chưa có GDD) |

## Acceptance Criteria

1. **Given** lô mới, **when** vào game, **then** `house_lv` = 1.
2. **Given** `house_lv` = 1, `cap` = 6, `tien` = 99.999, **when** mở hộp nhà, **then** nút "Nâng" xám và hiện "Cần cấp 7"; `tien` và `house_lv` không đổi.
3. **Given** `house_lv` = 1, `cap` = 7, `tien` = 1.199, **when** bấm "Nâng", **then** bị từ chối, hiện thiếu 1 `tien`; **when** `tien` = 1.200 và bấm "Nâng", **then** `tien` = 0, `house_lv` = 2, phát `house_upgraded(2)` đúng một lần.
4. **Given** `house_lv` = 2, `cap` = 11, `tien` = 3.000, **when** kiểm, **then** không nâng được (thiếu cấp); **when** `cap` = 12 và bấm "Nâng", **then** `tien` = 0, `house_lv` = 3.
5. **Given** `house_lv` = 3, **when** mở hộp nhà, **then** không có nút "Nâng" và hiện "Đã đủ cấp".
6. **Given** bấm "Nâng" hai lần trong 0,3 s, **then** chỉ trừ một lần, `house_lv` tăng đúng một cấp.
7. **Given** tắt app lúc đang nâng, **when** mở lại, **then** `tien` và `house_lv` nhất quán (cả hai áp dụng hoặc cả hai không).
8. **Given** bất kỳ `house_lv`, **when** so vị trí 12 ô và 15 điểm đặt, **then** giống hệt lv1 (script so sánh toạ độ mô hình lv1/lv2/lv3 và dữ liệu lô).
9. **Given** `sk_hien_1` có vật và nhà lên lv2, **then** vật vẫn ở `sk_hien_1`.
9b. **Given** `house_lv` = 1, **when** đếm điểm đặt dùng được, **then** đúng 11; sau nâng lv2 đúng 13 (thêm `sk_hien_2`, `sk_nha_3`); sau lv3 đúng 15. **Given** `house_lv` = 1, **when** lắp vật vào `sk_nha_3`, **then** bị từ chối và vật không rời kho.
10. **Given** ba mô hình nhà đã import, **then** mỗi mô hình ≤ 6.000 / 8.000 / 10.000 tam giác LOD0, texture 1024, ≤ 2 vật liệu, đủ 3 mức LOD (script kiểm import theo ADR-0003).
11. **Given** ba ảnh chụp màn hình nhà lv1–lv3, **when** review CH-ERA-ACCURACY, **then** không có mục trong danh sách negatives của MB §3 (mái tôn, nhà ống, mái cong vút, chảo vệ tinh, LED).
12. **Given** `house_lv` = 3, **then** nhà không đổi `tien/s` hay `exp/s` so với lv1 (test: sản lượng công trình không phụ thuộc `house_lv`); tác dụng duy nhất của cấp nhà ở M1 là số điểm đặt dùng được (9b).
13. **Given** chạy `python3 -I design/balance/sim_m1_economy.py last` (script cân bằng, không phải test chơi), **then** dòng `house3` có giá trị ≤ 60 phút và cấp 15 nằm trong ±25% của 59 phút.

## Open Questions

1. ~~Nhà có tác dụng gì~~: đã chốt D-014, mỗi cấp mở thêm điểm đặt trang trí (hiên, trong nhà), không đổi sản lượng. Số điểm mỗi cấp (11/13/15) là *(guessed)*. Hệ thống trang trí nhà (kho đồ, cửa hàng) cần GDD riêng ở M2.
2. `H0` 1.200, `g_nha` 2,5, `house_cap` 7 và 12 là số giả định; chốt bằng playtest (cùng `cap-va-mo-o.md` F3).
3. Mua nhà có hiển thị bằng thẻ lịch bloc hay biển gỗ ngay trên nhà? (UX #29 quyết; GDD này mô tả biển gỗ.)
4. Đổi màu tường (vàng, ngà, xanh lơ; art bible §6) là hệ thống riêng, chưa có GDD; M1a chỉ làm màu vàng.
