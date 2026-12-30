import torch,sys,time,json,gc,os
from diffusers import StableDiffusionXLPipeline,StableDiffusionXLImg2ImgPipeline,DPMSolverMultistepScheduler,UNet2DConditionModel,AutoencoderKL
from diffusers.utils import logging; logging.set_verbosity_error(); logging.disable_progress_bar()
torch.set_num_threads(4); torch.set_grad_enabled(False); B=torch.bfloat16
jobs=json.load(open(sys.argv[1])); NEG="photo, photorealistic, 3d render, blurry, text, letters, watermark, signature, deformed, extra eyes, two heads, asymmetrical eyes, low quality, messy, cluttered, frame, border, mockup, human"
K=dict(local_files_only=True)
def log(*a):
    m=[l for l in open('/proc/self/status') if 'VmRSS' in l][0].split()[1]; print(*a,'mem',int(m)//1048576,'GB',flush=True)
p=StableDiffusionXLPipeline.from_pretrained('m',unet=None,vae=None,torch_dtype=B,**K); E={}
for j in jobs:
    k=(j['p'],j.get('n',NEG))
    if k not in E: E[k]=p.encode_prompt(prompt=k[0],negative_prompt=k[1],do_classifier_free_guidance=True,device='cpu')
del p; gc.collect(); log('text done')
u=UNet2DConditionModel.from_pretrained('m',subfolder='unet',torch_dtype=B,low_cpu_mem_usage=True,**K); log('unet')
sch=DPMSolverMultistepScheduler.from_pretrained('m',subfolder='scheduler',use_karras_sigmas=True,algorithm_type='dpmsolver++')
v=AutoencoderKL.from_pretrained('m',subfolder='vae',torch_dtype=torch.float32,**K); v.enable_tiling()
P=StableDiffusionXLPipeline(vae=v,text_encoder=None,text_encoder_2=None,tokenizer=None,tokenizer_2=None,unet=u,scheduler=sch); Q=StableDiffusionXLImg2ImgPipeline(**P.components)
for q in (P,Q): q.set_progress_bar_config(disable=True)
for j in jobs:
    t=time.time(); s=j.get('size',1024); a,b,c,d=E[(j['p'],j.get('n',NEG))]; kw=dict(prompt_embeds=a,negative_prompt_embeds=b,pooled_prompt_embeds=c,negative_pooled_prompt_embeds=d,num_inference_steps=j.get('steps',24),guidance_scale=j.get('cfg',7),generator=torch.Generator().manual_seed(j['seed']),output_type='latent')
    if j.get('img'):
        from PIL import Image; im=Image.open(j['img']).convert('RGB').resize((s,s),Image.LANCZOS); x=torch.tensor(__import__('numpy').array(im)).permute(2,0,1)[None].float()/127.5-1; z=(v.encode(x).latent_dist.mode()*v.config.scaling_factor).to(B); r=Q(image=z,strength=j.get('str',.6),**kw).images
    else: r=P(width=s,height=s,**kw).images
    P.image_processor.postprocess(v.decode(r.float()/v.config.scaling_factor).sample)[0].save(j['out']); log(j['out'],round(time.time()-t),'s')
