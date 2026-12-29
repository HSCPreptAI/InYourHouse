import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
from shots import V
from grid import *
sr=44100;bt=BT;T=END;n=int(T*sr);rng=np.random.default_rng(3)
L=np.zeros(n+sr*2);Rr=np.zeros(n+sr*2)
def f(x,lo,hi=None,o=2):
    k=butter(o,lo if hi is None else [lo,hi],"low" if hi is None else "band",fs=sr,output="sos");return sosfilt(k,x)
def hp(x,c): return sosfilt(butter(2,c,"high",fs=sr,output="sos"),x)
def add(x,t,g=1,p=0):
    i=int(t*sr);m=min(len(x),len(L)-i)
    if m>0: L[i:i+m]+=x[:m]*g*np.cos((p+1)*np.pi/4)*1.414;Rr[i:i+m]+=x[:m]*g*np.sin((p+1)*np.pi/4)*1.414
tt=lambda d:np.arange(int(d*sr))/sr
hz=lambda m:440*2**((m-69)/12)
def kick(d=.42):
    t=tt(d);return np.tanh(3*np.sin(2*np.pi*(46*t+ (170/28)*(1-np.exp(-28*t))))*np.exp(-6.5*t))+.25*hp(rng.normal(size=len(t)),3000)*np.exp(-t*260)
def bass(m,d,to=None):
    t=tt(d);m1=m if to is None else to;p=m+(m1-m)*np.clip((t-d*.45)/(d*.3),0,1);ph=2*np.pi*np.cumsum(hz(p))/sr
    e=np.minimum(1,t*200)*np.minimum(1,(d-t)*40)*np.exp(-t*.9);x=np.tanh(4.5*np.sin(ph)*e);return f(x+.2*np.tanh(9*np.sin(ph))*e,1800)
def bell(m,d=.3):
    t=tt(d);a=hz(m);x=np.sign(np.sin(2*np.pi*a*t))+np.sign(np.sin(2*np.pi*a*1.4983*t))*.7;x=f(x,500,5200);return np.tanh(2.2*x*(np.exp(-t*11)+.35*np.exp(-t*40)))
def clap():
    t=tt(.25);x=f(rng.normal(size=len(t)),900,5500);e=np.exp(-t*22)+sum(np.where(t>q,np.exp(-(t-q)*180),0) for q in(0,.011,.022));return np.tanh(1.6*x*e)
def hat(d=.05): t=tt(d);return hp(rng.normal(size=len(t)),7500)*np.exp(-t*70)
def ir(s,dk): t=tt(s);return hp(rng.normal(size=len(t))*np.exp(-t*dk),250)
def rev(x,s=1.8,dk=3.2):
    k=ir(s,dk);y=fftconvolve(x,k);return y/np.sqrt((k**2).sum())

def voice(ss,d):
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-t",str(d),"-i",V,"-af","highpass=f=110,equalizer=f=3000:t=q:w=1:g=3,acompressor=threshold=-24dB:ratio=4:attack=5:release=120:makeup=4","-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True)
    v=np.frombuffer(r.stdout,np.float32).astype(float);v=v/np.percentile(np.abs(v),99.7);v=np.tanh(v*.95);m=int(.02*sr);v[:m]*=np.linspace(0,1,m);v[-3*m:]*=np.linspace(1,0,3*m);return v

v1=voice(28.85,6.3);v2=voice(44.9,5.0);v3=voice(52.12,1.42)
r_,song=wavfile.read("song.wav");song=song.astype(float)/32768
# exact attack of the first big hit
q=np.abs(f(song[:,0],160));w=int(.004*sr);env=np.convolve(q,np.ones(w)/w,"same");i0=int(3.56*sr);seg=env[i0:int(3.78*sr)];S0=(i0+np.argmax(np.diff(seg[::40])>np.diff(seg[::40]).max()*.5)*40)/sr
print("song drop at %.3f"%S0)
SG=np.zeros((n,2))
def put(v,s,d,g=1,fi=.004,fo=.02):
    a,b,m=int(v*sr),int(s*sr),int(d*sr)
    if b<0: a-=b;m+=b;b=0
    x=song[b:b+m].copy();x=x[:max(0,n-a)];e=np.minimum(1,np.arange(len(x))/(fi*sr))*np.minimum(1,np.arange(len(x))[::-1]/(fo*sr));SG[a:a+len(x)]+=x*(e*g)[:,None]
