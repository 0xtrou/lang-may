# Làng Mây UI kit (web, cozy-3d)

shadcn/ui (Radix + Tailwind v4 + React + Vite) restyled to the Làng Mây look: soft toy plastic and wood,
thick rounded blocks with a wood outline, a plastic face gradient, rim light, a solid side wall (extrusion)
and a soft contact shadow. Pressing sinks the block. Web-only showcase; the Unity game UI will be rebuilt
in UI Toolkit from the same tokens.

## Chạy
```bash
pnpm install                       # ở gốc repo (ui-kit nằm trong pnpm workspace)
pnpm --filter ui-kit dev           # showcase, http://localhost:5173
pnpm --filter ui-kit build         # bản tĩnh vào ui-kit/dist (base "./")
pnpm --filter ui-kit shots [dir]   # ảnh 390 px và 1280 px (Playwright có sẵn, cần build trước)
pnpm --filter ui-kit tokens        # sinh lại src/tokens/tokens.css từ tokens.json
pnpm --filter ui-kit assets        # làm lại icon và ảnh nền từ design/concept (cần git lfs pull)
```

## Cấu trúc
- `src/tokens/tokens.json`: nguồn duy nhất của màu, bo góc, viền, bóng, khoảng cách, cỡ chữ, chuyển động.
  `tokens.css` là file sinh ra (`--lm-<nhóm>-<tên>`). Hex lấy từ art bible §4; màu có ghi `(ui-kit)` là bổ sung
  cho bóng và độ tương phản.
- `src/styles/components.css`: skin của từng component bằng class thường (`lm-button`, `lm-button--primary`, ...).
  Cố ý không nhét hết vào chuỗi Tailwind để map 1:1 sang USS.
- `src/styles/index.css`: biến ngữ nghĩa của shadcn (`--primary`, `--card`, ...) trỏ vào token làng, nên component
  thêm sau bằng `shadcn add` tự mang bảng màu này.
- `src/components/ui/`: Button, Input, Textarea, Label, Checkbox, Card, Badge, Progress, Switch, Slider, Tabs,
  Avatar, Tooltip, Dialog, Toaster (sonner), `glyphs.tsx` (icon nét dày tự vẽ, không lucide, không emoji).
- `src/showcase/App.tsx`: trang trình diễn. `demo="hover|active|focus"` ép trạng thái để so trên ảnh chụp.
- `public/img/`: icon concept M1a đã tách nền, ảnh cảnh thu nhỏ (sinh bởi `scripts/prepare_assets.py`).
- `src/fonts/`: Be Vietnam Pro Regular và Thin (OFL), cùng file với `.claude/skills/lang-may-scene-video/fonts/`.

## Thêm một component
1. `pnpm dlx shadcn@latest add <tên>` trong `ui-kit/` (hoặc viết tay theo mẫu shadcn, dùng `radix-ui`).
2. Đổi icon lucide sang `glyphs.tsx`.
3. Thay class Tailwind trang trí bằng một block `lm-<tên>` trong `components.css`, chỉ dùng biến `--lm-*`.
   Công thức khối 3D: mặt `var(--lm-shadow-plastic), <màu mặt>`; bóng
   `highlight, bevel, 0 lift 0 <màu cạnh>, 0 lift 0 viền gỗ, ambient`. Ô lõm dùng `--lm-shadow-sunken`.
4. Thêm mọi trạng thái vào showcase, chạy `shots`, xem ở 390 px.

## Map sang Unity UI Toolkit (USS)
Chưa viết code Unity. Khi làm:
- **Tokens:** sinh một file `tokens.uss` từ `tokens.json` (`:root { --lm-color-ngoi: #C65A3A; ... }`). USS hỗ trợ
  biến `var()` cho màu, độ dài, số. Px giữ nguyên (đơn vị USS là px).
- **Class:** `.lm-button`, `.lm-button--primary`, `.lm-card`... giữ nguyên tên làm USS class; trạng thái map sang
  pseudo-class USS `:hover`, `:active`, `:focus`, `:disabled`, `:checked` (Toggle). `data-state` của Radix map sang
  class thêm bằng C#.
- **Không có trong USS** (phải đổi cách làm):
  - `box-shadow` (cả inset và bóng đổ) và `linear/radial-gradient`: dùng ảnh 9-slice (`-unity-slice-*`) vẽ sẵn khối
    3D (mặt, viền sáng, thành khối, bóng) cho mỗi biến thể, hoặc vẽ bằng `generateVisualContent`/Painter2D.
    Gợi ý: xuất các khối 9-slice bằng chính trang này (Playwright chụp từng `.lm-*`).
  - `::before` (đốm bóng): một VisualElement con.
  - `color-mix()`, `filter: brightness()`: tính sẵn màu thành token riêng.
  - `transition` có trong USS (`transition-property/duration/timing-function`); `cubic-bezier` tuỳ chỉnh thì không,
    dùng `ease-out-back` gần với `--lm-motion-bounce`.
  - `@font-face`: tạo Font Asset từ cùng file TTF; Thin chỉ dùng cỡ ≥ 24 px.
- Màn ngang của game (art bible §7) dùng cùng token; bố cục khác, không chép layout web.
