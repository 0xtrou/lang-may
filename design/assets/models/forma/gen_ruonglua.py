"""Generates struct_ruonglua_lvN.forma (Forma-Pipe, Z-up, 1 unit = 1 m, pivot = tile centre at z=0).
Run: python3 -I gen_ruonglua.py 1 > struct_ruonglua_lv1.forma   (levels 1..3)
Deterministic (hash noise, no RNG). No text anywhere in the model.
Parts: dat, bo_co (base group), nuoc, coc_tre (stake), rice_green, ready_overlay, fx_anchor.
"""
import math, sys

LV = int(sys.argv[1]) if len(sys.argv) > 1 else 1
MODE = sys.argv[2] if len(sys.argv) > 2 else 'full'  # full | green (no ready_overlay/fx_anchor) | ready (overlay shown, for preview)


def h(i, k=0):
    """Deterministic value in [0,1)."""
    return (math.sin(i * 127.1 + k * 311.7) * 43758.5453) % 1.0


def fmt(v):
    return f"{v:.3f}"


def tri(items):
    return "[" + ", ".join("(" + ", ".join(fmt(c) for c in it) + ")" for it in items) + "]"


# ---- level parameters -------------------------------------------------------
P = {
    1: dict(bank_h=0.17, bank_w=0.13, grid=6, blades=4, blade_h=0.16, tufts=40),
    2: dict(bank_h=0.24, bank_w=0.15, grid=6, blades=5, blade_h=0.21, tufts=36),
    3: dict(bank_h=0.24, bank_w=0.15, grid=6, blades=5, blade_h=0.25, tufts=36),
}[LV]

out = []
w = out.append
w(f"# Ruong lua lv{LV} - o 1x1 m, Z-up, pivot tam chan o (z=0). Sinh boi gen_ruonglua.py, khong sua tay.")
BH, BW = P["bank_h"], P["bank_w"]
half = 0.5

# ---- base: soil slab + bund ring + water + stake ----------------------------
w('dat = box(0.99, 0.99, 0.07, z0=0) | bevel(vertical, 0.10, segs=3) | bevel(top_rim, 0.025, segs=2)')
w('  | mat("dat", color=(0.62, 0.38, 0.23), roughness=0.95) | group("struct_ruonglua_lv%d/base")' % LV)
inner = 1.0 - 2 * BW
w(f"_outer = box(0.97, 0.97, {fmt(BH)}, z0=0.05) | bevel(vertical, 0.10, segs=3) | bevel(top_rim, 0.045, segs=2)")
w(f"_inner = box({fmt(inner)}, {fmt(inner)}, 0.4, z0=0.0) | bevel(vertical, 0.07, segs=3)")
w('bo = _outer | cut(_inner) | mat("bo", color=(0.70, 0.43, 0.25), roughness=0.95) | group("struct_ruonglua_lv%d/base")' % LV)
w(f"_cap = box(0.95, 0.95, 0.05, z0={fmt(0.05 + BH - 0.03)}) | bevel(vertical, 0.09, segs=3) | bevel(top_rim, 0.03, segs=2)")
w(f"_capin = box({fmt(inner + 0.03)}, {fmt(inner + 0.03)}, 0.4, z0=0.0) | bevel(vertical, 0.07, segs=3)")
w('co = _cap | cut(_capin) | mat("co", color=(0.52, 0.70, 0.27), roughness=0.9) | group("struct_ruonglua_lv%d/base")' % LV)
# mud bed + water sheet (water lower than bund top)
wl = 0.05 + BH * 0.42
w(f"bun = box({fmt(inner + 0.02)}, {fmt(inner + 0.02)}, 0.02, z0=0.06) | mat(\"bun\", color=(0.40, 0.30, 0.22), roughness=1.0) | group(\"struct_ruonglua_lv{LV}/base\")")
w(f"nuoc = box({fmt(inner)}, {fmt(inner)}, 0.004, z0={fmt(wl)}) | mat(\"nuoc\", color=(0.45, 0.62, 0.66), roughness=0.08, alpha=0.78) | group(\"struct_ruonglua_lv{LV}/base\")")

