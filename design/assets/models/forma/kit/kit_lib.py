"""Kit library for Forma models (Lang May). Each function returns Forma-Pipe text for one component, built at the origin
(pivot = ground contact, Z-up, 1 unit = 1 m). Forma has no `load`, so assemblies are produced by importing these functions
and wrapping the text with `place()` (moves/rotates every part) instead of re-modelling. Deterministic (hash noise).
Palette from design/art/forma-style-guide.md s3, brightened where ACES darkens.
COLOURS ARE PLAIN sRGB (concept hex / 255): mat() passes them to Forma unchanged and Forma converts sRGB to linear once on export.
(Before 2026-12-05 mat() also applied x ** 2.2, a double conversion; every literal was converted by c ** 2.2 so the look is unchanged. D-026 era.)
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


def shade(c, d0, d1=None, d2=None):
    """Darken an sRGB colour by (d0, d1, d2) measured in sRGB steps: returns the sRGB of (c_srgb - d)."""
    d = (d0, d0 if d1 is None else d1, d0 if d2 is None else d2)
    return tuple(max(0.0, v ** (1 / 2.2) - dd) ** 2.2 for v, dd in zip(c, d))


def mat(name, c, rough=0.85, alpha=None, emis=0.0):
    """Colours are plain sRGB (the concept hex, as 0-1 floats). Forma converts sRGB to linear itself on export, so nothing is converted here."""
    a = f", alpha={alpha}" if alpha is not None else ""
    if emis:
        a += f", emissive={rgb(tuple(v * emis for v in c))}"
    return f'mat("{name}", color={rgb(c)}, roughness={rough}{a})'


DAT = (0.579, 0.218, 0.066); DAT2 = (0.428, 0.156, 0.047); DAT3 = (0.718, 0.302, 0.087)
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
LEAF_COL = [(0.237, 0.375, 0.061), (0.349, 0.646, 0.071), (0.456, 0.755, 0.082), (0.579, 0.832, 0.099), (0.681, 0.893, 0.133)]   # R as #29, tip #C8E060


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
    g = 1 / 2.2     # interpolate in the encoding the gradient was authored in, so the approved look is unchanged
    return tuple((LEAF_COL[i][c] ** g + (LEAF_COL[i + 1][c] ** g - LEAF_COL[i][c] ** g) * f) ** 2.2 for c in range(3))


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
        for pi, pl_ in enumerate(placements):
            tx, ty, tz, th = pl_[:4]; fz_ = pl_[4] if len(pl_) > 4 else 1.0
            c_, s2 = math.cos(math.radians(th)), math.sin(math.radians(th))
            for i, s_ in rows:
                px_, py_ = 0.004 * math.cos(math.radians(s_[1])), 0.004 * math.sin(math.radians(s_[1]))
                pos.append((px_ * c_ - py_ * s2 + tx, px_ * s2 + py_ * c_ + ty, tz))
                rot.append((-s_[2], 0, s_[1] + 90 + th))
                sc.append((CLUMP_SCALE * fz_ * s_[3] * (0.95 + 0.1 * h(i + pi * 7 + len(name), 3)),) * 3)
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
    path = "bezier([(0,0,0),(0,0.025,0.04),(0,0.075,0.062),(0,0.140,0.045)], segs=12)"
    return [f'_{name} = sweep([(0.030,0),(0.015,0.0075),(0,0.009),(-0.015,0.0075),(-0.030,0),(0,-0.003)], {path}, scale_end=0.15) | smooth(angle=85) | {mat("frond", FROND, 0.85)}',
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
CORE = (0.148, 0.049, 0.016)
CROWN = (0.400, 0.145, 0.041)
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
    o.append(f'bun = box({size}, {size}, 0.02, z0=0) | bevel(vertical, 0.05, segs=3) | smooth(angle=85) | {mat("bun", (0.442, 0.258, 0.099), 1.0)} | group("{g}")')
    mp = [((h(i, 1) - 0.5) * size * 0.85, (h(i, 2) - 0.5) * size * 0.85, 0.018) for i in range(18)]
    ms = [(0.06 + 0.05 * h(i, 3), 0.05 + 0.04 * h(i, 4), 0.010 + 0.006 * h(i, 5)) for i in range(18)]
    o.append(f'_mo = revolve([(0,0),(1.0,0.2),(0.8,0.7),(0,1.0)], segs=24) | smooth(angle=85) | {mat("bun2", (0.456, 0.290, 0.126), 1.0)}')
    o.append(f'mo = inst(_mo, at={lst(mp)}, scale={lst(ms)}, group="{g}")')
    sp = [((h(i, 31) - 0.5) * size * 0.9, (h(i, 32) - 0.5) * size * 0.9, 0.019) for i in range(48)]
    ss = [(0.006 + 0.016 * h(i, 33), 0.005 + 0.010 * h(i, 35), 0.004 + 0.007 * h(i, 34)) for i in range(48)]
    o.append(f'_sj = revolve([(0,0),(0.9,0.2),(1.0,0.6),(0.5,0.95),(0,1.0)], segs=16) | smooth(angle=60) | {mat("soi", (0.516, 0.325, 0.141), 0.9)}')
    o.append(f'soi = inst(_sj, at={lst(sp)}, scale={lst(ss)}, group="{g}")')
    hs = size / 2
    wet = f"{mat('bunuot', (0.148, 0.056, 0.022), 1.0)}"
    o.append(f'uot1 = box({size}, 0.045, 0.006, z0=0.019, at=(0, {-hs + 0.0225}, 0)) | {wet} | group("{g}")')
    o.append(f'uot2 = box({size}, 0.045, 0.006, z0=0.019, at=(0, {hs - 0.0225}, 0)) | {wet} | group("{g}")')
    o.append(f'uot3 = box(0.045, {size - 0.09}, 0.006, z0=0.019, at=({-hs + 0.0225}, 0, 0)) | {wet} | group("{g}")')
    o.append(f'uot4 = box(0.045, {size - 0.09}, 0.006, z0=0.019, at=({hs - 0.0225}, 0, 0)) | {wet} | group("{g}")')
    o.append(f'nuoc = box({size}, {size}, 0.004, z0=0.070) | {mat("nuoc", (0.340, 0.585, 0.639), 0.05, 0.50)} | group("{g}")')
    return "\n".join(o)


def kit_reu_tham():
    """Moss carpet patch 0.2 x 0.14 (standalone)."""
    g = "kit_reu_tham"
    o = ["# kit_reu_tham: mang reu tham xu 0.2 x 0.14."]
    o.append(f'base = box(0.20, 0.14, 0.03, z0=0) | bevel(all, 0.014, segs=3) | smooth(angle=85) | {mat("noc", (0.400, 0.145, 0.041), 0.95)} | group("{g}")')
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
    o.append(f'_bl = sweep([(0.016,0),(0.008,0.0056),(0,0.007),(-0.008,0.0056),(-0.016,0),(0,-0.003)], bezier([(0,0,0),(0,0.006,0.035),(0,0.025,0.065),(0,0.060,0.075)], segs=10), scale_end=0.22) | smooth(angle=85) | {mat("co", (0.218, 0.547, 0.052), 0.85)}')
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
    o.append(f'_st = sweep([(0.004,0),(0.0028,0.0028),(0,0.004),(-0.0028,0.0028),(-0.004,0),(-0.0028,-0.0028),(0,-0.004),(0.0028,-0.0028)], bezier([(0,0,0),(0,0.002,0.015),(0,0.008,0.030),(0,0.016,0.040)], segs=8), scale_end=0.9) | smooth(angle=85) | {mat("cuong", (0.106, 0.279, 0.029), 0.85)}')
    o.append(f'st = inst(_st, at={lst([(0, 0, 0)] * 4)}, rot={lst([(-(40 + 14 * h(b, 16)) * 0.0, 0, 360 * (b + 0.35 * h(b, 15)) / 4) for b in range(4)])}, group="{g}")')
    # oval leaf with a V fold (vein): wide in the middle, round ends
    path = "bezier([(0,0,0),(0,0.006,0.026),(0,0.026,0.052),(0,0.062,0.060)], segs=12)"
    o.append(f'_lt1 = sweep([(0.012,0),(0.006,0.004),(0,0.005),(-0.006,0.004),(-0.012,0),(0,0.002)], {path}, scale_end=2.4) | smooth(angle=85) | {mat("lato", (0.148, 0.442, 0.039), 0.85)}')
    o.append(f'lt = inst(_lt1, at={lst([(p[0], p[1], 0.036) for p in pos])}, rot={lst(rot)}, scale={lst(sc)}, group="{g}")')
    return "\n".join(o)




def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


CHIN = (0.886, 0.698, 0.227)


def kit_coc_tre(height=0.30):
    """Bamboo stake: thick round-top post with two swollen nodes and a straw twine band (standalone)."""
    g = "kit_coc_tre"
    TRE_ = (0.680, 0.459, 0.145); DOT_ = (0.456, 0.258, 0.061); ROM_ = (0.813, 0.548, 0.145)
    o = ["# kit_coc_tre: coc tre dau bo tron, 2 dot phong va day buoc."]
    o.append(f'coc = cyl(0.015, {height}, segs=10, z0=0) | smooth(angle=85) | {mat("tre", TRE_, 0.7)} | group("{g}")')
    for i, zz in enumerate((0.07 * height / 0.30, 0.17 * height / 0.30)):
        o.append(f'dot{i} = cyl(0.019, 0.018, segs=10, z0={zz:.3f}) | smooth(angle=85) | {mat("tre_dot", DOT_, 0.7)} | group("{g}")')
    for q_, fz in enumerate((0.70, 0.77, 0.84)):
        o.append(f'day{q_} = cyl(0.020, 0.009, segs=10, z0={height * fz - 0.010:.3f}) | smooth(angle=85) | {mat("day", ROM_, 0.9)} | group("{g}")')
    return "\n".join(o)


# ======================================================================= lv2/lv3 props (bamboo, straw)
TRE_C = (0.680, 0.459, 0.145); TRE_D = (0.456, 0.258, 0.061)
ROM_C = (0.813, 0.548, 0.145); ROM_D = (0.780, 0.620, 0.320)


def _straw_strands(name, g, pts, rots, scs, col=ROM_C, length=0.05, droop=True):
    """Instanced straw strands (soft pointed blades), drooping outward and down when droop else upright."""
    path = (f"bezier([(0,0,0),(0,0.008,0.002),(0,0.016,-0.012),(0,0.020,-{length:.3f})], segs=8)" if droop
            else f"bezier([(0,0,0),(0,0.002,{length * 0.4:.3f}),(0,0.006,{length * 0.8:.3f}),(0,0.012,{length:.3f})], segs=8)")
    return [f'_{name} = sweep([(0.0075,0),(0.0038,0.0036),(0,0.0045),(-0.0038,0.0036),(-0.0075,0),(0,-0.0010)], {path}, scale_end=0.15) | smooth(angle=85) | {mat("rom", col, 0.9)}',
            f'{name} = inst(_{name}, at={lst(pts)}, rot={lst(rots)}, scale={lst(scs)}, group="{g}")']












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










# ======================================================================= props v3 (orchestrator #34 feedback)
THATCH = (0.851, 0.690, 0.376); THATCH_D = (0.690, 0.533, 0.251)     # #D9B060 / #B08840
HEAP_L = (0.878, 0.722, 0.376); HEAP_Dk = (0.784, 0.596, 0.282)       # #E0B860 / #C89848










# ======================================================================= props v4 (orchestrator #35 feedback)
THATCH_A = (0.851, 0.690, 0.376); THATCH_B = (0.812, 0.647, 0.333)     # #D9B060 / #CFA555








# ======================================================================= props v5 (orchestrator review r1, D-023)
def hcyl(r, L, axis, x, y, z, segs=8):
    """Horizontal cylinder (axis x or y) centred at (x, y, z). Forma ignores the z of `at` for a horizontal cyl and uses z0 as the lowest point,
    so z0 must be z - r. Always use this helper for horizontal cylinders."""
    return f"cyl({r}, {L}, segs={segs}, axis={axis}, z0={z - r:.4f}, at=({x:.4f}, {y:.4f}, 0))"


POST_C = (0.612, 0.456, 0.218)          # bamboo, desaturated 25 % (orchestrator r3)
ROPE = (0.456, 0.302, 0.119)
THATCH_A = (0.755, 0.547, 0.237); THATCH_B = (0.612, 0.428, 0.181)   # straw lit / shade (orchestrator r2 colour table)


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
    o.append(f'deck = box(0.176, 0.128, 0.010, z0=0.050) | bevel(all, 0.002, segs=2) | smooth(angle=70) | {mat("san", (0.755, 0.485, 0.148), 0.9)} | group("{g}")')
    for i in range(12):
        y = -0.0605 + 0.0110 * i
        o.append(f'dx{i} = box(0.170, 0.0092, 0.003, z0=0.0595, at=(0, {y:.4f}, 0)) | smooth(angle=70) | {mat("san%d" % (i % 2), (0.832, 0.563, 0.173) if i % 2 == 0 else (0.718, 0.456, 0.119), 0.9)} | group("{g}")')
    for i in range(16):
        x = -0.0835 + 0.0112 * i
        o.append(f'dy{i} = box(0.0094, 0.122, 0.0025, z0=0.0625, at=({x:.4f}, 0, 0)) | smooth(angle=70) | {mat("sany%d" % (i % 2), (0.681, 0.428, 0.119) if i % 2 == 0 else (0.793, 0.531, 0.156), 0.9)} | group("{g}")')
    for j, y in enumerate((-0.066, 0.066)):
        o.append(f'rx{j} = {hcyl(0.0045, 0.182, "x", 0, y, 0.0675)} | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    for j, x in enumerate((-0.090, 0.090)):
        o.append(f'ry{j} = {hcyl(0.0045, 0.136, "y", x, 0, 0.0675)} | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    for i, (lx, ly) in enumerate(((-0.082, -0.058), (0.082, -0.058), (-0.082, 0.058), (0.082, 0.058))):
        o.append(f'chan{i} = cyl(0.0075, 0.050, segs=8, z0=0, at=({lx}, {ly}, 0)) | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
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
            o.append(f'mai{side}{k} = extrude2d({poly}, 0, 0.018) | rot({rotx}, 0, 0) | move(0, {yy:.4f}, {zz:.4f}) | {mat("mairom", col, 0.95)} | group("{g}")')
    for side, sg in (("a", -1), ("b", 1)):
        k = NL - 1
        s_ = -0.0153 + k * 0.0185
        off = (NL - 1 - k) * 0.004 + 0.006
        ye = sg * (s_ * ca + sa * off) + sg * 0.040 * ca; ze = rz - s_ * sa + ca * off - 0.040 * sa
        pts, rots, scs = [], [], []
        for i in range(130):
            pts.append((-0.144 + 0.288 * (i + 0.5 * h(i, 61)) / 130, ye, ze - 0.004))
            rots.append((0, 0, 0 if sg > 0 else 180)); scs.append((0.9 + 0.6 * h(i + 7 * (1 if sg > 0 else 2), 62),) * 3)
        o += _straw_strands("eave" + side, g, pts, rots, scs, THATCH_A if side == "a" else THATCH_B, 0.058)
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
    TONE = [(0.612, 0.401, 0.119), (0.579, 0.381, 0.112)]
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
    HL, HD = (0.793, 0.516, 0.148), (0.755, 0.485, 0.148)
    o.append(f'core = revolve([(0,-0.040),(0.090,-0.040),(0.092,0),(0.095,0.060),(0.084,0.120),(0.058,0.180),(0.030,0.240),(0,0.240)], segs=16) | smooth(angle=70) | {mat("romcore", (0.612, 0.375, 0.093), 0.95)} | group("{g}")')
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


def kit_dong_rom():
    """Tall layered haystack ~0.34 tall (about the hut ridge height), base width ~0.52 x height: 4 stepped tiers, each a tapering cone with a double
    drooping straw fringe over its lower edge, a tied rope band on the shoulder and a top knot of upright straw. Pivot at the ground."""
    g = "kit_dong_rom"
    o = ["# kit_dong_rom: dong rom cao 4 tang bac thang, tua rom rui moi tang, day buoc vai, nut buoc tren dinh."]
    o.append(f'coc = cyl(0.013, 0.36, segs=8, z0=0) | smooth(angle=85) | {mat("tre", POST_C, 0.7)} | group("{g}")')
    HL, HD = (0.793, 0.516, 0.148), (0.755, 0.485, 0.148)
    o.append(f'core = revolve([(0,-0.040),(0.082,-0.040),(0.084,0),(0.086,0.070),(0.074,0.150),(0.052,0.230),(0.030,0.290),(0.016,0.318),(0,0.318)], segs=16) | smooth(angle=70) | {mat("romcore", (0.612, 0.375, 0.093), 0.95)} | group("{g}")')
    bounds = [(0.000, 0.082), (0.075, 0.094), (0.150, 0.084), (0.225, 0.062), (0.290, 0.030)]
    for t in range(4):
        (z0_, r0), (z1_, r1) = bounds[t], bounds[t + 1]
        o.append(f'tang{t} = cone({r0}, {r1}, {z1_ - z0_:.3f}, segs=14, z0={z0_:.3f}) | smooth(angle=70) | {mat("romtang", HD if t % 2 else HL, 0.95)} | group("{g}")')
        for layer in range(2):
            pts, rots, scs = [], [], []
            n = 52 - 6 * t
            for i in range(n):
                a = 360 * (i + 0.5 * h(t * 80 + layer * 40 + i, 1)) / n
                rr_ = r1 + 0.004 + layer * 0.004
                pts.append((rr_ * math.cos(math.radians(a)), rr_ * math.sin(math.radians(a)), z1_ - layer * 0.016))
                rots.append((0, 0, a - 90)); scs.append((0.65 + 0.45 * h(t * 80 + layer * 40 + i, 2),) * 3)
            o += _straw_strands(f"str{t}{layer}", g, pts, rots, scs, HL if (t + layer) % 2 == 0 else HD, 0.100 - 0.012 * t)
    zt = 0.300
    pts, rots, scs = [], [], []
    for i in range(20):
        a = 360 * i / 20
        pts.append((0.004 * math.cos(math.radians(a)), 0.004 * math.sin(math.radians(a)), zt))
        rots.append((-(10 + 20 * h(i, 3)), 0, a + 90)); scs.append((1.7,) * 3)
    o += _straw_strands("tuft", g, pts, rots, scs, HL, 0.050, droop=False)
    o.append(f'buoc = cyl(0.023, 0.010, segs=12, z0={zt + 0.004:.3f}) | smooth(angle=70) | {mat("day", ROPE, 0.9)} | group("{g}")')
    return "\n".join(o)


def kit_bu_nhin():
    """Scarecrow v6 (pivot at the pole foot). Top to bottom: nón lá hat (pointed, d 0.116) -> visible straw head bundle -> neck tie -> bulging torso (widest at mid,
    1.3x neck) -> waist tie -> flared strand skirt -> bare pole. One horizontal bamboo cross-bar under the neck with rope rings and a broom-head fan of straw
    strands at each end (cone half-angle 20-25 degrees, only outward along the bar axis)."""
    g = "kit_bu_nhin"
    STR = (0.774, 0.547, 0.181)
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
    o.append(f'non = cone(0.058, 0.002, 0.036, segs=24, z0=0) | smooth(angle=60) | {hat} | {mat("non", (0.813, 0.699, 0.428), 0.95)} | group("{g}")')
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
LUFFA_C = (0.58, 0.66, 0.32); LUFFA_D = (0.48, 0.56, 0.26); FLOWER_C = (1.000, 0.612, 0.047); VINE_C = (0.181, 0.258, 0.036)














# ======================================================================= giàn mướp kit v2 (D-024: real 3D shape, no flat cards)
LEAF_M = [(0.74, 0.80, 0.48), (0.60, 0.66, 0.38)]      # muted: concept leaf mean #727D3D
VEIN_C = (0.78, 0.84, 0.52)
BAM = (0.78, 0.66, 0.46); BAM_D = (0.66, 0.54, 0.36); ROPE_M = (0.485, 0.325, 0.148)


def helix_pts(r, z0, z1, turns, n_per_turn=14, phase=0.0, taper=0.0):
    """Points of a helix around +z (radius r, from z0 to z1)."""
    n = max(4, int(turns * n_per_turn))
    return [((r - taper * i / n) * math.cos(phase + 2 * math.pi * turns * i / n), (r - taper * i / n) * math.sin(phase + 2 * math.pi * turns * i / n), z0 + (z1 - z0) * i / n) for i in range(n + 1)]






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








def kit_day_leo(pts, r=0.0035):
    """Climbing vine stem: a thin tube along the given (x, y, z) points."""
    g = "kit_day_leo"
    return f'# kit_day_leo: day leo\nday_leo = tube([{",".join("(%.4f,%.4f,%.4f)" % p for p in pts)}], r={r}) | {mat("vine_m", VINE_C, 0.8)} | group("{g}")'


# ======================================================================= giàn mướp kit v3 (D-025: every triangle buys visible shape fidelity)
LEAF_M = [(0.66, 0.72, 0.40), (0.54, 0.60, 0.32)]          # olive top tones (concept mean #727D3D)
LEAF_UNDER = (0.72, 0.78, 0.46)                             # underside, lighter (#9AA85A)
VEIN_C = (0.72, 0.78, 0.40)
BAM = (0.612, 0.456, 0.218); BAM_D = (0.70, 0.62, 0.42); ROPE_M = (0.485, 0.325, 0.148)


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
    o.append(f'tip = revolve([(0,0),(0.0060,0.0),(0.0070,-0.0040),(0.0035,-0.0130),(0.0012,-0.0190),(0,-0.0200)], segs=7) | scale(1.6, 1.6, 1.6) | move(0, 0, {-length - 0.002:.4f}) | smooth(angle=70) | {mat("hoa_kho", (0.349, 0.181, 0.029), 0.9)} | group("{g}")')
    return "\n".join(o)




# ======================================================================= rice ear v2 (owner flagged ripe grains: facets, kinked stalks, sparse beads)
def kit_bong_lua_chin(grain=(0.852, 0.547, 0.071), gs=1.0, n=12, L=1.0, hook=False, emis=0.0, ns=9):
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
    o.append(f'cuong = sweep({sec}, bezier([{p0},{p1},{p2},{p3}], segs=16), scale_end=0.55) | smooth(angle=70) | {mat("cuong", (0.579, 0.516, 0.133), 0.8)} | group("{g}")')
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


def kit_dat_bac(x0=-0.30, x1=0.67, y0=-0.640, y1=0.555, xr=0.640, base_h=0.160, soil=(0.612, 0.401, 0.237), soil_d=(0.612, 0.401, 0.237),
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
            tone = shade(soil, -0.04 * (1 - L_), -0.035 * (1 - L_), -0.03 * (1 - L_))
            top = "| bevel(top_rim, 0.02, segs=6) " if L_ == 2 else ""
            o.append(f'base_{nm_}{L_} = box({sx:.3f}, {sy:.3f}, {hz:.4f}, z0={hz * L_:.4f}, at=({cx:.3f}, {cy:.3f}, 0)) | bevel(vertical, 0.06, segs=10) {top}| smooth(angle=55) | {mat("dat_nen%d" % L_, tone, 0.95)} | group("{g}")')
    pts = []
    for t in range(9):
        a = math.pi * t / 8
        pts.append((rh * math.sin(a), (rw / 2) * math.cos(a)))      # (height, width) -> after rotation: z, y
    poly = "[" + ",".join("(%.4f,%.4f)" % p for p in pts) + "]"
    L1 = (xr - rw / 2) - (x0 - rw / 2)
    o.append(f'bac_f = extrude2d({poly}, 0, {L1:.3f}) | rot(0, -90, 0) | move({xr - rw / 2:.3f}, {y0:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac", (0.456, 0.485, 0.148), 0.95)} | group("{g}")')
    L2 = (y1 + rw / 2) - (y0 + rw / 2)
    o.append(f'bac_r = extrude2d({poly}, 0, {L2:.3f}) | rot(0, -90, 0) | rot(0, 0, 90) | move({xr:.3f}, {y1:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac2", (0.401, 0.428, 0.126), 0.95)} | group("{g}")')
    # corner dome + end connectors so the ridge turns the corner continuously and runs into the main wall foot (no exposed caps)
    pr = "[" + ",".join("(%.4f,%.4f)" % p for p in [(0, 0)] + [((rw / 2) * math.cos(math.pi / 2 * t_ / 12), rh * math.sin(math.pi / 2 * t_ / 12)) for t_ in range(0, 13)]) + "]"
    o.append(f'bac_dome = revolve({pr}, segs=24) | move({xr:.3f}, {y0:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac", (0.456, 0.485, 0.148), 0.95)} | group("{g}")')
    o.append(f'bac_dome3 = revolve({pr}, segs=24) | scale(1, 1, 0.55) | move({xr:.3f}, {y1:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac2", (0.401, 0.428, 0.126), 0.95)} | group("{g}")')
    o.append(f'bac_dome2 = revolve({pr}, segs=24) | move({x0 - rw / 2 + rw / 2:.3f}, {y0:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac", (0.456, 0.485, 0.148), 0.95)} | group("{g}")')
    Lc = (-0.50) - y0
    o.append(f'bac_conn = extrude2d({poly}, 0, {Lc + 0.04:.3f}) | rot(0, -90, 0) | rot(0, 0, 90) | move({x0:.3f}, {-0.46:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac", (0.456, 0.485, 0.148), 0.95)} | group("{g}")')
    Lc2 = xr - 0.50
    o.append(f'bac_conn2 = extrude2d({poly}, 0, {Lc2 + 0.04:.3f}) | rot(0, -90, 0) | move({xr:.3f}, {y1 + 0.0:.3f}, {base_h}) | smooth(angle=60) | {mat("dat_bac2", (0.401, 0.428, 0.126), 0.95)} | group("{g}")')
    # soil faces: strata bands + scattered pebbles on the outer faces (lv1 lower-wall treatment, smaller scale)
    pp, pr_, ps = [], [], []
    for i_ in range(40):
        zz = 0.012 + 0.04 * h(i_, 12)
        if i_ % 2 == 0:
            pp.append((x0 + (x1 - x0) * h(i_, 11), y0 - rw / 2 + 0.001, zz))
        else:
            pp.append((xr + rw / 2 - 0.001, y0 + (y1 - y0) * h(i_, 13), zz))
        pr_.append((0, 0, 360 * h(i_, 15))); ps.append((0.010 + 0.012 * h(i_, 16), 0.008 + 0.010 * h(i_, 17), 0.0022 + 0.002 * h(i_, 18)))
    o.append(f'_peb = revolve([(0,0),(0.9,0.1),(1.0,0.4),(0.8,0.8),(0,1.0)], segs=14) | smooth(angle=60) | {mat("soi_bac", shade(soil, 0.05, 0.05, 0.04), 0.95)}')
    o.append(f'peb = inst(_peb, at={"[" + ",".join("(%.3f,%.3f,%.3f)" % p for p in pp) + "]"}, rot={"[" + ",".join("(%.1f,%.1f,%.1f)" % p for p in pr_) + "]"}, scale={"[" + ",".join("(%.4f,%.4f,%.4f)" % p for p in ps) + "]"}, group="{g}")')
    return "\n".join(o)


# ---- giàn mướp r6 overrides (orchestrator): olive blade #8FAE4C lit / #5E7A2E shade, dark subtle veins, smooth light-green gourds with 7 shallow ribs
LEAF_M = [(0.62, 0.72, 0.34), (0.50, 0.60, 0.27)]
LEAF_UNDER = (0.62, 0.72, 0.36)
VEIN_C = (0.47, 0.58, 0.25)
LUFFA_C = (0.50, 0.63, 0.29); LUFFA_D = (0.45, 0.57, 0.26)
BAM = (0.612, 0.456, 0.218)


# ---- giàn mướp r8 overrides
LEAF_M = [(0.401, 0.516, 0.199), (0.279, 0.362, 0.133)]
LEAF_UNDER = (0.349, 0.456, 0.164)
VEIN_C = (0.302, 0.428, 0.082)
LUFFA_C = (0.401, 0.547, 0.199); LUFFA_D = (0.349, 0.485, 0.164)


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
    o.append(f'tam = revolve([(0,0),(0.0085,0),(0.0080,0.0025),(0.0040,0.0045),(0,0.0050)], segs=16) | scale({size},{size},{size}) | rot(-90, 0, 0) | move(0, 0.013 * {size}, 0) | smooth(angle=85) | {mat("nhuy_m", (0.957, 0.302, 0.013), 0.8)} | group("{g}")')
    return "\n".join(o)
