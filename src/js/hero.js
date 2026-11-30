/* hero: "Great Ideas. Built Together."
   Ideas start as scattered blocks. Scrolling pulls green blocks in from the left (your idea) and blue ones from the
   right (our engineering); they lock into one stepped structure whose centre column carries both colours, like the
   two halves of the logo. When it is complete the idea block on top lights up and signals keep arriving along the
   floor traces from both sides. Canvas 2D, driven by DBH.asm (0..1) and DBH.fire from the hero scroll scene. */
(function(){
const B=window.DBH,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cv=document.getElementById('brain'),stage=cv.parentElement,anchor=stage.querySelector('.bA'),ctx=cv.getContext('2d');
let W=0,H=0,DPR=1;
function resize(){W=stage.clientWidth;H=stage.clientHeight;DPR=Math.min(2,devicePixelRatio||1);cv.width=Math.round(W*DPR);cv.height=Math.round(H*DPR)}
resize();new ResizeObserver(resize).observe(stage);
const C30=Math.cos(Math.PI/6),clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t;
const eOut=u=>1-Math.pow(1-u,3),eBack=u=>{const c=1.5;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
/* slots: 3x3, 2x2, 1 */
const S=[];for(let k=0;k<3;k++){const n=3-k,o=k*.5;for(let i=0;i<n;i++)for(let j=0;j<n;j++){const I=i+o,J=j+o;S.push({i:I,j:J,k,t:k===2?'idea':I<J-.01?'g':I>J+.01?'b':'c',ph:Math.random()*6.28,rx:Math.random(),ry:Math.random(),fl:0,done:0})}}
S.forEach(c=>c.key=c.i+c.j+c.k*1.001);
const ORD=S.slice().sort((a,b)=>a.k-b.k||Math.abs(a.i-a.j)-Math.abs(b.i-b.j)||(a.i+a.j)-(b.i+b.j));ORD.forEach((c,n)=>c.n=n);
const DRAW=S.slice().sort((a,b)=>a.key-b.key);
const COL={g:['#A6CF4F','#6FA845','#4E8436'],b:['#5CC4EE','#2C9FD6','#1C6EA6'],c:[null,'#6FA845','#1C6EA6'],idea:['#E6F37E','#B4CC30','#8EA626']};
const TR={g:[[[0.7,3],[0.7,4.3],[-0.6,4.3]],[[1.9,3],[1.9,5]]],b:[[[3,0.7],[4.3,0.7],[4.3,-0.6]],[[3,1.9],[5,1.9]]]};
const PK=[];let fireT=0,glow=0,last=performance.now(),mx=0,my=0,tmx=0,tmy=0,asm=0;
addEventListener('pointermove',e=>{tmx=e.clientX/innerWidth*2-1;tmy=e.clientY/innerHeight*2-1});
function poly(pts){ctx.beginPath();ctx.moveTo(pts[0][0],pts[0][1]);for(let q=1;q<pts.length;q++)ctx.lineTo(pts[q][0],pts[q][1]);ctx.closePath()}
function trLen(p){let L=0;for(let q=1;q<p.length;q++)L+=Math.hypot(p[q][0]-p[q-1][0],p[q][1]-p[q-1][1]);return L}
function trAt(p,d){for(let q=1;q<p.length;q++){const l=Math.hypot(p[q][0]-p[q-1][0],p[q][1]-p[q-1][1]);if(d<=l){const u=d/l;return [lerp(p[q-1][0],p[q][0],u),lerp(p[q-1][1],p[q][1],u)]}d-=l}return p[p.length-1]}
function frame(now){
 requestAnimationFrame(frame);
 const r=stage.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight||!W)return;
 const dt=Math.min(50,now-last)/1000;last=now;const t=RM?0:now/1000;
 asm=RM?1:lerp(asm,B.asm,.1);const fire=RM?1:B.fire;
 fireT=clamp(fireT+(fire?dt/0.9:-dt/0.5));glow=lerp(glow,fire?1:0,.06);
 mx=lerp(mx,tmx,.05);my=lerp(my,tmy,.05);
 const a=anchor.getBoundingClientRect(),ax=a.left-r.left+a.width/2,ay=a.top-r.top+a.height/2;
 const s=Math.min(a.width/5.2,a.height/5.4)*(W<=860?.62:.66),c=s*C30,h=s*.5;
 const fl=RM?0:Math.sin(t*1.1)*s*.05*asm;
 const Ox=ax+mx*s*.12,Oy=ay+s*(W<=860?.5:.25)+fl+my*s*.08;
 const iso=(x,y,z,dx=0,dy=0)=>[Ox+(x-y)*c+dx,Oy+(x+y)*h-z*s-s*1.5+dy];
 ctx.setTransform(DPR,0,0,DPR,0,0);ctx.clearRect(0,0,W,H);if(asm<.003&&glow<.003)return;
 /* halo */
 const hg=ctx.createRadialGradient(Ox,Oy-s,0,Ox,Oy-s,s*4.2);hg.addColorStop(0,`rgba(38,169,220,${.22*asm+.08*glow})`);hg.addColorStop(.5,`rgba(104,160,66,${.04+.06*glow})`);hg.addColorStop(1,'rgba(38,169,220,0)');ctx.fillStyle=hg;ctx.fillRect(Ox-s*4.3,Oy-s*5.3,s*8.6,s*8.6);
 /* floor grid */
 ctx.lineWidth=1;ctx.strokeStyle=`rgba(190,215,240,${.1*clamp(asm*2)})`;ctx.beginPath();
 for(let q=-1;q<=5;q++){let p=iso(q,-1,0),p2=iso(q,5,0);ctx.moveTo(...p);ctx.lineTo(...p2);p=iso(-1,q,0);p2=iso(5,q,0);ctx.moveTo(...p);ctx.lineTo(...p2)}ctx.stroke();
 /* floor traces + pads (appear when the structure is complete) */
 const ft=eOut(fireT);
 if(ft>0)for(const side of ['g','b'])for(const tr of TR[side]){const pts=tr.map(([x,y])=>iso(x,y,0)),L=trLen(pts),lim=L*ft;
  ctx.strokeStyle=side==='g'?'rgba(180,204,48,.75)':'rgba(38,169,220,.8)';ctx.lineWidth=2;ctx.lineJoin='round';ctx.lineCap='round';ctx.beginPath();ctx.moveTo(...pts[0]);
  let acc=0;for(let q=1;q<pts.length;q++){const l=Math.hypot(pts[q][0]-pts[q-1][0],pts[q][1]-pts[q-1][1]);if(acc+l<=lim){ctx.lineTo(...pts[q]);acc+=l}else{const u=(lim-acc)/l;ctx.lineTo(lerp(pts[q-1][0],pts[q][0],u),lerp(pts[q-1][1],pts[q][1],u));break}}ctx.stroke();
  if(ft>.95){const e=pts[pts.length-1];ctx.fillStyle='#050B14';ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(e[0],e[1],s*.13,s*.075,0,0,6.283);ctx.fill();ctx.stroke()}}
 /* packets travel in from the pads to the structure */
 if(fireT>=1&&!RM){if(PK.length<4&&Math.random()<dt*1.6){const side=Math.random()<.5?'g':'b',tr=TR[side][Math.random()*2|0];PK.push({side,tr,u:0})}}else PK.length=0;
 for(let q=PK.length-1;q>=0;q--){const k=PK[q];k.u+=dt*.55;if(k.u>=1){PK.splice(q,1);continue}
  const pts=k.tr.map(([x,y])=>iso(x,y,0)).reverse(),L=trLen(pts),pt=trAt(pts,L*k.u),col=k.side==='g'?'180,204,48':'38,169,220';
  const g=ctx.createRadialGradient(pt[0],pt[1],0,pt[0],pt[1],s*.32);g.addColorStop(0,`rgba(${col},.6)`);g.addColorStop(1,`rgba(${col},0)`);ctx.fillStyle=g;ctx.beginPath();ctx.arc(pt[0],pt[1],s*.32,0,6.283);ctx.fill();
  ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(pt[0],pt[1],2.6,0,6.283);ctx.fill()}
 /* blocks */
 const N=S.length;
 for(const cb of DRAW){
  const u=RM?1:clamp((asm-cb.n/N*.72)/.28),e=eBack(u),inv=1-clamp(e,0,1.2);
  if(u>=1&&!cb.done){cb.done=1;cb.fl=1}if(u<.98)cb.done=0;cb.fl=Math.max(0,cb.fl-dt*1.8);
  let dx,dy;if(cb.t==='g'){dx=-s*(2.4+cb.rx*1.6);dy=s*(cb.ry*1.8-.9)}else if(cb.t==='b'){dx=s*(2.4+cb.rx*1.6);dy=s*(cb.ry*1.8-.9)}else{dx=s*(cb.rx-.5)*2;dy=-s*(2.2+cb.ry*1.2)}
  const wob=RM?0:(1-u)*s*.18,ox=dx*inv+Math.sin(t*.9+cb.ph)*wob,oy=dy*inv+Math.cos(t*.7+cb.ph)*wob;
  const {i,j,k}=cb,A=clamp(u*2.2);if(A<.01)continue;
  const top=[iso(i,j,k+1,ox,oy),iso(i+1,j,k+1,ox,oy),iso(i+1,j+1,k+1,ox,oy),iso(i,j+1,k+1,ox,oy)];
  const lf=[iso(i,j+1,k+1,ox,oy),iso(i+1,j+1,k+1,ox,oy),iso(i+1,j+1,k,ox,oy),iso(i,j+1,k,ox,oy)];
  const rt=[iso(i+1,j,k+1,ox,oy),iso(i+1,j+1,k+1,ox,oy),iso(i+1,j+1,k,ox,oy),iso(i+1,j,k,ox,oy)];
  const C=COL[cb.t],idea=cb.t==='idea';
  ctx.globalAlpha=A;
  if(idea&&glow>.02){ctx.shadowColor=`rgba(200,224,70,${.85*glow})`;ctx.shadowBlur=s*.9*glow}
  ctx.fillStyle=C[1];poly(lf);ctx.fill();ctx.fillStyle=C[2];poly(rt);ctx.fill();
  if(cb.t==='c'){const g=ctx.createLinearGradient(top[3][0],0,top[1][0],0);g.addColorStop(.35,'#A6CF4F');g.addColorStop(.65,'#5CC4EE');ctx.fillStyle=g}else ctx.fillStyle=idea?(glow>.5?'#F1FA9A':C[0]):C[0];
  poly(top);ctx.fill();ctx.shadowBlur=0;
  ctx.lineWidth=1;ctx.strokeStyle=`rgba(255,255,255,${.14+.6*cb.fl})`;poly(top);ctx.stroke();poly(lf);ctx.stroke();poly(rt);ctx.stroke();
  ctx.globalAlpha=1}
 /* the idea: a spark above the top block */
 const sp=iso(1.5,1.5,3,0,-s*(.95+.08*Math.sin(t*1.6))),sr=s*(.34+.06*glow);
 if(glow>.01){const g=ctx.createRadialGradient(sp[0],sp[1],0,sp[0],sp[1],s*1.3);g.addColorStop(0,`rgba(200,224,70,${.45*glow})`);g.addColorStop(1,'rgba(200,224,70,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(sp[0],sp[1],s*1.3,0,6.283);ctx.fill();
  const rp=(t*.6)%1;ctx.strokeStyle=`rgba(200,224,70,${(1-rp)*.5*glow})`;ctx.lineWidth=1.5;ctx.beginPath();ctx.ellipse(sp[0],sp[1],sr*(1.2+rp*2.2),sr*(1.2+rp*2.2),0,0,6.283);ctx.stroke()}
 ctx.save();ctx.translate(sp[0],sp[1]);ctx.rotate(RM?0:Math.sin(t*.8)*.15);ctx.globalAlpha=Math.max(clamp((asm-.6)*2.5)*.3,asm>.95?1:0,glow);
 ctx.beginPath();ctx.moveTo(0,-sr);ctx.bezierCurveTo(sr*.12,-sr*.32,sr*.32,-sr*.12,sr,0);ctx.bezierCurveTo(sr*.32,sr*.12,sr*.12,sr*.32,0,sr);ctx.bezierCurveTo(-sr*.12,sr*.32,-sr*.32,sr*.12,-sr,0);ctx.bezierCurveTo(-sr*.32,-sr*.12,-sr*.12,-sr*.32,0,-sr);ctx.closePath();
 if(glow>.3){ctx.fillStyle='#D6EA4E';ctx.fill()}else{ctx.strokeStyle='#B4CC30';ctx.lineWidth=1.6;ctx.stroke()}
 ctx.restore();ctx.globalAlpha=1}
requestAnimationFrame(frame);
})();