# ---- bank grass tufts (separate small meshes, same group `base`, own material) ----
cl = (inner + 0.97) / 4  # bund centre-line offset from centre
cl = 0.5 - BW / 2 - 0.005
tuft_pos, tuft_rot = [], []
n = P["tufts"]
per_side = n // 4
k = 0
for side in range(4):
    for j in range(per_side):
        t = -0.40 + 0.80 * (j + 0.5 * h(k, 1)) / per_side
        off = (h(k, 2) - 0.5) * BW * 0.5
        if side == 0:
            x, y = t, -cl + off
        elif side == 1:
            x, y = cl + off, t
        elif side == 2:
            x, y = -t, cl + off
        else:
            x, y = -cl + off, -t
        for b in range(3):
            tuft_pos.append((x + (h(k, 10 + b) - 0.5) * 0.03, y + (h(k, 20 + b) - 0.5) * 0.03, 0.05 + BH - 0.012))
            tuft_rot.append((8 + 24 * h(k, 30 + b), 0, 360 * h(k, 40 + b)))
        k += 1
w('_tuft = cone(0.016, 0.0, %s, segs=3, z0=0) | mat("co2", color=(0.38, 0.58, 0.20), roughness=0.85)' % fmt(0.055 + 0.01 * LV))
w(f"tuft = inst(_tuft, at={tri(tuft_pos)}, rot={tri(tuft_rot)}, group=\"struct_ruonglua_lv{LV}/base\")")

# ---- stake with nodes and twine ----------------------------------------------
sx, sy = 0.40, 0.40
sh = 0.28
if LV != 2:
    w(f'coc = cyl(0.020, {fmt(sh)}, segs=6, z0={fmt(0.05 + BH - 0.01)}, at=({sx}, {sy}, 0)) | mat("tre", color=(0.84, 0.66, 0.36), roughness=0.7) | group("struct_ruonglua_lv{LV}/base")')
for i, zz in enumerate((0.07, 0.17) if LV != 2 else ()):
    w(f'dot{i} = cyl(0.026, 0.016, segs=6, z0={fmt(0.05 + BH - 0.01 + zz)}, at=({sx}, {sy}, 0)) | mat("tre_dot", color=(0.66, 0.50, 0.26), roughness=0.7) | group("struct_ruonglua_lv{LV}/base")')
if LV != 2:
    w(f'day = cyl(0.027, 0.012, segs=6, at=({sx}, {sy}, 0), z0={fmt(0.05 + BH - 0.01 + 0.23)}) | mat("day", color=(0.90, 0.78, 0.50), roughness=0.9) | group("struct_ruonglua_lv{LV}/base")')


G = f"struct_ruonglua_lv{LV}/base"
TOP = 0.05 + BH
if LV == 2:
    # water inlet notch in the front bund + flat bamboo plank bridge across it
    w(f'_notch = box(0.17, 0.20, 0.5, z0=0.0, at=(-0.30, -0.42, 0))')
    w('bo = bo | cut(_notch)')
    w('co = co | cut(_notch)')
    for i in range(4):
        w(f'plank{i} = cyl(0.020, 0.22, segs=6, axis=y, at=({fmt(-0.30 - 0.066 + 0.044 * i)}, -0.39, {fmt(TOP + 0.012)})) | mat("tre", color=(0.84, 0.66, 0.36), roughness=0.7) | group("{G}")')
    # woven bamboo scoop (gau) hung from a tripod at the back-left corner
    gx, gy = -0.37, 0.37
    for i, a in enumerate((0, 120, 240)):
        dx, dy = 0.05 * math.cos(math.radians(a)), 0.05 * math.sin(math.radians(a))
        w(f'tri{i} = cyl(0.022, 0.44, segs=6, z0=0) | rot({fmt(-9 * math.sin(math.radians(a)))}, {fmt(9 * math.cos(math.radians(a)))}, 0) | move({fmt(gx + dx)}, {fmt(gy + dy)}, {fmt(TOP - 0.01)}) | mat("tre", color=(0.84, 0.66, 0.36), roughness=0.7) | group("{G}")')
    w(f'gau = cone(0.12, 0.07, 0.14, segs=6, at=({gx}, {gy}, 0), z0={fmt(TOP + 0.22)}) | mat("dan", color=(0.80, 0.62, 0.32), roughness=0.9) | group("{G}")')
