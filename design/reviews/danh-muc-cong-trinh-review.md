# Design Review: Danh mục công trình và vật phẩm (#3)

Ngày: 2026-12-05 · Chế độ: solo, workflow `minimal` · Specialists: không (solo) · Re-review: không
Tài liệu: `design/gdd/danh-muc-cong-trinh.md` · Đã đối chiếu: `tien-va-exp.md`, `san-xuat-idle.md`, `cap-va-mo-o.md`, `the-chon-1-trong-3.md`, `lo-nha-va-o-dat.md`, balance-check 2026-12-05, `material-bible.md` §2–§3, D-008, D-009, D-011

## Completeness
5/5 mục chuẩn. Thiếu Player Fantasy, Tuning Knobs (tư vấn). Formulas nằm ở #8 (F2, F3); doc này giữ bảng số chính thức. Đã thêm #8 vào Dependencies hai chiều.

## Dependency graph
✓ lo-nha, san-xuat, cap-va-mo-o, the-chon, tien-va-exp có file. ✗ #14 NPC, #22 Cửa hàng, #5 Bản địa hoá chưa có GDD.

## Registry / số liệu
Đã tự kiểm lại bảng Data: hoàn vốn cấp 1 của 7 công trình = 8,75–9,06 phút (khớp `payback_min[1]` = 9); đơn điệu theo cấp; id duy nhất, snake_case; mỗi nhóm ≥ 2 công trình. Không đổi số nào do balance-check đặt (`cost_tien`, `output_*`, `cycle_s`).

## Required before implementation (đã sửa trong lượt này)
1. **Bộ thẻ đầu không thể thoả luật của #12.** `the-chon-1-trong-3.md` quy tắc 11 và AC 4 (kịch bản E0: Thân dựng máy đầu tiên) đòi 3 thẻ BUILD thuộc 3 nhóm, có `may_moc`, ở `cap` 2. Với `may_tuot_dap_chan.unlock_cap` = 3, ở `cap` 2 chỉ có `ruong_lua` (bản thứ hai) và `gian_muop`: hai nhóm, không có máy. **Đã sửa:** `unlock_cap` của `may_tuot_dap_chan` 3 → 2 (giá trị `guessed`, không phải quyết định chủ dự án). Chạy lại `sim_m1_economy.py` chỉ với thay đổi này: cấp 7 ở phút 8,0 (trước 7,0), cấp 10 ở 17,0, cấp 15 ở 53 (trước 56), đủ 12 ô ở 31,5 (trước 33). Hệ quả tốt: mọi cấp 2–15 nằm trong −25% mục tiêu F3 (trước đổi, cấp 5 lệch −26% và cấp 7 lệch −29%, tức fail AC 11 của #10; sau đổi lệch lớn nhất −22%). **Cần chủ dự án xác nhận** (câu hỏi 1); hoàn lại thì phải sửa quy tắc 11 của #12.
2. **AC 3 sai và vô nghĩa.** Viết cho `cap` = 1 (lúc đó chưa có ô trống, không có thẻ) và nói `ruong_lua` không xuất hiện, trái D-008 (`max_copies` 4). Đã viết lại cho `cap` = 2: ba ứng viên và danh sách loại trừ rõ.
3. **Thiếu trường dữ liệu.** `max_copies` và `stack_max` được dùng nhưng không có trong danh sách trường (quy tắc 2). Đã thêm.
4. **Edge case "không đủ tien" mâu thuẫn thẻ miễn phí.** Đã giới hạn cho đường trả `tien` trực tiếp.
5. **Open Question 2 lỗi thời** (Tuất, D-009). Đã đánh dấu giải xong.

## Recommended
1. `may_tuot_dap_chan`: bảng era ghi "nguồn chưa có" (`[unsourced]` ở MB §2). Cần `/cultural-historian` tìm nguồn trước khi chốt hình ở asset-spec; spec M1a đã gắn cờ này.
2. Open Question 3 (gà là chim, "bốn chân"): MB §2 Vật nuôi nói thú không áo, không nói; chấp nhận gà. Asset spec đã làm theo đề xuất; art-director xác nhận khi có concept.
3. Open Question 5 (cối xay quay tay hay trâu kéo): spec chọn cối xay tay/cối gỗ quay tay không trâu (MB đòi không động cơ) để tránh thêm trâu vào ô; chủ dự án đổi thì chỉ thêm một vật nuôi.
4. Open Question 4: `ao_ca` nằm nhóm `chuong_trai` để Tuất phụ trách (D-009 ghi "chuồng trại"); đề xuất đóng câu hỏi, giữ nguyên.
5. AC 5 ("Tuất làm việc ở đó") chỉ kiểm bằng quan sát; nên viết lại thành "NPC `supervisor` của công trình có animation làm việc trong ≤ 2 s sau khi công trình dựng xong" khi có GDD #14.

## Verdict: APPROVED (kèm concerns)
Danh mục đủ để làm asset-spec: 8 công trình, 4 nhóm, 3 cấp, kích thước ô cố định. Hai việc cần chủ dự án: xác nhận `unlock_cap` của máy tuốt, và mọi `unlock_cap` còn lại vẫn là giả định.
Scope signal: M (producer kiểm lại).
