"""Build giàn mướp lv1: Forma scene (assemble_ganmuop.py) + Tripo flower (tripo/ganmuop_hoa_v1_clean.glb) placed 4x on the front slope.
usage: python3 -I build_ganmuop_tripo.py OUT.glb   (needs OUT.forma built to OUT_forma.glb first by the caller, see build_ganmuop_tripo.sh)"""
import sys, math, json, subprocess, os
sys.path.insert(0, os.path.dirname(__file__))
import merge_glb_multi as MM

ROT, HALF, HGT, SLAB_Z, FRONT = 73.3, 0.28, 0.62, 0.09, -1
M = HALF / HGT
TILT = 90 - math.degrees(math.atan(M))                 # glTF +Y of the flower -> face normal (0, M, 1)
base, flower, out = sys.argv[1:4]
D = 0.120                                              # flower diameter m (~0.10 W, concept flower is ~0.08 of image width)
FL = [(-0.30, 0.68), (0.30, 0.70), (0.10, 0.50)]
SC = [1.00, 0.88, 1.12]; SPIN = [20, 140, 255]


def h(i, s): return (math.sin(i * 12.9898 + s * 78.233) * 43758.5453) % 1.0


P = []
for i, (fx, fz) in enumerate(FL):
    y = -HALF + M * (fz - SLAB_Z)
    n = math.hypot(M, 1.0); ny, nz = M / n, 1.0 / n   # glTF normal (x=0, y=ny, z=nz)
    off = 0.030
    X, Y, Z = fx, y, fz
    # forma (x, y, z) -> glTF (x, z, -y); then scene yaw about Y by ROT
    gx, gy, gz = X, Z + off * ny, -(Y) + off * nz
    c, s_ = math.cos(math.radians(ROT)), math.sin(math.radians(ROT))
    wx, wz = gx * c + gz * s_, -gx * s_ + gz * c
    spin = SPIN[i] + 20 * (h(i, 3) - 0.5)
    q = MM.quat(0, 0, 0)
    def qm(a, b):
        x1, y1, z1, w1 = a; x2, y2, z2, w2 = b
        return [w1*x2 + x1*w2 + y1*z2 - z1*y2, w1*y2 - x1*z2 + y1*w2 + z1*x2, w1*z2 + x1*y2 - y1*x2 + z1*w2, w1*w2 - x1*x2 - y1*y2 - z1*z2]
    q = qm(MM.quat(0, ROT, 0), qm(MM.quat(TILT, 0, 0), MM.quat(0, spin, 0)))
    P.append({'name': f'tripo_hoa{i}', 't': [wx, gy, wz], 'quat': q, 'scale': D * SC[i], 'lift': [0, 0.06, 0]})
json.dump(P, open(out + '.place.json', 'w'))
MM.main(base, flower, out, out + '.place.json')
os.remove(out + '.place.json')
