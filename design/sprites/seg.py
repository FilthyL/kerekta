import numpy as np,onnxruntime as O
from PIL import Image
o=O.SessionOptions();o.intra_op_num_threads=2;_s={}
def mask(im,m='isnet-general-use'):
    import hashlib,os; k='pc/m'+hashlib.md5(im.tobytes()).hexdigest()+'.npy' # mcache
    if os.path.exists(k): return np.load(k)
    r=_mask(im,m); np.save(k,r.astype('f2')); return r
def _mask(im,m):
    s=_s.setdefault(m,O.InferenceSession(f'seg/{m}.onnx',o,providers=['CPUExecutionProvider']))
    a=np.asarray(im.convert('RGB').resize((1024,1024),Image.LANCZOS)).astype('f4')/255
    a=(a-(.5 if m=='isnet-general-use' else np.array([.485,.456,.406],'f4')))
    r=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None].astype('f4')})[0][0,0]; r=(r-r.min())/(r.max()-r.min())
    return np.asarray(Image.fromarray((r*255).astype('u1')).resize(im.size,Image.LANCZOS))/255.
if __name__=='__main__':
    import sys
    for f in sys.argv[2:]:
        pass
    n=len(sys.argv)-2; C=Image.new('RGB',(n*500,1000),'#5aa')
    for i,f in enumerate(sys.argv[2:]):
        im=Image.open(f).convert('RGB').resize((500,500))
        for j,m in enumerate(('isnet-general-use','isnet-anime')): C.paste(im,(i*500,j*500),Image.fromarray(((mask(im,m)>.5)*255).astype('u1')))
    C.save(sys.argv[1])
