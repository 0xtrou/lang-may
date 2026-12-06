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

## 6. Prompt (tiếng Anh, Tripo hiểu tốt hơn; giữ nguyên văn khi gửi)

**T1 `image_to_model`**: ảnh `input_concept_square.png`, model `v3.5-20261108`, texture detailed, PBR, triangles, không face_limit thấp. Không cần prompt chữ.

**T2 `texture_model`** (GLB r26 import, ảnh tham chiếu concept, texture_alignment geometry):
```
Hand-painted stylized texture for a 1990s Northern Vietnamese countryside three-bay house, cozy toy-like diorama style, soft warm daylight. Roof: weathered red-orange terracotta fish-scale clay tiles (ngói mũi hài), each tile with a light top edge and a crisp dark gap under its rounded lip, thin green moss along tile edges and the eave line. Walls: warm ochre-yellow lime wash plaster, mottled and softly stained, faint pale patches, thin moss only where the wall meets the brick plinth. Columns: brown wooden posts with vertical wood grain, darker than the roof, standing on square grey stone bases with chipped edges and moss at the foot. Doors: evenly lit mid-brown wooden panel doors with raised rectangular panels and small handles. Floor and steps: red-brown square clay tiles with continuous thin light grout lines. Plinth: old red bricks with mortar joints and moss. Painterly, clean, matte, no text, no logos, no modern materials.
```

**T3 `generate_multiview_images`** từ concept, rồi `multiview_to_model` cùng cài đặt T1. Prompt cho bước multiview:
```
Same house from front, left, back and right, same style and colours: single-storey three-bay rural Vietnamese house from the 1990s, low gable roof of red terracotta fish-scale tiles, ochre lime-washed walls, front porch with four round wooden columns on stone bases, three pairs of wooden panel doors, one single door at each end bay, red brick plinth, two wide brick steps in front. Plain back wall with one small wooden window. Isolated on a plain light background, no ground, no people.
```

**Dự phòng `text_to_model`** (không giữ được số đếm, chỉ để so):
```
Cozy stylized 3D diorama model of a single-storey three-bay Northern Vietnamese countryside house from the 1990s. Low-pitched gable roof (about 26 degrees) covered with seven rows of red-orange terracotta fish-scale clay tiles with mossy edges and a tile ridge cap. Ochre-yellow lime-washed plaster walls with soft stains. Deep front porch under the eave, four round brown wooden columns on two-tier square stone bases, one wooden beam with six small corbels under the eave. Three pairs of recessed wooden panel doors in the middle bays and a single wooden door in each end bay. Raised red brick plinth with three brick courses, red clay tile porch floor, two wide brick steps at the centre. Hand-painted textures, soft warm light, isolated object, no ground, no people.
```
Tránh (negative, nếu ô nhập có): `modern house, concrete, metal roof sheets, glass windows, air conditioner, satellite dish, Chinese or Japanese curved roof, text, logo`.

## 7. Bản đặc tả hình học cho Tripo (theo test QA)

Prompt có số đo: `prompt_spec.txt` (1663 ký tự, dưới giới hạn 2000). Ảnh tham chiếu trong `refs/`:

| File | Nội dung |
|---|---|
| ref_01_concept.png | concept đệm vuông (ảnh chính cho image_to_model) |
| ref_02_bay_columns_doors.png | gian giữa: cột, đế đá, cửa kép, xà, con sơn |
| ref_03_roof_tiles.png | ngói mũi hài, rêu mép ngói |
| ref_04_gable_side_wall.png | đầu hồi trái, tường vôi, chân gạch |
| ref_05_plinth_steps_floor.png | nền gạch 3 hàng, 2 bậc, gạch hiên |
| ref_06_end_bay_door.png | gian chái phải, cửa đơn |
| ref_07_blueprint_dims.png | mặt đứng, mặt cắt, kích thước, bảng màu |

Số đo lấy từ GLB Forma r26 (đơn vị model × 4 = mét) và các test N01–N37; mái 7 hàng là đích của N03, r26 mới có 6.
