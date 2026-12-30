from comp import *
# hydra: whole necks, all growing from the same shoulders
h=cutout('con/hydra_i5.png'); neck=piece(h,[(.42,.14),(.72,.14),(.78,.32),(.72,.38),(.655,.42),(.645,.62),(.60,.70),(.55,.70),(.545,.45),(.54,.30),(.42,.20)]); pv=(.595,.64)
NS=1.
N=lambda ang,sc,to=(.58,.60),k=.8:turn(neck,pv,(.5+(to[0]-.5)*NS,.985+(to[1]-.93)*NS),ang,sc*NS,dark=k)
dn=lambda p,s=.74,y=.985:turn(p,(.5,.93),(.5,y),0,s)
NS=.74
stack([q for q in (N(-34,.98,(.55,.62),.62),N(24,1.02,(.62,.60),.7),N(-14,1.22,(.57,.62),.8),dn(h))],'in3/c_hydra3.png')
NS=.52
stack([q for q in (N(-62,.95,(.50,.64),.55),N(-40,1.18,(.53,.63),.6),N(38,1.10,(.64,.60),.6),N(-20,1.42,(.56,.62),.72),N(18,1.36,(.61,.60),.75),N(-2,1.62,(.585,.62),.85),dn(h,.52))],'in3/c_hydra4.png')
# feathered god: the leviathan's fierce pose in teal and gold, with real wings
Q=cutout('con/sea_i5.png'); a=np.asarray(Q).astype(float).copy(); a[int(.885*S):,:,3]=0
import colorsys
hsv=np.asarray(Image.fromarray(a[...,:3].astype('u1')).convert('HSV')).astype(float).copy(); H,Sx,V=hsv[...,0]/255,hsv[...,1],hsv[...,2]
vio=(H>.66)&(H<.82); cy=(H>.42)&(H<.62); mag=(H>=.82)
nh=np.where(vio,.47,np.where(cy,.115,np.where(mag,.93,H))); hsv[...,0]=nh*255; hsv[...,1]=np.where(cy,np.minimum(Sx,190),np.where(vio,np.minimum(Sx,215),np.where(mag,np.minimum(Sx,205),Sx))); hsv[...,2]=np.where(vio,V*.85,np.where(cy,V*.96,np.where(mag,V*.85,V)))
a[...,:3]=np.asarray(Image.fromarray(hsv.astype('u1'),'HSV').convert('RGB')); Q=Image.fromarray(a.astype('u1'))
FS=(1.,.5,.88,.5,.88)
def feathers(x,y,a0,a1,n,l,w,k=1.,curve=.0):
    z,ax,ay,bx,by=FS; x,y,l,w=bx+(x-ax)*z,by+(y-ay)*z,l*z,w*z
    im=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(im); C=[((150,14,84),(214,30,118)),((8,74,72),(18,132,122)),((120,74,10),(226,168,48))]
    for ring,(ls,ci) in enumerate(((1,0),(.72,1),(.45,2))):
        for i in range(n):
            t=i/(n-1); g=a0+(a1-a0)*t; L=l*ls*(.62+.38*math.sin(3.14*(.25+.6*(1-t)))); b=np.array([x,y]); lo,hi=C[(ci+(i%2 if ring==0 else 0))%3]
            for sc,c in((1,(14,10,20)),(.82,lo)):
                P=[]
                for side in(1,-1):
                    for j in range(13) if side==1 else range(12,-1,-1):
                        u=j/12; g2=np.deg2rad(g+curve*u*u); c0=b+np.array([math.sin(np.deg2rad(g+curve*u*.5)),-math.cos(np.deg2rad(g+curve*u*.5))])*L*u*(1 if sc==1 else .985); nn=np.array([math.cos(g2),math.sin(g2)]); r=w*sc*(math.sin(3.14*min(1,.12+u*.88))**.6)*(1-.25*u); P.append(tuple((c0+nn*side*r)*S))
                d.polygon(P,fill=tuple(int(v*k) for v in c))
            P=[tuple((b+np.array([math.sin(np.deg2rad(g+curve*u*.5)),-math.cos(np.deg2rad(g+curve*u*.5))])*L*u)*S) for u in (.1,.4,.7,.95)]; d.line(P,fill=tuple(int(v*k) for v in hi),width=7)
    return im
