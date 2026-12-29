S=/tmp/claude-0/s/171011867536/scratchpad;cd /home/user/InYourHouse/tee/IYH-T01_REV01/_build
python3 build.py $S/t.html $S/ta.html && node pdf.js $S/t.html $PWD/../IYH-T01-AK47-Tee-REV01.pdf && node $S/pdfa3.js $S/ta.html $PWD/../IYH-T01-AK47-Tee-REV01-Actual-Size.pdf
rm -rf __pycache__ /home/user/InYourHouse/bag/IYH-B01_REV01/_build/__pycache__;cd ..;pdfinfo IYH-T01-AK47-Tee-REV01.pdf|grep Pages;pdfinfo IYH-T01-AK47-Tee-REV01-Actual-Size.pdf|grep Page
rm -f $S/tt*;pdftoppm -r 90 -png IYH-T01-AK47-Tee-REV01.pdf $S/tt;pdftoppm -r 63.6 -png IYH-T01-AK47-Tee-REV01-Actual-Size.pdf $S/tta
python3 - <<'P'
from PIL import Image;import glob
S="/tmp/claude-0/s/171011867536/scratchpad/"
I=[Image.open(f).convert('RGB') for f in sorted(glob.glob(S+'tt-*.png'))+glob.glob(S+'tta*.png')]
w,h=I[0].size
for n,s in(('t1',I[:4]),('t2',I[4:8])):
    o=Image.new('RGB',(w*2+6,h*2+6),'grey')
    for k,i in enumerate(s): o.paste(i,(k%2*(w+6),k//2*(h+6)))
    o.save(S+n+'.png')
P
