import sys, json, struct
src, dst, s, ty = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
d = open(src, 'rb').read()
L = struct.unpack('<I', d[12:16])[0]
js = json.loads(d[20:20 + L]); off = 20 + L
bl = struct.unpack('<I', d[off:off + 4])[0]; binc = d[off + 8: off + 8 + bl]
sc = js['scenes'][js.get('scene', 0)]
kids = sc['nodes']
js['nodes'].append({'name': 'tripo_root', 'scale': [s, s, s], 'translation': [0, ty, 0], 'children': kids})
sc['nodes'] = [len(js['nodes']) - 1]
jb = json.dumps(js, separators=(',', ':')).encode()
while len(jb) % 4: jb += b' '
tot = 12 + 8 + len(jb) + 8 + len(binc)
open(dst, 'wb').write(struct.pack('<III', 0x46546C67, 2, tot) + struct.pack('<II', len(jb), 0x4E4F534A) + jb + struct.pack('<II', len(binc), 0x004E4942) + binc)
print('ok')
