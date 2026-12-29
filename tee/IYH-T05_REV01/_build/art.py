# IYH-T05 IYC tee: reuses the T01 tee flat, CSS and helpers
R="/home/user/InYourHouse/"
s=open(R+"tee/IYH-T01_REV01/_build/build.py").read()
exec(s[:s.index("BKC=(")].replace("IYH-T01_REV01/artwork","IYH-T05_REV01/artwork"))
exec(s[s.index("FV="):s.index("p1=f")].replace("IYH-T01","IYH-T05"))
from draw import WP,WW,WH
N=6
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
_t=TTFont(R+"tee/IYH-T02_REV01/_build/nhd_med.otf");_g=_t.getGlyphSet();_c=_t.getBestCmap();_u=_t["head"].unitsPerEm;_cap=_t["OS/2"].sCapHeight
import re
TXT="IN YOUR CUNT";TR=-.022*_u
def text_path(k,x,y):
    """outlined line; ink left edge at x, baseline y, k = output units per font unit. Returns path, ink width"""
    o=[];cx=0
    for ch in TXT: o.append((_c[ord(ch)],cx));cx+=_g[_c[ord(ch)]].width+TR+(.05*_u if ch==' ' else 0)
    bp=BoundsPen(_g)
    for n,dx in o: _g[n].draw(TransformPen(bp,(1,0,0,1,dx,0)))
    x0,_,x1,_=bp.bounds;p=SVGPathPen(_g,ntos=lambda v:f"{v:.3f}")
    for n,dx in o: _g[n].draw(TransformPen(p,(k,0,0,-k,x+(dx-x0)*k,y)))
    return p.getCommands(),(x1-x0)*k
_,_w1=text_path(1,0,0)
def art(mh,mx_,my,tw,ty):
    """one even-odd path in monogram units: logo + line, inverted where they overlap.
    mh logo height mm; mx_,my logo centre mm from CF / below HSP; tw line width mm; ty line centre mm below HSP"""
    q=BH/mh;k=tw/_w1;cap=_cap*k
    ox=lambda X:BX+BW/2+(X-mx_)*q; oy=lambda Y:BY+BH/2+(Y-my)*q
    t,_=text_path(k*q,ox(-tw/2),oy(ty+cap/2));return MP+" "+t,q,cap
COL=("#161616","#7d7d7d","#555");INK="#F4F2EC"
def body():
    r=[hps,sh];z=lambda a:f(a)
    a=(sh[0]-8,(sh[1]+ua[1])/2);nd=57;w=13;h=(hps[0]+w,hps[1]+w*.22);m=mx
    return (f"M{z(h)} L{z(sh)} Q{z(a)} {z(ua)} L{z(hem)} L{z(m(hem))} L{z(m(ua))} Q{z(m(a))} {z(m(sh))} L{z(m(h))} "
            f"C{CX-58},{36+nd*1.3+w*1.45:.1f} {CX+58},{36+nd*1.3+w*1.45:.1f} {z(h)} Z")
_n=[0]
def raw(s): return re.sub(r'<path [^>]*stroke-dasharray="3 2"/>','',s)
def seams(back=False):
    o=""
    for m in(lambda a:a,mx):
        for d in(f"M{f(m(hps))} L{f(m(sh))}",f"M{f(m(sh))} Q{f(m((sh[0]-8,(sh[1]+ua[1])/2)))} {f(m(ua))}",f"M{f(m(ua))} L{f(m(hem))}"):
            o+=f'<path d="{d}" fill="none" stroke="#161616" stroke-width="5.4"/><path d="{d}" fill="none" stroke="{INK}" stroke-width="4.2" stroke-dasharray=".9 1.5"/>'
    return o
def blank(back=False): return raw(tee(*COL,back=back)).replace("#0c0c0c","#0a0a0a")
def place(P): 
    p,q,_=art(*P);k=U/10/q;_n[0]+=1;c=f"bd{_n[0]}"
    return f'<clipPath id="{c}"><path d="{body()}"/></clipPath><g clip-path="url(#{c})"><g transform="translate({CX+P[1]*U/10-(BX+BW/2)*k:.3f} {Y0+P[2]*U/10-(BY+BH/2)*k:.3f}) scale({k:.6f})"><path d="{p}" fill="{INK}" fill-rule="evenodd"/></g></g>'
PLACE=(760,70,430,540,350)
def front(P=None): return blank()+place(P or PLACE)+seams()
def back(): return blank(True)+seams(True)
