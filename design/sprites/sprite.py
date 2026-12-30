# painted dragon -> pixel sprite: cut out, one colour per cell, small palette, dark outline
import numpy as np, colorsys
from PIL import Image, ImageEnhance
from scipy import ndimage as nd
from sklearn.cluster import KMeans
INK=(30,12,36)
def cut(path):
    im=Image.open(path).convert('RGB'); a=np.asarray(im).astype(float); mx,mn=a.max(2),a.min(2)
    bgc=np.median(np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3)]),0); near=(np.abs(a-bgc).max(2)<30)|((mx-mn<26)&(mn>165))
    lab,n=nd.label(near); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}; sz=nd.sum(near,lab,range(n+1)); hole=[i for i in range(1,n+1) if i in edge or (sz[i]>500 and np.abs(a[lab==i].mean(0)-bgc).max()<(7 if 'lung0' in path else 20 if '3_' in path or '4_' in path else 9.5))]
    m=~np.isin(lab,hole); m=nd.binary_opening(m,iterations=2); L,k=nd.label(m); s=nd.sum(m,L,range(1,k+1)); m=np.isin(L,[i+1 for i,v in enumerate(s) if v>.012*max(s)]); return im,m
def sprite(path,H,K=22,box=None):
    im,m=cut(path); m2=nd.binary_erosion(m,iterations=2); ys,xs=np.where(m2); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; c=(y1-y0)/H; W=int(np.ceil((x1-x0)/c)); a=np.asarray(ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.12)).enhance(1.18)).astype(float)
    S=7; gx=(x0+(np.arange(W*S)+.5)/S*c).clip(0,767).astype(int); gy=(y0+(np.arange(H*S)+.5)/S*c).clip(0,767).astype(int); A=a[np.ix_(gy,gx)]; M=m2[np.ix_(gy,gx)]
    B=A.reshape(H,S,W,S,3).transpose(0,2,1,3,4).reshape(H*W,S*S,3); Q=M.reshape(H,S,W,S).transpose(0,2,1,3).reshape(H*W,S*S); on=Q.mean(1)>.5
    lab=lambda q:np.asarray(Image.fromarray(q.clip(0,255).astype('u1').reshape(-1,1,3)).convert('LAB')).reshape(-1,3).astype(float)-[0,128,128]
    px=B[on].reshape(-1,3); w=np.array([.75,1.2,1.2]); km=KMeans(K,n_init=2,random_state=2).fit(lab(px[::5])*w); g=np.full(H*W,-1); pal=np.array([np.median(px[::5][km.labels_==k],0) for k in range(K)]); lum=pal@[.3,.59,.11]; bonus=np.where(lum<48,1.5,np.where(lum>215,1.45,1))
    ids=np.where(on)[0]; CC=km.cluster_centers_; D=lab(B[ids].reshape(-1,3))*w; L=np.concatenate([((d[:,None]-CC)**2).sum(2).argmin(1) for d in np.array_split(D,max(1,len(D)//60000))]).reshape(len(ids),-1)
    n=np.stack([((L==k)&Q[ids]).sum(1) for k in range(K)],1)*bonus; g[ids]=n.argmax(1)
    g=g.reshape(H,W)
    for _ in range(2):
        h=g.copy()
        for y in range(1,H-1):
            for x in range(1,W-1):
                if h[y,x]<0: continue
                nb=[v for v in (h[y-1,x],h[y+1,x],h[y,x-1],h[y,x+1]) if v>=0]
                if len(nb)>2 and h[y,x] not in nb: b=np.bincount(nb); g[y,x]=b.argmax() if b.max()>1 else g[y,x]
    G=np.full((H+2,W+2),-1); G[1:-1,1:-1]=g; o=(G<0)&nd.binary_dilation(G>=0); G[o]=K; return G,np.vstack([pal,INK])
EL={'ember':None,'tide':(.565,.50,.13),'moon':(.70,.62,.12),'obsidian':(.73,.965,.125)}
def recolour(pal,el):
    if not EL[el]: return pal
    out=[]
    for r,g,b in pal/255:
        h,l,s=colorsys.rgb_to_hls(r,g,b)
        if s<.22 or l<.12: nh,nl,ns=h,l,s
        elif h<.045 or h>.88: nh=EL[el][0]; nl,ns={'tide':(l,min(s,.78)),'moon':(min(.93,l*.75+.40),.38),'obsidian':(l*.52,.32)}[el]
        elif h<.125: nh=EL[el][1]; nl,ns={'tide':(l,.62),'moon':(l*.9+.06,.50),'obsidian':(l*.86,.80)}[el]
        else: nh,nl,ns={'tide':(.50,min(.95,l*.8+.2),.45),'moon':(.93,min(.96,l*.8+.2),.55),'obsidian':(.115,l*.80,.55)}[el]
        out.append([v*255 for v in colorsys.hls_to_rgb(nh%1,nl,ns)])
    return np.array(out)
def show(G,pal,k=1):
    r=np.zeros((*G.shape,4),'u1'); r[G>=0,:3]=pal.clip(0,255).astype('u1')[G[G>=0]]; r[G>=0,3]=255; return Image.fromarray(r).resize((G.shape[1]*k,G.shape[0]*k),0)
if __name__=='__main__':
    C=Image.new('RGB',(1960,1100),'#8fc4d8'); x=10
    for f,H in (('r_west.png',112),('r_lung.png',112),('r_hydra.png',92),('r_baby.png',74)):
        G,p=sprite(f,H); s=show(G,p,4); C.paste(s,(x,20),s); 
        if f!='r_baby.png':
            for j,e in enumerate(('tide','moon','obsidian')): q=show(G,recolour(p,e),2); C.paste(q,(x+j*0+ (0 if j<2 else 240),520+(j%2)*260),q)
        x+=490
    C.save('o.png')
