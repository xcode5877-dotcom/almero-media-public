const { chromium } = require('playwright'); const path=require('path');
const S=[['2027-01-01-story','2027','سنة جديدة.<br>نفس <span class="t">السؤال</span>:','الإعلانات عندك بتجيب محادثات…<br>ولا لايكات؟'],
['2027-01-04-story','امبارح بالريل','9 من 10<br>قلبوا بأول <span class="t">3 ثواني</span>','الناس ما بتوقف عشان اسمك.<br>بتوقف لما تشوف حالها.']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [d,t,h,s] of S){await p.goto('file://'+path.resolve('story.html')+'?'+new URLSearchParams({t,h,s}));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
require('fs').mkdirSync('../../posts/'+d,{recursive:true});await p.screenshot({path:'../../posts/'+d+'/story.jpg',type:'jpeg',quality:90});}
await b.close();})();
