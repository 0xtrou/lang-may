"""Fine (8 px) L std of roof tiles split into cells inside a tile and cells crossing an edge, joint or shadow.
usage: python3 -I measure_tile_cells.py image.png [more.png ...]
Mask: roof hue/saturation (h<0.07 or >0.97, s>0.45) in the top 38% of the object bbox (same rule as review_spec roof class).
A cell is an 8x8 px block fully inside the mask; it 'crosses an edge' when its L range (0-100) exceeds 22."""
import sys, json
import numpy as np
from PIL import Image


def measure(p, rng_thr=22.0):
    a = np.asarray(Image.open(p).convert('RGB')).astype(float) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(2), a.min(2)
    d = np.maximum(mx - mn, 1e-6)
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) / 6
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    ys, xs = np.nonzero(s > 0.25)
    y0, y1 = ys.min(), ys.max()
    H = a.shape[0]
    roof = ((h < 0.07) | (h > 0.97)) & (s > 0.45) & (np.arange(H)[:, None] < y0 + 0.38 * (y1 - y0))
    L = (0.2126 * r + 0.7152 * g + 0.0722 * b) * 100
    inn, edg = [], []
    for y in range(0, H - 8, 8):
        for x in range(0, a.shape[1] - 8, 8):
            if roof[y:y + 8, x:x + 8].all():
                blk = L[y:y + 8, x:x + 8]
                (edg if np.ptp(blk) > rng_thr else inn).append(blk.std())
    return {"inner_std": round(float(np.mean(inn)), 3), "edge_std": round(float(np.mean(edg)), 3),
            "inner_share": round(len(inn) / max(1, len(inn) + len(edg)), 3), "cells": len(inn) + len(edg)}


if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(p.split('/')[-1], json.dumps(measure(p)))
