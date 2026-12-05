"""Rotate a whole GLB scene about +Y (the Forma +Z axis) by yaw degrees. usage: python3 -I yaw_glb.py in.glb out.glb yaw_deg [stretch_x]   (stretch_x scales the building length along its own X before the yaw)"""
import sys, json, struct, math
src, dst, yaw = sys.argv[1], sys.argv[2], float(sys.argv[3])
stretch = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
d = open(src, 'rb').read()
L = struct.unpack('<I', d[12:16])[0]
js = json.loads(d[20:20 + L]); off = 20 + L
bl = struct.unpack('<I', d[off:off + 4])[0]; binc = d[off + 8: off + 8 + bl]
sc = js['scenes'][js.get('scene', 0)]
half = math.radians(yaw) / 2
js['nodes'].append({'name': 'stretch_x', 'scale': [stretch, 1.0, 1.0], 'children': sc['nodes']})
js['nodes'].append({'name': 'yaw_root', 'rotation': [0, math.sin(half), 0, math.cos(half)], 'children': [len(js['nodes']) - 1]})
sc['nodes'] = [len(js['nodes']) - 1]
jb = json.dumps(js, separators=(',', ':')).encode()
while len(jb) % 4: jb += b' '
open(dst, 'wb').write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(jb) + 8 + len(binc)) + struct.pack('<II', len(jb), 0x4E4F534A) + jb + struct.pack('<II', len(binc), 0x004E4942) + binc)
