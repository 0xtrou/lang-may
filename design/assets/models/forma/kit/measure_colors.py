from PIL import Image
import colorsys, sys
def stats(im):
    im=im.convert('RGB'); W,H=im.size; px=im.load(); bg=px[4,4]
    xs=[];ys=[]
    pts=[]
    for y in range(0,H,2):
        for x in range(0,W,2):
            c=px[x,y]
            if sum(abs(a-b) for a,b in zip(c,bg))>60: pts.append((x,y,c)); xs.append(x); ys.append(y)
    cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2+0.05*H; wid=max(xs)-min(xs)
    cls={'wall_lit':[], 'wall_dark':[], 'moss_rim':[], 'rice':[], 'water':[]}
    walls=[]
    for x,y,c in pts:
        r,g,b=[v/255 for v in c]; h,s,v=colorsys.rgb_to_hsv(r,g,b)
        inner = abs(x-cx)<0.22*wid and abs(y-cy)<0.12*wid
        if h<0.11 and s>0.30 and not inner: walls.append((v,c))
        elif 0.13<h<0.40 and s>0.30: cls['rice' if inner else 'moss_rim'].append(c)
        elif inner and s<0.45: cls['water'].append(c)
    walls.sort(key=lambda t:-t[0]); n=len(walls)
    cls['wall_lit']=[c for v,c in walls[:n//2]]; cls['wall_dark']=[c for v,c in walls[n//2:]]
    out={}
    for k,v in cls.items():
        if v: out[k]=tuple(sum(c[i] for c in v)//len(v) for i in range(3))+(len(v),)
    return out
t=stats(Image.open('target.png').resize((1400,1076)))
m=stats(Image.open(sys.argv[1]))
for k in t:
    a=t[k]; b=m.get(k)
    if b: print(f'{k:10s} target {a[:3]} n={a[3]:6d} | model {b[:3]} n={b[3]:6d} | diff% {[round(100*(y-x)/max(x,1)) for x,y in zip(a[:3],b[:3])]}')
    else: print(k,'target',a,'model none')
