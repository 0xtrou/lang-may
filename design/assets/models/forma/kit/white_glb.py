"""Copy a GLB with every material set to plain white (no textures): a render of it under the standard light is the shade image used to divide the lighting out.
usage: python3 -I white_glb.py in.glb out.glb"""
import json, struct, sys
d = open(sys.argv[1], 'rb').read(); L = struct.unpack('<I', d[12:16])[0]; js = json.loads(d[20:20 + L]); rest = d[20 + L:]
for m in js.get('materials', []):
    p = m.setdefault('pbrMetallicRoughness', {}); p['baseColorFactor'] = [0.8, 0.8, 0.8, 1.0]; p.pop('baseColorTexture', None)
jb = json.dumps(js, separators=(',', ':')).encode()
while len(jb) % 4: jb += b' '
open(sys.argv[2], 'wb').write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(jb) + len(rest)) + struct.pack('<II', len(jb), 0x4E4F534A) + jb + rest)
