# Nâng cấp nhà ba gian (System #2b)

> **Status**: In Review (viết theo D-013, D-014; review solo APPROVED, nhưng review độc lập `game-designer` 2026-12-05 trả NEEDS REVISION; đã sửa phần sửa được, còn 2 câu hỏi cho chủ dự án; xem design/reviews/nang-cap-nha-review.md)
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
2. **Nâng tại chỗ:** nền (footprint), trục, cửa chính, đường vào hiên và toạ độ 15 điểm đặt (`sk_hien_1..3`, `sk_nha_1..4` và các điểm sân, lối) không đổi ở mọi cấp. Mô hình mới thay mô hình cũ trong cùng chân nhà. Cấp nhà chỉ quyết **điểm nào dùng được**, không bao giờ thêm hay dời điểm. **Đường bao chung (footprint envelope):** ba mô hình nằm trong cùng một đường bao nền và cùng độ rộng hiên; chi tiết thêm ở cấp cao (diềm ngói, bậc thềm, cột, cây cau, ăng-ten) nằm **trong** đường bao hoặc ngoài vùng trống quanh các điểm đặt (bán kính trống do art spike đặt, *(provisional)*) và không đè lối vào; không mô hình nào che ô đất từ góc camera mặc định (#6).
3. **Điều kiện nâng lên cấp n (n = 2, 3):** `cap` ≥ `house_cap[n]` **và** `tien` ≥ `house_cost[n]`. Giá và cổng ở Formulas. Nâng theo thứ tự: không nhảy cấp.
4. **Đường mua duy nhất là `tien` trực tiếp** (D-013: thẻ miễn phí, mua trực tiếp bằng `tien` cũng có; nhà không nằm trong kho thẻ của #12). Không thẻ nâng nhà ở M1.
5. **Chi tiêu nguyên tử** (cùng luật `tien-va-exp.md` quy tắc 4): đủ `tien` thì trừ, đổi `house_lv` và bật cờ điểm đặt mới trong cùng một lần ghi, **tại lúc bấm "Nâng"** (hoạt cảnh chạy sau khi đã ghi; tắt app giữa hoạt cảnh thì mở lại nhà đã ở cấp mới); không đủ thì nút xám, hiện còn thiếu bao nhiêu `tien` hoặc cấp nào, không phạt, không chặn.
6. **Nhà không sản xuất, không đổi sản lượng, không đổi giá, không đổi exp** của công trình nào ở M1 (D-014: chỉ mở điểm đặt). Thay đổi này là thay đổi cân bằng và phải qua `san-xuat-idle.md`.
6b. **Điểm đặt mở theo cấp nhà (D-014, *(guessed — tuning)*):** nguồn chính thức là bảng ở `lo-nha-va-o-dat.md` quy tắc 9 (`unlock_house_lv` mỗi điểm): cấp 1 dùng được 11 điểm, cấp 2 thêm `sk_hien_2` và `sk_nha_3` (13), cấp 3 thêm `sk_hien_3` và `sk_nha_4` (15). Tài liệu này không lặp lại bảng. **Lưu trữ:** mỗi điểm lưu cờ `open` (15 bản ghi điểm đặt đã có ở `lo-nha-va-o-dat.md`); lúc nâng nhà, cờ của các điểm mới mở được ghi **trong cùng giao dịch** với `house_lv`; cờ đã bật không bao giờ tắt, kể cả khi bản sau đổi `unlock_house_lv`. "Nâng nhà không làm vật đã lắp rời điểm" (vật chỉ về kho khi chính người chơi lắp vật khác vào, `lo-nha-va-o-dat.md` quy tắc 10). Mô hình nhà mọi cấp có sẵn chỗ cho cả 15 toạ độ (điểm chưa mở không hiện dấu); mọi điểm trong nhà phải nhìn thấy được từ góc camera mặc định khi cửa nhà mở (kiểm ở spike). **Ở M1 chưa có vật để đặt** (cửa hàng #22 ở M2): xem Open Questions 5.
7. **Mỗi cấp đổi bóng dáng mái và hiên** (art bible §1 nguyên tắc 2, §3: nâng cấp phải đổi bóng dáng, không chỉ thêm chi tiết). Đúng thời 1993–97 Bắc Bộ (MB §2, §3):

| Cấp | Mô hình (`env_nhabagian_vang_lvN`) | Thay đổi nhìn thấy | Căn cứ thời đại |
|---|---|---|---|
| 1 | nhà ba gian hai chái, mái ngói ta đỏ thấp, tường vôi vàng loang, cửa gỗ, hiên nhỏ, thềm gạch bát | khởi điểm | MB §2 Kiến trúc: nhà; MB §5 ngói, gạch bát, vôi ve |
| 2 | cùng đường bao: diềm ngói và bờ nóc đắp vữa, cửa bức bàn gỗ, bậc thềm hai chái, cây cau nhỏ ở mép hiên (trong đường bao) | mái thêm lớp diềm, mái bờ nóc đắp vữa | như trên; cửa bức bàn: MB §5 gỗ |
| 3 | gian giữa mái nâng, bờ nóc thẳng đắp vữa (không đầu đao: đầu đao chỉ của đình), hiên mở với hàng cột gỗ, cửa bức bàn, bàn thờ thấy qua cửa gian giữa, ăng-ten chữ V trên cột tre cạnh nhà | mái nâng ở gian giữa, có ăng-ten | MB §2 Kiến trúc: nhà; MB §2 Điện, TV (TV đen trắng, ăng-ten cột tre); CH-ERA-ACCURACY 2026-12-05 |

   Cấm ở mọi cấp (MB §3): mái cong vút, mái tôn, nhà ống bê tông, kính cường lực, chảo vệ tinh, đèn LED, biển bạt in. Nhà vẫn là nhà nông thôn, không thành biệt thự. Đàn thờ trên bàn thờ: không đồ đùa, không nhân vật trèo lên (MB §7).
8. **Khoảnh khắc nâng nhà** (art bible §2 trạng thái c, rút gọn): bấm "Nâng" → vầng sáng ấm ~3500K rọi nhà, phần còn lại của lô tối ~20% trong ≤ 1,5 s, mô hình đổi giữa khoảnh khắc (ngói bay vào, bụi vàng thóc), chạm để bỏ qua sau 0,5 s. Hợi bê mâm sang chúc mừng (hoạt cảnh, không chặn; hệ thống #14 quyết) *(guessed — tuning)*.
9. **Hiển thị:** khi đủ `cap` cho cấp kế, trên nhà hiện một biển gỗ nhỏ (cùng ngôn ngữ bong bóng của #9): sáng khi đủ cả `tien`; **xám kèm thanh tiết kiệm "x / giá"** khi còn thiếu `tien` (để người chơi biết đang dành dụm cho nhà, không chỉ biết khi tự chạm). Chưa đủ `cap` thì chạm nhà mở hộp thông tin hiện giá, cấp cần, cấp hiện tại (#29) *(guessed — UX)*.
   Nút nâng nhà **luôn hiện gợi ý số chỗ đặt đồ mở thêm** (ví dụ "Cấp 2: mở thêm 2 chỗ đặt đồ", theo bảng 6b) *(guessed — UX; orchestrator xác nhận theo D-015, chờ chủ dự án nếu muốn đổi; #29 chốt chữ và vị trí)*.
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

**F1 — Giá nâng nhà:** `house_cost[n] = round_half_up(H0 * g_nha^(n-2))`, n ∈ {2, 3} (cùng quy tắc làm tròn với `cap-va-mo-o.md`; sim đã dùng half-up).

| Biến | Ý nghĩa | Khoảng | Mặc định |
|---|---|---|---|
| `H0` | giá nâng lên cấp 2 | 600–3000 | 1.200 *(guessed — tuning)* |
| `g_nha` | hệ số giá cấp 3 so với cấp 2 | 1,6–3,0 | 2,5 *(guessed — tuning; nhà đắt hơn công trình thường, `g_cost` = 1,6 của `tien-va-exp.md`)* |
| `n` | cấp nhà đích | 2 hoặc 3 | — |

Ví dụ: `house_cost[2]` = 1.200; `house_cost[3]` = round_half_up(1.200 × 2,5) = **3.000**. Tổng 4.200 `tien`. Ở biên: `H0` = 600 và `g_nha` = 1,6 cho tổng 1.560; `H0` = 3.000 và `g_nha` = 3,0 cho tổng 12.000 (lv3 = 9.000, vượt hố mở ô 5.345); khoảng giá trị chưa được mô phỏng ngoài điểm mặc định, chạy lại sim trước khi đổi.

**F2 — Cổng cấp:** `house_cap[2]` = 7, `house_cap[3]` = 12 *(guessed — tuning)*. **Cổng cấp chỉ là sàn an toàn, không phải nhịp:** mô phỏng đạt cấp 7 ở phút 8 và cấp 12 ở phút 27, còn nhà lv2 mua ở phút 24 (hoặc 12 nếu dành dụm) và lv3 ở phút 45–46 (hoặc 32), tức **giá** (`tien`) mới là thứ quyết định nhịp; người chơi hiếm khi gặp "Cần cấp N". Muốn cổng có tác dụng thật thì phải chỉnh giá hoặc cổng (câu hỏi cho chủ dự án, Open Questions 6). Ràng buộc tạm: `house_cap[2]` ≥ 6, `house_cap[3]` ≥ 10 chỉ để nhà không tranh vốn với mở ô đầu bài.

**Mô phỏng** (`design/balance/sim_m1_economy.py`, người chơi tham lam, thẻ miễn, thu ngay; chạy `python3 -I design/balance/sim_m1_economy.py none|last|first|reserve`):

| Chính sách | Nhà lv2 | Nhà lv3 | Cấp 7 | Cấp 15 | Đủ 12 ô | `tien` dư ở phút 60 |
|---|---|---|---|---|---|---|
| Không có nhà (D-011 cũ) | không | không | 8,0 | 53,0 | 31,5 | 19.519 |
| `last`: nhà mua **cuối** (chỉ khi không còn gì khác mua được) | phút 42 | phút 45 | 8,0 | 53,0 | 31,5 | 15.319 |
| `first`: nhà mua khi đủ `tien` **sau khi** các khoản khác đã mua (hiếm khi còn đủ) | phút 24 | phút 46 | 8,0 | 54,3 | 33,0 | 13.860 |
| `reserve`: từ khi đủ `cap`, **dừng mọi khoản khác** để dành tiền cho nhà | phút 12 | phút 32,5 | 8,0 | 61,2 | 42,0 | 8.204 (cấp 14) |

Nhà thêm 4.200 `tien` vào hố tiêu (13.069 → 17.269 với mỗi công trình một bản). `last` và `first` chênh ≤ 1,3 phút ở cấp 15; `reserve` là kiểu chơi cực đoan (ưu tiên nhà trước hết) và làm cấp 15 trễ 8 phút (61,2, vẫn trong +3% mục tiêu 59 phút) và đủ 12 ô trễ 10 phút. Không chính sách nào làm cấp 15 vượt ±25% mục tiêu. Hạn chế: người chơi tham lam, luôn có mặt, chưa mô phỏng gói vắng mặt; "không có đáp án thống trị" mới chỉ được thử ở bốn chính sách này.

## Edge Cases

- **Đủ `tien` nhưng thiếu `cap`:** nút xám, hiện "Cần cấp N". Ngược lại đủ `cap` thiếu `tien`: hiện còn thiếu bao nhiêu. Không âm thanh lỗi, không phạt.
- **Tiền đúng bằng giá:** nâng được, `tien` về 0.
- **Chạm "Nâng" hai lần nhanh:** chỉ trừ một lần, chỉ lên một cấp (khoá nhập, idempotent theo `house_lv` hiện tại).
- **Thoát app giữa lúc nâng:** giao dịch nguyên tử; hoặc đã trừ `tien` và `house_lv` đã tăng, hoặc chưa trừ gì; hoạt cảnh không lặp lại khi mở app, nhà hiện đúng cấp đã lưu.
- **Lên nhiều cấp cùng lúc** (exp lớn): `cap` đủ cho cả hai mốc không nâng nhà tự động; mỗi lần nâng là một hành động của người chơi.
- **Đã lv3:** không có nút nâng, hộp thông tin hiện "Đã đủ cấp" (giọng ấm, không chê).
- **Lô cũ thiếu `house_lv` trong lưu:** đọc là 1; không bao giờ giảm cấp đã lưu. `house_lv` ngoài 1–3 hoặc không phải số nguyên: kẹp về 1–3 (giá trị không hợp lệ không bao giờ làm mất cờ điểm đặt đã bật). M2: ví và `house_lv` thuộc server; client chỉ hiển thị (cùng nguyên tắc `tien-va-exp.md`).
- **Danh mục đổi `house_cost` hoặc `house_cap` ở bản sau:** cấp đã mua giữ nguyên, không hoàn, không thu thêm.
- **Điểm đặt đã có vật:** nâng nhà không làm vật rời điểm đặt (vị trí 15 điểm không đổi); vật cũ vẫn đúng chỗ trên mô hình mới. Điểm đã mở không bao giờ đóng lại vì cờ `open` được lưu (quy tắc 6b), kể cả khi bản sau đổi `unlock_house_lv`. Mô hình mới phải khớp toạ độ điểm đặt của mô hình cũ (kiểm bằng script import).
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
2. **Given** `house_lv` = 1, `cap` = `house_cap[2]` − 1, `tien` = 99.999, **when** mở hộp nhà, **then** nút "Nâng" xám và hiện "Cần cấp `house_cap[2]`" (mặc định 7); `tien` và `house_lv` không đổi.
3. **Given** `house_lv` = 1, `cap` = `house_cap[2]`, `tien` = `house_cost[2]` − 1, **when** bấm "Nâng", **then** bị từ chối, hiện thiếu 1 `tien`; **when** `tien` = `house_cost[2]` (mặc định 1.200) và bấm "Nâng", **then** `tien` = 0, `house_lv` = 2, phát `house_upgraded(2)` đúng một lần.
4. **Given** `house_lv` = 2, `cap` = `house_cap[3]` − 1, `tien` = `house_cost[3]`, **when** kiểm, **then** không nâng được (thiếu cấp); **when** `cap` = `house_cap[3]` và bấm "Nâng", **then** `tien` = 0, `house_lv` = 3. (Mặc định 11 → 12 và 3.000.)
4b. **Given** `house_lv` = 1 và `cap` ≥ `house_cap[3]`, **then** chỉ nâng được lên lv2 (không nhảy cấp).
5. **Given** `house_lv` = 3, **when** mở hộp nhà, **then** không có nút "Nâng" và hiện "Đã đủ cấp".
6. **Given** bấm "Nâng" hai lần trong 0,3 s, **then** chỉ trừ một lần, `house_lv` tăng đúng một cấp.
7. **Given** ghi lưu bị ngắt tại một điểm chèn lỗi (trước ghi, sau ghi) lúc bấm "Nâng", **when** mở lại, **then** `tien`, `house_lv` và cờ điểm đặt nhất quán (cả ba áp dụng hoặc cả ba không); hoạt cảnh không lặp lại.
8. **Given** bất kỳ `house_lv`, **when** so vị trí 12 ô và 15 điểm đặt, **then** giống hệt lv1 (script so sánh toạ độ mô hình lv1/lv2/lv3 và dữ liệu lô). **8b. Given** ba mô hình nhà, **then** mọi chi tiết nằm trong đường bao chung của quy tắc 2, không có chi tiết nào trong vùng trống quanh một điểm đặt hay đè lối vào, và 15 điểm đều nhìn thấy được từ camera mặc định (script va chạm và ảnh chụp kiểm).
9. **Given** `sk_hien_1` có vật (vật giả trong test: M1 chưa có vật thật) và nhà lên lv2, **then** vật vẫn ở `sk_hien_1`.
9b. **Given** `house_lv` = 1, **when** đếm điểm đặt dùng được, **then** đúng 11; sau nâng lv2 đúng 13 (thêm `sk_hien_2`, `sk_nha_3`); sau lv3 đúng 15. **Given** `house_lv` = 1, **when** lắp vật vào `sk_nha_3`, **then** bị từ chối và vật không rời kho.
10. **Given** ba mô hình nhà đã import, **then** mỗi mô hình ≤ 6.000 / 8.000 / 10.000 tam giác LOD0, texture 1024, ≤ 2 vật liệu, đủ 3 mức LOD (script kiểm import theo ADR-0003).
11. **Given** ba ảnh chụp màn hình nhà lv1–lv3, **when** review CH-ERA-ACCURACY, **then** không có mục trong danh sách negatives của MB §3 (mái tôn, nhà ống, mái cong vút, chảo vệ tinh, LED).
12. **Given** `house_lv` = 3, **then** nhà không đổi `tien/s` hay `exp/s` so với lv1 (test: sản lượng công trình không phụ thuộc `house_lv`); tác dụng duy nhất của cấp nhà ở M1 là số điểm đặt dùng được (9b).
13. **Given** chạy `python3 -I design/balance/sim_m1_economy.py <policy>` với `last`, `first` và `reserve` (script cân bằng, không phải test chơi), **then** dict in ra có khoá `'house3'` ≤ 3.600 s và thời điểm cấp 15 trong khoảng 44–74 phút (±25% của 59,2).
14. **Given** người chơi khác (M2) chạm nhà, **then** không có thao tác nâng. **Given** `house_lv` = 1 và `cap`, `tien` đủ, **when** bấm "Nâng", **then** hoạt cảnh ≤ 1,5 s, phần còn lại của lô tối ~20% và chạm bỏ qua được sau 0,5 s (cùng ngưỡng AC 8 của `cap-va-mo-o.md`).
15. **Given** `house_lv` ghi 0, 4 hoặc 2,5, **when** nạp, **then** đọc thành giá trị kẹp trong 1–3 và cờ điểm đặt đã bật không tắt.

## Open Questions

1. ~~Nhà có tác dụng gì~~: đã chốt D-014, mỗi cấp mở thêm điểm đặt trang trí (hiên, trong nhà), không đổi sản lượng. Số điểm mỗi cấp (11/13/15) là *(guessed)*. Hệ thống trang trí nhà (kho đồ, cửa hàng) cần GDD riêng ở M2.
2. `H0` 1.200, `g_nha` 2,5, `house_cap` 7 và 12 là số giả định; chốt bằng playtest (cùng `cap-va-mo-o.md` F3).
3. Mua nhà có hiển thị bằng thẻ lịch bloc hay biển gỗ ngay trên nhà? (UX #29 quyết; GDD này mô tả biển gỗ.)
4. Đổi màu tường (vàng, ngà, xanh lơ; art bible §6) là hệ thống riêng, chưa có GDD; M1a chỉ làm màu vàng. Đây cũng là cách rẻ để nhà có thêm tiến bộ nhìn thấy sau lv3 (sau phút ~46 nhà không còn gì để nâng cho đến M2).
5. **M1 không có vật để đặt** (roadmap xếp cửa hàng và đồ trang trí vào M2, `production/roadmap.md` dòng 114), nên "mở thêm chỗ đặt đồ" là lời hứa chưa có phần thưởng ở M1. **Chủ dự án quyết:** (a) M1 tặng vài vật nhà, mỗi điểm vừa mở một vật; (b) ẩn dòng gợi ý đến khi có #22; (c) giữ gợi ý, AC dùng vật giả. Hiện đang theo (c) tạm.
6. **Cổng cấp gần như không bao giờ ràng buộc** (giá mới là nhịp). Giữ như sàn an toàn, bỏ cổng, hay chỉnh giá và cổng để cả hai cùng có tác dụng? Chủ dự án quyết cùng lúc với số 11/13/15.
7. Mỗi nâng nhà thêm tối đa 2 điểm (36% tổng) và 4.200 `tien` mua 4 chỗ; 8 trong 11 điểm cấp 1 là sân và lối không liên quan nhà. Có muốn một mốc nhỏ không tốn `tien` (quét vôi mới) giữa lv2 và lv3 không? (Phải *thêm vào*, không thay D-013.)
