import cv2,numpy as np
from scipy import ndimage as nd
from scipy.interpolate import splprep,splev
from skimage import measure
S=14.5/1720                                   # cm per px of front.png
K=1130/1808                                   # front.png px -> p1 px
p1=cv2.imread("p1.img");fr=cv2.resize(p1[400:800,40:1170],(1808,640),interpolation=cv2.INTER_CUBIC)
CX,CZ=900,335
LENS=[(1020,235),(1050,195),(1120,165),(1250,130),(1400,112),(1530,118),(1620,145),(1675,195),(1692,260),(1688,330),(1660,400),(1600,470),(1510,530),(1400,562),(1290,568),(1220,555),(1165,520),(1120,460),(1080,380),(1045,310)]
p=np.float64(LENS+LENS[:1]);tck,_=splprep(p.T,s=180,per=True);LC=np.array(splev(np.linspace(0,1,300,endpoint=False),tck)).T
mn=fr.min(2).astype(float);sat=fr.max(2)-mn
m=(mn<150)|(sat>60);l,k=nd.label(m);m=l==1+int(np.argmax(nd.sum(m,l,range(1,k+1))));m=nd.binary_fill_holes(nd.binary_closing(m,iterations=5))
pad=lambda a:np.pad(a,((120,120),(120,120)))
mir=np.zeros_like(m);xs=np.arange(m.shape[1]);j=2*CX-xs;ok=(j>=0)&(j<m.shape[1]);mir[:,xs[ok]]=m[:,j[ok]]
avg=(cv2.GaussianBlur(m.astype(np.float32),(0,0),6)+cv2.GaussianBlur(mir.astype(np.float32),(0,0),6))/2>.5
hole=np.zeros(m.shape,np.uint8)
for q in(LC,np.c_[2*CX-LC[:,0],LC[:,1]]): cv2.fillPoly(hole,[np.int32(np.round(q))],1)
M=pad(avg&(hole==0));D=(nd.distance_transform_edt(M)-nd.distance_transform_edt(~M))*S
wrap=lambda x:2.35*(np.abs(x)/7.2)**2.25
h=.045;X=np.arange(-7.9,7.9,h);Y=np.arange(-.7,4.6,h);Z=np.arange(-2.9,2.7,h)
gx,gz=np.meshgrid(X,Z,indexing="ij");d=nd.map_coordinates(D,[CZ+120-gz/S,CX+120+gx/S],order=1,mode="nearest")
r=.17;T=.27+.05*np.clip(1-np.abs(gx)/2,0,1)
yb=(Y[None,:,None]-wrap(gx)[:,None,:]);sl=np.sqrt(1+(2.35*2.25/7.2*(np.abs(gx)/7.2)**1.25)**2)
e=np.clip(r-d,0,None)/r
f1=1-np.sqrt(e[:,None,:]**2+(yb/(T*sl)[:,None,:])**2);f1*=.17
def ss(a,b,t): t=np.clip((t-a)/(b-a),0,1);return t*t*(3-2*t)
yy=Y[None,:,None];ax=np.abs(gx)[:,None,:];zz=gz[:,None,:]
xc=6.78+.40*ss(1.5,3.6,yy);zt=1.95+.03*ss(1.6,4,yy);zb=-.75+1.68*ss(1.7,3.7,yy);zc=(zt+zb)/2;hz=(zt-zb)/2
rr=.2;qx=np.abs(ax-xc)-(.25-rr);qz=np.abs(zz-zc)-(hz-rr)
f2=rr-(np.sqrt(np.clip(qx,0,None)**2+np.clip(qz,0,None)**2)+np.minimum(np.maximum(qx,qz),0))
f2=np.minimum(f2,np.minimum((yy-wrap(ax)+.12)*.75,4.05-yy))
kk=.10;F=np.maximum(f1,f2)+np.clip(kk-np.abs(f1-f2),0,None)**2/(4*kk)
F=nd.gaussian_filter(F,.7)
v,fc,_,_=measure.marching_cubes(F,0);v=v*h+[X[0],Y[0],Z[0]];lab=measure.label(F>0);print("pieces",lab.max(),"verts",len(v))
np.savez("front_mesh.npz",v=v,f=fc)
# lens surface
q=(LC-[CX,CZ])*[S,-S];c=q.mean(0);R=np.linspace(0,1.035,26);lv=[];lf=[];n=300
for r_ in R:
    P=c+(q-c)*r_;lv.append(np.c_[P[:,0],wrap(P[:,0])+.02,P[:,1]])
lv=np.concatenate(lv)
for i in range(len(R)-1):
    for a in range(n): b=(a+1)%n;lf.append((i*n+a,i*n+b,(i+1)*n+b,(i+1)*n+a))
