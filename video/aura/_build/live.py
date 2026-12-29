import subprocess,cv2,numpy as np,onnxruntime as ort,sys
from shots import V
from scipy import ndimage as nd
from concurrent.futures import ProcessPoolExecutor as P
S0,N=28.85,196
KT=[28.85,29.2,29.5,29.8,30.1,30.4,30.7,31.0,31.6,32.2,32.6,32.9,33.2,33.5,33.8,34.1,34.4,34.7,35.0,35.4]
HX=[72,150,256,246,158,92,126,174,205,174,142,110,79,63,126,174,170,255,255,240]   # his head x
X=np.clip(nd.gaussian_filter1d(np.interp(S0+np.arange(N)/30,KT,HX),7)-165,0,130)
W0=468
def go(r):
    cv2.setNumThreads(1);so=ort.SessionOptions();so.intra_op_num_threads=1
    S=[ort.InferenceSession(m,so) for m in("u2net_human_seg.onnx","silueta.onnx")];o=[]
    F=np.load("live_f.npy",mmap_mode="r")
    for i in r:
        q=cv2.resize(F[i],(320,320),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255;q=((q-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
        m=np.max([s.run(None,{s.get_inputs()[0].name:q})[0][0,0] for s in S],0);l,k=nd.label(m>.45)
        if k>1: z=nd.sum(m,l,range(1,k+1));m=m*nd.binary_dilation(l==1+int(np.argmax(z)),iterations=3)
        o.append(m)
    return np.array(o)
if __name__=="__main__":
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(S0),"-i",V,"-frames:v",str(N),"-r","30","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True);f=np.frombuffer(r.stdout,np.uint8).reshape(-1,1280,720,3)
    out=[]
    for i in range(N):
        x,w=X[i],W0;y=70;out.append(cv2.warpAffine(f[i],np.float32([[1080/w,0,-x*1080/w],[0,1080/w,-y*1080/w]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
    np.save("live_f.npy",np.array(out))
    cv2.imwrite("live.jpg",np.vstack([np.hstack([cv2.resize(out[i],(162,288)) for i in range(a,a+98,8)]) for a in(0,98)]))
    print("frames ready",flush=True)
    with P(4) as p: m=np.concatenate(list(p.map(go,np.array_split(np.arange(N),4))))
    m=nd.gaussian_filter1d(nd.median_filter(m,(3,1,1)),.6,axis=0);t=np.clip((m-.3)/.4,0,1);m=(t*t*(3-2*t)).astype(np.float32);np.save("live_m.npy",m)
    x=m.mean((1,2));med=nd.median_filter(x,9);print("dip %.0f%%"%(((x-med)/med).min()*100))
    cv2.imwrite("livem.jpg",np.vstack([np.hstack([(cv2.resize(out[i],(162,288))*cv2.resize(m[i],(162,288))[...,None]).astype(np.uint8) for i in range(a,a+98,8)]) for a in(0,98)]))
