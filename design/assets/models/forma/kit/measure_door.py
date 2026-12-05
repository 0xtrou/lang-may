"""Door texture measured on a close-up: the model door_close render is scaled so that the double door has the same pixel width as in the concept, then
fine 8 px and coarse 32 px L-std inside the dark-wood mask are compared (review_asset's texture_scales).
usage: python3 -I measure_door.py concept.png door_close.png  cx0 cy0 cx1 cy1 (concept crop around ONE double door, pixels) [mx0 my0 mx1 my1: model crop around the same door]"""
import sys, numpy as np, importlib.util
from PIL import Image
spec = importlib.util.spec_from_file_location('ra', '/home/user/lang-may/.claude/skills/forma-asset-pipeline/scripts/review_asset.py'); ra = importlib.util.module_from_spec(spec); spec.loader.exec_module(ra)
H = lambda a: ra.hsv_arr(a)


def door_mask(a):
    h, s, v = H(a); return (h <= 0.12) & (s >= 0.3) & (v <= 0.45) & (v >= 0.10)


def bbox_core(m):
    cols = m.sum(0); rows = m.sum(1)
    xs = np.where(cols > 0.35 * cols.max())[0]; ys = np.where(rows > 0.35 * rows.max())[0]
    return xs.min(), xs.max(), ys.min(), ys.max()


c = np.array(Image.open(sys.argv[1]).convert('RGB')); x0, y0, x1, y1 = [int(v) for v in sys.argv[3:7]]; c = c[y0:y1, x0:x1]
m = np.array(Image.open(sys.argv[2]).convert('RGB'))
if len(sys.argv) > 7: a_, b_, c_, d_ = [int(v) for v in sys.argv[7:11]]; m = m[b_:d_, a_:c_]      # model crop around the same double door
cm, mm = door_mask(c), door_mask(m)
cx0, cx1, cy0, cy1 = bbox_core(cm); mx0, mx1, my0, my1 = bbox_core(mm)
sc = (cx1 - cx0) / max(1, (mx1 - mx0)); print('concept door px %d x %d, model door px %d x %d, scale %.3f' % (cx1 - cx0, cy1 - cy0, mx1 - mx0, my1 - my0, sc))
m2 = np.array(Image.fromarray(m).resize((int(m.shape[1] * sc), int(m.shape[0] * sc)), Image.LANCZOS)); mm2 = door_mask(m2)
for nm, arr, mask in (('concept', c, cm), ('model', m2, mm2)):
    f, nf, co, nc = ra.texture_scales(arr, mask, coarse=16)
    print('%-8s fine %s (%d windows)  coarse %s (%d windows)' % (nm, None if f is None else round(f, 2), nf, None if co is None else round(co, 2), nc))
