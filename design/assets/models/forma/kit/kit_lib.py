"""Kit library for Forma models (Lang May). Each function returns Forma-Pipe text for one component, built at the origin
(pivot = ground contact, Z-up, 1 unit = 1 m). Forma has no `load`, so assemblies are produced by importing these functions
and wrapping the text with `place()` (moves/rotates every part) instead of re-modelling. Deterministic (hash noise).
Palette from design/art/forma-style-guide.md s3, brightened where ACES darkens.
"""
import math


def h(i, k=0):
    return (math.sin(i * 127.1 + k * 311.7) * 43758.5453) % 1.0


def f(v):
    return f"{v:.3f}"


def lst(items):
    return "[" + ", ".join("(" + ", ".join(f(c) for c in it) + ")" for it in items) + "]"


def rgb(c):
    return f"({c[0]:.3f}, {c[1]:.3f}, {c[2]:.3f})"


def mat(name, c, rough=0.85, alpha=None):
    a = f", alpha={alpha}" if alpha is not None else ""
    return f'mat("{name}", color={rgb(c)}, roughness={rough}{a})'


DAT = (0.780, 0.500, 0.290); DAT2 = (0.680, 0.430, 0.250); DAT3 = (0.860, 0.580, 0.330)
STONE = (0.700, 0.650, 0.580)
MOSS = (0.470, 0.690, 0.250); MOSS2 = (0.560, 0.760, 0.290); FROND = (0.560, 0.780, 0.200)
LUA = (0.500, 0.790, 0.230); LUA2 = (0.640, 0.860, 0.250)

# ---------------------------------------------------------------- kit_la_lua (one blade, 3 curved variants)
LEAF_VARIANTS = {
    "a": ([(0, 0, 0), (0, 0.002, 0.07), (0, 0.008, 0.14), (0, 0.022, 0.205)], 0.0155),   # upright, near straight (brush centre)
    "b": ([(0, 0, 0), (0, 0.004, 0.07), (0, 0.022, 0.14), (0, 0.060, 0.19)], 0.0165),    # slight arch
    "c": ([(0, 0, 0), (0, 0.006, 0.065), (0, 0.038, 0.13), (0, 0.095, 0.165)], 0.0160),  # outer, stronger arch, tip drooping
}


LIME = (0.690, 0.850, 0.200)


def _split(pts, t):
    p0, p1, p2, p3 = [tuple(p) for p in pts]
    L = lambda a, b: tuple(x + (y - x) * t for x, y in zip(a, b))
    a1, a2, a3 = L(p0, p1), L(p1, p2), L(p2, p3)
    b1, b2 = L(a1, a2), L(a2, a3)
    c = L(b1, b2)
    return (p0, a1, b1, c), (c, b2, a3, p3)


def _bz(pts, segs):
    return "bezier([" + ",".join("(%s,%s,%s)" % tuple(f(c) for c in p) for p in pts) + f"], segs={segs})"


def leaf_parts(v, name, base_col=LUA, tip_col=LIME, sb=5, st=4, split=0.60):
    """Leaf = green base sweep + lime tip sweep along one curved path. Returns 2 proto lines named {name}b / {name}t."""
    pts, hw = LEAF_VARIANTS[v]
    lo, hi = _split(pts, split)
    w1 = 0.78
    prof = lambda hw_: f"[({hw_:.4f},0),({hw_ * 0.5:.4f},0.0085),(0,0.0105),(-{hw_ * 0.5:.4f},0.0085),(-{hw_:.4f},0),(0,-0.004)]"
    b1 = f'{name}b = sweep({prof(hw)}, {_bz(lo, sb)}, scale_end={w1}) | smooth(angle=85) | {mat("lua_b" + v, base_col, 0.8)}'
    t1 = f'{name}t = sweep({prof(hw * w1)}, {_bz(hi, st)}, scale_end=0.10) | smooth(angle=85) | {mat("lua_t" + v, tip_col, 0.8)}'
    return b1, t1


