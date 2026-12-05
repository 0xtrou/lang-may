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
import io, json, math, struct, sys
import numpy as np
from PIL import Image

GLOBAL_AMP = float(sys.argv[sys.argv.index('--amp') + 1]) if '--amp' in sys.argv else 1.0
AMP = GLOBAL_AMP
# per-family amplitude, tuned so the window std of L (8x8 px) per review class lands within +-25% of the concept (see the r6 report)
AMPS = {'plaster': 3.0, 'ngoi': 2.1, 'lip': 1.3, 'brick': 0.0, 'floor': 0.0, 'door': 1.0, 'doorrail': 1.0, 'doorpanel': 1.0, 'doorframe': 1.0, 'woodbeam': 1.0, 'wood': 1.0}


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
    m = 1.0 + AMP * (0.045 * mott + 0.035 * streak - 0.025 * stain + 0.030 * fine)
    # warm / cool drift (lime vs damp ochre): a small per-channel tilt
    tint = fbm(n, 3, 14)
    rgb = np.stack([m * (1 + AMP * 0.012 * tint), m, m * (1 - AMP * 0.030 * tint)], -1)
    return rgb


def tex_tile(n=256, seed=21):
    rng_n = fbm(n, 5, seed)
    v = np.linspace(0, 1, n)[:, None] * np.ones((1, n))     # v = 0 is the free (lower) end of the tile
    edge = np.exp(-v / 0.10)                                # darker lower edge / lip shadow
    wear = speckle(n, seed + 1, 0.02, 2)
    m = 1.0 + AMP * (0.14 * rng_n - 0.16 * edge - 0.10 * wear + 0.04 * np.clip(fbm(n, 2, seed + 2), 0, None))
    return np.stack([m, m, m * (1 - AMP * 0.02 * rng_n)], -1)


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


def tex_wood(n=256, seed=51):
    grain = fbm(n, 5, seed, aniso=(1.0, 0.07))              # long along v (the vertical axis)
    ring = np.sin((np.mgrid[0:n, 0:n][1] / n) * 2 * math.pi * 7 + 2.0 * fbm(n, 3, seed + 1)) * 0.5
    knots = np.clip(fbm(n, 2, seed + 2) - 1.2, 0, None)
    m = 1.0 + AMP * (0.13 * grain + 0.06 * ring - 0.25 * knots)
    return np.stack([m, m * (1 + AMP * 0.01 * grain), m * (1 - AMP * 0.03 * grain)], -1)


FAMILY = [  # (name prefix, generator, tile size in metres along u and v, projection)
    ('plaster', lambda: tex_plaster(512), (0.9, 0.9), 'box'),
    ('ngoi', None, (0.075, 0.09), 'tile'),
    ('lip', None, (0.075, 0.09), 'tile'),
    ('brick', None, (0.058, 0.0205), 'brick'),
    ('floor', lambda: tex_floor(256), (0.0575, 0.0575), 'box'),
    ('doorpanel', lambda: tex_wood(256, 52), (0.12, 0.30), 'box'),
    ('doorrail', lambda: tex_wood(256, 53), (0.12, 0.30), 'box'),
    ('doorframe', lambda: tex_wood(256, 54), (0.12, 0.30), 'box'),
    ('door', lambda: tex_wood(256, 55), (0.12, 0.30), 'box'),
    ('woodbeam', lambda: tex_wood(256, 56), (0.12, 0.30), 'box'),
    ('wood', lambda: tex_wood(256, 57), (0.12, 0.30), 'box'),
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
        name = m['name']
        global AMP
        AMP = GLOBAL_AMP * AMPS.get(pre, 1.0)
        if pre in ('ngoi', 'lip'):
            seed = 21 + (int(name[len(pre):]) if name[len(pre):].isdigit() else 0) * 7
            rgb = tex_tile(256, seed)
        elif pre == 'brick':
            seed = 31 + int(name[len(pre):]) * 5
            rgb = tex_brick(256, seed)
        else:
            if (pre, AMP) not in cache: cache[(pre, AMP)] = gen()
            rgb = cache[(pre, AMP)]
        pbr = m['pbrMetallicRoughness']; fac = pbr.get('baseColorFactor', [1, 1, 1, 1])
        m_max = min(1.35, 1.0 / max(fac[:3]))
        lin = np.clip(rgb / m_max, 0, 1)                                    # linear multiplier / m_max
        enc = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * np.power(lin, 1 / 2.4) - 0.055)
        img = Image.fromarray((np.clip(enc, 0, 1) * 255 + 0.5).astype(np.uint8), 'RGB')
        buf = io.BytesIO(); img.save(buf, 'PNG', optimize=True)
        js['images'].append({'bufferView': add_buf(buf.getvalue()), 'mimeType': 'image/png', 'name': name + '_tex'})
        js['textures'].append({'source': len(js['images']) - 1, 'sampler': samp})
        pbr['baseColorTexture'] = {'index': len(js['textures']) - 1}
        pbr['baseColorFactor'] = [min(1.0, fac[0] * m_max), min(1.0, fac[1] * m_max), min(1.0, fac[2] * m_max), fac[3] if len(fac) > 3 else 1.0]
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
                u = pos[:, 0] + 0.0375; v = pos[:, 2] if False else np.where(ax == 1, pos[:, 2], pos[:, 1]) + 0.0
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
    args = [a for a in sys.argv[1:] if not a.startswith('--') and a != str(AMP)]
    main(args[0], args[1])
