# IYH-T06 Hosso tee: reuses the T01 tee flat, CSS and helpers
R="/home/user/InYourHouse/"
s=open(R+"tee/IYH-T01_REV01/_build/build.py").read()
exec(s[:s.index("BKC=(")].replace("IYH-T01_REV01/artwork","IYH-T06_REV02/artwork"))
exec(s[s.index("FV="):s.index("p1=f")].replace("IYH-T01","IYH-T06"))
from draw import WP,WW,WH
N=6
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
_t=TTFont(R+"tee/IYH-T02_REV01/_build/nhd_med.otf");_g=_t.getGlyphSet();_c=_t.getBestCmap();_u=_t["head"].unitsPerEm;_cap=_t["OS/2"].sCapHeight
LINES=["IN YOUR HOSSO","RUN THAT FUCKING HOSSO","AND ILL FIND YOU IN YOUR MICK"];TR=-.035*_u;SW=400
def _line(t):
    x=0;o=[]
    for ch in t: o.append((_c[ord(ch)],x));x+=_g[_c[ord(ch)]].width+TR+(.06*_u if ch==' ' else 0)
    b=[]
    for n,dx in o:
        p=BoundsPen(_g);_g[n].draw(p)
        if p.bounds: b.append((p.bounds[0]+dx,p.bounds[2]+dx))
    x0=min(q[0] for q in b);return [(n,dx-x0) for n,dx in o],max(q[1] for q in b)-x0
_L=[_line(t) for t in LINES];_k1=SW/_L[0][1];_k2=SW/_L[2][1];CAPH=_cap*_k1;CAP2=_cap*_k2
_base=[CAPH,CAPH+15+CAP2,CAPH+15+CAP2*2.28]
_p=SVGPathPen(_g,ntos=lambda v:f"{v:.3f}");_bp=BoundsPen(_g)
for (_o,_),_y,_q in zip(_L,_base,(_k1,_k2,_k2)):
    for n,dx in _o:
        for q in(_p,_bp): _g[n].draw(TransformPen(q,(_q,0,0,-_q,dx*_q,_y)))
SP=_p.getCommands();SX,SY=_bp.bounds[0],_bp.bounds[1];SW,SH=_bp.bounds[2]-SX,_bp.bounds[3]-SY
COL=("#FBFBFA","#1a1a1a","#8b8b8b");INK="#111111";DATE="31.12.2026";REV="REV 02"
PT=17;MH=49;MW=MH*BW/BH;FX,FY=0,11
def mono(cx,cy,ink): k=MH/10*U/BH;return f'<g transform="translate({cx-(BX+BW/2)*k:.2f} {cy-(BY+BH/2)*k:.2f}) scale({k:.6f})"><path d="{MP}" fill="{ink}" fill-rule="evenodd"/></g>'
def slogan(x,y,k,ink): return f'<g transform="translate({x-SX*k:.3f} {y-SY*k:.3f}) scale({k:.5f})"><path d="{SP}" fill="{ink}"/></g>'
def blank(back=False): return tee(*COL,back=back).replace("#0c0c0c","#dcdcda")
def front(): return blank()+slogan(CX-SW*U/20,Y0+PT*U,U/10,INK)
def back(): return blank(True)+mono(CX+FX*U,Y0+FY*U,INK)
