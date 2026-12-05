"""Rich generator for struct_ruonglua_lv1 (Forma-Pipe, Z-up, 1 unit = 1 m, pivot = tile centre, z=0). D-017 budget 15k tris.
Pure geometry (no alpha cards): 30 rice clumps x 7 swept curved leaves, ear = chain of beads on a drooping stalk (ready_overlay),
leafy fronds + round tufts + undulating lumps on the bund, earth lumps and round stones on the wall, ripple rings on the water.
Run: python3 -I gen_ruonglua_rich.py [full|green] > struct_ruonglua_lv1_rich.forma ; then postprocess_glb.py adds the empty fx_anchor.
"""
import math, sys

MODE = sys.argv[1] if len(sys.argv) > 1 else "full"
G = "struct_ruonglua_lv1"
GB = G + "/base"


def h(i, k=0):
    return (math.sin(i * 127.1 + k * 311.7) * 43758.5453) % 1.0


def f(v):
    return f"{v:.3f}"


def lst(items):
    return "[" + ", ".join("(" + ", ".join(f(c) for c in it) + ")" for it in items) + "]"


def rgb(c):
    return f"({c[0]:.3f}, {c[1]:.3f}, {c[2]:.3f})"


def rr(half, r, n=3):
    pts = []
    for cx, cy, a0 in ((half - r, half - r, 0), (-(half - r), half - r, 90), (-(half - r), -(half - r), 180), (half - r, -(half - r), 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def sec(z, half, r):
    return "(%.3f,[%s])" % (z, ",".join("(%.3f,%.3f)" % p for p in rr(half, r)))


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


# palette (style guide s3, brightened where ACES darkens)
DAT = (0.725, 0.463, 0.290); DAT2 = (0.600, 0.380, 0.240)
BUND = (0.612, 0.769, 0.353); BUND2 = (0.470, 0.690, 0.250); FROND = (0.400, 0.680, 0.220)
BUN = (0.600, 0.560, 0.420); NUOC = (0.624, 0.827, 0.816)
LUA = (0.500, 0.760, 0.250); LUA2 = (0.620, 0.840, 0.320)
CHIN = (0.886, 0.698, 0.227); HAT = (0.941, 0.784, 0.353)
TRE = (0.851, 0.698, 0.416); DOT = (0.722, 0.545, 0.271); ROM = (0.910, 0.761, 0.416)
STONE = (0.690, 0.640, 0.570)

o = []
w = o.append
w("# Ruong lua lv1 (rich, D-017). Sinh boi gen_ruonglua_rich.py, khong sua tay.")
CAKE_H, BUND_H = 0.11, 0.07
TOP = CAKE_H + BUND_H
WL = TOP - 0.025


def mat(name, c, rough=0.85, alpha=None):
    a = f", alpha={alpha}" if alpha is not None else ""
    return f'mat("{name}", color={rgb(c)}, roughness={rough}{a})'


# ---- base cake, bund (flared cutter), mud, water ---------------------------------------
w(f'dat = box(1.0, 1.0, {CAKE_H}, z0=0) | bevel(vertical, 0.10, segs=4) | bevel(top_rim, 0.035, segs=3) | smooth(angle=85) | {mat("dat", DAT, 0.9)} | group("{GB}")')
w(f"_bo = box(0.96, 0.96, {BUND_H}, z0={CAKE_H - 0.01}) | bevel(vertical, 0.09, segs=3) | bevel(top_rim, 0.03, segs=4)")
w(f"_bi = loft([{sec(0.06, 0.35, 0.06)}, {sec(TOP - 0.03, 0.35, 0.06)}, {sec(TOP - 0.012, 0.375, 0.07)}, {sec(TOP + 0.005, 0.40, 0.08)}])")
w(f'bo = _bo | cut(_bi) | smooth(angle=85) | {mat("bo", BUND, 0.85)} | group("{GB}")')
w(f'bun = box(0.72, 0.72, 0.02, z0={CAKE_H}) | bevel(vertical, 0.06, segs=2) | {mat("bun", BUN, 1.0)} | group("{GB}")')
w(f'nuoc = box(0.70, 0.70, 0.012, z0={f(WL)}) | bevel(vertical, 0.06, segs=3) | {mat("nuoc", NUOC, 0.05, 0.78)} | group("{GB}")')

# ---- earth lumps and round stones on the wall --------------------------------------------
lump_pos, lump_sc = [], []
stone_pos, stone_sc = [], []
perim = [((-0.5 + 0.5 * 0.0, 0), 0)]  # placeholder, positions computed below
k = 0
for side in range(4):
    for j in range(9):
        t = -0.36 + 0.72 * (j + 0.5 * h(k, 1)) / 9
        z = 0.025 + 0.06 * h(k, 2)
        out = 0.495 + 0.012 * h(k, 3)
        x, y = [(t, -out), (out, t), (-t, out), (-out, -t)][side]
        s = 0.045 + 0.025 * h(k, 4)
        target_pos, target_sc = (stone_pos, stone_sc) if j % 5 == 2 else (lump_pos, lump_sc)
        target_pos.append((x, y, z))
        target_sc.append((s, s, 0.95 * s))
        k += 1
w('_lump = revolve([(0,0),(1.0,0.15),(1.0,0.60),(0.5,0.95),(0,1.0)], segs=6) | smooth(angle=85) | ' + mat("dat2", (0.78, 0.50, 0.31), 0.95))
w(f"lump = inst(_lump, at={lst(lump_pos[0::2])}, scale={lst(lump_sc[0::2])}, group=\"{GB}\")")
w('_lumpb = revolve([(0,0),(1.0,0.15),(1.0,0.60),(0.5,0.95),(0,1.0)], segs=6) | smooth(angle=85) | ' + mat("dat3", (0.62, 0.40, 0.25), 0.95))
w(f"lumpb = inst(_lumpb, at={lst(lump_pos[1::2])}, scale={lst(lump_sc[1::2])}, group=\"{GB}\")")
w('_stone = revolve([(0,0),(0.9,0.2),(1.0,0.6),(0.55,0.95),(0,1.0)], segs=6) | smooth(angle=85) | ' + mat("da", STONE, 0.95))
w(f"stone = inst(_stone, at={lst(stone_pos)}, scale={lst(stone_sc)}, group=\"{GB}\")")

# ---- undulating bund top: soft lumps along the rim, round tufts, leafy fronds ---------------
cl = 0.5 - 0.08
bl_pos, bl_sc = [], []
for k in range(20):
    side = k % 4
    t = -0.38 + 0.76 * h(k, 5)
    off = (h(k, 6) - 0.5) * 0.05
    x, y = [(t, -cl + off), (cl + off, t), (-t, cl + off), (-cl + off, -t)][side]
    bl_pos.append((x, y, TOP - 0.018))
    sx = 0.05 + 0.03 * h(k, 7)
    bl_sc.append((sx, 0.04 + 0.02 * h(k, 8), 0.035))
w('_bl = revolve([(0,0),(1.0,0.12),(0.95,0.5),(0.5,0.92),(0,1.0)], segs=6) | smooth(angle=85) | ' + mat("bo2", BUND2, 0.85))
w(f"bump = inst(_bl, at={lst(bl_pos)}, scale={lst(bl_sc)}, group=\"{GB}\")")

tp, ts = [], []
for k in range(16):
    side = k % 4
    t = -0.40 + 0.80 * h(k, 11)
    off = (h(k, 12) - 0.5) * 0.06
    x, y = [(t, -cl + off), (cl + off, t), (-t, cl + off), (-cl + off, -t)][side]
    tp.append((x, y, TOP - 0.010))
    s = 0.8 + 0.5 * h(k, 13)
    ts.append((s, s, s))
w('_tuft = revolve([(0,0),(1.0,0.10),(0.92,0.55),(0.42,0.95),(0,1.0)], segs=6) | scale(0.045, 0.045, 0.045) | smooth(angle=85) | ' + mat("co", (0.698, 0.831, 0.431), 0.85))
w(f"tuft = inst(_tuft, at={lst(tp)}, scale={lst(ts)}, group=\"{GB}\")")

# fronds: clusters of 4 short curved leaves radiating from the bund
fp, fr, fs = [], [], []
for k in range(20):
    side = k % 4
    t = -0.40 + 0.80 * (k // 4 + h(k, 15)) / 5
    t = max(-0.40, min(0.40, t))
    off = (h(k, 16) - 0.5) * 0.04
    x, y = [(t, -cl + off), (cl + off, t), (-t, cl + off), (-cl + off, -t)][side]
    for b in range(3):
        a = 360 * (b + 0.5 * h(k, 17 + b)) / 3
        fp.append((x, y, TOP - 0.012))
        fr.append((-6 + 16 * h(k, 21 + b), 0, a))
        s = 0.8 + 0.5 * h(k, 25 + b)
        fs.append((s, s, s))
FPATH = "bezier([(0,0,0),(0,0.02,0.035),(0,0.06,0.06),(0,0.115,0.05)], segs=4)"
w(f'_frond = sweep([(0.026,0),(0,0.008),(-0.026,0),(0,-0.008)], {FPATH}, scale_end=0.35) | smooth(angle=85) | ' + mat("frond", FROND, 0.85))
w(f"frond = inst(_frond, at={lst(fp)}, rot={lst(fr)}, scale={lst(fs)}, group=\"{GB}\")")

# ---- stake -----------------------------------------------------------------------------
sx0, sy0 = 0.40, 0.40
tilt = (4, 3, 0)
w(f'coc = cyl(0.034, 0.30, segs=10, z0=0) | bevel(top_rim, 0.014, segs=2) | smooth(angle=85) | rot{tilt} | move({sx0}, {sy0}, {f(TOP - 0.01)}) | {mat("tre", TRE, 0.7)} | group("{GB}")')
for i, zz in enumerate((0.07, 0.17)):
    w(f'dot{i} = cyl(0.043, 0.026, segs=10, z0={f(zz)}) | smooth(angle=85) | rot{tilt} | move({sx0}, {sy0}, {f(TOP - 0.01)}) | {mat("tre_dot", DOT, 0.7)} | group("{GB}")')
w(f'day = cyl(0.045, 0.014, segs=10, z0=0.23) | smooth(angle=85) | rot{tilt} | move({sx0}, {sy0}, {f(TOP - 0.01)}) | {mat("day", ROM, 0.9)} | group("{GB}")')

# ---- ripple rings on the water ---------------------------------------------------------------
def octagon(r):
    return "[" + ", ".join("(%.3f,%.3f)" % (r * math.cos(math.radians(45 * i + 22.5)), r * math.sin(math.radians(45 * i + 22.5))) for i in range(8)) + "]"


w(f'_ring = extrude2d({octagon(0.055)}, {f(WL + 0.006)}, {f(WL + 0.011)}, holes=[{octagon(0.043)}]) | {mat("glint", (0.918, 0.969, 0.953), 0.05, 0.75)}')
cols = [-0.30, -0.18, -0.06, 0.06, 0.18, 0.30]
rows = [-0.28, -0.14, 0.0, 0.14, 0.28]
ring_pos = []
for iy, gy in enumerate(rows):
    for ix, gx in enumerate(cols):
        if (ix + iy) % 4 == 0:
            ring_pos.append((gx + 0.02, gy - 0.025, 0))
w(f"ripple = inst(_ring, at={lst(ring_pos)}, group=\"{GB}\")")
w(f'glint0 = cyl(0.05, 0.010, segs=8, z0={f(WL + 0.006)}) | scale(1.6, 0.55, 1) | move(-0.12, -0.20, 0) | {mat("glint", (0.918, 0.969, 0.953), 0.05, 0.7)} | group("{GB}")')

# ---- rice: 30 clumps x 7 swept leaves, two curvature protos -------------------------------------
LP = [
    "bezier([(0,0,0),(0,0.006,0.05),(0,0.025,0.10),(0,0.055,0.130)], segs=4)",
    "bezier([(0,0,0),(0,0.003,0.06),(0,0.012,0.115),(0,0.030,0.155)], segs=4)",
]
pos = [[], []]; rot = [[], []]; scl = [[], []]
ep, er, ebeads = [], [], []
k = 100
for iy, gy in enumerate(rows):
    for ix, gx in enumerate(cols):
        cx = gx + (h(k, 1) - 0.5) * 0.03
        cy = gy + (h(k, 2) - 0.5) * 0.03
        k += 1
        for b in range(6):
            a = 360.0 * (b + 0.7 * h(k, 3 + b)) / 6
            lean = 3 + 10 * h(k, 9 + b)
            s = 0.85 + 0.35 * h(k, 17 + b)
            v = 0 if (b % 3) else 1
            pos[v].append((cx + 0.006 * math.cos(math.radians(a)), cy + 0.006 * math.sin(math.radians(a)), CAKE_H + 0.005))
            rot[v].append((lean, 0, a))
            scl[v].append((s, s, s))
        if h(k, 30) < 0.55 and MODE != "green":
            ea = 360.0 * h(k, 31)
            base = (cx, cy, CAKE_H + 0.09)
            p0, p1, p2, p3 = (0, 0, 0), (0, 0.01, 0.07), (0, 0.05, 0.115), (0, 0.095, 0.075)
            ep.append(base); er.append((0, 0, ea))
            ca, sa = math.cos(math.radians(ea)), math.sin(math.radians(ea))
            for tt in (0.55, 0.68, 0.81, 0.94):
                py, pz = bez(p0, p1, p2, p3, tt)[1:3]
                # rot about z by ea: local (0,py) -> world (-py*sin, py*cos)
                ebeads.append((cx - py * sa, cy + py * ca, base[2] + pz))
for v in (0, 1):
    w(f'_leaf{v} = sweep([(0.022,0),(0,0.0085),(-0.022,0),(0,-0.0085)], {LP[v]}, scale_end=0.30) | smooth(angle=85) | ' + mat("lua%d" % v, LUA if v == 0 else LUA2, 0.8))
    w(f"rice_green{v} = inst(_leaf{v}, at={lst(pos[v])}, rot={lst(rot[v])}, scale={lst(scl[v])}, group=\"{G}\")")
if MODE != "green":
    w('_stalk = sweep([(0.007,0),(0,0.0045),(-0.007,0),(0,-0.0045)], bezier([(0,0,0),(0,0.01,0.07),(0,0.05,0.115),(0,0.095,0.075)], segs=5), scale_end=0.8) | smooth(angle=85) | ' + mat("cuong", (0.78, 0.74, 0.34), 0.8))
    w(f"ready_cuong = inst(_stalk, at={lst(ep)}, rot={lst(er)}, group=\"{G}\")")
    w('_hat = revolve([(0,0),(1.0,0.4),(0.8,0.85),(0,1.0)], segs=5) | scale(0.016, 0.016, 0.024) | smooth(angle=85) | ' + mat("chin", CHIN, 0.7))
    # beads centred on their points: revolve spans z 0..1, so shift down by half height
    w(f"ready_hat = inst(_hat, at={lst([(x, y, z - 0.012) for x, y, z in ebeads])}, group=\"{G}\")")
print("\n".join(o))
