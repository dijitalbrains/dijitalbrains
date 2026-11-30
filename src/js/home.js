{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const root=document.documentElement,NS='http://www.w3.org/2000/svg';
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),win=(p,a,b)=>clamp((p-a)/(b-a)),ease=t=>1-Math.pow(1-t,3);
const C={lime:'#B4CC30',green:'#68A042',cyan:'#26A9DC',blue:'#1E86C4'};

/* ---------- content ---------- */
const layers=[
 {t:'Intelligent software features',c:C.cyan},
 {t:'Knowledge-driven assistants',c:C.blue},
 {t:'Automated workflows',c:C.green},
 {t:'AI-powered applications',c:C.lime}];
const LY0=96,LYS=114;
const miles=[{t:'2006',c:C.lime},{t:'Faisalabad, Pakistan',c:C.green},{t:'Locally and worldwide',c:C.cyan},{t:'Today',c:C.blue}];
{/* client logos: one SVG per client in img/clients/ (swap a file for the real logo later; keep height-led sizing) */
const mk=$('#mq'),m=document.querySelector('.brand .m').src,CL=[['aisurfer','AISurfer'],['springaqua','SpringAqua'],['netify-ab','Netify AB'],['helponechild','HelpOneChild'],['vetrico','Vetrico'],['cprselect','CPRSelect'],['bridgeviewtempe','BridgeviewTempe'],['chishtiventures','ChishtiVentures'],['3in1usatraffic','3in1USATraffic']];
const one=CL.map(([f,n])=>`<img class="cl" src="/img/clients/${f}.svg" alt="${n}"><img class="lg" src="${m}" alt="">`).join('');mk.innerHTML=one+one.replace(/alt="[^"]+"/g,'alt=""');}


/* each plate shows its own capability, drawn flat in plate space (-100..100) and projected onto the plate */
const VS='vector-effect="non-scaling-stroke"';
const ICON=[
 /* intelligent software features: an app window whose features switch on, with a smart suggestion */
 c=>`<rect x="-86" y="-86" width="118" height="112" rx="10" fill="rgba(38,169,220,.10)" stroke="${c}" stroke-width="1.4" ${VS}/>
  <rect x="-86" y="-86" width="118" height="18" rx="9" fill="rgba(38,169,220,.22)"/><circle cx="-76" cy="-77" r="3" fill="${c}"/><circle cx="-66" cy="-77" r="3" fill="${c}" opacity=".6"/>
  <rect x="-76" y="-58" width="44" height="7" rx="3.5" fill="#EEF3F8" opacity=".55"/><rect x="-76" y="-46" width="30" height="7" rx="3.5" fill="#EEF3F8" opacity=".3"/>
  <rect x="-76" y="-30" width="98" height="20" rx="6" fill="rgba(38,169,220,.18)"/><rect class="shim" x="-76" y="-30" width="26" height="20" rx="6" fill="#7FD3F5" opacity=".55"/>
  <rect x="-76" y="-2" width="26" height="14" rx="7" fill="rgba(238,243,248,.15)"/><circle class="knob" cx="-69" cy="5" r="5" fill="${c}"/>
  <rect x="-44" y="1" width="40" height="7" rx="3.5" fill="#EEF3F8" opacity=".35"/>
  <g class="spark" transform="translate(48 -68)"><path d="M0 -15C2 -5 5 -2 15 0C5 2 2 5 0 15C-2 5 -5 2 -15 0C-5 -2 -2 -5 0 -15Z" fill="#B4CC30"/></g>`,
 /* knowledge-driven assistants: documents feed an assistant that answers */
 c=>`<g opacity=".9"><rect x="-90" y="-28" width="40" height="52" rx="5" fill="#0B1625" stroke="rgba(190,215,240,.35)" stroke-width="1.2" ${VS}/><rect x="-84" y="-34" width="40" height="52" rx="5" fill="#0B1625" stroke="rgba(190,215,240,.45)" stroke-width="1.2" ${VS}/>
  <rect x="-78" y="-40" width="40" height="52" rx="5" fill="#12243A" stroke="${c}" stroke-width="1.4" ${VS}/><rect x="-71" y="-30" width="26" height="4" rx="2" fill="#EEF3F8" opacity=".5"/><rect x="-71" y="-21" width="22" height="4" rx="2" fill="#EEF3F8" opacity=".3"/><rect x="-71" y="-12" width="26" height="4" rx="2" fill="#EEF3F8" opacity=".3"/><rect x="-71" y="-3" width="18" height="4" rx="2" fill="#EEF3F8" opacity=".3"/></g>
  <path class="flw" d="M-36 -14H-20V-58H-12" fill="none" stroke="${c}" stroke-width="1.6" stroke-dasharray="3 4" ${VS}/>
  <rect x="-10" y="-88" width="74" height="26" rx="9" fill="rgba(30,134,196,.22)" stroke="${c}" stroke-width="1.3" ${VS}/><rect x="-1" y="-80" width="44" height="4" rx="2" fill="#EEF3F8" opacity=".55"/><rect x="-1" y="-72" width="30" height="4" rx="2" fill="#EEF3F8" opacity=".35"/>
  <g class="bub"><rect x="4" y="-50" width="52" height="24" rx="9" fill="${c}"/><circle class="td" cx="18" cy="-38" r="3.2" fill="#fff"/><circle class="td" style="animation-delay:.2s" cx="30" cy="-38" r="3.2" fill="#fff"/><circle class="td" style="animation-delay:.4s" cx="42" cy="-38" r="3.2" fill="#fff"/></g>`,
 /* automated workflows: a trigger, steps and an output, a token running the loop */
 c=>`<path id="wfp" d="M-74 -74H36V-6H-74Z" fill="none" stroke="${c}" stroke-opacity=".55" stroke-width="1.6" ${VS}/>
  <path d="M36 -40H70" fill="none" stroke="${c}" stroke-opacity=".4" stroke-width="1.4" stroke-dasharray="3 4" ${VS}/><rect x="62" y="-48" width="16" height="16" rx="4" fill="#0B1625" stroke="${c}" stroke-width="1.3" ${VS}/>
  <g class="wn" style="animation-delay:0s"><circle cx="-74" cy="-74" r="13" fill="#0B1625" stroke="${c}" stroke-width="1.6" ${VS}/><path d="M-78 -80L-70 -74L-78 -68Z" fill="${c}"/></g>
  <g class="wn" style="animation-delay:1s"><rect x="23" y="-87" width="26" height="26" rx="6" fill="#0B1625" stroke="${c}" stroke-width="1.6" ${VS}/><circle cx="36" cy="-74" r="5" fill="none" stroke="${c}" stroke-width="2" ${VS}/></g>
  <g class="wn" style="animation-delay:2s"><path d="M36 -20L50 -6L36 8L22 -6Z" fill="#0B1625" stroke="${c}" stroke-width="1.6" ${VS}/></g>
  <g class="wn" style="animation-delay:3s"><rect x="-87" y="-19" width="26" height="26" rx="6" fill="${c}" fill-opacity=".25" stroke="${c}" stroke-width="1.6" ${VS}/><path d="M-80 -6L-76 -2L-68 -10" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" ${VS}/></g>
  <circle r="5" fill="#fff" stroke="${c}" stroke-width="2" ${VS}><animateMotion dur="4s" repeatCount="indefinite" rotate="0" path="M-74 -74H36V-6H-74Z"/></circle>`,
 /* ai-powered applications: a grid of apps, the AI core lighting them in turn */
 c=>{let o='';const P=[[-88,-88],[-52,-88],[-16,-88],[-88,-52],[-16,-52],[-88,-16],[-52,-16]];P.forEach(([x,y],k)=>{o+=`<rect class="ap" style="animation-delay:${k*.35}s" x="${x}" y="${y}" width="28" height="28" rx="7" fill="rgba(180,204,48,.16)" stroke="${c}" stroke-opacity=".6" stroke-width="1.2" ${VS}/><rect x="${x+7}" y="${y+16}" width="14" height="4" rx="2" fill="#EEF3F8" opacity=".35"/>`});
  return o+`<rect x="-52" y="-52" width="28" height="28" rx="7" fill="#050B14" stroke="${c}" stroke-width="1.6" ${VS}/><g class="spark" transform="translate(-38 -38)"><path d="M0 -9C1.2 -3 3 -1.2 9 0C3 1.2 1.2 3 0 9C-1.2 3 -3 1.2 -9 0C-3 -1.2 -1.2 -3 0 -9Z" fill="${c}"/></g>
  <path d="M-24 -38H10M-38 -24V10" fill="none" stroke="${c}" stroke-opacity=".5" stroke-width="1.3" stroke-dasharray="2 4" class="flw" ${VS}/>`}];
/* AI stack drawing (viewBox 440x560) */
{const s=$('#stack'),cx=220,w=150,h=75,th=10;let o='';
 layers.forEach((l,i)=>{const y=LY0+i*LYS;
  const top=`${cx},${y-h} ${cx+w},${y} ${cx},${y+h} ${cx-w},${y}`,side=`${cx-w},${y} ${cx},${y+h} ${cx+w},${y} ${cx+w},${y+th} ${cx},${y+h+th} ${cx-w},${y+th}`;
  let gr='';for(let k=1;k<5;k++){const f=k/5;gr+=`<line class="gr" x1="${cx-w+w*f}" y1="${y-h*f}" x2="${cx+w*f}" y2="${y+h-h*f}"/><line class="gr" x1="${cx-w+w*f}" y1="${y+h*f}" x2="${cx+w*f}" y2="${y-h+h*f}"/>`}
  const gx=`<g transform="matrix(${w/200} ${h/200} ${-w/200} ${h/200} ${cx} ${y})">${ICON[i](l.c)}</g>`;
  o+=`<g class="pl" style="--c:${l.c}"><ellipse class="glow" cx="${cx}" cy="${y+8}" rx="${w*1.3}" ry="${h*1.3}" fill="url(#lgw${i})"/><polygon class="sd" points="${side}"/><polygon class="top" points="${top}"/>${gr}<g class="gx">${gx}</g><text class="t1" x="${cx+w+22}" y="${y+8}">${l.t}</text><text class="t2" x="${cx+w+22}" y="${y-8}">${l.t.split(' ').slice(0,-1).join(' ')}<tspan x="${cx+w+22}" dy="38">${l.t.split(' ').slice(-1)}</tspan></text></g>`});
 s.innerHTML='<defs>'+layers.map((l,i)=>`<radialGradient id="lgw${i}"><stop offset="0" stop-color="${l.c}" stop-opacity=".75"/><stop offset=".55" stop-color="${l.c}" stop-opacity=".3"/><stop offset="1" stop-color="${l.c}" stop-opacity="0"/></radialGradient>`).join('')+'</defs>'+o;}

/* ---------- geometry helpers ---------- */
function orth(pts,R=22){let d=`M${pts[0][0]} ${pts[0][1]}`;
 for(let i=1;i<pts.length;i++){const [x,y]=pts[i];
  if(i<pts.length-1){const [px,py]=pts[i-1],[nx,ny]=pts[i+1];
   const l1=Math.hypot(x-px,y-py),l2=Math.hypot(nx-x,ny-y);if(l1<.5)continue;
   const r=Math.min(R,l1/2,l2/2);if(r<.5||l2<.5){d+=`L${x} ${y}`;continue}
   const ax=x-(x-px)/l1*r,ay=y-(y-py)/l1*r,bx=x+(nx-x)/l2*r,by=y+(ny-y)/l2*r;
   d+=`L${ax} ${ay}Q${x} ${y} ${bx} ${by}`}else d+=`L${x} ${y}`}
 return d}
function exitD(E,sx,H,mode){
 if(Math.abs(E.x-sx)<2)return `M${E.x} ${E.y}L${sx} ${H}`;
 if(mode==='side'){const y1=Math.min(H-40,E.y+90);return `M${E.x} ${E.y}C${E.x} ${E.y+55} ${sx} ${y1-55} ${sx} ${y1}L${sx} ${H}`}
 const y2=Math.max(E.y,H-150),y3=H-24;return `M${E.x} ${E.y}L${E.x} ${y2}C${E.x} ${y2+70} ${sx} ${y3-70} ${sx} ${y3}L${sx} ${H}`}
function el(tag,attrs,parent){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);parent&&parent.append(e);return e}

