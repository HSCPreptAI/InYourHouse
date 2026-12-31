import sys
from art import *
t1=open(R+"tee/IYH-T01_REV01/_build/build.py").read()
def sec(a,b): return t1[t1.index(a):t1.index(b)]
fr,bk_=front(),back();css+='.br{background:#111!important;color:#fff}.br svg{display:block;margin:0 auto}'
p1=f'''<h1>HOSSO TEE</h1><p class="sub">IYH-T06 · {REV} · FIRST SAMPLE SIZE M</p><div class="cols"><div class="flats"><figure>{sv(fr)}<figcaption>FRONT</figcaption></figure><figure>{sv(bk_)}<figcaption>BACK</figcaption></figure></div>
<div class="side">{spec([("STYLE","IYH-T06"),("COLOUR","White, black print"),("FABRIC","100% cotton jersey, 240–260 GSM"),("FRONT",f"IN YOUR HOSSO, one line, {SW:.0f} mm wide"),("BACK","IYH monogram, 49 mm high, centred below collar"),("SIZES","S · M · L · XL"),("SAMPLE","1 × M"),("DATE",DATE)])}
<h2>DIRECTION</h2><p>One big line across the chest. Small monogram on the back. Nothing else.</p><p>Heavy, boxy fit with dropped shoulders. Same fit as the black polo.</p><p>One M sample for approval. No bulk until written approval.</p></div></div>'''
exec(sec("P=[(","p3=f"))
exec(sec("p3=f","g=\"#ababab\"").replace("tee(*BKC)","blank()").replace("cotton single jersey, black,","cotton single jersey, white,").replace("Black must not fade to grey","Clean white, not cream. Not see-through").replace("Reactive dyed","Bleached white").replace("Tonal black","Tonal white").replace("(see p. 6)","(see p. 5)"))
g="#777";o="#777"
yt=Y0+PT*U;yb=yt+SH*U/10;xl=CX-SW*U/20;ym=Y0+FY*U
fd=fr+ds(CX+54,36,CX+146,36,o)+tx(CX+150,34,"HSP",o)+ln(CX+132,49,CX+132,yt,g)+tx(CX+137,100,f"{PT} cm",g)+ln(xl,yb+18,xl+SW*U/10,yb+18,g)+tx(CX,yb+34,f"{SW/10:.0f} cm",g,"middle")+ds(CX,yb+42,CX,yb+120,g)+tx(CX,yb+134,"CF",g,"middle")
bd=bk_+ds(CX+54,36,CX+146,36,o)+tx(CX+150,34,"HSP",o)+ln(CX+118,49,CX+118,ym,g)+ds(CX+MW*U/20+3,ym,CX+118,ym,g)+tx(CX+123,ym+4,f"{FY} cm",g)
p4=f'''<h2 class="t">PRINT · FRONT AND BACK</h2><div class="cols"><div style="flex:1;display:flex;gap:4mm"><div style="flex:1">{sv(fd)}<p class="cap c">FRONT · CENTRE CHEST</p></div><div style="flex:1">{sv(bd)}<p class="cap c">BACK · BELOW COLLAR</p></div></div>
<div class="side" style="width:80mm">{spec([("ARTWORK","Text and IYH monogram, vector files supplied. Text is outlined, do not retype it"),("WORDING","IN YOUR HOSSO"),("INK","One colour, matte black, front and back"),("FRONT SIZE",f"{SW:.0f} mm wide × {SH:.0f} mm high, one line, all sizes"),("FRONT POSITION",f"Centred on centre front, level. Top of print {PT} cm below high shoulder point, all sizes"),("BACK SIZE",f"{MH} mm high × {MW:.1f} mm wide, all sizes"),("BACK POSITION",f"Centred on centre back. Middle of monogram {FY} cm below high shoulder point, all sizes"),("METHOD","Water-based screen print. Must feel soft and breathable. No thick plastic layer"),("APPROVAL","Full-size strike-off on body fabric before sewing")])}</div></div>'''
exec(sec("care=","p7=f").replace("IYH-T01","IYH-T06"));p5=p6
ch=["Fabric, GSM and white shade, not see-through","Neck rib: width, recovery, lies flat, same white as body","Front text: wording exact, size, centred, level, edges sharp","Front print soft and breathable, not stiff","Back monogram: size, centred, level, openings clear","Black ink is solid, not grey, and matches front to back","Neck tag and care label",f"Measurement report for all {len(P)} points, size M","Front, back and detail photos, tape visible","Shrinkage, colour change and print cracking after wash"]
cl="".join(f'<tr><td><span class="box"></span></td><td>{c}</td><td></td></tr>' for c in ch)
exec(sec("p7=f","S=[("))
SS=[("OVERVIEW",p1),("MEASUREMENTS",p2),("MATERIALS & CONSTRUCTION",p3),("PRINT",p4),("LABELS",p5),("APPROVAL",p7)]
open(sys.argv[1],"w").write(f'<!doctype html><html><head><meta charset=utf-8><title>IYH-T06 REV 01 | Hosso tee</title><style>{css}</style></head><body>'+"".join(page(i+1,s,b) for i,(s,b) in enumerate(SS))+"</body></html>")
b=lambda t,x,y:f'<div class="b" style="left:{x}mm;top:{y}mm">{t}</div>'
open(sys.argv[2],"w").write(f'''<!doctype html><meta charset=utf-8><title>IYH-T06 REV 01 | Actual-size artwork</title><style>{css}@page{{size:420mm 297mm}}body{{width:420mm;height:296mm;position:relative;overflow:hidden}}body>*{{position:absolute}}.b{{font:10pt NHD}}</style>
{b("IN YOUR HOUSE",15,11)}<div class="b" style="right:15mm;top:11mm">IYH-T06 / REV 01 / HOSSO TEE</div><div style="left:15mm;right:15mm;top:18mm;border-top:.6pt solid #000"></div><div style="left:15mm;top:23mm;font:16pt NHD">TEE ARTWORK AT ACTUAL SIZE</div><div style="left:15mm;top:32mm">Print on A3 at 100% with page scaling off. Check the 100 mm line below first. Artwork is shown in black. It prints in black on white fabric.</div>
{b("01 CENTRE FRONT",10,42)}<div style="left:10mm;top:48mm">{SW:.0f} mm wide<br>{SH:.0f} mm high</div><svg style="left:10mm;top:62mm;width:{SW:.3f}mm;height:{SH:.3f}mm" viewBox="{SX} {SY} {SW} {SH}"><path d="{SP}" fill="#111"/></svg>
{b("02 CENTRE BACK",10,135)}<div style="left:10mm;top:141mm">{MW:.1f} mm wide<br>{MH} mm high</div><svg style="left:70mm;top:135mm;width:{MW:.3f}mm;height:{MH}mm" viewBox="{BX} {BY} {BW} {BH}"><path d="{MP}" fill="#111" fill-rule="evenodd"/></svg>
<div style="left:160mm;top:135mm"><span style="font:10pt NHD">SIZE M PLACEMENT</span><br>Front text: centred on centre front, top edge {PT*10} mm below the high shoulder point.<br>Back monogram: centred on centre back, middle {FY*10} mm below the high shoulder point.</div>
<div style="left:15mm;top:215mm;width:100mm;height:4mm;border:solid #000;border-width:0 .8pt"><div style="border-top:.8pt solid #000;margin-top:2mm"></div></div>{b("100 MM SCALE CHECK",119,214.5)}''')
open(sys.argv[3],"w").write(f'<!doctype html><meta charset=utf-8><style>*{{margin:0}}body{{width:1600px;height:800px;background:#fff;display:flex;align-items:center;justify-content:center;gap:10px}}</style><svg width="780" viewBox="{FV}">{fr}</svg><svg width="780" viewBox="{FV}">{bk_}</svg>')
w=lambda n,v,W_,H_,p,r:open(A+n,"w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_:.2f}mm" height="{H_:.2f}mm" viewBox="{v}"><path d="{p}" fill="{INK}"{r}/></svg>')
w("art_front_text.svg",f"{SX:.3f} {SY:.3f} {SW:.3f} {SH:.3f}",SW,SH,SP,"");w("art_monogram.svg",f"{BX} {BY} {BW} {BH}",MW,MH,MP,' fill-rule="evenodd"')
