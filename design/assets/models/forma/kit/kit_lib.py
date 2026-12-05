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
    "a": ([(0, 0, 0), (0, 0.001, 0.05), (0, 0.005, 0.10), (0, 0.014, 0.148)], 0.011),   # straight (tip ~10 deg)
    "b": ([(0, 0, 0), (0, 0.003, 0.05), (0, 0.016, 0.10), (0, 0.045, 0.138)], 0.011),   # medium bend (~35 deg)
    "c": ([(0, 0, 0), (0, 0.006, 0.055), (0, 0.032, 0.108), (0, 0.075, 0.100)], 0.011), # drooping (~60 deg, tip below apex)
}
LEAF_COL = [(0.306, 0.541, 0.165), (0.490, 0.729, 0.227), (0.788, 0.871, 0.369)]   # base #4E8A2A, mid #7DBA3A, tip #C9DE5E


def _split(pts, t):
    p0, p1, p2, p3 = [tuple(p) for p in pts]
    L = lambda a, b: tuple(x + (y - x) * t for x, y in zip(a, b))
    a1, a2, a3 = L(p0, p1), L(p1, p2), L(p2, p3)
    b1, b2 = L(a1, a2), L(a2, a3)
    c = L(b1, b2)
    return (p0, a1, b1, c), (c, b2, a3, p3)


def _bz(pts, segs):
    return "bezier([" + ",".join("(%s,%s,%s)" % tuple(f(c) for c in p) for p in pts) + f"], segs={segs})"


def leaf_parts(v, name, segs=3):
    """Slender leaf with a V (chevron) fold along the midrib, widest at ~1/3, round soft tip, 3 colour parts base/mid/tip along the length.
    Returns 3 proto lines named {name}1/{name}2/{name}3 (~84 tris per leaf)."""
    pts, hw = LEAF_VARIANTS[v]
    lo, rest = _split(pts, 0.34)
    mid, tip = _split(rest, 0.52)
    prof = lambda w_: f"[({w_:.4f},0),(0,0.0065),(-{w_:.4f},0),(0,0.0022)]"
    w0 = hw * 0.62
    wm = hw          # widest at the end of part 1 (~1/3)
    w2 = hw * 0.78
    lines = [
        f'{name}1 = sweep({prof(w0)}, {_bz(lo, segs)}, scale_end={wm / w0:.3f}, twist=6) | smooth(angle=85) | {mat("lua1" + v, LEAF_COL[0], 0.8)}',
        f'{name}2 = sweep({prof(wm)}, {_bz(mid, segs)}, scale_end={w2 / wm:.3f}, twist=6) | smooth(angle=85) | {mat("lua2" + v, LEAF_COL[1], 0.8)}',
        f'{name}3 = sweep({prof(w2)}, {_bz(tip, segs)}, scale_end=0.16, twist=6) | smooth(angle=85) | {mat("lua3" + v, LEAF_COL[2], 0.8)}',
    ]
    return lines


def kit_la_lua(variants="abc"):
    """Standalone slender blades at the origin: per variant 3 colour parts (la_a_1..3)."""
    out = ["# kit_la_lua: mot cong lua thon co nep gap V, 3 tong mau doc la, 3 muc cong (a thang, b vua, c ru)."]
    for v in variants:
        for ln in leaf_parts(v, f"la_{v}_"):
            out.append(ln + ' | group("kit_la_lua")')
    return "\n".join(out)


def _brush(nin, nmid, nout, seed):
    """Vase-shaped clump spec (golden-angle azimuth +-15): centre straight and tallest, middle ring medium bend, outer droop.
    Returns [(variant, azimuth, lean, scale)]."""
    spec = []
    n = nin + nmid + nout
    for i in range(n):
        az = (i * 137.5 + (h(seed + i, 1) - 0.5) * 30) % 360
        if i < nin:
            spec.append(("a", az, 0 + 3 * h(seed + i, 2), 1.00 + 0.08 * h(seed + i, 3)))
        elif i < nin + nmid:
            spec.append(("b", az, 4 + 4 * h(seed + i, 2), 0.92 + 0.08 * h(seed + i, 3)))
        else:
            spec.append(("c", az, 8 + 6 * h(seed + i, 2), 0.84 + 0.08 * h(seed + i, 3)))
    return spec


