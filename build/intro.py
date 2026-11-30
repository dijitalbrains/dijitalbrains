"""Inject the intro ("power-on") animation into the homepage. Idempotent: re-running replaces the previous block."""
import re, sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from common import MARK, WORD, DIST

P = DIST / 'index.html'
s = open(P).read()
for a, b in [('<!--INTRO-CSS-->', '<!--/INTRO-CSS-->'), ('<!--INTRO-HTML-->', '<!--/INTRO-HTML-->'), ('<!--INTRO-JS-->', '<!--/INTRO-JS-->')]:
    s = re.sub(re.escape(a) + '.*?' + re.escape(b) + r'\n?', '', s, flags=re.S)

# mark geometry: the logo is an inverted triangle split down the middle (207 x 160)
LC = ['M43 12L36 19V34L48 26L56 34', 'M60 3V17L70 22V35', 'M83 3V44H68', 'M10 3L22 15']
RC = ['M164 12L171 19V34L159 26L151 34', 'M147 3V17L137 22V35', 'M124 3V44H139', 'M197 3L185 15']
LP = [(43, 12), (56, 34), (70, 35), (68, 44), (22, 15)]
RP = [(207 - x, y) for x, y in LP]

def paths(ds, cls):
    return ''.join(f'<path class="{cls}" pathLength="1" d="{d}"/>' for d in ds)
def pads(pts, cls):
    return ''.join(f'<circle class="{cls}" cx="{x}" cy="{y}" r="3.2"/>' for x, y in pts)

SVG = f'''<svg class="iv" viewBox="-12 -64 231 236" aria-hidden="true">
 <defs><linearGradient id="iGL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B4CC30"/><stop offset="1" stop-color="#68A042"/></linearGradient>
 <linearGradient id="iGR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26A9DC"/><stop offset="1" stop-color="#2F78BE"/></linearGradient>
 <radialGradient id="iSp"><stop offset="0" stop-color="#B4CC30" stop-opacity=".7"/><stop offset="1" stop-color="#B4CC30" stop-opacity="0"/></radialGradient></defs>
 <path class="stem" pathLength="1" d="M103.5 -52V0"/>
 <path class="ol l" pathLength="1" d="M101 0H1L101 157V0"/>
 <path class="ol r" pathLength="1" d="M106 0H206L106 157V0"/>
 <path class="in l" pathLength="1" d="M43 66H101"/><path class="in r" pathLength="1" d="M106 66H164"/>
 <path class="in l" pathLength="1" d="M63 68H90V110Z"/><path class="in r" pathLength="1" d="M144 68H117V110Z"/>
 {paths(LC, 'ck l')}{paths(RC, 'ck r')}{pads(LP, 'pd l')}{pads(RP, 'pd r')}
 <g class="spk"><circle r="16" fill="url(#iSp)"/><circle r="4.2" fill="#050B14" stroke="#B4CC30" stroke-width="2.4"/></g>
</svg>'''

