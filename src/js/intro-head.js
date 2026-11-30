/* play on a fresh visit or a refresh; skip when the visitor arrives from another page of the site
   (inner pages leave a short-lived note when one of their links is clicked) */
(function(){try{var d=document.documentElement,n=(performance.getEntriesByType('navigation')[0]||{}).type,v=0;
 try{v=+(sessionStorage.getItem('dbnav')||0);sessionStorage.removeItem('dbnav')}catch(e){}
 try{var m=/^dbnav:(\d+)$/.exec(window.name||'');if(m){v=Math.max(v,+m[1]);window.name=''}}catch(e){}
 var inner=(v&&Date.now()-v<20000)||n==='back_forward';
 if(/[?&#]intro/.test(location.href))inner=false;
 if(inner||matchMedia('(prefers-reduced-motion: reduce)').matches){d.classList.add('nointro');return}
 var stop=function(e){if(!d.classList.contains('introdone')){e.preventDefault();e.stopImmediatePropagation()}};
 ['wheel','touchmove','keydown'].forEach(function(t){addEventListener(t,stop,{capture:true,passive:false})});
 if('scrollRestoration' in history)history.scrollRestoration='manual';scrollTo(0,0);
 setTimeout(function(){d.classList.add('introdone')},3750);
}catch(e){document.documentElement.classList.add('nointro')}})();
