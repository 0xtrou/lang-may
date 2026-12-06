"""Bake deterministic procedural 'aged' textures (numpy + PIL, no other packages) and attach them to a Forma GLB by material name.

usage: python3 -I texture_glb.py in.glb out.glb [--amp k]

Forma 0.4.5 has no texture input, so this script (1) writes TEXCOORD_0 itself by box projection of the mesh-space positions (dominant normal axis;
consistent texel density on every part, no per-part atlas), (2) bakes one small texture per material family and (3) adds it as baseColorTexture.
Every texture is a MULTIPLIER around 1.0 on the existing baseColorFactor (mean of the multiplier = 1), so the measured colour per class stays put:
the 8-bit texture stores m / m_max and baseColorFactor is scaled by m_max (m_max = min(1.35, 1 / max channel of the factor)).
Texture budget (art bible s8: house 1024, structures 512, small props 256): plaster 512, roof tiles 256, brick 256, floor 256, wood 256 = 5 x <= 512^2 = 0.52 M texels
(< 1024^2 = 1.05 M). Seeded: same input -> same bytes.

Materials (by name): plaster -> mottled lime, damp streaks; ngoi*/lip* -> per-tile tone + wear speckle, darker lower edge; brick* -> dark edge + chips + soil;
floor* -> edge + wear; door*/wood/woodbeam -> grain along the vertical axis, darker recesses.
"""
import io, json, math, os, struct, sys
import numpy as np
from PIL import Image

BSF = float(os.environ.get('NHA_BS', '1.85'))                      # brick part size factor (same env as the assembler)
FSF = float(os.environ.get('NHA_FS', '1.85'))                      # floor tile size factor
TW = float(os.environ.get('NHA_TW', '1.40'))                       # tile width factor (same env as tile_lib)
TS = float(os.environ.get('NHA_TS', '1.85'))                       # roof tile size factor (same env as tile_lib)
GLOBAL_AMP = float(sys.argv[sys.argv.index('--amp') + 1]) if '--amp' in sys.argv else 1.0
PITCH = float(sys.argv[sys.argv.index('--pitch') + 1]) if '--pitch' in sys.argv else 24.0     # roof pitch in degrees (tile UV runs along the slope)
AMP = GLOBAL_AMP
# per-family amplitude, tuned so the window std of L (8x8 px) per review class lands within +-25% of the concept (see the r6 report)
AMPS = {'plaster': 4.0, 'ngoi': 2.8, 'ngoim': 2.8, 'ridge': 0.4, 'brickm': 1.0, 'lip': 1.3, 'brick': 0.20, 'floor': 0.15, 'door': 2.7, 'doorrail': 2.7, 'doorpanel': 2.7, 'doorframe': 2.7, 'woodbeam': 0.9, 'wood': 1.5, 'stone': 1.2}


def fbm(n, octaves, seed, aniso=(1, 1)):
    """Tileable value noise (periodic), sum of octaves, normalised to mean 0 / std 1."""
    rng = np.random.default_rng(seed)
    out = np.zeros((n, n))
    for o in range(octaves):
        f = 2 ** o
        gx, gy = max(1, int(f * aniso[0])), max(1, int(f * aniso[1]))
        g = rng.random((gy, gx))
        # periodic bicubic-ish: upsample with smoothstep interpolation on a wrapped grid
        ys = np.linspace(0, gy, n, endpoint=False); xs = np.linspace(0, gx, n, endpoint=False)
        y0 = np.floor(ys).astype(int); x0 = np.floor(xs).astype(int); fy = ys - y0; fx = xs - x0
        fy = fy * fy * (3 - 2 * fy); fx = fx * fx * (3 - 2 * fx)
        y1 = (y0 + 1) % gy; x1 = (x0 + 1) % gx
        a = g[np.ix_(y0, x0)] * (1 - fx)[None, :] + g[np.ix_(y0, x1)] * fx[None, :]
        b = g[np.ix_(y1, x0)] * (1 - fx)[None, :] + g[np.ix_(y1, x1)] * fx[None, :]
        out += (a * (1 - fy)[:, None] + b * fy[:, None]) / (1.6 ** o)
    out -= out.mean(); out /= out.std() + 1e-9
    return out


