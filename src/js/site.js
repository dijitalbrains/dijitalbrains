{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
/* menu */
const menu=$('#menu'),drawer=$('#drawer');
menu.addEventListener('click',()=>{const o=drawer.classList.toggle('open');menu.setAttribute('aria-expanded',o)});
$$('#drawer a').forEach(a=>a.addEventListener('click',()=>drawer.classList.remove('open')));
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv').forEach(e=>RM?e.classList.add('in'):io.observe(e));
/* rail: the signal runs down the page, lights a pad per section and branches into what it reaches */
const main=$('main'),rail=$('#rail');let R=null;
function railBuild(){
 const H=main.offsetHeight,narrow=innerWidth<=860;
 const off=e=>{let x=0,y=0,n=e;while(n&&n!==main){x+=n.offsetLeft;y+=n.offsetTop;n=n.offsetParent}return {x,y,w:e.offsetWidth,h:e.offsetHeight}};
 const c=off($('.cont')),rx=c.x+(narrow?22:44);
 const end=$('[data-end]'),ey=off(end).y,nv=document.querySelector('.nav'),y0=Math.max(0,(nv?nv.offsetHeight:70)+22-main.offsetTop);
 const nodes=$$('[data-node]').filter(e=>!(e.dataset.mob!==undefined&&!narrow)).map(e=>{const r=off(e),fs=parseFloat(getComputedStyle(e).fontSize);const y=r.y+(e.dataset.node==='mid'?r.h/2:fs*.55);
  const t=e.dataset.to?$(e.dataset.to):null;let br=null;
  if(t){const tr=off(t),tx=tr.x,j=(tx-rx)>50?14:0,ty=Math.min(tr.y+tr.h-30,Math.max(tr.y+30,y+j)),mx=rx+Math.max(10,(tx-rx)*.4);
   br=ty-y>40?{d:`M${rx} ${ty}H${tx}`,ex:tx,ey:ty,y0:ty}:{d:Math.abs(ty-y)<1?`M${rx} ${y}H${tx}`:`M${rx} ${y}H${mx}L${mx+Math.abs(ty-y)} ${ty}H${tx}`,ex:tx,ey:ty,y0:y}}
  const sec=e.closest('section');const bgc=sec?getComputedStyle(sec).backgroundColor:'';
  return {e,y,br,fill:bgc&&bgc!=='rgba(0, 0, 0, 0)'?bgc:'#fff',c:e.dataset.c||'#68A042',t}});
 rail.setAttribute('viewBox',`0 0 ${main.clientWidth} ${H}`);rail.style.height=H+'px';
 let o=`<defs><linearGradient id="RG" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="${ey}"><stop offset="0" stop-color="#26A9DC"/><stop offset=".3" stop-color="#68A042"/><stop offset=".55" stop-color="#B4CC30"/><stop offset=".8" stop-color="#26A9DC"/><stop offset="1" stop-color="#B4CC30"/></linearGradient><radialGradient id="RH"><stop offset="0" stop-color="#26A9DC" stop-opacity=".55"/><stop offset="1" stop-color="#26A9DC" stop-opacity="0"/></radialGradient></defs>`;
 o+=`<path class="gh" d="M${rx} ${y0}V${ey}"/><path class="gl" id="rgl" d="M${rx} ${y0}V${ey}"/><path class="ln" id="rln" d="M${rx} ${y0}V${ey}"/><circle cx="${rx}" cy="${y0}" r="3.5" fill="#26A9DC"/>`;
 nodes.forEach((n,i)=>{if(n.br)o+=`<path class="bg" d="${n.br.d}"/><path class="br" data-i="${i}" data-y="${n.br.y0}" pathLength="1" d="${n.br.d}"/><circle class="pd" data-i="${i}" data-y="${n.br.y0}" cx="${n.br.ex}" cy="${n.br.ey}" r="6.5" fill="${n.fill}" style="--pc:${n.c}"/>`});
 nodes.forEach((n,i)=>{o+=`<circle class="pd" data-i="${i}" cx="${rx}" cy="${n.y}" r="8" fill="${n.fill}" style="--pc:${n.c}"/>`});
 o+=`<g id="rhd" style="display:none"><circle class="hd1" r="18"/><circle class="hd2" r="4.5"/></g>`;
 rail.innerHTML=o;
 const L=ey-y0;['#rln','#rgl'].forEach(s=>{const p=rail.querySelector(s);p.style.strokeDasharray=L+' '+(L+10)});
 R={rx,ey,y0,L,nodes,end,pads:[...rail.querySelectorAll('.pd')],brs:[...rail.querySelectorAll('.br')],hd:rail.querySelector('#rhd'),ln:rail.querySelector('#rln'),gl:rail.querySelector('#rgl')}}
function railTick(vh){if(!R)return;const top=main.getBoundingClientRect().top,read=RM?R.ey:clamp(vh*.62-top,0,R.ey);
 const d=R.L-Math.max(0,read-R.y0);R.ln.style.strokeDashoffset=d;R.gl.style.strokeDashoffset=d;
 if(read>R.y0&&read<R.ey){R.hd.style.display='';R.hd.setAttribute('transform',`translate(${R.rx} ${read})`)}else R.hd.style.display='none';
 const yy=el=>el.dataset.y?+el.dataset.y:R.nodes[+el.dataset.i].y;
 R.nodes.forEach((n,i)=>{const on=read>=(n.br?n.br.y0:n.y)-2;n.e.classList.toggle('lit',on);n.t&&n.t.classList.toggle('on',on)});
 R.pads.forEach(p=>p.classList.toggle('on',read>=yy(p)-2));R.brs.forEach(b=>b.classList.toggle('on',read>=yy(b)-2));
 R.end.classList.toggle('on',read>=R.ey-1)}
const FT={build(){},tick(){}};
/* note an in-site click so the homepage intro doesn't replay (it plays on a fresh visit or refresh) */
document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a)return;const h=a.getAttribute('href');if(/^(https?:|mailto:|tel:|#)/.test(h))return;const t=Date.now();try{sessionStorage.setItem('dbnav',t)}catch(_){}try{window.name='dbnav:'+t}catch(_){}},true);
/* build + loop */
function buildAll(){railBuild();FT.build();window.pageBuild&&window.pageBuild()}
let bt,lw=innerWidth,lh=innerHeight;addEventListener('resize',()=>{const w=innerWidth,h=innerHeight;if(w===lw&&Math.abs(h-lh)<160&&matchMedia('(pointer:coarse)').matches)return;lw=w;lh=h;clearTimeout(bt);bt=setTimeout(buildAll,150)});
document.fonts&&document.fonts.ready.then(buildAll);addEventListener('load',buildAll);buildAll();
new ResizeObserver(()=>{clearTimeout(bt);bt=setTimeout(buildAll,150)}).observe(main);
let lenis=null;if(!RM&&window.Lenis&&matchMedia('(pointer:fine)').matches)lenis=new Lenis({lerp:.1,smoothWheel:true});
const nav=$('#nav'),darks=$$('[data-dark]');let lastY=0;
function frame(now){if(lenis)lenis.raf(now);const vh=innerHeight,y=scrollY;
 railTick(vh);FT.tick(vh);window.pageTick&&window.pageTick(vh);
 nav.classList.toggle('solid',y>30);if(y>lastY+4&&y>vh*.6&&!drawer.classList.contains('open'))nav.classList.add('hide');else if(y<lastY-4)nav.classList.remove('hide');lastY=y;
 nav.classList.toggle('ondk',darks.some(s=>{const r=s.getBoundingClientRect();return r.top<=36&&r.bottom>36}));
 requestAnimationFrame(frame)}
requestAnimationFrame(frame);
}
