// node png.js in.html out.png scale transparent
const {chromium}=require('playwright');(async()=>{const [,,i,o,s]=process.argv;const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:+s});await p.goto('file://'+i);await p.waitForTimeout(500);const e=await p.$(s>2.5?'svg':'body');await e.screenshot({path:o,omitBackground:true});await b.close()})()
