import sys
A = "file:///home/user/InYourHouse/polo/IYH-P01_REV15/artwork/"
F = "file:///home/user/InYourHouse/assets/"
REV, DATE = "REV 15", "24.12.2026"
N = 8

def page(n, section, body):
    return f'''<section class="pg"><header><img class="logo" src="{A}art_neck_tag_wordmark_black.png"><span>TECH PACK · IYH-P01 · {section}</span></header>
<main>{body}</main><footer><span>IN YOUR HOUSE · SYDNEY · {REV} · {DATE}</span><span>{n} / {N}</span></footer></section>'''

def spec(rows, cls=""):
    return f'<table class="spec {cls}">' + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows) + "</table>"

def dim(x1, y1, x2, y2, label, lx, ly):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1" marker-start="url(#a)" marker-end="url(#a)"/>'
            f'<circle cx="{lx}" cy="{ly}" r="9" fill="#000"/><text x="{lx}" y="{ly+3.6}" text-anchor="middle" font-size="10" fill="#fff" font-family="NHD">{label}</text>')

MARK = '<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9" fill="none" stroke="#000" stroke-width="1.3"/></marker></defs>'
def flat(extra="", vb="0 0 664 504", src="_flat_front_plain.svg"):
    return f'<svg viewBox="{vb}" class="fl">{MARK}<image href="{A}{src}" width="664" height="504"/>{extra}</svg>'

# ---------------- P1 overview
p1 = f'''<h1>OFF-WHITE PIMA POLO</h1><p class="sub">IYH-P01 · {REV} · FIRST SAMPLE SIZE M</p>
<div class="cols"><div class="flats"><figure><img src="{A}flat_front.svg"><figcaption>FRONT</figcaption></figure>
<figure><img src="{A}flat_back.svg"><figcaption>BACK</figcaption></figure></div>
<div class="side">{spec([("STYLE","IYH-P01"),("COLOUR","Off-white F4F2EC"),("FABRIC","100% Pima cotton piqué, 220–240 GSM"),
("CUFFS","Off-white 1×1 rib, dyed to match body"),("BRANDING","Camo IYH monogram 75 mm, left chest. Camo wordmark 70 mm, right chest. Woven house badge, front hem"),
("BACK","Plain off-white"),("SIZES","S · M · L · XL"),("SAMPLE","1 × M"),("DATE",DATE)])}
<h2>DIRECTION</h2><p>Relaxed boxy fit, dropped shoulder: seam 2 cm further down each arm than REV 13, sleeve shortened to match. Ribbed cuffs. Body length kept short, as REV 10.</p>
<p>Soft self-fabric collar. No stripes, crests or third-party marks.</p>
<p>One M sample for fit approval. No grading or bulk until written approval.</p></div></div>'''

