"""Plaster patch coverage, lighting-independent: share of plaster pixels brighter than the LARGE local median (about 200 px) by more than 8 L.
usage: python3 -I measure_plaster.py review_spec.json [model_shade.png]
Without a shade image (concept) the large-block median is the background; with a shade image (model rendered with white materials, same light)
L is divided by the shade L first. Reports both so the two readings can be compared."""
import sys, json, importlib.util, numpy as np
from PIL import Image
spec = importlib.util.spec_from_file_location('ra', '/home/user/lang-may/.claude/skills/forma-asset-pipeline/scripts/review_asset.py'); ra = importlib.util.module_from_spec(spec); spec.loader.exec_module(ra)


def local_median(L, mask, block=200, stride=50):
    h, w = L.shape; ys = range(0, h, stride); xs = range(0, w, stride)
    grid = np.full((len(ys), len(xs)), np.nan)
    for a, y in enumerate(ys):
        for b, x in enumerate(xs):
            m = mask[max(0, y - block // 2):y + block // 2, max(0, x - block // 2):x + block // 2]
            v = L[max(0, y - block // 2):y + block // 2, max(0, x - block // 2):x + block // 2][m]
            if v.size > 400: grid[a, b] = np.median(v)
    ok = ~np.isnan(grid)
    if not ok.any(): return np.full(L.shape, np.nan)
    gy, gx = np.mgrid[0:h, 0:w]
    yy = np.clip(gy / stride, 0, len(ys) - 1.001); xx = np.clip(gx / stride, 0, len(xs) - 1.001)
    g = np.where(ok, grid, np.nanmedian(grid))
    y0 = yy.astype(int); x0 = xx.astype(int); fy = yy - y0; fx = xx - x0
    return (g[y0, x0] * (1 - fy) * (1 - fx) + g[y0 + 1, x0] * fy * (1 - fx) + g[y0, x0 + 1] * (1 - fy) * fx + g[y0 + 1, x0 + 1] * fy * fx)


def cover(arr, mask, shade=None, thr=8.0):
    L = ra.rgb_to_lab(arr.reshape(-1, 3).astype(float)).reshape(arr.shape[:2] + (3,))[..., 0]
    if shade is not None:
        S = ra.rgb_to_lab(shade.reshape(-1, 3).astype(float)).reshape(shade.shape[:2] + (3,))[..., 0]
        L = L - S + np.nanmedian(S[mask])
    bg = local_median(L, mask)
    d = (L - bg)[mask]
    return float((d > thr).mean() * 100), float((d < -thr).mean() * 100), int(mask.sum())


if __name__ == '__main__':
    sp = json.load(open(sys.argv[1]))
    D = sp['_dir'] if '_dir' in sp else None
    cfg = sp
    cpath = sp['concept']; mpath = sp['renders'][0]
    import os
    base = os.path.dirname(os.path.abspath(sys.argv[1]))
    c = np.array(Image.open(cpath if os.path.isabs(cpath) else os.path.join(base, cpath)).convert('RGB'))
    m = np.array(Image.open(mpath if os.path.isabs(mpath) else os.path.join(base, mpath)).convert('RGB'))
    cls = json.loads(json.dumps(sp['classes']['plaster']))
    cls.setdefault('hsv', {})['s'] = [0.12, 1.0]          # pale lime patches are low-saturation: the review class (s >= 0.45) would drop exactly the pixels being counted
    bgthr = sp.get('bg_threshold', 60)
    cm = ra.class_mask(c, ra.fg_mask(c, bgthr), cls); mm = ra.class_mask(m, ra.fg_mask(m, bgthr), cls)
    print('concept  : lighter %.1f%%  darker %.1f%%  px %d (200 px local median)' % cover(c, cm))
    print('model    : lighter %.1f%%  darker %.1f%%  px %d (200 px local median)' % cover(m, mm))
    if len(sys.argv) > 2:
        s = np.array(Image.open(sys.argv[2]).convert('RGB'))
        print('model/shade: lighter %.1f%%  darker %.1f%%  px %d (L - shade L, then 200 px median)' % cover(m, mm, s))
