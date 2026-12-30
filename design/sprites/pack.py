# painted pictures -> art.js, the game's sprites. Each: size, mouths, palettes per element, packed pixels
import json,os,base64,sys,numpy as np,colorsys
from multiprocessing import Pool
from PIL import Image
import sprite as S
M=json.load(open('meta.json')); K=['west','lung','wyvern','hydra','drake','lind','sea','feather']
TALL={k:[60,86,106,120,130] for k in K}; TALL.update(lung=[34,90,110,122,130],hydra=[52,74,96,108,112],drake=[50,66,82,106,122],wyvern=[60,86,108,128,136],lind=[56,84,104,114,122],sea=[56,84,104,118,126])
FLY=[.60,.74,.86,.94,1.0]; FT=dict(west=62,lung=40,wyvern=62,hydra=78,drake=66,lind=34,sea=42,feather=66)
def cls(p):
    o=[]
    for r,g,b in p/255:
        h,l,s=colorsys.rgb_to_hls(r,g,b); o.append(0 if s<.22 or l<.12 else 3 if .045<=h<=.17 and l>.70 else 2 if .045<=h<.17 else 1 if h<.045 or h>.88 else 0)
    return o
def tint(p,c,el):
    o=[]
    for (r,g,b),k in zip(p/255,c):
        h,l,s=colorsys.rgb_to_hls(r,g,b)
        if k==1: h,l,s={'t':(.575,l,min(s,.80)),'m':(.70,min(.95,l*.70+.46),.42),'o':(.735,l*.50,.34)}[el]
        elif k==2: h,l,s={'t':(.49,l,.66),'m':(.62,min(.9,l*.75+.26),.70),'o':(.965,l*.84,.82)}[el]
        elif k==3: h,l,s={'t':(.50,min(.95,l*.7+.28),.55),'m':(.93,min(.95,l*.6+.38),.75),'o':(.115,l*.80,.58)}[el]
        elif el=='m' and l<.3: h,l,s=.72,l*.9+.08,max(s,.3)
        o.append([v*255 for v in colorsys.hls_to_rgb(h%1,l,s)])
    return np.array(o)
hx=lambda p:''.join('%02x%02x%02x'%tuple(int(v) for v in q.clip(0,255)) for q in p)
def pack(G):
    b=[]; f=np.where(G<0,31,G).reshape(-1); i=0
    while i<len(f):
        n=1
        while n<8 and i+n<len(f) and f[i+n]==f[i]: n+=1
        b.append(int(f[i])|(n-1)<<5); i+=n
    return base64.b64encode(bytes(b)).decode()
def rec(G,p,m): c=cls(p); return dict(w=G.shape[1],h=G.shape[0],m=[[round(x*(G.shape[1]-2)+1),round(y*(G.shape[0]-2)+1)] for x,y in m],c=''.join(map(str,c)),p=[hx(p)]+[hx(tint(p,c,e)) for e in 'tmo'],d=pack(G))
def job(a):
    name,src,H,kind=a
    try:
        if kind=='face':
            im,m=S.cut(f'out/{src}.png'); ys,xs=np.where(m); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); mm=M[src]; u=mm[-1][0]*(y1-y0); mx,my=mm[-2]; X=x0+mx*(x1-x0); Y=y0+my*(y1-y0)
            a=np.asarray(im).copy(); a[~m]=(244,244,244); bx=(int(X-50*u),int(Y-28*u),int(X+10*u),int(Y+14*u)); im=Image.fromarray(a); C=Image.new('RGB',(bx[2]-bx[0],bx[3]-bx[1]),(244,244,244)); C.paste(im,(-bx[0],-bx[1])); W=768; q=C.resize((W,int(W*C.height/C.width)),Image.LANCZOS); Z=Image.new('RGB',(768,768),(244,244,244)); Z.paste(q,(0,768-q.height)); f=f'/tmp/face_{name}.png'; Z.save(f); G,p=S.sprite(f,H,24); return name,rec(G,p,[])
        G,p=S.sprite(f'out/{src}.png',H,24 if H>70 else 20); return name,rec(G,p,M[src][:-1])
    except Exception as e: print(name,repr(e)); return name,None
J=[]
for k in K:
    for i in range(5):
        if os.path.exists(f'out/{k}{i}_idle.png'): J.append((f'{k}{i}',f'{k}{i}_idle',TALL[k][i],'idle'))
        s=0 if i==0 else 2
        if os.path.exists(f'out/{k}{s}_sleep.png'): J.append((f'{k}{i}z',f'{k}{s}_sleep',round([30,38,46,50,54][i]*(1.15 if k in('hydra','drake','lind','sea','feather','lung') and i else 1)),'sleep'))
        if os.path.exists(f'out/{k}{s}_fly.png'): J.append((f'{k}{i}f',f'{k}{s}_fly',round(FT[k]*FLY[i]*.92),'fly'))
        if i>0 and os.path.exists(f'out/{k}{i}_idle.png'): J.append((f'{k}{i}h',f'{k}{i}_idle',96,'face'))
if __name__=='__main__':
    os.environ['OMP_NUM_THREADS']='1'
    with Pool(3) as q: R=dict(x for x in q.map(job,J) if x[1])
    open(sys.argv[1],'w').write('// The dragons, painted and then snapped to pixels. Made by design/sprites/pack.py\nwindow.ART='+json.dumps(R,separators=(',',':'))+';\n'); print(len(R),'sprites',os.path.getsize(sys.argv[1])//1024,'KB')