# ---------------- P2 measurements
P = [  # n, desc, S, M, L, XL, tol, how
("1","Full length","68","70","72","74","±1","High shoulder point beside collar to hem, parallel to centre front"),
("2","Chest circumference","113","117","121","125","±1","2.5 cm below armhole, edge to edge, doubled"),
("3","Shoulder width, dropped","57","58","59","60","±0.5","Shoulder seam to shoulder seam, across back"),
("4","Sleeve length, incl. cuff","22.5","23","23.5","24","±0.5","Shoulder seam to finished cuff edge, along top fold"),
("5","Cuff opening, flat","19","19.5","20","20.5","±0.5","Across finished cuff edge, relaxed. Do not stretch"),
("6","Hem circumference","112","116","120","124","±1","Across finished hem, doubled"),
("7","Bicep, flat","23.5","24","24.5","25","±0.5","2.5 cm below armhole, perpendicular to sleeve"),
("8","Armhole depth","26","26.5","27","27.5","±0.5","Shoulder point straight down to underarm level"),
("9","Cuff height","2.5","2.5","2.5","2.5","±0.2","Cuff join seam to finished edge"),
("10","Cuff join, flat","20.5","21","21.5","22","±0.5","Across sleeve at cuff join seam, relaxed"),
("11","Neck width","17.5","18","18.5","19","±0.3","Between the two high shoulder points, excl. collar"),
("12","Front neck drop","7.6","7.8","8","8.2","±0.3","HPS line to neck seam at top of placket"),
("13","Back neck drop","2.5","2.5","2.5","2.5","±0.3","HPS line to centre back neck seam"),
("14","Collar point length","7.5","7.5","7.5","7.5","±0.3","Neck seam end to finished collar tip"),
("15","Collar height at CB","7","7","7","7","±0.3","Collar unfolded, seam to outer edge"),
("16","Placket length","11.5","12","12.5","13","±0.3","Top of placket to finished lower edge"),
("17","Placket width","3","3","3","3","±0.2","Visible finished width"),
("18","Hem height","2.5","2.5","2.5","2.5","±0.2","Twin-needle turned hem"),
]
rows = "".join(f'<tr><td><b class="n">{n}</b></td><td>{d}</td><td>{s}</td><td class="m">{m}</td><td>{l}</td><td>{xl}</td><td>{t}</td></tr>' for n,d,s,m,l,xl,t,_ in P)
how = "".join(f'<tr><th>{n}</th><td>{h}</td></tr>' for n,_,_,_,_,_,_,h in P[:6])
diag = (dim(230,47,230,456,"1",230,250) + dim(156.5,225,507.5,225,"2",400,225)
 + '<line x1="158" y1="62.7" x2="158" y2="8" stroke="#000" stroke-width=".6" stroke-dasharray="2 2"/><line x1="506" y1="62.7" x2="506" y2="8" stroke="#000" stroke-width=".6" stroke-dasharray="2 2"/>'
 + dim(158,14,506,14,"3",440,14)
 + dim(506+.546*14,62.7-.837*14,621.5+.546*14,138.0-.837*14,"4",574,84)
 + dim(621.5+.837*14,138.0+.546*14,557.6+.837*14,235.9+.546*14,"5",614,207)
 + dim(156.5,482,507.5,482,"6",332,482))
p2 = f'''<h2 class="t">MEASUREMENTS · CM</h2><div class="cols"><div class="diag">{flat(diag,"0 0 664 500")}
<table class="spec how">{how}</table><p class="note">Measure flat, unstretched, after factory finishing and 24 h rest. M is the sample size · M flat chest 58.5 cm.</p></div>
<div class="side wide"><table class="pom"><tr><th>POM</th><th>DESCRIPTION</th><th>S</th><th class="m">M</th><th>L</th><th>XL</th><th>TOL</th></tr>{rows}</table></div></div>'''

# ---------------- P3 materials
cuffzoom = flat("", "480 50 170 200", "flat_back.svg")
collarzoom = flat("", "240 10 184 150", "_flat_front_plain.svg")
hemzoom = flat("", "380 380 150 90", "_flat_front_plain.svg")
p3 = f'''<h2 class="t">MATERIALS &amp; CONSTRUCTION</h2><div class="cols"><div class="side wide2">{spec([
("Body","100% Pima cotton piqué, off-white F4F2EC, 220–240 GSM"),
("Collar","Self-fabric off-white piqué, two layers, light non-fused interlining in the band. Soft roll, edge topstitched 6 mm"),
("Cuffs","1×1 rib, 95% Pima cotton / 5% elastane, off-white dyed to match body. Folded double, 2.5 cm finished. Gentle hold on the arm, no grip"),
("Cuff attach","4-thread overlock, joined flat to sleeve. Ease sleeve into cuff evenly, no gathers or pleats"),
("Placket","Two button, 12 cm × 3 cm"),
("Buttons","Tonal off-white, four hole, 11 mm"),
("Hem","Straight, 2.5 cm turned hem, twin needle. No side vent"),
("Seams","4-thread overlock. Shoulder and back neck seams taped"),
("Labels","Woven wordmark neck tag, printed care label (see p. 6)"),
("Finish","Piece-dyed, pre-shrunk. No garment wash. Body, collar and cuffs dyed to one shade"),
("Thread","Tonal off-white construction thread")],"mat")}</div>
<div class="details"><figure>{collarzoom}<figcaption>SELF-FABRIC COLLAR · PLACKET 12 CM · 2 BUTTONS</figcaption></figure>
<div class="two"><figure>{cuffzoom}<figcaption>RIB CUFF · 2.5 CM, 1×1 RIB</figcaption></figure>
<figure>{hemzoom}<figcaption>HEM · TWIN NEEDLE</figcaption></figure></div></div></div>'''