def speckle(n, seed, density, size=1):
    rng = np.random.default_rng(seed)
    m = (rng.random((n, n)) < density).astype(float)
    if size > 1:
        k = np.ones((size, size)) / size
        m = np.clip(np.real(np.fft.ifft2(np.fft.fft2(m) * np.fft.fft2(np.pad(k, ((0, n - size), (0, n - size)))))) * size * size, 0, 1)
    return m


def tex_plaster(n=512):
    mott = fbm(n, 6, 11)
    streak = fbm(n, 5, 12, aniso=(1.0, 0.18))              # vertical damp streaks: stretched along v
    stain = np.clip(fbm(n, 3, 13), 0, None)
    fine = fbm(n, 8, 15)
    patch = np.clip((fbm(n, 3, 16) + 0.35 * fbm(n, 6, 17) - 0.62) * 7.0, 0, 1)        # irregular pale-lime patches with soft edges (concept: lighter than the wall, #F4E4C4 core)
    m = 1.0 + AMP * (0.045 * mott + 0.035 * streak - 0.025 * stain + 0.050 * fine)
    # warm / cool drift (lime vs damp ochre): a small per-channel tilt
    tint = fbm(n, 3, 14)
    rgb = np.stack([m * (1 + AMP * 0.012 * tint), m, m * (1 - AMP * 0.030 * tint)], -1)
    return rgb


PATCH_THR = float(os.environ.get('NHA_PATCH_THR', '1.15'))
LIME_SRGB = (0.94, 0.81, 0.47)          # concept pale lime patch core (#F4E4C4 region), lighter than the ochre wall by ~+20 L


def plaster_patch(n=512):
    """hard-edged ragged patch mask: threshold of low-frequency noise plus a ragged high-frequency edge (concept: sharp, irregular lime patches)"""
    rows = (np.arange(n) / n)[:, None] * np.ones((1, n))
    foot = np.clip(1.0 - (rows - 0.7107) / 0.30, 0, 1) * (rows >= 0.70)          # more patches near the wall foot
    x = 0.25 * fbm(n, 3, 16) + 0.80 * fbm(n, 7, 19) + 0.55 * fbm(n, 9, 17) + 0.30 * fbm(n, 10, 18)   # patch size ~ 1/10..1/20 of the wall height, ragged edges
    return np.clip((x - (PATCH_THR - 0.55 * foot)) * 40.0, 0, 1)


def srgb_to_lin(c):
    c = np.asarray(c, float)
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


TS_STREAK = float(os.environ.get('NHA_TSTREAK', '0.30'))
TS_GRAIN = float(os.environ.get('NHA_TGRAIN', '0.034'))
TS_MOT = float(os.environ.get('NHA_TMOT', '0.30'))
TS_FRONT = float(os.environ.get('NHA_TFRONT', '0.20'))
TS_LIP = float(os.environ.get('NHA_TLIP', '1.0'))
TS_SAT = float(os.environ.get('NHA_TSAT', '0.35'))


