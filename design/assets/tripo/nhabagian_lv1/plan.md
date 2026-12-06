# Nhà ba gian lv1: thử Tripo để làm nhanh hơn (kế hoạch, chưa chạy)

Trạng thái: **chờ chủ dự án duyệt credit** (CLAUDE.md quy tắc 4). Chưa gọi Tripo lần nào.
Phạm vi D-021/D-023 chỉ cho Tripo **từng phần** sau 4 vòng Forma hỏng; dựng hoặc vẽ texture cả nhà
bằng Tripo cần một mục D-xxx mới khi chủ dự án đồng ý.

## 1. Vì sao một model mất hơn 4 giờ

- 26 vòng Forma. Phần lớn vòng sửa một giả thuyết đoán (độ nghiêng, kích cỡ ngói, hình viên ngói),
  rồi chờ render và review mới biết sai.
- Số đếm (hàng ngói, cột gạch nền, bậc) và độ sâu (hiên, chân cột, cửa lùi) chỉ được đo sau khi
  dựng xong, nên mỗi chỗ sai tốn một vòng.
- Texture (vân ngói, bóng hiên trên cửa) là phần còn hỏng nhiều nhất ở r26 và là phần Forma
  khó nhất: vẽ bằng thủ tục, không có tay hoạ sĩ.

## 2. Tripo nhận được "cấu hình cụ thể" tới đâu

Tripo chỉ nhận **ảnh** hoặc **chữ**, không nhận số (7 hàng ngói, 19 viên một hàng, hiên sâu 1,08
cánh cửa). Prompt chữ có số không được Tripo tuân chính xác: nó giỏi texture vẽ tay và chi tiết
hữu cơ, yếu ở số đếm và đường thẳng.

Cách đưa cấu hình cho Tripo là đưa **hình học đã mang cấu hình đó**: model Forma r26 đã qua các
test số đếm và độ sâu (`design/assets/qa/struct_nhabagian_lv1.qa.json`). Tripo chỉ vẽ lại texture
theo concept (hướng T2).

## 3. Ba hướng thử (mỗi hướng một idempotency_key cố định, không thử lại miễn phí)

| | Hướng | Gọi Tripo | Đầu vào | Giữ được | Rủi ro |
|---|---|---|---|---|---|
| T1 | Tripo tự dựng cả nhà | `image_to_model`, họ HD `v3.5-20261108`, texture chi tiết, tam giác, không đặt face_limit thấp (D-024) | `input_concept_square.png` (concept đệm vuông, nền giữ nguyên) | Texture vẽ tay giống concept | Số hàng ngói, cột, cửa sai; mặt sau đoán bừa; mái méo |
| T2 (đề xuất) | Lai: hình Forma, texture Tripo | `create_model_upload_grant` → `import_model` (GLB r26, 4,27 MB) → `texture_model` với concept làm ảnh tham chiếu | GLB r26 + concept | Toàn bộ số đếm và độ sâu đã qua test | Texture có thể lệch theo UV của Forma; viên ngói nhỏ bị vẽ nhoè |
| T3 | Nhiều góc | `generate_multiview_images` từ concept → `multiview_to_model` HD | concept | Mặt bên và sau hợp lý hơn T1 | Hai bước, ảnh góc phụ có thể lệch thời kỳ |

Khoảng 5–6 lượt gọi tốn credit. MCP không trả số credit, nên chỉ ghi số lượt.

## 4. Chấm điểm (giống nhau cho cả ba)

1. Gỡ meshopt (`kit/tripo_unmeshopt.mjs`), đặt pivot đáy giữa, xoay theo `yaw_root`.
2. Render bằng viewer chuẩn, chạy `review_asset.py` (IoU, tỉ lệ, màu Lab, texture fine/coarse).
3. Chạy `qa_asset.py struct_nhabagian_lv1.qa.json --report …`. T1 và T3 không có tên node như
   Forma, nên các test số đếm sẽ ra NOT ASSESSED; đếm hàng ngói bằng ảnh, ghi vào
   `measurements.json`.
4. Bảng so ba hướng với r26, ảnh ghép, gửi chủ dự án.

## 5. Tăng tốc không cần credit (áp dụng ngay)

- Viết test QA trước khi dựng (đã có `qa_asset.py`, SKILL §1b).
- Đếm phần lặp và đo độ sâu trên concept trước vòng 1, ghi vào file test.
- Mỗi vòng sửa nhiều mục cùng lúc theo bảng QA, không một giả thuyết mỗi vòng.
- Thử nghiệm một yếu tố bằng ảnh cắt nhỏ (crop) thay vì dựng lại cả nhà.