/* ---------- scene engine ---------- */
const scenes=[];
function Scene(sec,geo,upd){
 const stage=sec.querySelector('.stage')||sec,svg=sec.querySelector(':scope .sig, :scope>.stage>.sig')||sec.querySelector('.sig');
 const S={sec,stage,svg,geo,upd,ready:false,ent:null,strokes:[],ex:null,heads:[]};
 S.build=()=>{
  const W=stage.clientWidth,H=stage.clientHeight;if(!W)return;
  svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.innerHTML='';
  const defs=el('defs',{},svg),lg=el('linearGradient',{id:'SG',gradientUnits:'userSpaceOnUse',x1:0,y1:0,x2:W,y2:H},defs);
  [['0','#B4CC30'],['.35','#68A042'],['.65','#26A9DC'],['1','#1E86C4']].forEach(([o,c])=>el('stop',{offset:o,'stop-color':c},lg));
  const rg=el('radialGradient',{id:'HG'},defs);el('stop',{offset:'0','stop-color':'#26A9DC','stop-opacity':'.55'},rg);el('stop',{offset:'1','stop-color':'#26A9DC','stop-opacity':'0'},rg);
  const gG=el('g',{},svg),lG=el('g',{},svg),hG=el('g',{},svg);
  const sr=stage.getBoundingClientRect();
  const rel=e=>{const r=e.getBoundingClientRect();return {l:r.left-sr.left,t:r.top-sr.top,r:r.right-sr.left,b:r.bottom-sr.top,w:r.width,h:r.height,cx:r.left-sr.left+r.width/2,cy:r.top-sr.top+r.height/2}};
  const narrow=W<=860,sx=narrow?22:W/2,yr=H/2;
  const G=geo({W,H,sx,yr,rel,narrow});
  const mk=d=>{el('path',{d,class:'gh'},gG);const g=el('path',{d,class:'gl'},lG),l=el('path',{d,class:'ln'},lG);const L=l.getTotalLength()||0.001;[g,l].forEach(p=>{p.style.strokeDasharray=L+' '+(L+10);p.style.strokeDashoffset=L});return {g,l,L}};
  S.ent=G.ys!=null?Object.assign(mk(`M${sx} 0L${sx} ${G.ys}`),{ys:G.ys}):null;
  S.strokes=G.strokes.map(s=>Object.assign(mk(s.d),s));
  S.ex=G.E?Object.assign(mk(exitD(G.E,sx,H,G.mode||'bottom')),{ye:G.E.y}):null;
  S.heads=[];for(let i=0;i<10;i++){const g=el('g',{class:'hd',style:'display:none'},hG);el('circle',{class:'h1',r:18},g);el('circle',{class:'h2',r:4.5},g);S.heads.push(g)}
  S.H=H;S.yr=yr;S.extra=G;S.ready=true};
 scenes.push(S);return S}
