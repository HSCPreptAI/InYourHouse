import sys
sys.path.insert(0,"/home/user/InYourHouse/bag/IYH-B01_REV01/_build")
from draw import MP,VB,BX,BY,BW,BH,G,B,K,br,bk,TS,R
A=R+"tee/IYH-T01_REV01/artwork/";F="file://"+R+"assets/";AU="file://"+A
REV,DATE,N="REV 01","29.12.2026",7
# ---- graphic, drawn in 880 x 300 units, printed 340 mm wide. Flat stylised silhouette
parts=["M0,49 L26,44 L30,44 L30,72 L10,72 Z","M34,51 H300 V67 H34 Z","M52,52 L60,24 L56,10 L64,10 L68,20 L74,20 L78,10 L86,10 L82,24 L90,52 Z","M44,72 H222 V77 H44 Z",
"M206,68 L226,26 H250 V68 Z","M254,28 Q258,22 268,22 H424 V46 H254 Z","M290,50 H424 V92 Q356,100 300,90 Q290,88 290,80 Z",
"M428,24 L436,14 L470,8 L474,16 L482,24 V50 H428 Z","M486,24 H664 Q684,26 688,46 H486 Z","M428,50 H692 V98 H428 Z",
"M454,102 H528 C526,178 494,244 436,292 L386,254 C430,214 452,164 454,102 Z",
"M602,102 H646 L682,190 Q684,198 676,200 L648,206 Q640,207 637,199 Z","M696,50 L872,76 Q878,77 878,84 L880,168 Q880,176 872,173 L696,98 Z"]
guard="M534,104 V126 Q534,134 542,134 H592 Q604,134 606,120";trig="M566,104 Q562,116 568,124"
GX,GY,GW,GH=-1.3,6.7,882.6,286.6   # true bounds incl. outline
AW,AH=340,340*GH/GW;sc=340/GW   # mm
SIL=" ".join(parts)
def ak(px,x,y,tone=True):
    """px = drawing units per mm; x,y top left"""
    k=px*sc;ts=px*10*.5            # leopard at half scale
    o=f'<g transform="translate({x-GX*k:.3f} {y-GY*k:.3f})"><g clip-path="url(#ak)" transform="scale({k:.5f})"><rect width="880" height="300" fill="{G}"/>'
    st=5/sc                         # 1 pattern cm = 5 mm printed
    nx=int(880/(TS*st))+1;ny=int(300/(TS*st))+1
    for i in range(nx):
        for j in range(ny): o+=f'<use href="#tile" transform="translate({i*TS*st:.2f} {j*TS*st:.2f}) scale({st:.4f})"/>'
    o+=f'</g><g transform="scale({k:.5f})" fill="none" stroke="{G}" stroke-linejoin="round"><path d="{SIL}" stroke-width="2.6"/><path d="{guard}" stroke-width="6"/><path d="{trig}" stroke-width="5"/></g></g>'
    return o