np.savez("lens_mesh.npz",v=lv,f=np.array(lf))
# arm: measured outline of the real arm (px in arm.png, 142 px/cm)
ax_=np.array([45,200,600,1000,1400,1600,1700,1780,1822]);tp=np.array([60,75,115,145,172,190,199,214,252]);bt=np.array([215,216,224,237,265,300,328,342,300])
L=12.6;u=np.linspace(0,1,240);px=45+u*1777;t=np.interp(px,ax_,tp);b=np.interp(px,ax_,bt);t,b=[nd.gaussian_filter1d(a,3,mode="nearest") for a in(t,b)]
hh=(b-t)/2/142;cz=-((t+b)/2-137.5)/142+u*.62           # take out the camera tilt, keep the droop
hh[-14:]*=np.sqrt(1-(np.linspace(0,.985,14))**2)
yA=4.10+u*L;xA=7.18-.25*u**1.5-1.0*np.clip((u-.45)/.55,0,1)**2;zA=1.47+cz*1.0
nn=48;th=np.linspace(0,2*np.pi,nn,endpoint=False);sg=lambda a,p:np.sign(a)*np.abs(a)**p
AV=[];UV=[]
w=.235-.03*u;w[-14:]*=np.sqrt(1-(np.linspace(0,.97,14))**2)
for i in range(240):
    AV.append(np.c_[xA[i]+w[i]*sg(np.cos(th),.55),np.full(nn,yA[i]),zA[i]+hh[i]*sg(np.sin(th),.55)]);UV.append(np.c_[np.full(nn,u[i]),.5+.5*sg(np.sin(th),.55)])
AV=np.concatenate(AV);UV=np.concatenate(UV);AF=[(i*nn+a,i*nn+(a+1)%nn,(i+1)*nn+(a+1)%nn,(i+1)*nn+a) for i in range(239) for a in range(nn)]
np.savez("arm_mesh.npz",v=AV,uv=UV,f=np.array(AF),nn=nn)
# --- textures from the real photos
arm=cv2.imread("arm.png").astype(np.float32);W=3600;Hh=320
uu=np.linspace(0,1,W);pxx=45+uu*1777;tt=np.interp(pxx,ax_,tp)+5;bb=np.interp(pxx,ax_,bt)-5
vv=np.linspace(0,1,Hh)[:,None];tex=cv2.remap(arm,np.repeat(pxx[None],Hh,0).astype(np.float32),(tt+(bb-tt)*vv).astype(np.float32),cv2.INTER_CUBIC).clip(0,255)
lum=tex.min(2);let=(tex[...,0]>85)&(lum>70)
box=np.zeros((Hh,W),bool);x0,x1=int((170-45)/1777*W),int((632-45)/1777*W);box[int(Hh*.30):int(Hh*.94),x0:x1]=True
lm=cv2.GaussianBlur(((tex.min(2)-60)/90).clip(0,1),(0,0),1.6)*box;lm=np.clip((lm-.42)/.16,0,1)
grey=((tex.max(2)-tex.min(2))<40)&(tex.max(2)>55)                       # baked-in shine
kill=cv2.dilate(((lm>.02)|grey|(let&box)).astype(np.uint8),np.ones((21,21)))
sm=cv2.resize(tex.astype(np.uint8),(W//3,Hh//3));km=cv2.resize(kill,(W//3,Hh//3),interpolation=cv2.INTER_NEAREST);cl=cv2.resize(cv2.inpaint(sm,km,7,cv2.INPAINT_TELEA),(W,Hh),interpolation=cv2.INTER_CUBIC).astype(np.float32)
a=cv2.GaussianBlur(kill.astype(np.float32),(0,0),5)[...,None];cl=tex*(1-a)+cl*a
cv2.imwrite("side.png",cl)
seg=lm[:,x0:x1];can=np.zeros_like(lm);can[:,x0:x1]=seg[:,::-1]*0
near=cl.copy();o=seg                                  # right arm: hinge is on the viewer's right, so letters are laid in reversed u to read correctly
near[:,x0:x1]=near[:,x0:x1]*(1-o[:,::-1,None])+np.float32([150,214,240])*o[:,::-1,None]
gold=np.zeros((Hh,W),np.float32);gold[:,x0:x1]=o[:,::-1]
cv2.imwrite("arm_near.png",near);cv2.imwrite("gold_near.png",gold*255)
f=fr.astype(np.float32);g=((f.max(2)-f.min(2))<45)&(f.max(2)>70)|(hole>0)|(~avg)
kk=cv2.dilate(g.astype(np.uint8),np.ones((9,9)));f=cv2.inpaint(fr,kk,5,cv2.INPAINT_TELEA);cv2.imwrite("fronttex.png",f)
v_=np.vstack([cv2.resize(near,(1800,160)),cv2.resize(cl,(1800,160)),cv2.resize(f,(1800,637)).astype(np.float32)]);cv2.imwrite("tex.jpg",v_)
