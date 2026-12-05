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


def _lin(c):
    return tuple(x ** 2.2 for x in c)


def mat(name, c, rough=0.85, alpha=None, emis=0.0):
    a = f", alpha={alpha}" if alpha is not None else ""
    if emis:
        a += f", emissive={rgb(tuple(v * emis for v in _lin(c)))}"
    return f'mat("{name}", color={rgb(_lin(c))}, roughness={rough}{a})'


DAT = (0.780, 0.500, 0.290); DAT2 = (0.680, 0.430, 0.250); DAT3 = (0.860, 0.580, 0.330)
STONE = (0.700, 0.650, 0.580)
MOSS = (0.470, 0.690, 0.250); MOSS2 = (0.560, 0.760, 0.290); FROND = (0.560, 0.780, 0.200)
LUA = (0.500, 0.790, 0.230); LUA2 = (0.640, 0.860, 0.250)

# ---------------------------------------------------------------- kit_la_lua (one blade, 3 curved variants)
LEAF_VARIANTS = {
    "a": ([(0, 0, 0), (0, 0.001, 0.05), (0, 0.004, 0.10), (0, 0.010, 0.150)], 0.0120),   # straight (tip ~10 deg)
    "b": ([(0, 0, 0), (0, 0.002, 0.05), (0, 0.010, 0.10), (0, 0.028, 0.145)], 0.0120),   # medium bend (~35 deg)
    "c": ([(0, 0, 0), (0, 0.004, 0.05), (0, 0.022, 0.10), (0, 0.060, 0.125)], 0.0120), # drooping (~60 deg, tip below apex)
}
LEAF_EMIS = 0.0
LEAF_COL = [(0.52, 0.64, 0.28), (0.62, 0.82, 0.30), (0.70, 0.88, 0.32), (0.78, 0.92, 0.35), (0.84, 0.95, 0.40)]   # R as #29, tip #C8E060


def _split(pts, t):
    p0, p1, p2, p3 = [tuple(p) for p in pts]
    L = lambda a, b: tuple(x + (y - x) * t for x, y in zip(a, b))
    a1, a2, a3 = L(p0, p1), L(p1, p2), L(p2, p3)
    b1, b2 = L(a1, a2), L(a2, a3)
    c = L(b1, b2)
    return (p0, a1, b1, c), (c, b2, a3, p3)


def _bz(pts, segs):
    return "bezier([" + ",".join("(%s,%s,%s)" % tuple(f(c) for c in p) for p in pts) + f"], segs={segs})"


LEAF_THICK = 0.0008
NP = 12      # colour parts along a blade (smooth gradient: <= 3 % lightness step between neighbours)


def _leaf_col(k):
    """Colour of part k (0..NP-1): piecewise-linear interpolation of LEAF_COL (sRGB) along the blade."""
    t = (k + 0.5) / NP * (len(LEAF_COL) - 1)
    i = min(int(t), len(LEAF_COL) - 2); f = t - i
    return tuple(LEAF_COL[i][c] + (LEAF_COL[i + 1][c] - LEAF_COL[i][c]) * f for c in range(3))


def leaf_parts(v, name, segs=3):
    """Thin flat rice blade with a shallow V fold along the midrib (open ribbon, 0.0008 thick, 6-point profile), widest at ~1/3, tapering to a clean point,
    NP colour parts (smooth gradient). Pieces are sweeps of a split bezier; no twist (twist per piece made hooks). Returns NP proto lines {name}1..{name}NP."""
    pts, hw = LEAF_VARIANTS[v]
    wd = lambda t: hw * (0.62 + 0.38 * (t / 0.34) if t < 0.34 else (1.0 - 0.97 * ((t - 0.34) / 0.66) ** 1.25))
    th = LEAF_THICK
    def prof(w_):
        f = 0.30 * w_
        return f"[({-w_:.5f},{f:.5f}),(0,0),({w_:.5f},{f:.5f}),({w_:.5f},{f + th:.5f}),(0,{th:.5f}),({-w_:.5f},{f + th:.5f})]"
    lines = []
    cur = [tuple(p) for p in pts]
    t0 = 0.0
    for k in range(NP):
        t1 = (k + 1) / NP
        u = (t1 - t0) / (1.0 - t0)
        part, cur = _split(cur, u) if k < NP - 1 else (cur, None)
        w0 = max(wd(t0), 1e-4); w1 = max(wd(t1), hw * 0.02)
        # sweep along +x (stable frame; a path close to +z gave an unstable start frame and a kink at every piece), then rotate x -> z
        part_x = [(p[2], p[1], p[0]) for p in part]
        if k < NP - 1:      # overlap the next piece by 1.5 % of the blade so the end cap is buried inside it (no seam notch)
            q = part_x[-1]; r_ = part_x[-2]
            part_x = part_x[:-1] + [(q[0] + 0.015 * (q[0] - r_[0]) * 3, q[1] + 0.015 * (q[1] - r_[1]) * 3, q[2] + 0.015 * (q[2] - r_[2]) * 3)]
        lines.append(f'{name}{k + 1} = sweep({prof(w0)}, {_bz(part_x, segs)}, scale_end={w1 / w0:.3f}) | smooth(angle=85) | rot(0, -90, 0) | {mat("lua%d%s" % (k + 1, v), _leaf_col(k), 0.95, emis=LEAF_EMIS)}')
        t0 = t1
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
            spec.append(("a", az, 3 + 4 * h(seed + i, 2), 1.00 + 0.08 * h(seed + i, 3)))
        elif i < nin + nmid:
            spec.append(("b", az, 10 + 6 * h(seed + i, 2), 0.95 + 0.08 * h(seed + i, 3)))
        else:
            spec.append(("c", az, 17 + 6 * h(seed + i, 2), 0.92 + 0.08 * h(seed + i, 3)))
    return spec


CLUMPS = {"a": _brush(2, 3, 2, 10), "b": _brush(2, 3, 1, 40), "c": _brush(2, 3, 2, 70)}


CLUMP_SCALE = 0.85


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
        for k in range(1, NP + 1):
            out.append(f'{name}_{pv}{k} = inst(_{name}_p{pv}{k}, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="kit_khom_lua_xanh/{name}")')
    return "\n".join(out)


def clump_multi(v, placements, name=None):
    """All placements of clump variant v as ONE proto set and ONE inst set per colour part (placements = [(tx, ty, tz, theta_deg)]).
    Keeps the Forma statement count low (a statement limit of 4096) while every clump keeps its own position, azimuth and jitter."""
    name = name or f"khom_{v}"
    spec = CLUMPS[v]
    out = []
    for pv in ("a", "b", "c"):
        rows = [(i, s_) for i, s_ in enumerate(spec) if s_[0] == pv]
        if not rows:
            continue
        pos, rot, sc = [], [], []
        for pi, (tx, ty, tz, th) in enumerate(placements):
            c_, s2 = math.cos(math.radians(th)), math.sin(math.radians(th))
            for i, s_ in rows:
                px_, py_ = 0.004 * math.cos(math.radians(s_[1])), 0.004 * math.sin(math.radians(s_[1]))
                pos.append((px_ * c_ - py_ * s2 + tx, px_ * s2 + py_ * c_ + ty, tz))
                rot.append((-s_[2], 0, s_[1] + 90 + th))
                sc.append((CLUMP_SCALE * s_[3] * (0.95 + 0.1 * h(i + pi * 7 + len(name), 3)),) * 3)
        out += leaf_parts(pv, f"_{name}_p{pv}")
        for k in range(1, NP + 1):
            out.append(f'{name}_{pv}{k} = inst(_{name}_p{pv}{k}, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="base")')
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
MOSS_TONES = [(0.612, 0.761, 0.227), (0.710, 0.839, 0.353), (0.788, 0.871, 0.369), (0.369, 0.557, 0.165)]   # #9CC23A, #B5D65A, #C9DE5E, core #5E8E2A
MOSS_LEAF = "sweep([(0.0085,0),(0.0050,0.0025),(0,0.0045),(-0.0050,0.0025),(-0.0085,0),(0,-0.0008)], bezier([(0,0,0),(0,0.004,0.016),(0,0.012,0.030),(0,0.024,0.034)], segs=4), scale_end=0.10) | smooth(angle=85)"


def _tuft_leaves(name, g, centres, seed, n=10):
    """Moss tuft: n small blades (0.2-0.3 scale of a rice leaf, length ~0.015-0.035) fanned in all directions, tips slightly drooping;
    dark core blades low in the middle, light blades outside. centres = [(x, y, z, scale)]."""
    sets = [([], [], []) for _ in range(4)]
    k = 0
    for ci, (cx, cy, cz, sc0) in enumerate(centres):
        for i in range(n):
            core = i < n // 4
            az = (i * 137.5 + 360 * h(seed + ci * 31 + i, 1)) % 360
            lean = (6 + 14 * h(seed + ci * 31 + i, 2)) if core else (30 + 36 * h(seed + ci * 31 + i, 2))
            r = (0.002 if core else 0.006 + 0.008 * h(seed + ci * 31 + i, 3))
            x = cx + r * math.cos(math.radians(az)); y = cy + r * math.sin(math.radians(az))
            sz = sc0 * (0.55 + 0.9 * h(seed + ci * 31 + i, 4)) * (0.8 if core else 1.0)
            t = 3 if core else int(h(seed + ci * 31 + i, 5) * 3) % 3
            sets[t][0].append((x, y, cz)); sets[t][1].append((-lean, 0, az + 90)); sets[t][2].append((sz, sz, sz))
    out = []
    for t in range(4):
        if sets[t][0]:
            out.append(f'_{name}{t} = {MOSS_LEAF} | {mat("reu" + str(t), MOSS_TONES[t], 0.85)}')
            out.append(f'{name}{t} = inst(_{name}{t}, at={lst(sets[t][0])}, rot={lst(sets[t][1])}, scale={lst(sets[t][2])}, group="{g}")')
    return out


def _moss(name, g, boxes, n, seed, drape=None):
    """Continuous shaggy moss strip: tufts packed in rows (~70% coverage) over the given boxes [(x0,x1,y0,y1,z)] plus draping tufts over the
    outer edge (drape = [(x0,x1,y,z)]). n = tuft density per metre of length."""
    centres = []
    for (x0, x1, y0, y1, z) in boxes:
        nx = max(3, int((x1 - x0) * n))
        rows = 3 if (y1 - y0) > 0.06 else 2
        for r in range(rows):
            for i in range(nx):
                if h(seed + r * 57 + i, 7) < 0.18:
                    continue    # leave ~15-20% soil showing
                x = x0 + (x1 - x0) * (i + 0.5 + 0.35 * (h(seed + r * 57 + i, 1) - 0.5)) / nx
                y = y0 + (y1 - y0) * (r + 0.5 + 0.3 * (h(seed + r * 57 + i, 2) - 0.5)) / rows
                centres.append((x, y, z, 1.35 + 0.3 * h(seed + r * 57 + i, 3)))
    for (x0, x1, y, z) in (drape or []):
        nx = max(4, int((x1 - x0) * n))
        for i in range(nx):
            x = x0 + (x1 - x0) * (i + 0.5 * h(seed + i, 8)) / nx
            centres.append((x, y + (h(seed + i, 9) - 0.5) * 0.008, z, 1.5))
    return _tuft_leaves(name, g, centres, seed)


def _fur(name, g, centres, z, n, seed, scale=1.0, outward=None):
    """Back-compat wrapper: small round moss cushions at the given centres (no spiky fans)."""
    boxes = [(cx - 0.03, cx + 0.03, cy - 0.025, cy + 0.025, z) for cx, cy in centres]
    return _moss(name, g, boxes, 8, seed)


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
PEBBLE = "revolve([(0,0),(0.40,0.012),(0.70,0.05),(0.88,0.12),(0.97,0.24),(1.0,0.40),(0.98,0.56),(0.90,0.72),(0.74,0.86),(0.50,0.95),(0.24,0.99),(0,1.0)], segs=20) | smooth(angle=60)"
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
    inner = _row(-L / 2 + 0.01, L / 2 - 0.01, 0.056, 0.012, 51, 0.8, rx=-7.0)
    ends = []
    for sx_ in (-1, 1):
        for k, z in enumerate((0.0, 0.034, 0.068)):
            for yy in (-0.035, 0.0, 0.035):
                ends.append((sx_ * (L / 2 - 0.014), yy, z, 0.050, 0.034, 0.040, 90 + (h(k * 3 + sx_ + 9, 4) - 0.5) * 10, 0.0))
    o += _da_insts("dr", g, out + inner + ends)
    o += _moss("moss", g, [(-L / 2 + 0.02, L / 2 - 0.02, -0.050, 0.045, 0.118)], 9, 51, drape=[(-L / 2 + 0.03, L / 2 - 0.03, -0.062, 0.100)])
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
    o += _moss("moss", g, [(0.02, 0.11, 0.02, 0.11, 0.118)], 9, 131)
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
    o.append(f'bun = box({size}, {size}, 0.02, z0=0) | bevel(vertical, 0.05, segs=3) | smooth(angle=85) | {mat("bun", (0.69, 0.54, 0.35), 1.0)} | group("{g}")')
    mp = [((h(i, 1) - 0.5) * size * 0.85, (h(i, 2) - 0.5) * size * 0.85, 0.018) for i in range(18)]
    ms = [(0.06 + 0.05 * h(i, 3), 0.05 + 0.04 * h(i, 4), 0.010 + 0.006 * h(i, 5)) for i in range(18)]
    o.append(f'_mo = revolve([(0,0),(1.0,0.2),(0.8,0.7),(0,1.0)], segs=24) | smooth(angle=85) | {mat("bun2", (0.700, 0.570, 0.390), 1.0)}')
    o.append(f'mo = inst(_mo, at={lst(mp)}, scale={lst(ms)}, group="{g}")')
    sp = [((h(i, 31) - 0.5) * size * 0.9, (h(i, 32) - 0.5) * size * 0.9, 0.019) for i in range(48)]
    ss = [(0.006 + 0.016 * h(i, 33), 0.005 + 0.010 * h(i, 35), 0.004 + 0.007 * h(i, 34)) for i in range(48)]
    o.append(f'_sj = revolve([(0,0),(0.9,0.2),(1.0,0.6),(0.5,0.95),(0,1.0)], segs=16) | smooth(angle=60) | {mat("soi", (0.740, 0.600, 0.410), 0.9)}')
    o.append(f'soi = inst(_sj, at={lst(sp)}, scale={lst(ss)}, group="{g}")')
    hs = size / 2
    wet = f"{mat('bunuot', (0.420, 0.270, 0.176), 1.0)}"
    o.append(f'uot1 = box({size}, 0.045, 0.006, z0=0.019, at=(0, {-hs + 0.0225}, 0)) | {wet} | group("{g}")')
    o.append(f'uot2 = box({size}, 0.045, 0.006, z0=0.019, at=(0, {hs - 0.0225}, 0)) | {wet} | group("{g}")')
    o.append(f'uot3 = box(0.045, {size - 0.09}, 0.006, z0=0.019, at=({-hs + 0.0225}, 0, 0)) | {wet} | group("{g}")')
    o.append(f'uot4 = box(0.045, {size - 0.09}, 0.006, z0=0.019, at=({hs - 0.0225}, 0, 0)) | {wet} | group("{g}")')
    o.append(f'nuoc = box({size}, {size}, 0.004, z0=0.070) | {mat("nuoc", (0.612, 0.784, 0.816), 0.05, 0.50)} | group("{g}")')
    return "\n".join(o)


def kit_reu_tham():
    """Moss carpet patch 0.2 x 0.14 (standalone)."""
    g = "kit_reu_tham"
    o = ["# kit_reu_tham: mang reu tham xu 0.2 x 0.14."]
    o.append(f'base = box(0.20, 0.14, 0.03, z0=0) | bevel(all, 0.014, segs=3) | smooth(angle=85) | {mat("noc", (0.659, 0.416, 0.235), 0.95)} | group("{g}")')
    o += _moss("moss", g, [(-0.09, 0.09, -0.06, 0.06, 0.030)], 13, 7, drape=[(-0.08, 0.08, -0.068, 0.012)])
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


