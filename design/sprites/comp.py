# extra heads, wings, tails, crystals: built from the finished portraits, then painted over
import numpy as np,math
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import px
S=1024; BG=(244,244,244)
def cutout(f,flip=False):
    import os,hashlib; k='cache/'+hashlib.md5((f+str(flip)+str(os.path.getmtime(f))).encode()).hexdigest()+'.png'
    if os.path.exists(k): return Image.open(k).convert('RGBA')
    o=_cut(f,flip); o.save(k); return o
def _cut(f,flip=False):
    im,m=px.cut(f); im=im.convert('RGBA'); im.putalpha(Image.fromarray((m*255).astype('u1')).filter(ImageFilter.GaussianBlur(.8)))
    if flip: im=im.transpose(0)
    return im.resize((S,S),Image.LANCZOS)
def piece(im,poly):
    k=Image.new('L',(S,S)); ImageDraw.Draw(k).polygon([(x*S,y*S) for x,y in poly],fill=255); k=k.filter(ImageFilter.GaussianBlur(2)); o=im.copy(); o.putalpha(ImageChops.multiply(im.getchannel('A'),k)); return o
def turn(p,piv,to,ang=0,sc=1,flip=False,dark=1): # move piece so that piv lands on `to`
    a=np.deg2rad(ang); c,s=math.cos(a)/sc,math.sin(a)/sc; X,Y=to[0]*S,to[1]*S; U,V=piv[0]*S,piv[1]*S; f=-1 if flip else 1
    o=p.transform((S,S),Image.AFFINE,(c*f,s*f,U-(c*X+s*Y)*f,-s,c,V-(-s*X+c*Y)),Image.BICUBIC)
    if dark!=1: r=o.convert('RGB').point(lambda v:int(v*dark)).convert('RGBA'); r.putalpha(o.getchannel('A')); o=r
    return o
def stack(parts,f,scale=1,off=(0,0)):
    c=Image.new('RGBA',(S,S))
    for p in parts: c.alpha_composite(p)
    b=c.getbbox(); c=c.crop(b); q=min(940/c.width,940/c.height); c=c.resize((int(c.width*q),int(c.height*q)),Image.LANCZOS); o=Image.new('RGB',(S,S),BG); o.paste(c,((S-c.width)//2,S-40-c.height),c); o.save(f)
def tube(pts,w0,w1,col,edge):
    im=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(im); n=60
    P=[]
    for i in range(n+1):
        t=i/n*(len(pts)-1); k=min(int(t),len(pts)-2); u=t-k; g=lambda j:np.array(pts[max(0,min(len(pts)-1,j))]); a,b,c,e=g(k-1),g(k),g(k+1),g(k+2); P.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-e)*u*u+(-a+3*b-3*c+e)*u**3))
    for co,sh in((edge,1),(col,.72)):
        for i,p in enumerate(P): r=(w0+(w1-w0)*i/n)*sh*S; d.ellipse([p[0]*S-r,p[1]*S-r,p[0]*S+r,p[1]*S+r],fill=co)
    return im,P
def gild(p,lo=(96,52,8),hi=(255,206,96),k=2.6): # dark membrane -> beaten gold
    a=np.asarray(p).astype(float).copy(); l=np.clip(a[...,:3].mean(2)/255*k,0,1)[...,None]; a[...,:3]=np.array(lo)*(1-l)+np.array(hi)*l; return Image.fromarray(a.astype('u1'),'RGBA')
