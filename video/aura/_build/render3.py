import cv2,numpy as np,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
import grid as G
W,H=1080,1920;w,h=W//2,H//2;FPS=30
b=G.BT;q=lambda s:int(round(s*FPS))
# (start sec, clip, f0, f1, zoom, dy, section)
S=[(0,"live",0,194,1,0,"lead")]
def seq(t,L,sec):
    for c,a,e,n,z,dy in L: S.append((t,c,a,e,z,dy,sec));t+=n*b
seq(G.D1,[("face",0,40,3,1.03,0),("front",10,27,2,1.0,125),("back",2,27,2,1.05,0),("face",40,55,1,1.45,120),
 ("arms",9,27,3,1.05,0),("shake",0,27,3,1.05,0),("intro",70,111,2,1.05,0),("turn",0,19,2,1.03,0),("face",36,55,2,1.32,110)],"drop")
S.append((G.FO,"resp",0,43,1.0,0,"hush"))
seq(G.D2,[("face",12,34,2,1.18,60),("back",8,24,1,1.4,60),("front",12,20,1,1.0,125),("intro",84,98,1,1.15,0),("shake",4,20,1,1.35,80),
 ("turn",2,14,1,1.12,0),("arms",12,26,1,1.25,0),("front",18,27,1,1.0,125),("face",40,55,1,1.5,130),("back",14,27,1,1.15,0),("sun1",0,13,1,1.2,0),
 ("shake",14,20,.5,1.2,40),("turn",6,11,.5,1.3,40),("arms",18,24,.5,1.4,40),("front",20,25,.5,1.0,125),
 ("intro",90,96,.5,1.35,40),("back",16,22,.5,1.6,90),("face",30,36,.5,1.45,120),("face",44,50,.5,1.85,190)],"drop2")
S.append((G.FZ,"face",30,30,1.02,30,"end"))
N=q(G.END);ST=[q(s[0]) for s in S]+[N]
C={}
def load(c):
    if c not in C:
        if len(C)>3: C.pop(next(iter(C)))
        C[c]=(np.load("live_f.npy",mmap_mode="r"),np.load("live_m.npy")) if c=="live" else (np.load(c+".npz")["f"],np.load(c+"_m.npy"))
    return C[c]
rs=np.random.default_rng(5);NO=cv2.GaussianBlur(cv2.resize(rs.normal(size=(60,34)).astype(np.float32),(270,960),interpolation=cv2.INTER_CUBIC),(0,0),5);NO/=np.abs(NO).max()
GR=[rs.normal(0,1,(h,w)).astype(np.float32) for _ in range(6)]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=np.clip(1.15-.62*(((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.66))**2),.25,1)[...,None]
GD=(1-.62*np.exp(-((yy-1440)/210)**2))[...,None]
hy,hx=np.mgrid[0:h,0:w].astype(np.float32);gx,gy=np.meshgrid(np.arange(270,dtype=np.float32),np.arange(480,dtype=np.float32))
CORE=np.float32([255,236,214]);OUT=np.float32([255,92,96])
EM=rs.uniform(size=(150,6))
FC=ImageFont.truetype("nhd_med.otf",62);FB=ImageFont.truetype("nhd_med.otf",150)
def text(s,font,cy):
    im=Image.new("L",(W,H),0);ImageDraw.Draw(im).text((W/2,cy),s,font=font,fill=255,anchor="mm");return np.asarray(im,np.float32)/255
v=G.V2-44.9;r0=G.V3-52.12
CAP=[(a-28.85,e-28.85,t) for a,e,t in((28.85,29.58,"YOU DON'T GET TO COME"),(29.58,30.38,"TO THIS BEAUTIFUL PLACE"),(30.38,30.98,"HAVE A LOOK AT THIS"),(30.98,32.12,"IT'S MAGNIFICENT"),(32.2,32.86,"AND YOU DON'T GET TO COME"),(32.86,33.45,"AND THROW RUBBISH"),(33.45,34.25,"ON THE BEACH"),(34.3,34.6,"OKAY"),(34.6,35.22,"DO YOU UNDERSTAND?"))]
CAP+=[(a+v,e+v,t) for a,e,t in((44.9,45.22,"AND THEN YOU"),(45.22,46.45,"NEVER EVER DO THIS AGAIN"),(46.45,47.6,"BECAUSE THIS IS AUSTRALIA"),(47.6,48.7,"THIS IS BEAUTIFUL"),(48.7,49.95,"WE HAVE TO LOOK AFTER THIS"))]
CAP+=[(a+r0,e+r0,t) for a,e,t in((52.12,52.8,"YOU HAVE TO"),(52.8,53.2,"RESPECT IT"),(53.2,53.62,"OKAY?"))]
def warp(a,z,dx,dy,mode=cv2.BORDER_REPLICATE):
    M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,H*.45*(1-z)+dy]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=mode)
