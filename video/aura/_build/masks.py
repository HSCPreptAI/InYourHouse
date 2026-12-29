import cv2,numpy as np,onnxruntime as ort,sys
from scipy import ndimage as nd
from concurrent.futures import ProcessPoolExecutor as P
def go(n):
    f=np.load(n+".npz")["f"];so=ort.SessionOptions();so.intra_op_num_threads=1
    S=[ort.InferenceSession(m,so) for m in("u2net_human_seg.onnx","silueta.onnx")];o=[]
    for im in f:
        q=cv2.resize(im,(320,320),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255;q=((q-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
        m=np.max([s.run(None,{s.get_inputs()[0].name:q})[0][0,0] for s in S],0);l,k=nd.label(m>.45)
        if k>1: z=nd.sum(m,l,range(1,k+1));m=m*nd.binary_dilation(l==1+int(np.argmax(z)),iterations=3)
        o.append(m)
    o=np.array(o);o=nd.gaussian_filter1d(nd.median_filter(o,(3,1,1)),.6,axis=0);t=np.clip((o-.3)/.4,0,1);np.save(n+"_m.npy",(t*t*(3-2*t)).astype(np.float32));return n
if __name__=="__main__":
    with P(4) as p: print(list(p.map(go,["intro","face","arms","turn","close","back","shake","sun1"])))