def kit_bong_lua_chin(grain=(0.93, 0.76, 0.30), gs=1.0, n=12, L=1.0, hook=False, emis=0.0):
    """Rice ear: one arched drooping stalk with n small oval grains packed on both sides (pivot at the stalk base). grain = grain colour,
    gs = grain scale (1.0 ~ 0.0065 long)."""
    g = "kit_bong_lua_chin"
    o = ["# kit_bong_lua_chin: bong lua, cuong cong vong cung tru xuong, hat bau duc xep sat hai ben."]
    p0, p1, p2, p3 = (0, 0, 0), (0, 0.006 * L, 0.090 * L), (0, 0.050 * L, 0.150 * L), (0, 0.105 * L, 0.105 * L)
    if hook:   # fish-hook: rises above the clump top, bends over and hangs down to mid leaf height
        p0, p1, p2, p3 = (0, 0, 0), (0, 0.004 * L, 0.100 * L), (0, 0.110 * L, 0.130 * L), (0, 0.120 * L, -0.080 * L)
    o.append(f'cuong = sweep([(0.0035,0),(0,0.0025),(-0.0035,0),(0,-0.0025)], bezier([{p0},{p1},{p2},{p3}], segs=4), scale_end=0.8) | smooth(angle=85) | {mat("cuong", (0.78, 0.74, 0.34), 0.8)} | group("{g}")')
    pos, rot, sc = [], [], []
    for i in range(n):
        tt = (0.52 if hook else 0.38) + (0.46 if hook else 0.60) * (i // 2) / max(1, n // 2 - 1)
        pt = bez(p0, p1, p2, p3, tt); nt = bez(p0, p1, p2, p3, min(1.0, tt + 0.02))
        ang = math.degrees(math.atan2(nt[1] - pt[1], nt[2] - pt[2]))
        side = 1 if i % 2 == 0 else -1
        pos.append((side * 0.0042 * gs, pt[1], pt[2])); rot.append((-ang, 0, 0)); sc.append((1.0, 1.0, 1.0))
    o.append(f'_hat = revolve([(0,0),(1.0,0.5),(0,1.0)], segs=4) | scale({0.0028 * gs:.4f}, {0.0028 * gs:.4f}, {0.0065 * gs:.4f}) | smooth(angle=85) | {mat("chin", grain, 0.7, emis=emis)}')
    o.append(f'hat = inst(_hat, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="{g}")')
    return "\n".join(o)


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


CHIN = (0.886, 0.698, 0.227)


def kit_coc_tre(height=0.30):
    """Bamboo stake: thick round-top post with two swollen nodes and a straw twine band (standalone)."""
    g = "kit_coc_tre"
    TRE_ = (0.839, 0.702, 0.416); DOT_ = (0.700, 0.540, 0.280); ROM_ = (0.910, 0.761, 0.416)
    o = ["# kit_coc_tre: coc tre dau bo tron, 2 dot phong va day buoc."]
    o.append(f'coc = cyl(0.015, {height}, segs=10, z0=0) | smooth(angle=85) | {mat("tre", TRE_, 0.7)} | group("{g}")')
    for i, zz in enumerate((0.07 * height / 0.30, 0.17 * height / 0.30)):
        o.append(f'dot{i} = cyl(0.019, 0.018, segs=10, z0={zz:.3f}) | smooth(angle=85) | {mat("tre_dot", DOT_, 0.7)} | group("{g}")')
    for q_, fz in enumerate((0.70, 0.77, 0.84)):
        o.append(f'day{q_} = cyl(0.020, 0.009, segs=10, z0={height * fz - 0.010:.3f}) | smooth(angle=85) | {mat("day", ROM_, 0.9)} | group("{g}")')
    return "\n".join(o)


# ======================================================================= lv2/lv3 props (bamboo, straw)
TRE_C = (0.839, 0.702, 0.416); TRE_D = (0.700, 0.540, 0.280)
ROM_C = (0.910, 0.761, 0.416); ROM_D = (0.780, 0.620, 0.320)


def _straw_strands(name, g, pts, rots, scs, col=ROM_C, length=0.05, droop=True):
    """Instanced straw strands (soft pointed blades), drooping outward and down when droop else upright."""
    path = (f"bezier([(0,0,0),(0,0.008,0.002),(0,0.016,-0.012),(0,0.020,-{length:.3f})], segs=3)" if droop
            else f"bezier([(0,0,0),(0,0.002,{length * 0.4:.3f}),(0,0.006,{length * 0.8:.3f}),(0,0.012,{length:.3f})], segs=3)")
    return [f'_{name} = sweep([(0.0075,0),(0,0.0045),(-0.0075,0)], {path}, scale_end=0.15) | smooth(angle=85) | {mat("rom", col, 0.9)}',
            f'{name} = inst(_{name}, at={lst(pts)}, rot={lst(rots)}, scale={lst(scs)}, group="{g}")']


def kit_cau_van():
    """Flat bamboo plank bridge ~0.16 wide x 0.20 long (6 poles side by side along x, 2 cross battens, twine rings), pivot at the centre, z 0 = base."""
    g = "kit_cau_van"
    o = ["# kit_cau_van: cau van tre phang, 6 cay tre, 2 thanh ngang, day buoc."]
    for i in range(6):
        x = (i - 2.5) * 0.027
        o.append(f'cay{i} = cyl(0.0125, 0.20, segs=8, axis=y, z0=0, at=({x:.3f}, 0, 0.0125)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    for j, y in enumerate((-0.065, 0.065)):
        o.append(f'ngang{j} = cyl(0.008, 0.172, segs=8, axis=x, z0=0, at=(0, {y}, 0.030)) | smooth(angle=85) | {mat("tre_d", TRE_D, 0.7)} | group("{g}")')
        for i in range(6):
            o.append(f'buoc{j}{i} = cyl(0.0140, 0.008, segs=8, axis=y, z0=0, at=({(i - 2.5) * 0.027:.3f}, {y}, 0.0125)) | smooth(angle=85) | {mat("day", ROM_C, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_gau_tre():
    """Bamboo scoop: leaning pole + woven basket cone; pivot at the pole foot (z 0)."""
    g = "kit_gau_tre"
    o = ["# kit_gau_tre: gau tre dan: can tre nghieng va ro hinh non."]
    o.append(f'can = cyl(0.009, 0.26, segs=8, z0=0) | smooth(angle=85) | rot(0, 14, 0) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    o.append(f'ro = cone(0.052, 0.032, 0.058, segs=12, z0=0) | bevel(top_rim, 0.008, segs=2) | smooth(angle=60) | rot(0, 14, 0) | move(0.040, 0, 0.030) | {mat("dan", (0.86, 0.66, 0.32), 0.9)} | group("{g}")')
    o.append(f'mieng = cyl(0.054, 0.010, segs=12, z0=0) | smooth(angle=60) | rot(0, 14, 0) | move(0.052, 0, 0.082) | {mat("viengau", TRE_D, 0.8)} | group("{g}")')
    return "\n".join(o)


def kit_u_rom():
    """Conical straw heap (tiered, drooping strands), tied top tuft; pivot at the centre of the base; height ~0.20."""
    g = "kit_u_rom"
    o = ["# kit_u_rom: u rom hinh non nhieu tang, tua rom ru, bup buoc tren dinh."]
    radii = [(0.085, 0.074), (0.074, 0.062), (0.062, 0.049), (0.049, 0.035), (0.035, 0.020)]
    z = 0.0
    for t, (r0, r1) in enumerate(radii):
        o.append(f'tang{t} = cone({r0}, {r1}, 0.032, segs=14, z0={z:.3f}) | bevel(top_rim, 0.005, segs=2) | smooth(angle=70) | {mat("romtang", ROM_D if t % 2 else ROM_C, 0.95)} | group("{g}")')
        pts, rots, scs = [], [], []
        n = 22 - 3 * t
        for i in range(n):
            a = 360 * (i + 0.5 * h(t * 40 + i, 1)) / n
            pts.append((r1 * math.cos(math.radians(a)), r1 * math.sin(math.radians(a)), z + 0.030))
            rots.append((0, 0, a - 90)); scs.append((0.9 + 0.4 * h(t * 40 + i, 2),) * 3)
        o += _straw_strands(f"str{t}", g, pts, rots, scs, ROM_C if t % 2 == 0 else ROM_D, 0.045)
        z += 0.032
    pts, rots, scs = [], [], []
    for i in range(12):
        a = 360 * i / 12
        pts.append((0.004 * math.cos(math.radians(a)), 0.004 * math.sin(math.radians(a)), z))
        rots.append((-(8 + 10 * h(i, 3)), 0, a + 90)); scs.append((1.5,) * 3)
    o += _straw_strands("tuft", g, pts, rots, scs, ROM_C, 0.05, droop=False)
    o.append(f'buoc = cyl(0.024, 0.010, segs=12, z0={z + 0.010:.3f}) | smooth(angle=70) | {mat("day", TRE_D, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_leu_ra():
    """Open thatch-roofed watch hut (leu ra): 4 bamboo posts, slatted bamboo platform, sloped thatch roof with drooping straw fringe.
    Footprint ~0.22 x 0.18, height ~0.20; pivot at the centre of the floor, z 0 = ground."""
    g = "kit_leu_ra"
    o = ["# kit_leu_ra: leu ra mai ra: 4 coc tre, san tre, mai doc, tua rom."]
    for i, (px, py) in enumerate(((-0.095, -0.075), (0.095, -0.075), (-0.095, 0.075), (0.095, 0.075))):
        hgt = 0.20 if px < 0 else 0.15
        o.append(f'coc{i} = cyl(0.011, {hgt}, segs=8, z0=0, at=({px}, {py}, 0)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
        o.append(f'nut{i} = cyl(0.014, 0.008, segs=8, z0={hgt - 0.030:.3f}, at=({px}, {py}, 0)) | smooth(angle=85) | {mat("day", ROM_C, 0.9)} | group("{g}")')
    for j, y in enumerate((-0.075, 0.075)):
        o.append(f'xa{j} = cyl(0.008, 0.21, segs=8, axis=x, z0=0, at=(0, {y}, 0.170)) | smooth(angle=85) | rot(0, 18, 0) | move(0, 0, -0.01) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    pts, scs = [], []
    for i in range(7):
        pts.append((-0.075 + 0.025 * i, 0, 0.060)); scs.append(1)
    o.append(f'_phen = cyl(0.007, 0.15, segs=8, axis=y, z0=0) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)}')
    o.append(f'phen = inst(_phen, at={lst([(p[0], p[1], p[2] + 0.0) for p in pts])}, group="{g}")')
    o.append(f'mai = box(0.27, 0.215, 0.018, z0=0) | bevel(all, 0.007, segs=2) | smooth(angle=70) | rot(0, 18, 0) | move(0, 0, 0.19) | {mat("mairom", ROM_C, 0.95)} | group("{g}")')
    sp, sr, ss = [], [], []
    for i in range(26):
        x = -0.125 + 0.25 * (i + 0.5 * h(i, 5)) / 26
        zz = 0.19 + math.sin(math.radians(18)) * (x) * -1 * 0 - 0.011 + (-x) * math.tan(math.radians(18)) * 0 - 0.0
        zz = 0.178 - math.tan(math.radians(18)) * x * 0.95
        for side, yy, az in ((0, -0.107, 180), (1, 0.107, 0)):
            sp.append((x, yy, zz)); sr.append((0, 0, az)); ss.append((1.0 + 0.5 * h(i + side * 50, 6),) * 3)
    o += _straw_strands("fring", g, sp, sr, ss, ROM_C, 0.05)
    return "\n".join(o)


def kit_bu_nhin():
    """Scarecrow: bamboo pole, straw-bound body, cross arm with straw hands, round head, conical hat; pivot at the pole foot, height ~0.40."""
    g = "kit_bu_nhin"
    o = ["# kit_bu_nhin: bu nhin non la, than rom buoc day, tay ngang, mu non."]
    o.append(f'coc = cyl(0.010, 0.34, segs=8, z0=0) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    o.append(f'tay = cyl(0.008, 0.22, segs=8, axis=x, z0=0, at=(0, 0, 0.215)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    o.append(f'than = cyl(0.030, 0.100, segs=10, z0=0.150) | bevel(all, 0.008, segs=2) | smooth(angle=70) | {mat("romtang", ROM_C, 0.95)} | group("{g}")')
    for j, zz in enumerate((0.165, 0.215)):
        o.append(f'buoc{j} = cyl(0.033, 0.010, segs=10, z0={zz}) | smooth(angle=70) | {mat("day", TRE_D, 0.9)} | group("{g}")')
    o.append(f'dau = revolve([(0,0),(0.8,0.1),(1.0,0.5),(0.7,0.92),(0,1.0)], segs=8) | scale(0.026, 0.026, 0.050) | smooth(angle=70) | move(0, 0, 0.255) | {mat("da", (0.91, 0.76, 0.52), 0.9)} | group("{g}")')
    o.append(f'non = cone(0.052, 0.006, 0.030, segs=12, z0=0.288) | bevel(top_rim, 0.004, segs=2) | smooth(angle=60) | {mat("non", (0.91, 0.80, 0.50), 0.95)} | group("{g}")')
    pts, rots, scs = [], [], []
    for sx_ in (-1, 1):
        for i in range(8):
            a = 360 * i / 8
            pts.append((sx_ * 0.112, 0.0, 0.215)); rots.append((-(20 + 10 * h(i, 7)), 0, a + 90)); scs.append((1.0,) * 3)
    o += _straw_strands("hand", g, pts, rots, scs, ROM_C, 0.04, droop=False)
    return "\n".join(o)


# ======================================================================= props v2 (orchestrator #33 feedback)
def kit_cau_van():
    """Bamboo raft bridge: 6 round poles d=0.020 side by side (spacing 0.022), 2 lashing battens with twine; poles run along y (length 0.20)."""
    g = "kit_cau_van"
    o = ["# kit_cau_van: be tre 6 cay tron d=0,02 xep song song, buoc 2 day ngang."]
    for i in range(6):
        x = (i - 2.5) * 0.022
        o.append(f'cay{i} = cyl(0.010, 0.20, segs=8, axis=y, z0=0, at=({x:.3f}, 0, 0.010)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    for j, y in enumerate((-0.06, 0.06)):
        o.append(f'ngang{j} = cyl(0.0065, 0.136, segs=8, axis=x, z0=0, at=(0, {y}, 0.0245)) | smooth(angle=85) | {mat("tre_d", TRE_D, 0.7)} | group("{g}")')
        for i in range(6):
            o.append(f'buoc{j}{i} = cyl(0.0115, 0.008, segs=8, axis=y, z0=0, at=({(i - 2.5) * 0.022:.3f}, {y}, 0.010)) | smooth(angle=85) | {mat("day", ROM_C, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_gau_tre():
    """Bamboo scoop: funnel-shaped woven basket (mouth d~0.08, woven ring bands) on a ~0.25 bamboo handle, pivot at the handle foot; leans toward +y."""
    g = "kit_gau_tre"
    o = ["# kit_gau_tre: ro dan hinh phễu mieng tron d~0,08, van dan, can tre dai 0,25."]
    lean = "rot(-12, 0, 0)"
    o.append(f'can = cyl(0.0085, 0.26, segs=8, z0=0) | smooth(angle=85) | {lean} | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    # funnel basket on the lower handle, mouth facing up-forward
    o.append(f'ro = cone(0.010, 0.040, 0.078, segs=14, z0=0) | smooth(angle=60) | rot(-48, 0, 0) | move(0, -0.040, 0.045) | {mat("dan", (0.86, 0.68, 0.36), 0.9)} | group("{g}")')
    for k in range(5):
        t = (k + 0.7) / 5.4
        r = 0.010 + 0.030 * t + 0.0015
        o.append(f'van{k} = cyl({r:.4f}, 0.0045, segs=14, z0={0.078 * t:.4f}) | smooth(angle=60) | rot(-48, 0, 0) | move(0, -0.040, 0.045) | {mat("vandan", TRE_D, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_u_rom():
    """Conical straw heap ~0.25 tall around a pole: 7 tiers (#D9A84A / darker), drooping straw fringe, bound tuft on top; pivot at the base centre."""
    g = "kit_u_rom"
    HEAP = (0.851, 0.659, 0.290); HEAP_D = (0.740, 0.560, 0.240)
    o = ["# kit_u_rom: dong rom hinh non cao 0,25 quanh coc, 7 tang co tua rom."]
    o.append(f'coc = cyl(0.013, 0.30, segs=8, z0=0) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    radii = [(0.095, 0.085), (0.085, 0.073), (0.073, 0.061), (0.061, 0.049), (0.049, 0.037), (0.037, 0.026), (0.026, 0.016)]
    z = 0.0
    for t, (r0, r1) in enumerate(radii):
        o.append(f'tang{t} = cone({r0}, {r1}, 0.034, segs=14, z0={z:.3f}) | smooth(angle=70) | {mat("romtang", HEAP_D if t % 2 else HEAP, 0.95)} | group("{g}")')
        pts, rots, scs = [], [], []
        n = 30 - 3 * t
        for i in range(n):
            a = 360 * (i + 0.5 * h(t * 60 + i, 1)) / n
            rr_ = r1 + 0.004
            pts.append((rr_ * math.cos(math.radians(a)), rr_ * math.sin(math.radians(a)), z + 0.032))
            rots.append((0, 0, a - 90)); scs.append((0.9 + 0.5 * h(t * 60 + i, 2),) * 3)
        o += _straw_strands(f"str{t}", g, pts, rots, scs, HEAP if t % 2 == 0 else HEAP_D, 0.05)
        z += 0.034
    pts, rots, scs = [], [], []
    for i in range(14):
        a = 360 * i / 14
        pts.append((0.004 * math.cos(math.radians(a)), 0.004 * math.sin(math.radians(a)), z))
        rots.append((-(10 + 14 * h(i, 3)), 0, a + 90)); scs.append((1.6,) * 3)
    o += _straw_strands("tuft", g, pts, rots, scs, HEAP, 0.05, droop=False)
    o.append(f'buoc = cyl(0.020, 0.009, segs=12, z0={z + 0.012:.3f}) | smooth(angle=70) | {mat("day", TRE_D, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_leu_ra():
    """Open watch hut: 4 bamboo posts, slatted bamboo bed (chong) under a double-sided thatch roof of 7 staggered fringed layers per side.
    Footprint ~0.26 x 0.20, height ~0.22; pivot at the floor centre (z 0 = ground)."""
    g = "kit_leu_ra"
    o = ["# kit_leu_ra: leu ra 4 cot tre, chong tre, mai ra 2 doc nhieu lop so le co tua."]
    H_ = 0.20
    for i, (px, py) in enumerate(((-0.105, -0.080), (0.105, -0.080), (-0.105, 0.080), (0.105, 0.080))):
        o.append(f'coc{i} = cyl(0.0105, {H_}, segs=8, z0=0, at=({px}, {py}, 0)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
        o.append(f'nut{i} = cyl(0.0135, 0.008, segs=8, z0={H_ - 0.034:.3f}, at=({px}, {py}, 0)) | smooth(angle=85) | {mat("day", ROM_C, 0.9)} | group("{g}")')
    # ridge + eave beams
    o.append(f'xa = cyl(0.008, 0.26, segs=8, axis=x, z0=0, at=(0, 0, {H_ + 0.040})) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    for j, y in enumerate((-0.090, 0.090)):
        o.append(f'ham{j} = cyl(0.0075, 0.26, segs=8, axis=x, z0=0, at=(0, {y}, {H_ - 0.015})) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    # bamboo bed (cho): slats + 4 legs
    for i in range(8):
        o.append(f'sap{i} = cyl(0.0065, 0.15, segs=6, axis=y, z0=0, at=({-0.082 + 0.0235 * i:.4f}, 0, 0.052)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    for i, (lx, ly) in enumerate(((-0.082, -0.070), (0.082, -0.070), (-0.082, 0.070), (0.082, 0.070))):
        o.append(f'chan{i} = cyl(0.007, 0.050, segs=6, z0=0, at=({lx}, {ly}, 0)) | smooth(angle=85) | {mat("tre_d", TRE_D, 0.7)} | group("{g}")')
    # roof: 7 staggered thatch layers per side, slope ~28 degrees, fringe on every layer's lower edge
    ang = 28.0
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    rz = H_ + 0.048
    for side, sg in (("a", -1), ("b", 1)):
        for k in range(7):
            s_ = 0.012 + k * 0.0165       # distance along the slope from the ridge
            yy = sg * s_ * ca
            zz = rz - s_ * sa
            o.append(f'mai{side}{k} = box(0.285, 0.050, 0.008, z0=0) | bevel(all, 0.003, segs=2) | smooth(angle=70) | rot({-sg * -ang if False else (ang if sg < 0 else -ang)}, 0, 0) | move(0, {yy:.4f}, {zz:.4f}) | {mat("mairom", ROM_C if (k % 2 == 0) else ROM_D, 0.95)} | group("{g}")')
            pts, rots, scs = [], [], []
            for i in range(22):
                x = -0.138 + 0.276 * (i + 0.5 * h(k * 30 + i + (0 if sg < 0 else 400), 5)) / 22
                s2 = s_ + 0.022
                pts.append((x, sg * s2 * ca, rz - s2 * sa - 0.003))
                rots.append((0, 0, 180 if sg < 0 else 0)); scs.append((0.8 + 0.5 * h(k * 30 + i, 6),) * 3)
            o += _straw_strands(f"f{side}{k}", g, pts, rots, scs, ROM_C if (k % 2 == 0) else ROM_D, 0.035)
    return "\n".join(o)


def kit_bu_nhin():
    """Scarecrow: bamboo pole, straw-bound body (bound with 2 ties), bamboo arm rod with straw bunches at both ends, round head, true conical
    straw hat (d~0.075); pivot at the pole foot, height ~0.40."""
    g = "kit_bu_nhin"
    o = ["# kit_bu_nhin: bu nhin than rom buoc, tay que tre co bo rom, mu non that."]
    o.append(f'coc = cyl(0.010, 0.34, segs=8, z0=0) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    o.append(f'tay = cyl(0.007, 0.26, segs=8, axis=x, z0=0, at=(0, 0, 0.215)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    o.append(f'than = revolve([(0,0.150),(0.026,0.150),(0.034,0.185),(0.030,0.215),(0.022,0.248),(0,0.248)], segs=10) | smooth(angle=70) | {mat("romtang", ROM_C, 0.95)} | group("{g}")')
    for j, zz in enumerate((0.168, 0.226)):
        o.append(f'buoc{j} = cyl(0.036, 0.008, segs=10, z0={zz}) | smooth(angle=70) | {mat("day", TRE_D, 0.9)} | group("{g}")')
    o.append(f'dau = revolve([(0,0),(0.8,0.1),(1.0,0.5),(0.7,0.92),(0,1.0)], segs=8) | scale(0.024, 0.024, 0.044) | smooth(angle=70) | move(0, 0, 0.252) | {mat("da", (0.91, 0.76, 0.52), 0.9)} | group("{g}")')
    o.append(f'non = cone(0.040, 0.004, 0.030, segs=14, z0=0.282) | smooth(angle=60) | {mat("non", (0.91, 0.80, 0.50), 0.95)} | group("{g}")')
    o.append(f'nonvien = cyl(0.040, 0.004, segs=14, z0=0.280) | smooth(angle=60) | {mat("non", (0.88, 0.76, 0.46), 0.95)} | group("{g}")')
    pts, rots, scs = [], [], []
    for sx_ in (-1, 1):
        for i in range(9):
            a = 360 * i / 9
            pts.append((sx_ * 0.128, 0.0, 0.215)); rots.append((-(18 + 14 * h(i, 7)), 0, a + 90)); scs.append((1.3,) * 3)
    o += _straw_strands("hand", g, pts, rots, scs, ROM_C, 0.045, droop=False)
    return "\n".join(o)


# ======================================================================= props v3 (orchestrator #34 feedback)
THATCH = (0.851, 0.690, 0.376); THATCH_D = (0.690, 0.533, 0.251)     # #D9B060 / #B08840
HEAP_L = (0.878, 0.722, 0.376); HEAP_Dk = (0.784, 0.596, 0.282)       # #E0B860 / #C89848


def kit_gau_tre():
    """Bamboo scoop (gau song): long leaning bamboo handle; at the lower end an oval deep woven bowl hung by cords, mouth opening up-forward,
    two-tone weave bands (#D6B36A / #B8924A), bamboo rim ring, 2 cords from rim to handle. Pivot at handle foot; handle ~0.26."""
    g = "kit_gau_tre"
    o = ["# kit_gau_tre: can tre dai dung nghieng, ro huc hinh bau miệng chech len, van dan 2 tong, vanh tre, day treo."]
    o.append(f'can = cyl(0.0085, 0.26, segs=8, z0=0) | smooth(angle=85) | rot(-12, 0, 0) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    bowl = [(0, 0), (0.020, 0.004), (0.034, 0.016), (0.041, 0.034), (0.043, 0.052), (0.040, 0.052), (0.037, 0.034), (0.030, 0.019), (0.017, 0.009), (0, 0.007)]
    # bands: split the bowl into 4 latitude slabs with alternating tones
    bands = [(0.0, 0.013, TRE_C), (0.013, 0.026, (0.722, 0.573, 0.290)), (0.026, 0.039, TRE_C), (0.039, 0.053, (0.722, 0.573, 0.290))]
    place = "rot(-55, 0, 0) | move(0, -0.030, 0.040)"
    for k_, (z0, z1, col) in enumerate(bands):
        o.append(f'rob{k_} = revolve({[tuple(p) for p in bowl]}, segs=16) | intersect(cyl(0.06, {z1 - z0:.4f}, segs=16, z0={z0:.4f})) | smooth(angle=60) | {place} | {mat("dan%d" % (k_ % 2), col, 0.9)} | group("{g}")')
    o.append(f'vanh = cyl(0.0455, 0.006, segs=16, z0=0.050) | smooth(angle=60) | {place} | {mat("viengau", TRE_D, 0.8)} | group("{g}")')
    # cords from the rim up to the handle
    for j_, (rx, ry) in enumerate(((0.040, 0.0), (-0.040, 0.0))):
        o.append(f'day{j_} = tube([(0, -0.012, 0.075), (0, -0.004, 0.100), (0, 0.004, 0.130)], r=0.0016) | {mat("day", ROM_C, 0.9)} | group("{g}")' if j_ == 0 else
                 f'day{j_} = tube([(0.0, -0.040, 0.020), (0.0, -0.020, 0.080), (0.0, -0.002, 0.125)], r=0.0016) | {mat("day", ROM_C, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_u_rom():
    """Conical straw heap ~0.25 around a pole: 7 tiers (#E0B860 / #C89848), two dense drooping fringe layers per tier, tied tuft on top."""
    g = "kit_u_rom"
    o = ["# kit_u_rom: dong rom non cao 0,25 quanh coc, 7 tang, tua rom day 2 lop, bup tren dinh buoc day."]
    o.append(f'coc = cyl(0.013, 0.30, segs=8, z0=0) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    radii = [(0.095, 0.085), (0.085, 0.073), (0.073, 0.061), (0.061, 0.049), (0.049, 0.037), (0.037, 0.026), (0.026, 0.016)]
    z = 0.0
    for t, (r0, r1) in enumerate(radii):
        o.append(f'tang{t} = cone({r0}, {r1}, 0.034, segs=14, z0={z:.3f}) | smooth(angle=70) | {mat("romtang", HEAP_Dk if t % 2 else HEAP_L, 0.95)} | group("{g}")')
        for layer in range(2):
            pts, rots, scs = [], [], []
            n = 34 - 3 * t
            for i in range(n):
                a = 360 * (i + 0.5 * h(t * 80 + layer * 40 + i, 1)) / n
                rr_ = r1 + 0.004 + layer * 0.004
                pts.append((rr_ * math.cos(math.radians(a)), rr_ * math.sin(math.radians(a)), z + 0.032 - layer * 0.010))
                rots.append((0, 0, a - 90)); scs.append((0.9 + 0.6 * h(t * 80 + layer * 40 + i, 2),) * 3)
            o += _straw_strands(f"str{t}{layer}", g, pts, rots, scs, HEAP_L if (t + layer) % 2 == 0 else HEAP_Dk, 0.055)
        z += 0.034
    pts, rots, scs = [], [], []
    for i in range(16):
        a = 360 * i / 16
        pts.append((0.004 * math.cos(math.radians(a)), 0.004 * math.sin(math.radians(a)), z))
        rots.append((-(10 + 16 * h(i, 3)), 0, a + 90)); scs.append((1.7,) * 3)
    o += _straw_strands("tuft", g, pts, rots, scs, HEAP_L, 0.055, droop=False)
    o.append(f'buoc = cyl(0.021, 0.010, segs=12, z0={z + 0.014:.3f}) | smooth(angle=70) | {mat("day", TRE_D, 0.9)} | group("{g}")')
    o.append(f'buoc2 = cyl(0.0205, 0.008, segs=12, z0={z + 0.030:.3f}) | smooth(angle=70) | {mat("day", TRE_D, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_leu_ra():
    """Watch hut: 4 bamboo posts, slatted bed, ridge bamboo pole, double-sided roof of 7 stacked thatch layers per side (each ~0.012 thick,
    upper layer overlapping the lower, ragged fringe on every lower edge, alternating #D9B060 / #B08840) with 3 bamboo battens lashed on."""
    g = "kit_leu_ra"
    o = ["# kit_leu_ra: leu ra 4 cot, chong, cay tre noc, mai 7 hang ra chong bac co tua, 3 thanh tre ngang buoc day."]
    H_ = 0.20
    for i, (px, py) in enumerate(((-0.105, -0.080), (0.105, -0.080), (-0.105, 0.080), (0.105, 0.080))):
        o.append(f'coc{i} = cyl(0.0105, {H_}, segs=8, z0=0, at=({px}, {py}, 0)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
        o.append(f'nut{i} = cyl(0.0135, 0.008, segs=8, z0={H_ - 0.034:.3f}, at=({px}, {py}, 0)) | smooth(angle=85) | {mat("day", ROM_C, 0.9)} | group("{g}")')
    for j, y in enumerate((-0.090, 0.090)):
        o.append(f'ham{j} = cyl(0.0075, 0.26, segs=8, axis=x, z0=0, at=(0, {y}, {H_ - 0.015})) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    for i in range(8):
        o.append(f'sap{i} = cyl(0.0065, 0.15, segs=6, axis=y, z0=0, at=({-0.082 + 0.0235 * i:.4f}, 0, 0.052)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    for i, (lx, ly) in enumerate(((-0.082, -0.070), (0.082, -0.070), (-0.082, 0.070), (0.082, 0.070))):
        o.append(f'chan{i} = cyl(0.007, 0.050, segs=6, z0=0, at=({lx}, {ly}, 0)) | smooth(angle=85) | {mat("tre_d", TRE_D, 0.7)} | group("{g}")')
    ang = 28.0
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    rz = H_ + 0.048
    for side, sg in (("a", -1), ("b", 1)):
        for k in range(7):
            s_ = 0.014 + k * 0.0185
            yy = sg * s_ * ca; zz = rz - s_ * sa
            col = THATCH if k % 2 == 0 else THATCH_D
            o.append(f'mai{side}{k} = box(0.292, 0.058, 0.012, z0=0) | bevel(all, 0.0035, segs=2) | smooth(angle=70) | rot({ang if sg < 0 else -ang}, 0, 0) | move(0, {yy:.4f}, {zz:.4f}) | {mat("mairom", col, 0.95)} | group("{g}")')
            pts, rots, scs = [], [], []
            for i in range(26):
                x = -0.141 + 0.282 * (i + 0.5 * h(k * 31 + i + (0 if sg < 0 else 500), 5)) / 26
                s2 = s_ + 0.026
                pts.append((x, sg * s2 * ca, rz - s2 * sa - 0.004))
                rots.append((0, 0, 180 if sg < 0 else 0)); scs.append((0.7 + 0.7 * h(k * 31 + i, 6),) * 3)
            o += _straw_strands(f"f{side}{k}", g, pts, rots, scs, col, 0.034)
    o.append(f'noc = cyl(0.0105, 0.30, segs=8, axis=x, z0=0, at=(0, 0, {rz + 0.008})) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    for side, sg in (("a", -1), ("b", 1)):
        for q, s_ in enumerate((0.030, 0.070, 0.108)):
            o.append(f'ngang{side}{q} = cyl(0.0065, 0.29, segs=8, axis=x, z0=0, at=(0, {sg * (s_ * ca + 0.0): .4f}, {rz - s_ * sa + 0.010:.4f})) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
            for xk in (-0.12, 0.0, 0.12):
                o.append(f'nutb{side}{q}{int(xk * 100) + 12} = cyl(0.0092, 0.007, segs=8, axis=x, z0=0, at=({xk}, {sg * (s_ * ca): .4f}, {rz - s_ * sa + 0.010:.4f})) | smooth(angle=85) | {mat("day", TRE_D, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_bu_nhin():
    """Scarecrow ~0.22 tall: bamboo pole, bamboo arm rod with splayed straw bunches at both ends, barrel straw body tied at chest and waist
    with a flared fringe below, round straw-ball head, true conical hat (d~0.07, h~0.03, #E8D8A8, thin rib rings). Pivot at the pole foot."""
    g = "kit_bu_nhin"
    STR = (0.851, 0.690, 0.376)
    o = ["# kit_bu_nhin: bu nhin cao 0,22: coc tre, tay que tre co bo rom, than thung buoc co/eo, dau rom tron, non la hinh non co gan."]
    o.append(f'coc = cyl(0.007, 0.22, segs=8, z0=0) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    o.append(f'tay = cyl(0.0055, 0.17, segs=8, axis=x, z0=0, at=(0, 0, 0.145)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    o.append(f'than = revolve([(0,0.070),(0.016,0.070),(0.022,0.092),(0.023,0.118),(0.019,0.145),(0,0.145)], segs=10) | smooth(angle=70) | {mat("romtang", STR, 0.95)} | group("{g}")')
    for j, zz in enumerate((0.080, 0.130)):
        o.append(f'buoc{j} = cyl(0.0225, 0.006, segs=10, z0={zz}) | smooth(angle=70) | {mat("day", TRE_D, 0.9)} | group("{g}")')
    pts, rots, scs = [], [], []
    for i in range(24):
        a = 360 * (i + 0.4 * h(i, 11)) / 24
        pts.append((0.018 * math.cos(math.radians(a)), 0.018 * math.sin(math.radians(a)), 0.074))
        rots.append((0, 0, a - 90)); scs.append((0.8 + 0.5 * h(i, 12),) * 3)
    o += _straw_strands("skirt", g, pts, rots, scs, STR, 0.040)
    o.append(f'dau = revolve([(0,0),(0.9,0.12),(1.0,0.5),(0.8,0.9),(0,1.0)], segs=8) | scale(0.017, 0.017, 0.032) | smooth(angle=70) | move(0, 0, 0.158) | {mat("dau", (0.91, 0.80, 0.55), 0.95)} | group("{g}")')
    o.append(f'non = cone(0.035, 0.004, 0.030, segs=16, z0=0.182) | smooth(angle=60) | {mat("non", (0.910, 0.847, 0.659), 0.95)} | group("{g}")')
    for q, t_ in enumerate((0.25, 0.50, 0.75)):
        rr_ = 0.035 + (0.004 - 0.035) * t_ + 0.0012
        o.append(f'gan{q} = cyl({rr_:.4f}, 0.0016, segs=16, z0={0.182 + 0.030 * t_:.4f}) | smooth(angle=60) | {mat("gan", (0.80, 0.70, 0.46), 0.95)} | group("{g}")')
    pts, rots, scs = [], [], []
    for sx_ in (-1, 1):
        for i in range(10):
            a = 360 * i / 10
            pts.append((sx_ * 0.088, 0.0, 0.145)); rots.append((-(30 + 16 * h(i, 7)), 0, a + 90)); scs.append((1.0,) * 3)
    o += _straw_strands("hand", g, pts, rots, scs, STR, 0.032, droop=False)
    return "\n".join(o)


# ======================================================================= props v4 (orchestrator #35 feedback)
THATCH_A = (0.851, 0.690, 0.376); THATCH_B = (0.812, 0.647, 0.333)     # #D9B060 / #CFA555


def kit_gau_tre():
    """Bamboo scoop-net (gau song / ro huc): leaning handle with a HOLLOW woven basket (thin truncated-cone wall, open mouth facing up and away from the handle),
    diagonal two-tone cells (#D6B36A / #B8924A, 12 sectors x 3 bands), bamboo rim ring, solid base disc, sagging cord from the handle to both sides of the rim."""
    g = "kit_gau_tre"
    o = ["# kit_gau_tre: ro dan rong (thanh mong), mieng mo huong len, o dan cheo 2 tong, vanh tre, day vong tu can."]
    o.append(f'can = cyl(0.0085, 0.26, segs=8, z0=0) | smooth(angle=85) | rot(-12, 0, 0) | move(0, 0.032, 0) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    r0, r1, hh, tw = 0.030, 0.050, 0.048, 0.004
    bands = 3
    place = "rot(62, 0, 0) | move(0, 0.005, 0.030)"
    TONE = [TRE_C, (0.722, 0.573, 0.290)]
    for b in range(bands):
        ra = r0 + (r1 - r0) * b / bands; rb = r0 + (r1 - r0) * (b + 1) / bands
        za = hh * b / bands; zb = hh * (b + 1) / bands
        for sct in range(12):
            a = 30 * sct
            col = TONE[(sct + b) % 2]
            o.append(f'oc{b}_{sct} = revolve([({ra - tw:.4f},{za:.4f}),({ra:.4f},{za:.4f}),({rb:.4f},{zb:.4f}),({rb - tw:.4f},{zb:.4f})], segs=24) | intersect(box(0.09, 0.0245, 0.05, at=(0.045, 0, {za + 0.017:.4f})) | rot(0, 0, {a})) | smooth(angle=70) | {place} | {mat("oc%d" % ((sct + b) % 2), col, 0.9)} | group("{g}")')
    o.append(f'base = cyl({r0:.4f}, 0.005, segs=16, z0=0) | smooth(angle=60) | {place} | {mat("viengau", TRE_D, 0.8)} | group("{g}")')
    o.append(f'vanh = revolve([({r1 - 0.005:.4f},{hh - 0.004:.4f}),({r1 + 0.003:.4f},{hh - 0.004:.4f}),({r1 + 0.003:.4f},{hh + 0.003:.4f}),({r1 - 0.005:.4f},{hh + 0.003:.4f})], segs=24) | smooth(angle=60) | {place} | {mat("viengau", TRE_D, 0.8)} | group("{g}")')
    o.append(f'day = tube([(-0.050, -0.037, 0.0525), (-0.035, 0.008, 0.072), (-0.012, 0.036, 0.095), (0.0, 0.050, 0.100), (0.012, 0.036, 0.095), (0.035, 0.008, 0.072), (0.050, -0.037, 0.0525)], r=0.0016) | {mat("day", ROM_C, 0.9)} | group("{g}")')
    return "\n".join(l.replace(" | mat(", " | rot(0, 0, 180) | mat(") for l in o)   # mouth faces +y (toward the iso camera)


def kit_leu_ra():
    """Watch hut: 4 posts, slatted bed, ridge pole, roof of 7 separate saw-toothed thatch strips per side (#D9B060 / #CFA555 alternating),
    each strip 0.010 thick, upper strips lie on top of lower ones (steps ~0.004 per row), battens lashed on."""
    g = "kit_leu_ra"
    o = ["# kit_leu_ra: leu ra: moi hang ra la 1 dai rieng mep rang cua, hang tren de len hang duoi, tre noc va thanh ngang buoc day."]
    H_ = 0.20
    for i, (px, py) in enumerate(((-0.105, -0.080), (0.105, -0.080), (-0.105, 0.080), (0.105, 0.080))):
        o.append(f'coc{i} = cyl(0.0105, {H_}, segs=8, z0=0, at=({px}, {py}, 0)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
        o.append(f'nut{i} = cyl(0.0135, 0.008, segs=8, z0={H_ - 0.034:.3f}, at=({px}, {py}, 0)) | smooth(angle=85) | {mat("day", ROM_C, 0.9)} | group("{g}")')
    for j, y in enumerate((-0.090, 0.090)):
        o.append(f'ham{j} = cyl(0.0075, 0.26, segs=8, axis=x, z0={(H_ - 0.015) - 0.0075:.4f}, at=(0, {y}, 0)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    for i in range(8):
        o.append(f'sap{i} = cyl(0.0065, 0.15, segs=6, axis=y, z0={(0.052) - 0.0065:.4f}, at=({-0.082 + 0.0235 * i:.4f}, 0, 0)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    for i, (lx, ly) in enumerate(((-0.082, -0.070), (0.082, -0.070), (-0.082, 0.070), (0.082, 0.070))):
        o.append(f'chan{i} = cyl(0.007, 0.050, segs=6, z0=0, at=({lx}, {ly}, 0)) | smooth(angle=85) | {mat("tre_d", TRE_D, 0.7)} | group("{g}")')
    ang = 28.0
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    rz = H_ + 0.048
    NL = 7
    for side, sg in (("a", -1), ("b", 1)):
        for k in range(NL):
            s_ = -0.0153 + k * 0.0185
            off = (NL - 1 - k) * 0.004 + 0.006
            yy = sg * s_ * ca + sg * sa * off
            zz = rz - s_ * sa + ca * off
            # strip polygon (x along ridge, y downhill): straight top edge, saw-toothed lower edge
            L_ = 0.292; Dn = 0.040; tw = 0.0146; nt = int(L_ / tw)
            pts = [(-L_ / 2, 0.0)]
            for i_ in range(nt):
                x0 = -L_ / 2 + i_ * tw
                pts += [(x0 + 0.0, Dn - 0.004 * h(k * 50 + i_, 3)), (x0 + tw * 0.5, Dn + 0.010 + 0.006 * h(k * 50 + i_, 4))]
            pts += [(L_ / 2, Dn), (L_ / 2, 0.0)]
            if sg < 0:      # mirror across the ridge instead of rotating: y -> -y, reverse winding
                pts = [(px_, -py_) for px_, py_ in reversed(pts)]
            poly = "[" + ",".join("(%.4f,%.4f)" % p for p in pts) + "]"
            col = THATCH_A if k % 2 == 0 else THATCH_B
            rotz = ""
            rotx = -ang if sg > 0 else ang
            o.append(f'mai{side}{k} = extrude2d({poly}, 0, 0.010) | {rotz}rot({rotx}, 0, 0) | move(0, {yy:.4f}, {zz:.4f}) | {mat("mairom", col, 0.95)} | group("{g}")')
    o.append(f'noc = cyl(0.0105, 0.30, segs=8, axis=x, z0={(rz + 0.038) - 0.0105:.4f}, at=(0, 0, 0)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    for side, sg in (("a", -1), ("b", 1)):
        for q, s_ in enumerate((0.012, 0.052, 0.090)):
            off = (NL - 1 - (s_ - 0.012) / 0.0185) * 0.004 + 0.016
            yy = sg * (s_ * ca + sa * off); zz = rz - s_ * sa + ca * off
            o.append(f'ngang{side}{q} = cyl(0.0065, 0.29, segs=8, axis=x, z0={(zz) - 0.0065:.4f}, at=(0, {yy:.4f}, 0)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
            for xk in (-0.12, 0.0, 0.12):
                o.append(f'nutb{side}{q}{int(xk * 100) + 12} = cyl(0.0092, 0.007, segs=8, axis=x, z0={(zz) - 0.0092:.4f}, at=({xk}, {yy:.4f}, 0)) | smooth(angle=85) | {mat("day", TRE_D, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_bu_nhin():
    """Scarecrow ~0.245 tall (pole stops at the neck, hat sits over the head): bamboo pole, shoulder-height bamboo arm rod 0.16 with splayed straw bunches at both ends, bright straw barrel body (#E0C070)
    tied at chest and waist with a fringed skirt, round straw head, flat wide straw hat (d~0.10, thin ribs). Pivot at the pole foot."""
    g = "kit_bu_nhin"
    STR = (0.878, 0.753, 0.439)   # #E0C070
    o = ["# kit_bu_nhin: bu nhin cao 0,30: than thung rom sang #E0C070 co tua, tay ngang vai dai 0,16 co tuc rom, non la phang rong 0,10."]
    o.append(f'coc = cyl(0.0085, 0.215, segs=8, z0=0) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    o.append(f'tay = cyl(0.0065, 0.16, segs=8, axis=x, z0={(0.2) - 0.0065:.4f}, at=(0, 0, 0)) | smooth(angle=85) | {mat("tre", TRE_C, 0.7)} | group("{g}")')
    o.append(f'than = revolve([(0,0.085),(0.022,0.085),(0.030,0.115),(0.032,0.155),(0.027,0.195),(0,0.195)], segs=12) | smooth(angle=70) | {mat("romtang", STR, 0.95)} | group("{g}")')
    for j, zz in enumerate((0.105, 0.180)):
        o.append(f'buoc{j} = cyl(0.0325, 0.008, segs=12, z0={zz}) | smooth(angle=70) | {mat("day", TRE_D, 0.9)} | group("{g}")')
    pts, rots, scs = [], [], []
    for i in range(30):
        a = 360 * (i + 0.4 * h(i, 11)) / 30
        pts.append((0.026 * math.cos(math.radians(a)), 0.026 * math.sin(math.radians(a)), 0.092))
        rots.append((0, 0, a - 90)); scs.append((1.0 + 0.6 * h(i, 12),) * 3)
    o += _straw_strands("skirt", g, pts, rots, scs, STR, 0.048)
    o.append(f'dau = revolve([(0,0),(0.9,0.12),(1.0,0.5),(0.8,0.9),(0,1.0)], segs=8) | scale(0.023, 0.023, 0.040) | smooth(angle=70) | move(0, 0, 0.190) | {mat("dau", (0.93, 0.82, 0.58), 0.95)} | group("{g}")')
    o.append(f'non = cone(0.050, 0.004, 0.032, segs=18, z0=0.212) | smooth(angle=60) | {mat("non", (0.910, 0.847, 0.659), 0.95)} | group("{g}")')
    for q, t_ in enumerate((0.3, 0.6)):
        rr_ = 0.050 + (0.004 - 0.050) * t_ + 0.0012
        o.append(f'gan{q} = cyl({rr_:.4f}, 0.0016, segs=18, z0={0.212 + 0.032 * t_:.4f}) | smooth(angle=60) | {mat("gan", (0.80, 0.70, 0.46), 0.95)} | group("{g}")')
    pts, rots, scs = [], [], []
    for sx_ in (-1, 1):
        for i in range(12):
            a = 360 * i / 12
            pts.append((sx_ * 0.080, 0.0, 0.200)); rots.append((-(30 + 16 * h(i, 7)), 0, a + 90)); scs.append((1.3,) * 3)
    o += _straw_strands("hand", g, pts, rots, scs, STR, 0.040, droop=False)
    return "\n".join(o)


# ======================================================================= props v5 (orchestrator review r1, D-023)
def hcyl(r, L, axis, x, y, z, segs=8):
    """Horizontal cylinder (axis x or y) centred at (x, y, z). Forma ignores the z of `at` for a horizontal cyl and uses z0 as the lowest point,
    so z0 must be z - r. Always use this helper for horizontal cylinders."""
    return f"cyl({r}, {L}, segs={segs}, axis={axis}, z0={z - r:.4f}, at=({x:.4f}, {y:.4f}, 0))"


POST_C = (0.800, 0.700, 0.500)          # bamboo, desaturated 25 % (orchestrator r3)
ROPE = (0.700, 0.580, 0.380)
THATCH_A = (0.880, 0.760, 0.520); THATCH_B = (0.800, 0.680, 0.460)   # straw lit / shade (orchestrator r2 colour table)


def kit_leu_ra():
    """Watch hut: 4 yellow bamboo posts with node rings and rope lashings, a low woven deck (4 legs, edge rails, weave relief) between the posts,
    ridge pole + one mid batten per slope (thin, lashed), roof of 7 rows of soft scalloped (rounded, uneven) thatch strips per slope."""
    g = "kit_leu_ra"
    o = ["# kit_leu_ra v5: lieu ra: cot tre vang co dot va day buoc, san dan phang giua 4 cot, mai 7 hang ra mep tron, tre noc + 1 thanh ngang."]
    H_ = 0.20
    for i, (px, py) in enumerate(((-0.105, -0.080), (0.105, -0.080), (-0.105, 0.080), (0.105, 0.080))):
        o.append(f'coc{i} = cyl(0.0105, {H_}, segs=8, z0=0, at=({px}, {py}, 0)) | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
        for q, zq in enumerate((0.085, H_ - 0.034)):
            o.append(f'nut{i}_{q} = cyl(0.0135, 0.008, segs=8, z0={zq:.3f}, at=({px}, {py}, 0)) | smooth(angle=85) | {mat("day", ROPE, 0.9)} | group("{g}")')
    for j, y in enumerate((-0.080, 0.080)):
        o.append(f'ham{j} = {hcyl(0.0065, 0.23, "x", 0, y, H_ - 0.015)} | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    for j, x in enumerate((-0.105, 0.105)):
        o.append(f'hamy{j} = {hcyl(0.0065, 0.17, "y", x, 0, H_ - 0.015)} | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    # woven deck between the posts: panel + weave relief + edge rails + 4 short legs
    o.append(f'deck = box(0.176, 0.128, 0.010, z0=0.050) | bevel(all, 0.002, segs=2) | smooth(angle=70) | {mat("san", (0.88, 0.72, 0.42), 0.9)} | group("{g}")')
    for i in range(12):
        y = -0.0605 + 0.0110 * i
        o.append(f'dx{i} = box(0.170, 0.0092, 0.003, z0=0.0595, at=(0, {y:.4f}, 0)) | smooth(angle=70) | {mat("san%d" % (i % 2), (0.92, 0.77, 0.45) if i % 2 == 0 else (0.86, 0.70, 0.38), 0.9)} | group("{g}")')
    for i in range(16):
        x = -0.0835 + 0.0112 * i
        o.append(f'dy{i} = box(0.0094, 0.122, 0.0025, z0=0.0625, at=({x:.4f}, 0, 0)) | smooth(angle=70) | {mat("sany%d" % (i % 2), (0.84, 0.68, 0.38) if i % 2 == 0 else (0.90, 0.75, 0.43), 0.9)} | group("{g}")')
    for j, y in enumerate((-0.066, 0.066)):
        o.append(f'rx{j} = {hcyl(0.0045, 0.182, "x", 0, y, 0.0675)} | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    for j, x in enumerate((-0.090, 0.090)):
        o.append(f'ry{j} = {hcyl(0.0045, 0.136, "y", x, 0, 0.0675)} | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    for i, (lx, ly) in enumerate(((-0.082, -0.058), (0.082, -0.058), (-0.082, 0.058), (0.082, 0.058))):
        o.append(f'chan{i} = cyl(0.0075, 0.050, segs=6, z0=0, at=({lx}, {ly}, 0)) | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    ang = 28.0
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    rz = H_ + 0.048
    NL = 7
    for side, sg in (("a", -1), ("b", 1)):
        for k in range(NL):
            s_ = -0.0153 + k * 0.0185
            off = (NL - 1 - k) * 0.004 + 0.006
            yy = sg * s_ * ca + sg * sa * off
            zz = rz - s_ * sa + ca * off
            # strip polygon (x along ridge, y downhill): straight top edge, rounded scalloped lower edge (no sharp points)
            L_ = 0.292; Dn = 0.030; tw = 0.0046; nt = int(L_ / tw)
            pts = [(-L_ / 2, 0.0)]
            for i_ in range(nt):
                x0 = -L_ / 2 + i_ * tw
                ln = (0.010 + 0.007 * h(k * 90 + i_, 4)) * (0.8 + 0.4 * h(k * 90 + i_, 5))
                base = Dn - 0.003 * h(k * 90 + i_, 3)
                pts += [(x0 + 0.12 * tw, base + 0.55 * ln), (x0 + 0.5 * tw + 0.5 * tw * (h(k * 90 + i_, 6) - 0.5), base + ln), (x0 + 0.88 * tw, base + 0.55 * ln)]
            pts += [(L_ / 2, Dn), (L_ / 2, 0.0)]
            if sg < 0:
                pts = [(px_, -py_) for px_, py_ in reversed(pts)]
            poly = "[" + ",".join("(%.4f,%.4f)" % p for p in pts) + "]"
            col = THATCH_A if k % 2 == 0 else THATCH_B
            rotx = -ang if sg > 0 else ang
            o.append(f'mai{side}{k} = extrude2d({poly}, 0, 0.010) | rot({rotx}, 0, 0) | move(0, {yy:.4f}, {zz:.4f}) | {mat("mairom", col, 0.95)} | group("{g}")')
    for side, sg in (("a", -1), ("b", 1)):
        k = NL - 1
        s_ = -0.0153 + k * 0.0185
        off = (NL - 1 - k) * 0.004 + 0.006
        ye = sg * (s_ * ca + sa * off) + sg * 0.040 * ca; ze = rz - s_ * sa + ca * off - 0.040 * sa
        pts, rots, scs = [], [], []
        for i in range(56):
            pts.append((-0.144 + 0.288 * (i + 0.5 * h(i, 61)) / 56, ye, ze - 0.004))
            rots.append((0, 0, 0 if sg > 0 else 180)); scs.append((0.9 + 0.6 * h(i + 7 * (1 if sg > 0 else 2), 62),) * 3)
        o += _straw_strands("eave" + side, g, pts, rots, scs, THATCH_A if side == "a" else THATCH_B, 0.040)
    for side, sg in (("a", -1), ("b", 1)):
        for gx in (-0.150, 0.150):
            s_m = 0.070; offg = 0.026
            yy = sg * (s_m * ca + sa * offg); zz = rz - s_m * sa + ca * offg
            o.append(f'barge{side}{int(gx * 100) + 15} = box(0.008, 0.165, 0.024, at=({gx}, 0, 0)) | smooth(angle=70) | rot({-ang if sg > 0 else ang}, 0, 0) | move(0, {yy:.4f}, {zz:.4f}) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    o.append(f'noc = {hcyl(0.0075, 0.292, "x", 0, 0, rz + 0.038)} | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    for xk in (-0.12, 0.0, 0.12):
        o.append(f'nocb{int(xk * 100) + 12} = {hcyl(0.0102, 0.007, "x", xk, 0, rz + 0.038)} | smooth(angle=85) | {mat("day", ROPE, 0.9)} | group("{g}")')
    for side, sg in (("a", -1), ("b", 1)):
        s_ = 0.058
        off = (NL - 1 - (s_ + 0.0153) / 0.0185) * 0.004 + 0.026
        yy = sg * (s_ * ca + sa * off); zz = rz - s_ * sa + ca * off
        o.append(f'ngang{side} = {hcyl(0.0050, 0.29, "x", 0, yy, zz)} | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
        for xk in (-0.12, 0.0, 0.12):
            o.append(f'nutb{side}{int(xk * 100) + 12} = {hcyl(0.0075, 0.007, "x", xk, yy, zz)} | smooth(angle=85) | {mat("day", ROPE, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_bu_nhin():
    """Scarecrow (pivot at the pole foot): bare bamboo pole, straw-strand skirt, torso bundle of upright strands tied at waist and neck, head bundle under a true
    non la cone hat (pointed apex, d 0.116 = 2.5x head, slight tilt), one horizontal bamboo cross-bar through the shoulders (span 0.21) with rope rings and
    straw tufts flaring at both ends. Total height ~0.28."""
    g = "kit_bu_nhin"
    STR = (0.890, 0.760, 0.460)   # desaturated straw
    Z0 = 0.060                    # lift of the whole figure above the pole foot -> ~25% bare pole under the skirt
    o = ["# kit_bu_nhin v5: bu nhin: coc tre tran, vay tua rom, than bo rom dung buoc co + eo, dau bo rom, non la chop nhon, thanh ngang vai co day buoc va tuc rom."]
    o.append(f'coc = cyl(0.0085, {Z0 + 0.215:.3f}, segs=8, z0=0) | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    o.append(f'tay = {hcyl(0.0065, 0.21, "x", 0, 0, Z0 + 0.168)} | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    for q, xk in enumerate((-0.080, 0.080)):
        o.append(f'tayb{q} = {hcyl(0.0092, 0.007, "x", xk, 0, Z0 + 0.168)} | smooth(angle=85) | {mat("day", ROPE, 0.9)} | group("{g}")')
    o.append(f'loi = revolve([(0,{Z0 + 0.088:.3f}),(0.013,{Z0 + 0.088:.3f}),(0.022,{Z0 + 0.115:.3f}),(0.027,{Z0 + 0.140:.3f}),(0.024,{Z0 + 0.165:.3f}),(0.018,{Z0 + 0.186:.3f}),(0,{Z0 + 0.186:.3f})], segs=12) | smooth(angle=70) | {mat("romtang_d", STR, 0.95)} | group("{g}")')
    pts, rots, scs = [], [], []
    for i in range(30):
        a = 360 * (i + 0.4 * h(i, 21)) / 30
        pts.append((0.024 * math.cos(math.radians(a)), 0.024 * math.sin(math.radians(a)), Z0 + 0.092)); rots.append((0, 0, a - 90)); scs.append((1.0 + 0.3 * h(i, 22),) * 3)
    o += _straw_strands("torso", g, pts, rots, scs, STR, 0.100, droop=False)
    for j, (zz, rr) in enumerate(((Z0 + 0.105, 0.0285), (Z0 + 0.186, 0.0245))):
        o.append(f'buoc{j} = cyl({rr}, 0.008, segs=12, z0={zz}) | smooth(angle=70) | {mat("day", ROPE, 0.9)} | group("{g}")')
    pts, rots, scs = [], [], []
    for i in range(30):
        a = 360 * (i + 0.4 * h(i, 11)) / 30
        pts.append((0.022 * math.cos(math.radians(a)), 0.022 * math.sin(math.radians(a)), Z0 + 0.100))
        rots.append((0, 0, a - 90)); scs.append((1.0 + 0.6 * h(i, 12),) * 3)
    o += _straw_strands("skirt", g, pts, rots, scs, STR, 0.055)
    o.append(f'dau = revolve([(0,0),(0.9,0.12),(1.0,0.5),(0.8,0.9),(0,1.0)], segs=8) | scale(0.030, 0.030, 0.062) | smooth(angle=70) | move(0, 0, {Z0 + 0.190:.3f}) | {mat("dau", STR, 0.95)} | group("{g}")')
    hat = "rot(0, 6, 0) | move(0, 0, %.3f)" % (Z0 + 0.252)
    o.append(f'non = cone(0.058, 0.002, 0.036, segs=24, z0=0) | smooth(angle=60) | {hat} | {mat("non", (0.910, 0.847, 0.659), 0.95)} | group("{g}")')
    pts, rots, scs = [], [], []
    for sx_ in (-1, 1):
        for i in range(20):
            a_ = 360 * i / 20
            pts.append((sx_ * 0.105, 0.0, Z0 + 0.168))
            # fan: strands lie along the bar axis (+-x), splayed 20-35 degrees around it
            rots.append((a_, sx_ * (90 - (20 + 15 * h(i, 7))), 0)); scs.append((1.0 + 0.4 * h(i, 9),) * 3)
    o += _straw_strands("hand", g, pts, rots, scs, STR, 0.045, droop=False)
    return "\n".join(o)


def kit_gau_tre():
    """Bamboo scoop-net (gau song): yellow bamboo handle with 4 node rings and rope wraps, lashed to the LOWER END of a deep hollow woven basket
    (depth 0.06 = 1.2 x rim radius, rounded bottom, thin wall, fine weave 8 bands x 24 sectors, straw #C99A55), bamboo rim, sagging cord from the handle to
    both sides of the rim. Mouth faces +y and up (toward the iso camera); pivot at the handle foot."""
    g = "kit_gau_tre"
    o = ["# kit_gau_tre v5: gau song: ro sau 0,06 rong thanh mong, dan min 8x24, can tre vang co dot + day buoc vao ro, day vong tu can toi vanh."]
    lean = "rot(-12, 0, 0)"
    o.append(f'can = cyl(0.0085, 0.26, segs=8, z0=0) | smooth(angle=85) | {lean} | move(0, 0.020, 0.012) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    for q, zq in enumerate((0.05, 0.10, 0.15, 0.20)):
        o.append(f'cn{q} = cyl(0.0105, 0.006, segs=8, z0={zq}) | smooth(angle=85) | {lean} | move(0, 0.020, 0.012) | {mat("day", ROPE, 0.9)} | group("{g}")')
    for q, zq in enumerate((0.022, 0.030)):
        o.append(f'cb{q} = cyl(0.0098, 0.005, segs=8, z0={zq}) | smooth(angle=85) | {lean} | move(0, 0.020, 0.012) | {mat("day", ROM_C, 0.9)} | group("{g}")')
    hh = 0.060
    prof = [(0.012, 0.000), (0.017, 0.003), (0.022, 0.006), (0.028, 0.012), (0.033, 0.018), (0.038, 0.027), (0.043, 0.036), (0.047, 0.048), (0.050, 0.060)]
    tw = 0.004
    place = "rot(62, 0, 0) | move(0, 0.005, 0.030)"
    TONE = [(0.80, 0.66, 0.38), (0.78, 0.645, 0.37)]
    nb = 8
    for b in range(nb):
        (ra, za), (rb, zb) = prof[b], prof[b + 1]
        for sct in range(48):
            a = 7.5 * sct
            col = TONE[(sct + b) % 2]
            wedge = "extrude2d([(0,0),(0.08,-0.0053),(0.08,0.0053)], -0.01, 0.07) | rot(0, 0, %d)" % a
            o.append(f'oc{b}_{sct} = revolve([({ra - tw:.4f},{za:.4f}),({ra:.4f},{za:.4f}),({rb:.4f},{zb:.4f}),({rb - tw:.4f},{zb:.4f})], segs=24) | intersect({wedge}) | smooth(angle=70) | {place} | {mat("oc%d" % ((sct + b) % 2), col, 0.9)} | group("{g}")')
    o.append(f'base = cyl(0.0125, 0.005, segs=12, z0=0) | smooth(angle=60) | {place} | {mat("viengau", TRE_D, 0.8)} | group("{g}")')
    o.append(f'vanh = revolve([(0.045,{hh - 0.004:.4f}),(0.053,{hh - 0.004:.4f}),(0.053,{hh + 0.003:.4f}),(0.045,{hh + 0.003:.4f})], segs=24) | smooth(angle=60) | {place} | {mat("viengau", POST_C, 0.8)} | group("{g}")')
    o.append(f'day = tube([(0.050, -0.035, 0.080), (0.035, 0.008, 0.088), (0.012, 0.034, 0.100), (0.0, 0.048, 0.105), (-0.012, 0.034, 0.100), (-0.035, 0.008, 0.088), (-0.050, -0.035, 0.080)], r=0.0016) | {mat("day", ROM_C, 0.9)} | group("{g}")')
    return "\n".join(l.replace(" | mat(", " | rot(0, 0, 200) | mat(") for l in o)

HEAP_Dk = (0.840, 0.620, 0.260)


def kit_u_rom():
    """Straw heap, bell / beehive profile ~0.27 tall: widest (r 0.100) at ~25 % height, rounded shoulders tapering to a tied neck; 4 layered tiers with
    drooping straw fringe (two layers per tier), tied neck rope and a short flared top tuft (straw #F0B44C lit / #A5722D shade). Pivot at the ground."""
    g = "kit_u_rom"
    o = ["# kit_u_rom v6: dong rom hinh chuong, rong nhat o 25% cao, 4 tang tua rom rui, co buoc day, bup nhon ngan tren dinh."]
    o.append(f'coc = cyl(0.013, 0.30, segs=8, z0=0) | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    HL, HD = (0.90, 0.74, 0.42), (0.88, 0.72, 0.42)
    o.append(f'core = revolve([(0,-0.040),(0.090,-0.040),(0.092,0),(0.095,0.060),(0.084,0.120),(0.058,0.180),(0.030,0.240),(0,0.240)], segs=16) | smooth(angle=70) | {mat("romcore", (0.80, 0.64, 0.34), 0.95)} | group("{g}")')
    bounds = [(0.000, 0.088), (0.060, 0.101), (0.120, 0.090), (0.180, 0.064), (0.240, 0.032)]
    for t in range(4):
        (z0_, r0), (z1_, r1) = bounds[t], bounds[t + 1]
        o.append(f'tang{t} = cone({r0}, {r1}, {z1_ - z0_:.3f}, segs=14, z0={z0_:.3f}) | smooth(angle=70) | {mat("romtang", HD if t % 2 else HL, 0.95)} | group("{g}")')
        for layer in range(2):
            pts, rots, scs = [], [], []
            n = 44 - 5 * t
            for i in range(n):
                a = 360 * (i + 0.5 * h(t * 80 + layer * 40 + i, 1)) / n
                rr_ = r1 + 0.004 + layer * 0.004
                pts.append((rr_ * math.cos(math.radians(a)), rr_ * math.sin(math.radians(a)), z1_ - layer * 0.014))
                rots.append((0, 0, a - 90)); scs.append((0.65 + 0.45 * h(t * 80 + layer * 40 + i, 2),) * 3)
            o += _straw_strands(f"str{t}{layer}", g, pts, rots, scs, HL if (t + layer) % 2 == 0 else HD, (0.075 if t == 0 else 0.100 - 0.010 * t))
    zt = 0.240
    pts, rots, scs = [], [], []
    for i in range(16):
        a = 360 * i / 16
        pts.append((0.004 * math.cos(math.radians(a)), 0.004 * math.sin(math.radians(a)), zt))
        rots.append((-(12 + 18 * h(i, 3)), 0, a + 90)); scs.append((1.5,) * 3)
    o += _straw_strands("tuft", g, pts, rots, scs, HL, 0.050, droop=False)
    o.append(f'buoc = cyl(0.022, 0.009, segs=12, z0={zt + 0.004:.3f}) | smooth(angle=70) | {mat("day", ROPE, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_bu_nhin():
    """Scarecrow v6 (pivot at the pole foot). Top to bottom: nón lá hat (pointed, d 0.116) -> visible straw head bundle -> neck tie -> bulging torso (widest at mid,
    1.3x neck) -> waist tie -> flared strand skirt -> bare pole. One horizontal bamboo cross-bar under the neck with rope rings and a broom-head fan of straw
    strands at each end (cone half-angle 20-25 degrees, only outward along the bar axis)."""
    g = "kit_bu_nhin"
    STR = (0.890, 0.760, 0.460)
    Z0 = 0.070
    o = ["# kit_bu_nhin v6: non la -> dau bo rom -> day co -> than phinh giua -> day eo -> vay tua -> coc tran; thanh ngang vai, choi rom xoe doc truc."]
    o.append(f'coc = cyl(0.0085, {Z0 + 0.20:.3f}, segs=8, z0=0) | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    o.append(f'tay = {hcyl(0.0065, 0.21, "x", 0, 0, Z0 + 0.150)} | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    for q, xk in enumerate((-0.080, 0.080)):
        o.append(f'tayb{q} = {hcyl(0.0092, 0.007, "x", xk, 0, Z0 + 0.150)} | smooth(angle=85) | {mat("day", ROPE, 0.9)} | group("{g}")')
    o.append(f'loi = revolve([(0,{Z0 + 0.098:.3f}),(0.018,{Z0 + 0.098:.3f}),(0.026,{Z0 + 0.120:.3f}),(0.030,{Z0 + 0.136:.3f}),(0.027,{Z0 + 0.155:.3f}),(0.020,{Z0 + 0.172:.3f}),(0,{Z0 + 0.172:.3f})], segs=12) | smooth(angle=70) | {mat("romtang_d", STR, 0.95)} | group("{g}")')
    pts, rots, scs = [], [], []
    for i in range(24):
        a = 360 * (i + 0.4 * h(i, 21)) / 24
        pts.append((0.019 * math.cos(math.radians(a)), 0.019 * math.sin(math.radians(a)), Z0 + 0.100)); rots.append((0, 0, a - 90)); scs.append((0.85 + 0.3 * h(i, 22),) * 3)
    o += _straw_strands("torsoa", g, pts, rots, scs, STR, 0.050, droop=False)
    pts, rots, scs = [], [], []
    for i in range(24):
        a = 360 * (i + 0.4 * h(i, 23)) / 24
        pts.append((0.020 * math.cos(math.radians(a)), 0.020 * math.sin(math.radians(a)), Z0 + 0.172)); rots.append((0, 0, a - 90)); scs.append((0.55 + 0.2 * h(i, 24),) * 3)
    o += _straw_strands("torsob", g, pts, rots, scs, STR, 0.070)
    for j, (zz, rr) in enumerate(((Z0 + 0.100, 0.028), (Z0 + 0.172, 0.0225))):
        o.append(f'buoc{j} = cyl({rr}, 0.008, segs=12, z0={zz - 0.004}) | smooth(angle=70) | {mat("day", ROPE, 0.9)} | group("{g}")')
    pts, rots, scs = [], [], []
    for i in range(30):
        a = 360 * (i + 0.4 * h(i, 11)) / 30
        pts.append((0.022 * math.cos(math.radians(a)), 0.022 * math.sin(math.radians(a)), Z0 + 0.100))
        rots.append((0, 0, a - 90)); scs.append((1.0 + 0.6 * h(i, 12),) * 3)
    o += _straw_strands("skirt", g, pts, rots, scs, STR, 0.055)
    o.append(f'dau = revolve([(0,0),(0.9,0.12),(1.0,0.5),(0.8,0.9),(0,1.0)], segs=8) | scale(0.026, 0.026, 0.060) | smooth(angle=70) | move(0, 0, {Z0 + 0.176:.3f}) | {mat("dau", STR, 0.95)} | group("{g}")')
    hat = "rot(0, 6, 0) | move(0, 0, %.3f)" % (Z0 + 0.212)
    o.append(f'non = cone(0.058, 0.002, 0.036, segs=24, z0=0) | smooth(angle=60) | {hat} | {mat("non", (0.910, 0.850, 0.680), 0.95)} | group("{g}")')
    pts, rots, scs = [], [], []
    for sx_ in (-1, 1):
        for i in range(22):
            a_ = 360 * i / 22
            pts.append((sx_ * 0.105, 0.0, Z0 + 0.150))
            rots.append((a_, sx_ * (90 - (20 + 5 * h(i, 7))), 0)); scs.append((0.8 + 0.3 * h(i, 9),) * 3)
    o += _straw_strands("hand", g, pts, rots, scs, STR, 0.060, droop=False)
    return "\n".join(o)


# ======================================================================= giàn mướp kit (ASSET-014)
BAM = (0.88, 0.70, 0.38); BAM_D = (0.74, 0.57, 0.30); ROPE_M = (0.78, 0.62, 0.40)
LEAF_M = [(0.62, 0.72, 0.33), (0.50, 0.62, 0.28)]
LUFFA_C = (0.58, 0.66, 0.32); LUFFA_D = (0.48, 0.56, 0.26); FLOWER_C = (1.00, 0.80, 0.25); VINE_C = (0.46, 0.54, 0.22)


def kit_doan_tre(length=0.5, r=0.018, nodes=(0.30, 0.62), cut_top=True):
    """Bamboo pole segment along +z from the origin: round pole, swollen node rings at the given fractions of the length, soft bevelled ends."""
    g = "kit_doan_tre"
    o = [f"# kit_doan_tre: doan tre {length} m, dot phinh."]
    o.append(f'cay = cyl({r}, {length}, segs=10, z0=0) | smooth(angle=85) | {mat("tre_m", BAM, 0.7)} | group("{g}")')
    for q, f in enumerate(nodes):
        o.append(f'dot{q} = cyl({r * 1.18:.4f}, 0.010, segs=10, z0={length * f:.4f}) | smooth(angle=85) | {mat("tre_dot", BAM_D, 0.7)} | group("{g}")')
    return "\n".join(o)


def kit_khop_buoc(r=0.022, wraps=3):
    """Rope lashing: a stack of rope rings around an axis along +z at the origin (cross-lashing look: rings alternate slightly in radius)."""
    g = "kit_khop_buoc"
    o = ["# kit_khop_buoc: khop buoc day lat, vai vong day."]
    for q in range(wraps):
        o.append(f'vong{q} = cyl({r * (1.0 + 0.06 * (q % 2)):.4f}, 0.0065, segs=10, z0={q * 0.0066:.4f}) | smooth(angle=85) | {mat("day_m", ROPE_M, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_la_muop(size=0.11, tone=0, seed=0):
    """Loofah leaf: 5-lobed palmate blade (rounded lobes, shallow notches, heart base) in the XY plane, 3 mm thick, with a short petiole to -y. Pivot at the base notch."""
    g = "kit_la_muop"
    pts = []
    n = 40
    for i in range(n):
        th = 2 * math.pi * i / n
        # five rounded lobes pointing +y; notch at the base (-y) for the petiole
        lobe = 0.70 + 0.30 * math.cos(5 * (th - math.pi / 2))
        rad = size * lobe * (1.0 - 0.18 * h(seed + i, 5))
        pts.append((rad * math.cos(th), rad * math.sin(th) + size * 0.55))
    poly = "[" + ",".join("(%.4f,%.4f)" % p for p in pts) + "]"
    o = ["# kit_la_muop: la muop 5 thuy tron, cuong ngan."]
    o.append(f'la = extrude2d({poly}, 0, 0.003) | smooth(angle=80) | {mat("la_m%d" % tone, LEAF_M[tone], 0.85)} | group("{g}")')
    o.append(f'cuonglm = cyl(0.0022, {size * 0.55:.4f}, segs=6, axis=y, z0=0, at=(0, {size * 0.27:.4f}, 0)) | smooth(angle=85) | {mat("vine_m", VINE_C, 0.8)} | group("{g}")')
    return "\n".join(o)


def kit_qua_muop(length=0.17, r=0.035):
    """Loofah gourd hanging along -z from its stalk at the origin: long rounded cylinder with a slightly narrower stalk end, 8 faint dark ribs, tiny dried flower tip."""
    g = "kit_qua_muop"
    prof = [(0, 0), (r * 0.30, 0.0), (r * 0.62, -length * 0.08), (r * 0.92, -length * 0.25), (r, -length * 0.55), (r * 0.94, -length * 0.82), (r * 0.62, -length * 0.96), (0, -length)]
    o = ["# kit_qua_muop: qua muop dai, 8 gan toi, dau hoa kho."]
    o.append(f'qua = revolve([{",".join("(%.4f,%.4f)" % p for p in prof)}], segs=12) | smooth(angle=70) | {mat("qua_m", LUFFA_C, 0.8)} | group("{g}")')
    for q in range(8):
        a = 45 * q
        o.append(f'gan{q} = box(0.0035, 0.0035, {length * 0.78:.4f}, z0={-length * 0.88:.4f}, at=({(r * 0.96) * math.cos(math.radians(a)):.4f}, {(r * 0.96) * math.sin(math.radians(a)):.4f}, 0)) | smooth(angle=70) | {mat("gan_m", LUFFA_D, 0.8)} | group("{g}")')
    o.append(f'cuong = cyl(0.0035, 0.025, segs=6, z0=0.0) | smooth(angle=85) | {mat("vine_m", VINE_C, 0.8)} | group("{g}")')
    o.append(f'tip = cone(0.0075, 0.002, 0.012, segs=6, z0={-length - 0.010:.4f}) | smooth(angle=70) | {mat("hoa_kho", (0.62, 0.45, 0.20), 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_hoa_muop(size=1.0):
    """Loofah flower facing +y: funnel throat + five soft yellow petals fanned around the y axis (diameter ~0.05 * size)."""
    g = "kit_hoa_muop"
    o = ["# kit_hoa_muop: hoa muop vang 5 canh."]
    o.append(f'hong = cone({0.006 * size:.4f}, {0.012 * size:.4f}, {0.016 * size:.4f}, segs=8, z0=0) | rot(-90, 0, 0) | smooth(angle=70) | {mat("hoa_m", FLOWER_C, 0.7)} | group("{g}")')
    for q in range(5):
        a = 72 * q
        pet = f"extrude2d([(0,0),(0.011,0.010),(0.016,0.022),(0,0.030),(-0.016,0.022),(-0.011,0.010)], 0, 0.002)"
        o.append(f'canh{q} = {pet} | scale({size},{size},{size}) | rot(-70, 0, 0) | rot(0, {a}, 0) | move(0, 0.012, 0) | smooth(angle=70) | {mat("hoa_m", FLOWER_C, 0.7)} | group("{g}")')
    o.append(f'nhuy = cyl({0.0035 * size:.4f}, {0.012 * size:.4f}, segs=6, axis=y, z0=0) | {mat("nhuy_m", (0.80, 0.55, 0.14), 0.8)} | group("{g}")')
    return "\n".join(o)


def kit_day_leo(pts, r=0.0035):
    """Climbing vine stem: a thin tube along the given (x, y, z) points."""
    g = "kit_day_leo"
    return f'# kit_day_leo: day leo\nday_leo = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pts)}], r={r}) | {mat("vine_m", VINE_C, 0.8)} | group("{g}")'


# ======================================================================= giàn mướp kit v2 (D-024: real 3D shape, no flat cards)
LEAF_M = [(0.74, 0.80, 0.48), (0.60, 0.66, 0.38)]      # muted: concept leaf mean #727D3D
VEIN_C = (0.78, 0.84, 0.52)
BAM = (0.78, 0.66, 0.46); BAM_D = (0.66, 0.54, 0.36); ROPE_M = (0.72, 0.60, 0.42)


def helix_pts(r, z0, z1, turns, n_per_turn=14, phase=0.0, taper=0.0):
    """Points of a helix around +z (radius r, from z0 to z1)."""
    n = max(4, int(turns * n_per_turn))
    return [((r - taper * i / n) * math.cos(phase + 2 * math.pi * turns * i / n), (r - taper * i / n) * math.sin(phase + 2 * math.pi * turns * i / n), z0 + (z1 - z0) * i / n) for i in range(n + 1)]


def kit_doan_tre(length=0.5, r=0.018, nodes=(0.30, 0.62), cut_top=True):
    """Bamboo pole segment along +z from the origin: revolve profile with swollen node bulges (+18 %) and slight fibre-like taper between nodes,
    flat cut ends, 16 sides."""
    g = "kit_doan_tre"
    prof = [(0, 0), (r * 0.96, 0)]
    pts_z = [0.0]
    segs = sorted(nodes)
    zs = []
    for f in segs:
        zn = length * f
        zs.append(zn)
    z_prev = 0.0
    for zn in zs:
        for t in (0.25, 0.5, 0.75):
            z = z_prev + (zn - 0.014 - z_prev) * t
            prof.append((r * (1.0 - 0.025 * math.sin(math.pi * t)), z))
        prof += [(r * 1.00, zn - 0.014), (r * 1.15, zn - 0.006), (r * 1.20, zn), (r * 1.15, zn + 0.006), (r * 1.00, zn + 0.014)]
        z_prev = zn + 0.014
    for t in (0.25, 0.5, 0.75):
        z = z_prev + (length - z_prev) * t
        prof.append((r * (1.0 - 0.025 * math.sin(math.pi * t)), z))
    prof += [(r * 0.96, length), (0, length)]
    o = [f"# kit_doan_tre v2: doan tre {length} m co dot phinh."]
    o.append(f'cay = revolve([{",".join("(%.4f,%.4f)" % p for p in prof)}], segs=16) | smooth(angle=60) | {mat("tre_m", BAM, 0.7)} | group("{g}")')
    return "\n".join(o)


def kit_khop_buoc(r=0.022, wraps=3):
    """Rope lashing as real wraps: two crossing helical rope tubes (up and back down, opposite handedness) around +z at the origin, plus a knot lump."""
    g = "kit_khop_buoc"
    o = ["# kit_khop_buoc v2: day lat quan that su, hai luot cheo nhau."]
    zt = 0.0066 * wraps
    o.append(f'quanA = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in helix_pts(r, 0.0, zt, wraps, 14, 0.0))}], r=0.0032) | {mat("day_m", ROPE_M, 0.9)} | group("{g}")')
    o.append(f'quanB = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in helix_pts(r * 1.06, zt, 0.0, wraps, 14, 0.6))}], r=0.0030) | {mat("day_m", ROPE_M, 0.9)} | group("{g}")')
    o.append(f'nut = revolve([(0,0),(0.0055,0),(0.0065,0.004),(0.005,0.008),(0,0.008)], segs=8) | move({r + 0.002:.4f}, 0, {zt * 0.5 - 0.004:.4f}) | smooth(angle=70) | {mat("day_m", ROPE_M, 0.9)} | group("{g}")')
    return "\n".join(o)


def _palmate(R, seed=0, n=64):
    pts = []
    for i in range(n):
        th = 2 * math.pi * i / n
        phi = th - math.pi / 2
        lobe = 0.80 + 0.20 * math.cos(5 * phi)
        notch = 1.0 - 0.38 * math.exp(-((th - 3 * math.pi / 2) ** 2) / 0.18)      # heart-shaped base notch toward -y
        rad = R * lobe * notch * (1.0 - 0.06 * h(seed + i, 5))
        pts.append((rad * math.cos(th), rad * math.sin(th)))
    return pts


def kit_la_muop(size=0.075, tone=0, seed=0):
    """Loofah leaf (real 3D): broad rounded 5-lobe palmate blade as a thin DOME shell (centre raised, edges curled down, 3.5 mm thick) intersected with the
    lobed outline, 7 raised light veins following the dome, curved petiole to -y. Leaf axis +z is the surface normal; pivot at the leaf centre."""
    g = "kit_la_muop"
    R = size
    zo = lambda r_: 0.034 * R / 0.075 * (1.0 - (r_ / (1.06 * R)) ** 1.6) + 0.001
    th = 0.0035
    outer = [(f * R, zo(f * R)) for f in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.06)]
    prof = outer + [(p[0], p[1] - th) for p in reversed(outer)][:-1]
    prof = outer + [(p[0], p[1] - th) for p in reversed(outer)]
    poly = "[" + ",".join("(%.4f,%.4f)" % p for p in _palmate(R, seed)) + "]"
    o = ["# kit_la_muop v2: la muop 5 thuy tron, vom cong, gan noi, cuong cong."]
    o.append(f'la = revolve([{",".join("(%.4f,%.4f)" % p for p in prof)}], segs=24) | intersect(extrude2d({poly}, -0.05, 0.05)) | smooth(angle=75) | {mat("la_m%d" % tone, LEAF_M[tone], 0.85)} | group("{g}")')
    for j, ang in enumerate((90, 18, 162, 54, 126, 0, 180)):
        a = math.radians(ang)
        ext = 0.86 if j < 5 else 0.55
        pts = [((f * ext * R) * math.cos(a), (f * ext * R) * math.sin(a), zo(f * ext * R) + 0.0014) for f in (0.08, 0.3, 0.55, 0.8, 1.0)]
        o.append(f'gn{j} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pts)}], r=0.0014) | {mat("gan_la", VEIN_C, 0.8)} | group("{g}")')
    pp = [(0, -0.30 * R, 0.002), (0, -0.62 * R, -0.004), (0, -0.92 * R, -0.012), (0, -1.25 * R, -0.014)]
    o.append(f'cuonglm = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pp)}], r=0.0026) | {mat("vine_m", VINE_C, 0.8)} | group("{g}")')
    return "\n".join(o)


def kit_qua_muop(length=0.17, r=0.036):
    """Loofah gourd hanging along -z from its stalk at the origin: 24-sided body, 10 raised lengthwise ribs (tubes), narrower stalk end, dried yellow-brown blossom tip."""
    g = "kit_qua_muop"
    fr = [0.0, 0.05, 0.12, 0.22, 0.34, 0.5, 0.66, 0.8, 0.9, 0.96, 1.0]
    rr = [0.28, 0.45, 0.66, 0.86, 0.96, 1.0, 0.98, 0.90, 0.74, 0.50, 0.18]
    prof = [(0, 0)] + [(r * a, -length * f) for f, a in zip(fr, rr)] + [(0, -length * 1.004)]
    o = ["# kit_qua_muop v2: qua muop 24 canh, 10 gan noi, dau hoa kho."]
    o.append(f'qua = revolve([{",".join("(%.4f,%.4f)" % p for p in prof)}], segs=24) | smooth(angle=70) | {mat("qua_m", LUFFA_C, 0.8)} | group("{g}")')
    for q in range(10):
        a = 36 * q
        pts = [((r * k_ * 1.012) * math.cos(math.radians(a)), (r * k_ * 1.012) * math.sin(math.radians(a)), -length * f_) for f_, k_ in zip(fr[2:-1], rr[2:-1])]
        o.append(f'gan{q} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pts)}], r=0.0020) | {mat("gan_m", LUFFA_D, 0.8)} | group("{g}")')
    o.append(f'cuong = tube([(0,0,0.034),(0.004,0,0.020),(0,0,0.006),(0,0,-0.003)], r=0.0042) | {mat("vine_m", VINE_C, 0.8)} | group("{g}")')
    o.append(f'tip = revolve([(0,0),(0.0050,0.0),(0.0075,-0.004),(0.0040,-0.012),(0,-0.014)], segs=8) | move(0, 0, {-length - 0.002:.4f}) | smooth(angle=70) | {mat("hoa_kho", (0.64, 0.50, 0.24), 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_hoa_muop(size=1.0):
    """Loofah flower facing +y: funnel throat, five curved rounded petals (sweeps that cup outward), a short stamen column. Diameter ~0.05 * size."""
    g = "kit_hoa_muop"
    o = ["# kit_hoa_muop v2: hoa muop 5 canh cong, hong phễu."]
    o.append(f'hong = revolve([(0,0),(0.0050,0),(0.0085,0.008),(0.0105,0.016),(0.0085,0.018),(0.0040,0.010),(0,0.004)], segs=10) | scale({size},{size},{size}) | rot(-90, 0, 0) | smooth(angle=70) | {mat("hoa_m", FLOWER_C, 0.7)} | group("{g}")')
    for q in range(5):
        a = 72 * q
        o.append(f'canh{q} = sweep([(0.0075,0),(0.0105,0.0012),(0,0.0030),(-0.0105,0.0012),(-0.0075,0),(0,-0.0008)], bezier([(0,0,0),(0,0.006,0.011),(0,0.014,0.020),(0,0.026,0.020)], segs=6), scale_end=0.55) | scale({size},{size},{size}) | rot(0, 0, 0) | rot(-80, 0, 0) | rot(0, {a}, 0) | move(0, 0.014 * {size}, 0) | smooth(angle=70) | {mat("hoa_m", FLOWER_C, 0.7)} | group("{g}")')
    o.append(f'nhuy = cyl({0.0030 * size:.4f}, {0.016 * size:.4f}, segs=8, axis=y, z0=0) | smooth(angle=70) | {mat("nhuy_m", (0.80, 0.55, 0.14), 0.8)} | group("{g}")')
    return "\n".join(o)


def kit_day_leo(pts, r=0.0035):
    """Climbing vine stem: a thin tube along the given (x, y, z) points."""
    g = "kit_day_leo"
    return f'# kit_day_leo: day leo\nday_leo = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pts)}], r={r}) | {mat("vine_m", VINE_C, 0.8)} | group("{g}")'


# ======================================================================= giàn mướp kit v3 (D-025: every triangle buys visible shape fidelity)
LEAF_M = [(0.66, 0.72, 0.40), (0.54, 0.60, 0.32)]          # olive top tones (concept mean #727D3D)
LEAF_UNDER = (0.72, 0.78, 0.46)                             # underside, lighter (#9AA85A)
VEIN_C = (0.72, 0.78, 0.40)
BAM = (0.80, 0.70, 0.50); BAM_D = (0.70, 0.62, 0.42); ROPE_M = (0.72, 0.60, 0.42)


def kit_doan_tre(length=0.5, r=0.018, nodes=(0.30, 0.62), cut_top=True):
    """Bamboo pole along +z: 32-sided revolve, ~2 cm profile sampling, smooth swollen node rings (+20 %) with a soft shoulder, faint fibre wobble between nodes,
    softly rounded cut ends."""
    g = "kit_doan_tre"
    prof = [(0, 0), (r * 0.80, 0), (r * 0.95, 0.0025), (r * 0.99, 0.005)]
    zs = sorted(length * f for f in nodes)
    z_prev = 0.006
    for zn in zs:
        z = z_prev
        while z < zn - 0.022:
            prof.append((r * (1.0 - 0.012 * math.sin(z * 190) - 0.02 * math.sin(math.pi * (z - z_prev) / max(zn - z_prev, 0.05))), z))
            z += 0.020
        for dz, k in ((-0.020, 1.00), (-0.014, 1.05), (-0.008, 1.12), (-0.003, 1.18), (0.0, 1.20), (0.003, 1.18), (0.008, 1.12), (0.014, 1.05), (0.020, 1.00)):
            prof.append((r * k, zn + dz))
        z_prev = zn + 0.022
    z = z_prev
    while z < length - 0.008:
        prof.append((r * (1.0 - 0.012 * math.sin(z * 190)), z))
        z += 0.020
    prof += [(r * 0.99, length - 0.005), (r * 0.95, length - 0.0025), (r * 0.80, length), (0, length)]
    o = [f"# kit_doan_tre v3: doan tre {length} m, 32 canh, dot phinh mem, soi tre."]
    o.append(f'cay = revolve([{",".join("(%.4f,%.4f)" % p for p in prof)}], segs=32) | smooth(angle=60) | {mat("tre_m", BAM, 0.7)} | group("{g}")')
    return "\n".join(o)


def _rope(pts, r_strand, twist_turns, tw_r):
    """Three twisted strands along the polyline pts (list of (x,y,z)); returns list of point lists."""
    n = len(pts)
    strands = []
    for s in range(3):
        sp = []
        for i, p in enumerate(pts):
            j = min(i + 1, n - 1); k = max(i - 1, 0)
            tx, ty, tz = pts[j][0] - pts[k][0], pts[j][1] - pts[k][1], pts[j][2] - pts[k][2]
            L = math.sqrt(tx * tx + ty * ty + tz * tz) or 1.0
            tx, ty, tz = tx / L, ty / L, tz / L
            ax, ay, az = (0.0, 0.0, 1.0) if abs(tz) < 0.9 else (1.0, 0.0, 0.0)
            nx, ny, nz = ty * az - tz * ay, tz * ax - tx * az, tx * ay - ty * ax
            nl = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
            nx, ny, nz = nx / nl, ny / nl, nz / nl
            bx, by, bz = ty * nz - tz * ny, tz * nx - tx * nz, tx * ny - ty * nx
            ang = 2 * math.pi * (s / 3 + twist_turns * i / max(n - 1, 1))
            sp.append((p[0] + tw_r * (math.cos(ang) * nx + math.sin(ang) * bx), p[1] + tw_r * (math.cos(ang) * ny + math.sin(ang) * by), p[2] + tw_r * (math.cos(ang) * nz + math.sin(ang) * bz)))
        strands.append(sp)
    return strands


def kit_khop_buoc(r=0.022, wraps=3):
    """Rope lashing: two crossing helical turns (up and back) of a real 3-strand twisted rope around +z at the origin, plus a knot lump."""
    g = "kit_khop_buoc"
    zt = 0.0066 * wraps
    o = ["# kit_khop_buoc v3: day lat ba soi xoan, hai luot cheo nhau, nut."]
    for pas, (rr, z0, z1, ph) in enumerate(((r, 0.0, zt, 0.0), (r * 1.07, zt, 0.0, 0.6))):
        base = helix_pts(rr, z0, z1, wraps, 12, ph)
        for s, sp in enumerate(_rope(base, 0.0016, wraps * 5, 0.0017)):
            o.append(f'rope{pas}{s} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in sp)}], r=0.0017) | {mat("day_m", ROPE_M, 0.9)} | group("{g}")')
    o.append(f'nut = revolve([(0,0),(0.0050,0),(0.0066,0.003),(0.0070,0.006),(0.0050,0.0095),(0.0025,0.011),(0,0.011)], segs=16) | move({r + 0.002:.4f}, 0, {zt * 0.5 - 0.0055:.4f}) | smooth(angle=70) | {mat("day_m", ROPE_M, 0.9)} | group("{g}")')
    return "\n".join(o)


def _palmate2(R, seed=0, n=140):
    pts = []
    for i in range(n):
        th = 2 * math.pi * i / n
        phi = th - math.pi / 2
        lobe = 0.80 + 0.20 * math.cos(5 * phi)                     # 5 broad rounded lobes, shallow sinuses
        wavy = 1.0 + 0.030 * math.cos(17 * phi + 1.3 * h(seed, 3)) + 0.015 * math.cos(31 * phi)   # soft wavy / faintly serrated edge
        notch = 1.0 - 0.36 * math.exp(-((th - 3 * math.pi / 2) ** 2) / 0.16)                         # heart-shaped base toward -y
        rad = R * lobe * wavy * notch * (1.0 - 0.05 * h(seed + i // 5, 5))
        pts.append((rad * math.cos(th), rad * math.sin(th)))
    return pts


def kit_la_muop(size=0.075, tone=0, seed=0):
    """Loofah leaf v3: broad 5-lobe blade, domed shell (centre raised, edges curled down, 3.2 mm), wavy rounded outline (140 points), lighter underside skin,
    5 main + 10 lateral raised veins, curved drooping petiole. Pivot at the PETIOLE END (origin); leaf blade lies beyond +y, axis +z is the upper surface normal."""
    g = "kit_la_muop"
    R = size
    zo = lambda r_: 0.036 * R / 0.075 * (1.0 - (r_ / (1.06 * R)) ** 1.6) + 0.001
    th = 0.0032
    fr = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.06]
    outer = [(f * R, zo(f * R)) for f in fr]
    top = outer + [(p[0], p[1] - th) for p in reversed(outer)]
    under = [(p[0], p[1] - th) for p in outer] + [(p[0], p[1] - th - 0.0014) for p in reversed(outer)]
    poly = "[" + ",".join("(%.4f,%.4f)" % p for p in _palmate2(R, seed)) + "]"
    lift = f"move(0, {1.25 * R:.4f}, 0)"
    o = ["# kit_la_muop v3: la muop vom cong, vien luon song mem, mat duoi sang, 15 gan noi, cuong rui."]
    o.append(f'la = revolve([{",".join("(%.4f,%.4f)" % p for p in top)}], segs=48) | intersect(extrude2d({poly}, -0.05, 0.05)) | smooth(angle=75) | {lift} | {mat("la_m%d" % tone, LEAF_M[tone], 0.85)} | group("{g}")')
    o.append(f'dui = revolve([{",".join("(%.4f,%.4f)" % p for p in under)}], segs=32) | intersect(extrude2d({poly}, -0.05, 0.05)) | smooth(angle=75) | {lift} | {mat("la_duoi", LEAF_UNDER, 0.85)} | group("{g}")')
    vi = 0
    for ang, ext, w in ((90, 0.90, 1.0), (18, 0.84, 1.0), (162, 0.84, 1.0), (54, 0.86, 1.0), (126, 0.86, 1.0)):
        a = math.radians(ang)
        pts = [((f * ext * R) * math.cos(a), (f * ext * R) * math.sin(a) + 1.25 * R, zo(f * ext * R) + 0.0016) for f in (0.06, 0.16, 0.28, 0.40, 0.52, 0.64, 0.76, 0.88, 1.0)]
        o.append(f'gn{vi} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pts)}], r=0.0007) | {mat("gan_la", VEIN_C, 0.8)} | group("{g}")')
        vi += 1
        for side in (-1, 1):
            for fb in (0.40, 0.65):
                b = (fb * ext * R) * math.cos(a), (fb * ext * R) * math.sin(a)
                aa = a + side * math.radians(48)
                pp = [(b[0] + (j * 0.22 * R) * math.cos(aa), b[1] + (j * 0.22 * R) * math.sin(aa) + 1.25 * R, zo(math.hypot(b[0] + (j * 0.22 * R) * math.cos(aa), b[1] + (j * 0.22 * R) * math.sin(aa))) + 0.0014) for j in (0.0, 0.3, 0.6, 1.0)]
                o.append(f'gl{vi} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pp)}], r=0.0005) | {mat("gan_la", VEIN_C, 0.8)} | group("{g}")')
                vi += 1
    pp = [(0, 0.0, 0.0), (0, 0.18 * R, -0.004), (0, 0.42 * R, -0.008), (0, 0.72 * R, -0.006), (0, 1.0 * R, -0.001), (0, 1.25 * R, 0.003)]
    o.append(f'cuonglm = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pp)}], r=0.0026) | {mat("vine_m", VINE_C, 0.8)} | group("{g}")')
    return "\n".join(o)


def kit_qua_muop(length=0.17, r=0.036):
    """Loofah gourd v3 hanging along -z from its stalk at the origin: 64-sided body (30 profile rings), 10 raised ribs with fine rings, long curved stalk, withered
    yellow-brown blossom tip."""
    g = "kit_qua_muop"
    fr = [0.0, 0.03, 0.06, 0.10, 0.15, 0.21, 0.28, 0.36, 0.45, 0.54, 0.63, 0.72, 0.80, 0.87, 0.92, 0.96, 0.985, 1.0]
    rr = [0.26, 0.34, 0.44, 0.58, 0.72, 0.84, 0.92, 0.97, 1.0, 1.0, 0.99, 0.96, 0.90, 0.80, 0.68, 0.50, 0.32, 0.20]
    prof = [(0, 0)] + [(r * a, -length * f) for f, a in zip(fr, rr)] + [(0, -length * 1.004)]
    o = ["# kit_qua_muop v3: qua muop 64 canh, 10 gan noi, cuong cong, dau hoa kho."]
    o.append(f'qua = revolve([{",".join("(%.4f,%.4f)" % p for p in prof)}], segs=64) | smooth(angle=70) | {mat("qua_m", LUFFA_C, 0.8)} | group("{g}")')
    for q in range(7):
        a = 360 / 7 * q + 6 * math.sin(q)
        pts = [((r * k_ * 1.010) * math.cos(math.radians(a + 5 * f_)), (r * k_ * 1.010) * math.sin(math.radians(a + 5 * f_)), -length * f_) for f_, k_ in zip(fr[3:-2], rr[3:-2])]
        o.append(f'gan{q} = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pts)}], r=0.0011) | {mat("gan_m", LUFFA_D, 0.8)} | group("{g}")')
    o.append(f'cuong = tube([(0.012,0.004,0.070),(0.010,0.002,0.050),(0.006,0,0.032),(0.002,0,0.016),(0,0,0.004),(0,0,-0.003)], r=0.0040) | {mat("vine_m", VINE_C, 0.8)} | group("{g}")')
    o.append(f'tip = revolve([(0,0),(0.0060,0.0),(0.0070,-0.0040),(0.0035,-0.0130),(0.0012,-0.0190),(0,-0.0200)], segs=7) | scale(1.6, 1.6, 1.6) | move(0, 0, {-length - 0.002:.4f}) | smooth(angle=70) | {mat("hoa_kho", (0.62, 0.46, 0.20), 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_hoa_muop(size=1.0):
    """Loofah flower v3 facing +y: funnel throat, five broad rounded petals with a slight cup and wavy tips (sweeps, 12 segments), orange centre. d about 0.05 * size."""
    g = "kit_hoa_muop"
    o = ["# kit_hoa_muop v3: hoa muop 5 canh tron rong, tam cam."]
    o.append(f'hong = revolve([(0,0),(0.0050,0),(0.0085,0.008),(0.0105,0.016),(0.0090,0.019),(0.0045,0.011),(0,0.004)], segs=20) | scale({size},{size},{size}) | rot(-90, 0, 0) | smooth(angle=70) | {mat("hoa_m", FLOWER_C, 0.7)} | group("{g}")')
    for q in range(5):
        a = 72 * q
        o.append(f'canh{q} = sweep([(0.0130,0),(0.0170,0.0015),(0.0170,0.0035),(0,0.0050),(-0.0170,0.0035),(-0.0170,0.0015),(-0.0130,0),(0,-0.0010)], bezier([(0,0,0),(0,0.006,0.010),(0,0.014,0.020),(0,0.024,0.021)], segs=12), scale_end=0.45) | scale({size},{size},{size}) | rot(-80, 0, 0) | rot(0, {a}, 0) | move(0, 0.014 * {size}, 0) | smooth(angle=70) | {mat("hoa_m", FLOWER_C, 0.7)} | group("{g}")')
    o.append(f'nhuy = cyl({0.0045 * size:.4f}, {0.012 * size:.4f}, segs=12, axis=y, z0=0, at=(0,0,0)) | smooth(angle=70) | {mat("nhuy_m", (0.95, 0.50, 0.12), 0.8)} | group("{g}")')
    return "\n".join(o)


# ======================================================================= rice ear v2 (owner flagged ripe grains: facets, kinked stalks, sparse beads)
def kit_bong_lua_chin(grain=(0.93, 0.76, 0.30), gs=1.0, n=12, L=1.0, hook=False, emis=0.0, ns=9):
    """Rice ear v2 (pivot at the stalk base): round 8-sided rachis along a smooth bezier (16 segments) that droops in one arc; a dense chain of ns stations x 4 rows
    (+0/90/180/270 degrees with jitter) of smooth spindle grains (9-point profile, 12 sides, 2.5 : 1), spacing about 0.8 x grain length so neighbours overlap,
    size tapering 1.0 -> 0.65 toward the tip, each grain tilted 20-30 degrees outward and pointing toward the tip. gs scales the grain, n is ignored."""
    g = "kit_bong_lua_chin"
    p0, p1, p2, p3 = (0, 0, 0), (0, 0.006 * L, 0.090 * L), (0, 0.050 * L, 0.150 * L), (0, 0.105 * L, 0.105 * L)
    if hook:      # chunky panicle: short peduncle, tight arc (radius ~0.07), tip hangs down
        p0, p1, p2, p3 = (0, 0, 0), (0, 0.002 * L, 0.075 * L), (0, 0.075 * L, 0.115 * L), (0, 0.105 * L, 0.020 * L)
    rr = 0.0020
    sec = "[" + ",".join("(%.5f,%.5f)" % (rr * math.cos(2 * math.pi * k / 8), rr * math.sin(2 * math.pi * k / 8)) for k in range(8)) + "]"
    o = ["# kit_bong_lua_chin v2: bong lua cuong tron 8 canh cong mem, chuoi hat thoi 4 hang."]
    o.append(f'cuong = sweep({sec}, bezier([{p0},{p1},{p2},{p3}], segs=16), scale_end=0.55) | smooth(angle=70) | {mat("cuong", (0.78, 0.74, 0.40), 0.8)} | group("{g}")')
    pos, rot, sc = [], [], []
    N = 200
    cur = [bez(p0, p1, p2, p3, k / N) for k in range(N + 1)]
    cum = [0.0]
    for k in range(N):
        cum.append(cum[-1] + math.dist(cur[k], cur[k + 1]))
    total = cum[-1]
    region = total * 0.62          # grain-bearing length at the drooping end
    for s in range(ns):
        sd = total - region + region * (s + 0.4) / ns
        k = max(1, min(N - 1, next(j for j, c in enumerate(cum) if c >= sd)))
        pt = cur[k]; nt = cur[min(N, k + 2)]; pv = cur[max(0, k - 2)]
        ang = math.degrees(math.atan2(nt[1] - pv[1], nt[2] - pv[2]))
        size = (1.0 - 0.30 * s / max(1, ns - 1)) * gs
        for row in range(4):
            jit = (h(s * 4 + row, 61) - 0.5) * 16
            tilt = 25 + (h(s * 4 + row, 62) - 0.5) * 10
            off = 0.0034 * size
            if row == 0:
                rt = (-ang, tilt + jit * 0.3, 0); p = (off, pt[1], pt[2])
            elif row == 1:
                rt = (-ang, -(tilt + jit * 0.3), 0); p = (-off, pt[1], pt[2])
            elif row == 2:
                rt = (-ang + tilt + jit * 0.3, 0, 0); p = (0, pt[1], pt[2] + off)
            else:
                rt = (-ang - (tilt + jit * 0.3), 0, 0); p = (0, pt[1], pt[2] - off)
            pos.append(p); rot.append(rt); sc.append((size * (0.92 + 0.16 * h(s * 4 + row, 63)),) * 3)
    prof = [(0, 0), (0.35, 0.06), (0.70, 0.18), (0.93, 0.35), (1.0, 0.52), (0.92, 0.70), (0.70, 0.85), (0.38, 0.96), (0, 1.0)]
    o.append(f'_hat = revolve([{",".join("(%.2f,%.2f)" % p for p in prof)}], segs=8) | scale(0.0025, 0.0025, 0.0115) | smooth(angle=60) | {mat("chin", grain, 0.88, emis=emis)}')
    o.append(f'hat = inst(_hat, at={lst(pos)}, rot={lst(rot)}, scale={lst(sc)}, group="{g}")')
    return "\n".join(o)


def kit_dat_bac(x0=-0.30, x1=0.67, y0=-0.640, y1=0.555, xr=0.640, base_h=0.160, soil=(0.80, 0.66, 0.52), soil_d=(0.80, 0.66, 0.52),
                rw=0.070, rh=0.045):
    """Outer earth bank of the lv2 channel (orchestrator r3 spec): ONE rounded soil base under the L footprint (vertical edges r 0.04, top edges r 0.02), plus
    an outer half-ellipse ridge (9-point profile, width rw, height rh) running along the front and the right side, sitting on the base top. The ridge's outer
    side lines up with the base side face (no ledge). The ridge top carries the moss. Front strip: x x0..x1 at y y0 (centre of the ridge); right strip: y y0..y1
    at x xr. Model units, Z up."""
    g = "kit_dat_bac"
    o = ["# kit_dat_bac: mot khoi dat nen bo tron + song dat nua elip chay doc mep ngoai."]
    wf = rw + 0.100          # base strip width = ridge + channel
    # base strips (outer face flush with the ridge's outer side)
    fy = y0 - rw / 2 + wf / 2
    rx = xr + rw / 2 - wf / 2
    lf = x1 - x0 + rw
    ll = y1 - y0 + rw
    for nm_, (cx, cy, sx, sy) in (("f", ((x0 + x1) / 2, fy, lf, wf)), ("r", (rx, (y0 + y1) / 2, wf, ll))):
        for L_ in range(3):
            hz = base_h / 3
            tone = (soil[0] + 0.04 * (1 - L_), soil[1] + 0.035 * (1 - L_), soil[2] + 0.03 * (1 - L_))
            top = "| bevel(top_rim, 0.02, segs=6) " if L_ == 2 else ""
            o.append(f'base_{nm_}{L_} = box({sx:.3f}, {sy:.3f}, {hz:.4f}, z0={hz * L_:.4f}, at=({cx:.3f}, {cy:.3f}, 0)) | bevel(vertical, 0.06, segs=10) {top}| smooth(angle=55) | {mat("dat_nen%d" % L_, tone, 0.95)} | group("{g}")')
    pts = []
    for t in range(9):
        a = math.pi * t / 8
        pts.append((rh * math.sin(a), (rw / 2) * math.cos(a)))      # (height, width) -> after rotation: z, y
    poly = "[" + ",".join("(%.4f,%.4f)" % p for p in pts) + "]"
    L1 = (xr - rw / 2) - (x0 - rw / 2)
    o.append(f'bac_f = extrude2d({poly}, 0, {L1:.3f}) | rot(0, -90, 0) | move({xr - rw / 2:.3f}, {y0:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac", (0.70, 0.72, 0.42), 0.95)} | group("{g}")')
    L2 = (y1 + rw / 2) - (y0 + rw / 2)
    o.append(f'bac_r = extrude2d({poly}, 0, {L2:.3f}) | rot(0, -90, 0) | rot(0, 0, 90) | move({xr:.3f}, {y1:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac2", (0.66, 0.68, 0.39), 0.95)} | group("{g}")')
    # corner dome + end connectors so the ridge turns the corner continuously and runs into the main wall foot (no exposed caps)
    pr = "[" + ",".join("(%.4f,%.4f)" % p for p in [(0, 0)] + [((rw / 2) * math.cos(math.pi / 2 * t_ / 12), rh * math.sin(math.pi / 2 * t_ / 12)) for t_ in range(0, 13)]) + "]"
    o.append(f'bac_dome = revolve({pr}, segs=24) | move({xr:.3f}, {y0:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac", (0.70, 0.72, 0.42), 0.95)} | group("{g}")')
    o.append(f'bac_dome3 = revolve({pr}, segs=24) | scale(1, 1, 0.55) | move({xr:.3f}, {y1:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac2", (0.66, 0.68, 0.39), 0.95)} | group("{g}")')
    o.append(f'bac_dome2 = revolve({pr}, segs=24) | move({x0 - rw / 2 + rw / 2:.3f}, {y0:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac", (0.70, 0.72, 0.42), 0.95)} | group("{g}")')
    Lc = (-0.50) - y0
    o.append(f'bac_conn = extrude2d({poly}, 0, {Lc + 0.04:.3f}) | rot(0, -90, 0) | rot(0, 0, 90) | move({x0:.3f}, {-0.46:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac", (0.70, 0.72, 0.42), 0.95)} | group("{g}")')
    Lc2 = xr - 0.50
    o.append(f'bac_conn2 = extrude2d({poly}, 0, {Lc2 + 0.04:.3f}) | rot(0, -90, 0) | move({xr:.3f}, {y1 + 0.0:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac2", (0.66, 0.68, 0.39), 0.95)} | group("{g}")')
    # soil faces: strata bands + scattered pebbles on the outer faces (lv1 lower-wall treatment, smaller scale)
    pp, pr_, ps = [], [], []
    for i_ in range(40):
        zz = 0.012 + 0.04 * h(i_, 12)
        if i_ % 2 == 0:
            pp.append((x0 + (x1 - x0) * h(i_, 11), y0 - rw / 2 + 0.001, zz))
        else:
            pp.append((xr + rw / 2 - 0.001, y0 + (y1 - y0) * h(i_, 13), zz))
        pr_.append((0, 0, 360 * h(i_, 15))); ps.append((0.010 + 0.012 * h(i_, 16), 0.008 + 0.010 * h(i_, 17), 0.0022 + 0.002 * h(i_, 18)))
    o.append(f'_peb = revolve([(0,0),(0.9,0.1),(1.0,0.4),(0.8,0.8),(0,1.0)], segs=14) | smooth(angle=60) | {mat("soi_bac", (soil[0] - 0.05, soil[1] - 0.05, soil[2] - 0.04), 0.95)}')
    o.append(f'peb = inst(_peb, at={"[" + ",".join("(%.3f,%.3f,%.3f)" % p for p in pp) + "]"}, rot={"[" + ",".join("(%.1f,%.1f,%.1f)" % p for p in pr_) + "]"}, scale={"[" + ",".join("(%.4f,%.4f,%.4f)" % p for p in ps) + "]"}, group="{g}")')
    return "\n".join(o)


# ---- giàn mướp r6 overrides (orchestrator): olive blade #8FAE4C lit / #5E7A2E shade, dark subtle veins, smooth light-green gourds with 7 shallow ribs
LEAF_M = [(0.62, 0.72, 0.34), (0.50, 0.60, 0.27)]
LEAF_UNDER = (0.62, 0.72, 0.36)
VEIN_C = (0.47, 0.58, 0.25)
LUFFA_C = (0.50, 0.63, 0.29); LUFFA_D = (0.45, 0.57, 0.26)
BAM = (0.80, 0.70, 0.50)


# ---- giàn mướp r8 overrides
LEAF_M = [(0.66, 0.74, 0.48), (0.56, 0.63, 0.40)]
LEAF_UNDER = (0.62, 0.70, 0.44)
VEIN_C = (0.58, 0.68, 0.32)
LUFFA_C = (0.66, 0.76, 0.48); LUFFA_D = (0.62, 0.72, 0.44)


def kit_hoa_muop(size=1.0):
    """Loofah flower v5 facing +y: smooth funnel throat, five cupped round petals (16-point ellipse outline, 16-segment sweep, smooth normals), a bright yellow petal
    material plus an orange inner disc, small round centre. d about 0.05 * size."""
    g = "kit_hoa_muop"
    prof = "[" + ",".join("(%.5f,%.5f)" % (0.0165 * math.cos(2 * math.pi * t_ / 16), 0.0040 * math.sin(2 * math.pi * t_ / 16) + 0.0032) for t_ in range(16)) + "]"
    o = ["# kit_hoa_muop v5: hoa muop 5 canh tron long chao, tam cam."]
    o.append(f'hong = revolve([(0,0),(0.0050,0),(0.0085,0.008),(0.0105,0.016),(0.0090,0.019),(0.0045,0.011),(0,0.004)], segs=24) | scale({size},{size},{size}) | rot(-90, 0, 0) | smooth(angle=85) | {mat("hoa_m", FLOWER_C, 0.7)} | group("{g}")')
    for q in range(5):
        a = 72 * q
        o.append(f'canh{q} = sweep({prof}, bezier([(0,0,0),(0,0.006,0.010),(0,0.015,0.020),(0,0.026,0.024)], segs=16), scale_end=0.62) | scale({size},{size},{size}) | rot(-78, 0, 0) | rot(0, {a}, 0) | move(0, 0.014 * {size}, 0) | smooth(angle=88) | {mat("hoa_m", FLOWER_C, 0.7)} | group("{g}")')
    o.append(f'tam = revolve([(0,0),(0.0085,0),(0.0080,0.0025),(0.0040,0.0045),(0,0.0050)], segs=16) | scale({size},{size},{size}) | rot(-90, 0, 0) | move(0, 0.013 * {size}, 0) | smooth(angle=85) | {mat("nhuy_m", (0.98, 0.58, 0.14), 0.8)} | group("{g}")')
    return "\n".join(o)