def leaf_proto(v, name=None, color=LUA, segs=4):
    """Back-compat single-sweep leaf (kept for cheap runtime variants)."""
    pts, hw = LEAF_VARIANTS[v]
    path = _bz(pts, segs)
    name = name or f"_la_{v}"
    return (f'{name} = sweep([({hw},0),(0,0.009),(-{hw},0),(0,-0.004)], {path}, scale_end=0.14) | smooth(angle=85)'
            f' | {mat("lua" + v, color, 0.8)}')


def kit_la_lua(variants="abc"):
    """Standalone detailed blades at the origin: per variant a green base and a lime tip part (la_a_b/la_a_t ...)."""
    out = ["# kit_la_lua: mot cong lua 2 tong (goc xanh, ngon vang chanh), 3 bien the cong (a dung, b xoe nhe, c xoe manh)."]
    for v in variants:
        b1, t1 = leaf_parts(v, f"la_{v}_")
        out.append(b1 + ' | group("kit_la_lua")')
        out.append(t1 + ' | group("kit_la_lua")')
    return "\n".join(out)


def _brush(nin, nmid, nout, seed):
    """Brush-shaped clump spec: upright centre, gentle flare, even height. Returns [(variant, azimuth, lean, scale)]."""
    spec = []
    n = nin + nmid + nout
    for i in range(n):
        az = 360.0 * (i + 0.5 * h(seed + i, 1)) / n
        if i < nin:
            spec.append(("a", az, 5 + 6 * h(seed + i, 2), 0.82 + 0.06 * h(seed + i, 3)))
        elif i < nin + nmid:
            spec.append(("b", az, 18 + 8 * h(seed + i, 2), 0.76 + 0.06 * h(seed + i, 3)))
        else:
            spec.append(("c", az, 32 + 10 * h(seed + i, 2), 0.70 + 0.06 * h(seed + i, 3)))
    return spec


CLUMPS = {"a": _brush(3, 3, 2, 10), "b": _brush(3, 3, 3, 40), "c": _brush(2, 3, 3, 70)}


CLUMP_SCALE = 0.80


def clump(v, name=None):
    """Brush clump from the two-part blades via inst(): green base + lime tips share transforms; collar ring at the base."""
    name = name or f"khom_{v}"
    spec = CLUMPS[v]
    out = []
    for pv in ("a", "b", "c"):
        rows = [(i, s_) for i, s_ in enumerate(spec) if s_[0] == pv]
        if not rows:
            continue
        pos = [(0.003 * math.cos(math.radians(s_[1])), 0.003 * math.sin(math.radians(s_[1])), 0.0) for i, s_ in rows]
        rot = [(s_[2], 0, s_[1] + 90) for i, s_ in rows]
        sc = [(CLUMP_SCALE * s_[3] * (0.95 + 0.1 * h(i + len(name), 3)),) * 3 for i, s_ in rows]
        b1, t1 = leaf_parts(pv, f"_{name}_p{pv}")
        out += [b1, t1]
        for part in ("b", "t"):
            out.append(f'{name}_{pv}{part} = inst(_{name}_p{pv}{part}, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="kit_khom_lua_xanh/{name}")')
    out.append(f'{name}_co = revolve([(0,0),(0.018,0),(0.020,0.010),(0.012,0.018),(0,0.019)], segs=6) | smooth(angle=85) | {mat("co_khom", (0.46, 0.62, 0.24), 0.9)} | group("kit_khom_lua_xanh/{name}")')
    return "\n".join(out)


def kit_khom_lua_xanh(variants="abc"):
    return "# kit_khom_lua_xanh: 3 bien the khom lua, ghep tu kit_la_lua.\n" + "\n".join(clump(v) for v in variants)


