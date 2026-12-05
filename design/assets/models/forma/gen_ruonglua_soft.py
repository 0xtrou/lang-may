"""Soft/cozy generator for struct_ruonglua_lvN (Forma-Pipe, Z-up, 1 unit = 1 m, pivot = tile centre, z=0).
Follows design/art/forma-style-guide.md: no sharp tips (leaves/ears/tufts are rounded revolve solids), bevelled+smoothed
base and bund, bright palette, few large details, no debug solids. `fx_anchor` is NOT a mesh: add an empty node with
postprocess_glb.py after export.
Run: python3 -I gen_ruonglua_soft.py 1 [full|green] > struct_ruonglua_lv1_soft.forma
"""
import math, sys

LV = int(sys.argv[1]) if len(sys.argv) > 1 else 1
MODE = sys.argv[2] if len(sys.argv) > 2 else "full"  # full | green (no ready_overlay)


def h(i, k=0):
    return (math.sin(i * 127.1 + k * 311.7) * 43758.5453) % 1.0


def f(v):
    return f"{v:.3f}"


def lst(items):
    return "[" + ", ".join("(" + ", ".join(f(c) for c in it) + ")" for it in items) + "]"


G = f"struct_ruonglua_lv{LV}"
GB = f"{G}/base"
o = []
w = o.append
w(f"# Ruong lua lv{LV} (soft). Sinh boi gen_ruonglua_soft.py theo forma-style-guide.md, khong sua tay.")

# palette (style guide s3)
DAT = (0.725, 0.463, 0.290)      # #B9764A
BUND = (0.612, 0.769, 0.353)     # #9CC45A
BUN = (0.600, 0.560, 0.420)      # lighter mud so water reads jade (guide #7D5A3E too dark under ACES)
NUOC = (0.624, 0.827, 0.816)     # #9FD3D0
LUA = (0.640, 0.800, 0.340)      # brightened #8DB84A (ACES shading headroom)
LUA2 = (0.769, 0.890, 0.460)     # brightened #B5D86A
CHIN = (0.886, 0.698, 0.227)     # #E2B23A
TRE = (0.851, 0.698, 0.416)      # #D9B26A
DOT = (0.722, 0.545, 0.271)      # #B88B45
ROM = (0.910, 0.761, 0.416)      # #E8C26A


