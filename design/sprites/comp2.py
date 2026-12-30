from comp import *
import random
def hook(im,p,ang,s,col=(150,16,22),hi=(255,96,70)): # scorpion sting: bulb and a curved needle
    d=ImageDraw.Draw(im); a=np.deg2rad(ang); R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); f=lambda x,y:tuple((np.array(p)+R@np.array([x,y])*s)*S)
    pts=[(-.04,-.05),(.02,-.075),(.08,-.06),(.13,-.02),(.16,.05),(.165,.13),(.13,.07),(.09,.045),(.04,.05),(-.02,.045)]; d.polygon([f(x*1.12-.005,y*1.15) for x,y in pts],fill=(24,8,12)); d.polygon([f(*q) for q in pts],fill=col); d.polygon([f(*q) for q in [(-.01,-.04),(.05,-.055),(.10,-.025),(.13,.03),(.08,-.005),(.02,-.015)]],fill=hi)
def flame(d,x,y,w,h,c,k=0):
    P=[(-.5,0),(-.42,-.3),(-.55,-.55),(-.2,-.5),(-.12,-1),(.1,-.62),(.32,-.8),(.3,-.4),(.5,-.2),(.42,0)]; d.polygon([((x+a*w)*S,(y+b*h)*S) for a,b in P],fill=c)
def blade(d,x,y,g,l,w,glow=None):
    a=np.deg2rad(g); v=np.array([math.sin(a),-math.cos(a)]); n=np.array([-v[1],v[0]]); b=np.array([x,y]); t=b+v*l+n*l*.22; m=b+v*l*.55
    d.polygon([tuple(z*S) for z in (b-n*w,m-n*w*.9-n*.004,t,m+n*w*.75,b+n*w)],fill=(16,14,18)); d.polygon([tuple(z*S) for z in (b-n*w*.75,m-n*w*.62,t-v*.02,m+n*w*.45,b+n*w*.7)],fill=(226,214,184)); d.polygon([tuple(z*S) for z in (b+n*w*.05,m,t-v*.02,m+n*w*.45,b+n*w*.7)],fill=(150,132,104))
    if glow: d.line([tuple(b*S),tuple((b+v*l*.5)*S)],fill=glow,width=int(w*S*.28))
L=cutout('con/lind_i5.png')
# keep the ground shadow out
a=np.asarray(L).copy(); a[int(.855*S):,:int(.55*S),3]=0; a[int(.872*S):,int(.64*S):,3]=0; L=Image.fromarray(a)
back=[(.10,.70,-30,.12),(.16,.725,-22,.17),(.23,.725,-16,.22),(.30,.72,-14,.26),(.37,.715,-18,.28),(.44,.70,-24,.27),(.47,.62,-42,.24),(.46,.53,-58,.22),(.47,.44,-64,.20),(.50,.35,-62,.17)]
C=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(C)
for x,y,g,l in back: blade(d,x,y+.02,g,l*.85,.024)
stack([C,L],'in3/c_lind3.png')
C=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(C)
for i,(x,y,g,l) in enumerate(back): flame(d,x-.01,y+.03,.10,l*1.35,(20,120,150)); flame(d,x,y+.03,.065,l*1.0,(80,240,240))
for x,y,g,l in back: blade(d,x,y+.03,g,l*1.15,.030,(90,240,240))
H=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(H)
for x,y,g,l in((.60,.22,-62,.36),(.635,.20,-40,.34),(.68,.20,-18,.27),(.72,.215,4,.18)): blade(d,x,y+.03,g,l,.022,(90,240,240))
stack([C,H,L],'in3/c_lind4.png')
Q=cutout('con/sea_i5.png'); a=np.asarray(Q).copy(); a[int(.885*S):,:,3]=0; Q=Image.fromarray(a); W4=cutout('new/sea4_idle.png'); wing=piece(W4,[(0,.20),(.42,.20),(.43,.38),(.34,.52),(.22,.66),(.10,.60)]); pv=(.41,.36)
def lure(c):
    t,P=tube([(.64,.32),(.60,.17),(.70,.075),(.85,.10)],.010,.005,(70,20,110),(24,8,40)); d=ImageDraw.Draw(t); x,y=P[-1]; 
    for r,k in((.055,(30,150,170)),(.042,(90,245,235)),(.022,(255,255,255))): d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=k)
    return t
dn=lambda p:turn(p,(.5,.9),(.5,.98),0,.86)
stack([lure(0),dn(turn(wing,pv,(.56,.52),4,.95)),dn(Q)],'in3/c_sea3.png')
stack([lure(0),dn(turn(wing,pv,(.60,.42),28,1.2,dark=.8)),dn(turn(wing,pv,(.56,.56),-8,1.05)),dn(Q),dn(turn(wing,pv,(.60,.60),-24,.5))],'in3/c_sea4.png')
w=Image.open('new/wyvern3_idle.png').convert('RGB').resize((S,S)); d=ImageDraw.Draw(w); bg=w.getpixel((10,10)); d.polygon([(.555*S,.0),(.86*S,.06*S),(.84*S,.20*S),(.66*S,.15*S),(.585*S,.115*S)],fill=bg); w=w.convert('RGBA'); hook(w,(.60,.085),14,.8); w.convert('RGB').save('in3/c_wyvern3b.png')
w=Image.open('new/wyvern4_idle.png').convert('RGB').resize((S,S)); d=ImageDraw.Draw(w); d.polygon([(.395*S,.03*S),(.62*S,.03*S),(.58*S,.10*S),(.42*S,.14*S)],fill=bg); d.polygon([(.67*S,.12*S),(.84*S,.27*S),(.80*S,.30*S),(.65*S,.24*S)],fill=bg); w=w.convert('RGBA'); hook(w,(.415,.095),8,.75); hook(w,(.68,.19),22,.75); w.convert('RGB').save('in3/c_wyvern4b.png')
