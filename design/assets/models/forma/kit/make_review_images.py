"""Review images for one round, same pixel scale for concept and model (aligned by the object bounding box, as review_asset does).
usage: python3 -I make_review_images.py concept.png model_render.png OUTDIR
writes side_by_side.png, bay_crop.png, door_close.png, tile_crop.png.  Boxes are in CONCEPT pixels (1536x1024 concept of nha ba gian lv1)."""
import sys
import numpy as np
from PIL import Image

BOXES = {"bay_crop": (690, 430, 1010, 780), "door_close": (775, 445, 935, 720), "tile_crop": (700, 140, 1020, 380)}


def bbox(im):
    a = np.asarray(im.convert("RGB")).astype(float) / 255
    mx, mn = a.max(2), a.min(2)
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    ys, xs = np.nonzero(s > 0.25)
    return xs.min(), ys.min(), xs.max(), ys.max()


def main(cp, mp, out):
    c, m = Image.open(cp).convert("RGB"), Image.open(mp).convert("RGB")
    cb, mb = bbox(c), bbox(m)
    s = (mb[2] - mb[0]) / (cb[2] - cb[0])                 # model px per concept px
    H = 700
    def pair(name, box):
        x0, y0, x1, y1 = box
        mbx = (mb[0] + (x0 - cb[0]) * s, mb[1] + (y0 - cb[1]) * s, mb[0] + (x1 - cb[0]) * s, mb[1] + (y1 - cb[1]) * s)
        w = int(round((x1 - x0) * H / (y1 - y0)))
        a = c.crop(box).resize((w, H), Image.LANCZOS)
        b = m.crop(tuple(int(round(v)) for v in mbx)).resize((w, H), Image.LANCZOS)
        o = Image.new("RGB", (2 * w + 10, H), "white"); o.paste(a, (0, 0)); o.paste(b, (w + 10, 0)); o.save(f"{out}/{name}.png")
    for k, v in BOXES.items():
        pair(k, v)
    h = 700
    a = c.resize((int(c.width * h / c.height), h)); b = m.resize((int(m.width * h / m.height), h))
    o = Image.new("RGB", (a.width + b.width + 10, h), "white"); o.paste(a, (0, 0)); o.paste(b, (a.width + 10, 0)); o.save(f"{out}/side_by_side.png")
    print("scale model px per concept px", round(s, 4))


if __name__ == "__main__":
    main(*sys.argv[1:4])