CSS = r'''<!--INTRO-CSS-->
<style>
/* INTRO: the site powers on. A spark drops in, splits into the two halves of the mark (green and blue),
   traces the triangle and its circuits, the real logo lights up, the name types in, then the screen opens
   along the mark's centre line. Fixed timing (about 3.7s), not tied to loading. */
#intro{position:fixed;inset:0;z-index:200;pointer-events:auto;animation:iGone 0s 3.75s forwards}
html.nointro #intro{display:none}
html:not(.nointro):not(.introdone){overflow:hidden}
.ip{position:absolute;top:0;bottom:0;width:50.5%;background:#050B14;animation:iDoor .75s 2.97s cubic-bezier(.7,0,.2,1) forwards}
.ip:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(190,215,240,.13) 1px,transparent 1.3px);background-size:24px 24px;-webkit-mask-image:radial-gradient(60% 60% at var(--mx) 50%,#000,transparent);mask-image:radial-gradient(60% 60% at var(--mx) 50%,#000,transparent)}
.ip.l{left:0;--mx:100%;--d:-102%;background:radial-gradient(42% 55% at 100% 50%,rgba(180,204,48,.10),transparent 70%),#050B14;box-shadow:inset -1px 0 0 rgba(180,204,48,.1)}
.ip.r{right:0;--mx:0%;--d:102%;background:radial-gradient(42% 55% at 0% 50%,rgba(38,169,220,.12),transparent 70%),#050B14;box-shadow:inset 1px 0 0 rgba(38,169,220,.1)}
@keyframes iDoor{to{transform:translateX(var(--d))}}
.seam{position:absolute;left:50%;top:0;bottom:0;width:2px;margin-left:-1px;background:linear-gradient(#B4CC30,#26A9DC);box-shadow:0 0 18px 2px rgba(180,204,48,.5);transform:scaleY(0);opacity:0;animation:iSeam 1s 2.75s cubic-bezier(.6,0,.2,1) forwards}
@keyframes iSeam{0%{opacity:1;transform:scaleY(0)}30%{opacity:1;transform:scaleY(1)}55%{opacity:1}100%{opacity:0;transform:scaleY(1)}}
.ic{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0;animation:iOut .35s 2.7s ease-in forwards}
@keyframes iOut{to{opacity:0;transform:scale(.96)}}
.im{position:relative;width:clamp(132px,34vw,212px);aspect-ratio:207/160;margin-top:calc(clamp(132px,34vw,212px)*.3)}
.im .iv{position:absolute;left:-5.8%;top:-40%;width:111.6%;height:auto;overflow:visible}
.im img{position:absolute;inset:0;width:100%;height:100%;opacity:0;transform:scale(.94);filter:drop-shadow(0 0 0 rgba(180,204,48,0));animation:iLogo .7s 1.45s cubic-bezier(.2,.8,.2,1) forwards}
@keyframes iLogo{0%{opacity:0;transform:scale(.94)}60%{opacity:1;filter:drop-shadow(0 0 22px rgba(180,204,48,.55))}100%{opacity:1;transform:none;filter:drop-shadow(0 0 26px rgba(38,169,220,.28))}}
.iv path{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1}
.iv .stem{stroke:#B4CC30;stroke-width:2.6;animation:iDraw .32s .28s ease-in forwards,iFade .4s 1.6s forwards}
.iv .ol{stroke-width:2.6;animation:iDraw .78s .58s cubic-bezier(.45,0,.2,1) forwards,iFade .45s 1.62s forwards}
.iv .l{stroke:url(#iGL)}.iv .r{stroke:url(#iGR)}
.iv .in{stroke-width:2;animation:iDraw .5s .98s ease-out forwards,iFade .45s 1.62s forwards}
.iv .ck{stroke-width:2;animation:iDraw .45s 1.12s ease-out forwards,iFade .45s 1.62s forwards}
.iv .pd{fill:#050B14;stroke-width:1.8;opacity:0;transform-box:fill-box;transform-origin:center;animation:iPop .35s 1.42s cubic-bezier(.3,1.6,.5,1) forwards,iFade .45s 1.7s forwards}
.iv .pd.l{stroke:#68A042}.iv .pd.r{stroke:#26A9DC}
@keyframes iDraw{to{stroke-dashoffset:0}}
@keyframes iFade{to{opacity:0}}
@keyframes iPop{from{opacity:0;transform:scale(0)}to{opacity:1;transform:none}}
.iv .spk{opacity:0;animation:iSpark 1.5s .05s forwards}
@keyframes iSpark{0%{opacity:0;transform:translate(103.5px,-52px) scale(.2)}14%{opacity:1;transform:translate(103.5px,-52px) scale(1.25)}20%{transform:translate(103.5px,-52px) scale(1)}40%{opacity:1;transform:translate(103.5px,0) scale(1)}52%{opacity:1;transform:translate(103.5px,0) scale(1.5)}62%{opacity:0;transform:translate(103.5px,0) scale(.4)}100%{opacity:0}}
.iw{display:block;width:clamp(190px,52vw,300px);height:auto;margin-top:clamp(22px,4vh,32px);clip-path:inset(0 100% 0 0);animation:iType .6s 1.78s cubic-bezier(.6,0,.2,1) forwards}
@keyframes iType{to{clip-path:inset(0 0 0 0)}}
.it{margin:14px 0 0;font:600 15px/1 "Inter Tight",Inter,sans-serif;letter-spacing:-.01em;color:#A9B6C7;opacity:0;transform:translateY(8px);animation:iUp .5s 2.05s ease-out forwards}
.it i{color:#B4CC30;font-style:normal}
@keyframes iUp{to{opacity:1;transform:none}}
.ib{position:absolute;left:50%;bottom:max(40px,7vh);width:clamp(140px,30vw,200px);margin-left:calc(clamp(140px,30vw,200px)/-2);display:flex;align-items:center;gap:12px;font:500 11.5px/1 Inter,sans-serif;letter-spacing:.06em;color:#6F8097;font-variant-numeric:tabular-nums}
.ib b{flex:1;height:2px;border-radius:2px;background:rgba(190,215,240,.12);overflow:hidden;position:relative}
.ib b:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#B4CC30,#68A042,#26A9DC);transform-origin:left;transform:scaleX(0);animation:iBar 2.5s .1s cubic-bezier(.45,.05,.3,1) forwards}
@keyframes iBar{to{transform:scaleX(1)}}
/* the j of Dijital lights lime once the name is in */
.iw-w{position:relative;margin-top:clamp(22px,4vh,32px)}
.iw-w .iw{margin-top:0}
.ijw{position:absolute;inset:0;pointer-events:none;animation:iJg 1.2s 2.2s ease-out forwards}
.ij{position:absolute;inset:0;background:linear-gradient(#E3F06A,#B4CC30);-webkit-mask:var(--wm) 0 0/100% 100% no-repeat;mask:var(--wm) 0 0/100% 100% no-repeat;clip-path:inset(-20% 82.4% -20% 12.6%);opacity:0;animation:iJ .5s 2.2s cubic-bezier(.3,1.5,.5,1) forwards}
@keyframes iJ{0%{opacity:0;transform:translateY(0)}40%{opacity:1;transform:translateY(-7%)}100%{opacity:1;transform:none}}
@keyframes iJg{0%{filter:drop-shadow(0 0 0 rgba(180,204,48,0))}40%{filter:drop-shadow(0 0 14px rgba(200,222,58,.9))}100%{filter:drop-shadow(0 0 7px rgba(180,204,48,.55))}}
@keyframes iGone{to{visibility:hidden;pointer-events:none}}
#intro.skip{transition:opacity .35s;opacity:0;pointer-events:none}
@media (prefers-reduced-motion:reduce){#intro{display:none}}
</style>
<script>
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
</script>
<!--/INTRO-CSS-->
'''