def flame(m,f,pw):
    p=cv2.resize(m,(270,480),interpolation=cv2.INTER_AREA);o=np.zeros_like(p)
    for k in range(1,13):
        s=int(f*8+k*17)%470;n1=NO[s:s+480];s2=int(f*6+k*31+200)%470;n2=NO[s2:s2+480][:,::-1];z=1+.012*k*pw
        mx=((gx-135)/z+135+n1*k*3.2*pw).astype(np.float32);my=(gy+k*5.2*pw*(1+n2*.9)).astype(np.float32)
        o=np.maximum(o,cv2.remap(p,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*(1-k/13)**1.2)
    return cv2.resize(cv2.GaussianBlur(o,(0,0),2),(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1),cv2.resize(cv2.GaussianBlur(p,(0,0),26),(w,h)).clip(0,1)
def bolts(m,seed,n):
    r=np.random.default_rng(seed);L=np.zeros((h,w),np.uint8);c,_=cv2.findContours((cv2.resize(m,(w,h))>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    if not c: return L.astype(np.float32),L.astype(np.float32)
    c=max(c,key=len)[:,0];c=c[(c[:,1]<h*.8)&(c[:,0]>6)&(c[:,0]<w-6)]
    if len(c)<20: return L.astype(np.float32),L.astype(np.float32)
    cx,cy=c.mean(0)
    def go(p,a,l,th,d):
        pts=[p]
        while l>0:
            s=r.uniform(12,30);a2=a+r.normal(0,.55);p=(p[0]+np.cos(a2)*s,p[1]+np.sin(a2)*s);pts.append(p);l-=s
            if d and r.random()<.2: go(p,a+r.choice([-1,1])*r.uniform(.4,.9),l*.5,1,d-1)
        cv2.polylines(L,[np.int32(pts)],False,255,th,cv2.LINE_AA)
    for _ in range(n):
        p=c[r.integers(len(c))];a=np.arctan2(p[1]-cy-40,p[0]-cx);go(tuple(map(float,p)),a,r.uniform(180,420),2,2)
    L=L.astype(np.float32)/255;return L,cv2.GaussianBlur(L,(0,0),9)*3.2
def frame(k):
    t=k/FPS;i=max(j for j in range(len(S)) if ST[j]<=k);_,c,a,e,Z,DY,sec=S[i];u=(k-ST[i])/max(1,ST[i+1]-ST[i]-1);n=k-ST[i]
    F,M=load(c);j=int(round(a+(e-a)*u));j=min(j,len(F)-1);im=np.asarray(F[j]).astype(np.float32);m=cv2.GaussianBlur(cv2.resize(M[j],(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1),(0,0),2)
    r=np.random.default_rng(k);hot=sec in("drop","drop2","end");big=sec in("drop2","end")
    o0=G.D1 if t<G.FO else G.D2;bp=((t-o0)/b);fb=bp%1;hit=float(np.exp(-fb*4.5)) if hot else 0
    if sec=="end": tt=t-G.FZ;hit=float(np.exp(-tt*3))
    fl=0;down=0
    if sec=="lead":
        U=max(0,(t-3.9)/(G.D1-3.9));z=1+.05*t/G.D1+.10*U**2;amt=.95*U**1.5;pw=.25+U**2;sh=5*U**3;dk=.92-.42*U;q1=U
    elif sec=="hush": U=u;z=1.0+.13*u;amt=.10+.5*u**2;pw=.3+.6*u;sh=3*u**2;dk=.55-.12*u;q1=1
    else:
        z=Z*(1+.05*u+(.13 if big else .10)*hit);amt=1.05 if big else 1;pw=(1.45 if big else 1.15)+.5*hit;sh=(34 if big else 24)*hit+(5 if big else 2);dk=(.27 if big else .34)+.12*hit;q1=1
        if sec=="end": z=Z*(1+.10*u+.14*hit);sh=42*hit+2.5
    dx,dy=[float(x) for x in r.normal(0,1,2)*sh];dy+=DY
    im=warp(im,z,dx,dy);m=warp(m,z,dx,dy)
    B=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);mh=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)
    if hot and hit>.12:                     # radial smear of the world behind him
        A=B.copy()
        for s in range(1,6):
            zz=1+.045*s*hit*(1.5 if big else 1);A+=cv2.warpAffine(B,np.float32([[zz,0,w/2*(1-zz)],[0,zz,h*.4*(1-zz)]]),(w,h),borderMode=cv2.BORDER_REPLICATE)
        B=A/6
    g=B.mean(2,keepdims=True);bg=(g+(B-g)*(1-.4*q1))*dk*(1+q1*(np.float32([1.14,.92,.88])-1))
    light=np.zeros((h,w,3),np.float32)
    if amt>.01:
        fm,hz=flame(m,k,pw);light+=(OUT*fm[...,None]*1.0+CORE*(fm**2.2)[...,None]*.8+OUT*(hz**1.2)[...,None]*.55)*amt
    if hot:
        s=fb if sec!="end" else min(1,tt/.9)
        cx,cy=w/2+dx/2,h*.42
        rad=np.sqrt((hx-cx)**2+(hy-cy)**2);R=40+760*(1-(1-s)**2);wd=10+40*s;ring=np.exp(-((rad-R)/wd)**2)*(1-s)**1.3
        bi=int(bp+1e-6)
        if big or bi%4==0 or bi%4==2: light+=(CORE*.5+OUT*.5)*(ring*(1.0 if big or bi%4==0 else .55))[...,None]
        nb=0
        if sec=="end": nb=6 if tt<.35 else (3 if (k//3)%4==0 and tt<2 else 0)
        elif big: nb=5 if fb<.45 else 0
        elif fb<.35 and bi%2==0: nb=4
        if nb:
            Lb,Gb=bolts(m,(k//2)*7+i,nb);light+=CORE*Lb[...,None]*1.3+OUT*Gb[...,None]*.9
    if amt>.25:                             # embers
        E=np.zeros((h,w),np.float32);sp=1+.8*big
        for x0,y0,s0,p0,z0,b0 in EM[:150 if big else 80]:
            yp=(y0-t*(.12+.30*s0)*sp)%1.0;xp=(x0+.05*np.sin(t*2.2+p0*6.3))%1.0;rr=1+z0*1.7
            cv2.circle(E,(int(xp*w*16),int(yp*h*16)),int(rr*16),float((.4+.6*b0)*min(1,yp*4)),-1,cv2.LINE_AA,4)
        light+=(CORE*E[...,None]+OUT*cv2.GaussianBlur(E,(0,0),5)[...,None]*2.2)*min(1,amt)
    bg=255-(255-bg.clip(0,255))*(255-light.clip(0,255))/255;bg=cv2.resize(bg,(W,H),interpolation=cv2.INTER_LINEAR)
    ct=1+.14*q1 if hot else 1;fg=(im-118)*ct+(122 if hot else 118-10*q1*(sec=="lead"));fg*=1 if sec!="hush" else .86
    rim=(np.clip(m-cv2.GaussianBlur(np.roll(m,16,0),(0,0),11),0,1)*m)[...,None];fg=fg+CORE*rim*(.6*amt)
    if hot: fg=fg*(1+.10*hit)
    o=bg*(1-m[...,None])+fg*m[...,None]
    ca=int(round((22 if big else 15)*hit+(2 if hot else 1)))
    o=np.stack([np.roll(o[...,0],-ca,1),o[...,1],np.roll(o[...,2],ca,1)],-1)*VG
    o+=cv2.resize(GR[k%6],(W,H))[...,None]*(7 if hot else 8)
    if sec in("lead","hush"):
        bh=int(H*(.105 if sec=="lead" else .105+.10*min(1,n/6)));o[:bh]=0;o[-bh:]=0
    if sec=="lead" and k<8: o*=k/8
    if t>=G.D1-.10 and t<G.D1-1e-6 or t>=G.D2-.12 and t<G.D2-1e-6: o*=0
    x=0                                      # full flash only on the three big hits
    if any(k-q(d) in(0,1,2,3) for d in(G.D1,G.D2,G.FZ)): x={0:.95,1:.62,2:.34,3:.15}[min(abs(k-q(d)) for d in(G.D1,G.D2,G.FZ))]
    elif hot and n==0 and sec=="drop": x=.16
    o=o+(255-o)*x
    for a_,e_,s in CAP:
        if a_<=t<e_ and not(G.D1-.10<=t<G.D1):
            hs=sec=="hush";tx=text(s,FB if hs else FC,960 if hs else 1440)[...,None];o=o*(GD if not hs else .55)*(1-tx)+255*tx
    if k>N-16: o*=(N-1-k)/15
    return o.clip(0,255).astype(np.uint8)
if __name__=="__main__":
    cv2.setNumThreads(1);a,e,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    if out.endswith(".jpg"): cv2.imwrite(out,np.hstack([cv2.resize(frame(q(float(x))),(216,384),interpolation=cv2.INTER_AREA) for x in sys.argv[4].split(",")]))
    else:
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","13","-threads","1","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
        for k in range(a,e): p.stdin.write(frame(k).tobytes())
        p.stdin.close();p.wait()
