const SC=[...document.querySelectorAll('.scene')].map(e=>[e,+e.dataset.a,+e.dataset.b]);
const CT=SC[SC.length-1][1];
const ease=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
const clamp=x=>Math.min(Math.max(x,0),1);
const GL=document.getElementById('gl'), FR=document.getElementById('fr');
window.cues=function(){const c=[];SC.forEach(([el,a],i)=>{if(i>0)c.push([a,i===SC.length-1?'end':'whoosh']);
 el.querySelectorAll('.it').forEach(x=>c.push([a+(+x.dataset.at),x.classList.contains('chk')?'tick':'pop']))});return c;};
window.render=function(t){
 for(const [el,a,b] of SC){
  const inP=a===0?1:ease((t-a)/0.45), outP=b>90?1:clamp((b-t)/0.25);
  el.style.opacity=(t<a||t>b)?0:Math.min(inP,outP);
  el.style.transform=`translateY(${(1-inP)*60}px)`;
  el.querySelectorAll('.it').forEach(x=>{const k=ease((t-a-(+x.dataset.at))/0.4);x.style.opacity=k;x.style.transform=`translateY(${(1-k)*36}px)`;
   if(x.classList.contains('chk')){x.classList.toggle('on',t-a-(+x.dataset.at)>0.35);x.querySelector('.bx').textContent=(t-a-(+x.dataset.at)>0.35)?'✓':''}});
 }
 // signature: gold line draws across at each scene change, sits under the logo
 let last=0;for(const [el,a] of SC){if(t>=a)last=a;}
 const k=ease((t-last)/0.6); GL.style.top='300px'; GL.style.transform=`scaleX(${t<CT?k:0})`;
 FR.style.opacity=t>CT?0:0; 
 document.getElementById('foot').style.opacity=t<CT?1:0;
 document.getElementById('top').style.opacity=t<CT?1:0;
 if(t>=CT){const p=ease((t-CT)/1.2);FR.style.opacity=1;FR.style.clipPath=`inset(0 ${100-p*100}% 0 0)`;
  const s=1+0.03*Math.sin((t-CT)*4);document.querySelector('.btn').style.transform=`scale(${s})`;}
};
render(0);