HTML = f'''<!--INTRO-HTML-->
<div id="intro" aria-hidden="true">
 <div class="ip l"></div><div class="ip r"></div>
 <div class="ic">
  <div class="im">{SVG}<img src="data:image/png;base64,{MARK}" alt=""></div>
  <div class="iw-w"><img class="iw" src="data:image/png;base64,{WORD}" alt=""><span class="ijw"><span class="ij" style="--wm:url(data:image/png;base64,{WORD})"></span></span></div>
  <p class="it">Making Ideas Happen<i>.</i></p>
  <div class="ib"><b></b><span id="inum">000</span></div>
 </div>
 <span class="seam"></span>
</div>
<!--/INTRO-HTML-->
'''

JS = '''<!--INTRO-JS-->
<script>
(function(){var d=document.documentElement,it=document.getElementById('intro');if(!it||d.classList.contains('nointro'))return;
 var n=document.getElementById('inum'),t0=performance.now();
 (function step(now){var u=Math.min(1,(now-t0-100)/2500);u=u<0?0:u;var e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2;n.textContent=String(Math.round(e*100)).padStart(3,'0');if(u<1)requestAnimationFrame(step)})(t0);
 it.addEventListener('click',function(){it.classList.add('skip');setTimeout(function(){d.classList.add('introdone')},350)});
})();
</script>
<!--/INTRO-JS-->
'''

s = s.replace('</head>', CSS + '</head>', 1)
s = s.replace('<body>\n', '<body>\n' + HTML, 1)
s = s.replace('<main>', JS + '<main>', 1)
open(P, 'w').write(s)
print('intro ok')