def tex_tile(n=256, seed=21):
    streak = fbm(n, 5, seed, aniso=(1.0, 0.18))              # worn stripes along the tile length (v), as in the concept's tile faces
    fine = fbm(n, 7, seed + 3)
    v = np.linspace(0, 1, n)[:, None] * np.ones((1, n))     # v = 0 is the free (lower) end of the tile
    edge = np.exp(-v / 0.08)                                # darker lower edge / lip shadow
    top = np.clip((v - 0.60) / 0.40, 0, 1) * 0.12           # slightly lighter worn top
    wear = speckle(n, seed + 1, 0.02, 2)
    m = 1.0 + AMP * (TS_STREAK * streak + 0.05 * fbm(n, 6, seed + 5, aniso=(1.0, 0.12)) + 0.10 * fine) + top + TS_FRONT * np.exp(-v / 0.035)      # light thick front face (concept: bright band on the free end)
    g = np.random.default_rng(seed + 77).normal(0, 1, (n, n)); g = (g + np.roll(g, 1, 0) + np.roll(g, 1, 1) + np.roll(np.roll(g, 1, 0), 1, 1)) / 2.0     # clay grain at the 8 px scale
    m = m + TS_MOT * AMP * fbm(n, 14, seed + 9) + TS_GRAIN * AMP * g + 0.0 * AMP * fbm(n, 5, seed + 11) * np.clip(1.0 - 0.0 * g, 0, 1)
    m = m + TS_LIP * (0.22 * np.exp(-((v - 0.075) / 0.020) ** 2) - 0.40 * np.exp(-v / 0.014))      # light lip ridge and a dark gap line under each tile lip (concept)
    m = 1.0 + TS_SAT * np.tanh((m - 1.0) / TS_SAT)       # soft saturation: tones blend smoothly (no hard two-tone patches), +-5..10 L                               # clean fired clay: gentle mottling only, no near-black patches (orchestrator r19)
    return np.stack([m, m, m * (1 - 0.04 * np.clip(streak, -1, 1))], -1)


MOSS_MUL = np.array([0.82, 1.45, 0.48]) if not os.environ.get('NO_MOSS') else np.ones(3)      # multiplier that turns the orange of tile / brick into olive (concept moss #92721D)


def moss_streaks(n, seed, vmax):
    v = np.linspace(0, 1, n)[:, None] * np.ones((1, n))
    streak = np.clip(fbm(n, 5, seed, aniso=(1.0, 0.22)) * 0.55 + 0.25, 0, 1)      # hanging streaks (long along v)
    w = np.clip(1 - v / vmax, 0, 1) ** 1.1
    return np.clip(streak * w * 1.8, 0, 1)


def tex_tile_moss(n=256, seed=21):
    base = tex_tile(n, seed)
    mm = moss_streaks(n, seed + 9, 0.55)[..., None]
    return base * (1 - 0.92 * mm) + base * MOSS_MUL * 0.92 * mm


def tex_brick_moss(n=256, seed=31):
    base = tex_brick(n, seed)
    mm = moss_streaks(n, seed + 9, 0.55)[..., None]
    return base * (1 - 0.92 * mm) + base * MOSS_MUL * 0.92 * mm


def tex_brick(n=256, seed=31):
    yy, xx = np.mgrid[0:n, 0:n] / n
    d = np.minimum(np.minimum(xx, 1 - xx), np.minimum(yy, 1 - yy))
    edge = np.exp(-d / 0.05)
    chips = speckle(n, seed, 0.004, 5)
    m = 1.0 + AMP * (0.13 * fbm(n, 5, seed) - 0.24 * edge - 0.20 * chips + 0.04 * fbm(n, 3, seed + 1))
    return np.stack([m, m * (1 + AMP * 0.02 * fbm(n, 2, seed + 2)), m], -1)


def tex_floor(n=256, seed=41):
    yy, xx = np.mgrid[0:n, 0:n] / n
    d = np.minimum(np.minimum(xx, 1 - xx), np.minimum(yy, 1 - yy))
    m = 1.0 + AMP * (0.11 * fbm(n, 5, seed) - 0.14 * np.exp(-d / 0.06) - 0.10 * speckle(n, seed + 1, 0.01, 3))
    return np.stack([m, m, m], -1)


