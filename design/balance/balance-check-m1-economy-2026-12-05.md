# Balance Check: Kinh tế M1 (2026-12-05)

## Data Sources Analyzed
- `design/gdd/danh-muc-cong-trinh.md` (bảng Data; không có `assets/data/`, không có registry)
- `design/gdd/tien-va-exp.md` F1–F4, `san-xuat-idle.md` F5–F7, `thu-nhap-vang-mat.md` F8, `cap-va-mo-o.md` F1–F3, `the-chon-1-trong-3.md` (thẻ dựng miễn phí)
- Mô phỏng: `design/balance/sim_m1_economy.py` (người chơi tham lam, luôn có mặt, thu ngay; không tính thu nhập vắng mặt)

## Health Summary: CRITICAL ISSUES → sau khi sửa: CONCERNS
Lỗi CRITICAL: tiền không còn chỗ tiêu khi mọi công trình đã max (~60–70 phút). Chủ dự án chấp nhận cho M1 (D-011); chỗ tiêu là cửa hàng ở M2.

## Outliers Detected (trước khi sửa)
| Giá trị | Mục tiêu (cap-va-mo-o F3) | Thực tế | Vấn đề |
|---|---|---|---|
| Thời điểm đạt cấp 7 | ~9,9 phút | 4,0 phút | `g_e` 1,30 quá thấp |
| Thời điểm đạt cấp 15 | ~59 phút | 15,3 phút | như trên |
| Hoàn vốn nâng cấp lv2 (trừ ruộng lúa) | 8–20 phút | 42–107 phút | `g_cost` 2,0 và giá cấp 1 cao |
| Hoàn vốn cấp 1 (vườn chuối, cối xay, ao cá) | 8–20 phút | 22–33 phút | giá cao |

## Degenerate Strategies Found
- Chỉ nâng ruộng lúa (hoàn vốn 8 phút, so với 42–107 phút của các nâng cấp khác). Đã sửa.
- Tích tiền vô hạn sau khi max mọi thứ. Chấp nhận cho M1 (D-011).

## Fixes applied
- `cap-va-mo-o.md` F1: `g_e` 1,30 → **1,55** (tổng 10.060 exp tới cấp 15).
- `tien-va-exp.md` F3: `g_cost` 2,0 → **1,6**; `payback_min[1]` 10 → **9**.
- `danh-muc-cong-trinh.md`: cân lại toàn bộ cột `cost_tien`; ruộng lúa lv2/lv3 = 240/384.

## Progression Analysis (sau khi sửa)
| Mốc | Mục tiêu | Mô phỏng | Lệch |
|---|---|---|---|
| Cấp 7 | 9,9 phút | 7,0 | −29% (ngoài ±25% của AC 11 cap-va-mo-o; chấp nhận được, cần playtest) |
| Cấp 10 | 20,8 phút | 17,0 | −18% |
| Cấp 15 | 59 phút | 56,0 | −5% |
| Đủ 12 ô | — | 33 phút | — |
Hoàn vốn: cấp 1 ~9 phút mọi công trình; nâng cấp 16–23 phút.

## Values That Need Attention
- Cấp 7 hơi sớm (sau addendum D-013: phút 8,0, lệch −19%): nếu playtest thấy vội, nâng `E0` lên 14 hoặc `T0`.
- Thu nhập vắng mặt (~65% thu nhập ngày đầu, `eff_off`) chưa có mục tiêu số lần quay lại mỗi ngày: NOT ASSESSED.
- Mô phỏng giả định thẻ dựng miễn phí (the-chon-1-trong-3); đổi luật này phải chạy lại.
- Sản lượng (`output_*`) chưa đổi; công thức F2 (`g_out` 1,8) chỉ khớp gần đúng với bảng.

## Addendum 2026-12-05 (D-013): nhà nâng 3 cấp, máy tuốt cấp 2, thẻ miễn, `eff_off` 0,04
Chạy lại `python3 -I design/balance/sim_m1_economy.py none|last|first` (người chơi tham lam, thẻ miễn, thu ngay). Thay đổi so với báo cáo gốc: `may_tuot_dap_chan.unlock_cap` 3 → 2; thêm nhà nâng (`nang-cap-nha.md` F1: 1.200 và 3.000 `tien`, cổng cấp 7 và 12). Không đổi `g_e`, `g_cost`, `cost_tien`, `output_*`.

| Mốc | Mục tiêu | Gốc | Máy tuốt cấp 2 | + nhà (mua cuối) | + nhà (mua ngay) |
|---|---|---|---|---|---|
| Cấp 7 | 9,9 | 7,0 | 8,0 | 8,0 | 8,0 |
| Cấp 10 | 20,8 | 17,0 | 17,0 | 17,0 | 17,0 |
| Cấp 15 | 59,2 | 56,0 | 53,0 | 53,0 | 54,3 |
| Đủ 12 ô | — | 33 | 31,5 | 31,5 | 33,0 |
| Nhà lv2 / lv3 | — | — | — | phút 42 / 45 | phút 24 / 46 |

Mọi cấp 2–15 nằm trong −25% mục tiêu (lệch lớn nhất −22%, ở cấp 8). Hố tiêu hữu hạn với mỗi công trình một bản: 5.345 (ô) + 7.724 (nâng) + 4.200 (nhà) = **17.269 `tien`**; `tien` dư ở phút 60: 19.519 (không nhà), 15.319 (nhà mua cuối), 13.860 (nhà mua ngay). D-011 (hết chỗ tiêu sau ~60 phút) vẫn đúng nhưng muộn hơn một chút.
Thu nhập vắng mặt với `eff_off` 0,04: vắng 2 giờ = 259 `tien` + 120 exp, vắng 8 giờ = 518 `tien` + 120 exp (ruộng lúa lv1), ≈ 49% thu nhập ngày đầu theo mẫu ghé 3 lần + 1 đêm (mục tiêu 40–60%).
Chưa mô phỏng: gói vắng mặt (sim vẫn không tính), đường dựng trực tiếp ngoài "mua khi ô trống" (sim đã dùng), hành vi người chơi không tham lam.
