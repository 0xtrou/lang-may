# scenes-v2: demo 10 giây "xây nhà trên khu đất 12 ô" (2026-12-05)

Animatic dựng từ ảnh AI, **không phải game 3D thật**.

| File | Nguồn | Ghi chú |
|---|---|---|
| `base_v1_3plots.png` | `gen` (prompt cũ, 3 ô) | Bị thay vì thiếu ô; giữ để so sánh |
| `base.png` | `gen` từ `base.txt` | Chủ dự án duyệt. 12 ô theo `design/concept/layout-plan.md` |
| `withchar.png` | `edit` base + `withchar.txt` | Nghé nông dân trên lối vào, cắt làm sprite |
| `upgraded.png` | `edit` base + `upgraded.txt` | 3 ô có công trình minh hoạ (máy tuốt lúa, cây bưởi, chuồng gà). Nghé đứng ở sân thay vì ở ruộng như prompt; nghé không mặc áo, khác `withchar` |
| `sunset.png` | `edit` upgraded + `sunset.txt` | Hoàng hôn |
| `icons.png` | `gen` từ `icons.txt` | Ảnh 3 thẻ |
| `neighborhood.png` | `gen` từ `neighborhood.txt` | Bản đồ xóm thế giới mở (concept) |
| `contact.jpg` | `render.py --sheet` | 8 khung hình của video |
| `../video/lang_may_v2_10s.mp4` | `render.py storyboard.json` + ffmpeg crf 24 | Video demo |

Model ảnh: `codex/gpt-image-2.6-sunburst` qua Solo Engineer API (`gen.py`).

## CH-ERA-ACCURACY: self-checked (solo)
- **NOT ASSESSED** so với material bible: `design/material/material-bible.md` chưa có. Chỉ kiểm theo luật trong `CLAUDE.md`.
- Không thấy đồ sai thời đại: ăng-ten TV trên cột tre, xe đạp nam, xe máy kiểu Cub, loa phát thanh trên cột, sân gạch phơi thóc, máy tuốt lúa đạp chân. Không có ô tô, smartphone, nhà kiểu 2010.
- **Cần sửa trong `neighborhood.png`:** có cư dân là **thỏ**. Lịch Việt dùng Mão là **mèo**, không có thỏ. Gen lại hoặc ghi chú trước khi dùng ngoài nội bộ.
- `neighborhood.png`: các ô trong lô nhà người chơi đã trồng rau, không phải ô trống như layout plan.

## Video 20 giây (2026-12-05)
| File | Nguồn | Ghi chú |
|---|---|---|
| `neighborhood_v2.png` | `edit` neighborhood + `neighborhood_fix.txt` | Thay thỏ bằng con giáp (mèo, rồng, rắn, khỉ, hổ, chó, lợn...); lô nhà người chơi có 12 ô, 1 ruộng. Ảnh ra 1672x941 (model tự đổi cỡ) |
| `storyboard_20s_part1.json` | bản sao `storyboard.json`, bỏ tiêu đề cuối | 10 giây đầu: khu đất nhà mình |
| `map_storyboard.json`, `render_map.py` | script mới | 10 giây sau: từ lô nhà lùi ra cả xóm, nhãn "Nhà của bạn", "Lô trống · mua sau", địa danh, tên người chơi online |
| `../video/lang_may_v2_20s.mp4` | ghép hai nửa, ffmpeg crf 24 | Video 20 giây |

Dựng lại: chạy `render.py storyboard_20s_part1.json`, lấy khung cuối làm `part1_last.jpg` (`ffmpeg -sseof -0.05 -i part1.mp4 -frames:v 1 part1_last.jpg`), chạy `render_map.py map_storyboard.json`, rồi ghép `part1.mp4` + `part2.mp4`.

CH-ERA (self-checked, solo): `neighborhood_v2.png` không còn thỏ. Còn trâu thật gặm cỏ ngoài đồng, có thể lẫn với Sửu là cư dân; chờ quyết định về vật nuôi. So với material bible: NOT ASSESSED (chưa có file).

## Sửa Sửu (2026-12-05, roadmap M1a)
| File | Nguồn | Ghi chú |
|---|---|---|
| `upgraded_v2.png` | `edit` `upgraded.png` + prompt "ONLY CHANGE" (Sửu đứng hai chân, áo cánh nâu, quần sẫm, nón lá, liềm) | Giữ nguyên `upgraded.png` để so sánh. Sửu giờ đứng hai chân, mặc áo; bố cục 12 ô và công trình giữ nguyên. Ảnh vẫn chứa máy tuốt lúa đạp chân (NOT ASSESSED ở CH-ERA, chưa có nguồn): **chưa qua CH-ERA trên ảnh, chưa dùng trong demo hay artifact**. `sunset.png` và video v1/v2 vẫn dựng từ `upgraded.png` cũ (Sửu bốn chân) và chưa dựng lại. |
