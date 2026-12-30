# painted pictures -> art.js. sprites.json: id -> {src,flip,H,K,mouths,eyes (fractions of the picture),box}
import json,os,sys,base64,colorsys,numpy as np
from multiprocessing import Pool
import px
ACC=dict(west=[(.055,.19)],lung=[(.20,.56)],wyvern=[(0,.055),(.92,1)],hydra=[(.17,.46)],drake=[(0,.17),(.95,1)],lind=[(.40,.62)],sea=[(.42,.60)],feather=[(.78,.985)])
RAMP=dict(chili=['#3d0a12','#b3221a','#ff7a1c','#ffd35a','#fff6cf'],fish=['#0a1f4a','#1560b0','#22b8e6','#8af4f4','#ffffff'],berry=['#2b1f63','#7a55d6','#b98cff','#e7ccff','#ffffff'],meat=['#2c0418','#940c36','#f42a55','#ff8ea3','#fff0f3'])
rgb=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
def cls(p,k):
    o=[]
    for r,g,b in p/255:
        h,l,s=colorsys.rgb_to_hls(r,g,b); v=max(r,g,b); c=v-min(r,g,b); o.append(int(c>(.07 if k=='lung' else .19) and v>.24 and any(a<=h<=z for a,z in ACC[k])))
    L=[q@[.3,.59,.11] for q,x in zip(p,o) if x]; mid=np.median(L) if L else 0
    return [2 if x and q@[.3,.59,.11]>mid else x for q,x in zip(p,o)] # 2: the brighter half, which an inherited second element takes over
def tint(p,c,e):
    R=[rgb(x) for x in RAMP[e]]; L=[x@[.3,.59,.11] for x in R]; q=p.copy(); acc=[v@[.3,.59,.11] for v,k in zip(p,c) if k]
    if not acc: return q
    lo,hi=min(acc),max(acc)
    for i,k in enumerate(c):
        if k: t=((p[i]@[.3,.59,.11]-lo)/max(1,hi-lo))*.86*4+.25; j=min(3,int(t)); q[i]=R[j]+(R[j+1]-R[j])*(t-j)
    return q
hx=lambda p:''.join('%02x%02x%02x'%tuple(int(v) for v in q.clip(0,255)) for q in p)
def pk(G):
    b=[];f=np.where(G<0,31,G).reshape(-1);i=0
    while i<len(f):
        n=1
        while n<8 and i+n<len(f) and f[i+n]==f[i]: n+=1
        b.append(int(f[i])|(n-1)<<5); i+=n
    return base64.b64encode(bytes(b)).decode()
def job(a):
    import hashlib,pickle; k='pc/s'+hashlib.md5((repr(a)+str(os.path.getmtime(a[1]['src']))+open('px.py').read()+open('pack2.py').read()).encode()).hexdigest()
    if os.path.exists(k): return pickle.load(open(k,'rb'))
    r=_job(a); pickle.dump(r,open(k,'wb')); return r
def _job(a):
    n,d=a
    try:
        k=n.rstrip('0123456789zfh'); im,m=px.cut(d['src'],d.get('flip',0),d.get('box'),d.get('holes',1),d.get('erase',())); yy,xx=np.where(m); hh=min(d['H'],int(d.get('maxW',128)*(yy.max()-yy.min())/(xx.max()-xx.min()))); G,p=px.sprite(im,m,hh,d.get('K',28),**d.get('tone',{}))
        ys,xs=np.where(m); w,h=im.size; f=lambda L:[[round(((1-x if d.get('flip') else x)*w-xs.min())/(xs.max()+1-xs.min())*(G.shape[1]-2)+1),round((y*h-ys.min())/(ys.max()+1-ys.min())*(G.shape[0]-2)+1)] for x,y in L]
        c=cls(p[:-1],k)+[0]; return n,dict(c=''.join(map(str,c)),w=G.shape[1],h=G.shape[0],m=f(d.get('mouths',[])),e=f(d.get('eyes',[])),p=[hx(p)]+[hx(tint(p,c,e)) for e in RAMP],d=pk(G)),G,p,c
    except Exception as e: import traceback; traceback.print_exc(); return n,None,0,0,0
if __name__=='__main__':
    J=json.load(open('sprites.json')); 
    with Pool(3) as q: R=q.map(job,J.items(),1)
    O={n:r for n,r,*_ in R if r}; open(sys.argv[1],'w').write('// The dragons, painted and then snapped to pixels. Made by design/sprites/pack.py\nwindow.ART='+json.dumps(O,separators=(',',':'))+';\n'); print(len(O),'sprites',os.path.getsize(sys.argv[1])//1024,'KB')
    if len(sys.argv)>2:
        from PIL import Image
        C=Image.new('RGB',(5*340,len(sys.argv[3:])*300),'#7bb8dc')
        for y,n in enumerate(sys.argv[3:]):
            _,r,G,p,c=[x for x in R if x[0]==n][0]
            for i,q in enumerate([p]+[tint(p,c,e) for e in RAMP]): s=px.show(G,q,2); C.paste(s,(i*340+5,y*300+295-s.height),s)
        C.save(sys.argv[2])