function draw(o,t){const d=o.L*(1-t);o.g.style.strokeDashoffset=d;o.l.style.strokeDashoffset=d}
function tick(S,vh){
 if(!S.ready)return;const st=S.stage.getBoundingClientRect();
 if(st.bottom<-80||st.top>vh+80)return;
 const sr=S.sec.getBoundingClientRect(),pinned=S.stage!==S.sec;
 const p=pinned?clamp(-sr.top/Math.max(1,sr.height-(S.H||vh))):0,local=S.yr-st.top,H=S.H;
 let hi=0;const head=(pt,big)=>{const g=S.heads[hi++];if(!g)return;g.style.display='';g.setAttribute('transform',`translate(${pt.x} ${pt.y}) scale(${big?1.5:1})`)};
 if(S.ent){const t=clamp(local/S.ent.ys);draw(S.ent,t);if(t>0&&t<1)head(S.ent.l.getPointAtLength(S.ent.L*t))
  else if(t>=1&&p<=0&&!(S.strokes[0]&&S.strokes[0].a>0.001&&0))head(S.ent.l.getPointAtLength(S.ent.L))}
 let mainPt=null;
 S.strokes.forEach(s=>{const t=ease(win(p,s.a,s.b));draw(s,t);
  if(t>0&&t<1){const q=s.l.getPointAtLength(s.L*t);if(s.main)mainPt=q;else head(q)}
  else if(t>=1&&s.main&&p<1)mainPt=s.l.getPointAtLength(s.L)});
 if(S.ex){const t=p>=1?clamp((local-S.ex.ye)/Math.max(1,H-S.ex.ye)):0;draw(S.ex,t);if(p>=1&&t<1)mainPt=S.ex.l.getPointAtLength(S.ex.L*t);if(t>=1)mainPt=null}
 if(mainPt&&!(S.ent&&p<=0&&clamp(local/S.ent.ys)<1))head(mainPt,S.bigHead&&p<S.bigUntil);
 for(;hi<S.heads.length;hi++)S.heads[hi].style.display='none';
 S.upd&&S.upd(p,S)}

/* ---------- scenes ---------- */
/* hero */
const hero=Scene($('#hero'),({W,H,sx,yr,rel,narrow})=>{
 const k=rel($('#spk')),b=rel($('.bA'));const hs=Math.min(b.w/5.2,b.h/5.4)*(narrow?.62:.66);const bc={x:b.cx,y:b.cy+hs*(narrow?2.2:1.95)};
 const d=narrow?`M${k.cx} ${k.cy}C${k.cx+30} ${k.cy-H*.04} ${bc.x+W*.22} ${bc.y+H*.08} ${bc.x} ${bc.y}`:`M${k.cx} ${k.cy}C${k.cx+(bc.x-k.cx)*.15} ${k.cy+H*.28} ${bc.x-W*.12} ${bc.y+H*.22} ${bc.x} ${bc.y}`;
 const bu=$('#burst');bu.style.left=bc.x+'px';bu.style.top=bc.y+'px';
 return {ys:null,strokes:[{d,a:.08,b:.62,main:true}],E:bc,mode:narrow?'side':'bottom'}},
 (p)=>{const c=$('#cap'),f=win(p,.06,.2);c.style.opacity=1-f;c.style.transform=`translateY(${-f*40}px) scale(${1-f*.04})`;c.style.pointerEvents=f>.5?'none':'';
  $('#spk').style.visibility=p>.1?'hidden':'visible';
  window.DBH.asm=RM?1:win(p,.1,.68);window.DBH.fire=p>.66?1:0;
  $('#hcopy').classList.toggle('show',p>.7);
  if(p>.66&&!hero.burst){hero.burst=1;const b=$('#burst');b.classList.remove('on');void b.offsetWidth;b.classList.add('on')}if(p<.62)hero.burst=0});
hero.bigHead=true;hero.bigUntil=.67;

