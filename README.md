<div align="center">

# ☁️ Làng Mây

**Game nông trại idle 3D kiểu sa bàn, làng quê Việt Nam những năm 199x, cư dân là 12 con giáp.**

*Trồng lúa · phơi thóc giữa đường · cúp điện cả làng xem TV · hàng xóm hát karaoke*

![Status](https://img.shields.io/badge/Status-Concept-orange) ![Platform](https://img.shields.io/badge/Platform-Mobile%20tr%C6%B0%E1%BB%9Bc-3ddc84)

</div>

## Giới thiệu
Làng Mây dựng lại một làng quê Việt Nam thập niên 1990 dưới dạng sa bàn 3D có nắng và bóng đổ thật. Người chơi làm ruộng, nấu nướng, chọn thẻ nâng cấp, trang trí nhà, rồi sang thăm làng của bạn bè. Hàng xóm là 12 con giáp, mỗi con một nghề, một tính.

- **Thể loại:** cozy idle farming, chọn 1 trong 3 thẻ nâng cấp.
- **Multiplayer:** thăm làng bất đồng bộ, tặng quà, làm giúp, khoe nhà.
- **Nền tảng:** mobile trước.

Chi tiết: [`design/concept/vision.md`](design/concept/vision.md). Demo 10 giây (animatic từ ảnh AI): [`design/concept/video/lang_may_10s.mp4`](design/concept/video/lang_may_10s.mp4).

## Bắt đầu
Cần [Git LFS](https://git-lfs.com) (ảnh, video, font nằm trong LFS).

```bash
git lfs install
```

```bash
git clone https://github.com/0xtrou/lang-may.git
```

```bash
pnpm install
```

## Quy ước commit
[Conventional Commits](https://www.conventionalcommits.org), kiểm tra bằng commitlint. Ví dụ: `feat(concept): add karaoke event`.

## Cấu trúc
```text
design/concept/     tầm nhìn, prompt và ảnh cảnh, storyboard, video demo, trang artifact
design/research/    research brief (harness)
design/material/    material bible: tư liệu làng quê 199x (harness)
.claude/            CCGS (MIT) + harness top-down + skill lang-may-scene-video
docs/               ghi chú Unity 6.3
```

## Ghi công
- Khung studio: [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios), MIT (`.claude/CCGS-LICENSE`).
- Font: Be Vietnam Pro, SIL Open Font License.
- Ảnh concept: gen bằng AI.

<div align="center"><sub>© Làng Mây. All rights reserved. Private repository.</sub></div>
