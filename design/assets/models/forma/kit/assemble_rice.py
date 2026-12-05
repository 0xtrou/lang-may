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


if LV == 2:
    K.CLUMP_SCALE = 1.05
    K.CLUMPS.update({"a": K._brush(3, 4, 2, 10), "b": K._brush(3, 4, 3, 40), "c": K._brush(3, 4, 2, 70)})
elif LV == 3:
    K.CLUMP_SCALE = 1.28
    K.CLUMPS.update({"a": K._brush(3, 4, 3, 10), "b": K._brush(3, 5, 3, 40), "c": K._brush(3, 4, 3, 70)})
    K.LEAF_COL[:] = [(0.55, 0.66, 0.22), (0.70, 0.74, 0.24), (0.85, 0.80, 0.28), (0.92, 0.78, 0.25)]
NOTCH = (0.14, 0.30)     # lv2: irrigation inlet cut through the front wall
def in_notch(x, y):
    return LV == 2 and NOTCH[0] - 0.03 < x < NOTCH[1] + 0.03 and y < -0.38

O = 0.50            # outer half extent
WH = 0.17           # wall height
WIN = 0.41          # inner half extent at the water line
w(f'_wo = box({2 * O}, {2 * O}, {WH}, z0=0) | bevel(vertical, 0.10, segs=4) | bevel(top_rim, 0.035, segs=3)')
w(f"_wi = loft([{sec(0.04, WIN, 0.06)}, {sec(WH - 0.04, WIN, 0.06)}, {sec(WH - 0.012, WIN + 0.01, 0.065)}, {sec(WH + 0.005, WIN + 0.02, 0.07)}])")
if LV == 2:
    w(f"_nt = box({NOTCH[1] - NOTCH[0]}, 0.22, 0.30, z0=0.092) | move({(NOTCH[0] + NOTCH[1]) / 2}, -0.45, 0)")
    w(f'wall = _wo | cut(_wi) | cut(_nt) | smooth(angle=85) | {mat("tuong", WALL, 0.95)} | group("{GB}")')
else:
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
            if side == 0 and NOTCH[0] - 0.04 < xc < NOTCH[1] + 0.04 and LV == 2:
                x += l + 0.002; i += 1; continue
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

# sky-reflection streaks (Fresnel-style, soft light blue, alpha 0.25), running along the screen-horizontal direction
for i, (sx_, sy_, ln_) in enumerate(((-0.12, 0.18, 0.22), (0.10, 0.05, 0.28), (-0.20, -0.10, 0.20), (0.18, -0.20, 0.24), (0.0, 0.30, 0.18), (-0.02, -0.28, 0.16))):
    w(f'refl{i} = box({ln_}, 0.022, 0.0015, z0={TZ + 0.070 + 0.0035}) | bevel(vertical, 0.004, segs=2) | rot(0, 0, 45) | move({sx_}, {sy_}, 0) | {mat("refl", (0.847, 0.933, 0.941), 0.05, 0.45)} | group("{GB}")')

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
N = 190
for i in range(N):
    t = 4.0 * i / N
    for off in (-0.022, 0.012, 0.040):
        x, y, ang = rsq(t, HW + off, 0.08)
        centres.append((x, y, WH + 0.010 - 0.4 * abs(off) * 0.2, 0.55 + 0.15 * h(i * 7 + int(off * 100), 3)))
centres = [c for c in centres if not in_notch(c[0], c[1])]
for ln in K._tuft_leaves("moss", GB, centres, 7, n=5):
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
for i in range(90):
    t = 4.0 * (i + 0.5 * h(i, 65)) / 90
    x, y, ang = rsq(t, WIN + 0.012, 0.075)
    ic.append((x, y, WH - 0.024 - 0.02 * h(i, 66), 0.6))
for ln in K._tuft_leaves("imoss", GB, ic, 91, n=5):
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
for q in (1, 2, 3, 4):
    w(f'fern{q} = inst(_fern{q}, at={lst(fp)}, rot={lst(fr)}, scale={lst(fs)}, group="{GB}")')
