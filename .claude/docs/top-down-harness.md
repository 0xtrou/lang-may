# Harness làm game từ trên xuống (top-down)

Harness này chạy trên CCGS sẵn có trong `.claude/`. Nó không thêm phase hay stage mới. Nó chèn ba bước vào phase **Concept** của `workflow-catalog.yaml`, thêm một agent và một cổng duyệt. Vì vậy `/next-step`, `/gate-check` và `artifact-check.sh` thấy các bước mới mà không cần sửa script.

**Thứ tự:** nghiên cứu → thể loại → phong cách → chất liệu → cốt truyện → hệ thống → asset → sản xuất. Tầng dưới chỉ được viết khi tầng trên đã có file.

## Các tầng

| # | Tầng | Lệnh | File ra | Cổng duyệt | Mới hay có sẵn |
|---|---|---|---|---|---|
| 1 | Nghiên cứu | `/game-research` | `design/research/research-brief.md` | Chủ dự án chọn ở §7 | **Mới** |
| 2 | Thể loại + hướng game | `/brainstorm` | `design/gdd/game-concept.md` | CD-PILLARS, AD-CONCEPT-VISUAL | Có sẵn, nay đọc research brief |
| 3 | Chất liệu (văn hoá, lịch sử) | `/material-bible` | `design/material/material-bible.md` | **CH-ERA-ACCURACY** | **Mới** |
| 4 | Phong cách | `/art-bible` | `design/art/art-bible.md` | AD-ART-BIBLE | Có sẵn, nay phải dẫn material bible |
| 5 | Cốt truyện | `/story-bible` | `design/narrative/story-bible.md` | CH-ERA-ACCURACY, ND-CONSISTENCY, CD-NARRATIVE | **Mới** |
| 6 | Hệ thống | `/map-systems`, `/design-system` | `design/gdd/systems-index.md`, GDD | CD-SYSTEMS, TD-SYSTEM-BOUNDARY | Có sẵn; phải phủ §7 của story bible |
| 7 | Asset | `/asset-spec`, `lang-may-scene-video` | spec, ảnh, video, `NOTES.md` mỗi vụ | AD-VISUAL, **CH-ERA-ACCURACY** | Có sẵn, đã nối cổng |
| 8 | Sản xuất | `/create-epics` → `/dev-story` | code, build | các cổng TD, LP, QL | Có sẵn |

Thứ tự trong catalog: game-research → brainstorm → game-concept → engine-setup → design-review-concept → material-bible → art-bible → story-bible → map-systems.

## Thành phần mới

- Skill: `.claude/skills/game-research/`, `.claude/skills/material-bible/`, `.claude/skills/story-bible/`.
- Mẫu: `.claude/docs/templates/research-brief.md`, `material-bible.md`, `story-bible.md`.
- Agent: `.claude/agents/cultural-historian.md`. Ưu tiên nguồn bảo tàng, di sản, cơ quan văn hoá. Mỗi khẳng định có nguồn hoặc ghi `[unsourced]`.
- Cổng: `.claude/docs/director-gates/ch-era-accuracy.md`. Kết quả: REJECT / CONCERNS / NOT ASSESSED / APPROVE. Phần nào không kiểm được thì ghi NOT ASSESSED kèm lý do, không bao giờ coi là đạt. Ở chế độ `solo`, skill tự kiểm theo checklist và ghi rõ "self-checked (solo)".
- Sửa nhỏ ở skill có sẵn: `brainstorm` đọc research brief; `art-bible` dẫn material bible; `asset-spec` đưa danh sách dễ sai vào prompt và chạy cổng trước khi gen trả phí; `lang-may-scene-video` duyệt một ảnh mẫu trước khi gen cả bộ, chạy cổng, ghi `NOTES.md`.

## Quy tắc vận hành

- **Giữ tài liệu ngắn.** CCGS tự đo: bản viết 30 tài liệu trước khi code bị xếp cuối trong playtest. Mỗi tầng ở đây nên khoảng một trang bảng, không viết văn dài.
- **Quyết định của chủ dự án là dòng `owner`** trong material bible, đã khoá. Agent thấy nguồn khác thì báo, không tự sửa.
- **AI chỉ gắn cờ**, người duyệt lịch sử thật quyết định trước khi phát hành.
- Vẫn theo `CLAUDE.md`: hỏi trước khi tiêu credit Tripo, ElevenLabs; không tạo `assets/` ở gốc repo.

## Đã mượn từ đâu (khảo sát 2026-12-05)

| Nguồn | Giấy phép | Mượn |
|---|---|---|
| Claude Code Game Studios (Donchitos) | MIT | Xương sống: catalog YAML, kiểm file, cổng theo file định nghĩa |
| awesome-gamedev-agent-skills, `create-game-assets` | Apache-2.0 | Ý tưởng: duyệt một ảnh mẫu trước, gen cả bộ sau, ghi nguồn gốc từng file |
| speckit-preset-game-narrative-writing, `speckit.research` | MIT | Ý tưởng: gắn cờ khẳng định không có nguồn (`[unsourced]`) |
| BMad Game Dev Studio | MIT | Chưa mượn; template thể loại Adventure, Puzzle có thể làm checklist sau |

Chỉ mượn ý tưởng, không chép mã hay văn bản.

## Chưa làm (đề xuất tiếp)

- Cổng **đọc được vật ẩn trên điện thoại**: một agent chỉ nhìn ảnh cảnh và đoán vật cần tìm (ý từ `gating-intent-legibility` của abagames).
- Cổng **phong cách tự động**: chấm ảnh gen so với ảnh sơn mài đã duyệt (bảng màu son, then, vàng; độ tối).
- Chạy thật `/material-bible` để `cultural-historian` bổ sung nguồn cho trang phục dân thường và triều đình.
