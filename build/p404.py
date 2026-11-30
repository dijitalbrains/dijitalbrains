from common import *
CSS = r'''
#rail{display:none}
.nf{position:relative;height:240svh;background:#fff}
.nf .stage{position:sticky;top:0;height:100svh;overflow:hidden;
 background:radial-gradient(60% 50% at 50% 42%,rgba(38,169,220,.07),transparent 70%),radial-gradient(40% 40% at 80% 80%,rgba(180,204,48,.08),transparent 70%),#fff}
.nf .stage:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(10,40,80,.13) 1px,transparent 1.3px);background-size:24px 24px;-webkit-mask-image:radial-gradient(70% 60% at 50% 45%,#000,transparent);mask-image:radial-gradient(70% 60% at 50% 45%,#000,transparent)}
#nfc{position:absolute;inset:0;width:100%;height:100%}
.nf .txt{position:absolute;left:0;right:0;bottom:max(34px,5svh);z-index:3;pointer-events:none}
.nf .txt a{pointer-events:auto}
.nf h1{font-size:clamp(40px,11.2vw,58px);letter-spacing:-.045em}
.nf .btn{margin-top:24px}
.chip{display:inline-flex;align-items:center;gap:9px;margin-bottom:16px;padding:7px 13px 7px 11px;border-radius:999px;border:1px solid var(--line2);background:rgba(255,255,255,.8);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);font-size:13px;font-weight:600;color:var(--mute)}
.chip i{width:8px;height:8px;border-radius:50%;background:#E2574C;box-shadow:0 0 0 4px rgba(226,87,76,.15);transition:all .5s}
.chip .b{display:none}
.stage.done .chip i{background:var(--green);box-shadow:0 0 0 4px rgba(104,160,66,.18)}
.stage.done .chip .a{display:none}.stage.done .chip .b{display:inline}
.hint{position:absolute;left:50%;top:calc(50% + min(24vw,150px));transform:translateX(-50%);z-index:3;display:flex;align-items:center;gap:10px;font-size:13.5px;font-weight:500;color:var(--mute);white-space:nowrap;transition:opacity .6s}
.hint svg{width:18px;height:26px}
.hint .wh{animation:wh 1.6s ease-in-out infinite}
@keyframes wh{0%{transform:translateY(0);opacity:1}70%{transform:translateY(5px);opacity:0}100%{opacity:0}}
.hint .t2{display:none}
@media (pointer:coarse){.hint .t1{display:none}.hint .t2{display:inline}}
.stage.done .hint,.stage.p .hint{opacity:0}
.nf .spk2{top:auto;bottom:16svh}
@media (min-width:861px){
 .nf{height:260svh}
 .nf h1{font-size:clamp(52px,5.4vw,88px)}
 .nf .txt{bottom:max(48px,8svh)}
 .hint{left:auto;right:48px;top:auto;bottom:max(60px,9svh);transform:none}
 .nf .spk2{bottom:9svh}
}
'''
BODY = f'''<section class="nf" id="nf" aria-label="Page not found">
 <div class="stage" id="stage">
  <canvas id="nfc" aria-hidden="true"></canvas>
  <div class="hint" aria-hidden="true"><svg viewBox="0 0 18 26" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="1" width="16" height="24" rx="8"/><path class="wh" d="M9 6v4" stroke-linecap="round"/></svg><span class="t1">Scroll to reconnect the signal</span><span class="t2">Swipe up to reconnect the signal</span></div>
  <div class="txt"><div class="cont">
   <span class="chip" aria-live="polite"><i></i><span class="a">Signal lost · 404</span><span class="b">Signal restored · 404</span></span>
   <h1 class="t1">This Page Isn't Here<i class="dot">.</i></h1>
   <a class="btn" href="index.html">Back to Home {ARW}</a>
  </div></div>
 </div>
 <div class="cont" style="position:absolute;left:0;right:0;bottom:0;height:0"><span class="spk2" data-end></span></div>
</section>
'''
JS404 = r'''<script>
{
/* 404: the "404" is a mesh of signal points. Scroll pulls the scattered points home left to right;
   the pointer (mouse or finger) pushes them aside and probes nearby points; a click or tap sends a pulse;
   once restored, small packets run along the traces. */
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const sec=document.getElementById('nf'),st=document.getElementById('stage'),cv=document.getElementById('nfc'),ctx=cv.getContext('2d');
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),ez=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;
let W=0,H=0,dpr=1,S=10,P=[],LK=[],PK=[],G=null,ptr={x:-999,y:-999,on:0,tx:-999,ty:-999,touch:0},pulses=[],prog=RM?1:0,last=performance.now(),ready=false,ptrT=0;
async function build(force){
 const w=st.clientWidth,h=st.clientHeight;if(!force&&w===W&&h===H&&ready)return;W=w;H=h;
 dpr=Math.min(2,devicePixelRatio||1);cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
 try{await document.fonts.load('700 200px "Inter Tight"')}catch(e){}
 const narrow=W<=860,tw=narrow?W*.86:Math.min(W*.6,H*1.25),cy=H*(narrow?.4:.43);
 const o=document.createElement('canvas'),oc=o.getContext('2d');
 let fs=200;oc.font=`700 ${fs}px "Inter Tight",Inter,sans-serif`;fs=fs*tw/oc.measureText('404').width;
 oc.font=`700 ${fs}px "Inter Tight",Inter,sans-serif`;const m=oc.measureText('404');
 const bw=Math.ceil(m.width)+4,bh=Math.ceil(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent)+4;
 o.width=bw;o.height=bh;oc.font=`700 ${fs}px "Inter Tight",Inter,sans-serif`;oc.textBaseline='alphabetic';oc.fillText('404',2,m.actualBoundingBoxAscent+2);
 const img=oc.getImageData(0,0,bw,bh).data,ox=(W-bw)/2,oy=cy-bh/2;
 const cap=narrow?1100:1900;S=Math.max(6,Math.round(bh/(narrow?30:40)));
 let pts;for(;;){pts=[];for(let y=S/2;y<bh;y+=S)for(let x=S/2;x<bw;x+=S)if(img[((y|0)*bw+(x|0))*4+3]>140)pts.push([x,y]);if(pts.length<=cap)break;S++}
 const idx=new Map();P=pts.map(([x,y],i)=>{idx.set(Math.round(x/S)+','+Math.round(y/S),i);const hx=ox+x,hy=oy+y;
  return {hx,hy,sx:Math.random()*W,sy:Math.random()*H*.92,ph:Math.random()*6.28,ord:clamp((hx-ox)/bw*.9+Math.random()*.1),dx:0,dy:0,vx:0,vy:0,x:hx,y:hy,a:0,pad:Math.random()<.055,nb:[]}});
 LK=[];P.forEach((p,i)=>{const gx=Math.round((p.hx-ox)/S),gy=Math.round((p.hy-oy)/S);[[1,0],[0,1]].forEach(([a,b])=>{const j=idx.get((gx+a)+','+(gy+b));if(j!==undefined){LK.push(i,j);p.nb.push(j);P[j].nb.push(i)}})});
 G=ctx.createLinearGradient(ox,0,ox+bw,0);G.addColorStop(0,'#26A9DC');G.addColorStop(.35,'#1E86C4');G.addColorStop(.7,'#68A042');G.addColorStop(1,'#B4CC30');
 PK=[];ready=true;if(RM)draw(0)}
window.pageBuild=()=>build(false);
/* pointer: mouse and finger */
const setP=(x,y,tc)=>{ptr.touch=tc;const r=st.getBoundingClientRect();ptr.tx=x-r.left;ptr.ty=y-r.top;if(ptr.on<.01){ptr.x=ptr.tx;ptr.y=ptr.ty}ptr.on=1;ptrT=performance.now()};
st.addEventListener('pointermove',e=>{if(e.pointerType==='mouse')setP(e.clientX,e.clientY,0)});
st.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')ptrT=0});
st.addEventListener('touchstart',e=>{const t=e.touches[0];setP(t.clientX,t.clientY,1)},{passive:true});
st.addEventListener('touchmove',e=>{const t=e.touches[0];setP(t.clientX,t.clientY)},{passive:true});
st.addEventListener('click',e=>{if(e.target.closest('a'))return;const r=st.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;pulses.push({x,y,t:performance.now()});
 P.forEach(p=>{const ddx=p.x-x,ddy=p.y-y,d=Math.hypot(ddx,ddy)||1;if(d<260){const f=(1-d/260)*26;p.vx+=ddx/d*f;p.vy+=ddy/d*f}})});
function spawn(){const c=P.filter(p=>p.nb.length>1);if(!c.length)return;const s=P.indexOf(c[Math.random()*c.length|0]);PK.push({i:s,j:P[s].nb[0],prev:-1,t:0,tr:[],life:120+Math.random()*160})}
function draw(now){
 const dt=Math.min(40,now-last)/16.67;last=now;if(!ready||!W)return;
 const R=sec.getBoundingClientRect(),vh=innerHeight;
 if(R.bottom<-50||R.top>vh+50)return;
 const target=RM?1:clamp(-R.top/(R.height-vh));prog+=(target-prog)*Math.min(1,.12*dt);
 const q=clamp((prog-.04)/.62);st.classList.toggle('done',q>=.999);st.classList.toggle('p',prog>.03);
 if(ptr.touch?performance.now()-ptrT>900:ptrT===0)ptr.on=Math.max(0,ptr.on-.06*dt);
 ptr.x+=(ptr.tx-ptr.x)*.35;ptr.y+=(ptr.ty-ptr.y)*.35;
 const RAD=W<=860?90:130,t=now*.001;
 ctx.clearRect(0,0,W,H);
 for(const p of P){
  p.a=RM?1:ez(clamp((q-p.ord*.6)/.4));
  const sx=p.sx+Math.sin(t*.7+p.ph)*18,sy=p.sy+Math.cos(t*.55+p.ph)*14;
  const bx=sx+(p.hx-sx)*p.a,by=sy+(p.hy-sy)*p.a;
  if(!RM){if(ptr.on>0){const ddx=bx+p.dx-ptr.x,ddy=by+p.dy-ptr.y,d2=ddx*ddx+ddy*ddy;if(d2<RAD*RAD){const d=Math.sqrt(d2)||1,f=Math.pow(1-d/RAD,2)*2.2*ptr.on;p.vx+=ddx/d*f*dt;p.vy+=ddy/d*f*dt}}
   p.vx+=-p.dx*.055*dt;p.vy+=-p.dy*.055*dt;p.vx*=Math.pow(.86,dt);p.vy*=Math.pow(.86,dt);p.dx+=p.vx*dt;p.dy+=p.vy*dt}
  p.x=bx+p.dx;p.y=by+p.dy}
 /* traces */
 const lim=S*2.4;ctx.lineWidth=1;ctx.strokeStyle=G;ctx.globalAlpha=.3;ctx.beginPath();
 for(let k=0;k<LK.length;k+=2){const a=P[LK[k]],b=P[LK[k+1]];if(a.a<.97||b.a<.97)continue;const lx=b.x-a.x,ly=b.y-a.y;if(lx*lx+ly*ly>lim*lim)continue;ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y)}
 ctx.stroke();ctx.globalAlpha=1;
 /* points: settled in brand gradient, travelling ones in lime with a short trail */
 const r=Math.max(1.4,S*.17);ctx.fillStyle=G;ctx.beginPath();
 for(const p of P)if(p.a>=.97&&!p.pad){ctx.moveTo(p.x+r,p.y);ctx.arc(p.x,p.y,r,0,6.283)}ctx.fill();
 ctx.strokeStyle='rgba(180,204,48,.32)';ctx.lineWidth=r*.9;ctx.lineCap='round';ctx.beginPath();
 for(const p of P)if(p.a>.01&&p.a<.97){const k=(1-p.a)*.9;ctx.moveTo(p.x,p.y);ctx.lineTo(p.x+(p.sx-p.hx)*k*.025,p.y+(p.sy-p.hy)*k*.025)}ctx.stroke();
 ctx.fillStyle='rgba(30,134,196,.38)';ctx.beginPath();for(const p of P)if(p.a<=.01){ctx.moveTo(p.x+r,p.y);ctx.arc(p.x,p.y,r,0,6.283)}ctx.fill();
 ctx.fillStyle='#B4CC30';ctx.beginPath();for(const p of P)if(p.a>.01&&p.a<.97){ctx.moveTo(p.x+r*1.1,p.y);ctx.arc(p.x,p.y,r*1.1,0,6.283)}ctx.fill();
 /* ring pads, like the logo */
 const pr=Math.max(3.2,S*.42);ctx.lineWidth=1.6;ctx.strokeStyle=G;ctx.fillStyle='#fff';ctx.beginPath();
 for(const p of P)if(p.pad&&p.a>=.97){ctx.moveTo(p.x+pr,p.y);ctx.arc(p.x,p.y,pr,0,6.283)}ctx.fill();ctx.stroke();
 /* packets */
 if(q>=.999&&!RM){if(PK.length<(W<=860?4:7)&&Math.random()<.05*dt)spawn();
  for(let n=PK.length-1;n>=0;n--){const k=PK[n];k.t+=.16*dt;k.life-=dt;
   if(k.t>=1){k.t=0;const nb=P[k.j].nb.filter(v=>v!==k.i);k.prev=k.i;k.i=k.j;k.j=nb.length?nb[Math.random()*nb.length|0]:k.prev}
   const a=P[k.i],b=P[k.j],x=a.x+(b.x-a.x)*k.t,y=a.y+(b.y-a.y)*k.t;k.tr.unshift([x,y]);k.tr.length=Math.min(k.tr.length,10);
   if(k.life<=0&&k.tr.length){k.tr.pop();k.tr.pop();if(!k.tr.length){PK.splice(n,1);continue}}
   ctx.strokeStyle='rgba(180,204,48,.85)';ctx.lineWidth=2.4;ctx.beginPath();k.tr.forEach(([u,v],m)=>m?ctx.lineTo(u,v):ctx.moveTo(u,v));ctx.stroke();
   const g=ctx.createRadialGradient(x,y,0,x,y,12);g.addColorStop(0,'rgba(180,204,48,.7)');g.addColorStop(1,'rgba(180,204,48,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,y,12,0,6.283);ctx.fill();
   ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(x,y,2.4,0,6.283);ctx.fill()}}
 else PK.length=0;
 /* probe: the pointer reaches out to the nearest points */
 if(ptr.on>.02&&!RM){const near=[];for(const p of P){const d=Math.hypot(p.x-ptr.x,p.y-ptr.y);if(d<RAD*1.25)near.push([d,p])}
  near.sort((a,b)=>a[0]-b[0]);ctx.lineWidth=1;near.slice(0,12).forEach(([d,p])=>{ctx.strokeStyle=`rgba(38,169,220,${(1-d/(RAD*1.25))*.7*ptr.on})`;ctx.beginPath();ctx.moveTo(ptr.x,ptr.y);ctx.lineTo(p.x,p.y);ctx.stroke()});
  const g=ctx.createRadialGradient(ptr.x,ptr.y,0,ptr.x,ptr.y,34);g.addColorStop(0,`rgba(38,169,220,${.35*ptr.on})`);g.addColorStop(1,'rgba(38,169,220,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(ptr.x,ptr.y,34,0,6.283);ctx.fill();
  ctx.globalAlpha=ptr.on;ctx.fillStyle='#fff';ctx.strokeStyle='#26A9DC';ctx.lineWidth=2.4;ctx.beginPath();ctx.arc(ptr.x,ptr.y,5,0,6.283);ctx.fill();ctx.stroke();ctx.globalAlpha=1}
 /* pulses */
 pulses=pulses.filter(u=>{const k=(now-u.t)/900;if(k>=1)return false;ctx.strokeStyle=`rgba(104,160,66,${(1-k)*.6})`;ctx.lineWidth=2;ctx.beginPath();ctx.arc(u.x,u.y,20+k*240,0,6.283);ctx.stroke();return true});
}
function loop(now){draw(now);if(!RM)requestAnimationFrame(loop)}
(document.fonts?document.fonts.ready:Promise.resolve()).then(()=>build(true).then(()=>requestAnimationFrame(loop)));
}
</script>
'''
# the 404 is served for any unknown address (e.g. /old/path), so its links resolve from the site root
html = page("Page not found — Dijital Brains","This page isn't here.","",CSS,BODY,JS404).replace('<head>\n', '<head>\n<base href="/">\n', 1)
open(DIST / '404.html','w').write(html)
print('404 ok')
