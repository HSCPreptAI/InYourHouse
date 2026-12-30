import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
a,b,out,CY=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
rd=lambda p:cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/65535
F,Rf=rd(a),rd(b);H,W=F.shape[:2];k=W/2160;G=lambda x,s,sy=0:cv2.GaussianBlur(x,(0,0),max(.3,s*k),sigmaY=max(.3,(sy or s)*k))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);y,x=yy/H,xx/W
pt=[(0,(236,247,254)),(.20,(230,243,254)),(.42,(224,239,254)),(.62,(231,243,254)),(.685,(247,252,255)),(.72,(240,248,254)),(.80,(226,236,253)),(.90,(214,229,252)),(1,(208,222,249))]
bg=np.stack([np.interp(y,[p[0] for p in pt],[p[1][c] for p in pt]) for c in(2,1,0)],-1).astype(np.float32)
bg+=(9*np.exp(-(((x-.62)/.45)**2+((y-.16)/.25)**2)))[...,None]-np.float32([3,9,15])*np.clip((.45-x)/.45,0,1)[...,None]*1.2*(y<.7)[...,None]
def clean(P):                                  # smooth the grain in the out-of-focus edges only
    a=P[...,3];z=G(((a>.03)&(a<.97)).astype(np.float32),10);w=np.clip((z-.35)/.35,0,1)[...,None];return P*(1-w)+G(P,9)*w
F=clean(F)
def st(v,al,on): return on*(1-al[...,None])+v*al[...,None]
A=F[...,3];wall=cv2.warpAffine(A,np.float32([[1,0,40*k],[0,1,70*k]]),(W,H));ws=G(wall,70)*np.clip((.66-y)/.05,0,1);bg-=ws[...,None]*np.float32([10,30,42])
flo=np.clip((y-.70)/.30,0,1);R=[G(Rf,s) for s in(1.5,8,20)];u=flo*2;RR=sum(R[i]*np.clip(1-abs(u-i),0,1)[...,None] for i in range(3))
ra=RR[...,3];rc=RR[...,:3]/np.maximum(ra,1e-4)[...,None]*255;s=.56-.22*flo;pale=rc*.62+np.float32([240,214,206])*.38
bg=st(pale,ra*s*(y>.6),bg)
f=F[...,:3]*255
con=np.zeros((H,W),np.float32);c0=int(CY*H);bb=A[max(0,c0-int(34*k)):c0+int(8*k)].max(0);con[c0-int(2*k):c0+max(1,int(8*k))]=bb;bg*=1-np.clip(G(con,26,9)*1.5,0,1)[...,None]*np.float32([.28,.40,.45])
o=st(f,A,bg)
lo=np.clip((o-128)*1.03+129,0,255);o=lo+np.random.default_rng(2).normal(0,1,(H,W,1)).astype(np.float32)*k
im=Image.fromarray(o.clip(0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(im);c=(112,116,124)
q=lambda n:int(n*k);md=ImageFont.truetype("../aura/nhd_med.otf",q(46));ro=ImageFont.truetype("/home/user/InYourHouse/assets/NHaasGroteskTXPro-55Rg.otf",q(33))
X,Y=int(.16*W),int(.748*H);d.text((X,Y),"CLUB SILENCIO",font=md,fill=c)
for i,t in enumerate(("FRAME: TORTOISESHELL","LENS: BROWN","DATE: OCTOBER 2026")): d.text((X,Y+q(108)+i*q(43)),t,font=ro,fill=c)
im.save(out)