/* services: signal builds the logo's circuit network; camera follows it card to card, then pulls back */
const CIR=(()=>{
 const sec=$('#services'),stage=sec.querySelector('.stage'),world=$('#world'),cw=$('#cw'),ssig=$('#ssig'),cards=$$('.sv'),shead=$('#shead'),dots=$$('#sdots i');
 const names=cards.map(c=>c.querySelector('h3').textContent);
 const parse=d=>{let x=0,y=0;d.match(/[A-Z][^A-Z]*/g).forEach(tk=>{const c=tk[0],v=tk.slice(1).trim().split(/\s+/).map(Number);if(c==='M'||c==='L'){x=v[0];y=v[1]}else if(c==='H')x=v[0];else if(c==='V')y=v[0]});return [x,y]};
 const LAY={
  wide:{WW:1700,WH:1050,pos:[[160,150],[1200,150],[680,435],[160,720],[1200,720]],
   routes:[[[850,0],[850,100],[710,240],[500,240]],[[330,330],[330,380],[1050,380],[1190,240],[1200,240]],[[1370,330],[1370,425],[1270,525],[1020,525]],[[680,525],[600,525],[470,655],[330,655],[330,720]],[[500,810],[680,810],[750,880],[1130,880],[1200,810]],[[1370,900],[1370,960],[1280,1050],[850,1050]]],
   stubs:[['M160 270H90L50 230','M220 150V70L180 30','M500 190H560L600 150'],['M1540 200H1610L1650 160','M1480 150V80L1520 40','M1540 300H1600L1640 340'],['M780 615V680L740 720','M1020 470H1100L1140 430','M920 435V400'],['M160 860H90L50 900','M240 900V970L200 1010','M160 760H100L60 720'],['M1540 860H1620L1660 900','M1480 720V650L1520 610','M1460 900V990L1500 1030']]},
  narrow:{WW:760,WH:1400,pos:[[30,70],[390,340],[30,610],[390,880],[30,1150]],
   routes:[[[380,0],[380,80],[460,160],[370,160]],[[200,250],[200,330],[300,430],[390,430]],[[560,520],[560,600],[460,700],[370,700]],[[200,790],[200,870],[300,970],[390,970]],[[560,1060],[560,1140],[460,1240],[370,1240]],[[200,1330],[200,1360],[240,1400],[380,1400]]],
   stubs:[['M110 70V40L80 10','M290 70V45L320 15'],['M640 340V300L670 270','M480 340V310L450 280','M390 490H350L320 520'],['M120 610V580L90 550','M370 750H410L440 780'],['M650 880V850L680 820','M390 1030H350L320 1060'],['M110 1150V1120L80 1090','M370 1290H410L440 1320']]}};
 let WW,WH,E0,EX,ctr,routes,stubs,stubEnds,lay=null;
 function layout(n){const Lk=n?'narrow':'wide';if(lay===Lk)return;lay=Lk;const Y=LAY[Lk];({WW,WH,routes,stubs}=Y);E0=[WW/2,0];EX=[WW/2,WH];
  stubEnds=stubs.map(a=>a.map(parse));ctr=Y.pos.map(p=>[p[0]+170,p[1]+90]);
  cards.forEach((c,i)=>{c.style.left=Y.pos[i][0]+'px';c.style.top=Y.pos[i][1]+'px'});
  world.style.width=cw.style.width=WW+'px';world.style.height=cw.style.height=WH+'px';cw.setAttribute('viewBox',`0 0 ${WW} ${WH}`)}
 const pd=pts=>'M'+pts.map(p=>p.join(' ')).join('L');
 /* timeline */
 const T=[[.07,.16],[.22,.31],[.37,.46],[.52,.61],[.67,.76]],HOLD=[.16,.31,.46,.61,.76],EXIT=[.86,.93];
 let lit=[],L=[],head,glow=[],built=false,cam={k:1,cx:850,cy:525,ax:0,ay:0},ov={},ovE={},W=1,H=1,entry=null,exitP=null;
 function build(){
  W=stage.clientWidth;H=stage.clientHeight;if(!W)return;layout(W<=860);
  let o=`<defs><linearGradient id="CG" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="${WW}" y2="${WH}"><stop offset="0" stop-color="#B4CC30"/><stop offset=".4" stop-color="#68A042"/><stop offset=".7" stop-color="#26A9DC"/><stop offset="1" stop-color="#1E86C4"/></linearGradient><radialGradient id="HG2"><stop offset="0" stop-color="#26A9DC" stop-opacity=".6"/><stop offset="1" stop-color="#26A9DC" stop-opacity="0"/></radialGradient></defs>`;
  o+=routes.map(r=>`<path class="tg" d="${pd(r)}"/>`).join('')+stubs.flat().map(d=>`<path class="tg" d="${d}"/>`).join('');
  o+=routes.map(r=>`<path class="glw" d="${pd(r)}"/><path class="tl" d="${pd(r)}"/>`).join('');
  o+=stubs.map((a,i)=>a.map(d=>`<path class="st" data-i="${i}" d="${d}" pathLength="1"/>`).join('')).join('');
  const padPts=[];routes.forEach((r,i)=>{padPts.push([r[r.length-1],i]);if(i>0)padPts.push([r[0],i-1])});stubEnds.forEach((a,i)=>a.forEach(p=>padPts.push([p,i])));
  o+=padPts.filter(([p])=>!(p[1]===0||p[1]===WH)).map(([p,i])=>`<circle class="pad" data-i="${i}" cx="${p[0]}" cy="${p[1]}" r="11" style="--pc:${cards[Math.min(i,4)].style.getPropertyValue('--c')}"/>`).join('');
  o+='<g id="whead" style="display:none"><circle class="hd1" r="34"/><circle class="hd2" r="10"/></g>';
  cw.innerHTML=o;
  const tl=[...cw.querySelectorAll('.tl')],gl=[...cw.querySelectorAll('.glw')];
  L=tl.map(p=>p.getTotalLength());lit=tl;glow=gl;tl.forEach((p,i)=>{p.style.strokeDasharray=L[i]+' '+(L[i]+20);gl[i].style.strokeDasharray=L[i]+' '+(L[i]+20)});
  head=cw.querySelector('#whead');
  /* overview camera: fit the world under the heading */
  const sh=shead.getBoundingClientRect(),sr=stage.getBoundingClientRect(),narrow=W<=860;
  const top=sh.bottom-sr.top+(narrow?20:34),bot=narrow?70:86,side=narrow?16:48;
  const rw=W-side*2,rh=H-top-bot,k0=Math.min(rw/WW,rh/WH);
  ov={k:k0,cx:WW/2,cy:WH/2,ax:side+rw/2,ay:top+rh/2};
  const t2=narrow?110:96,rh2=H-t2-(narrow?70:70),k2=Math.min(rw/WW,rh2/WH);
  ovE={k:k2,cx:WW/2,cy:WH/2,ax:side+rw/2,ay:t2+rh2/2};
  cam={...ov};
  /* stage-level entry and exit, joined to the world at the overview framing */
  const map=(p,c)=>[c.ax+(p[0]-c.cx)*c.k,c.ay+(p[1]-c.cy)*c.k];
  const sx=narrow?22:W/2,e0=map(E0,ov),ex=map(EX,ovE);
  ssig.setAttribute('viewBox',`0 0 ${W} ${H}`);
  const de=`M${sx} 0L${sx} ${Math.max(10,e0[1]-30)}L${e0[0]} ${e0[1]}`,dx=Math.abs(ex[0]-sx)<2?`M${ex[0]} ${ex[1]}L${sx} ${H}`:`M${ex[0]} ${ex[1]}C${ex[0]} ${ex[1]+40} ${sx} ${H-40} ${sx} ${H}`;
  ssig.innerHTML=`<defs><linearGradient id="SG" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="${H}"><stop offset="0" stop-color="#B4CC30"/><stop offset="1" stop-color="#1E86C4"/></linearGradient><radialGradient id="HG"><stop offset="0" stop-color="#26A9DC" stop-opacity=".55"/><stop offset="1" stop-color="#26A9DC" stop-opacity="0"/></radialGradient></defs><path class="gh" d="${de}"/><path class="gl" id="sEnG" d="${de}"/><path class="ln" id="sEn" d="${de}"/><path class="gh" d="${dx}"/><path class="gl" id="sExG" d="${dx}"/><path class="ln" id="sEx" d="${dx}"/><g class="hd" id="sHd" style="display:none"><circle class="h1" r="18"/><circle class="h2" r="4.5"/></g>`;
  const mk=id=>{const p=$('#'+id),g=$('#'+id+'G'),l=p.getTotalLength();[p,g].forEach(q=>{q.style.strokeDasharray=l+' '+(l+10);q.style.strokeDashoffset=l});return {p,g,l}};
  entry=mk('sEn');exitP=mk('sEx');entry.ye=e0[1];exitP.ys=ex[1];
  fitCards(narrow);
  CW.st=CW.pd=CW.tf=CW.ci=CW.so=null;
  built=true}
 function fitCards(narrow){const V=['--hf','--pf','--ho'];cards.forEach(c=>V.forEach(v=>c.style.removeProperty(v)));if(!narrow)return;
  const set=(k,v)=>cards.forEach(c=>c.style.setProperty(k,v+'px'));
  const over=sel=>cards.some(c=>{const e=c.querySelector(sel),h=c.querySelector('h3'),lim=c.clientHeight-parseFloat(getComputedStyle(c).paddingBottom);return e.offsetTop+e.offsetHeight>lim+.5||h.scrollWidth>h.clientWidth+1});
  const was=world.classList.contains('ov');
  world.classList.add('ov');let ho=38;set('--ho',ho);while(ho>18&&over('h3')){ho-=1;set('--ho',ho)}
  world.classList.remove('ov');let hf=25,pf=14.5;set('--hf',hf);set('--pf',pf);while(hf>16&&over('p')){if(pf>12.5)pf-=.5;hf-=.5;set('--hf',hf);set('--pf',pf)}
  world.classList.toggle('ov',was)}
 const CW={};
 const kF=()=>Math.min(1.7,(W-(W<=860?36:120))/340,(H-200)/180);
 function tick(vh){
  if(!built)return;const sr=sec.getBoundingClientRect(),st=stage.getBoundingClientRect();if(st.bottom<-80||st.top>vh+80)return;
  const p=clamp(-sr.top/Math.max(1,sr.height-(H>1?H:vh))),local=vh*.5-st.top;
  /* world strokes */
  let hp=null,act=-1,fl=0;
  routes.forEach((r,i)=>{const w=i<5?T[i]:EXIT,tt=ease(win(p,w[0],w[1])),d=L[i]*(1-tt);lit[i].style.strokeDashoffset=d;glow[i].style.strokeDashoffset=d;if(tt>0&&tt<1){hp=lit[i].getPointAtLength(L[i]*tt);if(i>0&&i<5)fl=tt}});
  cards.forEach((c,i)=>{const on=p>=HOLD[i];c.classList.toggle('on',on);if(on)act=i});
  (CW.st||(CW.st=[...cw.querySelectorAll('.st')])).forEach(s=>s.classList.toggle('on',p>=HOLD[+s.dataset.i]));
  (CW.pd||(CW.pd=[...cw.querySelectorAll('.pad')])).forEach(s=>s.classList.toggle('on',p>=HOLD[+s.dataset.i]));
  if(hp){head.style.display='';head.setAttribute('transform',`translate(${hp.x} ${hp.y})`)}else head.style.display='none';
  /* camera target */
  const zin=ease(win(p,.03,.12))*(1-ease(win(p,.84,.94)));
  let fx=E0[0],fy=E0[1]+60;
  if(hp&&p<EXIT[0]){fx=hp.x;fy=hp.y}else if(act>=0){fx=ctr[act][0];fy=ctr[act][1]}
  const B=p<.5?ov:ovE,k=(B.k+(kF()-B.k)*zin)*(1-(W<=860?.3:.14)*Math.sin(Math.PI*fl)*zin),tgt={k,cx:B.cx+(fx-B.cx)*zin,cy:B.cy+(fy-B.cy)*zin,ax:B.ax+(W/2-B.ax)*zin,ay:B.ay+(H*.54-B.ay)*zin};
  const sm=RM?1:.12;let mv=0;for(const key in cam){const dd=(tgt[key]-cam[key])*sm;cam[key]+=dd;mv=Math.max(mv,key==='k'?Math.abs(dd)*400:Math.abs(dd))}
  /* GPU layer only while the camera moves (smooth); dropped once it settles so text re-renders crisp */
  if(mv>.15){CW.mvT=performance.now();if(!CW.wc){world.style.willChange='transform';CW.wc=1}}else if(CW.wc&&performance.now()-CW.mvT>220){world.style.willChange='auto';CW.wc=0}
  const tf=`translate(${(cam.ax-cam.cx*cam.k).toFixed(2)}px,${(cam.ay-cam.cy*cam.k).toFixed(2)}px) scale(${cam.k.toFixed(4)})`;if(tf!==CW.tf){world.style.transform=tf;CW.tf=tf}
  world.classList.toggle('ov',zin<.25&&p>.5);
  cards.forEach((c,i)=>c.classList.toggle('foc',i===act&&zin>.6));
  shead.classList.toggle('off',p>.04);
  const ci=act<0?0:act;dots.forEach((d,i)=>d.classList.toggle('on',i<=act));if(CW.ci!==ci){$('#sname').textContent=names[ci];CW.ci=ci}const so=zin>.5?'1':'0';if(CW.so!==so){$('#sdots').style.opacity=so;CW.so=so}
  /* stage entry / exit */
  {const m0=[cam.ax+(E0[0]-cam.cx)*cam.k,cam.ay+(E0[1]-cam.cy)*cam.k],sx=W<=860?22:W/2,dx=Math.abs(m0[0]-sx),y1=Math.max(0,m0[1]-dx);
   const d=dx<1?`M${sx} 0L${sx} ${m0[1]}`:W<=860?`M${sx} 0L${sx} ${m0[1]-12}L${sx+12} ${m0[1]}L${m0[0]} ${m0[1]}`:`M${sx} 0L${sx} ${y1}L${m0[0]} ${m0[1]}`;if(d!==entry.d){entry.d=d;[entry.p,entry.g].forEach(q=>q.setAttribute('d',d));entry.l=entry.p.getTotalLength();[entry.p,entry.g].forEach(q=>q.style.strokeDasharray=entry.l+' '+(entry.l+10))}entry.ye=m0[1]}
  const et=clamp(local/Math.max(1,entry.ye)),ed=entry.l*(1-et);entry.p.style.strokeDashoffset=ed;entry.g.style.strokeDashoffset=ed;
  ssig.querySelectorAll('#sEn,#sEnG').forEach(x=>x.style.opacity=1-zin);
  const xt=p>=1?clamp((local-exitP.ys)/Math.max(1,H-exitP.ys)):0,xd=exitP.l*(1-xt);exitP.p.style.strokeDashoffset=xd;exitP.g.style.strokeDashoffset=xd;
  const sh=$('#sHd');let q=null;if(et>0&&et<1)q=entry.p.getPointAtLength(entry.l*et);else if(p>=1&&xt<1)q=exitP.p.getPointAtLength(exitP.l*xt);
  if(q){sh.style.display='';sh.setAttribute('transform',`translate(${q.x} ${q.y})`)}else sh.style.display='none'}
 return {build,tick}})();

