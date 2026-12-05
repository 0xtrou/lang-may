"""3 x 3 roof tiles from tile_lib, on a deck at the roof pitch, for a close-up check BEFORE the roof is assembled.
usage: python3 -I tile_proto.py > tiles.forma   (same Z-up frame as assemble_nha.py; build with forma_eval.sh, texture_glb.py --pitch 26, yaw_glb.py 66 1.5)"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_lib as K
from kit_lib import mat, lst
import tile_lib as T

TH = math.radians(float(os.environ.get('NHA_PITCH', '26')))
PITCH_DEG = 90 - math.degrees(TH)
CP, ROWP = float(os.environ.get('NHA_CP', str(0.0700 * T.S))), float(os.environ.get('NHA_ROWP', str(0.062 * T.S)))
TILE0 = (0.60, 0.29, 0.155)
out = []
w = out.append
G = "base"
#w(f'deck = box(0.46, 0.34, 0.014, z0=-0.014) | rot({-math.degrees(TH)}, 0, 0) | move(0, 0.10, 0.05) | {mat("deck", tuple(min(1.0, c * 0.95) for c in (0.60, 0.30, 0.17)), 0.9)} | group("{G}")')
w(T.prism_stmt())
w(T.body_stmt("_tile", mat("ngoi0", TILE0, 0.75), PITCH_DEG, 0))
w(T.body_stmt("_tilec0", mat("ngoi0", TILE0, 0.75), PITCH_DEG, 0, chips=0))
w(T.body_stmt("_tilec1", mat("ngoi0", TILE0, 0.75), PITCH_DEG, 0, chips=1))
#w(T.lip_stmt("_rim", mat("lip0", tuple(min(1.0, c * 1.26) for c in TILE0), 0.7), PITCH_DEG, 0))
pos = []
for r in range(3):
    for c in range(3):
        cx = (c - 1) * CP + (CP / 2 if r % 2 else 0)
        v_ = r * ROWP
        pos.append((cx, 0.10 - 0.13 + v_ * math.cos(TH), 0.05 - 0.10 * math.sin(TH) + 0.0 + v_ * math.sin(TH)))
for nm_, sel_ in (('', [i for i in range(9) if i % 3 == 0]), ('c0', [i for i in range(9) if i % 3 == 1]), ('c1', [i for i in range(9) if i % 3 == 2])):
    pp = [pos[i] for i in sel_]
    w(f'tile{nm_} = inst(_tile{nm_}, at={lst(pp)}, rot={lst([(0, 0, 0)] * len(pp))}, scale={lst([(1.0, 1.0, 1.0)] * len(pp))}, group="{G}")')
#w(f"rim = inst(_rim, at={lst(pos)}, rot={lst([(0, 0, 0)] * len(pos))}, scale={lst([(1.0, 1.0, 1.0)] * len(pos))}, group="{G}")')
print("\n".join(out))
