const {chromium}=require('playwright');const [,,f,...ts]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/'+f);await p.evaluate(()=>document.fonts.ready);
for(const t of ts){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`peek_${f}_${t}.jpg`,type:'jpeg',quality:70});}
const c=await p.evaluate(()=>cues());require('fs').writeFileSync(f+'.cues.json',JSON.stringify(c));await b.close();})();