/* AI spotlight: signal runs down through four capability layers */
const plates=$$('#stack .pl');
Scene($('#ai'),({W,H,sx,yr,rel,narrow})=>{
 const r=rel($('#stack')),s=Math.min(r.w/720,r.h/560),ox=r.l+(r.w-720*s)/2,oy=r.t+(r.h-560*s)/2;
 const P=(x,y)=>({x:ox+x*s,y:oy+y*s});const top=P(220,LY0-75-40),bot=P(220,LY0+(layers.length-1)*LYS+75+50);
 const ys=Math.min(yr,top.y);
 const d=narrow?orth([[sx,ys],[sx,top.y],[top.x,top.y],[top.x,bot.y]],24):orth([[sx,ys],[top.x,ys],[top.x,bot.y]],28);
 const tmp=el('path',{d},$('#ai .sig'));const L=tmp.getTotalLength();
 const fr=layers.map((_,i)=>{const py=P(220,LY0+i*LYS).y;return (L-(bot.y-py))/L});tmp.remove();
 return {ys,strokes:[{d,a:0,b:.9,main:true}],E:bot,mode:'bottom',fr}},
 (p,S)=>{const t=ease(win(p,0,.9));let a=0;plates.forEach((pl,i)=>{const on=t>=S.extra.fr[i]-.005;pl.classList.toggle('on',on);if(on)a=i});
});

