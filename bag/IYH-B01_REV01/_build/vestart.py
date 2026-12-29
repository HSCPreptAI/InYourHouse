# vector artwork + flats. Units: 7.5 drawing units = 1 cm
import re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
R="/home/user/InYourHouse/";A=R+"vest/IYH-V01_REV01/artwork/"
s=open(R+"polo/IYH-P01_REV12/artwork/art_monogram_cutline.svg").read()
MP=re.findall(r' d="([^"]+)"',s)[0]
from fontTools.svgLib.path import parse_path
_b=BoundsPen(None);parse_path(MP,_b);BX,BY,BX1,BY1=_b.bounds;BW,BH=BX1-BX,BY1-BY;VB=f"{BX:.2f} {BY:.2f} {BW:.2f} {BH:.2f}"
ft=TTFont(R+"assets/NeueHaasDisplay-Mediu.woff2");gs=ft.getGlyphSet();cm=ft.getBestCmap();upm=ft["head"].unitsPerEm
from fontTools.ttLib.tables import otTables
def kern(a,b): return 0
def lines(ls,width_mm,lead):
    """outline text, left aligned, longest line = width_mm. returns path, w, h (mm)"""
    meas=[]
    for l in ls:
        x=0;bp=None;mn=1e9;mx=-1e9
        for c in l:
            g=cm[ord(c)];b=BoundsPen(gs);gs[g].draw(b)
            if b.bounds: mn=min(mn,x+b.bounds[0]);mx=max(mx,x+b.bounds[2])
            x+=gs[g].width-0.012*upm
        meas.append((mn,mx))
    k=width_mm/max(b-a for a,b in meas)
    b=BoundsPen(gs);gs["H"].draw(b);cap=b.bounds[3]*k
    p=SVGPathPen(gs,ntos=lambda v:f"{v:.3f}".rstrip("0").rstrip("."));
    for i,l in enumerate(ls):
        x=-meas[i][0]
        for c in l:
            g=cm[ord(c)];gs[g].draw(TransformPen(p,(k,0,0,-k,x*k,cap+i*lead*cap)));x+=gs[g].width-0.012*upm
    return p.getCommands(),width_mm,cap*(1+lead*(len(ls)-1)),cap
SL=["THIS VEST","PROTECTS","AGAINST","HYPERGAMY"]
SP,SW,SH,CAP=lines(SL,300,1.24)
MH=70;MW=MH*BW/BH
open(A+"art_back_slogan.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{SW}mm" height="{SH:.1f}mm" viewBox="0 -1 {SW} {SH+2:.1f}"><path d="{SP}" fill="#000"/></svg>')
open(A+"art_monogram.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{MW:.1f}mm" height="{MH}mm" viewBox="{VB}"><path d="{MP}" fill="#000" fill-rule="evenodd"/></svg>')
U=7.5;CX=332;Y0=40
def flat(fill,line,soft,ink,back=False,art=True):
    P=lambda x,y:f"{CX+x*U:.1f},{Y0+y*U:.1f}"
    def outline(i=0):
        nd=5 if back else 11
        r=f"M{P(0,nd+i)} C{P(5.5+i*.7,nd+i)} {P(9.2+i,nd*.55+i)} {P(9.5+i,0+ (i if i else 0))} L{P(18.5-i,2.2+i*.9)} C{P(18-i,9)} {P(17-i,12)} {P(17-i,16)} C{P(17-i,22)} {P(19.5-i,26+i*.6)} {P(25-i,27+i)} L{P(25-i,52.5)} Q{P(25-i,56-i)} {P(21.5-i,56-i)} L{P(0,56-i)}"
        return r
    def mir(x): return f'<g transform="matrix(-1 0 0 1 {2*CX} 0)">{x}</g>'
    half=f'<path d="{outline()} L{P(-.4,56)} L{P(-.4,5 if back else 11)} Z" fill="{fill}" stroke="none"/>'
    edge=f'<path d="{outline()}" fill="none" stroke="{line}" stroke-width="1.6" stroke-linejoin="round"/>'
    bind=f'<path d="{outline(1)}" fill="none" stroke="{line}" stroke-width=".9"/>'
    def rect(x,y,w,h,r=.6,d=""): return f'<rect x="{CX+x*U:.1f}" y="{Y0+y*U:.1f}" width="{w*U:.1f}" height="{h*U:.1f}" rx="{r*U:.1f}" fill="{fill}" stroke="{line}" stroke-width="1.2" {d}/>'
    st=lambda x,y,w,h:f'<rect x="{CX+x*U:.1f}" y="{Y0+y*U:.1f}" width="{w*U:.1f}" height="{h*U:.1f}" fill="none" stroke="{soft}" stroke-width=".8" stroke-dasharray="3 2"/>'
    o=""
    # side straps: 2 per side, 5 cm wide
    for y in(31,44):
        if back: o+=rect(24,y,3,5,.2)
    x=half+edge+bind
    sh=""
    if not back:
        # shoulder strap end folds over to the front, 9 cm wide
        sh=f'<path d="M{P(9.5,0)} L{P(18.5,2.2)} L{P(17.9,12.2)} Q{P(17.8,13)} {P(17,13)} L{P(9.7,13)} Q{P(8.9,13)} {P(8.9,12.2)} Z" fill="{fill}" stroke="{line}" stroke-width="1.2" stroke-linejoin="round"/>'
        sh+=f'<path d="M{P(9.9,1.1)} L{P(17.7,3)} L{P(17.2,12.3)} L{P(9.5,12.3)} Z" fill="none" stroke="{soft}" stroke-width=".8" stroke-dasharray="3 2"/>'
        for y in(31,44): sh+=rect(12,y,14.5,5)+st(12.6,y+.6,7,3.8)
    x=edge+bind;g=x+sh
    out=o+mir(o)+half+mir(half)+g+mir(g)
    if art:
        if back: out+=f'<g transform="translate({CX-SW/10*U/2:.2f} {Y0+17*U:.2f}) scale({U/10})"><path d="{SP}" fill="{ink}"/></g>'
        else:
            k=MH/10*U/BH;out+=f'<g transform="translate({CX+9.5*U-(BX+BW/2)*k:.2f} {Y0+21*U-(BY+BH/2)*k:.2f}) scale({k:.6f})"><path d="{MP}" fill="{ink}" fill-rule="evenodd"/></g>'
    return out
def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="92 20 480 456">{b}</svg>'
BK=dict(fill="#151515",line="#6a6a6a",soft="#4d4d4d",ink="#fff")
WT=dict(fill="#F4F4F4",line="#000",soft="#8b8b8b",ink="#000")
if __name__=="__main__":
    open(A+"flat_front.svg","w").write(svg(flat(**BK)));open(A+"flat_back.svg","w").write(svg(flat(**BK,back=True)))
    print("slogan",SW,round(SH,1),"cap",round(CAP,1),"mono",MH,round(MW,1))