# ---------------- P4 monogram
mdiag = ('<line x1="332" y1="150" x2="332" y2="300" stroke="#000" stroke-width=".6" stroke-dasharray="3 2"/><text x="326" y="312" font-size="9" font-family="NHT">CF</text>'
 + '<line x1="386" y1="36" x2="440" y2="36" stroke="#000" stroke-width=".6" stroke-dasharray="2 2"/><text x="444" y="33" font-size="9" font-family="NHT">HSP</text>'
 + dim(332,215,398,215,"",0,0).split('<circle')[0] + '<text x="348" y="229" font-size="10" font-family="NHD">11 cm</text>'
 + dim(430,36,430,177,"",0,0).split('<circle')[0] + '<text x="436" y="110" font-size="10" font-family="NHD">23.5 cm</text>'
 + '<line x1="420" y1="177" x2="430" y2="177" stroke="#000" stroke-width=".6" stroke-dasharray="2 2"/>')
p4 = f'''<h2 class="t">CAMO MONOGRAM · APPLIQUÉ</h2><div class="cols"><div class="art"><div class="mono"><img src="{A}art_monogram_camo.svg"><span class="h">75 mm</span></div><p class="cap">MASTER ARTWORK · US 1981–2006 WOODLAND CAMO</p></div>
<div class="diag2">{flat(mdiag, "0 0 664 504", "flat_front.svg")}<p class="cap c">PLACEMENT · LEFT CHEST</p></div>
<div class="side" style="width:88mm">{spec([("ARTWORK","IYH monogram, vector master supplied. Use supplied file, do not refill camo"),("FABRIC","Printed US 1981–2006 woodland camo fabric: green, earth brown, tan, near-black"),
("SIZE","75 mm high × 60 mm wide. Keep aspect ratio"),("POSITION","Centre 11 cm left of centre front (as worn). Centre 23.5 cm below high shoulder point"),
("GRADING","Logo size fixed all sizes. From CF: S 10.5 · M 11 · L 11.5 · XL 12 cm. Below HSP: S 23 · M 23.5 · L 24 · XL 24.5 cm"),
("METHOD","Camo fabric appliqué cut to the monogram outline. 1.0–1.5 mm satin edge, thread matched to the art. Open spaces stay clear, no backing panel"),
("FINISH","Clean edges, no fraying, no puckering, no loose threads, backing trimmed"),("APPROVAL","Strike-off on body fabric before sewing")])}</div></div>'''

# ---------------- P5w wordmark
wdiag = ('<line x1="332" y1="150" x2="332" y2="300" stroke="#000" stroke-width=".6" stroke-dasharray="3 2"/><text x="326" y="312" font-size="9" font-family="NHT">CF</text>'
 + '<line x1="278" y1="36" x2="224" y2="36" stroke="#000" stroke-width=".6" stroke-dasharray="2 2"/><text x="196" y="33" font-size="9" font-family="NHT">HSP</text>'
 + dim(266,200,332,200,"",0,0).split('<circle')[0] + '<text x="282" y="214" font-size="10" font-family="NHD">11 cm</text>'
 + dim(234,36,234,177,"",0,0).split('<circle')[0] + '<text x="190" y="110" font-size="10" font-family="NHD">23.5 cm</text>'
 + '<line x1="234" y1="177" x2="242" y2="177" stroke="#000" stroke-width=".6" stroke-dasharray="2 2"/>')