# ---------------------------------------------------------------- earth bund pieces
def _lumps(prefix, group, n, x0, x1, y_out, zlo, zhi, seed, tone2=True):
    pos, sc, pos2, sc2 = [], [], [], []
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5 * h(seed + i, 1)) / n
        z = zlo + (zhi - zlo) * h(seed + i, 2)
        s = 0.04 + 0.025 * h(seed + i, 3)
        y = y_out + (h(seed + i, 4) - 0.5) * 0.012
        target = (pos2, sc2) if (tone2 and i % 2) else (pos, sc)
        target[0].append((x, y, z)); target[1].append((s * 1.15, s, 0.9 * s))
    prof = "revolve([(0,0),(1.0,0.12),(1.0,0.58),(0.55,0.94),(0,1.0)], segs=7) | smooth(angle=85)"
    out = [f"_{prefix}_c1 = {prof} | {mat('dat3', DAT3, 0.95)}",
           f"{prefix}_c1 = inst(_{prefix}_c1, at={lst(pos)}, scale={lst(sc)}, group=\"{group}\")"]
    if pos2:
        out += [f"_{prefix}_c2 = {prof} | {mat('dat2', DAT2, 0.95)}",
                f"{prefix}_c2 = inst(_{prefix}_c2, at={lst(pos2)}, scale={lst(sc2)}, group=\"{group}\")"]
    return out


def _spray(name, group, cx, cy, cz, n, seed, scale=1.0):
    """Moss frond spray lying outward: n broad lanceolate leaves."""
    pos, rot, sc = [], [], []
    for b in range(n):
        a = 360 * (b + 0.5 * h(seed + b, 5)) / n
        pos.append((cx, cy, cz)); rot.append((-4 + 14 * h(seed + b, 6), 0, a))
        s = scale * (0.8 + 0.5 * h(seed + b, 7)); sc.append((s, s, s))
    path = "bezier([(0,0,0),(0,0.025,0.04),(0,0.075,0.062),(0,0.140,0.045)], segs=5)"
    return [f'_{name} = sweep([(0.030,0),(0,0.009),(-0.030,0),(0,-0.003)], {path}, scale_end=0.15) | smooth(angle=85) | {mat("frond", FROND, 0.85)}',
            f'{name} = inst(_{name}, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="{group}")']


FUR_COL = [(0.612, 0.769, 0.353), (0.710, 0.847, 0.416), (0.498, 0.659, 0.271)]


def _fur(name, g, centres, z, n, seed, scale=1.0, outward=None):
    """Moss tufts: each centre gets n narrow pointed leaves fanned and lying outward, in 3 yellow-green tones (mane-like)."""
    path = "bezier([(0,0,0),(0,0.016,0.030),(0,0.050,0.044),(0,0.090,0.012)], segs=4)"
    out = []
    for t in range(3):
        pos, rot, sc = [], [], []
        for ci, (cx, cy) in enumerate(centres):
            for b in range(n):
                if (b + ci) % 3 != t:
                    continue
                a = 360 * (b + 0.5 * h(seed + ci * 11 + b, 5)) / n
                pos.append((cx, cy, z)); rot.append((-8 + 22 * h(seed + ci * 11 + b, 6), 0, a))
                s0 = scale * (0.75 + 0.55 * h(seed + ci * 11 + b, 7)); sc.append((s0, s0, s0))
        if pos:
            out.append(f'_{name}{t} = sweep([(0.016,0),(0,0.006),(-0.016,0),(0,-0.003)], {path}, scale_end=0.12) | smooth(angle=85) | {mat("fur" + str(t), FUR_COL[t], 0.85)}')
            out.append(f'{name}{t} = inst(_{name}{t}, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="{g}")')
    return out


def _cobbles(g, rows, L, seed0):
    prof = "revolve([(0,0),(0.85,0.10),(1.0,0.50),(0.65,0.92),(0,1.0)], segs=7) | smooth(angle=85)"
    tones = [(DAT3, "dat3"), (DAT, "dat"), (DAT2, "dat2")]
    o = []
    for row, (z, y, n, seed) in enumerate(rows):
        pos = [[], [], []]; sc = [[], [], []]
        for i in range(n):
            x = -L / 2 + 0.035 + (L - 0.07) * (i + (0.0 if row % 2 == 0 else 0.5)) / n
            t = int(h(seed + i, 9) * 3) % 3
            s0 = 0.044 + 0.014 * h(seed + i, 3)
            pos[t].append((x, y, z + 0.010 * (h(seed + i, 2) - 0.5))); sc[t].append((s0 * 1.2, s0 * 0.95, s0 * 0.95))
        for t in range(3):
            if pos[t]:
                o.append(f'_cb{row}{t} = {prof} | {mat(tones[t][1], tones[t][0], 0.95)}')
                o.append(f'cb{row}{t} = inst(_cb{row}{t}, at={lst(pos[t])}, scale={lst(sc[t])}, group="{g}")')
    return o


