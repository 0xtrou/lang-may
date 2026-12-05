"""Merge an add-on GLB (e.g. a Tripo prop) into a base GLB as one extra root node.
usage: python3 -I merge_glb.py base.glb add.glb out.glb name tx ty tz yaw_deg scale [pivot_y]
Coordinates are glTF (Y-up): Forma (x, y, z) maps to glTF (x, z, -y). The add-on is scaled by `scale`, lifted by pivot_y (before scale applies to its own
units: translation is applied after), rotated by yaw about +Y and moved to (tx, ty, tz). Nothing is decimated or recompressed."""
import sys, json, struct, math


def load(p):
    d = open(p, 'rb').read()
    L = struct.unpack('<I', d[12:16])[0]
    js = json.loads(d[20:20 + L]); off = 20 + L
    bl = struct.unpack('<I', d[off:off + 4])[0]
    return js, bytearray(d[off + 8: off + 8 + bl])


def main(base, add, out, name, tx, ty, tz, yaw, scale, pivot_y):
    a, abin = load(base); b, bbin = load(add)
    while len(abin) % 4: abin.append(0)
    boff = len(abin); abin += bbin
    nbv, nacc, nmesh, nmat, ntex, nimg, nsmp, nnode = (len(a.get(k, [])) for k in ('bufferViews', 'accessors', 'meshes', 'materials', 'textures', 'images', 'samplers', 'nodes'))
    for bv in b['bufferViews']:
        bv = dict(bv); bv['buffer'] = 0; bv['byteOffset'] = bv.get('byteOffset', 0) + boff; a['bufferViews'].append(bv)
    for ac in b['accessors']:
        ac = dict(ac)
        if 'bufferView' in ac: ac['bufferView'] += nbv
        a['accessors'].append(ac)
    for im in b.get('images', []):
        im = dict(im)
        if 'bufferView' in im: im['bufferView'] += nbv
        a.setdefault('images', []).append(im)
    for sm in b.get('samplers', []): a.setdefault('samplers', []).append(sm)
    for tx_ in b.get('textures', []):
        tx_ = dict(tx_)
        if 'source' in tx_: tx_['source'] += nimg
        if 'sampler' in tx_: tx_['sampler'] += nsmp
        a.setdefault('textures', []).append(tx_)

    def fix_tex(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == 'index' and isinstance(v, int): o[k] = v + ntex
                else: fix_tex(v)
        elif isinstance(o, list):
            for v in o: fix_tex(v)
    for mt in b.get('materials', []):
        mt = json.loads(json.dumps(mt)); fix_tex(mt); a.setdefault('materials', []).append(mt)
    for me in b['meshes']:
        me = json.loads(json.dumps(me))
        for pr in me['primitives']:
            pr['attributes'] = {k: v + nacc for k, v in pr['attributes'].items()}
            if 'indices' in pr: pr['indices'] += nacc
            if 'material' in pr: pr['material'] += nmat
        a['meshes'].append(me)
    bsc = b['scenes'][b.get('scene', 0)]
    for nd in b['nodes']:
        nd = dict(nd)
        if 'mesh' in nd: nd['mesh'] += nmesh
        if 'children' in nd: nd['children'] = [c + nnode for c in nd['children']]
        a['nodes'].append(nd)
    half = math.radians(yaw) / 2
    root = {'name': name, 'translation': [tx, ty, tz], 'rotation': [0, math.sin(half), 0, math.cos(half)], 'scale': [scale] * 3,
            'children': [n + nnode for n in bsc['nodes']]}
    # lift (pivot) applied inside the scaled space through an intermediate node
    inner = {'name': name + '_lift', 'translation': [0, pivot_y, 0], 'children': root['children']}
    a['nodes'].append(inner); root['children'] = [len(a['nodes']) - 1]
    a['nodes'].append(root)
    a['scenes'][a.get('scene', 0)]['nodes'].append(len(a['nodes']) - 1)
    ext = set(a.get('extensionsUsed', [])) | set(b.get('extensionsUsed', []))
    ext.discard('EXT_meshopt_compression')
    if ext: a['extensionsUsed'] = sorted(ext)
    a['buffers'] = [{'byteLength': len(abin)}]
    jb = json.dumps(a, separators=(',', ':')).encode()
    while len(jb) % 4: jb += b' '
    while len(abin) % 4: abin.append(0)
    tot = 12 + 8 + len(jb) + 8 + len(abin)
    open(out, 'wb').write(struct.pack('<III', 0x46546C67, 2, tot) + struct.pack('<II', len(jb), 0x4E4F534A) + jb + struct.pack('<II', len(abin), 0x004E4942) + bytes(abin))
    print('merged', name, '->', out)


if __name__ == '__main__':
    base, add, out, name = sys.argv[1:5]
    tx, ty, tz, yaw, scale = (float(v) for v in sys.argv[5:10])
    pivot = float(sys.argv[10]) if len(sys.argv) > 10 else 0.0
    main(base, add, out, name, tx, ty, tz, yaw, scale, pivot)
