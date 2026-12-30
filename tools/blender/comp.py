# Puts the rendered head in front of the fire. comp.py <render> <out> <size> <glow> <padding>
import sys,numpy as np
from PIL import Image,ImageFilter
src,out,N=sys.argv[1],sys.argv[2],int(sys.argv[3]); PAD=float(sys.argv[5]) if len(sys.argv)>5 else 0; M=round(N*(1-2*PAD)); im=Image.new('RGBA',(N,N)); im.paste(Image.open(src).convert('RGBA').resize((M,M),Image.LANCZOS),((N-M)//2,(N-M)//2)); a=np.asarray(im).astype(float)/255
y,x=np.mgrid[0:N,0:N]/N; r=np.hypot((x-.5)*1.0,(y-.50)); rng=np.random.default_rng(4)
def cloud(n,s): 
    o=0
    for k in range(4): o=o+np.asarray(Image.fromarray(rng.random((n*2**k+1,n*2**k+1)).astype('f4')).resize((N,N),Image.BICUBIC))/2**k
    return o/1.875
c=cloud(3,1); g=np.clip(1.12-r*1.75,0,1)**1.5*(.55+.8*c)
bg=np.stack([.05+.95*g,.012+.30*g**1.7,.02+.05*g**2.5],-1)*np.clip(1.15-r*.75,0,1)[...,None]
em=Image.new('L',(N,N)); px=em.load()
from PIL import ImageDraw; d=ImageDraw.Draw(em)
for i in range(90):
    X,Y=rng.random(2)*N; s=(rng.random()**3*3.6+.8)*N/512; d.ellipse([X-s,Y-s*1.3,X+s,Y+s*1.3],fill=int(90+rng.random()*165))
e=np.asarray(em).astype(float)/255; eg=np.asarray(em.filter(ImageFilter.GaussianBlur(N/90))).astype(float)/255
K=float(sys.argv[4]) if len(sys.argv)>4 else 1
bg=bg*K
bg=np.clip(bg+(e+eg*1.6)[...,None]*np.array([1,.55,.18]),0,1)
al=a[...,3:]; rgb=a[...,:3]; im2=bg*(1-al)+rgb*al
hot=np.clip((rgb[...,0]-.80)*4,0,1)*np.clip((rgb[...,0]-rgb[...,2]-.45)*4,0,1)*al[...,0]*(np.abs((y-.5)/(1-2*PAD)-.10)<.13)*(np.abs((x-.5)/(1-2*PAD))<.24)
for s,k in ((N/110,.7),(N/30,.9)):
    b=np.asarray(Image.fromarray((hot*255).astype('u1')).filter(ImageFilter.GaussianBlur(s))).astype(float)/255; im2=1-(1-np.clip(im2,0,1))*(1-np.clip(b[...,None]*np.array([1,.5,.1])*k*1.6,0,1))
im2=np.clip((im2-.5)*1.08+.53,0,1); Image.fromarray((im2*255).astype('u1')).quantize(256,dither=Image.Dither.FLOYDSTEINBERG).save(out,optimize=True)