STONE_TONES = [((0.788, 0.541, 0.306), "da1"), ((0.831, 0.604, 0.353), "da2"), ((0.725, 0.478, 0.267), "da3"), ((0.761, 0.510, 0.298), "da4")]
CORE = (0.420, 0.255, 0.153)
CROWN = (0.659, 0.416, 0.235)
PEBBLE = "revolve([(0,0),(0.60,0.04),(0.90,0.14),(1.0,0.40),(0.95,0.70),(0.70,0.92),(0.30,0.99),(0,1.0)], segs=14) | smooth(angle=60)"
# 5 variants (length, height, depth) in metres, section 9
DA_VAR = [(0.070, 0.040, 0.050), (0.080, 0.045, 0.055), (0.060, 0.038, 0.045), (0.090, 0.050, 0.060), (0.055, 0.036, 0.042)]


def _da_protos(prefix, g):
    return [f'_{prefix}{t} = {PEBBLE} | {mat(nm, c, 0.9)}' for t, (c, nm) in enumerate(STONE_TONES)]


def _da_insts(prefix, g, stones):
    """stones = [(x,y,z,len,h,depth,rz,rx)] -> inst sets per tone."""
    out = []
    for t in range(4):
        sub = [st for i, st in enumerate(stones) if (i + t) % 4 == 0]
        if sub:
            pos = [(x, y, z) for x, y, z, l, hh, d, rz, rx in sub]
            rot = [(rx, 0, rz) for x, y, z, l, hh, d, rz, rx in sub]
            sc = [(l / 2, d / 2, hh) for x, y, z, l, hh, d, rz, rx in sub]
            out.append(f'{prefix}{t} = inst(_{prefix}{t}, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="{g}")')
    return out


def _row(x0, x1, y, z, seed, size=1.0, offset=0.0, rx=7.0):
    stones = []
    x = x0 + offset
    i = 0
    while True:
        l, hh, d = DA_VAR[int(h(seed + i, 1) * 5) % 5]
        l, hh, d = l * size, hh * size, d * size
        if x + l > x1:
            break
        stones.append((x + l / 2, y + (h(seed + i, 2) - 0.5) * 0.006, z + (h(seed + i, 3) - 0.5) * 0.006, l, hh, d, (h(seed + i, 4) - 0.5) * 16, rx + (h(seed + i, 5) - 0.5) * 10))
        x += l + 0.004 + 0.002 * h(seed + i, 6)
        i += 1
    return stones


def kit_da_rap(variants="01234"):
    """Dry-stone pebbles (standalone): flattened rounded pebbles, 5 proportion variants, warm earth tones, ~168 tris each."""
    o = ["# kit_da_rap: vien cuoi det bo tron, 5 bien the ti le, mau cam dat (khong da xam)."]
    for i in variants:
        l, hh, d = DA_VAR[int(i)]
        c, nm = STONE_TONES[int(i) % 4]
        o.append(f'da_{i} = {PEBBLE} | scale({l / 2}, {d / 2}, {hh}) | {mat(nm, c, 0.9)} | group("kit_da_rap")')
    return "\n".join(o)


