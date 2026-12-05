#!/bin/bash
# usage: runlv.sh LV  -> LV{N}.forma/.glb, v{N}_g.png v{N}_full.png, cmp_lv{N}.png, tri count
cd /tmp/claude-0/s/921084068307/scratchpad/forma
LV=$1
K=/home/user/lang-may/design/assets/models/forma/kit
python3 -I $K/assemble_rice.py full $LV > lv${LV}_v2.forma && npx forma-3d eval --scene --strict --out lv${LV}_v2.glb lv${LV}_v2.forma 2>&1 | head -2 | cut -c1-200
python3 -I /home/user/lang-may/design/assets/models/forma/postprocess_glb.py lv${LV}_v2.glb lv${LV}_final.glb
python3 -I $K/assemble_rice.py green $LV > lv${LV}g.forma && npx forma-3d eval --scene --strict --out lv${LV}g.glb lv${LV}g.forma >/dev/null 2>&1
for M in g full; do if [ $M = g ]; then cp lv${LV}g.glb model.glb; else cp lv${LV}_v2.glb model.glb; fi; NODE_PATH=$(npm root -g) node shott.js . ${HW:-0.86} ${CY:-0.15} 0 0 lv${LV}_$M.png; done
python3 -I - <<P
from PIL import Image
import json,struct
d='/tmp/claude-0/s/921084068307/scratchpad/forma/'
for n in ('lv${LV}_g.png','lv${LV}_full.png'):
    im=Image.open(d+n).convert('RGB'); px=im.load(); bg=px[3,3]; W,H=im.size; cream=(246,233,204)
    for y in range(H):
        for x in range(W):
            if sum(abs(a-b) for a,b in zip(px[x,y],bg))<26: px[x,y]=cream
    im.save(d+n)
c=Image.open('/home/user/lang-may/design/concept/m1a/struct_ruonglua_lv${LV}.png').convert('RGB'); c=c.resize((1400,int(c.height*1400/c.width)))
cc=Image.new('RGB',(1400,1076),(246,233,204)); cc.paste(c,(0,(1076-c.height)//2))
g=Image.open(d+'lv${LV}_g.png').convert('RGB'); f=Image.open(d+'lv${LV}_full.png').convert('RGB')
s3=Image.new('RGB',(4200,1076)); s3.paste(cc,(0,0)); s3.paste(g,(1400,0)); s3.paste(f,(2800,0)); s3.resize((2100,538)).save(d+'cmp_lv${LV}.png')
Image.blend(cc,g,0.5).resize((1000,768)).save(d+'ov_lv${LV}.png')
b=open(d+'lv${LV}_final.glb','rb').read();L=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+L])
t=0
for n in j['nodes']:
    m=n.get('mesh')
    if m is not None: t+=j['accessors'][j['meshes'][m]['primitives'][0]['indices']]['count']//3
print('total tris',t)
P