/* why choose us: one core powers three reasons */
const bTh=[.32,.5,.68];
Scene($('#why'),({W,H,sx,yr,rel,narrow})=>{
 const c=rel($('#core')),l=rel($('#lap')),ph=rel($('#phone')),e=rel($('#erp')),ys=Math.min(yr,c.cy);
 const s0=narrow?orth([[sx,ys],[sx,c.cy],[c.l,c.cy]]):orth([[sx,ys],[sx,c.cy],[c.r,c.cy]]);
 const lp=[c.cx-c.w*.22,c.t],my1=(lp[1]+l.b)/2;
 const s1=orth([lp,[lp[0],my1],[l.cx,my1],[l.cx,l.b-8]]);
 const pp=[c.cx+c.w*.22,c.t],my2=(pp[1]+ph.b)/2;
 const s2=narrow?orth([[ph.cx,c.t],[ph.cx,ph.b-4]]):orth([pp,[pp[0],my2],[ph.cx,my2],[ph.cx,ph.b-4]]);
 const s3=narrow?orth([[c.r,c.cy],[e.cx,c.cy],[e.cx,e.b-4]]):orth([[c.l,c.cy+c.h*.2],[e.cx,c.cy+c.h*.2],[e.cx,e.t+18]]);
 const E={x:c.cx,y:c.b+40};
 return {ys,strokes:[{d:s0,a:0,b:.1,main:true},{d:s1,a:.12,b:.32},{d:s2,a:.3,b:.5},{d:s3,a:.48,b:.68},{d:`M${c.cx} ${c.b}L${E.x} ${E.y}`,a:.76,b:.86,main:true}],E,mode:'bottom'}},
 (p)=>{$('#core').classList.toggle('on',p>.1);
  [['#lap',bTh[0]],['#phone',bTh[1]],['#erp',bTh[2]]].forEach(([s,v])=>$(s).classList.toggle('on',p>v));
  let cur=-1;$$('#blist li').forEach((l,i)=>{const on=p>bTh[i]-.2;l.classList.toggle('on',on);if(on)cur=i});
  $$('#blist li').forEach((l,i)=>l.classList.toggle('cur',i===Math.max(0,cur)))});

/* about: a line that has been growing since 2006 */
const msEls=[];
Scene($('#about'),({W,H,sx,yr,rel,narrow})=>{
 {const ch=$('#chart');if(narrow){const t=rel($('#about .txt')),top=t.b+64,bot=H-Math.max(56,H*.08);ch.style.top=top+'px';ch.style.bottom='auto';ch.style.height=Math.max(110,bot-top)+'px'}else{ch.style.top=ch.style.bottom=ch.style.height=''}}
 const c=rel($('#chart')),x0=narrow?c.l:Math.max(c.l,sx),y0=c.b,x1=c.r,y1=c.t+10;
 const N=40,pts=[];for(let i=0;i<=N;i++){const u=i/N,f=Math.pow(u,1.7)+Math.sin(u*Math.PI*3)*.035*(1-u);pts.push([x0+(x1-x0)*u,y0-(y0-y1)*clamp(f,0,1)])}
 let d=`M${pts[0][0]} ${pts[0][1]}`;for(let i=0;i<N;i++){const p0=pts[Math.max(0,i-1)],p1=pts[i],p2=pts[i+1],p3=pts[Math.min(N,i+2)];
  d+=`C${p1[0]+(p2[0]-p0[0])/6} ${p1[1]+(p2[1]-p0[1])/6} ${p2[0]-(p3[0]-p1[0])/6} ${p2[1]-(p3[1]-p1[1])/6} ${p2[0]} ${p2[1]}`}
 const us=[.06,.36,.66,.96],stg=$('#about .stage');msEls.forEach(m=>m.remove());msEls.length=0;
 const tmp=el('path',{d},$('#about .sig'));const L=tmp.getTotalLength();
 const fr=us.map((u,i)=>{const x=x0+(x1-x0)*u;let lo=0,hi=L;for(let k=0;k<30;k++){const m=(lo+hi)/2;if(tmp.getPointAtLength(m).x<x)lo=m;else hi=m}const q=tmp.getPointAtLength(lo);
  const m=document.createElement('div');m.className='ms';m.style.cssText=`left:${q.x}px;top:${q.y}px;--c:${miles[i].c}`;const sp=document.createElement('span');sp.textContent=miles[i].t;m.append(document.createElement('i'),sp);stg.append(m);msEls.push(m);return lo/L});tmp.remove();
 const ys=Math.min(yr,y0);
 const s0=orth([[sx,ys],[sx,y0],[x0,y0]]);
 const E={x:x1,y:Math.max(y0+26,yr)};
 return {ys,strokes:[{d:s0,a:0,b:.1,main:true},{d,a:.1,b:.86,main:true},{d:`M${x1} ${y1}L${x1} ${E.y}`,a:.86,b:.94,main:true}],E,mode:'bottom',fr}},
 (p,S)=>{const t=ease(win(p,.1,.86));msEls.forEach((m,i)=>m.classList.toggle('on',t>=S.extra.fr[i]-.003))});