def kit_bo_dat_thang(length=0.64):
    """Straight dry-stone bund (section 9): dark rounded core, outer face of 2 staggered rows of flattened pebbles leaning in 7 deg,
    inner row of smaller pebbles, soil crown, moss tufts over ~70% of the crown draping the top outer row. Runs along +x (centred),
    outer face at -y, ground z=0, footprint 0.16 wide."""
    g = "kit_bo_dat_thang"
    L = length
    o = [f"# kit_bo_dat_thang: bo da rap {L} m: loi toi, 2 hang vien so le mat ngoai, 1 hang vien trong, noc dat, reu tham."]
    o.append(f'loi = box({L}, 0.11, 0.13, z0=0) | bevel(vertical, 0.03, segs=3) | bevel(top_rim, 0.03, segs=3) | smooth(angle=60) | {mat("loi", CORE, 0.95)} | group("{g}")')
    o.append(f'noc = box({L - 0.01}, 0.115, 0.040, z0=0.105) | bevel(vertical, 0.04, segs=3) | bevel(top_rim, 0.025, segs=3) | smooth(angle=60) | {mat("noc", CROWN, 0.95)} | group("{g}")')
    o += _da_protos("dr", g)
    stones = _row(-L / 2 + 0.01, L / 2 - 0.01, -0.062, 0.000, 11) + _row(-L / 2 + 0.01, L / 2 - 0.01, -0.058, 0.044, 31, offset=0.035)
    inner = _row(-L / 2 + 0.01, L / 2 - 0.01, 0.060, 0.000, 51, 0.7, rx=-7.0) + _row(-L / 2 + 0.01, L / 2 - 0.01, 0.057, 0.034, 71, 0.7, offset=0.025, rx=-7.0)
    o += _da_insts("dr", g, stones + inner)
    cs = [(-0.27, -0.025), (-0.15, -0.035), (0.00, -0.030), (0.13, -0.035), (0.25, -0.025)]
    o += _fur("fur", g, cs, 0.140, 16, 51, 0.9)
    return "\n".join(o)


def kit_bo_dat_goc():
    """Rounded corner of the dry-stone bund: dark core + crown as a quarter disc (inner corner at the origin), two rows of pebbles
    running along the outer arc, moss tufts; occupies x,y in [0,0.17]."""
    g = "kit_bo_dat_goc"
    o = ["# kit_bo_dat_goc: goc bo da rap bo cung (goc trong o goc toa do)."]
    quad = "box(0.20, 0.20, 0.3, z0=0, at=(0.10, 0.10, 0))"
    o.append(f'_c = revolve([(0,0),(0.150,0),(0.162,0.03),(0.162,0.10),(0.150,0.125),(0,0.130)], segs=28) | intersect({quad})')
    o.append(f'loi = _c | smooth(angle=60) | {mat("loi", CORE, 0.95)} | group("{g}")')
    o.append(f'_n = revolve([(0,0.105),(0.150,0.105),(0.160,0.118),(0.152,0.140),(0.130,0.146),(0,0.146)], segs=28) | intersect({quad})')
    o.append(f'noc = _n | smooth(angle=60) | {mat("noc", CROWN, 0.95)} | group("{g}")')
    o += _da_protos("dr", g)
    stones = []
    for row, (z, r, off, seed) in enumerate(((0.0, 0.170, 0.0, 91), (0.044, 0.166, 0.5, 111))):
        a = math.radians(6)
        i = 0
        while True:
            l, hh, d = DA_VAR[int(h(seed + i, 1) * 5) % 5]
            da = l / r
            if a + da > math.radians(84):
                break
            mid = a + da / 2 + (0.5 * da if off else 0) * 0
            ang = a + da / 2 + off * 0.4 * da
            stones.append((r * math.cos(ang), r * math.sin(ang), z, l, hh, d, math.degrees(ang) + 90 + (h(seed + i, 4) - 0.5) * 10, 7.0 + (h(seed + i, 5) - 0.5) * 8))
            a += da + 0.004 / r
            i += 1
    o += _da_insts("dr", g, stones)
    o += _fur("fur", g, [(0.08, 0.08), (0.12, 0.04)], 0.140, 16, 131, 0.9)
    return "\n".join(o)


def kit_cuc_dat(variants="abc"):
    """Round earth lump, 3 variants (standalone, origin at ground)."""
    o = ["# kit_cuc_dat: cuc dat tron, 3 bien the."]
    prof = {"a": "[(0,0),(0.85,0.10),(1.0,0.50),(0.65,0.92),(0,1.0)]", "b": "[(0,0),(1.0,0.15),(0.9,0.60),(0.5,0.95),(0,1.0)]", "c": "[(0,0),(0.75,0.08),(1.0,0.40),(0.80,0.85),(0,1.0)]"}
    scl = {"a": (0.055, 0.050, 0.045), "b": (0.050, 0.055, 0.050), "c": (0.060, 0.045, 0.042)}
    col = {"a": DAT3, "b": DAT, "c": DAT2}
    for v in variants:
        o.append(f'cuc_{v} = revolve({prof[v]}, segs=8) | scale{scl[v]} | smooth(angle=85) | {mat("dat_" + v, col[v], 0.95)} | group("kit_cuc_dat")')
    return "\n".join(o)


