const { chromium } = require('playwright'); const path=require('path');
const S=[['2026-12-26-story','نشرة NMD #5','115 محادثة<br>بـ<span class="t">10 أيام</span>','حملة رمضان نزلت 16/12 وجابت 33 محادثة.<br>زبونك بيفكّر برمضان من هلّق.']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [d,t,h,s] of S){await p.goto('file://'+path.resolve('story.html')+'?'+new URLSearchParams({t,h,s}));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
require('fs').mkdirSync('../../posts/'+d,{recursive:true});await p.screenshot({path:'../../posts/'+d+'/story.jpg',type:'jpeg',quality:90});}
await b.close();})();
