import subprocess,sys,cv2,numpy as np,onnxruntime as ort,os
from concurrent.futures import ProcessPoolExecutor as P
from shots import *
from scipy import ndimage as nd
def run(s):
    n,a,b,N,c0,c1=s;cv2.setNumThreads(1)
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(a-.1),"-t",str(b-a+.25),"-i",V,"-vf","minterpolate=fps=120:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True)
    f=np.frombuffer(r.stdout,np.uint8).reshape(-1,1280,720,3)
    so=ort.SessionOptions();so.intra_op_num_threads=1
    ss=ort.InferenceSession("u2net_human_seg.onnx",so);out=[];ms=[]
    for i in range(N):
        t=i/(N-1);j=min(int(round((.1+(b-a)*t)*120)),len(f)-1);x,y,w=[c0[k]+(c1[k]-c0[k])*t for k in range(3)];h=w*16/9
        M=np.float32([[1080/w,0,-x*1080/w],[0,1920/h,-y*1920/h]])
        im=cv2.warpAffine(f[j],M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        q=cv2.resize(im,(320,320),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255
        q=((q-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
        m=ss.run(None,{ss.get_inputs()[0].name:q})[0][0,0];m=(m-m.min())/(m.max()-m.min()+1e-6)
        l,k=nd.label(m>.4)
        if k>1:
            z=nd.sum(m,l,range(1,k+1));m=m*(nd.binary_dilation(l==1+int(np.argmax(z)),iterations=3))
        out.append(im);ms.append(m)
    ms=nd.gaussian_filter1d(np.array(ms),1.6,axis=0)
    np.savez(f"{n}.npz",f=np.array(out),m=ms.astype(np.float32));return n,len(f)
if __name__=="__main__":
    with P(4) as p:
        for r in p.map(run,SH): print(r,flush=True)
    R=[]
    for s in SH:
        d=np.load(s[0]+".npz");N=len(d["f"])
        for i in(0,N//2,N-1):
            a=cv2.resize(d["f"][i],(216,384));m=cv2.resize(d["m"][i],(216,384))[...,None];R.append(np.vstack([a,(a*m).astype(np.uint8)]))
    while len(R)%9: R.append(R[0]*0)
    cv2.imwrite("prep.jpg",np.vstack([np.hstack(R[k:k+9]) for k in range(0,len(R),9)]))
