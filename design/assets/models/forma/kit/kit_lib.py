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


DAT = (0.760, 0.490, 0.300); DAT2 = (0.640, 0.410, 0.255); DAT3 = (0.830, 0.560, 0.330)
STONE = (0.700, 0.650, 0.580)
MOSS = (0.470, 0.690, 0.250); MOSS2 = (0.560, 0.760, 0.290); FROND = (0.560, 0.780, 0.200)
LUA = (0.500, 0.790, 0.230); LUA2 = (0.640, 0.860, 0.250)

# ---------------------------------------------------------------- kit_la_lua (one blade, 3 curved variants)
LEAF_VARIANTS = {
    "a": ([(0, 0, 0), (0, 0.003, 0.08), (0, 0.014, 0.16), (0, 0.040, 0.225)], 0.026),   # tall, upright, slight lean
    "b": ([(0, 0, 0), (0, 0.010, 0.07), (0, 0.070, 0.135), (0, 0.150, 0.105)], 0.027),  # arches out, tip drooping
    "c": ([(0, 0, 0), (0, 0.007, 0.075), (0, 0.040, 0.145), (0, 0.095, 0.185)], 0.026), # medium arch
}


def leaf_proto(v, name=None, color=LUA, segs=8):
    pts, hw = LEAF_VARIANTS[v]
    path = "bezier([" + ",".join("(%s,%s,%s)" % tuple(f(c) for c in p) for p in pts) + f"], segs={segs})"
    name = name or f"_la_{v}"
    return (f'{name} = sweep([({hw},0),({hw}*0.45,0.0075),(0,0.0095),(-{hw}*0.45,0.0075),(-{hw},0),(0,-0.004)], {path}, scale_end=0.10) | smooth(angle=85)'
            f' | {mat("lua" + v, color, 0.8)}')


def kit_la_lua(variants="abc"):
    """Standalone blades at the origin (parts la_a, la_b, la_c)."""
    out = ["# kit_la_lua: mot cong lua, 3 bien the cong (a dung, b xoe rung ngon, c vua)."]
    for v, c in (("a", LUA), ("b", LUA), ("c", LUA2)):
        if v not in variants:
            continue
        out.append(leaf_proto(v, f"la_{v}", c).replace(f"la_{v} =", f"la_{v} =") + ' | group("kit_la_lua")')
    return "\n".join(out)


# ---------------------------------------------------------------- kit_khom_lua_xanh (3 clump variants from blades)
CLUMPS = {
    "a": [("a", 0, 1, 1.10), ("a", 150, 3, 1.00), ("a", 260, 2, 1.05), ("c", 60, 8, 0.95), ("c", 205, 9, 0.9), ("c", 320, 7, 1.0), ("b", 105, 12, 0.85), ("b", 235, 14, 0.9), ("b", 345, 12, 0.8)],
    "b": [("a", 30, 2, 1.12), ("a", 190, 2, 1.0), ("c", 100, 9, 1.0), ("c", 280, 8, 0.95), ("c", 0, 7, 0.9), ("b", 65, 13, 0.85), ("b", 150, 14, 0.8), ("b", 230, 12, 0.9), ("b", 315, 15, 0.85)],
    "c": [("a", 80, 3, 1.05), ("a", 230, 2, 0.95), ("c", 10, 8, 0.9), ("c", 140, 8, 1.0), ("c", 300, 9, 0.85), ("b", 45, 12, 0.8), ("b", 190, 13, 0.85), ("b", 335, 14, 0.8)],
}


def clump(v, name=None):
    """Clump built from kit_la_lua blades via inst(); radius ~0.12 m, height ~0.2 m."""
    name = name or f"khom_{v}"
    spec = CLUMPS[v]
    out = []
    for pv in ("a", "b", "c"):
        rows = [(i, s) for i, s in enumerate(spec) if s[0] == pv]
        if not rows:
            continue
        pos = [(0.004 * math.cos(math.radians(s[1])), 0.004 * math.sin(math.radians(s[1])), 0.0) for i, s in rows]
        rot = [(s[2], 0, s[1] + 90) for i, s in rows]
        sc = [(s[3] * (0.95 + 0.1 * h(i + len(name), 3)),) * 3 for i, s in rows]
        out.append(leaf_proto(pv, f"_{name}_p{pv}", LUA if pv != "c" else LUA2))
        out.append(f'{name}_{pv} = inst(_{name}_p{pv}, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="kit_khom_lua_xanh/{name}")')
    out.append(f'{name}_co = revolve([(0,0),(0.030,0),(0.034,0.012),(0.022,0.022),(0,0.024)], segs=10) | smooth(angle=85) | {mat("co_khom", (0.46, 0.62, 0.24), 0.9)} | group("kit_khom_lua_xanh/{name}")')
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