lp, lr_, ls_ = [], [], []
for k, (x, y, az) in enumerate(((0.08, -0.50, 0), (-0.30, -0.50, 0), (0.50, 0.05, 90), (-0.50, -0.05, 270))):
    for b in range(3):
        lp.append((x + 0.012 * (b - 1), y - 0.004, 0.100 + 0.018 * b)); lr_.append((-(70 + 10 * b), 0, az + 12 * (b - 1))); ls_.append((1.1,) * 3)
w(f'_rl = sweep([(0.020,0),(0.014,0.006),(0,0.008),(-0.014,0.006),(-0.020,0),(0,-0.003)], bezier([(0,0,0),(0,0.004,0.014),(0,0.016,0.026),(0,0.034,0.030)], segs=3), scale_end=1.6) | smooth(angle=85) | {mat("lato", (0.36, 0.64, 0.20), 0.85)}')
w(f'rl = inst(_rl, at={lst(lp)}, rot={lst(lr_)}, scale={lst(ls_)}, group="{GB}")')

# ---- 6 x 7 compact V clumps
cols = [(-2.5 + i) * 0.12 for i in range(6)]
rows = [(-3 + j) * 0.105 for j in range(7)]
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
hut_zone = lambda x, y: LV == 3 and y > 0.14 and x > -0.03
for j, y in enumerate(rows):
    for i, x in enumerate(cols):
        if hut_zone(x, y):
            k += 1
            continue
        v = "abc"[int(h(k, 3) * 3) % 3]
        w(xf_text(K.clump(v, f"khom_{v}"), f"k{k}", x + (h(k, 1) - 0.5) * 0.012, y + (h(k, 2) - 0.5) * 0.012, 0.140, 360 * h(k, 4), G))
        p_ear, n_ear = {1: (0.30, 2), 2: (0.55, 3), 3: (1.01, 4)}[LV]
        if MODE != "green" and h(k, 30) < p_ear:
            for e in range(n_ear):
                w(xf_text(K.kit_bong_lua_chin(), f"ear{k}_{e}", x, y, 0.190 + 0.03 * (LV - 1), 360 * h(k * 7 + e, 31), G + "/ready_overlay"))
        k += 1

if LV == 2:
    # irrigation channel through the notch (mud bed + one thin water plane) and a flat bamboo plank bridge over it; bamboo scoop at the front-left corner
    cxn = (NOTCH[0] + NOTCH[1]) / 2
    w(f'chbed = box({NOTCH[1] - NOTCH[0] + 0.02}, 0.14, 0.020, z0=0.085) | smooth(angle=85) | move({cxn}, -0.44, 0) | {mat("bun", (0.69, 0.54, 0.35), 1.0)} | group("{GB}")')
    w(f'chwater = box({NOTCH[1] - NOTCH[0]}, 0.14, 0.004, z0=0.155) | move({cxn}, -0.44, 0) | {mat("nuoc", (0.612, 0.784, 0.816), 0.05, 0.50)} | group("{GB}")')
    w(xf_text(K.kit_cau_van(), "cau", cxn, -0.43, WH - 0.004, 90, GB))
    w(xf_text(K.kit_gau_tre(), "gau", -0.40, -0.57, 0.0, 0, GB))
if LV == 3:
    # raised soil mound at the back right with watch hut and straw heap; scarecrow among the rice
    w(f'_mound = revolve([(0,0),(0.19,0),(0.205,0.012),(0.195,0.040),(0.15,0.062),(0,0.066)], segs=18) | scale(1.0, 0.85, 1.0) | smooth(angle=70) | {mat("go", (0.66, 0.48, 0.30), 0.95)}')
    w(f'mound = _mound | move(0.15, 0.255, 0.108) | group("{GB}")')
    w(xf_text(K.kit_leu_ra(), "leu", 0.22, 0.25, 0.172, 0, GB))
    w(xf_text(K.kit_u_rom(), "urom", 0.01, 0.27, 0.172, 0, GB))
    w(xf_text(K.kit_bu_nhin(), "bunhin", -0.18, 0.06, 0.110, 20, GB))

# ---- bamboo stake on the bund top at the back corner, ~2.5x wall height, with twine
w(xf_text(K.kit_coc_tre(0.22), "coc", -0.41, 0.41, WH - 0.010, 0, GB))
print("\n".join(out))
