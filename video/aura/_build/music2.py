import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
from shots import V
sr=44100;bt=14/30;T=35*bt;n=int(T*sr);rng=np.random.default_rng(3)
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

D=14*bt;VO=18.9*bt;VE=29.6*bt;HIT=30
def voice(ss,d):
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-t",str(d),"-i",V,"-af","highpass=f=110,equalizer=f=3000:t=q:w=1:g=3,acompressor=threshold=-24dB:ratio=4:attack=5:release=120:makeup=4","-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True)
    v=np.frombuffer(r.stdout,np.float32).astype(float);v=v/np.percentile(np.abs(v),99.7);v=np.tanh(v*.95);m=int(.02*sr);v[:m]*=np.linspace(0,1,m);v[-3*m:]*=np.linspace(1,0,3*m);return v
v1=voice(28.85,6.38);v2=voice(44.9,5.0)
# lead: quiet bed so every word reads
t=tt(D-.1);dr=sum(np.sin(2*np.pi*hz(m)*(1+c)*t+c*900) for m in(41,48,53) for c in(-.0025,.0025));add(f(np.tanh(dr*.5),420)*np.minimum(1,t/1.5),0,.09)
for b in range(0,14,2): add(f(kick(.5),160),b*bt,.32);add(f(kick(.4),140),b*bt+.2,.2)
t=tt(3*bt);no=rng.normal(size=len(t));add(f(no,2500,9000)*(t/t[-1])**3,11*bt-.1,.13)
bus=np.zeros(len(L));mel=[(0,77),(1.5,77),(2,80),(3,77),(3.5,75),(4,72),(5.5,72),(6,75),(7,77),(7.5,73)]
bl=[(0,1.4,29,None),(1.5,.45,29,None),(2.5,1.4,29,32),(4,1.4,25,None),(5.5,.45,25,None),(6.5,1.4,27,24)]
inv=lambda q:VO/bt-.2<q<VE/bt
for bar in range(2):
    o=14+bar*8
    for q,m in mel:
        g=.05 if inv(o+q) else .24
        x=bell(m);add(x,(o+q)*bt,g,.25 if int(q*2)%2 else -.25);i=int((o+q)*bt*sr);bus[i:i+len(x)]+=x*g/.24
    for q,d,m,to in bl: add(bass(m,min(d,30-o-q+.1)*bt,to),(o+q)*bt,.24 if inv(o+q) else .5)
    for q in(0,1.5,2.5,4,5.5,6.5,7.25): add(kick(),(o+q)*bt,.42 if inv(o+q) else .85)
    for q in(1,3,5,7):
        g=.12 if inv(o+q) else .42;c=clap();add(c,(o+q)*bt,g);i=int((o+q)*bt*sr);bus[i:i+len(c)]+=c*g
    for q in np.arange(0,8,.25): add(hat(.05),(o+q)*bt,(.05 if inv(o+q) else .17),.4 if q%.5 else -.3)
for b,g in((14,.6),(30,.75)):
    t=tt(2);add(hp(rng.normal(size=len(t)),2500)*np.exp(-t*2.6),b*bt,.4*g);add(np.tanh(3*np.sin(2*np.pi*(34*t+9*(1-np.exp(-9*t)))))*np.exp(-t*1.8),b*bt,g*.85)
for q,m in((30,65),(31.5,68),(32,72)): x=bell(m,1.2);add(x,q*bt,.24);bus[int(q*bt*sr):int(q*bt*sr)+len(x)]+=x
for ch,sd in((L,1),(Rr,2)): ch+=np.roll(rev(bus,1.6,3.6)[:len(L)],sd*300)*.06
M=np.stack([L,Rr],1)[:n];M[int((14*bt-.1)*sr):int(14*bt*sr)]*=.02;M=np.tanh(M*1.1)*.78
VV=np.zeros(n)
for v,t0 in((v1,0),(v2,VO)): i=int(t0*sr);VV[i:i+len(v)]+=v*.66
o=M+VV[:,None];o[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr))[:,None]
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1)
for nme,a,b in(("lead",0,13.6*bt),("drop",14*bt,VO),("voice over",VO,VE),("end",30*bt,33*bt)):
    s=slice(int(a*sr),int(b*sr));k=lambda x:f(x,300,3400);print(nme,"voice",db(VV[s]),"music",db(M[s]),"| speech band: voice",db(k(VV)[s]),"music",db(k(M[:,0])[s]))
wavfile.write("mix2.wav",sr,(np.clip(o*.8,-1,1)*32000).astype(np.int16))
