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
