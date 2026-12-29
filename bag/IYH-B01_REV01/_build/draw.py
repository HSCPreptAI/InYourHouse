# AMUR bag flats. 8 units = 1 cm
import math,random,pymupdf
from vestart import MP,VB,BX,BY,BW,BH
R="/home/user/InYourHouse/";A=R+"bag/IYH-B01_REV01/artwork/"
G,B,K,T="#BB8850","#8A4A28","#15100F","#151515"
U=8;L=46;D=24
_d=pymupdf.open(R+"polo/IYH-P01_REV20/IYH-P01-Black-REV20.pdf")[4]
_g=[x for x in _d.get_drawings() if x.get("fill") and min(x["fill"])>.9 and len(x["items"])>2000 and x["rect"].width>50][0]
_r=_g["rect"];WP="";_last=None;S0=100/_r.width
for it in _g["items"]:
    a,b=it[1],it[2]
    if _last is None or abs(a.x-_last.x)+abs(a.y-_last.y)>1e-3: WP+=f"M{(a.x-_r.x0)*S0:.2f},{(a.y-_r.y0)*S0:.2f}"
    WP+=f"L{(b.x-_r.x0)*S0:.2f},{(b.y-_r.y0)*S0:.2f}";_last=b
WW,WH=100,_r.height*S0
MH=70;MW=MH*BW/BH
# --- leopard tile, repeats every 120 mm both ways, units = cm
rnd=random.Random(7);TS=12
def blob(cx,cy,rx,ry,rot,n=9,j=.16):
    p=[]
    for i in range(n):
        t=2*math.pi*i/n;k=1+rnd.uniform(-j,j);x,y=rx*k*math.cos(t),ry*k*math.sin(t)
        p.append((cx+x*math.cos(rot)-y*math.sin(rot),cy+x*math.sin(rot)+y*math.cos(rot)))
    m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2);s=m(p[-1],p[0]);o=f"M{s[0]:.2f},{s[1]:.2f}"
    for i in range(n): e=m(p[i],p[(i+1)%n]);o+=f"Q{p[i][0]:.2f},{p[i][1]:.2f} {e[0]:.2f},{e[1]:.2f}"
    return o+"Z"
pts=[]
def far(x,y,r):
    for a,b,q in pts:
        dx=min(abs(a-x),TS-abs(a-x));dy=min(abs(b-y),TS-abs(b-y))
        if math.hypot(dx,dy)<(r+q)*.93: return False
    return True
br,bk="",""
def put(f):
    global br,bk
    st=rnd.getstate()
    for ox in(-TS,0,TS):
        for oy in(-TS,0,TS):
            rnd.setstate(st);b,k=f(ox,oy);br+=b;bk+=k
for r,tries in((.86,3000),(.62,3000),(.26,2500)):
    for _ in range(tries):
        x,y=rnd.uniform(0,TS),rnd.uniform(0,TS)
        if not far(x,y,r): continue
        pts.append((x,y,r))
        if r<.3: f=lambda ox,oy:("",blob(x+ox,y+oy,rnd.uniform(.16,.27),rnd.uniform(.13,.19),rnd.uniform(0,3),7) if -1<x+ox<13 and -1<y+oy<13 else "")
        else:
            def f(ox,oy):
                keep=-1<x+ox<13 and -1<y+oy<13
                rx,ry,ro=r*rnd.uniform(.6,.72),r*rnd.uniform(.46,.6),rnd.uniform(0,3.1)
                b=blob(x+ox,y+oy,rx*.95,ry*.95,ro);n=rnd.choice((3,4,4,5));gap=rnd.randrange(n);k=""
                for i in range(n):
                    if i==gap and rnd.random()<.55: continue
                    t=2*math.pi*(i+rnd.uniform(-.12,.12))/n
                    px,py=rx*math.cos(t),ry*math.sin(t);qx=x+ox+px*math.cos(ro)-py*math.sin(ro);qy=y+oy+px*math.sin(ro)+py*math.cos(ro)
                    k+=blob(qx,qy,rx*rnd.uniform(.8,1.02)*(3.6/n),r*rnd.uniform(.27,.37),ro+math.atan2(rx*math.sin(t),ry*math.cos(t))+math.pi/2,8)
                return (b,k) if keep else ("","")
        put(f)