pw = f'''<h2 class="t">CHEST WORDMARK · PRINT</h2><div class="cols"><div class="art"><div class="mono word"><img src="{A}art_chest_wordmark_camo.svg"><span class="h">70 × 16.2 mm</span></div><p class="cap">MASTER ARTWORK · US 1981–2006 WOODLAND CAMO</p></div>
<div class="diag2">{flat(wdiag, "0 0 664 504", "flat_front.svg")}<p class="cap c">PLACEMENT · RIGHT CHEST</p></div>
<div class="side" style="width:88mm">{spec([("ARTWORK","IN YOUR HOUSE / SYDNEY AUS, two lines, vector master supplied. Keep the SYDNEY / AUS gap"),
("SIZE","70 mm wide × 16.2 mm high, outer letter edges. Keep aspect ratio"),
("POSITION","Centre 11 cm right of centre front (as worn). Centre 23.5 cm below high shoulder point, level with the monogram"),
("GRADING","Size fixed all sizes. Position grades with the monogram"),
("METHOD","Soft, matte four-colour print, confined to the letters. No panel, outline or backing"),
("FINISH","Letter counters and spacing open and sharp. No cracking or peeling after wash"),
("APPROVAL","Print strike-off on body fabric, then wash test before sewing")])}</div></div>'''

# ---------------- P5 badge
bdiag = (dim(156.5,405,189.5,405,"",0,0).split('<circle')[0] + '<text x="160" y="398" font-size="10" font-family="NHD">5 cm</text>'
 + dim(225,432,225,456,"",0,0).split('<circle')[0] + '<text x="231" y="448" font-size="10" font-family="NHD">4 cm</text>')
p5 = f'''<h2 class="t">HEM BADGE · HOUSE LOGO</h2><div class="cols"><div class="art"><div class="badge"><img src="{A}art_hem_badge.svg"></div><p class="cap">ARTWORK · 50 × 25 MM · WOVEN</p></div>
<div class="diag2">{flat(bdiag, "0 0 664 504", "flat_front.svg")}<p class="cap c">PLACEMENT · FRONT, RIGHT HEM AS WORN</p></div>
<div class="side" style="width:92mm">{spec([("ARTWORK","House badge, vector master supplied. Use supplied file for weaving"),("SIZE","50 × 25 mm, rounded rectangle"),
("TYPE","Vintage baseball-style badge. High-density woven face, approx. 4 mm corner radius"),("FRAME","Forest green 1F3A2B"),
("FIELDS","Left: off-white F7F5F0. Right: forest green 1F3A2B"),
("HOUSE","Woven in US 1981–2006 woodland camo, matching the chest monogram"),
("POSITION","Front, right side as worn. 5 cm from side seam, bottom edge 4 cm above finished hem. Min 1.5 cm clear of hem stitch"),
("GRADING","Size and position fixed all sizes"),("ATTACH","Stitched around the perimeter about 1 mm inside the edge, green thread. No glue-only attachment. Sewn before hem"),
("APPROVAL","Badge sample with the monogram strike-off, before sewing")])}</div></div>'''