if __name__=='__main__':
    # king: one more pair, two more pairs
    w=cutout('con/west_7.png',True); wing=piece(w,[(0,0),(.55,0),(.55,.12),(.40,.20),(.36,.36),(.42,.47),(.30,.52),(.12,.36),(0,.72)])
    piv=(.36,.40)
    stack([turn(gild(wing),piv,(.40,.46),30,1.12),turn(gild(wing),piv,(.52,.40),62,.75,dark=.8),w],'in3/c_west3.png')
    w4=cutout('new/west4_idle.png',True); wing=piece(w4,[(0,0),(.52,0),(.52,.10),(.44,.18),(.38,.34),(.42,.46),(.30,.50),(.12,.36),(0,.75)])
    far=piece(w4,[(.55,0),(.95,0),(.93,.17),(.82,.13),(.72,.11),(.60,.13),(.55,.10)]); near=piece(w4,[(0,0),(.36,.03),(.33,.12),(.31,.30),(.40,.44),(.36,.52),(.28,.62),(.14,.62),(0,.78)])
    stack([turn(gild(wing),piv,(.46,.42),64,1.02,dark=.62),turn(gild(wing),piv,(.42,.44),30,1.15,dark=.78),turn(gild(wing),piv,(.36,.48),-36,1.0,dark=.70),w4,gild(far),gild(near)],'in3/c_west4.png')
    # death wyvern: tails arched overhead
    y=cutout('con/wyvern_i8.png'); tail=piece(y,[(0,.45),(.12,.45),(.16,.76),(.44,.72),(.44,.86),(.1,.88),(0,.8)])
    A=[]
    for k,(pts) in enumerate([[(.42,.78),(.06,.74),(-.02,.36),(.14,.0),(.42,-.12),(.62,-.08)],[(.42,.78),(-.06,.84),(-.18,.45),(-.10,.08),(.08,-.14),(.26,-.22)]]):
        t,P=tube([(a*.66+.23,b*.66+.28) for a,b in pts],.050,.014,(40,22,26),(12,8,12)); d=ImageDraw.Draw(t)
        for i in range(4,58,4):
            p,q=P[i],P[i+1]; n=np.array([(q-p)[1],-(q-p)[0]]); n=n/np.linalg.norm(n); a=p+n*.055*(1-i/90); d.polygon([tuple((p+(q-p)*2)*S),tuple(a*S),tuple((p-(q-p)*2)*S)],fill=(30,16,20))
        e,f=P[-1],P[-4]; v=(e-f)/np.linalg.norm(e-f); n=np.array([-v[1],v[0]]); d.polygon([tuple((e+n*.035)*S),tuple((e+v*.13+n*.03)*S),tuple((e-n*.035)*S)],fill=(220,30,36)); A.append(t)
    y=turn(y,(.5,.9),(.56,.92),0,.8); stack([A[0],y],'in3/c_wyvern3.png'); stack([A[1],A[0],y],'in3/c_wyvern4.png')
    # hydra: six and nine heads
    h=cutout('new/hydra4_idle.png'); a=piece(h,[(.27,.14),(.52,.14),(.52,.36),(.42,.44),(.32,.46),(.30,.30),(.22,.18)]); b=piece(h,[(.47,.20),(.74,.20),(.74,.40),(.62,.40),(.62,.46),(.54,.46),(.52,.34)]); 
    pa,pb=(.36,.43),(.58,.44)
    stack([turn(a,pa,(.55,.42),14,.9,dark=.85),h],'in3/c_hydra3.png')
    stack([turn(a,pa,(.46,.42),-10,1.45,dark=.7),turn(b,pb,(.62,.46),-6,1.4,dark=.75),turn(a,pa,(.68,.50),38,1.0,dark=.85),turn(a,pa,(.27,.46),-34,1.15,dark=.7),h],'in3/c_hydra4.png')
    # drake: crystals, volcano, and a proper tail
    im=Image.open('con/drake_7.png').convert('RGB').resize((S,S)); d=ImageDraw.Draw(im); q=lambda *z:[(x*S,y*S) for x,y in z]; bg=im.getpixel((8,370))
    d.polygon(q((.45,0),(1,0),(1,.70),(.94,.70),(.86,.62),(.78,.46),(.78,.34),(.62,.24),(.56,.17),(.50,.085),(.45,.06)),fill=bg); im.save('in3/tmp.png'); D=cutout('in3/tmp.png',True)
    t,P=tube([(.20,.70),(.10,.72),(.04,.62),(.07,.50),(.15,.43)],.052,.008,(46,34,36),(20,14,18)); d=ImageDraw.Draw(t)
    for i in range(6,54,8):
        p,r=P[i],P[i+1]; n=np.array([(r-p)[1],-(r-p)[0]]); n=n/np.linalg.norm(n); d.polygon([tuple((p-(r-p)*2)*S),tuple((p-n*.075*(1-i/80))*S),tuple((p+(r-p)*2)*S)],fill=(26,18,22))
    for i in range(3,50): p=P[i]; r=.011*(1-i/70)*S; x,z=p*S; d.ellipse([x-r,z-r,x+r,z+r],fill=(255,130+i,24))
    stack([t,D],'in3/c_drake2.png')
    C=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(C)
    for x,y,l,g,wd in((.30,.50,.36,-26,.034),(.38,.46,.46,-10,.042),(.47,.46,.40,8,.038),(.24,.56,.26,-42,.028),(.54,.48,.26,20,.03),(.34,.48,.28,-2,.03)):
        a=np.deg2rad(g); v=np.array([math.sin(a),-math.cos(a)]); n=np.array([-v[1],v[0]]); b0=np.array([x,y+.1]); tp=b0+v*(l+.1); sh=b0+v*(l+.02)
        d.polygon([tuple(z*S) for z in (b0-n*wd,sh-n*wd,tp,sh+n*wd,b0+n*wd)],fill=(190,60,14)); d.polygon([tuple(z*S) for z in (b0,sh,tp,sh+n*wd,b0+n*wd)],fill=(255,150,40)); d.polygon([tuple(z*S) for z in (b0-n*wd*.8,sh-n*wd*.8,sh-n*wd*.4,b0-n*wd*.4)],fill=(255,226,140))
    stack([t,C,D],'in3/c_drake3.png')
    V=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(V)
    for x,y,r,c in((.40,.02,.05,(90,70,74)),(.33,.06,.045,(110,84,84)),(.44,.08,.05,(120,70,60)),(.38,.11,.045,(255,120,30))): d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=c)
    d.polygon(q((.14,.62),(.24,.40),(.31,.17),(.36,.19),(.42,.17),(.46,.18),(.52,.38),(.62,.62)),fill=(44,32,36)); d.polygon(q((.31,.17),(.36,.19),(.42,.17),(.46,.18),(.42,.22),(.34,.22)),fill=(255,210,90))
    for l in([(.36,.19),(.34,.30),(.38,.38),(.33,.52)],[(.42,.19),(.44,.30),(.41,.40),(.47,.54)],[(.45,.19),(.50,.36),(.49,.46),(.54,.56)]): d.line(q(*l),fill=(255,110,20),width=26); d.line(q(*l),fill=(255,214,90),width=10)
    stack([t,V,D],'in3/c_drake4.png')
