const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;i<=7;i++){await p.goto('file://'+process.cwd()+'/carousel_c12.html?s='+i);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
await p.screenshot({path:`out/NM_C12_${i}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
