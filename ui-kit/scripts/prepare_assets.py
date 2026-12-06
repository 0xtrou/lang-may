"""Derive light web assets for the UI kit from the approved concept art.

Sources stay where they are (git LFS, design/concept/...). Run after `git lfs pull`:
    pnpm --filter ui-kit assets
Icons: the cream paper background is removed by flood fill from the image border,
then the icon is cropped and resized. Scenes: downscaled WebP.
"""
from collections import deque
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "design" / "concept"
OUT = Path(__file__).resolve().parents[1] / "public" / "img"

ICONS = {
    "ui_icon_tien": 192,
    "ui_icon_exp": 192,
    "ui_icon_quatien": 256,
    "ui_icon_nhom_ruong": 192,
    "ui_icon_nhom_caycoi": 192,
    "ui_icon_nhom_chuongtrai": 192,
    "ui_icon_nhom_maymoc": 192,
    "env_nhabagian_vang_lv1": 512,
}
SCENES = {"base": 1600, "sunset": 1600}


def strip_background(img: Image.Image, tol: int = 38) -> Image.Image:
    img = img.convert("RGBA")
    w, h = img.size
    px = img.load()
    bg = px[4, 4][:3]
    seen = bytearray(w * h)
    q = deque()
    for x in range(w):
        q.append((x, 0)); q.append((x, h - 1))
    for y in range(h):
        q.append((0, y)); q.append((w - 1, y))
    mask = Image.new("L", (w, h), 255)
    mp = mask.load()
    while q:
        x, y = q.popleft()
        i = y * w + x
        if seen[i]:
            continue
        seen[i] = 1
        r, g, b, _ = px[x, y]
        if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) > tol:
            continue
        mp[x, y] = 0
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < h and not seen[ny * w + nx]:
                q.append((nx, ny))
    # soften the cut edge a little so it does not look jagged when scaled
    mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    img.putalpha(mask)
    return img.crop(img.getbbox())


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, size in ICONS.items():
        src = SRC / "m1a" / f"{name}.png"
        img = strip_background(Image.open(src))
        img.thumbnail((size, size), Image.LANCZOS)
        dst = OUT / f"{name.replace('ui_icon_', 'icon_')}.png"
        img.save(dst, optimize=True)
        print(dst.relative_to(ROOT), img.size, dst.stat().st_size // 1024, "KB")
    for name, width in SCENES.items():
        img = Image.open(SRC / "scenes" / f"{name}.png").convert("RGB")
        img.thumbnail((width, width), Image.LANCZOS)
        dst = OUT / f"scene_{name}.webp"
        img.save(dst, quality=78, method=6)
        print(dst.relative_to(ROOT), img.size, dst.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
