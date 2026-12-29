# shared drawing code: reuse the T01 tee flat, CSS and helpers
import re
R="/home/user/InYourHouse/"
s=open(R+"tee/IYH-T01_REV01/_build/build.py").read()
exec(s[:s.index("BKC=(")].replace("IYH-T01_REV01/artwork","IYH-T02_REV01/artwork"))
exec(s[s.index("FV="):s.index("p1=f")].replace("IYH-T01","IYH-T02"))
N=6
W=("#FBFAF7","#4a4a4a","#9a9a9a")
PHOTO="file://"+R+"ad-assets/final_polaroids/amur_studio_tip.jpg"
CROP=2036                      # px kept from the top of the 2061 x 2576 file; the box hides the print on his shirt
PW=280;PH=PW*CROP/2061         # photo print, mm
XW,XH=228,58;PT=14.5           # box logo mm; top of print cm below HSP
TWm,FS,TXT=200,0,"INYOURHOUSE"
from PIL import ImageFont
_f=ImageFont.truetype("/home/user/InYourHouse/tee/IYH-T02_REV01/_build/nhd_med.otf",1000);_q=_f.getbbox(TXT)
FS=TWm/(_q[2]-_q[0])*1000
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
def outline():
    """box text as outlines, 0,0 = top left of ink, mm"""
    t=TTFont("/home/user/InYourHouse/tee/IYH-T02_REV01/_build/nhd_med.otf");g=t.getGlyphSet();cm=t.getBestCmap();k=TWm/(_q[2]-_q[0])*1000/t["head"].unitsPerEm
    p=SVGPathPen(g,ntos=lambda v:f"{v:.3f}");cap=t["OS/2"].sCapHeight
    for n,c in enumerate(TXT): x=_f.getlength(TXT[:n+1])-_f.getlength(c);g[cm[ord(c)]].draw(TransformPen(p,(k,0,0,-k,(x-_q[0])*TWm/(_q[2]-_q[0]),cap*k)))
    return p.getCommands(),cap*k
TP,TH=outline()
_b=[0]
def box(kind,x,y,k):
    _b[0]+=1;c=f"bx{_b[0]}";o=f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.4f})">'
    if kind=="leo":
        t=10;o+=f'<clipPath id="{c}"><rect width="{XW}" height="{XH}"/></clipPath><g clip-path="url(#{c})"><rect width="{XW}" height="{XH}" fill="{G}"/>'
        for i in range(int(XW/(TS*t))+1):
            for j in range(int(XH/(TS*t))+1): o+=f'<use href="#tile" transform="translate({i*TS*t} {j*TS*t}) scale({t})"/>'
        o+="</g>"
    else: o+=f'<rect width="{XW}" height="{XH}" fill="#151515"/>'
    return o+f'<path transform="translate({(XW-TWm)/2} {(XH-TH)/2:.3f})" d="{TP}" fill="#fff"/></g>'
def photo(x,y,k): return f'<svg x="{x:.2f}" y="{y:.2f}" width="{PW*k:.2f}" height="{PH*k:.2f}" viewBox="0 0 2061 {CROP}" overflow="hidden"><image href="{PHOTO}" width="2061" height="2576"/></svg>'
def art(kind,x,y,k): return photo(x,y,k)+box(kind,x+(PW-XW)/2*k,y+(PH-XH/2)*k,k)
AHT=PH+XH/2
def wt(back=False): return tee(*W,back=back).replace("#0c0c0c","#E9E7E1")