CLUMPS = {"a": _brush(3, 4, 3, 10), "b": _brush(3, 5, 4, 40), "c": _brush(2, 4, 3, 70)}


CLUMP_SCALE = 0.80


CLUMP_SCALE = 0.85


def clump(v, name=None):
    """Vase clump from slender blades: 3 colour parts share transforms (inst), narrow base (no collar disc)."""
    name = name or f"khom_{v}"
    spec = CLUMPS[v]
    out = []
    for pv in ("a", "b", "c"):
        rows = [(i, s_) for i, s_ in enumerate(spec) if s_[0] == pv]
        if not rows:
            continue
        pos = [(0.004 * math.cos(math.radians(s_[1])), 0.004 * math.sin(math.radians(s_[1])), 0.0) for i, s_ in rows]
        rot = [(-s_[2], 0, s_[1] + 90) for i, s_ in rows]
        sc = [(CLUMP_SCALE * s_[3] * (0.95 + 0.1 * h(i + len(name), 3)),) * 3 for i, s_ in rows]
        lines = leaf_parts(pv, f"_{name}_p{pv}")
        out += lines
        for k in (1, 2, 3):
            out.append(f'{name}_{pv}{k} = inst(_{name}_p{pv}{k}, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="kit_khom_lua_xanh/{name}")')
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
    path = "bezier([(0,0,0),(0,0.014,0.026),(0,0.042,0.038),(0,0.075,0.010)], segs=4)"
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
            out.append(f'_{name}{t} = sweep([(0.021,0),(0,0.007),(-0.021,0),(0,-0.003)], {path}, scale_end=0.30) | smooth(angle=85) | {mat("fur" + str(t), FUR_COL[t], 0.85)}')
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
PEBBLE = "revolve([(0,0),(0.60,0.04),(0.90,0.14),(1.0,0.40),(0.95,0.70),(0.70,0.92),(0.30,0.99),(0,1.0)], segs=9) | smooth(angle=60)"
# 5 variants (length, height, depth) in metres, section 9
DA_VAR = [(0.072, 0.030, 0.045), (0.080, 0.034, 0.050), (0.064, 0.028, 0.040), (0.090, 0.036, 0.056), (0.058, 0.026, 0.036)]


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
        x += l + 0.003 + 0.002 * h(seed + i, 6)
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
    """Straight dry-stone bund (section 9, lowered ~20%): dark core fully hidden by tight flattened pebbles (3 staggered outer rows leaning
    in 7 deg, 2 inner rows ~70%, end stones closing the cross-section), soil crown, moss pad over ~70% of the crown with draping tufts.
    Runs along +x (centred), outer face at -y, ground z=0, footprint 0.16 wide, height ~0.12."""
    g = "kit_bo_dat_thang"
    L = length
    o = [f"# kit_bo_dat_thang: bo da rap {L} m: vien det ep sat 3 hang ngoai so le, 2 hang trong, dong dau kin, noc dat phu reu."]
    o.append(f'loi = box({L - 0.01}, 0.10, 0.100, z0=0) | bevel(vertical, 0.03, segs=3) | bevel(top_rim, 0.025, segs=3) | smooth(angle=60) | {mat("loi", CORE, 0.95)} | group("{g}")')
    o.append(f'noc = box({L - 0.01}, 0.115, 0.035, z0=0.083) | bevel(vertical, 0.04, segs=3) | bevel(top_rim, 0.022, segs=3) | smooth(angle=60) | {mat("noc", CROWN, 0.95)} | group("{g}")')
    o += _da_protos("dr", g)
    out = _row(-L / 2 + 0.01, L / 2 - 0.01, -0.058, 0.000, 11) + _row(-L / 2 + 0.01, L / 2 - 0.01, -0.055, 0.034, 31, offset=0.035) + _row(-L / 2 + 0.01, L / 2 - 0.01, -0.052, 0.068, 41, offset=0.0)
    inner = _row(-L / 2 + 0.01, L / 2 - 0.01, 0.056, 0.000, 51, 0.7, rx=-7.0) + _row(-L / 2 + 0.01, L / 2 - 0.01, 0.053, 0.030, 71, 0.7, offset=0.025, rx=-7.0)
    ends = []
    for sx_ in (-1, 1):
        for k, z in enumerate((0.0, 0.034, 0.068)):
            for yy in (-0.035, 0.0, 0.035):
                ends.append((sx_ * (L / 2 - 0.014), yy, z, 0.050, 0.034, 0.040, 90 + (h(k * 3 + sx_ + 9, 4) - 0.5) * 10, 0.0))
    o += _da_insts("dr", g, out + inner + ends)
    o.append(f'pad = box({L * 0.70}, 0.075, 0.030, z0=0.108) | bevel(vertical, 0.03, segs=3) | bevel(top_rim, 0.018, segs=3) | smooth(angle=60) | {mat("pad", FUR_COL[2], 0.85)} | group("{g}")')
    cs = [(-0.25, -0.030), (-0.12, -0.040), (0.00, -0.032), (0.12, -0.040), (0.25, -0.030)]
    o += _fur("fur", g, cs, 0.118, 13, 51, 0.9)
    return "\n".join(o)