DEFS=f'<clipPath id="tc"><rect x="0" y="0" width="{TS}" height="{TS}"/></clipPath><g id="tile" clip-path="url(#tc)"><path d="{br}" fill="{B}"/><path d="{bk}" fill="{K}"/></g>'
_n=[0]
def print_(shape,x0,y0,x1,y1):
    """fill shape (svg element without fill) with the print, true scale"""
    _n[0]+=1;c=f"c{_n[0]}";s=f'<clipPath id="{c}">{shape}</clipPath><g clip-path="url(#{c})"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{G}"/>'
    y=y0
    while y<y1:
        x=x0
        while x<x1: s+=f'<use href="#tile" transform="translate({x} {y}) scale({U})"/>';x+=TS*U
        y+=TS*U
    return s+"</g>"
def rr(x,y,w,h,r,extra): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" {extra}/>'
ST='fill="none" stroke="#777" stroke-width=".8" stroke-dasharray="3 2"'
TR=f'fill="{T}" stroke="#5a5a5a" stroke-width="1"'
def mono(cx,cy,ink="#fff"): k=MH/10*U/BH;return f'<g transform="translate({cx-(BX+BW/2)*k:.2f} {cy-(BY+BH/2)*k:.2f}) scale({k:.6f})"><path d="{MP}" fill="{ink}" fill-rule="evenodd"/></g>'
def word(cx,cy,ink="#fff"): k=U/10;return f'<g transform="translate({cx-WW*k/2:.2f} {cy-WH*k/2:.2f}) scale({k})"><path d="{WP}" fill="{ink}"/></g>'
# front view: body top-left at (X0,Y0)
X0,Y0=56,130
def front(art=True,plain=False):
    w,h=L*U,D*U;cx=X0+w/2;s=""
    body=rr(X0,Y0,w,h,14,"")
    # far handle and near handle (webbing 3.8 cm, centres 9.5 cm from middle, drop 14 cm)
    xs=(cx-9.5*U,cx+9.5*U);ww=3.8*U;top=Y0-14*U
    def handle(o=0,shade=T):
        a,b=xs[0]-ww/2,xs[1]+ww/2
        return f'<path d="M{a},{Y0+4} C{a},{top+20-o} {a+34},{top-o} {cx-30},{top-o} L{cx+30},{top-o} C{b-34},{top-o} {b},{top+20-o} {b},{Y0+4} L{b-ww},{Y0+4} C{b-ww},{top+46-o} {b-ww-16},{top+ww-o} {cx+26},{top+ww-o} L{cx-26},{top+ww-o} C{a+ww+16},{top+ww-o} {a+ww},{top+46-o} {a+ww},{Y0+4} Z" fill="{shade}" stroke="#5a5a5a" stroke-width="1"/>'
    s+=handle()
    s+=rr(cx-6*U,top-3,12*U,ww+6,6,TR)+rr(cx-6*U+4,top+1,12*U-8,ww-2,4,ST)
    s+=rr(X0,Y0,w,h,14,f'fill="#F4F4F4"') if plain else print_(body,X0,Y0,X0+w,Y0+h)
    # end binding and tabs
    for x in(X0-3,X0+w-5): s+=rr(x,Y0+4,8,h-8,4,TR)
    for x in(X0-15,X0+w+3): s+=rr(x,Y0+18,12,2.5*U,3,TR)
    # zip along the top edge
    s+=rr(X0+1*U,Y0-4,w-2*U,8,3,TR)
    for x in xs:
        s+=rr(x-ww/2,Y0-2,ww,h+2,0,TR)+f'<path d="M{x-ww/2+4},{Y0+4}V{Y0+h-1}M{x+ww/2-4},{Y0+4}V{Y0+h-1}" {ST}/>'
        s+=f'<path d="M{x-ww/2+4},{Y0+22}H{x+ww/2-4}V{Y0+22+ww-8}H{x-ww/2+4}ZM{x-ww/2+4},{Y0+22}L{x+ww/2-4},{Y0+22+ww-8}M{x+ww/2-4},{Y0+22}L{x-ww/2+4},{Y0+22+ww-8}" fill="none" stroke="#777" stroke-width=".8"/>'
    s+=rr(X0,Y0,w,h,14,'fill="none" stroke="#000" stroke-width="1.4"')
    if art: s+=(rr(cx-MW/20*U-7,Y0+h/2-MH/20*U-7,MW/10*U+14,MH/10*U+14,5,f'fill="{T}"') if False else "")+mono(cx,Y0+h/2)
    return s
