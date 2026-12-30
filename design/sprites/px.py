# rich painting -> pixel sprite. keeps darks and glow readable at 100-130 px
import numpy as np
from PIL import Image,ImageEnhance,ImageFilter
from scipy import ndimage as nd
from sklearn.cluster import KMeans
import seg
INK=(14,8,22)
def lab(q): return np.asarray(Image.fromarray(q.clip(0,255).astype('u1').reshape(-1,1,3)).convert('LAB')).reshape(-1,3).astype(float)
def cut(path,flip=False,box=None,holes=True,erase=()):
    raw=Image.open(path); al=np.asarray(raw.getchannel('A'))>127 if raw.mode=='RGBA' else None; im=raw.convert('RGB')
    if flip: im=im.transpose(0)
    if flip and al is not None: al=al[:,::-1]
    m=al.copy() if al is not None else seg.mask(im)>.5
    for a,b,c,e in erase: h,w=m.shape; m[int(b*h):int(e*h),int((1-c if flip else a)*w):int((1-a if flip else c)*w)]=0
    L,k=nd.label(m); s=nd.sum(m,L,range(1,k+1)); m=np.isin(L,[i+1 for i,v in enumerate(s) if v>.01*max(s)])
    a=np.asarray(im).astype(int); t=a.reshape(-1,3); e=np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3),a[:,:8].reshape(-1,3),a[:,-8:].reshape(-1,3)]); lo=e.min(1).min(); pale=((a.max(2)-a.min(2))<14)&(a.min(2)>max(150,np.percentile(e,3)-8)) # see-through gaps the model missed
    G,n=nd.label(nd.binary_opening(pale&m,iterations=2)); z=nd.sum(G>0,G,range(1,n+1)); flat=nd.standard_deviation(a.mean(2),G,range(1,n+1)) if n else []
    if holes and al is None: m&=~nd.binary_dilation(np.isin(G,[i+1 for i,v in enumerate(z) if v>220 and flat[i]<9]),iterations=3)
    if box: 
        w,h=im.size; b=np.zeros_like(m); b[int(box[1]*h):int(box[3]*h),int(box[0]*w):int(box[2]*w)]=1; m&=b
    return im,m
def sprite(im,m,H,K=28,sat=1.12,con=1.15,bri=1.12):
    im=im.filter(ImageFilter.UnsharpMask(6,90,2)); im=ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(bri)).enhance(con)).enhance(sat)
    ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; c=(y1-y0)/H; W=int(np.ceil((x1-x0)/c)); a=np.asarray(im).astype(float); S=5
    gx=(x0+(np.arange(W*S)+.5)/S*c).clip(0,a.shape[1]-1).astype(int); gy=(y0+(np.arange(H*S)+.5)/S*c).clip(0,a.shape[0]-1).astype(int); A=a[np.ix_(gy,gx)]; M=m[np.ix_(gy,gx)]
    B=A.reshape(H,S,W,S,3).transpose(0,2,1,3,4).reshape(H*W,S*S,3); Q=M.reshape(H,S,W,S).transpose(0,2,1,3).reshape(H*W,S*S); on=(Q.mean(1)>.42).reshape(H,W)
    on=on|(nd.uniform_filter(on.astype(float),3)>.75); on=on.reshape(-1); L,k=nd.label(on.reshape(H,W),np.ones((3,3))); s=nd.sum(L>0,L,range(1,k+1)); on=np.isin(L,[i+1 for i,v in enumerate(s) if v>25]).reshape(-1)
    # each cell takes its most vivid-leaning middle colour, so thin gold and glow lines survive
    sub=B[on]; q=Q[on].astype(float)+1e-3; sa=sub.max(2)-sub.min(2); lu=sub@[.3,.59,.11]; w=q*(1+sa/90+np.abs(lu-np.median(lu,1,keepdims=True))/70); col=(sub*w[...,None]).sum(1)/w.sum(1)[:,None]
    l=lab(col)*[.8,1.3,1.3]; km=KMeans(K,n_init=4,random_state=3).fit(l); pal=np.array([np.median(col[km.labels_==i],0) for i in range(K)]); g=np.full(H*W,-1); g[np.where(on)[0]]=km.labels_; g=g.reshape(H,W)
    # drop lone pixels unless they really stand out
    P=lab(pal)
    h=g.copy()
    for y in range(1,H-1):
        for x in range(1,W-1):
            if h[y,x]<0: continue
            nb=[v for v in h[y-1:y+2,x-1:x+2].reshape(-1) if v>=0]; 
            if nb.count(h[y,x])==1:
                b=np.bincount(nb).argmax()
                if np.abs(P[b]-P[h[y,x]]).sum()<70: g[y,x]=b
    G=np.full((H+2,W+2),-1); G[1:-1,1:-1]=g; o=(G<0)&nd.binary_dilation(G>=0); G[o]=K; return G,np.vstack([pal,INK])
def show(G,pal,k=1):
    r=np.zeros((*G.shape,4),'u1'); r[G>=0,:3]=pal.clip(0,255).astype('u1')[G[G>=0]]; r[G>=0,3]=255; return Image.fromarray(r).resize((G.shape[1]*k,G.shape[0]*k),0)
if __name__=='__main__':
    import sys
    C=Image.new('RGB',(560*(len(sys.argv)-2),560),'#6db4e0')
    for i,f in enumerate(sys.argv[2:]):
        im,m=cut(f.lstrip('-'),f[0]=='-'); s=show(*sprite(im,m,130),4); s.thumbnail((560,550),0); C.paste(s,(i*560,555-s.height),s)
    C.save(sys.argv[1])
