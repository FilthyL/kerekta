# First try at a whole dragon in 3D. Not used by the game yet.
import bpy, sys, math, time, numpy as np
from mathutils import Vector
from skimage.measure import marching_cubes
# Sculpts the dragon's head with signed distances, then dresses, lights and renders it in Blender (pip install bpy numpy scikit-image).
A=dict(a.split('=') for a in sys.argv[1:]); OUT=A.get('out','h.png'); RES=int(A.get('res',600)); SPP=int(A.get('spp',48)); STEP=float(A.get('step',.016))
# ---------- sculpt: signed distances, x is mirrored, f points at the viewer, z up
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def cone(P,a,b,r1,r2,sc=(1,1,1)):
    s=np.array(sc,dtype=np.float32); a=np.array(a,np.float32)/s; b=np.array(b,np.float32)/s; q=[P[i]/s[i]-a[i] for i in range(3)]; d=b-a; L=float(d@d)
    t=np.clip((q[0]*d[0]+q[1]*d[1]+q[2]*d[2])/L,0,1); return (np.sqrt(sum((q[i]-d[i]*t)**2 for i in range(3)))-(r1+(r2-r1)*t))*s.min()
def ell(P,c,r): 
    q=np.sqrt(sum(((P[i]-c[i])/r[i])**2 for i in range(3))); return (q-1)*min(r)
def chain(P,pts,k=.05):
    d=None
    for (a,ra),(b,rb) in zip(pts,pts[1:]):
        e=cone(P,a,b,ra,rb); d=e if d is None else smin(d,e,k)
    return d
X=np.arange(0,1.35,STEP,np.float32); F=np.arange(-2.5,1.95,STEP,np.float32); Z=np.arange(-1.45,1.15,STEP,np.float32)
SN=float(A.get('snout',1.34)); WD=float(A.get('wide',.20))
P=np.meshgrid(X,F,Z,indexing='ij'); x,f,z=P
x=x/(1+WD*np.clip((.75-f)/.9,0,1)); f=np.where(f>0,f*SN,f); P=[x,f,z]
def warp(p): # the same reshaping, for the parts added later
    q=p[1]/SN if p[1]>0 else p[1]; return (p[0]*(1+WD*min(max((.75-q)/.9,0),1)),q,p[2])
d=ell(P,(0,-.55,.16),(.60,.80,.50))
d=smin(d,cone(P,(0,-.9,-.12),(0,-1.45,-.50),.55,.46),.35)                     # neck
d=smin(d,cone(P,(0,-.05,.10),(0,1.42,-.06),.40,.235,(1.0,1,.80)),.22)        # snout
d=smin(d,chain(P,[((0,-.5,.60),.12),((0,.1,.42),.115),((0,.7,.235),.085),((0,1.30,.115),.075)]),.13)  # nose bridge
d=smin(d,ell(P,(.135,1.46,.03),(.135,.19,.125)),.10)                          # nostril swell
d=smin(d,ell(P,(0,1.50,-.10),(.20,.17,.12)),.09)                              # beak tip
d=smin(d,chain(P,[((.10,.80,.120),.062),((.27,.575,.215),.118),((.47,.29,.360),.135),((.66,-.10,.520),.092),((.80,-.50,.640),.035)]),.05) # brow shelf
d=smin(d,chain(P,[((.23,.50,.03),.07),((.44,.20,-.02),.095),((.62,-.25,.02),.12),((.64,-.75,.02),.12)]),.10)  # cheekbone
d=smin(d,chain(P,[((.40,-.10,-.20),.075),((.335,.45,-.175),.06),((.265,1.0,-.185),.055),((.17,1.42,-.20),.05)]),.07) # upper lip
for i in range(4): d=smin(d,chain(P,[((.05,.66+i*.17,.24-i*.034),.028),((.20,.60+i*.17,.17-i*.03),.030),((.29,.50+i*.17,.05-i*.02),.018)]),.05) # snarl folds
jaw=cone(P,(0,-.55,-.42),(0,1.30,-.40),.34,.135,(1.1,1,.62))
jaw=smin(jaw,chain(P,[((.56,-.62,-.26),.17),((.45,-.10,-.38),.13),((.29,.60,-.37),.085),((.14,1.28,-.355),.07)]),.12)
jaw=smin(jaw,ell(P,(0,1.34,-.375),(.19,.15,.125)),.08); jaw=smin(jaw,chain(P,[((.40,-.1,-.30),.07),((.31,.5,-.30),.055),((.20,1.2,-.30),.05)]),.05)
line=-.262+.055*np.sin(np.clip((f+.1)/1.55,0,1)*math.pi*1.5)*.6-.03*np.clip(f,0,2)
gap=np.where(f>-.32,np.abs(z-line)-.007,1.).astype(np.float32)
d=smin(d,jaw,.05); d=smax(d,-np.maximum(gap,.0-(f+.32)),.03)
d=smax(d,-ell(P,(.385,.36,.125),(.170,.24,.095)),.05)                          # eye socket
d=smax(d,-ell(P,(.155,1.60,.055),(.052,.105,.038)),.035)                      # nostril
d=smin(d,chain(P,[((.17,.68,.035),.030),((.35,.575,.018),.046),((.56,.27,.075),.052)]),.03)  # lower lid
d=smin(d,chain(P,[((.15,.70,.070),.044),((.34,.585,.150),.060),((.56,.29,.235),.062)]),.03)   # upper lid
# plates: broad scutes down the nose, ridged brow
d-=(.016*np.clip(1-np.abs(x)/.17,0,1)*np.abs(np.sin(f*15))**.5*(f>-.6)*(z>0)).astype(np.float32)
d-=.010*np.abs(np.sin((f*1.0+x*.6)*22))*np.clip(1-np.abs(z-.46)/.2,0,1)*(x>.25)
vol=np.concatenate([d[:0:-1],d],0)
v,t,_,_=marching_cubes(vol,0,spacing=(STEP,)*3); v+=np.array([-X[-1],F[0],Z[0]])
def mesh(name,v,t,mat,smooth=True):
    m=bpy.data.meshes.new(name); m.from_pydata([(a[0],-a[1],a[2]) for a in v],[],[tuple(int(i) for i in q[::-1]) for q in t]); m.update()
    o=bpy.data.objects.new(name,m); bpy.context.collection.objects.link(o); m.materials.append(mat)
    if smooth: m.shade_smooth()
    return o