def tex_stone(n=256, seed=61):
    yy, xx = np.mgrid[0:n, 0:n] / n
    d = np.minimum(np.minimum(xx, 1 - xx), np.minimum(yy, 1 - yy))
    chips = speckle(n, seed, 0.006, 4)
    m = 1.0 + AMP * (0.10 * fbm(n, 6, seed) + 0.05 * fbm(n, 9, seed + 1) - 0.20 * np.exp(-d / 0.04) - 0.25 * chips)
    return np.stack([m, m, m * (1 - AMP * 0.02 * fbm(n, 3, seed + 2))], -1)


def tex_wood(n=256, seed=51):
    grain = fbm(n, 5, seed, aniso=(1.0, 0.07))              # long along v (the vertical axis)
    ring = np.sin((np.mgrid[0:n, 0:n][1] / n) * 2 * math.pi * 7 + 2.0 * fbm(n, 3, seed + 1)) * 0.5
    knots = np.clip(fbm(n, 2, seed + 2) - 1.2, 0, None)
    fine_g = fbm(n, 8, seed + 7, aniso=(1.0, 0.04))                  # fine grain along the planks (8 px scale in door close-ups)
    m = 1.0 + AMP * (0.13 * grain + 0.06 * ring + 0.15 * fine_g - 0.25 * knots)
    return np.stack([m, m * (1 + AMP * 0.01 * grain), m * (1 - AMP * 0.03 * grain)], -1)


FAMILY = [  # (name prefix, generator, tile size in metres along u and v, projection)
    ('plaster', lambda: tex_plaster(512), (0.9, 0.9), 'box'),
    ('ngoim', None, (0.075, 0.085), 'tile'),
    ('ngoi', None, (0.075, 0.085), 'tile'),
    ('ridge', None, (0.075, 0.085), 'tile'),
    ('lip', None, (0.075, 0.09), 'tile'),
    ('brickm', None, (0.058, 0.0205), 'brick'),
    ('brick', None, (0.058, 0.0205), 'brick'),
    ('floor', lambda: tex_floor(512), (0.0575, 0.0575), 'box'),
    ('doorpanel', lambda: tex_wood(256, 52), (0.12, 0.30), 'box'),
    ('doorrail', lambda: tex_wood(256, 53), (0.12, 0.30), 'box'),
    ('doorframe', lambda: tex_wood(256, 54), (0.12, 0.30), 'box'),
    ('door', lambda: tex_wood(256, 55), (0.12, 0.30), 'box'),
    ('woodbeam', lambda: tex_wood(256, 56), (0.12, 0.30), 'box'),
    ('wood', lambda: tex_wood(256, 57), (0.12, 0.30), 'box'),
    ('stone', lambda: tex_stone(256, 61), (0.15, 0.15), 'box'),
]


def family_of(name):
    for k, (pre, gen, size, proj) in enumerate(FAMILY):
        if name == pre or (name.startswith(pre) and name[len(pre):].isdigit()):
            return k
    return None


def load(p):
    d = open(p, 'rb').read(); L = struct.unpack('<I', d[12:16])[0]
    js = json.loads(d[20:20 + L]); off = 20 + L
    bl = struct.unpack('<I', d[off:off + 4])[0]
    return js, bytearray(d[off + 8:off + 8 + bl])


def read_acc(js, b, i, ncomp):
    a = js['accessors'][i]; bv = js['bufferViews'][a['bufferView']]
    off = bv.get('byteOffset', 0) + a.get('byteOffset', 0); stride = bv.get('byteStride', ncomp * 4); n = a['count']
    out = np.empty((n, ncomp), np.float32)
    for c in range(ncomp):
        out[:, c] = np.ndarray(n, '<f4', b, off + 4 * c, (stride,))
    return out


