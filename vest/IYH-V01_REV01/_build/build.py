import re,sys
from art import *
old=open(R+"polo/IYH-P01_REV15/_build/build15.py").read()
F="file:///home/user/InYourHouse/assets/";AU="file://"+A
REV,DATE,N="REV 01","29.12.2026",7
ns={"F":F};exec(old[old.index("css = f'''"):old.index("html = f\"")],ns);css=ns["css"]
def page(n,s,b): return f'<section class="pg"><header><img class="logo" src="{AU}art_neck_tag_wordmark_black.png"><span>TECH PACK · IYH-V01 · {s}</span></header><main>{b}</main><footer><span>IN YOUR HOUSE · SYDNEY · {REV} · {DATE}</span><span>{n} / {N}</span></footer></section>'
def spec(r,c=""): return f'<table class="spec {c}">'+"".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k,v in r)+"</table>"
MK='<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9" fill="none" stroke="context-stroke" stroke-width="1.3"/></marker></defs>'
X=lambda x:CX+x*U
Y=lambda y:Y0+y*U
def ln(x1,y1,x2,y2,c="#000"): return f'<line x1="{X(x1):.1f}" y1="{Y(y1):.1f}" x2="{X(x2):.1f}" y2="{Y(y2):.1f}" stroke="{c}" stroke-width="1" marker-start="url(#a)" marker-end="url(#a)"/>'
def ds(x1,y1,x2,y2,c="#000"): return f'<line x1="{X(x1):.1f}" y1="{Y(y1):.1f}" x2="{X(x2):.1f}" y2="{Y(y2):.1f}" stroke="{c}" stroke-width=".7" stroke-dasharray="3 2"/>'
def dot(x,y,n): return f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="9" fill="#000"/><text x="{X(x):.1f}" y="{Y(y)+3.6:.1f}" text-anchor="middle" font-size="10" fill="#fff" font-family="NHD">{n}</text>'
def tx(x,y,t,c="#000",a="start"): return f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-size="11" font-family="NHD" fill="{c}" text-anchor="{a}">{t}</text>'
def sv(b,vb="92 20 480 456",st=""): return f'<svg viewBox="{vb}" class="fl" style="{st}">{MK}{b}</svg>'
fr,bk=flat(**BK),flat(**BK,back=True)
p1=f'''<h1>BLACK VEST</h1><p class="sub">IYH-V01 · {REV} · FIRST SAMPLE SIZE S–M</p>
<div class="cols"><div class="flats" style="padding-top:8mm"><figure>{sv(fr)}<figcaption>FRONT</figcaption></figure><figure>{sv(bk)}<figcaption>BACK</figcaption></figure></div>
<div class="side">{spec([("STYLE","IYH-V01"),("COLOUR","Black"),("SHELL","Matte black 1000D nylon"),("INSIDE","Black air mesh over 8 mm soft foam"),
("FRONT","White IYH monogram, 70 mm high, left chest"),("BACK",f"White slogan print, 300 mm wide"),("SIZES","S–M · L–XL, adjustable"),("SAMPLE","1 × S–M"),("DATE",DATE)])}
<h2>DIRECTION</h2><p>Bulletproof vest look, made as a fashion garment. Boxy, waist length, structured panels that hold their shape. Pull on over a tee, close with side straps.</p>
<p><b style="font-family:NHD;font-weight:normal">Not body armour.</b> No aramid, ballistic plates, inserts or plate pockets.</p>
<p>One S–M sample for approval. No bulk until written approval.</p></div></div>'''
P=[("1","Front length","56","60","±1","High shoulder point to hem, parallel to centre front"),
("2","Panel width, flat","50","54","±1","Edge to edge, 3 cm below underarm. Same front and back"),
("3","Side height","29","31","±0.5","Underarm point to hem"),
("4","Upper chest width","34","36","±0.5","Narrowest point between armholes, 16 cm below shoulder point"),
("5","Shoulder strap width","9","9","±0.3","Across finished strap"),
("6","Neck width","19","20","±0.5","Between inner strap edges at shoulder point"),
("7","Front neck drop","11","11.5","±0.5",""),("8","Back neck drop","5","5","±0.5",""),
("9","Armhole depth","27","29","±0.5",""),("10","Side strap width","5","5","±0.2",""),
("11","Side strap length, from back edge","22","22","±0.5",""),("12","Side gap, closed, per side","4–14","4–14","—",""),
("13","Closed chest, all round","108–128","116–136","±2",""),("14","Shoulder overlap at front","13","13","±0.5",""),
("15","Panel thickness","1","1","±0.2",""),("16","Edge binding, visible","1","1","±0.1","")]
rows="".join(f'<tr><td><b class="n">{n}</b></td><td>{d}</td><td class="m">{s}</td><td>{l}</td><td>{t}</td></tr>' for n,d,s,l,t,_ in P)
how="".join(f'<tr><th>{x[0]}</th><td>{x[5]}</td></tr>' for x in P[:6])
dg=flat(**WT,art=False)+ln(0,0,0,56)+ds(-9.5,0,9.5,0)+dot(0,22,1)+ln(-25,29.5,25,29.5)+dot(7,29.5,2)+ds(25,27,31,27)+ds(23,56,31,56)+ln(29.5,27,29.5,56)+dot(29.5,40,3)+ln(-17,16,17,16)+dot(-9,16,4)+ln(9.2,9.5,18.1,9.5)+dot(13.6,9.5,5)+ln(-9.5,-1.6,9.5,-1.6)+dot(0,-1.6,6)
p2=f'''<h2 class="t">MEASUREMENTS · CM</h2><div class="cols"><div class="diag">{sv(dg,"92 14 480 456","height:92mm")}<table class="spec how">{how}</table>
<p class="note">Measure flat and unstretched. S–M is the sample size. Drawn at S–M proportions.</p></div>
<div class="side wide"><table class="pom"><tr><th>POM</th><th>DESCRIPTION</th><th class="m">S–M</th><th>L–XL</th><th>TOL</th></tr>{rows}</table></div></div>'''
p3=f'''<h2 class="t">MATERIALS &amp; CONSTRUCTION</h2><div class="cols"><div class="side wide2">{spec([
("Shell","1000D nylon plain weave, matte black, PU-coated back"),
("Filling","8 mm soft EVA or PE foam, one layer, cut to the panel. Bends with the body, holds a flat front"),
("Lining","Black 3D air mesh, front and back panels"),
("Panels","Shell, foam and mesh basted together, then bound. Foam stops at the binding so the edge stays thin"),
("Edge","Black 25 mm nylon binding, folded, 1 cm visible, lockstitched"),
("Shoulders","Straps extend from the back panel and close on the front with hook and loop. Overlap 13 cm, adjusts ±3 cm"),
("Sides","Two 5 cm black elastic straps per side, box-stitched to the back panel. Shell-covered ends, 8 cm hook"),
("Loop","Black loop field on the front, under the straps: 18 cm wide × 22 cm high per side. Edge-stitched"),
("Thread","Black bonded nylon. Bar tack every strap end"),
("Hardware","None. No buckles, webbing rows, pouches or patches"),
("Not allowed","Aramid or UHMWPE fabric, ballistic plates, rigid inserts, openings or pockets for plates")],"mat")}</div>
<div class="details"><figure>{sv(fr,"380 28 118 112","height:66mm")}<figcaption>SHOULDER STRAP · 9 CM, HOOK AND LOOP</figcaption></figure>
<div class="two"><figure>{sv(fr,"400 256 142 122")}<figcaption>SIDE STRAPS · 2 × 5 CM</figcaption></figure><figure>{sv(fr,"128 384 142 90")}<figcaption>HEM · BOUND EDGE, 1 CM</figcaption></figure></div></div></div>'''
g="#ababab"
md=fr+ds(0,11,0,40,g)+tx(0,42.5,"CF",g,"middle")+ds(18.5,0,24.5,0,g)+tx(25.2,.5,"HSP",g)+ln(23,0,23,21,g)+ds(13,21,23,21,g)+tx(23.8,16,"21 cm",g)+ln(0,28,9.5,28,g)+tx(4.75,27.2,"9.5 cm",g,"middle")
mono=f'<svg viewBox="0 0 831 1034" style="height:40mm"><path d="{MP}" fill="#fff" fill-rule="evenodd"/></svg>'
p4=f'''<h2 class="t">WHITE MONOGRAM · PRINT</h2><div class="cols"><div class="art"><div class="mono k">{mono}<span class="h">70 × {MW:.1f} mm (H × W)</span></div><p class="cap">MASTER ARTWORK · WHITE</p></div>
<div class="diag2">{sv(md)}<p class="cap c">PLACEMENT · LEFT CHEST AS WORN</p></div>
<div class="side" style="width:84mm">{spec([("ARTWORK","IYH monogram, vector file supplied. Keep the outline and all openings"),("COLOUR","Opaque matte white"),("SIZE",f"70 mm high × {MW:.1f} mm wide, both sizes"),
("POSITION","Centre 9.5 cm left of centre front (as worn). Centre 21 cm below high shoulder point"),("METHOD","Screen print with ink made for coated nylon. Print the cut panel before foam and binding"),
("FINISH","Solid white, clean edges. No cracking, peeling or bleed"),("APPROVAL","Print strike-off on the real shell fabric before sewing")])}</div></div>'''
sd=bk+ln(-15,14.6,15,14.6,g)+tx(0,13.6,"30 cm",g,"middle")+ds(18.5,0,24.5,0,g)+tx(25.2,.5,"HSP",g)+ln(23,0,23,17,g)+ds(16,17,23,17,g)+tx(23.8,12,"17 cm",g)
sl=f'<svg viewBox="0 -2 {SW} {SH+4:.0f}" style="width:100%"><path d="{SP}" fill="#fff"/></svg>'
p5=f'''<h2 class="t">BACK SLOGAN · PRINT</h2><div class="cols"><div class="art" style="width:58mm"><div class="mono k" style="padding:6mm 5mm">{sl}<span class="h">300 × {SH:.0f} mm (W × H)</span></div><p class="cap">MASTER ARTWORK · WHITE</p></div>
<div class="diag2">{sv(sd)}<p class="cap c">PLACEMENT · CENTRE BACK</p></div>
<div class="side" style="width:78mm">{spec([("WORDING","THIS VEST PROTECTS AGAINST HYPERGAMY<br>Four lines, no full stop"),("ARTWORK","Outlined vector file supplied. Do not retype or change the font"),("COLOUR","Opaque matte white, same white as the monogram"),
("SIZE",f"300 mm wide × {SH:.0f} mm high. Letters {CAP:.0f} mm high. Same on both sizes"),("POSITION","Block centred on centre back, lines aligned left. Top of letters 17 cm below high shoulder point"),
("METHOD","Same print as the monogram, on the cut panel before foam and binding"),("FINISH","No cracking when the panel is bent. No stitching through the letters"),("APPROVAL","Full-size strike-off on the real shell fabric before sewing")])}</div></div>'''
care="<b>IN YOUR HOUSE</b><i></i>SHELL 100% NYLON<br>LINING 100% POLYESTER<br>FILLING FOAM<i></i>FASHION GARMENT<br>NOT BODY ARMOUR<br>GIVES NO PROTECTION<br>FROM BULLETS, BLADES<br>OR IMPACT<i></i>SPOT CLEAN ONLY<br>DO NOT MACHINE WASH<br>DO NOT BLEACH<br>DO NOT TUMBLE DRY<br>DO NOT IRON<i></i>IYH-V01 · S–M<br>MADE IN —"
p6=f'''<h2 class="t">NECK TAG &amp; CARE LABEL</h2><div class="cols"><div class="labels"><figure><div class="tag"><img src="{AU}art_neck_tag_wordmark_black.png"><b>S–M</b></div><figcaption>NECK TAG · 50 × 30 MM</figcaption></figure>
<figure><div class="care">{care}</div><figcaption>CARE LABEL · 30 × 70 MM</figcaption></figure></div>
<div class="side" style="width:88mm">{spec([("NECK TAG","Woven damask, white ground, black In Your House wordmark, size below"),("SIZE","50 × 30 mm visible"),("ATTACH","Inside back panel, centred, 3 cm below neck edge, stitched on all four sides"),
("CARE LABEL","Printed black satin, white ink, 30 × 70 mm"),("POSITION","Inside left side as worn, in the binding, 8 cm above hem"),
("WORDING","The NOT BODY ARMOUR lines must appear on every vest"),("DO NOT USE","The words Kevlar, bulletproof or ballistic on any label, bag, carton or invoice"),("NOTE","Fibre content and country of origin to be confirmed by factory")])}</div></div>'''
ch=["Shell, foam and mesh swatches","Written confirmation: no aramid, ballistic layer or plate pocket","White monogram print, size and placement","White slogan print, size, spelling and placement","Edge binding: even width, flat corners","Shoulder and side straps: hold, stretch and alignment","Measurement report for all 16 points, size S–M","Front, back, side and inside photos, tape visible","Neck tag and care label wording"]
cl="".join(f'<tr><td><span class="box"></span></td><td>{c}</td><td></td></tr>' for c in ch)
p7=f'''<h2 class="t">FACTORY APPROVAL CHECKLIST</h2><div class="cols"><div class="side wide2"><table class="chk"><tr><th></th><th>SUBMIT WITH SAMPLE</th><th>RESULT</th></tr>{cl}</table></div>
<div class="side" style="width:88mm"><h2 style="margin-top:0">SAMPLE REQUEST</h2>{spec([("QUANTITY","1 × S–M"),("PURPOSE","Fit, structure and print approval"),("BEFORE SEWING","Fabric swatches and both print strike-offs"),("BULK","Not until written approval")])}
<h2>SAMPLE TESTS</h2>{spec([("PRINT","Bend the panel 50 times and tape test. No cracking or lifting"),("STRAPS","Open and close 100 times. Hook and loop still holds"),("SPOT CLEAN","Wipe with a damp cloth. No colour transfer or print damage")])}
<p class="note">All specs are development targets. Factory to flag anything that cannot be met before sampling.</p>{spec([("APPROVED BY",""),("DATE","")],"sign")}</div></div>'''
css+='.mono.k{background:#151515;color:#fff}.mono.k svg{display:block;margin:0 auto}'
S=[("OVERVIEW",p1),("MEASUREMENTS",p2),("MATERIALS & CONSTRUCTION",p3),("MONOGRAM",p4),("BACK SLOGAN",p5),("LABELS",p6),("APPROVAL",p7)]
open(sys.argv[1],"w").write(f"<!doctype html><html><head><meta charset=utf-8><title>IYH-V01 REV 01 | Black vest</title><style>{css}</style></head><body>"+"".join(page(i+1,s,b) for i,(s,b) in enumerate(S))+"</body></html>")
# actual-size A3
a3=f'''<!doctype html><meta charset=utf-8><title>IYH-V01 REV 01 | Actual-size artwork</title><style>{css}@page{{size:420mm 297mm}}body{{width:420mm;height:296mm;position:relative;overflow:hidden}}body>*{{position:absolute}}.b{{font:10pt NHD}}</style>
<div class="b" style="left:15mm;top:11mm">IN YOUR HOUSE</div><div class="b" style="right:15mm;top:11mm">IYH-V01 / REV 01 / BLACK VEST</div><div style="left:15mm;right:15mm;top:18mm;border-top:.6pt solid #000"></div>
<div style="left:15mm;top:23mm;font:16pt NHD">VEST ARTWORK AT ACTUAL SIZE</div><div style="left:15mm;top:32mm">Print on A3 at 100% with page scaling off. Check the 100 mm line below first. Artwork is shown in black for printing. It prints white on the vest.</div>
<svg style="left:15mm;top:58mm;width:{MW:.2f}mm;height:70mm" viewBox="0 0 831 1034"><path d="{MP}" fill="#111" fill-rule="evenodd"/></svg><div class="b" style="left:15mm;top:46mm">01 LEFT CHEST</div><div style="left:15mm;top:132mm">{MW:.1f} mm wide<br>70 mm high</div>
<svg style="left:98mm;top:58mm;width:300mm;height:{SH:.2f}mm;overflow:visible" viewBox="0 0 {SW} {SH:.3f}"><path d="{SP}" fill="#111"/></svg><div class="b" style="left:98mm;top:46mm">02 CENTRE BACK</div><div style="left:98mm;top:{64+SH:.0f}mm">300 mm wide<br>{SH:.0f} mm high</div>
<div style="left:15mm;right:15mm;top:248mm;border-top:.6pt solid #000"></div><div style="left:15mm;top:252mm"><span style="font:10pt NHD">SIZE S–M PLACEMENT</span><br>Centre the monogram 95 mm from centre front and 210 mm below the high shoulder point.<br>Centre the slogan on the back, top of letters 170 mm below the high shoulder point.</div>
<div style="left:15mm;top:277mm;width:100mm;height:4mm;border:solid #000;border-width:0 .8pt;"><div style="border-top:.8pt solid #000;margin-top:2mm"></div></div><div class="b" style="left:119mm;top:276.5mm">100 MM SCALE CHECK</div>'''
open(sys.argv[2],"w").write(a3)
