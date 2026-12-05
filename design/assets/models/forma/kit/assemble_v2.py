"""struct_ruonglua_lv1 v2 per forma-style-guide section 12 (owner target image): NO base slab; solid orange-brown wall (#B9733A) with
soft embedded stone bumps; thick continuous moss mane with long draping fringe + small ferns + round-leaf plants; bright water over
orange mud; 6x7 compact V-shaped clumps; stake on the bund at the back corner. Python assembly of Forma text (Forma has no `load`).
Usage: python3 -I assemble_v2.py [full|green] > struct_ruonglua_lv1_v2.forma
"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_lib as K
from kit_lib import h, f, lst, mat

MODE = sys.argv[1] if len(sys.argv) > 1 else "full"
G = "struct_ruonglua_lv1"
GB = G + "/base"
WALL = (0.725, 0.451, 0.227)      # #B9733A
WALL_TOP = (0.788, 0.541, 0.306)  # #C98A4E
out = ["# struct_ruonglua_lv1 v2 (section 12). Sinh boi assemble_v2.py."]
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


O = 0.50            # outer half extent
WH = 0.22           # wall height
WIN = 0.36          # inner half extent at the water line
w(f'_wo = box({2 * O}, {2 * O}, {WH}, z0=0) | bevel(vertical, 0.10, segs=4) | bevel(top_rim, 0.035, segs=3)')
w(f"_wi = loft([{sec(0.04, WIN, 0.06)}, {sec(WH - 0.04, WIN, 0.06)}, {sec(WH - 0.012, WIN + 0.02, 0.07)}, {sec(WH + 0.005, WIN + 0.045, 0.08)}])")
w(f'wall = _wo | cut(_wi) | smooth(angle=85) | {mat("tuong", WALL, 0.95)} | group("{GB}")')

# ---- stone bumps embedded ~40% into the wall (soft lumps, faint seams)
K.STONE_TONES[:] = [((0.760, 0.490, 0.255), "da1"), ((0.725, 0.451, 0.227), "da2"), ((0.790, 0.530, 0.290), "da3"), ((0.690, 0.420, 0.205), "da4")]
w(K._da_protos("dr", GB)[0]); [w(l) for l in K._da_protos("dr", GB)[1:]]
stones = []
R = 0.10   # corner radius of the outer face
SIZE = 1.15
for side in range(4):
    for row, z in enumerate((0.034, 0.088, 0.142, 0.190)):
        x = -(O - R) - 0.01 + (0.035 if row % 2 else 0.0)
        i = 0
        while True:
            l, hh, d = K.DA_VAR[int(h(side * 40 + row * 9 + i, 1) * 5) % 5]
            l, hh, d = l * SIZE, hh * SIZE * 0.95, d * SIZE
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
    for row, z in enumerate((0.034, 0.088, 0.142, 0.190)):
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
TZ = 0.108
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

# ---- moss mane along the whole wall top: dense rows + long draping fringe outside and a short one inside
HW = (O + WIN) / 2 + 0.02       # wall-top centre line half extent (~0.45)
perim = []
def rsq(t, half, rad):
    """point on a rounded square of half extent `half`, corner radius rad, param t in [0,4)"""
    side = int(t) % 4; u = t - int(t)
    L = 2 * (half - rad); arc = math.pi * rad / 2; tot = L + arc
    d = u * (L + arc)
    cx = [(half - rad, -(half - rad)), (half - rad, half - rad), (-(half - rad), half - rad), (-(half - rad), -(half - rad))]
    # sides: 0 = front (y=-half), 1 = right (x=+half), 2 = back (y=+half), 3 = left (x=-half)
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

centres = []
N = 90
for i in range(N):
    t = 4.0 * i / N
    for off, zz, sc in ((-0.030, WH + 0.002, 1.3), (0.0, WH + 0.004, 1.3), (0.030, WH + 0.002, 1.3)):
        x, y, ang = rsq(t, HW + off, 0.075)
        if h(i * 3 + int(off * 100), 11) < 0.06:
            continue
        centres.append((x, y, zz, sc * (0.85 + 0.3 * h(i, 3))))
# outer fringe: long tufts hanging over the outer edge down 1/3-1/2 of the wall
for i in range(96):
    t = 4.0 * (i + 0.5 * h(i, 21)) / 96
    x, y, ang = rsq(t, O - 0.012, 0.09)
    centres.append((x, y, WH - 0.025 - 0.05 * h(i, 22), 1.5 * (0.9 + 0.4 * h(i, 23))))
# inner fringe
for i in range(60):
    t = 4.0 * (i + 0.5 * h(i, 31)) / 60
    x, y, ang = rsq(t, WIN + 0.02, 0.065)
    centres.append((x, y, WH - 0.015 - 0.02 * h(i, 32), 1.1))
K.MOSS_TONES[:] = [(0.560, 0.690, 0.170), (0.640, 0.780, 0.220), (0.720, 0.830, 0.270), (0.380, 0.500, 0.140)]   # #A8C23A ... base #6E8E2A
for ln in K._tuft_leaves("moss", GB, centres, 7, n=8):
    w(ln)

# ---- small ferns (fan tufts) at corners and along the bund + round-leaf plants on the outer face
fern_pos = [(-0.42, 0.42), (0.40, 0.43), (-0.43, -0.20), (0.43, -0.30), (-0.05, 0.45), (0.15, -0.46)]
fp, fr, fs = [], [], []
for k, (x, y) in enumerate(fern_pos):
    for b in range(9):
        a = 360 * (b + 0.4 * h(k * 9 + b, 1)) / 9
        fp.append((x, y, WH + 0.006)); fr.append((-(48 + 14 * h(k * 9 + b, 2)), 0, a + 90)); fs.append(((1.05 + 0.35 * h(k * 9 + b, 3)),) * 3)
lines = K.leaf_parts("c", "_fern")
for ln in lines:
    w(ln.replace("lua", "fern"))
for q in (1, 2, 3, 4):
    w(f'fern{q} = inst(_fern{q}, at={lst(fp)}, rot={lst(fr)}, scale={lst(fs)}, group="{GB}")')
lp, lr_, ls_ = [], [], []
for k, (x, y, az) in enumerate(((0.08, -0.50, 0), (-0.30, -0.50, 0), (0.50, 0.05, 90), (-0.50, -0.05, 270))):
    for b in range(3):
        lp.append((x + 0.012 * (b - 1), y - 0.004, 0.12 + 0.02 * b)); lr_.append((-(70 + 10 * b), 0, az + 12 * (b - 1))); ls_.append((1.1,) * 3)
w(f'_rl = sweep([(0.020,0),(0.014,0.006),(0,0.008),(-0.014,0.006),(-0.020,0),(0,-0.003)], bezier([(0,0,0),(0,0.004,0.014),(0,0.016,0.026),(0,0.034,0.030)], segs=3), scale_end=1.6) | smooth(angle=85) | {mat("lato", (0.36, 0.64, 0.20), 0.85)}')
w(f'rl = inst(_rl, at={lst(lp)}, rot={lst(lr_)}, scale={lst(ls_)}, group="{GB}")')

# ---- 6 x 7 compact V clumps
cols = [(-2.5 + i) * 0.098 for i in range(6)]
rows = [(-3 + j) * 0.082 for j in range(7)]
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
for j, y in enumerate(rows):
    for i, x in enumerate(cols):
        v = "abc"[int(h(k, 3) * 3) % 3]
        w(xf_text(K.clump(v, f"khom_{v}"), f"k{k}", x + (h(k, 1) - 0.5) * 0.012, y + (h(k, 2) - 0.5) * 0.012, 0.150, 360 * h(k, 4), G))
        if MODE != "green" and h(k, 30) < 0.30:
            for e in range(2):
                w(xf_text(K.kit_bong_lua_chin(), f"ear{k}_{e}", x, y, 0.168, 360 * h(k * 7 + e, 31), G + "/ready_overlay"))
        k += 1

# ---- bamboo stake on the bund top at the back corner, ~2.5x wall height, with twine
w(xf_text(K.kit_coc_tre(0.30), "coc", -0.40, 0.40, WH - 0.015, 0, GB))
print("\n".join(out))
