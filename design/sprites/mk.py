import json
S={}
S['west2']=dict(src='con/west_7.png',flip=1,H=112,mouths=[[.10,.31]],eyes=[[.108,.262]])
S['wyvern2']=dict(src='con/wyvern_7.png',flip=1,H=112,mouths=[[.25,.62]],eyes=[[.252,.528]])
S['drake2']=dict(src='con/drake_7.png',flip=1,H=104,mouths=[[.16,.30]],eyes=[[.18,.205]])
S['lung2']=dict(src='con/lung_gold.png',flip=1,H=114,mouths=[[.13,.24]],eyes=[[.195,.165]])
S['hydra2']=dict(src='con/hydra_i5.png',H=100,mouths=[[.70,.30],[.50,.49],[.87,.515]],eyes=[[.665,.255],[.468,.455],[.835,.475]])
S['lind2']=dict(src='con/lind_i5.png',H=112,mouths=[[.8,.3]],eyes=[[.7,.25]])
json.dump(S,open('sprites.json','w'))
S['lind2'].update(mouths=[[.86,.33]],eyes=[[.745,.285]])
F=dict(west=[.60,.05,1,.44],wyvern=[.50,.36,.95,.72],drake=[.52,0,1,.42],lung=[.46,0,1,.44],hydra=[.55,.12,1,.56],lind=[.33,.05,.98,.45])
for k,b in F.items(): S[k+'2h']=dict(S[k+'2'],box=b,H=96,holes=0,K=28)
json.dump(S,open('sprites.json','w'))
