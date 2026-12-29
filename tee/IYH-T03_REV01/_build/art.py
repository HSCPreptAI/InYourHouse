# IYH-T03 monogram tee: reuses the T01 tee flat, CSS and helpers
R="/home/user/InYourHouse/"
s=open(R+"tee/IYH-T01_REV01/_build/build.py").read()
exec(s[:s.index("BKC=(")].replace("IYH-T01_REV01/artwork","IYH-T03_REV01/artwork"))
exec(s[s.index("FV="):s.index("p1=f")].replace("IYH-T01","IYH-T03"))
from draw import WP,WW,WH
N=6
MHB=360;MWB=MHB*BW/BH           # back monogram, mm
def big(x,y,k,ink):
    m=MHB/BH*k;return f'<g transform="translate({x-BX*m:.3f} {y-BY*m:.3f}) scale({m:.6f})"><path d="{MP}" fill="{ink}" fill-rule="evenodd"/></g>'
def wm(cx,cy,w,ink,k=U/10): z=k*w/WW;return f'<g transform="translate({cx-w*k/2:.2f} {cy-WH*z/2:.2f}) scale({z:.5f})"><path d="{WP}" fill="{ink}"/></g>'
BROWN=("#3B2A20","#8d7a6c","#75624f");CREAM="#EFE8DA"
PT=12.5;FW=95;FX,FY=10.5,20    # back print top; front wordmark width mm and centre cm
def blank(back=False): return tee(*BROWN,back=back).replace("#0c0c0c","#2A1D16")
def back(): return blank(True)+big(CX-MWB*U/20,Y0+PT*U,U/10,CREAM)
def front(): return blank()+wm(CX+FX*U,Y0+FY*U,FW,CREAM)
