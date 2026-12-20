import re, math, sys
SRC = sys.argv[1]   # REV10 artwork dir
OUT = sys.argv[2]
front = open(f"{SRC}/flat_front.svg").read()
back = open(f"{SRC}/flat_back.svg").read()

def grab_group(s, start_tag):
    i = s.index(start_tag); depth = 0; j = i
    for m in re.finditer(r'<g[\s>]|</g>', s[i:]):
        depth += 1 if m.group(0) != '</g>' else -1
        if depth == 0:
            return s[i:i+m.end()]
mono = grab_group(front, '<g transform="translate(382.36,165.00) scale(0.02321)">')
badge = grab_group(front, '<g transform="translate(185.00,417.14)')
badge = badge.replace('translate(185.00,417.14)', 'translate(189.50,417.14)', 1)

# --- new body geometry, 6 px = 1 cm, size M ---
CX = 332
R = dict(hps=(386,36), sh=(494,60), ua=(507.5,210), hem=(507.5,456))
d = (0.837, 0.546); p = (-0.546, 0.837)
top = (R['sh'][0]+150*d[0], R['sh'][1]+150*d[1])          # sleeve 25 cm
bot = (top[0]+117*p[0], top[1]+117*p[1])                    # cuff opening 19.5 cm flat
itop = (top[0]-15*d[0], top[1]-15*d[1]); ibot = (bot[0]-15*d[0], bot[1]-15*d[1])  # 2.5 cm rib
mx = lambda pt: (2*CX-pt[0], pt[1])
f = lambda pt: f"{pt[0]:.1f},{pt[1]:.1f}"
right = [R['hps'], R['sh'], top, bot, R['ua'], R['hem']]
left = [mx(q) for q in reversed(right)]
outline = f'<path d="M{" L".join(f(q) for q in right+left)} Z" fill="#F4F2EC" stroke="#000" stroke-width="1.6" stroke-linejoin="round"/>'
def cuff(a,b,c,e):  # inner top, inner bot, outer top, outer bot
    s = f'<path d="M{f(a)} L{f(c)} L{f(e)} L{f(b)} Z" fill="#F4F2EC" stroke="#000" stroke-width="1.2"/>'
    for k in range(1,24):
        t = k/24
        s += f'<line x1="{a[0]+(b[0]-a[0])*t:.1f}" y1="{a[1]+(b[1]-a[1])*t:.1f}" x2="{c[0]+(e[0]-c[0])*t:.1f}" y2="{c[1]+(e[1]-c[1])*t:.1f}" stroke="#9b968a" stroke-width=".6"/>'
    return s
cuffs = cuff(itop, ibot, top, bot) + cuff(mx(itop), mx(ibot), mx(top), mx(bot))
arm = (f'<path d="M494,60 Q487,140 507.5,210" fill="none" stroke="#000" stroke-width="1"/>'
       f'<path d="M170,60 Q177,140 156.5,210" fill="none" stroke="#000" stroke-width="1"/>')
hem = ''.join(f'<line x1="156.5" y1="{y}" x2="507.5" y2="{y}" stroke="#9b968a" stroke-width=".8" stroke-dasharray="3 2"/>' for y in (441.6, 444.0))

# collar/placket parts from REV10 front, back collar from REV10 back
fparts = front[front.index('<path d="M278.0,36.0 Q332.0,51.0'):front.index('<g transform="translate(382.36')]
bparts = back[back.index('<path d="M273.2,26.4'):back.rindex('</svg>')]
head = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 664 504" width="664" height="504">'
body = outline + cuffs + arm + hem
open(f"{OUT}/flat_front.svg","w").write(head + body + fparts + mono + badge + '</svg>')
open(f"{OUT}/flat_back.svg","w").write(head + body + bparts + '</svg>')
open(f"{OUT}/_flat_front_plain.svg","w").write(head + body + fparts + '</svg>')
print("cuff pts", f(top), f(bot), f(itop), f(ibot))
