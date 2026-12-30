from comp import *
Z=2
def spline(P,n):
    P=[np.array(p,float) for p in P]; o=[]
    for i in range(n+1):
        t=i/n*(len(P)-1); k=min(int(t),len(P)-2); u=t-k; g=lambda j:P[max(0,min(len(P)-1,j))]; a,b,c,e=g(k-1),g(k),g(k+1),g(k+2); o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-e)*u*u+(3*b-a-3*c+e)*u**3))
    return o
def wing(arm,n,l0,l1,a0,a1,w,shade=1.,tip=(196,30,112),base=(12,104,100),gold=(222,158,46)):
    """an eagle's wing: one solid sweep. arm runs shoulder -> wingtip; long feathers hang from it and close up edge to edge"""
    im=Image.new('RGBA',(S*Z,S*Z)); d=ImageDraw.Draw(im); A=spline(arm,80); q=lambda c:tuple(int(max(0,min(255,v*shade))) for v in c); M=48
    def end(t,k): # where the feather at t reaches, at k of its length
        b=A[int(t*80)]; a=a0+(a1-a0)*t; L=(l0+(l1-l0)*t**.7)*k; p=b.copy()
        for u in range(8): g=np.deg2rad(a+9*(1-u/8)-5); p=p+np.array([math.sin(g),-math.cos(g)])*L/8
        return p
    def band(k0,k1,c,m,edge=True,lo=0.,hi=1.): # m feathers side by side between two depths, rounded ends
        for i in range(m):
            t0,t1=lo+(hi-lo)*i/m,lo+(hi-lo)*(i+1)/m; P=[end(t0,k0)]; 
            for x in range(9): # rounded tip
                u=x/8; t=t0+(t1-t0)*u; P.append(end(t,k1*(1-.115*(2*u-1)**2*(1.6 if u<.5 else 1))))
            P.append(end(t1,k0)); Q_=[tuple(p*S*Z) for p in P]; f=1+.10*((i%2)*2-1); d.polygon(Q_,fill=q([v*f for v in c])); 
            if edge: d.line(Q_[1:],fill=(8,16,22),width=int(4.5*Z),joint='curve'); m0=end((t0+t1)/2,k0+.05),end((t0+t1)/2,k1*.93); d.line([tuple(p*S*Z) for p in m0],fill=q([v*1.35+14 for v in c]),width=int(3*Z))
    band(0,1,tip,n); band(0,.80,base,n); band(0,.52,[v*1.35+6 for v in base],n+1); band(0,.27,gold,n+2)
    for r0,c in((.030,(8,16,22)),(.022,q((24,150,136)))):
        for i,p in enumerate(A): r=r0*(1-.6*i/80); d.ellipse([(p[0]-r)*S*Z,(p[1]-r)*S*Z,(p[0]+r)*S*Z,(p[1]+r)*S*Z],fill=c)
    return im.resize((S,S),Image.LANCZOS)
# the feathered god: leviathan pose in teal and gold, its fin frill cut away
import comp3 as c3; c3.FS=(1.,.5,.88,.5,.88)
Q=c3.Q; a=np.asarray(Q).copy(); h=np.asarray(Image.fromarray(a[...,:3]).convert('HSV')).astype(int); mag=(h[...,0]>215)&(h[...,1]>60)
yy,xx=np.mgrid[0:S,0:S]/S; a[...,3]=np.where(mag&(((xx<.56)&(yy>.30))|((xx<.50)&(yy>.14))),0,a[...,3]); a[...,3]=np.where((xx>.69)&(xx<.79)&(yy>.365)&(yy<.46)|(yy>.872)&(xx>.55),0,a[...,3])
from scipy import ndimage as nd
L,k=nd.label(a[...,3]>120); s=nd.sum(a[...,3]>120,L,range(1,k+1)); a[...,3]=np.where(L==1+int(np.argmax(s)),a[...,3],0); Q=Image.fromarray(a)
def put(z,ox,oy): return lambda P:[(ox+(x-.5)*z,oy+(y-.9)*z) for x,y in P]
def god(out,z,ox,wings):
    T=put(z,ox,.975); q=turn(Q,(.5,.9),(ox,.975),0,z); B=[];F=[]
    for arm,n,l0,l1,a0,a1,w,sh,front in wings: (F if front else B).append(wing(T(arm),n,l0*z,l1*z,a0,a1,w*z,sh))
    stack(B+[q]+F,out)
