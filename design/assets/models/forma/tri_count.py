import json,struct,sys
def tris(path):
    b=open(path,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+L])
    # walk node tree, count instances of meshes
    nodes=j['nodes']; tot={}
    def prim_tris(m):
        n=0
        for p in j['meshes'][m]['primitives']:
            n+= j['accessors'][p['indices']]['count']//3 if 'indices' in p else j['accessors'][p['attributes']['POSITION']]['count']//3
        return n
    def walk(i,path):
        nd=nodes[i]; nm=nd.get('name','?')
        if 'mesh' in nd:
            top=path[1] if len(path)>1 else nm
            tot[nm]=tot.get(nm,0)+prim_tris(nd['mesh'])
        for c in nd.get('children',[]): walk(c,path+[nm])
    for r in j['scenes'][0]['nodes']: walk(r,[])
    return tot
t=tris(sys.argv[1]); 
import re
grp={}
for k,v in t.items():
    g='overlay' if k.startswith(('ready','ear')) else 'fx' if k.startswith('fx') else 'rice' if re.match(r'(blade|rice)',k) else 'base'
    grp[g]=grp.get(g,0)+v
print(grp,'LOD0 (base+rice_green)=',grp.get('base',0)+grp.get('rice',0),'total',sum(t.values()))
