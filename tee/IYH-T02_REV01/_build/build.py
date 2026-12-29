import sys,re
from tee import *
N=6
t1=open(R+"tee/IYH-T01_REV01/_build/build.py").read()
def sec(a,b): return t1[t1.index(a):t1.index(b)]
k=U/10;ax,ay=CX-PW*k/2,Y0+PT*U
fr=wt()+art("leo",ax,ay,k);bk0=wt(True)
p1=f'''<h1>PHOTO BOX LOGO TEE</h1><p class="sub">IYH-T02 · {REV} · FIRST SAMPLE SIZE M</p><div class="cols"><div class="flats"><figure style="flex:1.5">{sv(fr)}<figcaption>FRONT</figcaption></figure><figure style="flex:1">{sv(bk0)}<figcaption>BACK, PLAIN</figcaption></figure></div>
<div class="side">{spec([("STYLE","IYH-T02"),("COLOUR","White"),("FABRIC","100% cotton jersey, 240–260 GSM"),("FRONT",f"Full-colour photo with AMUR leopard box logo, {PW} × {AHT:.0f} mm"),("BACK","Plain"),("SIZES","S · M · L · XL"),("SAMPLE","1 × M"),("DATE",DATE)])}
<h2>DIRECTION</h2><p>Classic photo tee. One photo, one box logo, nothing else.</p><p>Heavy, boxy fit with dropped shoulders. Same fit as the black polo.</p><p>One M sample for approval. No bulk until written approval.</p></div></div>'''
exec(sec("P=[(","p3=f"))
q=sec("p3=f","g=\"#ababab\"").replace("tee(*BKC)","wt()").replace("cotton single jersey, black,","cotton single jersey, white,").replace("Reactive dyed, enzyme washed, pre-shrunk. Black must not fade to grey","Clean white, enzyme washed, pre-shrunk. Not see-through").replace("Tonal black","White").replace("(see p. 6)","(see p. 5)")
exec(q)
g="#777"
yb=ay+AHT*k
pd=fr+ln(ax,yb+16,ax+PW*k,yb+16,g)+tx(CX,yb+30,"28 cm",g,"middle")+ds(CX+54,36,CX+132,36,g)+tx(CX+136,34,"HSP",g)+ln(CX+118,36,CX+118,ay,g)+ds(CX+PW*k/2,ay,CX+118,ay,g)+tx(CX+123,86,f"{PT} cm",g)+ln(ax-14,ay,ax-14,yb,g)+tx(ax-20,(ay+yb)/2,f"{AHT/10:.1f} cm",g,"end")
A1=f'<svg viewBox="0 0 {PW} {AHT:.2f}" style="width:100%">{art("leo",0,0,1)}</svg>'
p4=f'''<h2 class="t">FRONT PRINT · PHOTO AND BOX LOGO</h2><div class="cols"><div class="art" style="width:70mm">{A1}<p class="cap">MASTER ARTWORK · {PW} × {AHT:.0f} mm (W × H)</p></div>
<div class="diag2">{sv(pd)}<p class="cap c">PLACEMENT · CENTRE FRONT</p></div><div class="side" style="width:76mm">{spec([("ARTWORK","One print-ready file, supplied. Do not crop, recolour or add a border"),("SIZE",f"Photo {PW} × {PH:.0f} mm. Box {XW} × {XH} mm. Together {PW} × {AHT:.0f} mm, all sizes"),("BOX LOGO","Centred on the bottom edge of the photo, half on and half off. White INYOURHOUSE on AMUR leopard"),("POSITION",f"Centred on centre front. Top of print {PT} cm below high shoulder point, all sizes"),("COLOUR","Natural full colour. Skin tone and leopard must match the supplied proof. Not black and white"),("METHOD","Full-colour screen print or direct-to-garment. No plastic film feel, no visible edge"),("APPROVAL","Full-size strike-off on body fabric before sewing")])}</div></div>'''
exec(sec("care=","p7=f").replace("IYH-T01","IYH-T02").replace("WASH WITH LIKE COLOURS","WASH WITH WHITES"))
p5=p6
ch=["Fabric, GSM and white shade, not see-through","Neck rib: width, recovery, lies flat","Photo print: skin tone, detail in the black shirt, clean edges","Box logo: straight, centred, white letters sharp","No other brand or lettering visible in the photo","Print size and placement","Neck tag and care label",f"Measurement report for all {len(P)} points, size M","Front, back and detail photos, tape visible","Print fading, cracking or peeling after wash"]
cl="".join(f'<tr><td><span class="box"></span></td><td>{c}</td><td></td></tr>' for c in ch)
exec(sec("p7=f","S=[(").replace("both print strike-offs","print strike-off"))
SS=[("OVERVIEW",p1),("MEASUREMENTS",p2),("MATERIALS & CONSTRUCTION",p3),("FRONT PRINT",p4),("LABELS",p5),("APPROVAL",p7)]
H=f'<svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg>'
open(sys.argv[1],"w").write(f'<!doctype html><html><head><meta charset=utf-8><title>IYH-T02 REV 01 | Photo box logo tee</title><style>{css}</style></head><body>{H}'+"".join(page(i+1,s,b) for i,(s,b) in enumerate(SS))+"</body></html>")
b=lambda t,x,y:f'<div class="b" style="left:{x}mm;top:{y}mm">{t}</div>'
open(sys.argv[2],"w").write(f'''<!doctype html><meta charset=utf-8><title>IYH-T02 REV 01 | Actual-size artwork</title><style>{css}@page{{size:297mm 420mm}}body{{width:297mm;height:419mm;position:relative;overflow:hidden}}body>*{{position:absolute}}.b{{font:10pt NHD}}</style>{H}
{b("IN YOUR HOUSE",8.5,11)}<div class="b" style="right:8.5mm;top:11mm">IYH-T02 / REV 01 / PHOTO BOX LOGO TEE</div><div style="left:8.5mm;right:8.5mm;top:18mm;border-top:.6pt solid #000"></div><div style="left:8.5mm;top:23mm;font:16pt NHD">TEE ARTWORK AT ACTUAL SIZE</div><div style="left:8.5mm;top:32mm">Print on A3 at 100% with page scaling off. Check the 100 mm line below first.</div>
<svg style="left:8.5mm;top:44mm;width:{PW}mm;height:{AHT:.2f}mm" viewBox="0 0 {PW} {AHT:.3f}">{art("leo",0,0,1)}</svg>
<div style="left:8.5mm;top:358mm"><span style="font:10pt NHD">SIZE AND PLACEMENT</span><br>Photo {PW} × {PH:.0f} mm. Box logo {XW} × {XH} mm. Total height {AHT:.0f} mm.<br>Centred on the front, top edge {PT*10:.0f} mm below the high shoulder point.</div>
<div style="left:8.5mm;top:392mm;width:100mm;height:4mm;border:solid #000;border-width:0 .8pt"><div style="border-top:.8pt solid #000;margin-top:2mm"></div></div>{b("100 MM SCALE CHECK",112.5,391.5)}''')
open(sys.argv[3],"w").write(f'<!doctype html><meta charset=utf-8><style>*{{margin:0}}html,body{{background:transparent}}svg{{display:block}}</style><svg width="{PW}mm" height="{AHT:.3f}mm" viewBox="0 0 {PW} {AHT:.3f}"><defs>{DEFS}</defs>{art("leo",0,0,1)}</svg>')
open(sys.argv[4],"w").write(f'<!doctype html><meta charset=utf-8><style>*{{margin:0}}body{{width:1080px;height:1080px;background:#fff;display:flex;align-items:center;justify-content:center}}</style><svg width="1000" viewBox="{FV}"><defs>{DEFS}</defs>{fr}</svg>')
open(A+"art_box_logo.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{XW}mm" height="{XH}mm" viewBox="0 0 {XW} {XH}"><defs>{DEFS}</defs>{box("leo",0,0,1)}</svg>')