/* free-scrolling bands: clients (straight spine) and final CTA (spine ends in the spark) */
const bands=[];
function band(sec,svg,endFn,stops){const B={sec,svg,endFn,stops};B.build=()=>{const W=sec.clientWidth,H=sec.clientHeight;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.innerHTML='';
  const narrow=W<=860,sx=narrow?22:W/2,cr=sec.getBoundingClientRect();
  const end=endFn({W,H,sx,cr,narrow});if(!end)return;
  const defs=el('defs',{},svg),lg=el('linearGradient',{id:'SG',gradientUnits:'userSpaceOnUse',x1:0,y1:0,x2:0,y2:end.y},defs);
  stops.forEach(([o,c])=>el('stop',{offset:o,'stop-color':c},lg));
  const rg=el('radialGradient',{id:'HG'},defs);el('stop',{offset:'0','stop-color':'#26A9DC','stop-opacity':'.55'},rg);el('stop',{offset:'1','stop-color':'#26A9DC','stop-opacity':'0'},rg);
  el('path',{d:end.d,class:'gh'},svg);const g=el('path',{d:end.d,class:'gl'},svg),l=el('path',{d:end.d,class:'ln'},svg);const L=l.getTotalLength();[g,l].forEach(q=>{q.style.strokeDasharray=L+' '+(L+10);q.style.strokeDashoffset=L});
  const hd=el('g',{class:'hd',style:'display:none'},svg);el('circle',{class:'h1',r:18},hd);el('circle',{class:'h2',r:4.5},hd);
  Object.assign(B,{g,l,L,hd,ky:end.y,k:end.k,full:end.full})};bands.push(B);return B}
band($('#clients'),$('#clsig'),({H,sx})=>({d:`M${sx} 0L${sx} ${H}`,y:H,full:1}),[['0','#26A9DC'],['1','#1E86C4']]);
const ct=$('#contact');
band(ct,$('#csig'),({W,H,sx,cr,narrow})=>{const k=[$('#spkd'),$('#spkm')].find(e=>e.offsetParent!==null);if(!k)return null;const r=k.getBoundingClientRect(),kx=r.left-cr.left+r.width/2,ky=r.top-cr.top+r.height/2;
  const y1=Math.max(40,ky-170);return {d:narrow?`M${sx} 0L${kx} ${ky}`:`M${sx} 0L${sx} ${y1}C${sx} ${y1+110} ${kx+40} ${ky-90} ${kx} ${ky}`,y:ky,k}},[['0','#ffffff'],['.6','#D9F0FF'],['1','#B4CC30']]);


