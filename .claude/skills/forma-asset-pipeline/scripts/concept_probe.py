#!/usr/bin/env python3
"""Measure a concept (or render) region before you write a fix: colour and extent, in numbers.

Every wrong review instruction in M1a came from judging by eye ("post is pale straw",
"frame is too big", "hut has walls"). Measure first, then write the fix with the number.

Usage:
    python3 -I concept_probe.py IMAGE --region X0 X1 Y0 Y1 [--hsv H0 H1 S0 V0] [--out crop.png]
    python3 -I concept_probe.py IMAGE --pair OTHER --region X0 X1 Y0 Y1 [--region2 ...] --out pair.png

--region     fractions of the image (0..1): x from left, y from top.
--hsv        keep only pixels with hue H0..H1 degrees, saturation >= S0, value >= V0 (0..1);
             use it to drop background or neighbouring parts from the sample.
--pair       write a side-by-side of IMAGE's region and OTHER's region (--region2, default the
             same fractions) at the same height: the concept crop next to the close-up render.

Prints: pixel count, median and mean colour as hex, Lab, and the bounding box of the kept
pixels as fractions of the image (the part's extent). Exit 2 when nothing is kept: the region
or the mask is wrong, so report NOT ASSESSED, never a colour.
"""
import argparse
import sys

import numpy as np
from PIL import Image


def rgb_to_lab(rgb):
    c = np.asarray(rgb, float) / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ m.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def crop(im, r):
    w, h = im.size
    x0, x1, y0, y1 = r
    return im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))), (int(x0 * w), int(y0 * h))


def hsv_keep(arr, hsv):
    a = arr.astype(float) / 255.0
    mx, mn = a.max(-1), a.min(-1)
    d = mx - mn + 1e-9
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    h = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    s = np.where(mx > 0, d / (mx + 1e-9), 0)
    h0, h1, s0, v0 = hsv
    hk = (h >= h0) & (h <= h1) if h0 <= h1 else (h >= h0) | (h <= h1)
    return hk & (s >= s0) & (mx >= v0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--region", nargs=4, type=float, required=True)
    ap.add_argument("--hsv", nargs=4, type=float)
    ap.add_argument("--pair")
    ap.add_argument("--region2", nargs=4, type=float)
    ap.add_argument("--out")
    a = ap.parse_args()
    im = Image.open(a.image).convert("RGB")
    c, (ox, oy) = crop(im, a.region)
    if a.pair:
        o = Image.open(a.pair).convert("RGB")
        c2, _ = crop(o, a.region2 or a.region)
        h = 700
        c = c.resize((max(1, int(c.width * h / c.height)), h))
        c2 = c2.resize((max(1, int(c2.width * h / c2.height)), h))
        sheet = Image.new("RGB", (c.width + c2.width + 10, h), "white")
        sheet.paste(c, (0, 0))
        sheet.paste(c2, (c.width + 10, 0))
        sheet.save(a.out or "pair.png")
        print(f"pair written: {a.out or 'pair.png'}")
        return 0
    arr = np.array(c)
    keep = hsv_keep(arr, a.hsv) if a.hsv else np.ones(arr.shape[:2], bool)
    n = int(keep.sum())
    if n == 0:
        print("NOT ASSESSED: no pixels kept; fix --region or --hsv", file=sys.stderr)
        return 2
    px = arr[keep]
    med, mean = np.median(px, 0), px.mean(0)
    hexs = lambda v: "#" + "".join(f"{int(round(x)):02X}" for x in v)
    lab = rgb_to_lab(med[None])[0]
    ys, xs = np.nonzero(keep)
    w, h = im.size
    box = [(ox + xs.min()) / w, (ox + xs.max()) / w, (oy + ys.min()) / h, (oy + ys.max()) / h]
    print(f"pixels {n} | median {hexs(med)} | mean {hexs(mean)} | Lab {np.round(lab, 1).tolist()}")
    print(f"extent (fractions of image) x {box[0]:.3f}-{box[1]:.3f}, y {box[2]:.3f}-{box[3]:.3f}"
          f" | width {box[1] - box[0]:.3f}, height {box[3] - box[2]:.3f}")
    if a.out:
        vis = arr.copy()
        vis[~keep] = (vis[~keep] * 0.25).astype(np.uint8)
        Image.fromarray(vis).save(a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
