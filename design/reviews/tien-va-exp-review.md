# Design Review: Tiền và exp (#8)

Ngày: 2026-12-05 · Chế độ: solo, workflow `minimal` · Specialists: không (solo) · Re-review: không
Tài liệu: `design/gdd/tien-va-exp.md` · Đã đối chiếu: `cap-va-mo-o.md`, `san-xuat-idle.md`, `thu-nhap-vang-mat.md`, `danh-muc-cong-trinh.md`, balance-check, D-011

## Completeness
5/5 mục chuẩn + Formulas (hệ này định nghĩa số: bắt buộc, có biến, khoảng, mẫu). Thiếu Player Fantasy, Tuning Knobs (tư vấn; khoảng an toàn đã nằm trong bảng biến).

## Dependency graph
✓ cap, san-xuat, thu-nhap, danh-muc. ✗ #1 lưu trữ, #22, #27, #29, #31, #33 chưa có GDD (M2 trở đi hoặc chưa viết).

## Kiểm công thức (tính lại bằng tay)
`exp_to_next` = 12, 19, 29, 45, 69, 107, 166, 258, 400, 620, 961, 1489, 2308, 3577; tổng 10.060 ✓. `cum_exp(4)` = 60, `cum_exp(5)` = 105 ✓. Giá mở ô `60×1,45^(k−2)`: tổng 5.345 ✓. Hoàn vốn nâng ruộng lúa 16 phút ✓.

## Required before implementation (đã sửa trong lượt này)
1. **Số lỗi thời sau balance-check.** AC "nhận 100 exp ở cấp 1 → cấp 4 (`cum_exp(4)`=78 ≤ 100 < 160)" dùng số cũ; đúng là 60 ≤ 100 < 105. Đã sửa. Kết luận (cấp 4) vẫn đúng.
2. **Đoạn "Cân đối nguồn–hố" dùng bảng cũ**: tổng hố ~59.000, tổng mở ô 43.733 (F4 cũ, `U0`=150), 15.518 exp. Đã tính lại từ bảng hiện hành: hố hữu hạn mỗi loại một bản = 5.345 (mở ô) + 7.724 (nâng) = 13.069 `tien` nếu thẻ miễn (cộng 1.710 nếu dựng phải trả); tổng exp 10.060. F4 cũ ghi rõ bỏ.
3. **Mâu thuẫn sự kiện lên cấp với #10.** #8 phát một `LevelUp(L_cu, L_moi)` cho nhiều cấp; #10 và AC 3 của #10 đòi nhiều `level_up` riêng. Đã định nghĩa: #8 phát một, #10 tách thành từng cấp (sửa quy tắc 5 ở #8 và quy tắc 2 ở #10).
4. **Mô hình lưu exp không thống nhất.** #8: lưu `exp_total`, cấp suy ra. #10: `exp_cur` trừ dần. Đã chốt: lưu `exp_total`, `exp_cur` chỉ để hiển thị, `cap` không giảm khi đổi hằng số.

## Recommended
1. F2 chỉ khớp ruộng lúa (`ruong_mau` lv3: F2 cho 65, bảng cho 60). Đã ghi bảng danh mục là nguồn chính thức; cân nhắc bỏ F2 hoặc đổi thành "hướng dẫn" khi thêm công trình mới.
2. Trần hiển thị 999.999.999 và AC "kiểm tay" cho icon tiền không có AC đo được; thêm checklist MB §3 cho icon (đã đưa vào spec icon tiền).
3. Open Question thứ ba (thẻ có miễn `tien`): cần chủ dự án (câu hỏi 2 trong báo cáo tổng).
4. Hố tiêu sau khi mua hết (D-011): chủ dự án đã chấp nhận ở M1; giữ trong Open Questions cho M2.

## Verdict: APPROVED (kèm concerns)
Công thức đúng và nhất quán sau khi sửa số cũ. Còn một câu hỏi cân bằng chờ chủ dự án.
Scope signal: M (producer kiểm lại).
