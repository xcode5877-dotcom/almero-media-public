// مؤشر ماوس + عدّادات. CUR = [[t,x,y,click], ...]  COUNT = [[id, from, to, t0, dur, fmt]]
(function(){
  const c=document.createElement('div');c.className='cursor';c.innerHTML='<svg viewBox="0 0 24 24"><path d="M3 2l7 19 2.6-7.6L20 11z" fill="#fff" stroke="#0B1218" stroke-width="1.4" stroke-linejoin="round"/></svg>';
  const r=document.createElement('div');r.className='ring';
  document.body.append(c,r);
  const ease=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
  window.fxT=function(t){
    const P=window.CUR||[];
    if(!P.length||t<P[0][0]||t>P[P.length-1][0]+0.6){c.style.display='none';r.style.opacity=0;}
    else{
      let i=0;while(i<P.length-1&&t>P[i+1][0])i++;
      const a=P[i],b=P[Math.min(i+1,P.length-1)];
      c.style.display=(b[0]-a[0]>2.5&&t>a[0]+.6)?'none':'block';
      const k=b[0]>a[0]?ease(Math.min(Math.max((t-a[0])/(b[0]-a[0]),0),1)):0;
      const x=a[1]+(b[1]-a[1])*k,y=a[2]+(b[2]-a[2])*k;
      c.style.left=x+'px';c.style.top=y+'px';
      let ro=0;
      P.forEach(p=>{if(p[3]&&t>=p[0]&&t<p[0]+.5){const q=(t-p[0])/.5;r.style.left=p[1]+'px';r.style.top=p[2]+'px';r.style.transform=`translate(-50%,-50%) scale(${.3+1.3*q})`;ro=.9*(1-q);c.style.transform=`scale(${q<.3?.85:1})`;}});
      r.style.opacity=ro;
    }
    (window.COUNT||[]).forEach(([id,f,to,t0,d,fmt])=>{
      const el=document.getElementById(id);if(!el)return;
      const k=Math.min(Math.max((t-t0)/d,0),1),e=1-Math.pow(1-k,3),v=f+(to-f)*e;
      el.textContent=fmt?fmt(v):Math.round(v).toLocaleString('en-US');
    });
  };
})();