f=lambda p,s=.8:turn(p,(.5,.88),(.60,.97),0,s)
def god(out,g,make):
    global FS
    FS=(g,.5,.88,.62,.975); q=turn(Q,(.5,.88),(.62,.975),0,g); tail=feathers(.13,.60,-60,40,7,.20,.020,.95,14); b,a=make(); stack([tail]+b+[q]+a,out); FS=(1.,.5,.88,.5,.88)
F_=feathers
god('in3/c_feather1.png',.72,lambda:([F_(.60,.50,-66,-6,6,.34,.028,.62,-24)],[F_(.50,.56,-90,-34,7,.36,.030,1,-24)]))
god('in3/c_feather2.png',.70,lambda:([F_(.60,.50,-70,10,8,.52,.030,.62,-24),F_(.70,.24,-88,8,8,.24,.020,1.,-18)],[F_(.50,.56,-96,-22,9,.52,.032,1,-24)]))
god('in3/c_feather3.png',.58,lambda:([F_(.62,.48,-62,26,9,.66,.032,.6,-24),F_(.70,.24,-88,8,8,.26,.020,1.,-18)],[F_(.50,.62,-122,-62,7,.46,.030,.85,-20),F_(.52,.52,-92,-14,10,.62,.034,1,-24)]))
god('in3/c_feather4.png',.48,lambda:([F_(.62,.46,-50,44,11,.86,.036,.5,-20),F_(.60,.50,-72,14,9,.70,.034,.7,-24),F_(.70,.25,-96,22,11,.36,.024,1.,-16)],[F_(.50,.64,-130,-72,8,.54,.032,.8,-20),F_(.52,.54,-100,-18,11,.78,.036,1,-24)]))
# flight
def recol(p):
    a=np.asarray(p).copy(); h=np.asarray(Image.fromarray(a[...,:3]).convert('HSV')).astype(float).copy(); H,Sx,V=h[...,0]/255,h[...,1],h[...,2]; v=(H>.64)&(H<.86); c=(H>.42)&(H<.62); m=(H>=.86)
    h[...,0]=np.where(v,.47,np.where(c,.115,np.where(m,.93,H)))*255; h[...,1]=np.where(c,np.minimum(Sx,190),np.minimum(Sx,210)); h[...,2]=V*.9; a[...,:3]=np.asarray(Image.fromarray(h.astype('u1'),'HSV').convert('RGB')); return Image.fromarray(a)
F=recol(cutout('new/sea2_fly.png')); FS=(.72,.5,.5,.52,.72)
stack([feathers(.64,.44,-40,24,9,.52,.030,.62,-20),feathers(.10,.48,-140,-40,7,.16,.018,.95,10),turn(F,(.5,.5),(.52,.72),0,.72),feathers(.58,.47,-78,-4,10,.56,.034,1,-24)],'in3/c_feather2_fly.png')
def cloud(src,out,flip=False,sc=.8):
    c=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(c); B=[(.14,.84,.085),(.26,.80,.10),(.40,.83,.12),(.56,.80,.13),(.70,.83,.11),(.83,.85,.08),(.30,.88,.09),(.50,.90,.10),(.66,.89,.09)]
    for k,(dx,col) in enumerate((((0,.012),(150,170,205)),((0,0),(214,226,242)),((-.008,-.022),(255,255,255)))):
        for x,y,r in B: r=r-(0 if k<2 else .012); d.ellipse([(x-r+dx[0])*S,(y-r*.75+dx[1])*S,(x+r+dx[0])*S,(y+r*.75+dx[1])*S],fill=col)
    p=cutout(src,flip); b=p.getbbox(); p=turn(p,((b[0]+b[2])/2/S,b[3]/S),(.49,.80),0,sc); front=Image.new('RGBA',(S,S)); 
    o=Image.new('RGBA',(S,S)); o.alpha_composite(c); o.alpha_composite(p); q=o.crop(o.getbbox()); z=min(940/q.width,940/q.height); q=q.resize((int(q.width*z),int(q.height*z)),Image.LANCZOS); im=Image.new('RGBA',(S,S)); im.paste(q,((S-q.width)//2,S-40-q.height)); im.save(out)
cloud('con/hydra_i5.png','in3/fly_hydra2.png',sc=.82); cloud('new/drake2_idle.png','in3/fly_drake2.png',sc=.8)
