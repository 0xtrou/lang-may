"""Merge an add-on GLB once into a base GLB and place it N times (shared meshes, one root node per placement).
usage: python3 -I merge_glb_multi.py base.glb add.glb out.glb placements.json
placements.json: [{"quat":[x,y,z,w] optional, overrides euler; "name","t":[x,y,z] (glTF Y-up),"euler":[rx,ry,rz] degrees applied X then Y then Z intrinsic-as-given order Rz*Ry*Rx,"scale":s,"lift":[x,y,z] (pre-scale local offset)}]"""
import sys, json, struct, math
import merge_glb as M


def quat(rx, ry, rz):
    def q(ax, a):
        h = math.radians(a) / 2; s, c = math.sin(h), math.cos(h)
        return [(s if i == ax else 0.0) for i in range(3)] + [c]
    def mul(a, b):
        x1, y1, z1, w1 = a; x2, y2, z2, w2 = b
        return [w1*x2 + x1*w2 + y1*z2 - z1*y2, w1*y2 - x1*z2 + y1*w2 + z1*x2, w1*z2 + x1*y2 - y1*x2 + z1*w2, w1*w2 - x1*x2 - y1*y2 - z1*z2]
    return mul(q(2, rz), mul(q(1, ry), q(0, rx)))


def main(base, add, out, spec):
    P = json.load(open(spec))
    tmp = out + '.tmp.glb'
    # first placement through the proven single-merge path, the rest as extra root nodes sharing the add-on's nodes
    p0 = P[0]
    M.main(base, add, tmp, p0['name'], *p0['t'], 0.0, p0['scale'], 0.0)
    js, bn = M.load(tmp)
    root0 = js['nodes'][-1]; inner_i = root0['children'][0]
    root0['rotation'] = p0.get('quat') or quat(*p0['euler']); root0['scale'] = [p0['scale']] * 3
    js['nodes'][inner_i]['translation'] = p0.get('lift', [0, 0, 0])
    shared = js['nodes'][inner_i]['children']
    for p in P[1:]:
        def clone(i):  # glTF: a node has one parent, so clone the subtree (meshes stay shared)
            nd = json.loads(json.dumps(js['nodes'][i]))
            nd['children'] = [clone(c) for c in nd.get('children', [])] if 'children' in nd else None
            if nd['children'] is None: del nd['children']
            js['nodes'].append(nd); return len(js['nodes']) - 1
        inner = {'name': p['name'] + '_lift', 'translation': p.get('lift', [0, 0, 0]), 'children': [clone(c) for c in shared]}
        js['nodes'].append(inner)
        js['nodes'].append({'name': p['name'], 'translation': p['t'], 'rotation': p.get('quat') or quat(*p['euler']), 'scale': [p['scale']] * 3, 'children': [len(js['nodes']) - 1]})
        js['scenes'][js.get('scene', 0)]['nodes'].append(len(js['nodes']) - 1)
    jb = json.dumps(js, separators=(',', ':')).encode()
    while len(jb) % 4: jb += b' '
    bn = bytearray(bn)
    while len(bn) % 4: bn.append(0)
    tot = 12 + 8 + len(jb) + 8 + len(bn)
    open(out, 'wb').write(struct.pack('<III', 0x46546C67, 2, tot) + struct.pack('<II', len(jb), 0x4E4F534A) + jb + struct.pack('<II', len(bn), 0x004E4942) + bytes(bn))
    import os; os.remove(tmp)
    print('placed', len(P), 'x', add, '->', out)


if __name__ == '__main__':
    main(*sys.argv[1:5])