FV="24 4 432 336"
def end(art=True):
    r=D/2*U;c=(120,150);s=""
    s+=rr(c[0]-1.9*U,c[1]-r-10,3.8*U,20,4,TR)
    s+=f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="{T}" stroke="#000" stroke-width="1.4"/><circle cx="{c[0]}" cy="{c[1]}" r="{r-1*U}" fill="none" stroke="#6a6a6a" stroke-width="1"/>'
    s+=rr(c[0]-1.25*U,c[1]-r+12,2.5*U,3.2*U,3,TR)
    s+=f'<path d="M{c[0]-15},{c[1]-r+36}h30v8a15,15 0 0 1 -30,0Z" fill="none" stroke="#9a9a9a" stroke-width="3.2" stroke-linejoin="round"/>'
    if art: s+=word(*c)
    return s
EV="16 40 208 218"
def topv():
    w,h=L*U,D*U;x0,y0=56,20;cy=y0+h/2;cx=x0+w/2;s=print_(rr(x0,y0,w,h,14,""),x0,y0,x0+w,y0+h)
    for x in(cx-9.5*U,cx+9.5*U):
        for y,hh in((y0,h/2-3*U),(cy+3*U,h/2-3*U)): s+=rr(x-1.9*U,y,3.8*U,hh,0,TR)
    s+=rr(x0+1*U,cy-1.6*U,w-2*U,3.2*U,3,TR)+f'<path d="M{x0+1.6*U},{cy}H{x0+w-1.6*U}" stroke="#9a9a9a" stroke-width="3" stroke-dasharray="2 1.6"/>'
    for x in(cx-14,cx+4): s+=rr(x,cy-5,10,10,2,'fill="#2a2a2a" stroke="#aaa" stroke-width="1"')
    for x in(x0-3,x0+w-5): s+=rr(x,y0+4,8,h-8,4,TR)
    for x in(x0-15,x0+w+3): s+=rr(x,cy-1.25*U,12,2.5*U,3,TR)
    return s+rr(x0,y0,w,h,14,'fill="none" stroke="#000" stroke-width="1.4"')
TV="24 10 432 212"
if __name__=="__main__":
    sv=lambda b,v:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{v}"><defs>{DEFS}</defs>{b}</svg>'
    open(A+"flat_front.svg","w").write(sv(front(),FV));open(A+"flat_end.svg","w").write(sv(end(),EV));open(A+"flat_top.svg","w").write(sv(topv(),TV))
    open(A+"art_monogram.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{MW:.1f}mm" height="{MH}mm" viewBox="{VB}"><path d="{MP}" fill="#000" fill-rule="evenodd"/></svg>')
    open(A+"art_end_wordmark.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{WW}mm" height="{WH:.2f}mm" viewBox="0 0 {WW} {WH:.3f}"><path d="{WP}" fill="#000"/></svg>')
    print("mono",MH,round(MW,1),"word",WW,round(WH,1),"spots",len(pts),"litres",round(math.pi*144*46/1000,1))