# ---------------- P6 labels
care = "<b>IN YOUR HOUSE</b><i></i>BODY 100% PIMA COTTON<br>RIB 95% COTTON<br>5% ELASTANE<i></i>MACHINE WASH COLD<br>WASH WITH LIKE COLOURS<br>DO NOT BLEACH<br>DO NOT TUMBLE DRY<br>COOL IRON<br>DO NOT IRON ON<br>PRINT OR BADGES<i></i>IYH-P01 · M<br>MADE IN —"
p6 = f'''<h2 class="t">NECK TAG &amp; CARE LABEL</h2><div class="cols"><div class="labels">
<figure><div class="tag"><img src="{A}art_neck_tag_wordmark_black.png"><b>M</b></div><figcaption>NECK TAG · FRONT · 50 × 30 MM</figcaption></figure>
<figure><div class="care">{care}</div><figcaption>CARE LABEL · 30 × 70 MM</figcaption></figure></div>
<div class="side">{spec([("NECK TAG","Woven damask, white ground"),("SIZE","50 × 30 mm visible, 6 mm top fold into neck seam"),
("ARTWORK","In Your House wordmark in black, size letter below in black"),("ATTACH","Sewn into back neck seam, centred, no side tacks"),
("CARE LABEL","Printed black satin, white ink"),("SIZE","30 × 70 mm, 16 mm fold"),("POSITION","Left side seam as worn, 8 cm above hem"),
("NOTE","Country of origin to be confirmed by factory")])}</div></div>'''

# ---------------- P7 approval
checks = ["Fabric, GSM and off-white shade","Rib cuffs: shade match to body, stretch and recovery","Collar fabric, interlining and buttons",
"Monogram camo, edge, size and placement","Wordmark print strike-off, size and placement","Hem badge, neck tag and care label","Measurement report, all 18 POMs against M spec",
"Front, back, side and detail photos, tape visible","Shrinkage after wash","Colour transfer onto body, print cracking or peeling","Collar roll and cuff shape after wash"]
cl = "".join(f'<tr><td><span class="box"></span></td><td>{c}</td><td></td></tr>' for c in checks)
p7 = f'''<h2 class="t">FACTORY APPROVAL CHECKLIST</h2><div class="cols"><div class="side wide2"><table class="chk"><tr><th></th><th>SUBMIT WITH SAMPLE</th><th>RESULT</th></tr>{cl}</table></div>
<div class="side"><h2>SAMPLE REQUEST</h2>{spec([("QUANTITY","1 × size M"),("PURPOSE","Fit and construction approval"),("BEFORE SEWING","Monogram strike-off, wordmark print strike-off, badge sample, rib knit-down"),
("GRADING","Not until written approval"),("BULK","Not until written approval")])}
<h2>WASH TEST</h2>{spec([("METHOD","Keep one unwashed control. Wash a second sample 3 cycles, 30 °C gentle, line dry"),
("PASS","Length, chest and sleeve change no more than 3%. No twisting, puckering, collar distortion or colour transfer. Cuffs recover to spec")])}
<p class="note">All specs are development targets. Factory to flag anything that cannot be met before sampling.</p>
{spec([("APPROVED BY",""),("DATE","")],"sign")}</div></div>'''