def kit_bo_dat_thang(length=0.64):
    """Straight bund module: rounded log-like earth wall with two staggered rows of cobbles, round stones, moss top with bumps
    and dense frond sprays. Runs along +x (centred), outer face at -y, ground at z=0; footprint length x 0.16."""
    g = "kit_bo_dat_thang"
    L = length
    o = [f"# kit_bo_dat_thang: doan bo dat thang {L} m x 0.16 m, thanh dat cuon tron co hai hang cuc dat va da tron, mat bo reu va la toa."]
    o.append(f'tuong = box({L}, 0.16, 0.13, z0=0) | bevel(all, 0.06, segs=4) | smooth(angle=85) | {mat("dat", DAT, 0.9)} | group("{g}")')
    prof = "revolve([(0,0),(0.85,0.08),(1.0,0.45),(0.7,0.9),(0,1.0)], segs=9) | smooth(angle=85)"
    tones = [(DAT3, "dat3"), (DAT, "dat"), (DAT2, "dat2")]
    for row, (z, y, n, seed) in enumerate(((0.035, -0.088, 11, 11), (0.088, -0.080, 10, 21))):
        pos = [[], [], []]; sc = [[], [], []]
        for i in range(n):
            x = -L / 2 + 0.035 + (L - 0.07) * (i + (0.0 if row == 0 else 0.5)) / n
            t = int(h(seed + i, 9) * 3) % 3
            s0 = 0.043 + 0.014 * h(seed + i, 3)
            pos[t].append((x, y, z + 0.012 * (h(seed + i, 2) - 0.5))); sc[t].append((s0 * 1.2, s0 * 0.95, s0 * 0.95))
        for t in range(3):
            if pos[t]:
                o.append(f'_cb{row}{t} = {prof} | {mat(tones[t][1], tones[t][0], 0.95)}')
                o.append(f'cb{row}{t} = inst(_cb{row}{t}, at={lst(pos[t])}, scale={lst(sc[t])}, group="{g}")')
    pos = [(-0.19, -0.088, 0.062), (0.10, -0.090, 0.062), (0.26, 0.085, 0.055)]
    ss = [(0.048, 0.036, 0.040), (0.044, 0.034, 0.038), (0.042, 0.034, 0.036)]
    o.append(f'_da = revolve([(0,0),(0.9,0.2),(1.0,0.6),(0.55,0.95),(0,1.0)], segs=8) | smooth(angle=85) | {mat("da", STONE, 0.95)}')
    o.append(f'da = inst(_da, at={lst(pos)}, scale={lst(ss)}, group="{g}")')
    o.append(f'reu = box({L - 0.03}, 0.15, 0.05, z0=0.115) | bevel(all, 0.025, segs=3) | smooth(angle=85) | {mat("reu", MOSS, 0.85)} | group("{g}")')
    bp = [(-0.26 + 0.10 * i + 0.02 * (h(i, 41) - 0.5), (h(i, 42) - 0.5) * 0.05, 0.158) for i in range(6)]
    bs = [(0.05 + 0.02 * h(i, 43), 0.045 + 0.015 * h(i, 44), 0.030) for i in range(6)]
    o.append(f'_bump = revolve([(0,0),(1.0,0.12),(0.95,0.5),(0.5,0.92),(0,1.0)], segs=7) | smooth(angle=85) | {mat("reu2", MOSS2, 0.85)}')
    o.append(f'bump = inst(_bump, at={lst(bp)}, scale={lst(bs)}, group="{g}")')
    for i, (cx, cy, n, sc_) in enumerate(((-0.22, -0.015, 8, 1.0), (-0.04, 0.02, 7, 0.9), (0.14, -0.02, 8, 1.0), (0.27, 0.025, 6, 0.85))):
        o += _spray(f"spray{i + 1}", g, cx, cy, 0.158, n, 51 + 10 * i, sc_)
    return "\n".join(o)


def kit_bo_dat_goc():
    """Rounded corner module: inner corner at the origin, occupies x,y in [0,0.19], outer corner rounded."""
    g = "kit_bo_dat_goc"
    o = ["# kit_bo_dat_goc: goc bo bo tron (goc trong o goc toa do), noi hai doan kit_bo_dat_thang."]
    quad = "box(0.21, 0.21, 0.3, z0=0, at=(0.105, 0.105, 0))"
    o.append(f'_b = revolve([(0,0),(0.186,0),(0.192,0.03),(0.192,0.085),(0.178,0.118),(0.10,0.126),(0,0.126)], segs=28) | intersect({quad})')
    o.append(f'tuong = _b | smooth(angle=85) | {mat("dat", DAT, 0.9)} | group("{g}")')
    o += [l for l in _lumps("lump_out", g, 3, 0.07, 0.15, 0.0, 0.03, 0.10, 71)]
    # re-place lumps on the rounded outer arc: replace the straight-line lumps by arc positions
    pos = []; sc = []
    for i in range(4):
        a = math.radians(12 + 22 * i + 6 * h(i, 81))
        r = 0.192 + 0.004
        pos.append((r * math.cos(a), r * math.sin(a), 0.03 + 0.07 * h(i, 82)))
        s = 0.04 + 0.02 * h(i, 83); sc.append((s * 1.1, s, 0.9 * s))
    o = [l for l in o if not l.startswith(("_lump_out", "lump_out"))]
    o.append(f'_lump_arc = revolve([(0,0),(1.0,0.12),(1.0,0.58),(0.55,0.94),(0,1.0)], segs=7) | smooth(angle=85) | {mat("dat3", DAT3, 0.95)}')
    o.append(f'lump_arc = inst(_lump_arc, at={lst(pos)}, scale={lst(sc)}, group="{g}")')
    o.append(f'_m = revolve([(0,0.108),(0.176,0.108),(0.182,0.125),(0.178,0.148),(0.160,0.158),(0,0.160)], segs=28) | intersect({quad})')
    o.append(f'reu = _m | smooth(angle=85) | {mat("reu", MOSS, 0.85)} | group("{g}")')
    o += _spray("spray1", g, 0.10, 0.10, 0.15, 8, 91)
    o.append(f'_bumpc = revolve([(0,0),(1.0,0.12),(0.95,0.5),(0.5,0.92),(0,1.0)], segs=6) | scale(0.055, 0.05, 0.032) | smooth(angle=85) | {mat("reu2", MOSS2, 0.85)}')
    o.append(f'bumpc = inst(_bumpc, at={lst([(0.05, 0.13, 0.150), (0.14, 0.06, 0.150)])}, group="{g}")')
    return "\n".join(o)
