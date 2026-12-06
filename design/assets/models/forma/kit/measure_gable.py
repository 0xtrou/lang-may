"""Gable width / object width on the standard render (the 'gable_front_ratio' of qa N17).
Plaster hue mask in the 55-70% band of the object bbox; the gable (shaded side wall) ends at the corner where the mean plaster brightness changes most
(sharpest step of the 9-px smoothed column brightness within 5-20% of the object width from the left plaster edge).
usage: python3 -I measure_gable.py image.png [more.png]"""
import sys
import numpy as np
from PIL import Image


def gable(p):
    a = np.asarray(Image.open(p).convert('RGB')).astype(float) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(2), a.min(2)
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    ys, xs = np.nonzero(s > 0.25)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    W = x1 - x0
    d = np.maximum(mx - mn, 1e-6)
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    pl = (h > 30) & (h < 58) & (s > 0.3) & (mx > 0.35)
    ya, yb = int(y0 + 0.55 * (y1 - y0)), int(y0 + 0.70 * (y1 - y0))
    cov = pl[ya:yb].mean(0)
    xs2 = np.nonzero(cov > 0.4)[0]
    start = int(xs2[0])
    val = np.where(pl[ya:yb], mx[ya:yb], np.nan)
    colv = np.array([np.nanmean(val[:, i]) if np.isfinite(val[:, i]).any() else np.nan for i in range(val.shape[1])])
    lo, hi = start + int(0.05 * W), start + int(0.20 * W)
    best, bx = 0.0, None
    for i in range(lo, hi):
        l, rr = colv[i - 9:i], colv[i:i + 9]
        if np.isnan(l).any() or np.isnan(rr).any():
            continue
        st = abs(np.mean(rr) - np.mean(l))
        if st > best:
            best, bx = st, i
    return None if bx is None else round((bx - start) / W, 3)


if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(p.split('/')[-1], 'gable_front_ratio', gable(p))
