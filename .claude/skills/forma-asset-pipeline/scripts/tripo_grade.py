"""Per-class colour grade of a Tripo base-colour texture from review numbers.
For each class: texels in an HSV mask are multiplied by concept_rgb / render_rgb
(the review_asset class means), so the render moves to the concept colour and the
texture detail is kept. Usage: tripo_grade.py tex_in.png tex_out.jpg"""
import sys
import numpy as np
from PIL import Image
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
hsv=np.asarray(Image.open(sys.argv[1]).convert('HSV')).astype(np.float32)/255
H,S,V=hsv[...,0]*360,hsv[...,1],hsv[...,2]
h=lambda c: np.array([int(c[i:i+2],16) for i in (1,3,5)],np.float32)
CLS=[  # name, mask, concept, render (review r-tripo1)
 ('roof',(H>12)&(H<32)&(S>0.55)&(V>0.6),'#C66234','#DA6C34'),
 ('plaster',(H>32)&(H<50)&(S>0.35)&(V>0.6),'#D79E48','#E7AD51'),
 ('door',(H>5)&(H<35)&(V<0.42)&(V>0.12)&(S>0.4),'#805033','#5A2C1C'),
]
out=im.copy()
for n,m,c,r in CLS:
    g=0.6 if n=='door' else 1.0; ratio=np.clip(1+g*(h(c)/h(r)-1),0.6,1.6); out[m]=im[m]*ratio; print(n,int(m.sum()),ratio.round(2))
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(sys.argv[2],quality=92)