if LV == 3:
    # thatched watch hut (choi canh) on four posts, back-left corner
    hx, hy = -0.33, 0.33
    for i, (ox, oy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        w(f'post{i} = cyl(0.014, 0.30, segs=6, at=({fmt(hx + 0.07 * ox)}, {fmt(hy + 0.07 * oy)}, 0), z0={fmt(TOP - 0.01)}) | mat("tre", color=(0.84, 0.66, 0.36), roughness=0.7) | group("{G}")')
    w(f'floor = box(0.17, 0.17, 0.02, at=({hx}, {hy}, 0), z0={fmt(TOP + 0.12)}) | mat("tre_dot", color=(0.66, 0.50, 0.26), roughness=0.8) | group("{G}")')
    w(f'mai = cone(0.15, 0.0, 0.14, segs=4, z0=0) | rot(0, 0, 45) | move({hx}, {hy}, {fmt(TOP + 0.28)}) | mat("rom", color=(0.88, 0.74, 0.40), roughness=1.0) | group("{G}")')
    # straw heap (u rom) near the hut
    w(f'urom = cone(0.12, 0.03, 0.16, segs=8, at=(-0.34, -0.05, 0), z0={fmt(TOP - 0.01)}) | mat("rom", color=(0.88, 0.74, 0.40), roughness=1.0) | group("{G}")')
    w(f'urom2 = cone(0.04, 0.0, 0.06, segs=6, at=(-0.34, -0.05, 0), z0={fmt(TOP + 0.15)}) | mat("rom", color=(0.88, 0.74, 0.40), roughness=1.0) | group("{G}")')
    # scarecrow (bu nhin) with conical hat in the middle of the paddy
    w(f'bn_coc = cyl(0.012, 0.46, segs=6, at=(0.05, 0.02, 0), z0={fmt(wl - 0.004)}) | mat("tre", color=(0.84, 0.66, 0.36), roughness=0.7) | group("{G}")')
    w(f'bn_tay = cyl(0.010, 0.24, segs=6, axis=x, at=(0.05, 0.02, {fmt(wl + 0.30)})) | mat("tre", color=(0.84, 0.66, 0.36), roughness=0.7) | group("{G}")')
    w(f'bn_ao = cone(0.05, 0.03, 0.11, segs=6, at=(0.05, 0.02, 0), z0={fmt(wl + 0.20)}) | mat("ao", color=(0.30, 0.38, 0.55), roughness=0.9) | group("{G}")')
    w(f'bn_dau = cyl(0.024, 0.04, segs=6, at=(0.05, 0.02, 0), z0={fmt(wl + 0.325)}) | mat("da", color=(0.95, 0.82, 0.60), roughness=0.9) | group("{G}")')
    w(f'bn_non = cone(0.075, 0.0, 0.045, segs=8, at=(0.05, 0.02, 0), z0={fmt(wl + 0.355)}) | mat("non", color=(0.90, 0.80, 0.50), roughness=0.95) | group("{G}")')

# ---- rice clumps -------------------------------------------------------------
g = P["grid"]
span = inner - 0.12
step = span / (g - 1)
blade_pos, blade_rot = [], []
ear_pos, ear_rot = [], []
bh_ = P["blade_h"]
k = 100
for iy in range(g):
    for ix in range(g):
        cx = -span / 2 + ix * step + (h(k, 1) - 0.5) * 0.03
        cy = -span / 2 + iy * step + (h(k, 2) - 0.5) * 0.03
        k += 1
        for b in range(P["blades"]):
            a = 360.0 * (b + 0.5 * h(k, 3)) / P["blades"]
            lean = 5 + 12 * h(k + b, 4)
            blade_pos.append((cx + 0.006 * math.cos(math.radians(a)), cy + 0.006 * math.sin(math.radians(a)), wl - 0.004))
            blade_rot.append((lean, 0, a))
        # one ripe ear per clump (overlay): hangs near the clump top, tilted
        ea = 360.0 * h(k, 7)
        ear_pos.append((cx + 0.02 * math.cos(math.radians(ea)), cy + 0.02 * math.sin(math.radians(ea)), wl + bh_ * 0.62))
        ear_rot.append((70 + 20 * h(k, 8), 0, ea))
w(f'_blade = cone(0.017, 0.0, {fmt(bh_)}, segs=3, z0=0) | mat("lua", color=(0.62, 0.84, 0.30), roughness=0.8)')
w(f"rice_green = inst(_blade, at={tri(blade_pos)}, rot={tri(blade_rot)}, group=\"struct_ruonglua_lv{LV}\")")
w('_ear = cone(0.014, 0.0, 0.075, segs=3, z0=0) | mat("chin", color=(0.886, 0.698, 0.227), roughness=0.7)')
if MODE != "green":
    w(f"ready_overlay = inst(_ear, at={tri(ear_pos)}, rot={tri(ear_rot)}, group=\"struct_ruonglua_lv{LV}\")")
if MODE == "full":
    w(f'fx_anchor = box(0.02, 0.02, 0.02) | move(0, 0, {fmt(0.3 * 1.0)}) | mat("fx", color=(1,0,1)) | group("struct_ruonglua_lv{LV}")')

print("\n".join(out))
