import json,os
from tone import tone
T=", side view, epic boss monster, menacing, dramatic rim light, detailed painterly game creature art, plain white background"
B=", side view, cute but fierce baby monster, big glowing eyes, chubby, detailed painterly game creature art, plain white background"
N="humanoid, man, scenery, ground shadow, text, watermark, frame, blurry, photo, toy, flat vector, simple, sticker outline, character sheet, cropped"
D=dict(
west=("black dragon, obsidian scales, cracked gold plates, gold belly, golden horns, black bat wings","",["","young and lean","","four huge black wings, heavy gold armor, crown of horns","godlike dragon king, six giant wings, great golden crown of horns, molten gold cracks"]),
lung=("chinese dragon, long golden scaled body, jade green mane and belly, golden antlers, long whiskers","",["","young, small horns","","elder, huge golden antlers, flowing jade mane","godlike emperor dragon, giant antlers, golden feathered wings, flowing jade mane"]),
wyvern=("wyvern on two legs, black sinewy body, blood red bladed wings, red skull face, swept horns, scorpion tail","forelegs",["","young and lean","","two huge scorpion tails arched overhead, long horns","godlike death wyvern, three scorpion tails, crown of horns, black and red armor"]),
hydra=("hydra beast, black wet scales, glowing toxic green throats and bellies, long black horns, venom","",["one head","two long necks with two heads","","six long necks with six snarling heads","nine long necks with nine snarling heads, godlike"]),
drake=("four legged magma beast dragon, black volcanic rock skin, glowing orange lava cracks and throat, spiked tail, tusks","wings",["","young, small stone plates on back","","giant glowing orange crystals growing from its back","godlike, erupting volcano on its back, lava pouring down"]),
lind=("undead bone serpent dragon, dark snake body, ivory bone plates and ribs, dragon skull head, cyan ghost fire eyes","wings",["","young","","crest of long bone blades along its back, clawed arms","godlike, four clawed arms, giant bone blades, skeletal crown"]),
sea=("abyssal sea serpent dragon, violet scales, glowing cyan belly and spots, torn magenta fins and frill, needle teeth","",["","young","","huge wing like fins, glowing angler lure","godlike leviathan, giant wing fins, coral crown, glowing angler lure"]),
feather=("feathered serpent dragon, golden aztec mask and collar, teal scales, magenta and teal feather wings, feather crown","",["","young, small wings","","four huge feather wings, tall feather crown","godlike sun bird serpent, six huge feather wings, blazing golden mask"]))
J=[]
def add(k,s,pose,st,sz=704):
    n=f'{k}{s}_{pose}'; src=f'out/{n}.png'; o=f'new/{n}.png'
    if k=='lung' and s==0: img=src; p="golden koi fish with jade green fins and long whiskers, glowing eyes"+(", sleeping, eyes closed" if pose=='sleep' else '')+B; st=.6
    else:
        img=f't/{n}.png'; tone(src,k,img,s==0); d,neg,ex=D[k]; w=ex[s]; w=', '+w if w else ''
        q={'idle':'','fly':', flying in the air','sleep':', sleeping, eyes closed, lying flat on the ground'}[pose]; p=d+w+q+(T if s else B)
        if pose=='fly' and k in('hydra','drake'): p=p.replace(', flying in the air',', standing on a white cloud')
    J.append(dict(p=p,n=N+(', '+D[k][1] if D[k][1] else '')+('' if s==0 else ', cute')+(', open eyes' if pose=='sleep' else ''),img=img,str=st,out=o,seed=11,size=sz,steps=24,cfg=7.5))
ks=list(D)
for s in(4,3): 
    for k in ks: add(k,s,'idle',.72,768)
for k in ks: add(k,2,'fly',.74)
for k in ks: add(k,1,'idle',.74)
for k in ks: add(k,0,'idle',.68)
for k in ks: add(k,2,'sleep',.68)
for k in ks: add(k,0,'fly',.66)
for k in ks: add(k,0,'sleep',.62)
for j in J: # the king and the drake grow out of their own portraits
    if j['out'] in('new/west4_idle.png','new/west3_idle.png'): j.update(img='con/west_7.png',str=.62)
json.dump(json.load(open('con3.json'))+J,open('big.json','w')); print(len(J))
