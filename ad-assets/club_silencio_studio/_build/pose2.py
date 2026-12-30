import cv2,numpy as np
O=np.float64([(-7.2,4.1,1.47),(5.95,16.6,.85),(7.2,4.1,1.47),(-3.9,.6,0),(3.9,.6,0),(0,-.1,1.0),(-3.9,.6,-2.2),(3.9,.6,-2.2),(-7.1,10.0,1.4)])
I=np.float64([(405,955),(600,368),(1150,965),(665,1145),(1020,1130),(880,1125),(645,1232),(935,1215),(100,600)])

w=[0,3,4,5,6,7,3,4,5];O2=np.vstack([O,O[w]]);I2=np.vstack([I,I[w]]);f=4200
K=np.float64([[f,0,603],[0,f,847],[0,0,1]]);ok,r,t=cv2.solvePnP(O2,I2,K,None,flags=cv2.SOLVEPNP_SQPNP);r,t=cv2.solvePnPRefineLM(O2,I2,K,None,r,t);R=cv2.Rodrigues(r)[0]
def rot(ax,d): return cv2.Rodrigues(np.float64(ax)*np.radians(d))[0]
def save(n,yaw,pit,rol,dx,dy,sc):
    R2=rot((0,0,1),rol)@R@rot((0,0,1),yaw)@rot((1,0,0),pit);c=np.float64([0,3,0]);t2=(R@c+t.ravel())-R2@c;t2[2]/=sc;t2[0]+=dx;t2[1]+=dy;np.savez(n,R=R2,t=t2,f=f);print(n,np.round(cv2.projectPoints(O,cv2.Rodrigues(R2)[0],t2,K,None)[0][:,0]).tolist())
save("A.npz",0,0,0,0,0,1);save("B.npz",8,0,0,0,0,.97);save("C.npz",-8,0,0,0,0,.97)
