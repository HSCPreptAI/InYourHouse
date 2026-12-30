import cv2,numpy as np
O=np.float64([(-7.2,4.1,1.47),(5.95,16.6,.85),(7.2,4.1,1.47),(-3.9,.6,0),(3.9,.6,0),(0,-.1,1.0),(-3.9,.6,-2.2),(3.9,.6,-2.2),(-7.1,10.0,1.4)])
I=np.float64([(405,955),(600,368),(1150,965),(665,1145),(1020,1130),(880,1125),(645,1232),(935,1215),(100,600)])
best=None
for f in range(1400,7000,100):
    K=np.float64([[f,0,603],[0,f,847],[0,0,1]])
    for fl in(cv2.SOLVEPNP_EPNP,cv2.SOLVEPNP_SQPNP):
        ok,r,t=cv2.solvePnP(O,I,K,None,flags=fl);r,t=cv2.solvePnPRefineLM(O,I,K,None,r,t)
        e=np.sqrt(((cv2.projectPoints(O,r,t,K,None)[0][:,0]-I)**2).sum(1).mean())
        if t[2]>0 and(best is None or e<best[0]): best=(e,f,r,t)
e,f,r,t=best;R=cv2.Rodrigues(r)[0];print("err",e,"f",f,"t",t.ravel());print(R);print(np.round(cv2.projectPoints(O,r,t,np.float64([[f,0,603],[0,f,847],[0,0,1]]),None)[0][:,0]))
np.savez("pose.npz",R=R,t=t,f=f)
for f in(1600,2000,2500,3000,4000,5000):
    K=np.float64([[f,0,603],[0,f,847],[0,0,1]]);ok,r,t=cv2.solvePnP(O,I,K,None,flags=cv2.SOLVEPNP_SQPNP);r,t=cv2.solvePnPRefineLM(O,I,K,None,r,t);q=cv2.projectPoints(O,r,t,K,None)[0][:,0];print(f,round(float(np.sqrt(((q-I)**2).sum(1).mean())),1),t.ravel().round(1))
    np.savez(f"pose{f}.npz",R=cv2.Rodrigues(r)[0],t=t,f=f)