put(0,S0-D1,D1-.10,1,.3,.03)            # song's own intro builds under the first roast
put(D1,S0,5*BAR+.02,1,.002,.05)
put(D2,S0,4*BAR,1,.002,.01)
put(FZ,S0,.30,1,.002,.12)
tv=np.arange(n)/sr
g=np.interp(tv,[0,D1-1.2,D1-.12,D1-.1,D1,V2-.12,V2+.03,V2+4.95,V2+5.1,n/sr],[.30,.36,.5,0.5,1,1,.26,.26,1,1])
SG*=g[:,None]
M_=(tv>V2-.05)&(tv<V2+5.02)              # clear space for the voice in the speech range
for c in(0,1):
    k=sosfilt(butter(2,[500,3500],"bandstop",fs=sr,output="sos"),SG[:,c]);a=np.convolve(M_.astype(float),np.ones(2000)/2000,"same")*.45;SG[:,c]=SG[:,c]*(1-a)+k*a
# extra weight under the hits
def boom(t0,g,dk=1.8): t=tt(2.6);add(np.tanh(3.2*np.sin(2*np.pi*(33*t+9*(1-np.exp(-9*t)))))*np.exp(-t*dk),t0,g);add(hp(rng.normal(size=len(t)),2200)*np.exp(-t*2.4),t0,g*.22)
boom(D1,.55);boom(FO,.38,2.4);boom(D2,.75);boom(FZ,.85,1.3)
for b in range(1,4): boom(D2+b*BAR,.28,4)
def riser(t0,d,g): t=tt(d);no=rng.normal(size=len(t));add(f(no,1200,9000)*(t/d)**3,t0,g);add(np.sin(2*np.pi*np.cumsum(120*2**(t/d*2.5))/sr)*(t/d)**2.5,t0,g*.35)
riser(D1-1.5,1.38,.2);riser(FO+.5,BAR-.6,.30);riser(FZ-BAR,BAR-.02,.13)
t=tt(D1-.1);add(f(np.tanh(sum(np.sin(2*np.pi*hz(m)*(1+c)*t+c*900) for m in(37,44) for c in(-.0025,.0025))*.6),300)*np.minimum(1,t),0,.07)
t=tt(BAR);add(f(np.sin(2*np.pi*hz(37)*t)*np.exp(-t*.8),200),FO,.12)
X=np.stack([L,Rr],1)[:n];VV=np.zeros(n)
for v,t0 in((v1,V1),(v2,V2),(v3,V3)): i=int(t0*sr);VV[i:i+len(v)]+=v*.66
wt=int(.25*sr);VR=rev(v3,1.4,4)[:int(1.6*sr)];i=int(V3*sr);X[i:i+len(VR)]+=(VR/np.abs(VR).max()*.10)[:,None]
def out(M,name):
    M=np.tanh(M*1.05)*.8;o=M+VV[:,None];o[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr))[:,None];wavfile.write(name,sr,(np.clip(o*.8,-1,1)*32000).astype(np.int16));return M
M=out(SG*1.15+X,"mix3.wav");out(X*.6,"voice3.wav")
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);k=lambda x:f(x,300,3400)
for nme,a,b in(("lead",0,D1-.3),("drop1",D1,V2),("roast2",V2,V2+5),("respect",V3,V3+1.4),("drop2",D2,FZ),("end",FZ,END)):
    s=slice(int(a*sr),int(b*sr));print(nme,"full",db(M[s]+VV[s,None]),"| speech band voice",db(k(VV)[s]),"music",db(k(M[:,0])[s]))
