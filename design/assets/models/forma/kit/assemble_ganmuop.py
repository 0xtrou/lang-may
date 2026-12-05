"""Giàn mướp lv1 (ASSET-014) v2, D-024 (real 3D shape, >= 100k source triangles): A-frame bamboo trellis rotated so the ridge runs
front-left to back-right, curved 3D loofah leaves, helix lashings and tendrils, ribbed gourds, rounded earth slab with pebbles and moss.
usage: python3 -I assemble_ganmuop.py > ganmuop.forma     (Z-up, 1 unit = 1 m, pivot at plot centre; plot 1.0 x 1.0, top z 0.07)"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_lib as K
from kit_lib import h, mat, lst

out = []
GB = "base"
SLAB_Z = 0.07
ROT = 90        # whole frame + plants rotated about the vertical axis (orchestrator r1 item 0)
SEED_SHIFT = 0


def emit(line, rot=True):
    if rot and " | mat(" in line and "inst(" not in line:
        line = line.replace(" | mat(", f" | rot(0, 0, {ROT}) | mat(", 1)
    out.append(line)


def place(text, sfx, ops, grp):
    res = []
    for line in text.split("\n"):
        if not line or line.startswith("#"):
            continue
        line = re.sub(r"^(\w+) = ", lambda mm: f"{mm.group(1)}_{sfx} = ", line, count=1)
        if " | mat(" in line:
            line = line.replace(" | mat(", f" | {ops} | mat(", 1)
        line = re.sub(r'group\("[^"]*"\)', f'group("{grp}")', line)
        res.append(line)
    return "\n".join(res)


def put(text, sfx, ops, rot=True):
    for ln in place(text, sfx, ops, GB).split("\n"):
        emit(ln, rot)


# ---- soil plot: one soft rounded earth slab, pebbles, thin moss rim, sparse grass tufts (no inner recess)
SOIL = (0.80, 0.68, 0.54)
out.append(f'slab = box(1.0, 1.0, {SLAB_Z}, z0=0) | bevel(vertical, 0.10, segs=5) | bevel(top_rim, 0.030, segs=4) | smooth(angle=75) | {mat("dat_m", SOIL, 0.95)} | group("{GB}")')
for j, (cx, cy, sx, sy) in enumerate(((0.0, 0.0, 0.84, 0.84),)):
    out.append(f'cuc = box({sx}, {sy}, 0.008, z0={SLAB_Z - 0.003}) | bevel(all, 0.004, segs=2) | smooth(angle=70) | {mat("dat_t", (0.76, 0.64, 0.51), 0.95)} | group("{GB}")')
lp, lr, ls = [], [], []
for i in range(260):
    x = -0.44 + 0.88 * h(i, 1); y = -0.44 + 0.88 * h(i, 2)
    lp.append((x, y, SLAB_Z + 0.002)); lr.append((0, 0, 360 * h(i, 3))); ls.append((0.3 + 0.7 * h(i, 4),) * 3)
out.append(f'_lump = revolve([(0,0),(0.020,0),(0.019,0.005),(0.015,0.010),(0.008,0.013),(0,0.014)], segs=12) | smooth(angle=70) | {mat("dat_c", (0.82, 0.70, 0.57), 0.95)}')
out.append(f'lump = inst(_lump, at={lst(lp)}, rot={lst(lr)}, scale={lst(ls)}, group="{GB}")')
rp, rr_, rs = [], [], []
for i in range(170):
    t = i / 170 * 4; side = int(t); u = (t - side) * 0.9 - 0.45
    o_ = 0.485
    x, y = ((u, -o_), (o_, u), (-u, o_), (-o_, -u))[side]
    rp.append((x, y, 0.050 + 0.010 * h(i, 90))); rr_.append((0, 0, 360 * h(i, 91))); rs.append((0.9 + 0.6 * h(i, 92), 0.9 + 0.6 * h(i, 93), 0.55 + 0.35 * h(i, 94)))
out.append(f'_rim = revolve([(0,0),(0.026,0),(0.030,0.012),(0.024,0.026),(0.012,0.034),(0,0.036)], segs=12) | smooth(angle=70) | {mat("dat_r", (0.76, 0.62, 0.50), 0.95)}')
out.append(f'rim = inst(_rim, at={lst(rp)}, rot={lst(rr_)}, scale={lst(rs)}, group="{GB}")')
K.MOSS_TONES[:] = [(0.47, 0.57, 0.20), (0.55, 0.66, 0.24), (0.62, 0.72, 0.28), (0.36, 0.46, 0.15)]
centres = []
for i in range(90):
    t = i / 90 * 4
    side = int(t); u = (t - side) * 0.84 - 0.42 + 0.08 * h(i, 7)
    o_ = 0.468
    x, y = ((u, -o_), (o_, u), (-u, o_), (-o_, -u))[side]
    centres.append((x, y, SLAB_Z - 0.003, 0.8 + 0.5 * h(i, 8)))
for ln in K._tuft_leaves("gmoss", GB, centres, 11, n=10):
    out.append(ln)
for si, (sx, sy) in enumerate(((0.38, -0.30), (-0.35, 0.30), (0.20, 0.38), (-0.10, -0.40), (0.42, 0.10), (0.05, 0.05), (-0.40, -0.12), (0.12, -0.12))):
    pts, rots, scs = [], [], []
    for b in range(14):
        a = 360 * (b + 0.4 * h(si * 14 + b, 40)) / 14
        pts.append((sx + 0.006 * math.cos(math.radians(a)), sy + 0.006 * math.sin(math.radians(a)), SLAB_Z))
        rots.append((0, 0, a - 90)); scs.append((0.8 + 0.6 * h(si * 14 + b, 41),) * 3)
    for ln in K._straw_strands(f"gr{si}", GB, pts, rots, scs, (0.50, 0.66, 0.26), 0.040, droop=False):
        out.append(ln.replace('mat("rom"', 'mat("co_m"'))

# ---- frame geometry
HALF, HGT = 0.25, 0.66
M = HALF / HGT
A = math.degrees(math.atan2(HALF, HGT))
LEG_L = 1.08 * math.hypot(HALF, HGT)
XS = (-0.30, 0.30)
ZC = SLAB_Z + HALF / M
BAR_Z = (SLAB_Z + 0.19, SLAB_Z + 0.36, SLAB_Z + 0.52)


def face_y(sg, z):                   # centre line y of the leg of face sg (sg = -1: foot at y=-HALF leaning +y)
    return sg * (-HALF + M * (z - SLAB_Z)) * (1 if sg < 0 else -1) if False else ((-HALF + M * (z - SLAB_Z)) if sg < 0 else (HALF - M * (z - SLAB_Z)))


for xi, x in enumerate(XS):
    for sg in (-1, 1):
        base_y = HALF * (1 if sg > 0 else -1)
        tilt = -A if sg < 0 else A
        put(K.kit_doan_tre(LEG_L, 0.022, (0.17, 0.34, 0.51, 0.68, 0.85)), f"leg{xi}{sg + 1}", f"rot({tilt:.2f}, 0, 0) | move({x}, {base_y}, {SLAB_Z - 0.012})")
        # vine wrapping the leg (helix) and a lashing near the crossing
        wp = K.helix_pts(0.032, 0.05, LEG_L * 0.78, 3.0, 14, 0.7 * xi)
        out_line = f'wrap{xi}{sg + 1} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in wp)}], r=0.0042) | rot({tilt:.2f}, 0, 0) | move({x}, {base_y}, {SLAB_Z - 0.012}) | {mat("vine_m", K.VINE_C, 0.8)} | group("{GB}")'
        emit(out_line)
        put(K.kit_khop_buoc(0.0275, 4), f"lt{xi}{sg + 1}", f"rot({tilt:.2f}, 0, 0) | move({x}, {base_y}, {SLAB_Z - 0.012 + 0.0})".replace("move(", "move(", 1))
    # ridge lashing and top lashing at the crossing
    put(K.kit_khop_buoc(0.036, 5), f"top{xi}", f"move({x}, 0, {ZC - 0.012})")
# rails (2 per face) + ridge
for bi, z in enumerate(BAR_Z):
    for sg in (-1, 1):
        yy = face_y(sg, z) + sg * 0.020
        put(K.kit_doan_tre(0.72, 0.0125, (0.16, 0.32, 0.48, 0.64, 0.80, 0.94)), f"rail{bi}{sg + 1}", f"rot(0, 90, 0) | move(-0.36, {yy:.4f}, {z})")
        for xq, xk in enumerate(XS):
            put(K.kit_khop_buoc(0.0185, 3), f"rj{bi}{sg + 1}{xq}", f"rot(0, 90, 0) | move({xk - 0.010}, {yy:.4f}, {z})")
put(K.kit_doan_tre(0.76, 0.0155, (0.16, 0.32, 0.48, 0.64, 0.80, 0.94)), "ridge", f"rot(0, 90, 0) | move(-0.38, 0, {ZC + 0.008})")

# ---- vine stems along the faces (sinuous tubes)
for sg in (-1, 1):
    for vi in range(4):
        x0 = -0.30 + 0.20 * vi + 0.04 * h(vi + sg, 20)
        pts = []
        for k in range(26):
            z = SLAB_Z + 0.02 + k * (0.60 / 25)
            pts.append((x0 + 0.030 * math.sin(k * 0.6 + vi * 1.7) + 0.012 * k * (h(vi, 21) - 0.5), face_y(sg, z) + sg * 0.030, z))
        emit(K.kit_day_leo(pts, 0.0042).replace("day_leo = ", f"vine{sg + 1}{vi} = ", 1))

# ---- leaves (curved 3D), densest along the ridge and upper rails, a few hanging lower on the front face
li = 0
FRONT = -1
for sg in (-1, 1):
    n_l = 24 if sg == FRONT else 30
    for i in range(n_l):
        x = -0.30 + 0.60 * h(i * 3 + sg, 70)
        u = h(i * 5 + sg + 2, 71)
        z = SLAB_Z + 0.06 + 0.62 * (1.0 - u ** (1.35 if sg == FRONT else 1.0))
        if sg == FRONT and u > 0.8:
            z = SLAB_Z + 0.10 + 0.10 * h(i, 35)                      # a few hanging lower on the front face
        if sg == FRONT and z > ZC - 0.28 and (-0.17 < x < 0.01 or 0.09 < x < 0.31):
            continue                                             # keep the two gourds visible
        yy = face_y(sg, z) + sg * 0.040
        size = 0.058 + 0.026 * h(i + sg * 9, 32)
        rz = 360 * h(i + sg * 3, 33)
        tn = (90 - A + 8) * (1 if sg < 0 else -1) + 22 * (h(i, 34) - 0.5)
        t = K.kit_la_muop(size, 0 if h(i + sg, 36) > 0.42 else 1, seed=li * 13)
        put(t, f"la{li}", f"rot(0, 0, {rz:.1f}) | rot({tn:.1f}, 0, 0) | move({x:.3f}, {yy:.3f}, {z:.3f})")
        li += 1

# ---- flowers (3) on the front face, gourds (2) under the ridge
for fi, (fx, fz) in enumerate(((-0.16, 0.60), (0.14, 0.48), (-0.22, 0.34))):
    yy = face_y(FRONT, fz) + FRONT * 0.048
    put(K.kit_hoa_muop(2.6), f"hoa{fi}", f"rot(0, 0, 180) | rot({-25}, 0, 0) | move({fx}, {yy:.3f}, {fz})")
for qi, (qx, qy) in enumerate(((-0.06, FRONT * 0.045), (0.20, FRONT * 0.030))):
    put(K.kit_qua_muop(0.165 + 0.012 * qi, 0.037), f"qua{qi}", f"move({qx}, {qy}, {ZC - 0.005})")
for qi, (qx, qy) in enumerate(((-0.24, -FRONT * 0.040), (0.30, -FRONT * 0.030))):       # ready_overlay: two extra gourds, switched on when the plot is ready
    for ln in place(K.kit_qua_muop(0.150, 0.034), f"qr{qi}", f"move({qx}, {qy}, {ZC - 0.005})", "ready_overlay").split("\n"):
        emit(ln)
# tendrils: helix tubes at leaf edges
for ti in range(6):
    sg = -1 if ti % 2 == 0 else 1
    z = SLAB_Z + 0.22 + 0.34 * h(ti, 50)
    tx = -0.30 + 0.12 * ti
    hp = K.helix_pts(0.012, 0.0, 0.050, 2.6, 14, 0.5 * ti, taper=0.007)
    emit(f'tend{ti} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in hp)}], r=0.0017) | rot({20 * sg}, 0, 0) | move({tx:.3f}, {face_y(sg, z) + sg * 0.05:.3f}, {z:.3f}) | {mat("vine_m", K.VINE_C, 0.8)} | group("{GB}")')
print("\n".join(out))
