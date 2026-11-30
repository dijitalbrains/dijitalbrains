(function(){const f=document.getElementById('pStory'),p=document.getElementById('sPath'),dot=document.getElementById('sDot');if(!f||!p||!dot)return;
 const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let t0=null;const L=p.getTotalLength();
 (function run(now){if(!RM&&f.classList.contains('in')){if(t0===null)t0=now+2700;const t=(now-t0)/3600;
  if(t>=0){const u=t%1.25;if(u<1){const e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2,q=p.getPointAtLength(L*e);dot.style.opacity=Math.min(1,u*8,(1-u)*8);dot.setAttribute('transform','translate('+q.x+' '+q.y+')')}else dot.style.opacity=0}}
  requestAnimationFrame(run)})(performance.now());
})();
