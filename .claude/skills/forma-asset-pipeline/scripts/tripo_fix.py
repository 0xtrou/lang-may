"""Fix a Tripo GLB (unmeshopt'd): recompute area-weighted vertex normals,
wrap the mesh in a root node with yaw (deg), uniform scale to a target long side,
and ground the pivot (bottom centre at origin).
Usage: tripo_fix.py in.glb out.glb --yaw 27 --long 2.589 [--root yaw_root]"""
import argparse, json, struct, math
import numpy as np
ap=argparse.ArgumentParser();ap.add_argument('src');ap.add_argument('dst')
ap.add_argument('--yaw',type=float,default=0);ap.add_argument('--long',type=float,default=0)
ap.add_argument('--root',default='yaw_root');ap.add_argument('--color',default='');a=ap.parse_args()
data=open(a.src,'rb').read()
l=struct.unpack('<I',data[12:16])[0];j=json.loads(data[20:20+l]);binlen=struct.unpack('<I',data[20+l:24+l])[0]
b0=20+l+8;binc=bytearray(data[b0:b0+binlen])
def acc(i,dt,n):
    A=j['accessors'][i];bv=j['bufferViews'][A['bufferView']];off=bv.get('byteOffset',0)+A.get('byteOffset',0)
    return np.frombuffer(bytes(binc[off:off+A['count']*n*np.dtype(dt).itemsize]),dt).reshape(-1,n)
prim=j['meshes'][0]['primitives'][0]
P=acc(prim['attributes']['POSITION'],np.float32,3).astype(np.float64)
I=acc(prim['indices'],np.uint32,1).reshape(-1,3)
fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
VN=np.zeros_like(P)
for k in range(3): np.add.at(VN,I[:,k],fn)
VN/=np.linalg.norm(VN,axis=1)[:,None]+1e-12
VN=VN.astype(np.float32)
while len(binc)%4: binc.append(0)
off=len(binc);binc+=VN.tobytes()
j['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':VN.nbytes,'target':34962})
j['accessors'].append({'bufferView':len(j['bufferViews'])-1,'componentType':5126,'type':'VEC3','count':len(VN)})
prim['attributes']['NORMAL']=len(j['accessors'])-1
if a.color:
    img=open(a.color,'rb').read()
    while len(binc)%4: binc.append(0)
    o2=len(binc);binc+=img
    j['bufferViews'].append({'buffer':0,'byteOffset':o2,'byteLength':len(img)})
    src=j['textures'][j['materials'][0]['pbrMetallicRoughness']['baseColorTexture']['index']]['source']
    j['images'][src]={'bufferView':len(j['bufferViews'])-1,'mimeType':'image/png' if a.color.endswith('.png') else 'image/jpeg','name':j['images'][src].get('name','color')}
lo,hi=P.min(0),P.max(0);ext=hi-lo
s=a.long/max(ext[0],ext[2]) if a.long else 1.0
cx,cz=(lo[0]+hi[0])/2,(lo[2]+hi[2])/2
t=math.radians(a.yaw)
mesh_node=j['scenes'][j.get('scene',0)]['nodes'][0]
j['nodes'][mesh_node]['translation']=[-cx*s,-lo[1]*s,-cz*s]
j['nodes'][mesh_node]['scale']=[s,s,s]
j['nodes'].append({'name':a.root,'rotation':[0,math.sin(t/2),0,math.cos(t/2)],'children':[mesh_node]})
j['scenes'][j.get('scene',0)]['nodes']=[len(j['nodes'])-1]
j['buffers'][0]['byteLength']=len(binc)
js=json.dumps(j,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
with open(a.dst,'wb') as f:
    f.write(struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(binc)))
    f.write(struct.pack('<II',len(js),0x4E4F534A));f.write(js)
    f.write(struct.pack('<II',len(binc),0x004E4942));f.write(binc)
print('ok scale',round(s,4),'yaw',a.yaw)
