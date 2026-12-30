# repaint an old pose in a kind's own colours, as a base to paint over
from PIL import Image; import numpy as np
P=dict(lind=[(18,26,38),(232,220,190),(40,240,230)],sea=[(70,24,130),(40,215,205),(230,60,200)],feather=[(10,120,110),(240,190,60),(230,30,150)],hydra=[(20,34,24),(90,230,40),(120,255,40)],
 west=[(26,24,30),(225,160,40),(240,180,50)],lung=[(200,150,50),(30,140,90),(240,200,100)],wyvern=[(24,18,22),(200,20,30),(230,30,40)],drake=[(40,34,36),(255,130,20),(255,150,30)])
def tone(src,kind,out,baby=False):
    a=np.asarray(Image.open(src).convert('RGB')).astype(float); h=np.asarray(Image.open(src).convert('RGB').convert('HSV')).astype(int); H,S,V=h[...,0],h[...,1],h[...,2]; A,B,C=[np.array(c,float) for c in P[kind]]
    body=(S>90)&((H<13)|(H>225)); belly=(S>40)&(H>=22)&(H<50)&(V>200)&(S<150); acc=(S>120)&(H>=13)&(H<45)&~belly; l=(V/200.)[...,None]
    if baby: belly=(H>=20)&(H<50)&(V>190)&(S>25); acc=(((H>225)|(H<20))&(S>110)&(V>150))|((H>=20)&(H<35)&(S>170)&(V>170)); body=(S>60)&~belly&~acc; l=(V/170.)[...,None]
    for m,c in((body,A),(belly,B),(acc,C)): a=np.where(m[...,None],np.clip(c*l,0,255),a)
    Image.fromarray(a.astype('u1')).save(out)
if __name__=='__main__':
    for k in ('lind','sea','feather','hydra'): tone(f'out/{k}2_idle.png',k,f'in3/t_{k}.png')
