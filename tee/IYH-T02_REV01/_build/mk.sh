S=/tmp/claude-0/s/171011867536/scratchpad;cd /home/user/InYourHouse/tee/IYH-T02_REV01/_build;O=$PWD/..;P=$O/IYH-T02-Photo-Box-Logo-Tee-REV01
python3 build.py $S/p.html $S/pa.html $S/pp.html $S/pm.html || exit 1
node pdf.js $S/p.html $P.pdf & node $S/pdfa3p.js $S/pa.html $P-Actual-Size.pdf & node png.js $S/pp.html $O/artwork/art_front_print_300dpi.png 3.125 & node png.js $S/pm.html $O/IYH-T02-Mockup.png 2 & wait
rm -rf __pycache__
pdfinfo $P.pdf|grep -E "Pages|size";pdfinfo $P-Actual-Size.pdf|grep -E "Page|size"
rm -f $S/pq*;pdftoppm -r 80 -png $P.pdf $S/pq & pdftoppm -r 60 -png $P-Actual-Size.pdf $S/pra & wait
python3 - <<'P'
from PIL import Image;import glob
S="/tmp/claude-0/s/171011867536/scratchpad/"
I=[Image.open(f).convert('RGB') for f in sorted(glob.glob(S+'pq-*.png'))]
w,h=I[0].size;o=Image.new('RGB',(w*2+6,h*3+12),'grey')
for k,i in enumerate(I): o.paste(i,(k%2*(w+6),k//2*(h+6)))
o.save(S+'p1.png')
a=Image.open("/home/user/InYourHouse/tee/IYH-T02_REV01/artwork/art_front_print_300dpi.png");print(a.size,a.mode,[round(v/300*25.4,1) for v in a.size],a.getpixel((5,a.size[1]-5)))
P