def main(src, dst):
    js, b = load(src)
    mats = js.get('materials', [])
    fam_of_mat = [family_of(m.get('name', '')) for m in mats]
    cache = {}
    tex_index = {}
    js.setdefault('images', []); js.setdefault('textures', []); js.setdefault('samplers', [])
    js['samplers'].append({'magFilter': 9729, 'minFilter': 9987, 'wrapS': 10497, 'wrapT': 10497}); samp = len(js['samplers']) - 1
    stats = []

    def add_buf(data, target=None):
        while len(b) % 4: b.append(0)
        bv = {'buffer': 0, 'byteOffset': len(b), 'byteLength': len(data)}
        if target: bv['target'] = target
        b.extend(data); js['bufferViews'].append(bv); return len(js['bufferViews']) - 1

    for mi, m in enumerate(mats):
        k = fam_of_mat[mi]
        if k is None or 'pbrMetallicRoughness' not in m: continue
        pre, gen, size, proj = FAMILY[k]
        if pre in ('brick', 'brickm'): size = (size[0] * BSF, size[1] * BSF)              # texture covers one scaled brick
        if pre == 'floor': size = (size[0] * FSF, size[1] * FSF)
        if pre in ('ngoim', 'ngoi', 'lip', 'ridge'): size = (size[0] * TW, size[1] * TS)      # texture covers one (scaled) tile
        name = m['name']
        global AMP
        AMP = GLOBAL_AMP * AMPS.get(pre, 1.0)
        if pre in ('ngoi', 'lip', 'ngoim', 'ridge'):
            seed = 21 + (int(name[len(pre):]) if name[len(pre):].isdigit() else 0) * 7
            rgb = tex_tile_moss(512, seed) if pre == 'ngoim' else tex_tile(512, seed)      # 512: keeps texels per metre after the x1.85 part size (256 px over 0.075 m = 3400/m; 512 over 0.139 m = 3700/m)
        elif pre in ('brick', 'brickm'):
            seed = 31 + (int(name[len(pre):]) if name[len(pre):].isdigit() else 1) * 5
            rgb = tex_brick_moss(512, seed) if pre == 'brickm' else tex_brick(512, seed)
        else:
            if (pre, AMP) not in cache: cache[(pre, AMP)] = gen()
            rgb = cache[(pre, AMP)]
        pbr = m['pbrMetallicRoughness']; fac = pbr.get('baseColorFactor', [1, 1, 1, 1])
        m_max = min(1.35, 1.0 / max(fac[:3]))
        if pre == 'plaster':                                                # absolute colour: ochre wall x mottling, hard-edged pale lime patches on top
            patch = plaster_patch(rgb.shape[0])[..., None]
            lime = srgb_to_lin(LIME_SRGB) * (1.0 + 0.5 * (rgb - rgb.mean()))
            lin = np.clip(np.array(fac[:3]) * rgb * (1 - patch) + lime * patch, 0, 1)
            n_ = lin.shape[0]
            rows = (np.arange(n_) / n_)[:, None] * np.ones((1, n_))
            ragged = fbm(n_, 5, 41, aniso=(1.0, 0.5)) * 0.018 + fbm(n_, 7, 42) * 0.008
            FR = float(os.environ.get('NHA_FOOT_ROW', '0.7107'))      # texture row of the top of the wall-base brick courses
            top_d = FR + 0.085 + ragged                                   # damp band edge above the plinth (row = v, z grows with row)
            damp = np.clip((top_d - rows) * 55.0, 0, 1) * (rows >= FR - 0.006)    # hard ragged edge
            soft = np.clip((top_d + 0.05 - rows) / 0.17, 0, 1) * (rows >= FR - 0.006) * 0.35   # faint damp stain above the band
            streak = np.clip(fbm(n_, 5, 43, aniso=(0.25, 1.0)) * 0.6 + 0.2, 0, 1)
            moss = np.clip((FR + 0.012 * np.clip((streak - 0.45) * 2.0, 0, 1) + 0.1 * ragged - rows) * 70.0, 0, 1) * (rows >= FR - 0.006)      # moss only in hanging streaks above the brick base
            lin = lin * (1 - np.maximum(damp * 0.28, soft)[..., None] * np.array([0.25, 0.40, 0.65]))
            lin = lin * (1 - moss[..., None]) + srgb_to_lin((0.46, 0.43, 0.20)) * moss[..., None] * (1.0 + 0.3 * (rgb - rgb.mean()))
            m_max = 1.0
        else:
            lin = np.clip(rgb / m_max, 0, 1)                                # linear multiplier / m_max
        enc = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * np.power(lin, 1 / 2.4) - 0.055)
        img = Image.fromarray((np.clip(enc, 0, 1) * 255 + 0.5).astype(np.uint8), 'RGB')
        buf = io.BytesIO(); img.save(buf, 'PNG', optimize=True)
        js['images'].append({'bufferView': add_buf(buf.getvalue()), 'mimeType': 'image/png', 'name': name + '_tex'})
        js['textures'].append({'source': len(js['images']) - 1, 'sampler': samp})
        pbr['baseColorTexture'] = {'index': len(js['textures']) - 1}
        pbr['baseColorFactor'] = ([1.0, 1.0, 1.0, fac[3] if len(fac) > 3 else 1.0] if pre == 'plaster' else [min(1.0, fac[0] * m_max), min(1.0, fac[1] * m_max), min(1.0, fac[2] * m_max), fac[3] if len(fac) > 3 else 1.0])
        tex_index[mi] = (size, proj)
        stats.append((name, img.size, round(float(rgb.mean()), 3), round(float(rgb.std()), 3)))

    # TEXCOORD_0 for every primitive whose material got a texture
    done = set()
    for me in js['meshes']:
        for pr in me['primitives']:
            mi = pr.get('material')
            if mi not in tex_index or 'TEXCOORD_0' in pr['attributes']: continue
            size, proj = tex_index[mi]
            pos = read_acc(js, b, pr['attributes']['POSITION'], 3)
            nor = read_acc(js, b, pr['attributes']['NORMAL'], 3) if 'NORMAL' in pr['attributes'] else np.tile([0, 1, 0], (len(pos), 1)).astype(np.float32)
            ax = np.abs(nor).argmax(1)
            u = np.where(ax == 0, pos[:, 2], pos[:, 0]); v = np.where(ax == 1, pos[:, 2], pos[:, 1])
            if proj == 'tile':
                th = math.radians(PITCH); s_, c_ = math.sin(th), math.cos(th)
                cand = [np.array([0, s_, -c_]), np.array([0, s_, c_])]
                proj_ = [pos @ a for a in cand]
                k = int(np.argmax([p.std() for p in proj_])); vv = proj_[k]
                if vv.mean() < 0: vv = -vv
                uv = np.stack([pos[:, 0] / size[0] + 0.5, vv / size[1]], 1).astype('<f4')
            else:
                uv = np.stack([u / size[0] + 0.5, v / size[1] + 0.5], 1).astype('<f4')
            bvi = add_buf(uv.tobytes(), 34962)
            js['accessors'].append({'bufferView': bvi, 'componentType': 5126, 'count': len(uv), 'type': 'VEC2'})
            pr['attributes']['TEXCOORD_0'] = len(js['accessors']) - 1
    js['buffers'] = [{'byteLength': len(b)}]
    jb = json.dumps(js, separators=(',', ':')).encode()
    while len(jb) % 4: jb += b' '
    while len(b) % 4: b.append(0)
    js_len = len(jb)
    open(dst, 'wb').write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + js_len + 8 + len(b)) + struct.pack('<II', js_len, 0x4E4F534A) + jb + struct.pack('<II', len(b), 0x004E4942) + bytes(b))
    for s in stats: print('texture', *s)
    print('textured materials', len(stats), 'amp', AMP, '->', dst)


if __name__ == '__main__':
    skip = {str(AMP), str(PITCH), sys.argv[sys.argv.index('--pitch') + 1] if '--pitch' in sys.argv else ''}
    args = [a for a in sys.argv[1:] if not a.startswith('--') and a not in skip]
    main(args[0], args[1])
