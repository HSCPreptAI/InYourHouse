import sys
from art import *
t1=open(R+"tee/IYH-T01_REV01/_build/build.py").read()
def sec(a,b): return t1[t1.index(a):t1.index(b)]
FH=WH*FW/WW;fr,bk_=front(),back();css+='.br{background:#3B2A20!important;color:#EFE8DA}.br svg{display:block;margin:0 auto}'
p1=f'''<h1>MONOGRAM TEE</h1><p class="sub">IYH-T03 · {REV} · FIRST SAMPLE SIZE M</p><div class="cols"><div class="flats"><figure>{sv(fr)}<figcaption>FRONT</figcaption></figure><figure>{sv(bk_)}<figcaption>BACK</figcaption></figure></div>
<div class="side">{spec([("STYLE","IYH-T03"),("COLOUR","Chocolate brown, cream print"),("FABRIC","100% cotton jersey, 240–260 GSM"),("FRONT",f"Wordmark, {FW} mm wide, left chest"),("BACK",f"IYH monogram, {MHB} mm high"),("SIZES","S · M · L · XL"),("SAMPLE","1 × M"),("DATE",DATE)])}
<h2>DIRECTION</h2><p>One oversized monogram on the back. Small wordmark on the front. Nothing else.</p><p>Heavy, boxy fit with dropped shoulders. Same fit as the black polo.</p><p>One M sample for approval. No bulk until written approval.</p></div></div>'''
exec(sec("P=[(","p3=f"))
exec(sec("p3=f","g=\"#ababab\"").replace("tee(*BKC)","blank()").replace("cotton single jersey, black,","cotton single jersey, chocolate brown,").replace("Black must not fade to grey","Soft, slightly washed look, even colour").replace("Tonal black","Tonal brown").replace("(see p. 6)","(see p. 5)"))
g="#c9b9aa";o="#777"
fx,fy=CX+FX*U,Y0+FY*U
fd=fr+ds(CX,110,CX,300,g)+tx(CX,314,"CF",g,"middle")+ds(CX+54,36,CX+136,36,o)+tx(CX+140,34,"HSP",o)+ln(CX+112,48,CX+112,fy,g)+ds(fx+FW*U/20,fy,CX+112,fy,g)+tx(CX+117,112,f"{FY} cm",g)+ln(CX,190,fx,190,g)+tx((CX+fx)/2,204,f"{FX} cm",g,"middle")
yt=Y0+PT*U;yb=yt+MHB*U/10;xl=CX-MWB*U/20
bd=bk_+ds(CX+54,36,CX+136,36,o)+tx(CX+140,34,"HSP",o)+ln(CX+118,49,CX+118,yt,g)+ds(CX+MWB*U/20,yt,CX+118,yt,g)+tx(CX+123,86,f"{PT} cm",g)+ln(xl-16,yt,xl-16,yb,g)+tx(xl-22,(yt+yb)/2,f"{MHB//10} cm",g,"end")+ln(xl,yb+16,xl+MWB*U/10,yb+16,g)+tx(CX,yb+31,f"{MWB/10:.1f} cm",g,"middle")
p4=f'''<h2 class="t">PRINT · FRONT AND BACK</h2><div class="cols"><div style="flex:1;display:flex;gap:4mm"><div style="flex:1">{sv(fd)}<p class="cap c">FRONT · LEFT CHEST</p></div><div style="flex:1">{sv(bd)}<p class="cap c">BACK · CENTRE</p></div></div>
<div class="side" style="width:80mm">{spec([("ARTWORK","IYH monogram and IN YOUR HOUSE / SYDNEY AUS wordmark. Vector files supplied. Keep all openings"),("INK","One colour, matte cream EFE8DA, front and back"),("BACK SIZE",f"{MHB} mm high × {MWB:.0f} mm wide, all sizes"),("BACK POSITION",f"Centred. Top of print {PT} cm below high shoulder point, all sizes"),("FRONT SIZE",f"{FW} mm wide × {FH:.0f} mm high, all sizes"),("FRONT POSITION","Left chest as worn. Centre from CF: S 10 · M 10.5 · L 11 · XL 11.5 cm. Below HSP: S 19.5 · M 20 · L 20.5 · XL 21 cm"),("METHOD","Water-based discharge screen print. Must feel soft and breathable. No thick plastic layer"),("APPROVAL","Full-size strike-off on body fabric before sewing")])}</div></div>'''
exec(sec("care=","p7=f").replace("IYH-T01","IYH-T03"));p5=p6
ch=["Fabric, GSM and brown shade","Neck rib: width, recovery, lies flat, same brown as body","Back monogram: size, centred, level, openings clear","Back print soft and breathable, not stiff","Front wordmark: size, level, letters sharp","Cream matches front to back","Neck tag and care label",f"Measurement report for all {len(P)} points, size M","Front, back and detail photos, tape visible","Shrinkage, brown fade and print cracking after wash"]
cl="".join(f'<tr><td><span class="box"></span></td><td>{c}</td><td></td></tr>' for c in ch)
exec(sec("p7=f","S=[("))
SS=[("OVERVIEW",p1),("MEASUREMENTS",p2),("MATERIALS & CONSTRUCTION",p3),("PRINT",p4),("LABELS",p5),("APPROVAL",p7)]
open(sys.argv[1],"w").write(f'<!doctype html><html><head><meta charset=utf-8><title>IYH-T03 REV 01 | Monogram tee</title><style>{css}</style></head><body>'+"".join(page(i+1,s,b) for i,(s,b) in enumerate(SS))+"</body></html>")
b=lambda t,x,y:f'<div class="b" style="left:{x}mm;top:{y}mm">{t}</div>'
open(sys.argv[2],"w").write(f'''<!doctype html><meta charset=utf-8><title>IYH-T03 REV 01 | Actual-size artwork</title><style>{css}@page{{size:420mm 594mm}}body{{width:420mm;height:593mm;position:relative;overflow:hidden}}body>*{{position:absolute}}.b{{font:10pt NHD}}</style>
{b("IN YOUR HOUSE",15,11)}<div class="b" style="right:15mm;top:11mm">IYH-T03 / REV 01 / MONOGRAM TEE</div><div style="left:15mm;right:15mm;top:18mm;border-top:.6pt solid #000"></div><div style="left:15mm;top:23mm;font:16pt NHD">TEE ARTWORK AT ACTUAL SIZE</div><div style="left:15mm;top:32mm">Print on A2 at 100% with page scaling off. Check the 100 mm line below first. Artwork is shown in black. It prints in cream.</div>
{b("01 CENTRE BACK",15,48)}<div style="left:15mm;top:54mm">{MWB:.0f} mm wide<br>{MHB} mm high</div><svg style="left:66mm;top:48mm;width:{MWB:.3f}mm;height:{MHB}mm" viewBox="{BX} {BY} {BW} {BH}"><path d="{MP}" fill="#111" fill-rule="evenodd"/></svg>
{b("02 LEFT CHEST",15,430)}<div style="left:15mm;top:436mm">{FW} mm wide<br>{FH:.0f} mm high</div><svg style="left:66mm;top:430mm;width:{FW}mm;height:{FH:.3f}mm" viewBox="0 0 {WW} {WH:.3f}"><path d="{WP}" fill="#111"/></svg>
<div style="left:15mm;top:475mm"><span style="font:10pt NHD">SIZE M PLACEMENT</span><br>Centre the wordmark {FX*10:.0f} mm from centre front and {FY*10} mm below the high shoulder point.<br>Centre the monogram on the back, top edge {PT*10:.0f} mm below the high shoulder point.</div>
<div style="left:15mm;top:560mm;width:100mm;height:4mm;border:solid #000;border-width:0 .8pt"><div style="border-top:.8pt solid #000;margin-top:2mm"></div></div>{b("100 MM SCALE CHECK",119,559.5)}''')
open(sys.argv[3],"w").write(f'<!doctype html><meta charset=utf-8><style>*{{margin:0}}body{{width:1600px;height:800px;background:#fff;display:flex;align-items:center;justify-content:center;gap:10px}}</style><svg width="780" viewBox="{FV}">{bk_}</svg><svg width="780" viewBox="{FV}">{fr}</svg>')
w=lambda n,v,W_,H_,p,r:open(A+n,"w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_:.2f}mm" height="{H_:.2f}mm" viewBox="{v}"><path d="{p}" fill="{CREAM}"{r}/></svg>')
w("art_back_monogram.svg",f"{BX} {BY} {BW} {BH}",MWB,MHB,MP,' fill-rule="evenodd"');w("art_front_wordmark.svg",f"0 0 {WW} {WH:.3f}",FW,FH,WP,"")