far=lambda s=1:([(.60,.52),(.63,.30),(.56,.12),(.47,-.02)],6,.26*s,.36*s,-118,-46,.04,.60,0)
near=lambda s=1:([(.54,.58),(.47,.36),(.32,.20),(.16,.10)],7,.30*s,.42*s,-150,-84,.046,1,1)
god('in3/c_feather1.png',.82,.52,[([(.54,.58),(.48,.46),(.40,.38),(.32,.34)],5,.17,.24,-140,-84,.036,1,1)])
god('in3/c_feather2.png',.70,.62,[far(.9),near(.92)])
low=([(.53,.66),(.44,.60),(.33,.58),(.22,.60)],5,.20,.26,-150,-100,.042,.84,1)
god('in3/c_feather3.png',.64,.64,[far(1.1),low,near(1.1)])
god('in3/c_feather4.png',.54,.68,[([(.62,.50),(.70,.22),(.68,.0),(.62,-.20)],7,.34,.48,-104,-26,.048,.46,0),([(.60,.52),(.60,.24),(.48,.02),(.34,-.12)],7,.36,.50,-122,-56,.050,.70,0),low,([(.54,.58),(.45,.34),(.27,.20),(.06,.12)],8,.36,.52,-150,-88,.054,1,1)])
# ghost fire: a few long, flowing tongues, not blades
def fire(tongues,cs=((8,64,92),(24,168,196),(120,246,244),(236,255,255))):
    im=Image.new('RGBA',(S*Z,S*Z)); d=ImageDraw.Draw(im)
    for lv,(k,c) in enumerate(zip((1,.74,.46,.2),cs)):
        for P,w in tongues:
            A=spline(P,40); n=int(40*(1-.13*lv)); l,r=[],[]
            for i in range(n+1):
                t=A[min(40,i+1)]-A[max(0,i-1)]; t=t/np.linalg.norm(t); nn=np.array([-t[1],t[0]]); u=i/n; R=w*k*(math.sin(3.1416*min(1,.32+.68*u))**.8); l.append(A[i]+nn*R); r.append(A[i]-nn*R)
            d.polygon([tuple(x*S*Z) for x in l+r[::-1]],fill=c)
    return im.resize((S,S),Image.LANCZOS)
import json
L_=cutout('con/lind_i5.png'); b=np.asarray(L_).copy(); b[int(.845*S):,:int(.535*S),3]=0; b[int(.852*S):,int(.59*S):,3]=0; L_=Image.fromarray(b)
def lind(out,z,ox,tongues,horns=()):
    T=put(z,ox,.965); q=turn(L_,(.5,.9),(ox,.965),0,z); parts=[fire([(T(P),w*z) for P,w in tongues])]
    for P,w in horns: parts.append(fire([(T(P),w*z)],((14,12,16),(120,104,82),(206,192,160),(240,232,208))))
    stack(parts+[q],out)
mane=[([(.60,.30),(.46,.22),(.36,.26),(.24,.16)],.055),([(.53,.42),(.40,.38),(.30,.44),(.17,.36)],.060),([(.50,.56),(.38,.54),(.28,.60),(.14,.52)],.060)]
lind('in3/c_lind3.png',.92,.52,mane)
big=[([(.62,.28),(.48,.12),(.36,.14),(.20,-.02)],.075),([(.55,.38),(.38,.30),(.26,.34),(.06,.18)],.085),([(.52,.52),(.36,.48),(.22,.54),(.0,.40)],.085),([(.48,.66),(.32,.64),(.20,.70),(-.02,.60)],.075)]
lind('in3/c_lind4.png',.78,.58,big,[([(.70,.24),(.60,.08),(.66,-.10),(.80,-.16)],.036),([(.66,.25),(.50,.10),(.52,-.12),(.66,-.24)],.040)])
F=c3.F; b=np.asarray(F).copy(); yy,xx=np.mgrid[0:S,0:S]/S; b[...,3]=np.where((xx>.915)&(yy>.40)&(yy<.52)&(b[...,0]>150)&(b[...,2]<120),0,b[...,3]); F=Image.fromarray(b)
z=.74; T=lambda P:[(.5+(x-.5)*z,.70+(y-.5)*z) for x,y in P]
stack([wing(T([(.66,.44),(.68,.20),(.60,.0),(.48,-.14)]),6,.30*z,.42*z,-112,-46,.04,.6),turn(F,(.5,.5),(.5,.70),0,z),wing(T([(.62,.47),(.58,.22),(.44,.04),(.26,-.06)]),7,.34*z,.48*z,-128,-72,.046,1)],'in3/c_feather2_fly.png')
