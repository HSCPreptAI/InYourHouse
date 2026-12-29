import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
from shots import V
sr=44100;bt=14/30;T=30*bt;n=int(T*sr);rng=np.random.default_rng(3)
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
D=8*bt
# intro: drone, heartbeat, riser
t=tt(D-.12);dr=sum(np.sin(2*np.pi*hz(m)*(1+c)*t+c*900) for m in(41,48,53,56) for c in(-.0025,.0025));dr=f(np.tanh(dr*.5),900)*np.minimum(1,t/1.2)
add(dr,0,.13);
for b in(0,2,4,6): add(f(kick(.5),220),b*bt,.55);add(f(kick(.4),180),b*bt+.2,.35)
t=tt(3*bt-.12);ris=np.zeros(len(t));no=rng.normal(size=len(t))
for i in range(12):
    a,b=i*len(t)//12,(i+1)*len(t)//12;ris[a:b]=f(no,300+i*450,900+i*900)[a:b]
add(ris*(t/t[-1])**2.2,5*bt,.42)
sw=np.sin(2*np.pi*np.cumsum(200*2**(t/t[-1]*2.5))/sr)*(t/t[-1])**2;add(f(np.tanh(sw*2),3000),5*bt,.10)
# voice
r=subprocess.run(["ffmpeg","-v","error","-ss","20.66","-t","2.8","-i",V,"-af","highpass=f=130,afftdn=nf=-25,acompressor=threshold=-22dB:ratio=5:attack=4:release=90:makeup=3,lowpass=f=7500","-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True)
v=np.frombuffer(r.stdout,np.float32).astype(float);v=v/np.abs(v).max();e=np.minimum(1,np.arange(len(v))/800)*np.minimum(1,np.arange(len(v))[::-1]/3000);v*=e
add(v,.35,.8);w=rev(v,1.2,5);add(w/np.abs(w).max(),.35,.13)
# drop
mel=[(0,77),(1.5,77),(2,80),(3,77),(3.5,75),(4,72),(5.5,72),(6,75),(7,77),(7.5,73)]
mel2=[(0,77),(1.5,77),(2,80),(3,84),(3.5,82),(4,80),(5,77),(6,75),(6.5,73),(7,72),(7.5,68)]
bl=[(0,1.4,29,None),(1.5,.45,29,None),(2.5,1.4,29,32),(4,1.4,25,None),(5.5,.45,25,None),(6.5,1.4,27,24)]
bus=np.zeros(len(L));end=26
for bar in range(3):
    o=8+bar*8
    for q,m in(mel if bar!=1 else mel2):
        if o+q<end: x=bell(m);add(x,(o+q)*bt,.23,.25 if int(q*2)%2 else -.25);i=int((o+q)*bt*sr);bus[i:i+len(x)]+=x
    for q,d,m,to in bl:
        if o+q<end: add(bass(m,min(d,end-o-q+.2)*bt,to),(o+q)*bt,.5)
    for q in(0,1.5,2.5,4,5.5,6.5,7.25):
        if o+q<end: add(kick(),(o+q)*bt,.85)
    for q in(1,3,5,7):
        if o+q<end: c=clap();add(c,(o+q)*bt,.42);i=int((o+q)*bt*sr);bus[i:i+len(c)]+=c*.6
    for q in np.arange(0,8,.25):
        if o+q<end: add(hat(.12 if q%1==.5 else .05),(o+q)*bt,.15 if q%.5 else .24,.4 if q%.5 else -.3)
for b,g in((8,.55),(24,.45),(26,.7)):
    t=tt(1.8);add(hp(rng.normal(size=len(t)),2500)*np.exp(-t*2.6),b*bt,.22*g/.5);t=tt(1.6);add(np.tanh(3*np.sin(2*np.pi*(34*t+9*(1-np.exp(-9*t)))))*np.exp(-t*2),b*bt,g*.8)
x=bell(65,1.4);add(x,26*bt,.3);bus[int(26*bt*sr):int(26*bt*sr)+len(x)]+=x
for ch,sd in((L,1),(Rr,2)):
    w=rev(bus,1.6,3.6)[:len(L)];ch+=np.roll(w,sd*300)*.07
o=np.stack([L,Rr],1)[:n];o[int(D*sr)-int(.1*sr):int(D*sr)]*=.05
g=np.ones(n);g[:int(D*sr)]=1.0
o=np.tanh(o*1.15)*.93;o[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr))[:,None]
wavfile.write("mix.wav",sr,(o*32000).astype(np.int16))
for a,b in((0,8),(8,16),(16,26),(26,30)): s=o[int(a*bt*sr):int(b*bt*sr)];print(a,b,"rms dB",round(20*np.log10(np.sqrt((s**2).mean())),1),"peak",round(abs(s).max(),2))
