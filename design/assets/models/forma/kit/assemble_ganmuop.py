"""Giàn mướp lv1 (ASSET-014): A-frame bamboo trellis with loofah vine, flowers, two gourds, on a square soil plot (1.0 x 1.0, top z 0.07).
usage: python3 -I assemble_ganmuop.py > ganmuop.forma     (Z-up, 1 unit = 1 m, pivot at plot centre)"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_lib as K
from kit_lib import h, mat, lst

out = []
w = out.append
GB = "base"
SLAB_Z = 0.07


def place(text, sfx, ops, grp):
    """Rename protos/parts with sfx, insert the transform ops before the material of each part, set the group."""
    res = []
    for line in text.split("\n"):
        if not line or line.startswith("#"):
            continue
        name = line.split(" = ")[0]
        line = re.sub(r"^(\w+) = ", lambda mm: f"{mm.group(1)}_{sfx} = ", line, count=1)
        if " | mat(" in line:
            line = line.replace(" | mat(", f" | {ops} | mat(", 1)
        line = re.sub(r'group\("[^"]*"\)', f'group("{grp}")', line)
        res.append(line)
    return "\n".join(res)


# ---- soil plot
w(f'slab = box(1.0, 1.0, {SLAB_Z}, z0=0) | bevel(vertical, 0.09, segs=4) | bevel(top_rim, 0.025, segs=3) | smooth(angle=75) | {mat("dat_m", (0.70, 0.54, 0.38), 0.95)} | group("{GB}")')
w(f'cuc = box(0.80, 0.80, 0.012, z0={SLAB_Z - 0.004}) | bevel(all, 0.004, segs=2) | smooth(angle=70) | {mat("dat_t", (0.64, 0.49, 0.34), 0.95)} | group("{GB}")')
# soil lumps
lp, lr, ls = [], [], []
for i in range(38):
    lp.append((-0.42 + 0.84 * h(i, 1), -0.42 + 0.84 * h(i, 2), SLAB_Z + 0.004)); lr.append((0, 0, 360 * h(i, 3))); ls.append((0.6 + 0.9 * h(i, 4),) * 3)
w(f'_lump = revolve([(0,0),(0.020,0),(0.017,0.010),(0,0.013)], segs=8) | smooth(angle=70) | {mat("dat_c", (0.74, 0.58, 0.40), 0.95)}')
w(f'lump = inst(_lump, at={lst(lp)}, rot={lst(lr)}, scale={lst(ls)}, group="{GB}")')
# moss tufts along the rim
K.MOSS_TONES[:] = [(0.47, 0.57, 0.20), (0.55, 0.66, 0.24), (0.62, 0.72, 0.28), (0.36, 0.46, 0.15)]
centres = []
for i in range(48):
    t = i / 48 * 4
    side = int(t); u = (t - side) * 0.8 - 0.4 + 0.1 * h(i, 7)
    o_ = 0.465
    x, y = ((u, -o_), (o_, u), (-u, o_), (-o_, -u))[side]
    centres.append((x, y, SLAB_Z - 0.004, 0.9 + 0.5 * h(i, 8)))
for ln in K._moss_protos("gm", GB) if hasattr(K, "_moss_protos") else []:
    w(ln)
for ln in K._tuft_leaves("gmoss", GB, centres, 11, n=6):
    w(ln)

# ---- frame geometry
HALF, HGT = 0.30, 0.60                        # leg base half-width and height of the leg crossing above the plot
M = HALF / HGT
A = math.degrees(math.atan2(HALF, HGT))       # leg tilt from vertical
LEG_L = 1.08 * math.hypot(HALF, HGT)
XS = (-0.36, 0.36)                             # end A-frames


def y_leg(sg, z):                              # y of the leg centre line at height z (sg -1 = front leg leaning +y, +1 = back leg leaning -y)
    return sg * (HALF - (z - SLAB_Z) * M) if False else (-HALF + M * (z - SLAB_Z)) * (1 if sg < 0 else -1)


for xi, x in enumerate(XS):
    for sg in (-1, 1):
        base_y = HALF * (1 if sg > 0 else -1)
        tilt = -A if sg < 0 else A
        t = K.kit_doan_tre(LEG_L, 0.022, (0.28, 0.58, 0.86))
        w(place(t, f"leg{xi}{sg + 1}", f"rot({tilt:.2f}, 0, 0) | move({x}, {base_y}, {SLAB_Z - 0.01})", GB))
        # rope lashing at the crossing of the two legs near the top
    zc = SLAB_Z + HALF / M
    w(place(K.kit_khop_buoc(0.030, 4), f"top{xi}", f"move({x}, 0, {zc - 0.012})", GB))
# bars
BAR_Z = (0.27, 0.44, 0.59)
for bi, z in enumerate(BAR_Z):
    for sg in (-1, 1):
        y = y_leg(sg, z) + (-sg) * 0.0
        yy = (-HALF + M * (z - SLAB_Z)) if sg < 0 else (HALF - M * (z - SLAB_Z))
        # outside face of the leg: shift out by leg radius + bar radius along the slope normal
        yy += sg * 0.020 * math.cos(math.radians(A)) * 0 + sg * 0.012
        w(f'bar{bi}_{sg + 1} = {K.hcyl(0.0115, 0.86, "x", 0, yy, z)} | smooth(angle=85) | {mat("tre_m", K.BAM, 0.7)} | group("{GB}")')
        for xq, xk in enumerate(XS):
            w(place(K.kit_khop_buoc(0.0165, 3), f"bj{bi}{sg + 1}{xq}", f"rot(0, 90, 0) | move({xk - 0.012}, {yy}, {z})", GB))
w(f'ridge = {K.hcyl(0.0155, 0.90, "x", 0, 0, zc + 0.010)} | smooth(angle=85) | {mat("tre_m", K.BAM, 0.7)} | group("{GB}")')

# ---- vines: stems on both slopes
for sg in (-1, 1):
    for vi in range(3):
        xs = -0.30 + 0.30 * vi + 0.05 * h(vi + sg, 20)
        pts = []
        for k in range(9):
            z = SLAB_Z + 0.02 + k * 0.062
            yy = (-HALF + M * (z - SLAB_Z)) if sg < 0 else (HALF - M * (z - SLAB_Z))
            pts.append((xs + 0.025 * math.sin(k * 1.3 + vi) + 0.02 * k * (h(vi, 21) - 0.5), yy + sg * 0.024, z))
        w(K.kit_day_leo(pts, 0.0038).replace("day_leo = ", f"vine{sg + 1}{vi} = ", 1))

# ---- leaves (28), outward-facing on the slope surfaces
tilt_n = 90 - A
li = 0
for sg in (-1, 1):
    for i in range(11 if sg < 0 else 15):
        u = (i + 0.5) / 15
        x = -0.36 + 0.72 * ((i * 0.618) % 1.0)
        z = SLAB_Z + 0.07 + 0.50 * ((i * 0.381 + 0.15 * h(i + sg * 5, 30)) % 1.0)
        yy = (-HALF + M * (z - SLAB_Z)) if sg < 0 else (HALF - M * (z - SLAB_Z))
        yy += sg * 0.030
        size = 0.100 + 0.045 * h(i + sg * 9, 31)
        rz = 360 * h(i + sg * 3, 32)
        tn = (tilt_n if sg < 0 else -tilt_n) + 25 * (h(i, 33) - 0.5)
        t = K.kit_la_muop(size, 0 if h(i + sg, 34) > 0.45 else 1, seed=li * 13)
        w(place(t, f"la{li}", f"rot(0, 0, {rz:.1f}) | rot({tn:.1f}, 0, 0) | move({x:.3f}, {yy:.3f}, {z:.3f})", GB))
        li += 1

# ---- flowers (3), loofah gourds (2)
for fi, (fx, fz, sg) in enumerate(((-0.12, 0.50, -1), (0.20, 0.38, 1), (-0.28, 0.30, -1))):
    yy = ((-HALF + M * (fz - SLAB_Z)) if sg < 0 else (HALF - M * (fz - SLAB_Z))) + sg * 0.040
    w(place(K.kit_hoa_muop(1.8), f"hoa{fi}", f"rot(0, 0, {0 if sg < 0 else 180}) | rot({-20 if sg < 0 else 20}, 0, 0) | move({fx}, {yy:.3f}, {fz})", GB))
for qi, (qx, qz, sg) in enumerate(((0.05, BAR_Z[1], 1), (0.27, BAR_Z[1] - 0.01, 1))):
    yy = (HALF - M * (qz - SLAB_Z)) - 0.030
    w(place(K.kit_qua_muop(0.17 + 0.01 * qi, 0.036), f"qua{qi}", f"move({qx}, {yy:.3f}, {qz})", GB))
# tendrils
for ti, (tx, tz, sg) in enumerate(((-0.20, 0.52, -1), (0.12, 0.34, -1), (0.30, 0.56, 1), (-0.05, 0.60, 1))):
    yy = ((-HALF + M * (tz - SLAB_Z)) if sg < 0 else (HALF - M * (tz - SLAB_Z))) + sg * 0.04
    pts = [(tx + 0.012 * math.cos(a) * a / 3, yy + sg * (0.010 * math.sin(a)), tz + 0.006 * a) for a in [0.4 * k for k in range(14)]]
    w(f'tend{ti} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pts)}], r=0.0016) | {mat("vine_m", K.VINE_C, 0.8)} | group("{GB}")')
# grass sprouts
for si, (sx, sy) in enumerate(((0.38, -0.30), (-0.35, 0.30), (0.20, 0.38), (-0.10, -0.40), (0.42, 0.10), (0.05, 0.05))):
    for b in range(4):
        a = 90 * b + 25 * h(si * 4 + b, 40)
        w(f'sp{si}_{b} = cone(0.008, 0.001, {0.030 + 0.012 * h(si + b, 41):.3f}, segs=5, z0=0) | rot({12 + 10 * h(si + b, 42):.1f}, 0, {a:.1f}) | move({sx}, {sy}, {SLAB_Z}) | smooth(angle=70) | {mat("co_m", (0.50, 0.66, 0.24), 0.85)} | group("{GB}")')
print("\n".join(out))
