const { chromium } = require('playwright'); const path=require('path');
const S=[['2026-12-16-story','امبارح بالريل','نفس الإعلان<br>بلغتين.<br><span class="t">وحدة أرخص بـ37%</span>','جرّبت إعلانك بنسختين؟'],
['2026-12-18-story','نشرة NMD #4','53 محادثة<br>بـ<span class="t">5 أيام</span>','من 6 إعلانات، 2 ما جابوا ولا محادثة.<br>ولهيك منجرّب أكثر من واحد.'],
['2026-12-20-story','ملف 004 · الليلة 18:30','9 من 10<br>قلبوا ريل إلنا<br>بأول <span class="t">3 ثواني</span>','أول ثانية بريلك:<br>عنك ولا عن زبونك؟']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [d,t,h,s] of S){await p.goto('file://'+path.resolve('story.html')+'?'+new URLSearchParams({t,h,s}));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
require('fs').mkdirSync('../../posts/'+d,{recursive:true});await p.screenshot({path:'../../posts/'+d+'/story.jpg',type:'jpeg',quality:90});}
await b.close();})();
