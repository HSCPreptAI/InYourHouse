const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const b64=f=>fs.readFileSync(path.join(__dirname,f)).toString('base64');
const font=b64('../../../assets/NeueHaasDisplay-Mediu.woff2');
// crop box in source pixels: x,y,width (4:5)
const ads=[['CAP_CAFE_Side','side.jpg',1206,170,400,840],['CAP_CAFE_Sip','sip.jpg',1206,330,345,720],['CAP_CAFE_Arms','arms.jpg',1183,200,375,800]];
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1350}});
for(const [n,f,W,x,y,w] of ads){const s=1080/w;
await p.setContent(`<style>@font-face{font-family:N;src:url(data:font/woff2;base64,${font})}body{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative}
img{position:absolute;width:${W*s}px;left:${-x*s}px;top:${-y*s}px}
.g{position:absolute;inset:auto 0 0;height:300px;background:linear-gradient(transparent,rgba(0,0,0,.5))}
.t{position:absolute;left:56px;right:56px;bottom:48px;display:flex;justify-content:space-between;font:42px/1 N;color:#fff;letter-spacing:-.5px}</style>
<img src="data:image/jpeg;base64,${b64(f)}"><div class=g></div><div class=t><span>AMUR CAP</span><span>$75</span></div>`);
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:path.join(__dirname,'..',n+'.png')});}
await br.close()})();
