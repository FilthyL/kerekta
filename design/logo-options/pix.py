# Turns a picture into real pixel art: one colour per cell, a small palette, no stray pixels. pix.py <in> <out> <grid> <colours> [x0 y0 size]
import sys,numpy as np
from PIL import Image,ImageEnhance,ImageFilter
from sklearn.cluster import KMeans
src,out,N,K=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); im=Image.open(src).convert('RGB')
if len(sys.argv)>5: x,y,s=map(int,sys.argv[5:8]); im=im.crop((x,y,x+s,y+s))
G=float(__import__('os').environ.get('LIFT','1')); im=im.point([int(255*(i/255)**(1/G)) for i in range(256)]*3)
im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.12)).enhance(1.15); C=12; im=im.resize((N*C,N*C),Image.LANCZOS); a=np.asarray(im).astype(float)
cells=a.reshape(N,C,N,C,3).transpose(0,2,1,3,4).reshape(N*N,C*C,3)
lab=lambda c:np.asarray(Image.fromarray(np.clip(c,0,255).astype('u1').reshape(-1,1,3)).convert('LAB')).reshape(-1,3).astype(float)-[0,128,128]
km=KMeans(K,n_init=3,random_state=1).fit(lab(cells.reshape(-1,3)[::7])*[.8,1.15,1.15]); L=km.predict((lab(cells.reshape(-1,3))*[.8,1.15,1.15])).reshape(N*N,C*C)
flat=cells.reshape(-1,3); pal=np.array([np.median(flat[(L.reshape(-1)==k)],0) for k in range(K)]); lum=pal@[.3,.59,.11]
g=np.zeros(N*N,int)
for i in range(N*N): # the commonest colour wins, but thin ink lines and bright glints get extra say
    n=np.bincount(L[i],minlength=K).astype(float); n*=np.where(lum<38,1.55,np.where(lum>225,1.5,1)); g[i]=n.argmax()
g=g.reshape(N,N)
for _ in range(2):
    h=g.copy()
    for y in range(1,N-1):
        for x in range(1,N-1):
            nb=[h[y-1,x],h[y+1,x],h[y,x-1],h[y,x+1]]
            if h[y,x] not in nb: c=np.bincount(nb); g[y,x]=c.argmax() if c.max()>1 else g[y,x]
r=Image.fromarray(pal[g].astype('u1')); r.save(out); r.resize((N*max(1,1024//N),)*2,Image.NEAREST).save(out.replace('.png','_big.png'))
