"""Giàn mướp lv1 (ASSET-014) v4, D-025 (>= 500k source triangles, every triangle visible shape): A-frame bamboo trellis, ridge rising ~16 degrees on screen,
curved drooping 3D loofah leaves (mixed orientations, lighter undersides), 3-strand rope lashings, ribbed gourds, rounded earth slab with irregular rim.
usage: python3 -I assemble_ganmuop.py > ganmuop.forma     (Z-up, 1 unit = 1 m, pivot at plot centre; plot 1.0 x 1.0, top z 0.07)"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_lib as K
from kit_lib import h, mat, lst

out = []
GB = "base"
SLAB_Z = 0.07
ROT = 73.3        # ridge direction in model XY; measured 16.2 degrees rise on screen at the standard camera (concept about 15)
SOIL = (0.80, 0.68, 0.54)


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


def put(text, sfx, ops, rot=True, grp=GB):
    for ln in place(text, sfx, ops, grp).split("\n"):
        emit(ln, rot)


# ---- soil plot: one thick soft slab with irregular rounded rim chunks, flat irregular clods, moss, sparse light sprouts (no inner recess line)
out.append(f'slab = box(1.0, 1.0, {SLAB_Z}, z0=0) | bevel(vertical, 0.10, segs=6) | bevel(top_rim, 0.032, segs=5) | smooth(angle=75) | {mat("dat_m", SOIL, 0.95)} | group("{GB}")')
rp, rr_, rs = [], [], []
for i in range(190):
    t = i / 190 * 4; side = int(t); u = (t - side) * 0.92 - 0.46 + 0.02 * h(i, 95)
    o_ = 0.482 + 0.012 * h(i, 96)
    x, y = ((u, -o_), (o_, u), (-u, o_), (-o_, -u))[side]
    rp.append((x, y, 0.048 + 0.018 * h(i, 90))); rr_.append((0, 0, 360 * h(i, 91)))
    rs.append((0.9 + 1.1 * h(i, 92), 0.8 + 0.9 * h(i, 93), 0.5 + 0.7 * h(i, 94)))
for v in range(3):
    pr = [(0, 0), (0.024 + 0.004 * h(v, 1), 0), (0.030 + 0.005 * h(v, 2), 0.010), (0.026 + 0.004 * h(v, 3), 0.024), (0.016 + 0.003 * h(v, 4), 0.034), (0.007, 0.038), (0, 0.039)]
    sel = [k for k in range(190) if k % 3 == v]
    out.append(f'_rim{v} = revolve([{",".join("(%.4f,%.4f)" % p for p in pr)}], segs=20) | smooth(angle=70) | {mat("dat_r%d" % v, (SOIL[0] - 0.03 * v, SOIL[1] - 0.03 * v, SOIL[2] - 0.03 * v), 0.95)}')
    out.append(f'rim{v} = inst(_rim{v}, at={lst([rp[k] for k in sel])}, rot={lst([rr_[k] for k in sel])}, scale={lst([rs[k] for k in sel])}, group="{GB}")')
cp, cr, cs = [], [], []
for i in range(90):
    x = -0.40 + 0.80 * h(i, 1); y = -0.40 + 0.80 * h(i, 2)
    cp.append((x, y, SLAB_Z + 0.001)); cr.append((0, 0, 360 * h(i, 3))); cs.append((1.0 + 1.6 * h(i, 4), 0.8 + 1.2 * h(i, 5), 0.45 + 0.3 * h(i, 6)))
out.append(f'_clod = revolve([(0,0),(0.022,0),(0.024,0.003),(0.020,0.007),(0.012,0.010),(0.004,0.0115),(0,0.012)], segs=24) | smooth(angle=70) | {mat("dat_c", (SOIL[0] - 0.02, SOIL[1] - 0.02, SOIL[2] - 0.02), 0.95)}')
out.append(f'clod = inst(_clod, at={lst(cp)}, rot={lst(cr)}, scale={lst(cs)}, group="{GB}")')
K.MOSS_TONES[:] = [(0.47, 0.57, 0.20), (0.55, 0.66, 0.24), (0.62, 0.72, 0.28), (0.36, 0.46, 0.15)]
centres = []
for i in range(110):
    t = i / 110 * 4
    side = int(t); u = (t - side) * 0.86 - 0.43 + 0.06 * h(i, 7)
    o_ = 0.470
    x, y = ((u, -o_), (o_, u), (-u, o_), (-o_, -u))[side]
    centres.append((x, y, SLAB_Z + 0.012, 0.9 + 0.6 * h(i, 8)))
for ln in K._tuft_leaves("gmoss", GB, centres, 11, n=14):
    out.append(ln)
for si, (sx, sy) in enumerate(((0.36, -0.28), (-0.33, 0.28), (0.18, 0.36), (-0.10, -0.38), (0.40, 0.10), (0.05, 0.05), (-0.38, -0.12), (0.12, -0.12), (-0.18, 0.12), (0.30, 0.30), (-0.30, -0.30), (0.0, -0.22))):
    pts, rots, scs = [], [], []
    for b in range(6):
        a = 360 * (b + 0.4 * h(si * 6 + b, 40)) / 6
        pts.append((sx + 0.004 * math.cos(math.radians(a)), sy + 0.004 * math.sin(math.radians(a)), SLAB_Z))
        rots.append((0, 0, a - 90)); scs.append((0.6 + 0.4 * h(si * 6 + b, 41),) * 3)
    for ln in K._straw_strands(f"gr{si}", GB, pts, rots, scs, (0.62, 0.74, 0.34), 0.030, droop=False):
        out.append(ln.replace('mat("rom"', 'mat("co_m"'))

# ---- frame geometry
HALF, HGT = 0.25, 0.66
M = HALF / HGT
A = math.degrees(math.atan2(HALF, HGT))
LEG_L = 1.08 * math.hypot(HALF, HGT)
XS = (-0.30, 0.30)
ZC = SLAB_Z + HALF / M
BAR_Z = (SLAB_Z + 0.19, SLAB_Z + 0.36, SLAB_Z + 0.52)
FRONT = -1


def face_y(sg, z):
    return (-HALF + M * (z - SLAB_Z)) if sg < 0 else (HALF - M * (z - SLAB_Z))


for xi, x in enumerate(XS):
    for sg in (-1, 1):
        base_y = HALF * (1 if sg > 0 else -1)
        tilt = -A if sg < 0 else A
        put(K.kit_doan_tre(LEG_L, 0.022, (0.17, 0.34, 0.51, 0.68, 0.85)), f"leg{xi}{sg + 1}", f"rot({tilt:.2f}, 0, 0) | move({x}, {base_y}, {SLAB_Z - 0.012})")
        wp = K.helix_pts(0.032, 0.05, LEG_L * 0.80, 3.0, 22, 0.7 * xi)
        emit(f'wrap{xi}{sg + 1} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in wp)}], r=0.0042) | rot({tilt:.2f}, 0, 0) | move({x}, {base_y}, {SLAB_Z - 0.012}) | {mat("vine_m", K.VINE_C, 0.8)} | group("{GB}")')
        put(K.kit_khop_buoc(0.0275, 3), f"lt{xi}{sg + 1}", f"rot({tilt:.2f}, 0, 0) | move({x}, {base_y}, {SLAB_Z - 0.012})")
    put(K.kit_khop_buoc(0.036, 4), f"top{xi}", f"move({x}, 0, {ZC - 0.012})")
for bi, z in enumerate(BAR_Z):
    for sg in (-1, 1):
        yy = face_y(sg, z) + sg * 0.020
        put(K.kit_doan_tre(0.72, 0.0125, (0.16, 0.32, 0.48, 0.64, 0.80, 0.94)), f"rail{bi}{sg + 1}", f"rot(0, 90, 0) | move(-0.36, {yy:.4f}, {z})")
        for xq, xk in enumerate(XS):
            put(K.kit_khop_buoc(0.0185, 2), f"rj{bi}{sg + 1}{xq}", f"rot(0, 90, 0) | move({xk - 0.008}, {yy:.4f}, {z})")
put(K.kit_doan_tre(0.76, 0.0155, (0.16, 0.32, 0.48, 0.64, 0.80, 0.94)), "ridge", f"rot(0, 90, 0) | move(-0.38, 0, {ZC + 0.008})")

# ---- vine stems hugging the faces (no free-standing strands)
for sg in (-1, 1):
    for vi in range(3):
        x0 = -0.24 + 0.24 * vi + 0.03 * h(vi + sg, 20)
        pts = []
        for k in range(34):
            z = SLAB_Z + 0.02 + k * (0.64 / 33)
            pts.append((max(-0.32, min(0.32, x0 + 0.020 * math.sin(k * 0.55 + vi * 1.7))), face_y(sg, z) + sg * 0.028, z))
        emit(K.kit_day_leo(pts, 0.0040).replace("day_leo = ", f"vine{sg + 1}{vi} = ", 1))

# ---- leaves: leafy mound along the ridge and upper rails, 2-3 overlapping layers, mixed orientations, lower front face mostly open
li = 0
for sg in (FRONT, 1):
    n_l = 30 if sg == FRONT else 34
    for i in range(n_l):
        x = -0.32 + 0.64 * h(i * 3 + sg + 11, 70)
        u = h(i * 5 + sg + 2, 71)
        z = ZC - 0.05 - 0.50 * (u ** 2.2)
        if sg == FRONT and i % 7 == 6:
            z = SLAB_Z + 0.12 + 0.10 * h(i, 35)                     # a few hang low on the front face
        elif sg == FRONT and z < SLAB_Z + 0.22:
            z = SLAB_Z + 0.22 + 0.2 * h(i, 36)
        if sg == FRONT and (-0.19 < x < 0.03 or 0.07 < x < 0.30) and 0.34 < z < ZC - 0.02:
            continue                                                 # keep the two gourds in the open
        yy = face_y(sg, z) + sg * 0.036
        size = 0.062 + 0.026 * h(i + sg * 9, 32)
        rz = 360 * h(i + sg * 3, 33)
        dev = (-45 + 85 * h(i, 34))                                   # mixed orientation: turns -45..+40 degrees away from the face plane
        tn = (90 - A) * (1 if sg < 0 else -1) + dev
        t = K.kit_la_muop(size, 0 if h(i + sg, 36) > 0.5 else 1, seed=li * 13)
        put(t, f"la{li}", f"rot(0, 0, {rz:.1f}) | rot({tn:.1f}, 0, 0) | move({x:.3f}, {yy:.3f}, {z:.3f})")
        li += 1

# ---- flowers (3) on the front face, gourds: two in front under the upper rail, two extra in group ready_overlay
for fi, (fx, fz) in enumerate(((-0.20, 0.60), (0.20, 0.50), (-0.26, 0.34))):
    yy = face_y(FRONT, fz) + FRONT * 0.050
    put(K.kit_hoa_muop(1.15), f"hoa{fi}", f"rot(0, 0, 180) | rot(-25, 0, 0) | move({fx}, {yy:.3f}, {fz})")
RZ = BAR_Z[2]
for qi, qx in enumerate((-0.08, 0.19)):
    yy = face_y(FRONT, RZ) + FRONT * 0.085
    put(K.kit_qua_muop(0.150 + 0.008 * qi, 0.035), f"qua{qi}", f"move({qx}, {yy:.3f}, {RZ - 0.070})")
for qi, qx in enumerate((-0.24, 0.26)):
    yy = face_y(1, RZ) - 0.075
    put(K.kit_qua_muop(0.140, 0.033), f"qr{qi}", f"move({qx}, {yy:.3f}, {RZ - 0.070})", grp="ready_overlay")
# tendrils at leaf-mass edges
for ti in range(5):
    sg = FRONT if ti % 2 == 0 else 1
    z = SLAB_Z + 0.30 + 0.28 * h(ti, 50)
    tx = -0.24 + 0.12 * ti
    hp = K.helix_pts(0.011, 0.0, 0.048, 2.6, 16, 0.5 * ti, taper=0.006)
    emit(f'tend{ti} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in hp)}], r=0.0017) | rot({20 * sg}, 0, 0) | move({tx:.3f}, {face_y(sg, z) + sg * 0.05:.3f}, {z:.3f}) | {mat("vine_m", K.VINE_C, 0.8)} | group("{GB}")')
print("\n".join(out))
