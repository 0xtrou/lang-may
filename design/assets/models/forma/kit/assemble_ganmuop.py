"""Giàn mướp lv1 (ASSET-014) v4, D-025 (>= 500k source triangles, every triangle visible shape): A-frame bamboo trellis, ridge rising ~16 degrees on screen,
curved drooping 3D loofah leaves (mixed orientations, lighter undersides), 3-strand rope lashings, ribbed gourds, rounded earth slab with irregular rim.
usage: python3 -I assemble_ganmuop.py > ganmuop.forma     (Z-up, 1 unit = 1 m, pivot at plot centre; plot 1.0 x 1.0, top z 0.07)"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_lib as K
from kit_lib import h, mat, lst

out = []
GB = "base"
SLAB_Z = 0.09
DY = 0.0
LEAF_UP = float(os.environ.get('LEAF_UP', '25'))
ROT = 73.3        # ridge direction in model XY; measured 16.2 degrees rise on screen at the standard camera (concept about 15)
SOIL = (0.80, 0.70, 0.58)


def emit(line, rot=True):
    if rot and " | mat(" in line and "inst(" not in line:
        line = line.replace(" | mat(", f" | move(0, {DY}, 0) | rot(0, 0, {ROT}) | mat(", 1)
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
out.append(f'slab = box(1.0, 1.0, {SLAB_Z}, z0=0) | bevel(vertical, 0.04, segs=6) | bevel(top_rim, 0.035, segs=6) | smooth(angle=75) | {mat("dat_m", SOIL, 0.95)} | group("{GB}")')
sp_, sr_, ss_ = [], [], []
for i in range(220):                                  # crumbs flush on the SIDE faces (noise on the side, flat top)
    sd = i % 4; u_ = -0.47 + 0.94 * h(i, 26)
    x_, y_ = ((u_, -0.5), (0.5, u_), (-u_, 0.5), (-0.5, -u_))[sd]
    sp_.append((x_, y_, 0.010 + 0.075 * h(i, 21))); sr_.append((0, 0, 360 * h(i, 22))); ss_.append((0.22 + 0.35 * h(i, 23), 0.22 + 0.30 * h(i, 24), 0.20 + 0.30 * h(i, 25)))
out.append(f'_edge = revolve([(0,0),(0.030,0),(0.034,0.012),(0.028,0.026),(0.016,0.034),(0,0.037)], segs=12) | smooth(angle=65) | {mat("dat_e", (SOIL[0] - 0.05, SOIL[1] - 0.05, SOIL[2] - 0.04), 0.95)}')
out.append(f'edge = inst(_edge, at={lst(sp_)}, rot={lst(sr_)}, scale={lst(ss_)}, group="{GB}")')
fp_, fr_, fs_ = [], [], []
for i in range(18):                                   # crumbs at the foot
    sd = i % 4; u_ = -0.46 + 0.92 * h(i + 50, 26)
    x_, y_ = ((u_, -0.515), (0.515, u_), (-u_, 0.515), (-0.515, -u_))[sd]
    fp_.append((x_, y_, 0.004)); fr_.append((0, 0, 360 * h(i, 32))); fs_.append((0.5 + 0.5 * h(i, 33), 0.45 + 0.4 * h(i, 34), 0.45 + 0.3 * h(i, 35)))
out.append(f'_edge2 = revolve([(0,0),(0.030,0),(0.034,0.012),(0.028,0.026),(0.016,0.034),(0,0.037)], segs=12) | smooth(angle=65) | {mat("dat_e2", (SOIL[0] - 0.03, SOIL[1] - 0.03, SOIL[2] - 0.03), 0.95)}')
out.append(f'peb = inst(_edge2, at={lst(fp_)}, rot={lst(fr_)}, scale={lst(fs_)}, group="{GB}")')
cp, cr, cs = [], [], []
for i in range(90):
    x = -0.40 + 0.80 * h(i, 1); y = -0.40 + 0.80 * h(i, 2)
    cp.append((x, y, SLAB_Z + 0.001)); cr.append((0, 0, 360 * h(i, 3))); cs.append((1.0 + 1.6 * h(i, 4), 0.8 + 1.2 * h(i, 5), 0.45 + 0.3 * h(i, 6)))
out.append(f'_clod = revolve([(0,0),(0.022,0),(0.024,0.003),(0.020,0.007),(0.012,0.010),(0.004,0.0115),(0,0.012)], segs=24) | smooth(angle=70) | {mat("dat_c", (SOIL[0] - 0.02, SOIL[1] - 0.02, SOIL[2] - 0.02), 0.95)}')
out.append(f'clod = inst(_clod, at={lst(cp)}, rot={lst(cr)}, scale={lst(cs)}, group="{GB}")')
K.MOSS_TONES[:] = [(0.55, 0.62, 0.27), (0.62, 0.70, 0.32), (0.68, 0.76, 0.36), (0.48, 0.56, 0.24)]
centres = []
for i in range(40):
    t = i / 40 * 4
    side = int(t); u = (t - side) * 0.86 - 0.43 + 0.06 * h(i, 7)
    o_ = 0.470
    x, y = ((u, -o_), (o_, u), (-u, o_), (-o_, -u))[side]
    centres.append((x, y, SLAB_Z + 0.012, 0.9 + 0.6 * h(i, 8)))
centres = [(cx_ + 0.03 * math.cos(q_), cy_ + 0.03 * math.sin(q_), SLAB_Z + 0.012, 1.0) for (cx_, cy_) in ((-0.30, -0.49), (0.49, -0.20), (0.15, 0.49)) for q_ in range(0, 7)]
for ln in K._tuft_leaves("gmoss", GB, centres, 11, n=6):
    out.append(ln)
K.CLUMPS["a"] = K._brush(3, 0, 0, 5)
_lc = list(K.LEAF_COL); _cs = K.CLUMP_SCALE
K.LEAF_COL[:] = [(0.50, 0.64, 0.26), (0.58, 0.72, 0.28), (0.64, 0.78, 0.30), (0.68, 0.80, 0.32), (0.72, 0.84, 0.34)]
K.CLUMP_SCALE = 0.32
out.append(K.clump_multi("a", [(sx, sy, SLAB_Z, 360 * h(si, 45)) for si, (sx, sy) in enumerate(((0.36, -0.28), (-0.33, 0.28), (0.18, 0.36), (-0.10, -0.38), (0.40, 0.10), (-0.38, -0.12), (0.30, 0.30), (-0.30, -0.34), (0.05, 0.10), (-0.15, 0.33)))], name="sprout").replace('group="base"', f'group="{GB}"'))
K.LEAF_COL[:] = _lc; K.CLUMP_SCALE = _cs

# ---- frame geometry
HALF, HGT = 0.28, 0.62
M = HALF / HGT
A = math.degrees(math.atan2(HALF, HGT))
LEG_L = 1.20 * math.hypot(HALF, HGT)
XS = (-0.40, 0.40)
ZC = SLAB_Z + HALF / M
BAR_Z = (SLAB_Z + 0.17, SLAB_Z + 0.37)
FRONT = -1


def face_y(sg, z):
    return (-HALF + M * (z - SLAB_Z)) if sg < 0 else (HALF - M * (z - SLAB_Z))


for xi, x in enumerate(XS):
    for sg in (-1, 1):
        base_y = HALF * (1 if sg > 0 else -1)
        tilt = -A if sg < 0 else A
        put(K.kit_doan_tre(LEG_L, 0.030, (0.17, 0.34, 0.51, 0.68, 0.85)), f"leg{xi}{sg + 1}", f"rot({tilt:.2f}, 0, 0) | move({x}, {base_y}, {SLAB_Z - 0.012})")
        wp = K.helix_pts(0.032, 0.05, LEG_L * 0.80, 3.0, 22, 0.7 * xi)
        emit(f'wrap{xi}{sg + 1} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in wp)}], r=0.0042) | rot({tilt:.2f}, 0, 0) | move({x}, {base_y}, {SLAB_Z - 0.012}) | {mat("vine_m", K.VINE_C, 0.8)} | group("{GB}")')
        put(K.kit_khop_buoc(0.0360, 4), f"lt{xi}{sg + 1}", f"rot({tilt:.2f}, 0, 0) | move({x}, {base_y}, {SLAB_Z - 0.012})")
    put(K.kit_khop_buoc(0.044, 4), f"top{xi}", f"move({x}, 0, {ZC - 0.012})")
for bi, z in enumerate(BAR_Z):
    for sg in (-1, 1):
        if bi == 0 and sg > 0:
            continue                      # low rail on the front face only
        yy = face_y(sg, z) + sg * 0.020
        put(K.kit_doan_tre(0.96, 0.0160, (0.12, 0.24, 0.36, 0.48, 0.60, 0.72, 0.84, 0.94)), f"rail{bi}{sg + 1}", f"rot(0, 90, 0) | move(-0.48, {yy:.4f}, {z})")
        for xq, xk in enumerate(XS):
            put(K.kit_khop_buoc(0.0215, 3), f"rj{bi}{sg + 1}{xq}", f"rot(0, 90, 0) | move({xk - 0.008}, {yy:.4f}, {z})")
put(K.kit_doan_tre(1.00, 0.0155, (0.12, 0.24, 0.36, 0.48, 0.60, 0.72, 0.84, 0.94)), "ridge", f"rot(0, 90, 0) | move(-0.50, 0, {ZC + 0.008})")

# ---- vine stems hugging the faces (no free-standing strands)
for sg in (-1, 1):
    for vi in range(3):
        x0 = -0.36 + 0.36 * vi + 0.03 * h(vi + sg, 20)
        pts = []
        for k in range(34):
            z = SLAB_Z + 0.02 + k * (0.64 / 33)
            pts.append((max(-0.46, min(0.46, x0 + 0.020 * math.sin(k * 0.55 + vi * 1.7))), face_y(sg, z) + sg * 0.028, z))
        emit(K.kit_day_leo(pts, 0.0040).replace("day_leo = ", f"vine{sg + 1}{vi} = ", 1))

# ---- leaves: leafy mound along the ridge and upper rails, 2-3 overlapping layers, mixed orientations, lower front face mostly open
li = 0
for sg in (FRONT, 1):
    n_l = 21 if sg == FRONT else 23
    for i in range(n_l):
        x = -0.46 + 0.92 * h(i * 3 + sg + 11, 70)
        u = h(i * 5 + sg + 2, 71)
        z = ZC - 0.03 - 0.40 * (u ** 5.0)
        z = max(z, SLAB_Z + 0.30)                                   # nothing lies on the soil or the low rail
        if sg == FRONT and (-0.30 < x < -0.02 or 0.06 < x < 0.36) and 0.36 < z < ZC + 0.02:
            continue                                                 # keep the two gourds in the open
        yy = face_y(sg, z) + sg * 0.036
        size = 0.060 + 0.022 * h(i + sg * 9, 32)
        rz = 360 * h(i + sg * 3, 33)
        dev = -LEAF_UP + 10 * (h(i, 34) - 0.5)                                   # mixed orientation: turns -45..+40 degrees away from the face plane
        tn = (90 - A) * (1 if sg < 0 else -1) + dev
        t = K.kit_la_muop(size, 0 if h(i + sg, 36) > 0.5 else 1, seed=li * 13)
        put(t, f"la{li}", f"rot(0, 0, {rz:.1f}) | rot({tn:.1f}, 0, 0) | move({x:.3f}, {yy:.3f}, {z:.3f})")
        li += 1

for sg in (FRONT, 1):                                           # continuous ridge canopy, left end to right end
    for i in range(14):
        x = -0.46 + 0.92 * (i + 0.5 * h(i + sg, 77)) / 14
        z = ZC - 0.02 - 0.05 * h(i + 3 * sg, 78)
        if sg == FRONT and (-0.30 < x < -0.02 or 0.06 < x < 0.36):
            continue                                                 # keep the hanging gourds clear
        yy = face_y(sg, z) + sg * 0.030
        tn = (90 - A) * (1 if sg < 0 else -1) - LEAF_UP + 8 * (h(i, 79) - 0.5)
        t = K.kit_la_muop(0.062 + 0.018 * h(i, 80), 0 if h(i + sg, 81) > 0.5 else 1, seed=li * 13)
        put(t, f"la{li}", f"rot(0, 0, {360 * h(i + sg, 82):.1f}) | rot({tn:.1f}, 0, 0) | move({x:.3f}, {yy:.3f}, {z:.3f})")
        li += 1

# ---- flowers (3) on the front face, gourds: two in front under the upper rail, two extra in group ready_overlay
for fi, (fx, fz) in enumerate(((-0.30, 0.68), (0.30, 0.70), (-0.40, 0.36), (0.10, 0.50))):
    yy = face_y(FRONT, fz) + FRONT * 0.050
    put(K.kit_hoa_muop(1.70), f"hoa{fi}", f"rot(0, 0, 180) | rot(-25, 0, 0) | move({fx}, {yy:.3f}, {fz})")
RZ = ZC
for qi, qx in enumerate((-0.16, 0.20)):
    put(K.kit_qua_muop(0.26 + 0.015 * qi, 0.040), f"qua{qi}", f"move({qx}, {FRONT * 0.060}, {RZ + 0.004})")
for qi, qx in enumerate((-0.24, 0.26)):
    yy = face_y(1, RZ) - 0.075
    put(K.kit_qua_muop(0.140, 0.033), f"qr{qi}", f"move({qx}, {yy:.3f}, {RZ - 0.012})", grp="ready_overlay")
# tendrils at leaf-mass edges
for ti in range(5):
    sg = FRONT if ti % 2 == 0 else 1
    z = SLAB_Z + 0.30 + 0.28 * h(ti, 50)
    tx = -0.40 + 0.20 * ti
    hp = K.helix_pts(0.011, 0.0, 0.048, 2.6, 16, 0.5 * ti, taper=0.006)
    emit(f'tend{ti} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in hp)}], r=0.0017) | rot({20 * sg}, 0, 0) | move({tx:.3f}, {face_y(sg, z) + sg * 0.05:.3f}, {z:.3f}) | {mat("vine_m", K.VINE_C, 0.8)} | group("{GB}")')
print("\n".join(out))