def kit_bo_dat_goc():
    """Rounded corner of the dry-stone bund: quarter-disc core + crown hidden by three rows of pebbles on the outer arc (radius matches the
    straight module's outer stone face, ~0.135 from the inner corner), moss cap with draping tufts. Inner corner at the origin."""
    g = "kit_bo_dat_goc"
    o = ["# kit_bo_dat_goc: goc bo da rap bo cung lien voi doan thang, 3 hang vien chay theo cung."]
    quad = "box(0.16, 0.16, 0.3, z0=0, at=(0.08, 0.08, 0))"
    o.append(f'_c = revolve([(0,0),(0.100,0),(0.108,0.03),(0.108,0.085),(0.100,0.100),(0,0.102)], segs=28) | intersect({quad})')
    o.append(f'loi = _c | smooth(angle=60) | {mat("loi", CORE, 0.95)} | group("{g}")')
    o.append(f'_n = revolve([(0,0.083),(0.108,0.083),(0.116,0.092),(0.112,0.112),(0.095,0.118),(0,0.118)], segs=28) | intersect({quad})')
    o.append(f'noc = _n | smooth(angle=60) | {mat("noc", CROWN, 0.95)} | group("{g}")')
    o += _da_protos("dr", g)
    stones = []
    for row, (z, r, off, seed) in enumerate(((0.0, 0.118, 0.0, 91), (0.034, 0.115, 0.5, 111), (0.068, 0.112, 0.0, 131))):
        a_ = math.radians(3)
        i = 0
        while True:
            l, hh, d = DA_VAR[int(h(seed + i, 1) * 5) % 5]
            l *= 0.8
            da = l / r
            if a_ + da > math.radians(87):
                break
            ang = a_ + da / 2 + off * 0.4 * da
            stones.append((r * math.cos(ang), r * math.sin(ang), z, l, hh, d, math.degrees(ang) + 90 + (h(seed + i, 4) - 0.5) * 8, 7.0 + (h(seed + i, 5) - 0.5) * 6))
            a_ += da + 0.003 / r
            i += 1
    o += _da_insts("dr", g, stones)
    o.append(f'_m = revolve([(0,0.110),(0.090,0.110),(0.102,0.118),(0.098,0.130),(0.076,0.134),(0,0.134)], segs=28) | intersect({quad})')
    o.append(f'pad = _m | smooth(angle=60) | {mat("pad", FUR_COL[2], 0.85)} | group("{g}")')
    o += _fur("fur", g, [(0.055, 0.055), (0.095, 0.035), (0.035, 0.095)], 0.118, 14, 131, 0.8)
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
    """Water per water-reference.md: real muddy bed (#7A5236-#8C6040) with soft mounds and 1-3 cm tan pebbles, darker wet strip at the
    stone foot, ONE very thin transparent plane 5 cm above the mud (#5FB8B0, alpha 0.2, preview only). No white rings or streaks."""
    g = "kit_mat_nuoc"
    o = ["# kit_mat_nuoc: day bun nau that, soi, dai bun uot sat bo, mot mat nuoc trong rat mong."]
    o.append(f'bun = box({size}, {size}, 0.02, z0=0) | bevel(vertical, 0.05, segs=3) | smooth(angle=85) | {mat("bun", (0.514, 0.349, 0.231), 1.0)} | group("{g}")')
    mp = [((h(i, 1) - 0.5) * size * 0.85, (h(i, 2) - 0.5) * size * 0.85, 0.018) for i in range(18)]
    ms = [(0.06 + 0.05 * h(i, 3), 0.05 + 0.04 * h(i, 4), 0.010 + 0.006 * h(i, 5)) for i in range(18)]
    o.append(f'_mo = revolve([(0,0),(1.0,0.2),(0.8,0.7),(0,1.0)], segs=8) | smooth(angle=85) | {mat("bun2", (0.549, 0.376, 0.251), 1.0)}')
    o.append(f'mo = inst(_mo, at={lst(mp)}, scale={lst(ms)}, group="{g}")')
    sp = [((h(i, 31) - 0.5) * size * 0.9, (h(i, 32) - 0.5) * size * 0.9, 0.019) for i in range(48)]
    ss = [(0.010 + 0.008 * h(i, 33),) * 2 + (0.007 + 0.006 * h(i, 34),) for i in range(48)]
    o.append(f'_sj = revolve([(0,0),(0.9,0.2),(1.0,0.6),(0.5,0.95),(0,1.0)], segs=7) | smooth(angle=60) | {mat("soi", (0.780, 0.640, 0.440), 0.9)}')
    o.append(f'soi = inst(_sj, at={lst(sp)}, scale={lst(ss)}, group="{g}")')
    hs = size / 2
    wet = f"{mat('bunuot', (0.420, 0.270, 0.176), 1.0)}"
    o.append(f'uot1 = box({size}, 0.045, 0.006, z0=0.019, at=(0, {-hs + 0.0225}, 0)) | {wet} | group("{g}")')
    o.append(f'uot2 = box({size}, 0.045, 0.006, z0=0.019, at=(0, {hs - 0.0225}, 0)) | {wet} | group("{g}")')
    o.append(f'uot3 = box(0.045, {size - 0.09}, 0.006, z0=0.019, at=({-hs + 0.0225}, 0, 0)) | {wet} | group("{g}")')
    o.append(f'uot4 = box(0.045, {size - 0.09}, 0.006, z0=0.019, at=({hs - 0.0225}, 0, 0)) | {wet} | group("{g}")')
    o.append(f'nuoc = box({size}, {size}, 0.004, z0=0.070) | {mat("nuoc", (0.373, 0.722, 0.690), 0.05, 0.20)} | group("{g}")')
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
    """Small round-leaf plant: 4 broad oval leaves with a midrib vein on short stems, rounded tips (standalone, ~0.12 m)."""
    g = "kit_cay_la_to"
    o = ["# kit_cay_la_to: cay la tron ban to nho, 4 la bau duc co gan."]
    pos, rot, sc = [], [], []
    for b in range(4):
        a = 360 * (b + 0.35 * h(b, 15)) / 4
        pos.append((0, 0, 0.022)); rot.append((-(40 + 14 * h(b, 16)), 0, a)); sc.append(((0.85 + 0.3 * h(b, 17)),) * 3)
    # stems
    o.append(f'_st = sweep([(0.004,0),(0,0.004),(-0.004,0),(0,-0.004)], bezier([(0,0,0),(0,0.002,0.015),(0,0.008,0.030),(0,0.016,0.040)], segs=2), scale_end=0.9) | smooth(angle=85) | {mat("cuong", (0.360, 0.560, 0.200), 0.85)}')
    o.append(f'st = inst(_st, at={lst([(0, 0, 0)] * 4)}, rot={lst([(-(40 + 14 * h(b, 16)) * 0.0, 0, 360 * (b + 0.35 * h(b, 15)) / 4) for b in range(4)])}, group="{g}")')
    # oval leaf with a V fold (vein): wide in the middle, round ends
    path = "bezier([(0,0,0),(0,0.006,0.026),(0,0.026,0.052),(0,0.062,0.060)], segs=5)"
    o.append(f'_lt1 = sweep([(0.012,0),(0,0.005),(-0.012,0),(0,0.002)], {path}, scale_end=2.4) | smooth(angle=85) | {mat("lato", (0.420, 0.690, 0.230), 0.85)}')
    o.append(f'lt = inst(_lt1, at={lst([(p[0], p[1], 0.036) for p in pos])}, rot={lst(rot)}, scale={lst(sc)}, group="{g}")')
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