# ---------- materials
bpy.ops.wm.read_factory_settings(use_empty=True)
def nodes(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); o=n.new('ShaderNodeOutputMaterial'); b=n.new('ShaderNodeBsdfPrincipled'); l.new(b.outputs[0],o.inputs[0]); return m,n,l,b,o
def ramp(n,stops,interp='LINEAR'):
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.interpolation=interp; e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for q,(p,c) in zip(e,stops): q.position=p; q.color=(*c,1)
    return r
def math_(n,l,op,a,b):
    q=n.new('ShaderNodeMath'); q.operation=op
    for i,s in enumerate((a,b)):
        if isinstance(s,(int,float)): q.inputs[i].default_value=s
        else: l.new(s,q.inputs[i])
    return q.outputs[0]
def hexc(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in (1,3,5))
def skin():
    m,n,l,b,o=nodes('skin'); co=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,.72,1.1); l.new(co.outputs['Object'],mp.inputs[0])
    ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=2.2; l.new(co.outputs['Object'],ns.inputs['Vector'])
    big=n.new('ShaderNodeTexVoronoi'); big.feature='DISTANCE_TO_EDGE'; big.inputs['Scale'].default_value=9.5; l.new(mp.outputs[0],big.inputs['Vector'])
    sm=n.new('ShaderNodeTexVoronoi'); sm.feature='DISTANCE_TO_EDGE'; sm.inputs['Scale'].default_value=30; l.new(mp.outputs[0],sm.inputs['Vector'])
    cell=n.new('ShaderNodeTexVoronoi'); cell.inputs['Scale'].default_value=9.5; l.new(mp.outputs[0],cell.inputs['Vector'])
    rb=ramp(n,[(0,(0,0,0)),(.07,(.75,)*3),(.26,(1,1,1))]); l.new(big.outputs[0],rb.inputs[0]); rs=ramp(n,[(0,(0,0,0)),(.10,(.8,)*3),(.3,(1,1,1))]); l.new(sm.outputs[0],rs.inputs[0])
    h=math_(n,l,'ADD',math_(n,l,'MULTIPLY',rb.outputs[0],1.),math_(n,l,'MULTIPLY',rs.outputs[0],.22))
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1.; bp.inputs['Distance'].default_value=.042; l.new(h,bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    sep=n.new('ShaderNodeSeparateXYZ'); l.new(co.outputs['Object'],sep.inputs[0])
    zz=math_(n,l,'ADD',math_(n,l,'MULTIPLY',sep.outputs[2],.75),math_(n,l,'MULTIPLY',ns.outputs[0],.75))
    col=ramp(n,[(0,hexc(A.get('c0','#5a4a58'))),(.28,hexc(A.get('c1','#2a2230'))),(.52,hexc(A.get('c2','#17131c'))),(.85,hexc(A.get('c3','#0a080d')))]); l.new(zz,col.inputs[0])
    var=n.new('ShaderNodeMixRGB'); var.blend_type='MULTIPLY'; var.inputs[0].default_value=.45; l.new(col.outputs[0],var.inputs[1]); l.new(cell.outputs['Color'],var.inputs[2])
    cre=n.new('ShaderNodeMixRGB'); cre.blend_type='MULTIPLY'; cre.inputs[0].default_value=.85; l.new(var.outputs[0],cre.inputs[1]); l.new(rb.outputs[0],cre.inputs[2])
    geo=n.new('ShaderNodeNewGeometry'); pt=ramp(n,[(.46,(0,0,0)),(.60,(1,1,1))]); l.new(geo.outputs['Pointiness'],pt.inputs[0]); hi=n.new('ShaderNodeMixRGB'); hi.blend_type='ADD'; l.new(math_(n,l,'MULTIPLY',pt.outputs[0],.30),hi.inputs[0]); l.new(cre.outputs[0],hi.inputs[1]); hi.inputs[2].default_value=(*hexc(A.get('edge','#8a6a7a')),1)
    l.new(hi.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.36; b.inputs['Specular IOR Level'].default_value=.62; b.inputs['Coat Weight'].default_value=.18; b.inputs['Coat Roughness'].default_value=.22
    return m
def horn():
    m,n,l,b,o=nodes('horn'); uv=n.new('ShaderNodeAttribute'); uv.attribute_name='t'; ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=9; ns.inputs['Detail'].default_value=8
    c=ramp(n,[(0,hexc(A.get('h0','#2a1a12'))),(.3,hexc('#7a5a36')),(.7,hexc('#cdb07a')),(1,hexc('#fff0cc'))]); l.new(math_(n,l,'ADD',uv.outputs['Fac'],math_(n,l,'MULTIPLY',math_(n,l,'SUBTRACT',ns.outputs[0],.5),.5)),c.inputs[0]); l.new(c.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.42
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.02; l.new(ns.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); return m
def plain(name,c,r=.3,em=0):
    m,n,l,b,o=nodes(name); b.inputs['Base Color'].default_value=(*hexc(c),1); b.inputs['Roughness'].default_value=r
    if em: b.inputs['Emission Color'].default_value=(*hexc(c),1); b.inputs['Emission Strength'].default_value=em
    return m
SK,HN,TH=skin(),horn(),plain('tooth','#e9dcc0',.25)
body=mesh('head',v,t,SK)
sm=body.modifiers.new('s','SMOOTH'); sm.factor=.5; sm.iterations=4
# ---------- horns, spikes and teeth: tapered tubes along curves
def spline(p,n):
    p=[np.array(a,float) for a in p]; o=[]
    for i in range(len(p)-1):
        a=p[max(i-1,0)];b=p[i];c=p[i+1];e=p[min(i+2,len(p)-1)]
        for k in range(n): s=k/n; o.append(.5*(2*b+(c-a)*s+(2*a-5*b+4*c-e)*s*s+(3*b-a-3*c+e)*s**3))
    return o+[p[-1]]
def tube(pts,r,mat,ridge=0,rn=16,seg=20,flat=1.,pw=.8,both=True):
    c=spline([warp(q) for q in pts],rn); N=len(c); vs=[];ts=[];att=[]; up=np.array([0,.3,1.]);
    for i,q in enumerate(c):
        T=c[min(i+1,N-1)]-c[max(i-1,0)]; T/=np.linalg.norm(T)+1e-9; s=np.cross(T,up); s/=np.linalg.norm(s)+1e-9; u=np.cross(s,T); u_=i/(N-1); R=r*(1-u_)**pw+.002
        if ridge: R*=1+ridge*(abs(math.sin(u_**.8*ridge*0+u_*34))**.6-.5)*(1-u_)**.5
        for j in range(seg): a=j/seg*2*math.pi; vs.append(q+s*math.cos(a)*R*flat+u*math.sin(a)*R); att.append(u_)
    for i in range(N-1):
        for j in range(seg): a=i*seg+j;b=i*seg+(j+1)%seg; ts+= [(a,b,b+seg),(a,b+seg,a+seg)]
    for sg in ([1,-1] if both else [1]):
        o=mesh('tube',[(w[0]*sg,w[1],w[2]) for w in vs],ts if sg==1 else [q[::-1] for q in ts],mat); at=o.data.attributes.new('t','FLOAT','POINT'); at.data.foreach_set('value',att)
H=float(A.get('horn',1))
tube([(.36,-.52,.50),(.62,-.80,.86),(.93,-1.08,1.22),(1.10,-1.16,1.70),(1.02,-1.00,2.16)],.205*H,HN,.16,30,28)
tube([(.56,-.62,.30),(.92,-.88,.44),(1.24,-1.08,.72),(1.38,-1.06,1.08)],.125,HN,.14,22,22)
for a,b,r in [((.62,-.70,.05),(1.22,-1.15,.02),.095),((.60,-.62,-.17),(1.10,-.98,-.32),.080),((.54,-.42,-.32),(.92,-.62,-.62),.066),((.44,-.10,-.42),(.68,-.24,-.72),.050),((.33,.30,-.42),(.46,.20,-.66),.036)]:
    m=[(a[i]+b[i])/2+(0,0,.05)[i] for i in range(3)]; tube([a,m,b],r,HN,.08,12,14)
for i,(ff,zz,h) in enumerate([(-.02,.50,.17),(-.24,.60,.24),(-.50,.66,.32),(-.78,.64,.36),(-1.08,.52,.34)]): tube([(0,ff,zz-.06),(0,ff-.10,zz+h*.6),(0,ff-.30,zz+h)],.062+i*.007,HN,.06,10,12,.7,both=False)
for a,b,r in [((.36,.20,.47),(.42,.06,.64),.045),((.48,-.02,.55),(.58,-.22,.78),.056),((.60,-.28,.58),(.76,-.55,.84),.060)]: tube([a,[(a[i]+b[i])/2 for i in range(3)],b],r,HN,.05,8,12)
tube([(0,1.22,.13),(0,1.20,.24),(0,1.10,.33)],.055,HN,.05,8,12,both=False)
tube([(0,1.30,-.48),(0,1.30,-.62),(0,1.18,-.76)],.05,HN,.05,8,12,both=False)
for ff,xx,L,r in [(1.40,.125,.20,.036),(1.24,.195,.11,.025),(1.10,.232,.13,.027),(.95,.262,.10,.024),(.80,.285,.115,.025),(.64,.305,.085,.022),(.48,.325,.08,.020),(.32,.345,.07,.018)]: tube([(xx,ff,-.225),(xx+.022,ff+.01,-.225-L*.55),(xx+.004,ff-.02,-.225-L)],r,TH,0,8,10,pw=.65)
for ff,xx,L,r in [(1.32,.10,.13,.028),(1.17,.165,.09,.022),(.88,.245,.08,.020)]: tube([(xx,ff,-.335),(xx+.035,ff+.02,-.335+L*.5),(xx+.03,ff,-.335+L)],r,TH,0,8,10,pw=.65)
# ---------- eyes
def eye():
    m,n,l,b,o=nodes('eye'); co=n.new('ShaderNodeTexCoord'); s=n.new('ShaderNodeSeparateXYZ'); l.new(co.outputs['Object'],s.inputs[0])
    ax=math_(n,l,'ABSOLUTE',s.outputs[0],0); az=math_(n,l,'ABSOLUTE',s.outputs[2],0); r=math_(n,l,'SQRT',math_(n,l,'ADD',math_(n,l,'MULTIPLY',s.outputs[0],s.outputs[0]),math_(n,l,'MULTIPLY',s.outputs[2],s.outputs[2])),0)
    c=ramp(n,[(0,hexc('#ffd23a')),(.30,hexc('#ff9a08')),(.62,hexc('#d63a04')),(1,hexc('#1c0402'))]); l.new(math_(n,l,'DIVIDE',r,.135),c.inputs[0])
    slit=math_(n,l,'ADD',math_(n,l,'DIVIDE',ax,.0165),math_(n,l,'POWER',math_(n,l,'DIVIDE',az,.105),2.)); k=math_(n,l,'GREATER_THAN',slit,1.)
    ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=60; l.new(co.outputs['Object'],ns.inputs['Vector']); mx=n.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; l.new(c.outputs[0],mx.inputs[1]); l.new(k,mx.inputs[2])
    l.new(mx.outputs[0],b.inputs['Base Color']); l.new(mx.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=float(A.get('eye',.85)); b.inputs['Roughness'].default_value=.04; b.inputs['Coat Weight'].default_value=1; return m
EY=eye()
for sg in (1,-1):
    e=warp((.372,.375,.092)); bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.150,location=(sg*e[0],-e[1],e[2])); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(EY); o.rotation_euler=(math.radians(float(A.get('tilt',10))*.6),0,sg*math.radians(float(A.get('look',27))))
# ---------- pose, light, camera
root=bpy.data.objects.new('root',None); bpy.context.collection.objects.link(root)
for o in list(bpy.context.scene.objects):
    if o.type=='MESH': o.parent=root
root.rotation_euler=(math.radians(float(A.get('tilt',10))),0,math.radians(float(A.get('yaw',0))))

HS=.52; root.scale=(HS,)*3; root.location=(0,-2.62,4.02); root.rotation_euler=(math.radians(20),0,math.radians(float(A.get('turn',-14))))
R0=bpy.data.objects.new('all',None); bpy.context.collection.objects.link(R0); root.parent=R0
had=set(o.name for o in bpy.context.scene.objects)
ST=.024; X=np.arange(0,1.25,ST,np.float32); F=np.arange(-2.3,2.6,ST,np.float32); Z=np.arange(-.1,4.4,ST,np.float32); P=np.meshgrid(X,F,Z,indexing='ij'); x,f,z=P
d=chain(P,[((0,-1.30,1.42),.44),((0,-.50,1.42),.44),((0,.40,1.56),.62),((0,.90,1.84),.50)],.3)
d=smin(d,chain(P,[((0,.95,1.90),.46),((0,1.42,2.38),.31),((0,1.44,2.92),.245),((0,1.55,3.38),.225),((0,1.92,3.76),.235)],.2),.20)
d=smin(d,ell(P,(0,.92,1.35),(.44,.38,.50)),.2)                               # breast
d=smin(d,chain(P,[((.46,.62,1.62),.36),((.66,.34,1.02),.235),((.62,.62,.46),.15),((.64,.82,.13),.155)],.10),.14)
d=smin(d,ell(P,(.64,.98,.09),(.20,.28,.11)),.08)
d=smin(d,chain(P,[((.40,-1.15,1.30),.46),((.74,-.72,.86),.31),((.66,-1.28,.44),.15),((.68,-1.05,.13),.15)],.12),.14)
d=smin(d,ell(P,(.68,-.85,.09),(.20,.30,.11)),.08)
d=smin(d,chain(P,[((.22,.45,2.02),.20),((.40,.15,2.10),.17)],.1),.16)          # wing muscle
for k in range(9): d=smin(d,chain(P,[((0,1.36-k*.02,.95+k*.0),.01),((0,1.36,.96),.01)]),.01) if False else d
belly=np.clip((f*.75-(z-1.5)*.62-.42)/.22,0,1)*np.clip(1-x/.36,0,1); d-=(.022*belly*np.abs(np.sin((z*1.0+f*.35)*17))**.6).astype(np.float32)
vol=np.concatenate([d[:0:-1],d],0); v,t,_,_=marching_cubes(vol,0,spacing=(ST,)*3); v+=np.array([-X[-1],F[0],Z[0]]); b=mesh('body',v,t,SK); q=b.modifiers.new('s','SMOOTH'); q.factor=.5; q.iterations=3
warp=lambda p:p
tube([(0,-1.05,1.44),(-.02,-2.0,1.22),(.25,-2.9,.62),(.95,-3.5,.26),(1.9,-3.3,.20),(2.6,-2.5,.30)],.43,SK,0,30,28,both=False,pw=.92)
for g in ((.64,1.02),(.68,-.80)):
    for dx,df in ((-.13,.20),(0,.28),(.13,.20)): tube([(g[0]+dx*.7,g[1]+df*.4,.14),(g[0]+dx,g[1]+df,.13),(g[0]+dx*1.25,g[1]+df+.20,.01)],.075,HN,0,8,12,pw=.6)
nk=spline([(0,1.62,3.86),(0,1.28,3.42),(0,1.16,2.92),(0,1.08,2.46),(0,.50,2.20),(0,-.4,1.88),(0,-1.2,1.84),(0,-2.0,1.40)],5)
for k,c in enumerate(nk[1:]): h=.20+.16*math.sin(k/len(nk)*3.1); tube([c-np.array([0,0,.08]),c+np.array([0,-.10,h*.6]),c+np.array([0,-.26,h])],.075,HN,.05,8,12,.6,both=False)
# wings: arm, fingers and a sagging skin between them
def skinmat():
    m,n,l,b,o=nodes('web'); co=n.new('ShaderNodeTexCoord'); vo=n.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=2.6; ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.6; ns.inputs['Detail'].default_value=6; l.new(co.outputs['Object'],vo.inputs['Vector']); rr=ramp(n,[(0,hexc('#2a0506')),(.022,hexc(A.get('w1','#5a0f08'))),(.6,hexc(A.get('w2','#a82a0c')))]); l.new(math_(n,l,'MULTIPLY',vo.outputs[0],math_(n,l,'MULTIPLY',ns.outputs[0],2.)),rr.inputs[0]); l.new(rr.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.5
    tr=n.new('ShaderNodeBsdfTranslucent'); l.new(rr.outputs[0],tr.inputs[0]); mx=n.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.55; l.new(b.outputs[0],mx.inputs[1]); l.new(tr.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0]); return m
WB=skinmat(); W0=np.array((1.30,.30,3.75)); TIP=[(3.55,-.55,4.75),(3.75,-1.55,3.35),(3.10,-2.05,2.15),(1.95,-1.95,1.35)]; root_=(.34,-1.05,1.72)
tube([(.32,.30,2.05),(.72,-.30,2.75),(.98,-.18,3.20),W0+0],.17,SK,0,14,16,pw=.25)
tube([W0+0,W0+np.array([.03,.22,.20]),W0+np.array([.0,.42,.18])],.06,HN,0,8,10)
FG=[]
for k,T_ in enumerate(TIP):
    m_=(W0+np.array(T_))/2+np.array([.05,.10,.30-.10*k]); c=[tuple(W0),tuple(m_),T_]; tube(c,.075,SK,0,14,12,pw=.55); FG.append(np.array(spline(c,14)))
FG.append(np.array(spline([tuple(W0),(.95,-.25,2.85),root_],14)))
for a,b_ in zip(FG,FG[1:]):
    vs=[];ts=[];nu,nv=len(a),13
    for i in range(nu):
        for j in range(nv): w=j/(nv-1); u=i/(nu-1)*(1-.24*math.sin(math.pi*w)); q=u*(nu-1); i0=min(int(q),nu-2); fr=q-i0; A_=a[i0]*(1-fr)+a[i0+1]*fr; B_=b_[i0]*(1-fr)+b_[i0+1]*fr; vs.append(A_*(1-w)+B_*w+np.array([-.10,-.05,-.05])*math.sin(math.pi*w)*u)
    for i in range(nu-1):
        for j in range(nv-1): p0=i*nv+j; ts+=[(p0,p0+1,p0+nv+1),(p0,p0+nv+1,p0+nv)]
    for sg in (1,-1): mesh('web',[(w[0]*sg,w[1],w[2]) for w in vs],ts if sg==1 else [q[::-1] for q in ts],WB)
for o in list(bpy.context.scene.objects):
    if o.type=='MESH' and o.name not in had: o.parent=R0
R0.rotation_euler=(0,0,math.radians(float(A.get('body_yaw',52))))
def light(loc,e,c,s,tgt=(0,-.2,.2)):
    L=bpy.data.lights.new('l','AREA'); L.energy=e; L.color=hexc(c); L.size=s; o=bpy.data.objects.new('l',L); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
C=(0,0,2.2); R=A.get('rim','#ff6a1a'); light((-4.5,-8,8),2600,'#ffe6cc',2.6,C); light((8,-6,2.5),520,'#5a78ff',5,C); light((-7,7,4),3600,R,3,C); light((8,7,5),3600,R,3,C); light((0,5,10),1500,'#ffb070',4,C)
cam=bpy.data.cameras.new('c'); cam.lens=float(A.get('lens',56)); co=bpy.data.objects.new('c',cam); bpy.context.collection.objects.link(co); co.location=(0,-float(A.get('dist',14)),float(A.get('cz',2.6))); co.rotation_euler=(Vector((0,0,float(A.get('aim',2.5))))-co.location).to_track_quat('-Z','Y').to_euler()
s=bpy.context.scene; s.camera=co; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*hexc('#1a0d12'),1); w.node_tree.nodes['Background'].inputs[1].default_value=.5
s.render.engine='CYCLES'; s.cycles.samples=SPP; s.cycles.use_denoising=True; s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=RES; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.filepath=__import__('os').path.abspath(OUT)
if A.get('blend'): bpy.ops.wm.save_as_mainfile(filepath=A['blend'])
q=time.time(); bpy.ops.render.render(write_still=True); print('done',round(time.time()-q,1),'s',len(v),'verts')
