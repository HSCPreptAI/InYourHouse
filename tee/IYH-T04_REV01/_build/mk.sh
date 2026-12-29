S=/tmp/claude-0/s/171011867536/scratchpad;cd /home/user/InYourHouse/tee/IYH-T04_REV01/_build;O=$PWD/..;P=$O/IYH-T04-Scary-Kid-Tee-REV01
python3 build.py $S/m.html $S/ma.html $S/mm.html || exit 1
node pdf.js $S/m.html $P.pdf & node $S/pdfa2.js $S/ma.html $P-Actual-Size.pdf & node png.js $S/mm.html $O/IYH-T04-Mockup.png 2 & wait
rm -rf __pycache__ ../../../bag/IYH-B01_REV01/_build/__pycache__
pdfinfo $P.pdf|grep -E "Pages|Page size";pdfinfo $P-Actual-Size.pdf|grep -E "Page"
rm -f $S/mq*;pdftoppm -r 80 -png $P.pdf $S/mq & pdftoppm -r 40 -png $P-Actual-Size.pdf $S/mra & wait
python3 - <<'P'
from PIL import Image;import glob,pymupdf as f,numpy as np
S="/tmp/claude-0/s/171011867536/scratchpad/"
I=[Image.open(x).convert('RGB') for x in sorted(glob.glob(S+'mq-*.png'))];a=Image.open(glob.glob(S+"mra*.png")[0]).convert("RGB")
w,h=I[0].size;o=Image.new('RGB',(w*2+12+a.width,h*3+12),'grey')
for k,i in enumerate(I): o.paste(i,(k%2*(w+6),k//2*(h+6)))
o.paste(a,(w*2+12,0));o.save(S+'m1.png')
d=f.open("/home/user/InYourHouse/tee/IYH-T04_REV01/IYH-T04-Scary-Kid-Tee-REV01-Actual-Size.pdf")[0].get_pixmap(dpi=200)
q=np.frombuffer(d.samples,np.uint8).reshape(d.height,d.width,d.n)[:,:,:3].min(2)<128;m=lambda v:int(v/25.4*200)
for n,y0,y1,x0,x1 in(("back",38,335,66,415),("front",341,400,66,200),("bar",560.5,564,10,117)):
    s=q[m(y0):m(y1),m(x0):m(x1)];y=np.where(s.any(1))[0];x=np.where(s.any(0))[0];print(n,round((x[-1]-x[0]+1)*25.4/200,1),"x",round((y[-1]-y[0]+1)*25.4/200,1))
P