/* footer: the signal leaves the final spark and lands on the "j" of Dijital, then lights the whole name */
const FT=(()=>{const f=$('#foot'),svg=$('#fsig'),gi=$('#giant'),ch=[...gi.children],j=gi.querySelector('.gj');let P=null,state=0,t0=0,timers=[];
 function build(){const W=f.clientWidth,fr=f.getBoundingClientRect(),k=[$('#spkd'),$('#spkm')].find(e=>e.offsetParent!==null);if(!k)return;
  const kr=k.getBoundingClientRect(),jr=j.getBoundingClientRect(),fs=parseFloat(getComputedStyle(gi).fontSize),wr=f.querySelector('.wrap').getBoundingClientRect();
  const kx=kr.left-fr.left+kr.width/2,ky=kr.top-fr.top+kr.height/2,jx=jr.left-fr.left+jr.width*.62,jy=jr.top-fr.top+fs*.02;
  const narrow=W<=860,cols=f.querySelectorAll('.wrap>div'),c1=cols[0].querySelector('p:last-of-type').getBoundingClientRect(),c2=cols[1].getBoundingClientRect();
  const yA=40,yB=jy-34,P2=[];
  if(!narrow){const mb=cols[0].querySelector('.memb'),c0=(mb||cols[0]).getBoundingClientRect(),gx=(Math.max(c0.right,c1.right)+c2.left)/2-fr.left,a=Math.abs(kx-gx),c=24,yM=Math.max(c0.bottom-fr.top+28,Math.min(jy-40,(c0.bottom-fr.top+jy)/2));P2.push([kx,ky],[kx,yA-a],[gx,yA],[gx,yM-c],[gx-c,yM],[jx+c,yM],[jx,yM+c],[jx,jy])}
  else{const rx=W-10,a=Math.min(30,Math.abs(rx-kx));P2.push([kx,ky],[kx,yA-a],[kx+a,yA],[rx-a,yA],[rx,yA+a],[rx,yB-30],[rx-30,yB],[jx+30,yB],[jx,yB+30],[jx,jy])}
  const d='M'+P2.map(p=>p[0].toFixed(1)+' '+p[1].toFixed(1)).join('L');
  svg.setAttribute('height',fr.height);svg.style.height=fr.height+'px';
  svg.innerHTML=`<defs><linearGradient id="FG" gradientUnits="userSpaceOnUse" x1="0" y1="${ky}" x2="0" y2="${jy}"><stop offset="0" stop-color="#B4CC30"/><stop offset=".5" stop-color="#26A9DC"/><stop offset="1" stop-color="#B4CC30"/></linearGradient><radialGradient id="FH"><stop offset="0" stop-color="#B4CC30" stop-opacity=".6"/><stop offset="1" stop-color="#B4CC30" stop-opacity="0"/></radialGradient></defs><path class="gl" d="${d}"/><path class="ln" d="${d}"/><circle class="pad" cx="${jx}" cy="${jy}" r="8"/><g id="fhd" style="display:none"><circle r="22" fill="url(#FH)"/><circle r="5" fill="#fff" stroke="#B4CC30" stroke-width="2.5"/></g>`;
  const l=svg.querySelector('.ln'),g=svg.querySelector('.gl'),L=l.getTotalLength();[l,g].forEach(q=>{q.style.strokeDasharray=L+' '+(L+10);q.style.strokeDashoffset=state===2?0:L});
  P={l,g,L,hd:svg.querySelector('#fhd'),pad:svg.querySelector('.pad')};if(state===2)P.pad.classList.add('on')}
 const later=(ms,fn)=>timers.push(setTimeout(fn,ms));
 function play(){state=1;t0=performance.now();svg.classList.remove('rest');
  if(RM){done(0);return}}
 function land(){state=2;P.hd.style.display='none';P.pad.classList.add('on');j.classList.remove('hint');void j.offsetWidth;j.classList.add('lit');
  later(900,()=>{$('#fbrand').classList.add('glow');ch.forEach((c,i)=>later(i*55,()=>c!==j&&c.classList.add('w')))});
  later(4600,()=>{ch.forEach(c=>c.classList.remove('w'));$('#fbrand').classList.remove('glow');later(500,()=>{j.classList.remove('lit');P.pad.classList.remove('on');state=3;t0=performance.now()})})}
 function done(){if(!P)return;[P.l,P.g].forEach(q=>q.style.strokeDashoffset=0);land()}
 function reset(){timers.forEach(clearTimeout);timers=[];state=0;svg.classList.remove('rest');ch.forEach(c=>c.classList.remove('w'));j.classList.remove('lit');$('#fbrand').classList.remove('glow');if(P){[P.l,P.g].forEach(q=>q.style.strokeDashoffset=P.L);P.pad.classList.remove('on');P.hd.style.display='none'}}
 function tick(vh){if(!P)return;const gr=gi.getBoundingClientRect();
  if(state===0&&gr.bottom<vh-10&&gr.top>0)play();
  else if(state>0&&gr.top>vh+120)reset();
  if(state===1){const u=Math.min(1,(performance.now()-t0)/1500),e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2,d=P.L*(1-e);P.l.style.strokeDashoffset=d;P.g.style.strokeDashoffset=d;
   const q=P.l.getPointAtLength(P.L*e);P.hd.style.display='';P.hd.setAttribute('transform',`translate(${q.x} ${q.y})`);if(u>=1)land()}
  if(state===3){const u=Math.min(1,(performance.now()-t0)/1300),e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2,d=P.L*e;P.l.style.strokeDashoffset=d;P.g.style.strokeDashoffset=d;
   if(u<1){const q=P.l.getPointAtLength(P.L*(1-e));P.hd.style.display='';P.hd.setAttribute('transform',`translate(${q.x} ${q.y})`)}else{P.hd.style.display='none';state=4}}}
 return {build,tick}})();
/* ---------- build + loop ---------- */
function buildAll(){const z=$('#aiz');z.style.transform='';$('#cap').style.transform='';hero.org=null;scenes.forEach(s=>s.build());bands.forEach(b=>b.build());CIR.build();FT.build()}
let bt,lw=innerWidth,lh=innerHeight;addEventListener('resize',()=>{const w=innerWidth,h=innerHeight;if(w===lw&&Math.abs(h-lh)<160&&matchMedia('(pointer:coarse)').matches)return;lw=w;lh=h;clearTimeout(bt);bt=setTimeout(buildAll,150)});
document.fonts&&document.fonts.ready.then(buildAll);addEventListener('load',buildAll);buildAll();

let lenis=null;
if(!RM&&window.Lenis){lenis=new Lenis({lerp:.1,smoothWheel:true});
 $$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const t=$(a.getAttribute('href'));if(!t)return;e.preventDefault();$('#drawer').classList.remove('open');const off=t.classList.contains('scene')&&t.id!=='hero'?innerHeight*.15:0;lenis.scrollTo(t.id==='hero'?0:t,{offset:off,duration:1.8})}))}
else $$('#drawer a').forEach(a=>a.addEventListener('click',()=>$('#drawer').classList.remove('open')));

const nav=$('#nav'),gauge=$('#gauge'),chs=$$('[data-ch]');
$('#gbars').innerHTML=chs.map(()=>'<i><b></b></i>').join('');const gb=$$('#gbars b');
let lastY=0;
function frame(now){
 if(lenis)lenis.raf(now);
 const vh=innerHeight,y=scrollY;
 scenes.forEach(s=>tick(s,vh));CIR.tick(vh);FT.tick(vh);{const fr=$('#foot').getBoundingClientRect();gauge.style.opacity=fr.top<vh-140?0:1}
 bands.forEach(B=>{if(!B.l)return;const r=B.sec.getBoundingClientRect();if(r.bottom<-50||r.top>vh+50)return;const t=clamp((vh*.5-r.top)/B.ky);const d=B.L*(1-t);B.g.style.strokeDashoffset=d;B.l.style.strokeDashoffset=d;
  if(t>0&&t<1){const q=B.l.getPointAtLength(B.L*t);B.hd.style.display='';B.hd.setAttribute('transform',`translate(${q.x} ${q.y})`)}else B.hd.style.display='none';if(B.k)B.k.classList.toggle('on',t>=1)});
 nav.classList.toggle('solid',y>30);
 if(y>lastY+4&&y>vh)nav.classList.add('hide');else if(y<lastY-4)nav.classList.remove('hide');lastY=y;
 let cur=0;chs.forEach((c,i)=>{const r=c.getBoundingClientRect();if(r.top<=vh*.5)cur=i;const pr=c.classList.contains('scene')?clamp(-r.top/Math.max(1,r.height-vh)):clamp((vh-r.top)/(r.height));gb[i].style.transform=`scaleX(${pr})`});
 $('#gname').textContent=chs[cur].dataset.ch;
 const top=chs.find(c=>{const r=c.getBoundingClientRect();return r.top<=40&&r.bottom>40});
 const dk=(top&&top.dataset.dark==='1')||(!top&&scrollY+40>document.querySelector('footer').offsetTop);nav.classList.toggle('ondk',!!dk);gauge.classList.toggle('ondk',chs[cur].dataset.dark==='1');
 requestAnimationFrame(frame)}
requestAnimationFrame(frame);

/* controls */
$('#menu').addEventListener('click',()=>{const o=$('#drawer').classList.toggle('open');$('#menu').setAttribute('aria-expanded',o)});
window.__scenes=scenes;
}