DEFS=f'<clipPath id="tc"><rect width="{TS}" height="{TS}"/></clipPath><clipPath id="ak"><path d="{SIL}"/></clipPath><g id="tile" clip-path="url(#tc)"><path d="{br}" fill="{B}"/><path d="{bk}" fill="#151515"/></g>'
# ---- tee flat, 6 units = 1 cm, size M
U=6;CX=332;Y0=36
hps=(CX+54,36);sh=(CX+174,62.7);d=(.837,.546);p=(-.546,.837);ln_=23.5*U;co=21.5*U
top=(sh[0]+ln_*d[0],sh[1]+ln_*d[1]);bot=(top[0]+co*p[0],top[1]+co*p[1]);ua=(CX+180,222);hem=(CX+179,456)
mx=lambda q:(2*CX-q[0],q[1]);f=lambda q:f"{q[0]:.1f},{q[1]:.1f}"
def tee(fill,line,soft,back=False):
    nd=14 if back else 57;q=lambda y:2*y-36
    r=[hps,sh,top,bot,ua,hem];l=[mx(a) for a in reversed(r)]
    s=f'<path d="M{" L".join(f(a) for a in r+l)} C{CX-50},{36+nd*1.3:.1f} {CX+50},{36+nd*1.3:.1f} {f(hps)} Z" fill="{fill}" stroke="{line}" stroke-width="1.5" stroke-linejoin="round"/>'
    if not back: s=f'<path d="M{f(mx(hps))} C{CX-40},52 {CX+40},52 {f(hps)} C{CX+50},{36+nd*1.3:.1f} {CX-50},{36+nd*1.3:.1f} {f(mx(hps))} Z" fill="{"#0c0c0c" if fill!="#F4F4F4" else "#ddd"}" stroke="{line}" stroke-width="1.2"/>'+s
    w=13;h=(hps[0]+w,hps[1]+w*.22)
    s+=f'<path d="M{f(mx(h))} C{CX-58},{36+nd*1.3+w*1.45:.1f} {CX+58},{36+nd*1.3+w*1.45:.1f} {f(h)}" fill="none" stroke="{line}" stroke-width="1.1"/>'
    for m in(lambda a:a,mx):
        s+=f'<path d="M{f(m(sh))} Q{f(m((sh[0]-8,(sh[1]+ua[1])/2)))} {f(m(ua))}" fill="none" stroke="{line}" stroke-width="1"/>'
        for o in(13,15.4): s+=f'<path d="M{f(m((top[0]-o*d[0],top[1]-o*d[1])))} L{f(m((bot[0]-o*d[0],bot[1]-o*d[1])))}" stroke="{soft}" stroke-width=".8" stroke-dasharray="3 2"/>'
    for y in(441,443.4): s+=f'<path d="M{CX-179},{y}H{CX+179}" stroke="{soft}" stroke-width=".8" stroke-dasharray="3 2"/>'
    return s