css = f'''@font-face{{font-family:NHD;src:url({F}NeueHaasDisplay-Mediu.woff2)}}@font-face{{font-family:NHT;src:url({F}NHaasGroteskTXPro-55Rg.otf)}}
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font:9pt/1.35 NHT,Helvetica,sans-serif;color:#111}}
.pg{{width:297mm;height:210mm;padding:12mm 14mm 10mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}}
header{{display:flex;justify-content:space-between;align-items:center;border-bottom:1.4pt solid #000;padding-bottom:3mm;font:9pt NHD}}
.logo{{height:6mm}}main{{flex:1;padding-top:6mm;min-height:0}}footer{{display:flex;justify-content:space-between;font-size:7.5pt;letter-spacing:.06em;color:#555}}
h1{{font:28pt/1 NHD;margin:2mm 0 2mm;letter-spacing:-.01em}}.sub{{font-size:8pt;letter-spacing:.08em;color:#555;margin:0}}
h2{{font:12.5pt NHD;margin:5mm 0 2.5mm}}h2.t{{margin:0 0 5mm;font-size:14pt}}p{{margin:0 0 2mm}}
.cols{{display:flex;gap:9mm;align-items:flex-start}}.side{{width:72mm;flex:none}}.side.wide{{width:128mm}}.side.wide2{{width:130mm}}
.flats{{flex:1;display:flex;gap:6mm;padding-top:16mm}}.flats figure{{margin:0;flex:1;text-align:center}}.flats img{{width:100%}}
figcaption,.cap{{font:7.5pt NHD;letter-spacing:.04em;margin-top:2mm}}.cap.c{{text-align:center}}
table{{border-collapse:collapse;width:100%}}.spec th,.spec td{{border-bottom:.5pt solid #cfcbc2;padding:1.5mm 1mm;text-align:left;vertical-align:top}}
.spec th{{font:7.5pt NHT;letter-spacing:.07em;color:#555;width:30mm;font-weight:normal}}.spec.mat th{{font:9pt NHT;color:#111;letter-spacing:0;width:24mm}}
.pom th{{font:7.5pt NHD;letter-spacing:.05em;color:#555;text-align:left;border-bottom:1.2pt solid #000;padding:1.6mm 1mm}}
.pom td{{border-bottom:.5pt solid #ddd9cf;padding:1.35mm 1mm;font-size:8.5pt}}.pom .m{{background:#F4F2EC;font-family:NHD}}
.n{{display:inline-block;width:5mm;height:5mm;border-radius:50%;background:#000;color:#fff;font:6.5pt/5mm NHD;text-align:center}}
.diag{{flex:1;min-width:0}}.diag .fl{{height:88mm}}.fl{{width:100%;display:block}}.how th{{width:8mm}}.how td,.how th{{padding:1.1mm 1mm;font-size:8pt}}.note{{font-size:7.5pt;color:#555;margin-top:2.5mm}}
.details{{flex:1}}.details figure{{margin:0 0 3mm}}.details > figure .fl{{height:68mm}}.details .two .fl{{height:44mm}}.details .two{{display:flex;gap:6mm}}.details .two figure{{flex:1}}
.art{{width:46mm;flex:none}}.mono{{position:relative;background:#F4F2EC;padding:5mm;text-align:center}}.mono img{{height:40mm}}.mono .h{{display:block;white-space:nowrap;font:8pt NHD;margin-top:2mm}}.mono.word{{padding:9mm 3mm}}.mono.word img{{width:100%;height:auto}}
.badge{{background:#F4F2EC;padding:5mm 2mm}}.badge img{{width:100%}}.diag2{{flex:1;min-width:0}}
.labels{{flex:1;display:flex;gap:12mm;align-items:flex-start}}.labels figure{{margin:0}}
.tag{{width:50mm;height:30mm;border:.6pt solid #000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3mm}}.tag img{{width:36mm}}.tag b{{font:9pt NHD}}
.care{{width:30mm;height:70mm;background:#111;color:#fff;font-size:4.6pt;line-height:1.45;text-align:center;padding:3mm 2mm}}.care b{{font:5.2pt NHD}}.care i{{display:block;border-top:.4pt dashed #777;margin:1.6mm 0}}
.chk th{{font:7.5pt NHD;letter-spacing:.05em;color:#555;text-align:left;border-bottom:1.2pt solid #000;padding:2mm 1mm}}.chk td{{border-bottom:.5pt solid #cfcbc2;padding:2.6mm 1mm}}
.box{{display:inline-block;width:3.6mm;height:3.6mm;border:.8pt solid #000}}.sign td{{height:9mm}}'''

html = f"<!doctype html><html><head><meta charset=utf-8><title>IYH-P01 REV15</title><style>{css}</style></head><body>" + \
  "".join(page(i+1, s, b) for i, (s, b) in enumerate([("OVERVIEW",p1),("MEASUREMENTS",p2),("MATERIALS & CONSTRUCTION",p3),("MONOGRAM",p4),("WORDMARK",pw),("HEM BADGE",p5),("LABELS",p6),("APPROVAL",p7)])) + "</body></html>"
open(sys.argv[1], "w").write(html)
