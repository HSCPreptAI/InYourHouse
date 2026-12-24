# REV15 flats: drop shoulder (M shoulder 58 cm, sleeve 23 cm, armhole 26.5 cm), monogram 75 mm, wordmark 70 mm
import re, sys
SRC, ART, OUT = sys.argv[1], sys.argv[2], sys.argv[3]   # REV10 artwork, REV14 artwork (art files), output dir
front = open(f"{SRC}/flat_front.svg").read(); back = open(f"{SRC}/flat_back.svg").read()
CX = 332
hps = (386, 36); sh = (CX + 29*6, 36 + (29*6 - 54) * 24/108)   # 58 cm shoulder, same slope
ua = (507.5, 210 + 9); hemp = (507.5, 456)                        # armhole +1.5 cm
d = (0.837, 0.546); p = (-0.546, 0.837)
top = (sh[0]+138*d[0], sh[1]+138*d[1])                            # sleeve 23 cm
bot = (top[0]+117*p[0], top[1]+117*p[1])                          # cuff opening 19.5 cm
itop = (top[0]-15*d[0], top[1]-15*d[1]); ibot = (bot[0]-15*d[0], bot[1]-15*d[1])
mx = lambda q: (2*CX-q[0], q[1]); f = lambda q: f"{q[0]:.1f},{q[1]:.1f}"
right = [hps, sh, top, bot, ua, hemp]; left = [mx(q) for q in reversed(right)]
outline = f'<path d="M{" L".join(f(q) for q in right+left)} Z" fill="#F4F2EC" stroke="#000" stroke-width="1.6" stroke-linejoin="round"/>'
def cuff(a,b,c,e):
    s = f'<path d="M{f(a)} L{f(c)} L{f(e)} L{f(b)} Z" fill="#F4F2EC" stroke="#000" stroke-width="1.2"/>'
    for k in range(1,24):
        t = k/24
        s += f'<line x1="{a[0]+(b[0]-a[0])*t:.1f}" y1="{a[1]+(b[1]-a[1])*t:.1f}" x2="{c[0]+(e[0]-c[0])*t:.1f}" y2="{c[1]+(e[1]-c[1])*t:.1f}" stroke="#9b968a" stroke-width=".6"/>'
    return s
cuffs = cuff(itop, ibot, top, bot) + cuff(mx(itop), mx(ibot), mx(top), mx(bot))
arm = (f'<path d="M{f(sh)} Q{sh[0]-8:.1f},{(sh[1]+ua[1])/2:.1f} {f(ua)}" fill="none" stroke="#000" stroke-width="1"/>'
       f'<path d="M{f(mx(sh))} Q{2*CX-sh[0]+8:.1f},{(sh[1]+ua[1])/2:.1f} {f(mx(ua))}" fill="none" stroke="#000" stroke-width="1"/>')
hem = ''.join(f'<line x1="156.5" y1="{y}" x2="507.5" y2="{y}" stroke="#9b968a" stroke-width=".8" stroke-dasharray="3 2"/>' for y in (441.6, 444.0))
fparts = front[front.index('<path d="M278.0,36.0 Q332.0,51.0'):front.index('<g transform="translate(382.36')]
bparts = back[back.index('<path d="M273.2,26.4'):back.rindex('</svg>')]
head = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 664 504" width="664" height="504">'
body = outline + cuffs + arm + hem
def inner(fn, pre, x, y, w, h):
    s = open(f"{ART}/{fn}").read()
    s = re.sub(r'<\?xml[^>]*>\s*', '', s)
    s = re.sub(r'id="([^"]+)"', lambda m: f'id="{pre}{m.group(1)}"', s)
    s = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pre}{m.group(1)})', s)
    s = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pre}{m.group(1)}"', s)
    s = re.sub(r'width="[\d.]+mm" height="[\d.]+mm"', f'x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"', s, count=1)
    return s
k = 0.6; cx, cy = 110, 235
MH, WW = 75, 70
mw, mh = MH*0.8018*k, MH*k; ww, wh = WW*k, WW*0.2320*k
mono = inner("art_monogram_camo.svg", "mo", CX+cx*k-mw/2, 36+cy*k-mh/2, mw, mh)
word = inner("art_chest_wordmark_camo.svg", "wo", CX-cx*k-ww/2, 36+cy*k-wh/2, ww, wh)
badge = inner("art_hem_badge.svg", "ba", 156.5+50*k, 456-40*k-25*k, 50*k, 25*k)
open(f"{OUT}/_flat_front_plain.svg","w").write(head + body + fparts + '</svg>')
open(f"{OUT}/flat_back.svg","w").write(head + body + bparts + '</svg>')
open(f"{OUT}/flat_front.svg","w").write(head + body + fparts + mono + word + badge + '</svg>')
print("sh", f(sh), "top", f(top), "bot", f(bot), "ua", f(ua))
