(function(){var d=document.documentElement,it=document.getElementById('intro');if(!it||d.classList.contains('nointro'))return;
 var n=document.getElementById('inum'),t0=performance.now();
 (function step(now){var u=Math.min(1,(now-t0-100)/2500);u=u<0?0:u;var e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2;n.textContent=String(Math.round(e*100)).padStart(3,'0');if(u<1)requestAnimationFrame(step)})(t0);
 it.addEventListener('click',function(){it.classList.add('skip');setTimeout(function(){d.classList.add('introdone')},350)});
})();
