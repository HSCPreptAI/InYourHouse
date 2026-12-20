import re, sys
ART = sys.argv[1]; BASE = sys.argv[2]; OUT = sys.argv[3]; H = float(sys.argv[4])
def inner(f, pre, x, y, w, h):
    s = open(f"{ART}/{f}").read()
    s = re.sub(r'<\?xml[^>]*>\s*', '', s)
    s = re.sub(r'id="([^"]+)"', lambda m: f'id="{pre}{m.group(1)}"', s)
    s = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pre}{m.group(1)})', s)
    s = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pre}{m.group(1)}"', s)
    s = re.sub(r'width="[\d.]+mm" height="[\d.]+mm"', f'x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"', s, count=1)
    return s
k = 0.6  # px per mm on the flats
cx = {60: 100, 80: 110, 120: 150}.get(int(H), 110); cy = {60: 225, 80: 235, 120: 260}.get(int(H), 235)
mw, mh = H*0.8018*k, H*k
ww, wh = H*k, H*0.2320*k
mono = inner("art_monogram_camo.svg", "mo", 332+cx*k-mw/2, 36+cy*k-mh/2, mw, mh)
word = inner("art_chest_wordmark_camo.svg", "wo", 332-cx*k-ww/2, 36+cy*k-wh/2, ww, wh)
badge = inner("art_hem_badge.svg", "ba", 156.5+50*k, 456-40*k-25*k, 50*k, 25*k)
s = open(BASE).read()
s = s.replace('<svg xmlns="http://www.w3.org/2000/svg"', '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"', 1)
s = s[:s.rindex('</svg>')] + mono + word + badge + '</svg>'
open(OUT, "w").write(s)