MH=49;MW=MH*BW/BH
def mono(cx,cy): k=MH/10*U/BH;return f'<g transform="translate({cx-(BX+BW/2)*k:.2f} {cy-(BY+BH/2)*k:.2f}) scale({k:.6f})"><path d="{MP}" fill="#fff" fill-rule="evenodd"/></g>'
BKC=("#151515","#6a6a6a","#4d4d4d")
fr=tee(*BKC)+mono(CX+11*U,Y0+21*U)
pw,ph=AW/10*U,AH/10*U;PT=15
bk_=tee(*BKC,back=True)+ak(U/10,CX-pw/2,Y0+PT*U)
FV="32 14 600 456"
MK='<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9" fill="none" stroke="context-stroke" stroke-width="1.3"/></marker></defs>'
old=open(R+"polo/IYH-P01_REV15/_build/build15.py").read()
ns={"F":F};exec(old[old.index("css = f'''"):old.index("html = f\"")],ns);css=ns["css"]+'.k{background:#151515!important;color:#fff}.k svg{display:block;margin:0 auto}'
def page(n,s,b): return f'<section class="pg"><header><img class="logo" src="{AU}art_neck_tag_wordmark_black.png"><span>TECH PACK · IYH-T01 · {s}</span></header><main>{b}</main><footer><span>IN YOUR HOUSE · SYDNEY · {REV} · {DATE}</span><span>{n} / {N}</span></footer></section>'
def spec(r,c=""): return f'<table class="spec {c}">'+"".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k,v in r)+"</table>"
def sv(b,v=FV,st=""): return f'<svg viewBox="{v}" class="fl" style="{st}">{MK}{b}</svg>'
def ln(x1,y1,x2,y2,c="#000"): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="1" marker-start="url(#a)" marker-end="url(#a)"/>'
def ds(x1,y1,x2,y2,c="#000"): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width=".7" stroke-dasharray="3 2"/>'
def dot(x,y,n): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#000"/><text x="{x:.1f}" y="{y+3.6:.1f}" text-anchor="middle" font-size="10" fill="#fff" font-family="NHD">{n}</text>'
def tx(x,y,t,c="#000",a="start"): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="11" font-family="NHD" fill="{c}" text-anchor="{a}">{t}</text>'
p1=f'''<h1>AK47 TEE</h1><p class="sub">IYH-T01 · {REV} · FIRST SAMPLE SIZE M</p><div class="cols"><div class="flats"><figure>{sv(fr)}<figcaption>FRONT</figcaption></figure><figure>{sv(bk_)}<figcaption>BACK</figcaption></figure></div>
<div class="side">{spec([("STYLE","IYH-T01"),("COLOUR","Black"),("FABRIC","100% cotton jersey, 240–260 GSM"),("FRONT","White IYH monogram, 49 mm high, left chest"),("BACK","AK47 silhouette in AMUR leopard, 340 mm wide"),("SIZES","S · M · L · XL"),("SAMPLE","1 × M"),("DATE",DATE)])}
<h2>DIRECTION</h2><p>Heavy, boxy tee with dropped shoulders. Same fit as the black polo.</p><p>The back print is a flat graphic made from the leopard on the AMUR CAP. No words on the shirt.</p><p>One M sample for approval. No bulk until written approval.</p></div></div>'''
P=[("Full length",68,70,72,74,"±1","High shoulder point beside collar to hem, parallel to centre front"),("Chest circumference",116,120,124,128,"±1","2.5 cm below armhole, edge to edge, doubled"),("Shoulder width, dropped",57,58,59,60,"±0.5","Shoulder seam to shoulder seam, across back"),("Sleeve length",23,23.5,24,24.5,"±0.5","Shoulder seam to finished edge, along top fold"),("Sleeve opening, flat",21,21.5,22,22.5,"±0.5","Across finished sleeve edge, relaxed"),("Hem circumference",115,119,123,127,"±1","Across finished hem, doubled"),
("Bicep, flat",23.5,24,24.5,25,"±0.5",""),("Armhole depth",26,26.5,27,27.5,"±0.5",""),("Neck width",17.5,18,18.5,19,"±0.3",""),("Front neck drop",9,9.5,10,10.5,"±0.3",""),("Back neck drop",2.5,2.5,2.5,2.5,"±0.3",""),("Neck rib height",2.2,2.2,2.2,2.2,"±0.2",""),("Hem and sleeve turn",2.5,2.5,2.5,2.5,"±0.2","")]
rows="".join(f'<tr><td><b class="n">{i+1}</b></td><td>{x[0]}</td><td>{x[1]}</td><td class="m">{x[2]}</td><td>{x[3]}</td><td>{x[4]}</td><td>{x[5]}</td></tr>' for i,x in enumerate(P))
how="".join(f'<tr><th>{i+1}</th><td>{x[6]}</td></tr>' for i,x in enumerate(P[:6]))
of=14
dg=tee("#F4F4F4","#000","#8b8b8b")+ln(230,46,230,456)+dot(230,260,1)+ln(CX-180,237,CX+180,237)+dot(400,237,2)+ds(CX-174,62,CX-174,18)+ds(CX+174,62,CX+174,18)+ln(CX-174,22,CX+174,22)+dot(CX+90,22,3)
dg+=ln(sh[0]-of*p[0],sh[1]-of*p[1],top[0]-of*p[0],top[1]-of*p[1])+dot((sh[0]+top[0])/2-of*p[0],(sh[1]+top[1])/2-of*p[1],4)+ln(top[0]+of*d[0],top[1]+of*d[1],bot[0]+of*d[0],bot[1]+of*d[1])+dot((top[0]+bot[0])/2+of*d[0],(top[1]+bot[1])/2+of*d[1],5)+ln(CX-179,476,CX+179,476)+dot(CX,476,6)
p2=f'''<h2 class="t">MEASUREMENTS · CM</h2><div class="cols"><div class="diag">{sv(dg,"40 8 584 482")}<table class="spec how">{how}</table><p class="note">Measure flat, unstretched, after washing and 24 h rest. M is the sample size · M flat chest 60 cm.</p></div><div class="side wide"><table class="pom"><tr><th>POM</th><th>DESCRIPTION</th><th>S</th><th class="m">M</th><th>L</th><th>XL</th><th>TOL</th></tr>{rows}</table></div></div>'''
p3=f'''<h2 class="t">MATERIALS &amp; CONSTRUCTION</h2><div class="cols"><div class="side wide2">{spec([("Body","100% combed cotton single jersey, black, 240–260 GSM. Dry, compact handfeel"),("Neck","1×1 cotton rib with 5% elastane, 2.2 cm finished. Sits close, does not roll or gape"),("Neck finish","Single needle topstitch below the rib. Self-fabric tape across the back neck and shoulders"),("Sleeves","2.5 cm turned hem, twin needle"),("Hem","Straight, 2.5 cm turned hem, twin needle. No side vent"),("Seams","4-thread overlock"),("Finish","Reactive dyed, enzyme washed, pre-shrunk. Black must not fade to grey"),("Thread","Tonal black"),("Labels","Woven wordmark neck tag, printed care label (see p. 6)")],"mat")}</div>
<div class="details"><figure>{sv(tee(*BKC),"240 14 184 104","height:62mm")}<figcaption>NECK · RIB, 2.2 CM</figcaption></figure><div class="two"><figure>{sv(tee(*BKC),"500 50 136 166")}<figcaption>SLEEVE · TWIN NEEDLE</figcaption></figure><figure>{sv(tee(*BKC),"394 380 134 84")}<figcaption>HEM · TWIN NEEDLE</figcaption></figure></div></div></div>'''
g="#ababab"
md=fr+ds(CX,110,CX,300,g)+tx(CX,314,"CF",g,"middle")+ds(CX+54,36,CX+112,36,"#888")+tx(CX+116,34,"HSP","#888")+ln(CX+98,36,CX+98,Y0+126,g)+ds(CX+82,Y0+126,CX+98,Y0+126,g)+tx(CX+103,112,"21 cm",g)+ln(CX,202,CX+66,202,g)+tx(CX+33,216,"11 cm",g,"middle")
p4=f'''<h2 class="t">WHITE MONOGRAM · PRINT</h2><div class="cols"><div class="art"><div class="mono k"><svg viewBox="{VB}" style="height:40mm"><path d="{MP}" fill="#fff" fill-rule="evenodd"/></svg><span class="h">49 × {MW:.1f} mm (H × W)</span></div><p class="cap">MASTER ARTWORK · WHITE</p></div>
<div class="diag2">{sv(md)}<p class="cap c">PLACEMENT · LEFT CHEST</p></div><div class="side" style="width:84mm">{spec([("ARTWORK","IYH monogram, vector file supplied. Keep the outline and all openings"),("COLOUR","Opaque matte white"),("SIZE",f"49 mm high × {MW:.1f} mm wide, all sizes"),("POSITION","Centre 11 cm left of centre front (as worn). Centre 21 cm below high shoulder point"),("GRADING","From CF: S 10.5 · M 11 · L 11.5 · XL 12 cm. Below HSP: S 20.5 · M 21 · L 21.5 · XL 22 cm"),("METHOD","Water-based discharge or soft plastisol screen print. No thick or rubbery feel"),("APPROVAL","Print strike-off on body fabric before sewing")])}</div></div>'''
yt=Y0+PT*U
bd=bk_+ln(CX-pw/2,yt-12,CX+pw/2,yt-12,g)+tx(CX,yt-18,"34 cm",g,"middle")+ds(CX+54,36,CX+112,36,"#888")+tx(CX+116,34,"HSP","#888")+ln(CX+126,42,CX+126,yt,g)+ds(CX+100,yt,CX+126,yt,g)+tx(CX+131,92,f"{PT} cm",g)
art=f'<svg viewBox="-6 -6 {AW+12} {AH+12:.1f}" style="width:100%">{ak(1,0,0)}</svg>'
chip=lambda c,n:f'<div style="flex:1"><div style="height:9mm;background:{c}"></div><p class="cap">{n}</p></div>'
p5=f'''<h2 class="t">BACK PRINT · AMUR LEOPARD</h2><div class="cols"><div class="art" style="width:76mm"><div class="mono k" style="padding:7mm 4mm">{art}<span class="h">340 × {AH:.0f} mm (W × H)</span></div><p class="cap">MASTER ARTWORK · TWO INKS</p><div style="display:flex;gap:3mm;margin-top:3mm">{chip(G,"TAN BB8850")}{chip(B,"BROWN 8A4A28")}</div></div>
<div class="diag2">{sv(bd)}<p class="cap c">PLACEMENT · CENTRE BACK</p></div><div class="side" style="width:72mm">{spec([("ARTWORK","Flat silhouette, vector file supplied. Do not add detail, shading or words"),("COLOUR","Two inks, tan and brown. The black spots and gaps are the shirt showing through"),("SIZE",f"340 mm wide × {AH:.0f} mm high, all sizes"),("POSITION",f"Centred on centre back. Top of print {PT} cm below high shoulder point, all sizes"),("METHOD","Screen print, water-based discharge or soft plastisol, matte"),("FINISH","Spots and gaps stay open. Colours match the AMUR CAP. No cracking after wash"),("APPROVAL","Full-size strike-off on body fabric before sewing")])}</div></div>'''
care="<b>IN YOUR HOUSE</b><i></i>100% COTTON<br>RIB 95% COTTON<br>5% ELASTANE<i></i>MACHINE WASH COLD<br>WASH INSIDE OUT<br>WASH WITH LIKE COLOURS<br>DO NOT BLEACH<br>DO NOT TUMBLE DRY<br>DO NOT IRON ON PRINT<i></i>IYH-T01 · M<br>MADE IN —"
p6=f'''<h2 class="t">NECK TAG &amp; CARE LABEL</h2><div class="cols"><div class="labels"><figure><div class="tag"><img src="{AU}art_neck_tag_wordmark_black.png"><b>M</b></div><figcaption>NECK TAG · FRONT · 50 × 30 MM</figcaption></figure><figure><div class="care">{care}</div><figcaption>CARE LABEL · 30 × 70 MM</figcaption></figure></div>
<div class="side" style="width:84mm">{spec([("NECK TAG","Woven damask, white ground, black In Your House wordmark, size below"),("SIZE","50 × 30 mm visible, 6 mm top fold into neck seam"),("ATTACH","Sewn into back neck seam, centred, no side tacks"),("CARE LABEL","Printed black satin, white ink, 30 × 70 mm"),("POSITION","Left side seam as worn, 8 cm above hem"),("NOTE","Fibre content and country of origin to be confirmed by factory")])}</div></div>'''
ch=["Fabric, GSM and black shade","Neck rib: width, recovery, lies flat","White monogram print, size and placement","Back print: size, centred, level, colours against the cap","Neck tag and care label",f"Measurement report for all {len(P)} points, size M","Front, back and detail photos, tape visible","Shrinkage and black shade after wash","Print cracking or peeling after wash"]
cl="".join(f'<tr><td><span class="box"></span></td><td>{c}</td><td></td></tr>' for c in ch)
p7=f'''<h2 class="t">FACTORY APPROVAL CHECKLIST</h2><div class="cols"><div class="side wide2"><table class="chk"><tr><th></th><th>SUBMIT WITH SAMPLE</th><th>RESULT</th></tr>{cl}</table></div><div class="side" style="width:88mm"><h2 style="margin-top:0">SAMPLE REQUEST</h2>{spec([("QUANTITY","1 × size M"),("PURPOSE","Fit and print approval"),("BEFORE SEWING","Fabric swatch and both print strike-offs"),("BULK","Not until written approval")])}
<h2>WASH TEST</h2>{spec([("METHOD","Wash 3 cycles, 30 °C gentle, inside out, line dry"),("PASS","Length and chest change no more than 3%. No twisting, print cracking or colour transfer")])}<p class="note">All specs are development targets. Factory to flag anything that cannot be met before sampling.</p>{spec([("APPROVED BY",""),("DATE","")],"sign")}</div></div>'''
S=[("OVERVIEW",p1),("MEASUREMENTS",p2),("MATERIALS & CONSTRUCTION",p3),("MONOGRAM",p4),("BACK PRINT",p5),("LABELS",p6),("APPROVAL",p7)]
H=f'<svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg>'
open(sys.argv[1],"w").write(f'<!doctype html><html><head><meta charset=utf-8><title>IYH-T01 REV 01 | AK47 tee</title><style>{css}</style></head><body>{H}'+"".join(page(i+1,s,b) for i,(s,b) in enumerate(S))+"</body></html>")
b=lambda t,x,y:f'<div class="b" style="left:{x}mm;top:{y}mm">{t}</div>'
open(sys.argv[2],"w").write(f'''<!doctype html><meta charset=utf-8><title>IYH-T01 REV 01 | Actual-size artwork</title><style>{css}@page{{size:420mm 297mm}}body{{width:420mm;height:296mm;position:relative;overflow:hidden}}body>*{{position:absolute}}.b{{font:10pt NHD}}</style>{H}
{b("IN YOUR HOUSE",15,11)}<div class="b" style="right:15mm;top:11mm">IYH-T01 / REV 01 / AK47 TEE</div><div style="left:15mm;right:15mm;top:18mm;border-top:.6pt solid #000"></div><div style="left:15mm;top:23mm;font:16pt NHD">TEE ARTWORK AT ACTUAL SIZE</div><div style="left:15mm;top:32mm">Print on A3 at 100% with page scaling off. Check the 100 mm line below first. Black areas are the shirt colour, not ink.</div>
{b("01 CENTRE BACK",15,45)}<div style="left:15mm;top:51mm">340 mm wide × {AH:.0f} mm high</div><div style="left:50mm;top:60mm;width:355mm;height:{AH+15:.0f}mm;background:#151515"></div><svg style="left:57.5mm;top:67.5mm;width:340mm;height:{AH:.2f}mm;overflow:visible" viewBox="0 0 {AW} {AH:.3f}">{ak(1,0,0)}</svg>
{b("02 LEFT CHEST",15,197)}<div style="left:15mm;top:203mm">{MW:.1f} mm wide<br>49 mm high</div><div style="left:50mm;top:197mm;width:{MW+12:.1f}mm;height:57mm;background:#151515"></div><svg style="left:56mm;top:201mm;width:{MW:.2f}mm;height:49mm" viewBox="{VB}"><path d="{MP}" fill="#fff" fill-rule="evenodd"/></svg>
<div style="left:125mm;top:197mm"><span style="font:10pt NHD">SIZE M PLACEMENT</span><br>Centre the monogram 110 mm from centre front and 210 mm below the high shoulder point.<br>Centre the back print, top edge {PT*10} mm below the high shoulder point.</div>
<div style="left:15mm;top:272mm;width:100mm;height:4mm;border:solid #000;border-width:0 .8pt"><div style="border-top:.8pt solid #000;margin-top:2mm"></div></div>{b("100 MM SCALE CHECK",119,271.5)}''')
open(A+"art_back_print.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{AW}mm" height="{AH:.1f}mm" viewBox="0 0 {AW} {AH:.3f}"><defs>{DEFS}</defs>{ak(1,0,0)}</svg>')
open(A+"art_monogram.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{MW:.1f}mm" height="{MH}mm" viewBox="{VB}"><path d="{MP}" fill="#000" fill-rule="evenodd"/></svg>')
