import cv2,numpy as np,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H,B=1080,1920,14
# timeline: (clip, first frame, last frame, output frames)
TL=[("live",0,195,14*B),("face",0,55,4*B),("back",0,27,2*B),("arms",9,27,2*B),("shake",0,27,2*B),("sun1",0,13,B),("intro",84,97,B),("turn",0,19,2*B),("face",38,55,2*B),("FREEZE",30,30,5*B)]
FR=[]
for ti,(c,a,b,n) in enumerate(TL):
    for i in range(n): FR.append((ti,c,a+(b-a)*i/max(1,n-1),i,n))
TXT=False;N=len(FR);DROP=14*B
C={}
def load(c):
    c="face" if c=="FREEZE" else c
    if c not in C: C.clear();C[c]=(np.load("live_f.npy",mmap_mode="r"),np.load("live_m.npy")) if c=="live" else (np.load(c+".npz")["f"],np.load(c+"_m.npy"))
    return C[c]
rs=np.random.default_rng(5);NO=cv2.GaussianBlur(cv2.resize(rs.normal(size=(60,34)).astype(np.float32),(270,480*2),interpolation=cv2.INTER_CUBIC),(0,0),5);NO/=np.abs(NO).max()
GR=[rs.normal(0,1,(H//2,W//2)).astype(np.float32) for _ in range(6)]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=np.clip(1.15-.62*(((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.66))**2),.25,1)[...,None]
def flame(m,f,pw):
    """rising aura from the cut-out, quarter res"""
    q=cv2.resize(m,(270,480));gx,gy=np.meshgrid(np.arange(270,dtype=np.float32),np.arange(480,dtype=np.float32));o=np.zeros_like(q)
    for k in range(1,13):
        s=int(f*7+k*17)%470;nz=NO[s:s+480];s2=int(f*5+k*31+200)%470;nz2=NO[s2:s2+480][:,::-1]
        z=1+.012*k*pw;cx=135
        mx=(gx-cx)/z+cx+nz*k*3.0*pw;my=gy+k*5.2*pw*(1+nz2*.9)
        o=np.maximum(o,cv2.remap(q,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*(1-k/13)**1.25)
    return cv2.GaussianBlur(o,(0,0),2.2),cv2.GaussianBlur(q,(0,0),26)
T0=28.85;V0=18.9*B/30
CAP=[(28.85,29.58,"YOU DON'T GET TO COME"),(29.58,30.38,"TO THIS BEAUTIFUL PLACE"),(30.38,30.98,"HAVE A LOOK AT THIS"),(30.98,32.12,"IT'S MAGNIFICENT"),(32.2,32.86,"AND YOU DON'T GET TO COME"),(32.86,33.45,"AND THROW RUBBISH"),(33.45,34.25,"ON THE BEACH"),(34.3,34.6,"OKAY"),(34.6,35.25,"DO YOU UNDERSTAND?")]
CAP=[(a-T0,b-T0,t) for a,b,t in CAP]+[(a-44.9+V0,b-44.9+V0,t) for a,b,t in((44.9,45.22,"AND THEN YOU"),(45.22,46.45,"NEVER EVER DO THIS AGAIN"),(46.45,47.6,"BECAUSE THIS IS AUSTRALIA"),(47.6,48.7,"THIS IS BEAUTIFUL"),(48.7,49.95,"WE HAVE TO LOOK AFTER THIS"))]
FC=ImageFont.truetype("nhd_med.otf",62);GD=(1-.62*np.exp(-((yy-1440)/210)**2))[...,None]
FN=ImageFont.truetype("nhd_med.otf",330);FS=ImageFont.truetype("nhd_med.otf",96)
def text(s,font,cy):
    im=Image.new("L",(W,H),0);d=ImageDraw.Draw(im);d.text((W/2,cy),s,font=font,fill=255,anchor="mm");return np.asarray(im,np.float32)/255
def warp(a,z,dx,dy,cy=.45,mode=cv2.BORDER_REPLICATE):
    M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,H*cy*(1-z)+dy]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=mode)
CORE=np.float32([255,236,214]);OUT=np.float32([255,92,96])   # bgr: icy white, electric blue-violet
def frame(k):
    ti,c,p,i,n=FR[k];F,M=load(c);j=int(round(p));im=F[j].astype(np.float32);m=cv2.resize(M[j],(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1);m=cv2.GaussianBlur(m,(0,0),2)
    r=np.random.default_rng(k);fz=c=="FREEZE";pre=k<DROP
    b=((k-DROP)%B)/B if not pre else ((k%(2*B))/(2*B));hit=np.exp(-b*5)
    if fz: hit=np.exp(-i/9)
    if pre: u=max(0,(k-9*B)/(5*B));z=1.0+.05*(k/DROP)+.06*u**2;sh=0;pw=.25+.75*u**2;amt=.8*u**1.6
    elif fz: z=1.02+.09*(i/n)+.10*hit;sh=16*hit;pw=1.15;amt=1
    else: z=1.03+.05*(i/n)+.09*hit;sh=20*hit;pw=1+.35*hit;amt=.95;z+=.32*(ti==8)
    dx,dy=r.normal(0,1,2)*sh;dy+=40 if fz else (110 if ti==8 else 0)
    pw=float(pw);z=float(z);im=warp(im,z,dx,dy);m=warp(m,z,dx,dy)
    fl,hz=flame(m,k,pw);fl=cv2.resize(fl,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1);hz=cv2.resize(hz,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)
    g=im.mean(2,keepdims=True);dk=.62 if pre else .40+.12*hit
    q=u if pre else 1;dk=.92-.36*u if pre else dk;bg=(g+(im-g)*(1-.4*q))*dk*(1+q*(np.float32([1.12,.92,.90])-1))
    core=(fl**2.4)[...,None];glow=fl[...,None]
    li=(OUT*glow*.95+CORE*core*.75+OUT*(hz**1.2)[...,None]*.5)*amt
    bg=255-(255-bg.clip(0,255))*(255-li.clip(0,255))/255
    if not pre and not fz or fz and i<10:              # echo outlines bursting out on the beat
        for q,(s,al) in enumerate(((.10,.5),(.22,.3))):
            e=warp(m,1+s*(.35+b*1.6 if not fz else .35+i/9),0,0,mode=cv2.BORDER_CONSTANT);e=np.abs(cv2.GaussianBlur(e,(0,0),2)-cv2.GaussianBlur(e,(0,0),9))[...,None]
            bg+=CORE*e*al*2.6*(1-b if not fz else max(0,1-i/10))
    if fz and TXT:
        v=int(1000*(1-(1-min(1,i/22))**3));a=min(1,i/5)
        t=cv2.GaussianBlur(text(f"+{v}",FN,470),(0,0),.8);gl=cv2.GaussianBlur(t,(0,0),22)[...,None];bg=255-(255-bg.clip(0,255))*(1-gl*.55*a*OUT/255);bg=bg*(1-t[...,None]*a)+np.float32([255,250,246])*t[...,None]*a
    fg=(im-118)*(1.0 if pre else 1.14)+(118-10*u if pre else 122)
    rim=(np.clip(m-cv2.GaussianBlur(np.roll(m,14,0),(0,0),10),0,1)*m)[...,None];fg=fg+CORE*rim*(.55*amt)
    o=bg*(1-m[...,None])+fg*m[...,None]
    if fz and TXT:
        t=text("AURA",FS,700 if False else 1560)[...,None]*min(1,max(0,(i-14)/6));o=o*(1-t)+np.float32([255,250,246])*t
    ca=int(round((13 if not pre else 0)*hit+(2 if not pre else 1)));o=np.stack([np.roll(o[...,0],-ca,1),o[...,1],np.roll(o[...,2],ca,1)],-1)
    o*=VG;lum=cv2.resize(GR[k%6],(W,H),interpolation=cv2.INTER_LINEAR);o+=lum[...,None]*(8 if pre else 6)
    if pre:
        h=int(H*.105);o[:h]=0;o[-h:]=0
        if k>=DROP-3: o*=0
        elif k<10: o*=k/10
    fa={0:.95,1:.6,2:.32,3:.14}.get(i,0)*(1 if ti in(1,9) else .45) if ti else 0
    o=o+(255-o)*fa
    for a,b,tx in CAP:
        if a<=k/30<b and not DROP-3<=k<DROP: t=text(tx,FC,1440)[...,None];o=o*GD*(1-t)+np.float32([255,255,255])*t
    if k>N-14: o*=(N-1-k)/13
    return o.clip(0,255).astype(np.uint8)
if __name__=="__main__":
    cv2.setNumThreads(1);a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    if out.endswith(".jpg"):
        L=[cv2.resize(frame(k),(270,480),interpolation=cv2.INTER_AREA) for k in map(int,sys.argv[4].split(","))];cv2.imwrite(out,np.hstack(L))
    else:
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","12","-threads","1","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
        for k in range(a,b): p.stdin.write(frame(k).tobytes())
        p.stdin.close();p.wait()