def rr(half, r, n=3):
    pts = []
    for cx, cy, a0 in ((half - r, half - r, 0), (-(half - r), half - r, 90), (-(half - r), -(half - r), 180), (half - r, -(half - r), 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def sec(z, half, r):
    return "(%.3f,[%s])" % (z, ",".join("(%.3f,%.3f)" % p for p in rr(half, r)))


def rgb(c):
    return f"({c[0]:.3f}, {c[1]:.3f}, {c[2]:.3f})"


# ---- base cake, bund, mud, water ------------------------------------------------
CAKE_H, BUND_H = 0.11, 0.07
TOP = CAKE_H + BUND_H
w(f'dat = box(1.0, 1.0, {CAKE_H}, z0=0) | bevel(vertical, 0.10, segs=4) | bevel(top_rim, 0.035, segs=3) | smooth(angle=85) | mat("dat", color={rgb(DAT)}, roughness=0.9) | group("{GB}")')
w(f"_bo = box(0.96, 0.96, {BUND_H}, z0={CAKE_H - 0.01}) | bevel(vertical, 0.09, segs=3) | bevel(top_rim, 0.03, segs=4)")
# inner cutter flares at the rim so the inner lip is round too (bevel after cut self-intersects in Forma)
w(f"_bi = loft([{sec(0.06, 0.35, 0.06)}, {sec(0.15, 0.35, 0.06)}, {sec(0.168, 0.375, 0.07)}, {sec(0.185, 0.40, 0.08)}])")
w(f'bo = _bo | cut(_bi) | smooth(angle=85) | mat("bo", color={rgb(BUND)}, roughness=0.85) | group("{GB}")')
w(f'bun = box(0.72, 0.72, 0.02, z0={CAKE_H}) | bevel(vertical, 0.06, segs=2) | mat("bun", color={rgb(BUN)}, roughness=1.0) | group("{GB}")')
WL = TOP - 0.025
w(f'nuoc = box(0.70, 0.70, 0.012, z0={f(WL)}) | bevel(vertical, 0.06, segs=3) | mat("nuoc", color={rgb(NUOC)}, roughness=0.05, alpha=0.78) | group("{GB}")')
for i, (x, y, sx) in enumerate(((-0.12, -0.20, 1.6), (0.22, 0.14, 1.2))):
    w(f'glint{i} = cyl(0.05, 0.010, segs=8, z0={f(WL + 0.006)}) | scale({sx}, 0.55, 1) | move({x}, {y}, 0) | mat("glint", color=(0.918, 0.969, 0.953), roughness=0.05, alpha=0.7) | group("{GB}")')

# ---- bund grass tufts (round clouds) ------------------------------------------------
tpos, tsc = [], []
cl = 0.5 - 0.08
N = 8
for k in range(N):
    side = k % 4
    t = -0.30 + 0.60 * h(k, 1)
    off = (h(k, 2) - 0.5) * 0.04
    x, y = [(t, -cl + off), (cl + off, t), (-t, cl + off), (-cl + off, -t)][side]
    tpos.append((x, y, TOP - 0.012))
    s = 0.85 + 0.35 * h(k, 3)
    tsc.append((s, s, s))
w(f'_tuft = revolve([(0,0),(1.0,0.10),(0.92,0.55),(0.42,0.95),(0,1.0)], segs=6) | scale(0.062, 0.062, 0.055) | smooth(angle=85) | mat("co", color=(0.698, 0.831, 0.431), roughness=0.85)')
w(f"tuft = inst(_tuft, at={lst(tpos)}, scale={lst(tsc)}, group=\"{GB}\")")

# ---- stake (bamboo post, double size, rounded top, nodes + twine) -----------------------
sx, sy = 0.40, 0.40
tilt = (4, 3, 0)
w(f'coc = cyl(0.034, 0.30, segs=10, z0=0) | bevel(top_rim, 0.014, segs=2) | smooth(angle=85) | rot{tilt} | move({sx}, {sy}, {f(TOP - 0.01)}) | mat("tre", color={rgb(TRE)}, roughness=0.7) | group("{GB}")')
for i, zz in enumerate((0.07, 0.17)):
    w(f'dot{i} = cyl(0.043, 0.026, segs=10, z0={f(zz)}) | smooth(angle=85) | rot{tilt} | move({sx}, {sy}, {f(TOP - 0.01)}) | mat("tre_dot", color={rgb(DOT)}, roughness=0.7) | group("{GB}")')
w(f'day = cyl(0.045, 0.014, segs=10, z0=0.23) | smooth(angle=85) | rot{tilt} | move({sx}, {sy}, {f(TOP - 0.01)}) | mat("day", color={rgb(ROM)}, roughness=0.9) | group("{GB}")')

# ---- rice clumps: 3x3, 5 rounded leaves each ----------------------------------------------
gx_ = (-0.27, -0.09, 0.09, 0.27)
gy_ = (-0.20, 0.0, 0.20)
lp1, lr1, ls1 = [], [], []   # outer leaves
lp2, lr2, ls2 = [], [], []   # inner (lighter) leaves
ep, er = [], []
k = 100
for iy, gy in enumerate(gy_):
    for ix, gx in enumerate(gx_):
        cx = gx + (h(k, 1) - 0.5) * 0.05
        cy = gy + (h(k, 2) - 0.5) * 0.05
        k += 1
        for b in range(4):
            a = 360.0 * (b + 0.6 * h(k, 3 + b)) / 4
            lean = 16 + 16 * h(k, 9 + b)
            s = 0.82 + 0.4 * h(k, 17 + b)
            inner = (b % 2 == 1)
            pos = (cx + 0.008 * math.cos(math.radians(a)), cy + 0.008 * math.sin(math.radians(a)), CAKE_H + 0.005)
            rot = (lean + (6 if inner else 0), 0, a + 90)
            (lp2 if inner else lp1).append(pos)
            (lr2 if inner else lr1).append(rot)
            (ls2 if inner else ls1).append((s, s, s))
        if (ix + iy) % 3 == 0:
            ea = 360.0 * h(k, 21)
            ep.append((cx + 0.022 * math.cos(math.radians(ea)), cy + 0.022 * math.sin(math.radians(ea)), CAKE_H + 0.125))
            er.append((95 + 15 * h(k, 22), 0, ea + 90))
LEAF = "revolve([(0,0),(0.72,0.30),(1.0,0.74),(0,1.0)], segs=6) | scale(0.024, 0.0095, 0.15) | smooth(angle=85)"
w(f'_leaf1 = {LEAF} | mat("lua", color={rgb(LUA)}, roughness=0.8)')
w(f'_leaf2 = {LEAF} | mat("lua2", color={rgb(LUA2)}, roughness=0.8)')
w(f"rice_green = inst(_leaf1, at={lst(lp1)}, rot={lst(lr1)}, scale={lst(ls1)}, group=\"{G}\")")
w(f"rice_green2 = inst(_leaf2, at={lst(lp2)}, rot={lst(lr2)}, scale={lst(ls2)}, group=\"{G}\")")
if MODE != "green":
    # ear: a short chain of two round grains on a drooping stalk (one revolve with two bulges)
    w('_ear = revolve([(0,0),(0.75,0.08),(0.55,0.22),(0.95,0.36),(0.6,0.52),(0,0.60)], segs=5) | scale(0.018, 0.018, 0.12) | smooth(angle=85) | mat("chin", color=(0.886, 0.698, 0.227), roughness=0.7)')
    w(f"ready_overlay = inst(_ear, at={lst(ep)}, rot={lst(er)}, group=\"{G}\")")
print("\n".join(o))