def kit_nen_banh_dat(size=1.02):
    """Earth cake base: rounded slab with a few cobble bulges on the sides; z 0..0.07."""
    g = "kit_nen_banh_dat"
    o = ["# kit_nen_banh_dat: nen banh dat bo tron."]
    o.append(f'nen = box({size}, {size}, 0.07, z0=0) | bevel(vertical, 0.10, segs=4) | bevel(top_rim, 0.03, segs=3) | smooth(angle=85) | {mat("nen", DAT, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_mat_nuoc(size=0.64, grid=None):
    """Shallow water over a visible warm mud bed with small tan pebbles (water-reference.md: nearly transparent, light jade tint).
    No geometric ring/streak decals (ripples belong to the shader)."""
    g = "kit_mat_nuoc"
    o = ["# kit_mat_nuoc: day bun nau cam co mounds va soi nho, lop nuoc ngoc rat trong."]
    o.append(f'bun = box({size}, {size}, 0.02, z0=0) | bevel(vertical, 0.06, segs=3) | smooth(angle=85) | {mat("bun", (0.78, 0.52, 0.30), 1.0)} | group("{g}")')
    mp = [((h(i, 1) - 0.5) * size * 0.8, (h(i, 2) - 0.5) * size * 0.8, 0.018) for i in range(14)]
    ms = [(0.07 + 0.04 * h(i, 3), 0.06 + 0.03 * h(i, 4), 0.012) for i in range(14)]
    o.append(f'_mo = revolve([(0,0),(1.0,0.2),(0.8,0.7),(0,1.0)], segs=7) | smooth(angle=85) | {mat("bun2", (0.70, 0.46, 0.27), 1.0)}')
    o.append(f'mo = inst(_mo, at={lst(mp)}, scale={lst(ms)}, group="{g}")')
    sp = [((h(i, 31) - 0.5) * size * 0.9, (h(i, 32) - 0.5) * size * 0.9, 0.019) for i in range(40)]
    ss = [(0.010 + 0.008 * h(i, 33),) * 2 + (0.007 + 0.005 * h(i, 34),) for i in range(40)]
    o.append(f'_sj = revolve([(0,0),(0.9,0.2),(1.0,0.6),(0.5,0.95),(0,1.0)], segs=6) | smooth(angle=60) | {mat("soi", (0.80, 0.66, 0.46), 0.9)}')
    o.append(f'soi = inst(_sj, at={lst(sp)}, scale={lst(ss)}, group="{g}")')
    o.append(f'nuoc = box({size}, {size}, 0.012, z0=0.060) | bevel(vertical, 0.06, segs=3) | {mat("nuoc", (0.58, 0.84, 0.82), 0.05, 0.22)} | group("{g}")')
    return "\n".join(o)


def kit_reu_tham():
    """Moss carpet patch 0.2 x 0.14 (standalone)."""
    g = "kit_reu_tham"
    o = ["# kit_reu_tham: mang reu tham xu 0.2 x 0.14."]
    o.append(f'reu = box(0.20, 0.14, 0.05, z0=0) | bevel(all, 0.024, segs=3) | smooth(angle=85) | {mat("reu", MOSS, 0.85)} | group("{g}")')
    o += _fur("fur", g, [(-0.06, 0.0), (0.0, 0.03), (0.06, -0.02), (0.0, -0.03)], 0.048, 16, 7)
    return "\n".join(o)


def kit_bui_co():
    """Round grass tuft: 7 broad round-tipped blades (standalone)."""
    g = "kit_bui_co"
    o = ["# kit_bui_co: bui co tron."]
    pos, rot, sc = [], [], []
    for b in range(7):
        a = 360 * (b + 0.4 * h(b, 5)) / 7
        pos.append((0, 0, 0)); rot.append((10 + 22 * h(b, 6), 0, a)); sc.append(((0.75 + 0.5 * h(b, 7)),) * 3)
    o.append(f'_bl = sweep([(0.016,0),(0,0.007),(-0.016,0),(0,-0.003)], bezier([(0,0,0),(0,0.006,0.035),(0,0.025,0.065),(0,0.060,0.075)], segs=4), scale_end=0.22) | smooth(angle=85) | {mat("co", (0.50, 0.76, 0.26), 0.85)}')
    o.append(f'bl = inst(_bl, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="{g}")')
    return "\n".join(o)


def kit_cay_la_to():
    """Large-leaf plant: 5 broad rounded leaves on short stems (standalone)."""
    g = "kit_cay_la_to"
    o = ["# kit_cay_la_to: cay la to (5 la rong tron)."]
    pos, rot, sc = [], [], []
    for b in range(5):
        a = 360 * (b + 0.3 * h(b, 15)) / 5
        pos.append((0, 0, 0)); rot.append((28 + 22 * h(b, 16), 0, a)); sc.append(((0.9 + 0.3 * h(b, 17)),) * 3)
    o.append(f'_lt = sweep([(0.040,0),(0.030,0.010),(0.012,0.014),(-0.012,0.014),(-0.030,0.010),(-0.040,0),(-0.030,-0.004),(0.030,-0.004)], bezier([(0,0,0),(0,0.012,0.045),(0,0.050,0.090),(0,0.110,0.100)], segs=6), scale_end=0.45) | smooth(angle=85) | {mat("lato", (0.46, 0.74, 0.24), 0.85)}')
    o.append(f'lt = inst(_lt, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="{g}")')
    return "\n".join(o)


def kit_bong_lua_chin():
    """Ripe rice ear: curved stalk with a chain of 6 round grains drooping (standalone, pivot at stalk base)."""
    g = "kit_bong_lua_chin"
    o = ["# kit_bong_lua_chin: bong lua chin, cuong cong va chuoi 6 hat ru xuong."]
    p0, p1, p2, p3 = (0, 0, 0), (0, 0.010, 0.080), (0, 0.055, 0.150), (0, 0.105, 0.110)
    o.append(f'cuong = sweep([(0.007,0),(0,0.0045),(-0.007,0),(0,-0.0045)], bezier([{p0},{p1},{p2},{p3}], segs=5), scale_end=0.8) | smooth(angle=85) | {mat("cuong", (0.78, 0.74, 0.34), 0.8)} | group("{g}")')
    beads = []
    for tt in (0.55, 0.68, 0.81, 0.94, 1.0):
        pt = bez(p0, p1, p2, p3, tt); beads.append((pt[0], pt[1] + 0.008, pt[2] - 0.010 - 0.0 * tt))
    o.append(f'_hat = revolve([(0,0),(1.0,0.35),(0.85,0.80),(0,1.0)], segs=6) | scale(0.014, 0.014, 0.026) | smooth(angle=85) | {mat("chin", CHIN, 0.7)}')
    o.append(f'hat = inst(_hat, at={lst(beads)}, group="{g}")')
    return "\n".join(o)


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


CHIN = (0.886, 0.698, 0.227)


def kit_coc_tre(height=0.30):
    """Bamboo stake: thick round-top post with two swollen nodes and a straw twine band (standalone)."""
    g = "kit_coc_tre"
    TRE_ = (0.851, 0.698, 0.416); DOT_ = (0.722, 0.545, 0.271); ROM_ = (0.910, 0.761, 0.416)
    o = ["# kit_coc_tre: coc tre dau bo tron, 2 dot phong va day buoc."]
    o.append(f'coc = cyl(0.034, {height}, segs=10, z0=0) | bevel(top_rim, 0.014, segs=2) | smooth(angle=85) | {mat("tre", TRE_, 0.7)} | group("{g}")')
    for i, zz in enumerate((0.07, 0.17)):
        o.append(f'dot{i} = cyl(0.043, 0.026, segs=10, z0={zz}) | smooth(angle=85) | {mat("tre_dot", DOT_, 0.7)} | group("{g}")')
    o.append(f'day = cyl(0.045, 0.014, segs=10, z0=0.23) | smooth(angle=85) | {mat("day", ROM_, 0.9)} | group("{g}")')
    return "\n".join(o)
