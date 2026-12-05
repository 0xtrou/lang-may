"""struct_ruonglua_lv1 v2 per forma-style-guide section 12 (owner target image): NO base slab; solid orange-brown wall (#B9733A) with
soft embedded stone bumps; thick continuous moss mane with long draping fringe + small ferns + round-leaf plants; bright water over
orange mud; 6x7 compact V-shaped clumps; stake on the bund at the back corner. Python assembly of Forma text (Forma has no `load`).
Usage: python3 -I assemble_rice.py [full|green] [1|2|3] > struct_ruonglua_lvN_v2.forma
"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_lib as K
from kit_lib import h, f, lst, mat

MODE = sys.argv[1] if len(sys.argv) > 1 else "full"
LV = int(sys.argv[2]) if len(sys.argv) > 2 else 1
G = f"struct_ruonglua_lv{LV}"
GB = G + "/base"
WALL = (0.77, 0.684, 0.481)      # #B9733A
WALL_TOP = (0.788, 0.541, 0.306)  # #C98A4E
out = [f"# struct_ruonglua_lv{LV} v2 (section 12). Sinh boi assemble_rice.py."]
w = out.append


def rr(half, r, n=4):
    pts = []
    for cx, cy, a0 in ((half - r, half - r, 0), (-(half - r), half - r, 90), (-(half - r), -(half - r), 180), (half - r, -(half - r), 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def sec(z, half, r):
    return "(%.3f,[%s])" % (z, ",".join("(%.3f,%.3f)" % p for p in rr(half, r)))


def thin_leaves(scale, half_width=0.0042):
    """Same leaf kit, thin slender blades: effective half-width after the clump scale = half_width (full width ~0.008)."""
    K.CLUMP_SCALE = scale
    for v in K.LEAF_VARIANTS:
        pts, _hw = K.LEAF_VARIANTS[v]
        K.LEAF_VARIANTS[v] = (pts, half_width / scale)


if LV == 1:
    # narrower (-25 %), stiffer-looking blades replaced by curved ones: outer blades bend out 30-50 degrees, drooping ones more
    K.LEAF_VARIANTS["a"] = ([(0, 0, 0), (0, 0.001, 0.05), (0, 0.006, 0.10), (0, 0.018, 0.146)], 0.0090)
    K.LEAF_VARIANTS["b"] = ([(0, 0, 0), (0, 0.003, 0.05), (0, 0.018, 0.10), (0, 0.048, 0.132)], 0.0090)
    K.LEAF_VARIANTS["c"] = ([(0, 0, 0), (0, 0.007, 0.05), (0, 0.034, 0.095), (0, 0.090, 0.105)], 0.0090)
if LV == 2:
    thin_leaves(1.40)       # blade length 0.15 * 1.4 = 0.21
    K.CLUMPS.update({"a": K._brush(4, 6, 4, 10), "b": K._brush(4, 6, 5, 40), "c": K._brush(4, 6, 4, 70)})   # 14-15 leaves, many drooping
    K.LEAF_COL[:] = [(0.52, 0.64, 0.26), (0.64, 0.80, 0.28), (0.74, 0.86, 0.30), (0.82, 0.90, 0.32), (0.88, 0.94, 0.36)]   # #6FA83A -> #B8D84A, lifted for thin blades
elif LV == 3:
    thin_leaves(1.50, 0.0072)       # broader smooth blades, length 0.225, clump ~0.27 tall (D-025: rice height per concept)
    K.CLUMPS.update({"a": K._brush(3, 5, 4, 10), "b": K._brush(3, 5, 4, 40), "c": K._brush(3, 5, 4, 70)})
    K.LEAF_COL[:] = [(0.60, 0.62, 0.30), (0.85, 0.88, 0.38), (0.90, 0.90, 0.40), (0.95, 0.91, 0.42), (1.0, 0.92, 0.46)]   # #CED870 lower -> #F2E27A upper
    K.LEAF_EMIS = 0.10   # #A8B840 -> #E0C850, lifted for thin blades
NOTCH = (0.14, 0.30)     # lv2: irrigation inlet cut through the front wall
def in_notch(x, y):
    return False

O = 0.50            # outer half extent
WH = 0.17           # wall height
WIN = 0.41          # inner half extent at the water line
w(f'_wo = box({2 * O}, {2 * O}, {WH}, z0=0) | bevel(vertical, 0.10, segs=4) | bevel(top_rim, 0.035, segs=3)')
w(f"_wi = loft([{sec(0.04, WIN, 0.06)}, {sec(WH - 0.04, WIN, 0.06)}, {sec(WH - 0.012, WIN + 0.01, 0.065)}, {sec(WH + 0.005, WIN + 0.02, 0.07)}])")
w(f'wall = _wo | cut(_wi) | smooth(angle=85) | {mat("tuong", WALL, 0.95)} | group("{GB}")')

# ---- stone bumps embedded ~40% into the wall (soft lumps, faint seams)
K.STONE_TONES[:] = [((0.79, 0.684, 0.494), "da1"), ((0.76, 0.649, 0.455), "da2"), ((0.81, 0.708, 0.52), "da3"), ((0.71, 0.614, 0.442), "da4")]
w(K._da_protos("dr", GB)[0]); [w(l) for l in K._da_protos("dr", GB)[1:]]
stones = []
R = 0.10   # corner radius of the outer face
SIZE = 0.95
for side in range(4):
    for row, z in enumerate((0.040, 0.100)):
        x = -(O - R) - 0.01 + (0.035 if row % 2 else 0.0)
        i = 0
        while True:
            l, hh, d = K.DA_VAR[int(h(side * 40 + row * 9 + i, 1) * 5) % 5]
            l, hh, d = l * SIZE, hh * SIZE * 1.35, d * SIZE
            if x + l > (O - R) + 0.01:
                break
            xc = x + l / 2
            yc = -O + d * 0.02               # embedded: centre almost on the face so ~40% sinks into the wall
            c, s_ = math.cos(math.radians(90 * side)), math.sin(math.radians(90 * side))
            stones.append((xc * c - yc * s_, xc * s_ + yc * c, z, l, hh, d, 90 * side + (h(side * 40 + row * 9 + i, 4) - 0.5) * 8, 7 + (h(i, 5) - 0.5) * 4))
            x += l + 0.002
            i += 1
# corner arcs
for cxy, a0 in (((O - R, -(O - R)), 270), ((O - R, O - R), 0), ((-(O - R), O - R), 90), ((-(O - R), -(O - R)), 180)):
    for row, z in enumerate((0.040, 0.100)):
        for j in range(4):
            ang = math.radians(a0 + 8 + 74 * (j + 0.5 * (row % 2)) / 4)
            l, hh, d = K.DA_VAR[int(h(a0 + row * 7 + j, 1) * 5) % 5]
            l, hh, d = l * 0.8, hh * SIZE * 0.95, d * SIZE
            rad = R - d * 0.40 + 0.05
            stones.append((cxy[0] + R * math.cos(ang) - d * 0.0, cxy[1] + R * math.sin(ang), z, l, hh, d, math.degrees(ang) + 90, 7))
for ln in K._da_insts("dr", GB, stones):
    w(ln)

# ---- mud bed + bright transparent water
w(K.kit_mat_nuoc(2 * WIN - 0.02).replace("\n", "\n") .split("\n", 1)[1].replace(f'group("kit_mat_nuoc")', f'group("{GB}")').replace("box(", "box(", 1)) if False else None
nu = K.kit_mat_nuoc(2 * WIN - 0.02)
TZ = 0.085
BODY = []
for ln in nu.split("\n"):
    if not ln or ln.startswith("#"):
        continue
    ln = ln.replace('group("kit_mat_nuoc")', f'group("{GB}")')
    BODY.append(ln)
# translate by TZ via a global transform: wrap each non-proto part with move; instance sets get z offset
TUP = re.compile(r"\(([-\d\.]+), ([-\d\.]+), ([-\d\.]+)\)")
for ln in BODY:
    name = ln.split(" = ")[0]
    if "inst(" in ln:
        m = re.search(r"at=\[(.*?)\](?=, (?:rot|scale|group))", ln)
        ln = ln.replace(m.group(0), "at=[" + TUP.sub(lambda mm: "(%s, %s, %.3f)" % (mm[1], mm[2], float(mm[3]) + TZ), m.group(1)) + "]")
    elif not name.startswith("_"):
        ln = ln.replace(" | mat(", f" | move(0, 0, {TZ}) | mat(", 1)
    w(ln)

# (reflection streaks removed: hard white rectangles, the URP water shader reflects in game)

# ---- moss mane: layer 1 = solid mossy mound ring over the wall top spilling over the rim (+ round drooping lobes), layer 2 = dense SHORT tufts
HW = 0.465
def rsq(t, half, rad):
    side = int(t) % 4; u = t - int(t)
    L = 2 * (half - rad); arc = math.pi * rad / 2
    d = u * (L + arc)
    if side == 0:
        if d < L: return (-(half - rad) + d, -half, 0.0)
        a = (d - L) / rad; return ((half - rad) + rad * math.sin(a), -(half - rad) - rad * math.cos(a), 0.0)
    if side == 1:
        if d < L: return (half, -(half - rad) + d, 90.0)
        a = (d - L) / rad; return ((half - rad) + rad * math.cos(a), (half - rad) + rad * math.sin(a), 90.0)
    if side == 2:
        if d < L: return ((half - rad) - d, half, 180.0)
        a = (d - L) / rad; return (-(half - rad) - rad * math.sin(a), (half - rad) + rad * math.cos(a), 180.0)
    if d < L: return (-half, (half - rad) - d, 270.0)
    a = (d - L) / rad; return (-(half - rad) - rad * math.cos(a), -(half - rad) - rad * math.sin(a), 270.0)

MOSS_BASE = (0.658, 0.688, 0.424)   # #6E9A2C
w(f'_mo = box({2 * O + 0.016}, {2 * O + 0.016}, 0.060, z0={WH - 0.040}) | bevel(vertical, 0.11, segs=4) | bevel(top_rim, 0.028, segs=3)')
w(f"_mi = loft([{sec(WH - 0.05, WIN + 0.03, 0.07)}, {sec(WH + 0.03, WIN + 0.03, 0.07)}])")
w(f'mosbase = _mo | cut(_mi) | smooth(angle=85) | {mat("reunen", MOSS_BASE, 0.9)} | group("{GB}")')
# hanging mane fringe over the outer rim: soft pointed blades 0.03-0.05 long curving outward then down (two staggered rows)
fp2, fr2, fs2 = [], [], []
for row, (off, zz, nn) in enumerate(((0.000, WH + 0.006, 190), (-0.012, WH + 0.012, 170))):
    for i in range(nn):
        t = 4.0 * (i + 0.5 * h(i + row * 300, 71)) / nn
        x, y, side_ang = rsq(t, O + off, 0.10)
        # outward azimuth: front side (0) faces -y ... local +y of the blade must point outward
        sidei = int(t) % 4
        nx, ny = [(0, -1), (1, 0), (0, 1), (-1, 0)][sidei]
        if abs(x) > O - 0.09 and abs(y) > O - 0.09:       # corner arc: normal from the centre of the corner circle
            cxq = (O - 0.10) * (1 if x > 0 else -1); cyq = (O - 0.10) * (1 if y > 0 else -1)
            ll = math.hypot(x - cxq, y - cyq) or 1; nx, ny = (x - cxq) / ll, (y - cyq) / ll
        th = math.degrees(math.atan2(-nx, ny)) + (h(i + row * 300, 72) - 0.5) * 24
        fp2.append((x, y, zz + 0.012 * h(i + row * 300, 73))); fr2.append((0, 0, th)); sc_ = 0.75 + 0.55 * h(i + row * 300, 74); fs2.append((sc_,) * 3)
w(f'_fr1 = sweep([(0.0095,0),(0,0.005),(-0.0095,0)], bezier([(0,0,0),(0,0.010,0.003),(0,0.020,-0.012),(0,0.024,-0.040)], segs=3), scale_end=0.12) | smooth(angle=85) | {mat("fr1", mul_(K.MOSS_TONES[0]) if False else (0.79, 0.84, 0.41), 0.85)}')
w(f'_fr2 = sweep([(0.0095,0),(0,0.005),(-0.0095,0)], bezier([(0,0,0),(0,0.010,0.003),(0,0.020,-0.012),(0,0.024,-0.040)], segs=3), scale_end=0.12) | smooth(angle=85) | {mat("fr2", (0.62, 0.72, 0.32), 0.85)}')
sel1 = [i for i in range(len(fp2)) if i % 3 != 0]; sel2 = [i for i in range(len(fp2)) if i % 3 == 0]
sel1 = [i for i in sel1 if not in_notch(fp2[i][0], fp2[i][1])]; sel2 = [i for i in sel2 if not in_notch(fp2[i][0], fp2[i][1])]
w(f'fringe1 = inst(_fr1, at={lst([fp2[i] for i in sel1])}, rot={lst([fr2[i] for i in sel1])}, scale={lst([fs2[i] for i in sel1])}, group="{GB}")')
w(f'fringe2 = inst(_fr2, at={lst([fp2[i] for i in sel2])}, rot={lst([fr2[i] for i in sel2])}, scale={lst([fs2[i] for i in sel2])}, group="{GB}")')
bp_, bs_ = [], []
for i in range(100):
    t = 4.0 * (i + 0.5 * h(i, 51)) / 100
    x, y, ang = rsq(t, HW + (h(i, 52) - 0.5) * 0.05, 0.08)
    bp_.append((x, y, WH - 0.004)); r_ = 0.026 + 0.012 * h(i, 53); bs_.append((r_ * 1.2, r_, r_ * 0.9))
w(f'_bump = revolve([(0,0),(1.0,0.25),(0.8,0.75),(0,1.0)], segs=6) | smooth(angle=85) | {mat("bump", (0.764, 0.767, 0.485), 0.9)}')
keep_ = [i for i in range(len(bp_)) if not in_notch(bp_[i][0], bp_[i][1])]
bp_ = [bp_[i] for i in keep_]; bs_ = [bs_[i] for i in keep_]
w(f'bump = inst(_bump, at={lst(bp_)}, scale={lst(bs_)}, group="{GB}")')
K.MOSS_TONES[:] = [(0.816, 0.809, 0.553), (0.791, 0.788, 0.519), (0.711, 0.728, 0.454), (0.478, 0.558, 0.314)]   # tops #B5CC45 ... base #6E9A2C
centres = []
N = 190 if LV == 1 else 120
MN = 5 if LV == 1 else 4
for i in range(N):
    t = 4.0 * i / N
    for off in (-0.022, 0.012, 0.040):
        x, y, ang = rsq(t, HW + off, 0.08)
        centres.append((x, y, WH + 0.010 - 0.4 * abs(off) * 0.2, 0.55 + 0.15 * h(i * 7 + int(off * 100), 3)))
centres = [c for c in centres if not in_notch(c[0], c[1])]
for ln in K._tuft_leaves("moss", GB, centres, 7, n=MN):
    w(ln)

# inner wall: round moss lobes + short tufts so moss touches the water (no bare inner wall)
ilp, ils = [], []
for i in range(110):
    t = 4.0 * (i + 0.4 * h(i, 61)) / 110
    x, y, ang = rsq(t, WIN + 0.012, 0.075)
    ilp.append((x, y, WH - 0.012 - 0.030 * h(i, 62))); r_ = 0.016 + 0.010 * h(i, 63); ils.append((r_ * 1.3, r_, r_ * 1.5))
w(f'_ilobe = revolve([(0,0),(0.9,0.2),(1.0,0.55),(0.55,0.92),(0,1.0)], segs=6) | smooth(angle=85) | {mat("ilobe", MOSS_BASE, 0.9)}')
w(f'ilobe = inst(_ilobe, at={lst(ilp)}, scale={lst(ils)}, group="{GB}")')
ic = []
for i in range(90 if LV == 1 else 64):
    t = 4.0 * (i + 0.5 * h(i, 65)) / (90 if LV == 1 else 64)
    x, y, ang = rsq(t, WIN + 0.012, 0.075)
    ic.append((x, y, WH - 0.024 - 0.02 * h(i, 66), 0.6))
for ln in K._tuft_leaves("imoss", GB, ic, 91, n=MN):
    w(ln)

# ---- small ferns (fan tufts) at corners and along the bund + round-leaf plants on the outer face
fern_pos = [(-0.37, 0.43), (0.40, 0.43), (-0.43, -0.20), (0.43, -0.30), (-0.05, 0.45), (0.15, -0.46)]
fp, fr, fs = [], [], []
for k, (x, y) in enumerate(fern_pos):
    for b in range(9):
        a = 360 * (b + 0.4 * h(k * 9 + b, 1)) / 9
        fp.append((x, y, WH + 0.010)); fr.append((-(18 + 14 * h(k * 9 + b, 2)), 0, a + 90)); fs.append(((0.95 + 0.30 * h(k * 9 + b, 3)) * 0.50,) * 3)
lines = K.leaf_parts("c", "_fern")
for ln in lines:
    w(ln.replace("lua", "fern"))
for q in range(1, K.NP + 1):
    w(f'fern{q} = inst(_fern{q}, at={lst(fp)}, rot={lst(fr)}, scale={lst(fs)}, group="{GB}")')
lp, lr_, ls_ = [], [], []
for k, (x, y, az) in enumerate(((0.08, -0.50, 0), (-0.30, -0.50, 0), (0.50, 0.05, 90), (-0.50, -0.05, 270))):
    for b in range(3):
        lp.append((x + 0.012 * (b - 1), y - 0.004, 0.100 + 0.018 * b)); lr_.append((-(70 + 10 * b), 0, az + 12 * (b - 1))); ls_.append((1.1,) * 3)
w(f'_rl = sweep([(0.020,0),(0.014,0.006),(0,0.008),(-0.014,0.006),(-0.020,0),(0,-0.003)], bezier([(0,0,0),(0,0.004,0.014),(0,0.016,0.026),(0,0.034,0.030)], segs=3), scale_end=1.6) | smooth(angle=85) | {mat("lato", (0.36, 0.64, 0.20) if LV != 3 else (0.58, 0.72, 0.30), 0.85)}')
w(f'rl = inst(_rl, at={lst(lp)}, rot={lst(lr_)}, scale={lst(ls_)}, group="{GB}")')

# ---- 6 x 7 compact V clumps
cols = [(-2.5 + i) * 0.12 for i in range(6)] if LV == 1 else [(-3 + i) * 0.10 for i in range(7)]
rows = [(-3 + j) * 0.105 for j in range(7)] if LV == 1 else [(-3 + j) * 0.09 for j in range(7)]
if LV == 3:
    cols = [(-3.5 + i) * 0.105 for i in range(8)]; rows = [(-3.5 + j) * 0.105 for j in range(8)]
def xf_text(text, sfx, tx, ty, tz, th, grp):
    th_r = math.radians(th); c, s_ = math.cos(th_r), math.sin(th_r)
    for pn in set(re.findall(r"^(_\w+) = ", text, re.M)):
        text = re.sub(r"(?<![\w])" + re.escape(pn) + r"(?![\w])", f"{pn}_{sfx}", text)
    res = []
    for line in text.split("\n"):
        if not line or line.startswith("#"):
            continue
        name = line.split(" = ")[0]
        if "inst(" in line:
            m = re.search(r"at=\[(.*?)\](?=, (?:rot|scale|group))", line)
            line = line.replace(m.group(0), "at=[" + TUP.sub(lambda mm: "(%.3f, %.3f, %.3f)" % (float(mm[1]) * c - float(mm[2]) * s_ + tx, float(mm[1]) * s_ + float(mm[2]) * c + ty, float(mm[3]) + tz), m.group(1)) + "]")
            m = re.search(r"rot=\[(.*?)\](?=, (?:scale|group))", line)
            if m:
                line = line.replace(m.group(0), "rot=[" + TUP.sub(lambda mm: "(%s, %s, %.3f)" % (mm[1], mm[2], float(mm[3]) + th), m.group(1)) + "]")
        elif not name.startswith("_") and " | mat(" in line:
            line = line.replace(" | mat(", f" | rot(0, 0, {th:.3f}) | move({tx:.3f}, {ty:.3f}, {tz:.3f}) | mat(", 1)
        if not name.startswith("_"):
            line = re.sub(r"^(\w+) = ", lambda mm: f"{mm.group(1)}_{sfx} = ", line, count=1)
        line = re.sub(r'group\("[^"]*"\)', f'group("{grp}")', line)
        res.append(line)
    return "\n".join(res)

k = 0
CL = {}
SC_POS = (-0.14, -0.28)
hut_zone = lambda x, y: LV == 3 and ((y > 0.14 and x > -0.03) or math.hypot(x - SC_POS[0], y - SC_POS[1]) < 0.13)
GRAIN_GREEN = (0.784, 0.816, 0.314)   # #C8D050 young heading ears (lv2)
GRAIN_GOLD = (0.980, 0.863, 0.353)   # #FADC5A    # #F0C030 intended; lifted so the render reads golden yellow, not orange
for j, y in enumerate(rows):
    for i, x in enumerate(cols):
        if hut_zone(x, y):
            k += 1
            continue
        v = "abc"[int(h(k, 3) * 3) % 3]
        CL.setdefault(v, []).append((x + (h(k, 1) - 0.5) * 0.012, y + (h(k, 2) - 0.5) * 0.012, 0.150, 360 * h(k, 4)))
        if LV == 1:
            if MODE != "green" and h(k, 30) < 0.30:
                for e in range(2):
                    w(xf_text(K.kit_bong_lua_chin((0.98, 0.86, 0.35), 0.8, 0, 0.8, True, 0.0, 14), f"ear{k}_{e}", x, y, 0.150 + 0.045, (135 if h(k * 7 + e, 32) < 0.5 else -45) + 70 * (h(k * 7 + e, 31) - 0.5), G + "/ready_overlay"))
        elif LV == 2:
            for e in range(2 + (1 if h(k, 33) > 0.6 else 0)):     # 2-3 young green-yellow ears per clump (part of the green state)
                w(xf_text(K.kit_bong_lua_chin(GRAIN_GREEN, 1.0, 0, 0.72, False, 0.0, 9), f"ear{k}_{e}", x, y, 0.140 + 0.12, 360 * h(k * 7 + e, 31), G))
        else:
            # lv3 = ripe field: 4-6 slender hook-shaped ears per clump, in the base group so the green frame is golden too
            for e in range(5 + int(h(k, 33) * 2)):
                w(xf_text(K.kit_bong_lua_chin(GRAIN_GOLD, 1.2, 0, 1.0, True, 0.32, 18), f"ear{k}_{e}", x + (h(k * 3 + e, 41) - 0.5) * 0.04, y + (h(k * 3 + e, 42) - 0.5) * 0.04, 0.140 + 0.150 + 0.03 * h(k * 7 + e, 43), 360 * h(k * 7 + e, 31), G))
        k += 1

_cp = [(px_, py_, 0.1515) for pl_ in CL.values() for (px_, py_, pz_, th_) in pl_]
w(f'_collar = revolve([(0,0),(0.020,0),(0.017,0.004),(0.012,0.009),(0.008,0.0105),(0,0.0105)], segs=16) | smooth(angle=70) | {mat("bun_collar", (0.66, 0.54, 0.38), 1.0)}')
w(f'collar = inst(_collar, at={lst(_cp)}, group="{G}")')
for v_, pl_ in CL.items():
    w(K.clump_multi(v_, pl_).replace('group="base"', f'group="{G}"'))

if LV == 2:
    # L-shaped irrigation channel OUTSIDE the wall (right + front), width 0.10, with a low mossy outer bank (~1/2 wall height)
    X0 = -0.30
    SOIL2 = (0.78, 0.58, 0.40)
    w(f'soilbody = box({0.67 - X0:.3f}, 0.17, 0.05, z0=0, at=({(X0 + 0.67) / 2:.3f}, -0.585, 0)) | bevel(all, 0.020, segs=6) | smooth(angle=60) | {mat("dat_s", SOIL2, 0.95)} | group("{GB}")')
    w(f'soilbody2 = box(0.17, 1.17, 0.05, z0=0, at=(0.585, -0.085, 0)) | bevel(all, 0.020, segs=6) | smooth(angle=60) | {mat("dat_s", SOIL2, 0.95)} | group("{GB}")')
    for nm_, bx, by, sx_, sy_ in (("lf", (X0 + 0.60) / 2, -0.55, 0.60 - X0, 0.10), ("lr", 0.55, -0.05, 0.10, 1.10)):
        w(f'{nm_}bed = box({sx_:.3f}, {sy_:.3f}, 0.022, z0=0.038) | smooth(angle=70) | move({bx:.3f}, {by:.3f}, 0) | {mat("bun_c", (0.50, 0.36, 0.22), 1.0)} | group("{GB}")')
        w(f'{nm_}water = box({sx_:.3f}, {sy_:.3f}, 0.004, z0=0.066) | move({bx:.3f}, {by:.3f}, 0) | {mat("nuoc", (0.612, 0.784, 0.816), 0.05, 0.50)} | group("{GB}")')
    import math as _m
    def _semi(r_, hgt):
        return "[" + ",".join("(%.4f,%.4f)" % (r_ * _m.cos(_m.pi * (1 - t / 8)), hgt * _m.sin(_m.pi * (1 - t / 8))) for t in range(9)) + "]"
    for nm_, ax, bx, by, ln_ in (("bf", "x", (X0 + 0.67) / 2, -0.640, 0.67 - X0), ("br", "y", 0.640, -0.085, 1.17)):
        rot_ = "rot(0, 0, 0)" if ax == "x" else "rot(0, 0, 90)"
        w(f'{nm_} = extrude2d({_semi(0.040, 0.075)} + [(0.0,0.0)], 0, {ln_:.3f}) | rot(90, 0, 0) | rot(0, 0, 0) | move(0, 0, 0) | smooth(angle=70) | {mat("dat_b", (0.74, 0.55, 0.36), 0.95)} | group("{GB}")') if False else None
        pr = "[(%.4f,%.4f)]" % (0, 0)
        w(f'{nm_} = box({ln_:.3f}, 0.080, 0.075, z0=0.050, at=(0, 0, 0)) | bevel(all, 0.034, segs=10) | smooth(angle=50) | {rot_} | move({bx:.3f}, {by:.3f}, 0) | {mat("dat_b", (0.74, 0.55, 0.36), 0.95)} | group("{GB}")')
    bc = []
    for i in range(70 if False else 46):
        t = i / 45
        bc.append((X0 + 0.02 + (0.67 - X0 - 0.04) * t, -0.635 + (h(i, 91) - 0.5) * 0.03, 0.128, 0.9))
        bc.append((0.635 + (h(i, 92) - 0.5) * 0.03, -0.64 + 1.12 * t, 0.128, 0.9))
    K.MOSS_TONES[:] = K.MOSS_TONES
    for ln in K._tuft_leaves("bmoss", GB, bc, 301, n=9):
        w(ln)
    PL = (0.80, 0.68, 0.48)       # light tan (desaturated: sun + saturation 1.10 push it orange)
    BX, BY, BZ = 0.585, -0.20, 0.157
    for p_ in range(6):
        jz = (h(p_, 71) - 0.5) * 0.004; jr = (h(p_, 72) - 0.5) * 4
        w(f'plank{p_} = box(0.270, 0.0235, 0.011, z0=0.0, at=(0, {(p_ - 2.5) * 0.0275:.4f}, {jz:.4f})) | bevel(all, 0.002, segs=2) | smooth(angle=60) | rot(0, -4, {jr:.2f}) | move({BX}, {BY}, {BZ}) | {mat("van_go", (PL[0] - 0.02 * (p_ % 2), PL[1] - 0.02 * (p_ % 2), PL[2] - 0.015 * (p_ % 2)), 0.9)} | group("{GB}")')
    for b_ in (-0.085, 0.085):
        w(f'batten{0 if b_ < 0 else 1} = box(0.020, 0.176, 0.012, z0=-0.011, at=({b_}, 0, 0)) | bevel(all, 0.002, segs=2) | smooth(angle=60) | rot(0, -4, 0) | move({BX}, {BY}, {BZ}) | {mat("van_go2", (0.70, 0.58, 0.40), 0.9)} | group("{GB}")')
    for kx in (-0.085, 0.085):
        for ky in (-0.083, 0.083):
            w(f'knot{int(kx > 0)}{int(ky > 0)} = revolve([(0,0),(0.010,0),(0.012,0.004),(0.009,0.009),(0,0.011)], segs=12) | move({kx}, {ky}, 0.010) | rot(0, -4, 0) | move({BX}, {BY}, {BZ}) | {mat("day_cau", (0.66, 0.54, 0.36), 0.9)} | group("{GB}")')
    if os.environ.get("FORMA_PROPS"):      # default: scoop from Tripo (ruong_gau_v1.glb)
        w(xf_text(K.kit_gau_tre(), "gau", -0.43, -0.57, 0.0, 0, GB))
if LV == 3:
    w(f'_mound = revolve([(0,0),(0.19,0),(0.205,0.012),(0.195,0.040),(0.15,0.062),(0,0.066)], segs=18) | scale(1.0, 0.85, 1.0) | smooth(angle=70) | {mat("go", (0.66, 0.48, 0.30), 0.95)}')
    w(f'mound = _mound | move(0.15, 0.255, 0.108) | group("{GB}")')
    w(xf_text(K.kit_leu_ra(), "leu", 0.21, 0.26, 0.172, 0, GB))
    w(xf_text(K.kit_u_rom(), "urom", -0.005, 0.285, 0.172, 0, GB))
    if os.environ.get("FORMA_PROPS"):      # default: scarecrow comes from Tripo (design/assets/models/forma/tripo/ruong_bunhin_v1.glb), merged by merge_glb.py
        w(xf_text(K.kit_bu_nhin(), "bunhin", SC_POS[0], SC_POS[1], 0.108, 20, GB))
    for q, (px, py) in enumerate(((0.30, -0.46), (-0.20, -0.47), (0.47, 0.20), (-0.47, 0.18), (0.10, 0.47))):
        w(xf_text(re.sub(r'mat\("co", color=\([^)]*\)', 'mat("co", color=(0.30, 0.486, 0.07)', K.kit_bui_co()), f"buico{q}", px, py, WH + 0.004, 40 * q, GB))

# ---- bamboo stake on the bund top at the back corner, ~2.5x wall height, with twine
if LV != 2:
    _b0 = K.BAM; K.BAM = (0.79, 0.64, 0.37)       # pale straw bamboo ~#C9A25E lit
    w(xf_text(K.kit_doan_tre(0.22, 0.0208, (0.32, 0.64)), "coc", -0.41, 0.41, WH - 0.010, 0, GB))
    w(xf_text(K.kit_khop_buoc(0.0240, 4), "cocb", -0.41, 0.41, WH - 0.010 + 0.165, 0, GB))
    K.BAM = _b0
print("\n".join(out))
