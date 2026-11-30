from common import *

def pic(src, alt, cls='', pos='50% 50%', extra=''):
    return f'<figure class="pic {cls}"{extra}><img src="img/{src}" alt="{alt}" loading="lazy" style="object-position:{pos}"></figure>'

STORY = """<figure class="story frame rv" id="pStory" role="img" aria-label="Illustration: a signal line running from a single code window in 2006, through collaboration and clients around the world, to AI today">
<svg viewBox="0 0 480 300" aria-hidden="true">
 <defs><linearGradient id="SGs" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="450" y2="0"><stop offset="0" stop-color="#B4CC30"/><stop offset=".45" stop-color="#68A042"/><stop offset=".75" stop-color="#26A9DC"/><stop offset="1" stop-color="#1E86C4"/></linearGradient>
 <radialGradient id="SGh"><stop offset="0" stop-color="#B4CC30" stop-opacity=".55"/><stop offset="1" stop-color="#B4CC30" stop-opacity="0"/></radialGradient>
 <pattern id="SGd" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#0A2850" fill-opacity=".09"/></pattern></defs>
 <rect width="480" height="300" fill="#F4F7FA"/><rect width="480" height="300" fill="url(#SGd)"/>
 <path class="gh" d="M40 220H125L175 170V150H240L280 190H345L395 140V90H450"/>
 <g class="stubs"><path class="st" pathLength="1" d="M300 190V236L320 256H352"/><path class="st" pathLength="1" d="M300 190V150L322 128"/><circle class="sp" cx="352" cy="256" r="5"/><circle class="sp" cx="322" cy="128" r="5"/></g>
 <path class="ln gw" pathLength="1" d="M40 220H125L175 170V150H240L280 190H345L395 140V90H450"/>
 <path class="ln" id="sPath" pathLength="1" d="M40 220H125L175 170V150H240L280 190H345L395 140V90H450"/>
 <circle class="end e0" cx="40" cy="220" r="6.5"/><circle class="end e1" cx="450" cy="90" r="6.5"/>
 <g class="chip c0"><rect x="12" y="238" width="56" height="27" rx="9"/><text x="40" y="256.5">2006</text></g>
 <g class="chip c1"><rect x="428" y="44" width="48" height="27" rx="9"/><text x="452" y="62.5">Today</text></g>
 <g class="nd n1" style="--d:.45s" transform="translate(82 220)"><rect class="tile" x="-26" y="-26" width="52" height="52" rx="14"/><path class="ic" d="M-7 -8L-15 0L-7 8M7 -8L15 0L7 8" stroke="#68A042"/><rect class="caret" x="-1.2" y="-9" width="2.4" height="18" rx="1.2" fill="#B4CC30"/></g>
 <g class="nd n2" style="--d:.9s" transform="translate(196 150)"><rect class="tile" x="-26" y="-26" width="52" height="52" rx="14"/><circle cx="-6" cy="-5" r="5.5" fill="none" stroke="#68A042" stroke-width="2.4"/><circle cx="7" cy="-5" r="5.5" fill="none" stroke="#26A9DC" stroke-width="2.4"/><path class="ic" d="M-15 12c1-6 5-9 9-9s8 3 9 9" stroke="#68A042"/><path class="ic" d="M-2 12c1-6 5-9 9-9s8 3 9 9" stroke="#26A9DC"/></g>
 <g class="nd n3" style="--d:1.35s" transform="translate(300 190)"><rect class="tile" x="-26" y="-26" width="52" height="52" rx="14"/><circle cx="0" cy="0" r="13" fill="none" stroke="#26A9DC" stroke-width="2.4"/><path class="ic" d="M-13 0H13" stroke="#26A9DC" stroke-width="1.8"/><ellipse class="spin" cx="0" cy="0" rx="6" ry="13" fill="none" stroke="#26A9DC" stroke-width="1.8"/></g>
 <g class="nd n4" style="--d:1.85s" transform="translate(395 90)"><rect class="tile dk" x="-28" y="-28" width="56" height="56" rx="15"/><circle class="ring" r="20" fill="none" stroke="#B4CC30" stroke-opacity=".35" stroke-width="1.6"/><path class="spark" d="M0 -14C2 -5 5 -2 14 0C5 2 2 5 0 14C-2 5 -5 2 -14 0C-5 -2 -2 -5 0 -14Z" fill="#B4CC30"/></g>
 <g id="sDot" style="opacity:0"><circle r="15" fill="url(#SGh)"/><circle r="4.5" fill="#fff" stroke="#B4CC30" stroke-width="2.4"/></g>
</svg></figure>"""


# people & culture mosaic: photos split by slanted seams; rows alternate the seam angle, like the logo's diagonal cuts
CUL = {
 'visit': ('culture-office-visit.jpg', 'Dijital Brains team welcoming a guest at the office', '50% 30%'),
 'gitex': ('culture-gitex.jpg', 'Dijital Brains at GITEX Global Dev Slam', '62% 40%'),
 'tunnel': ('culture-trip-tunnel.jpg', 'Team trip: the Dijital Brains team at a historic tunnel', '50% 80%'),
 'dinner': ('culture-team-dinner.jpg', 'Team dinner', '50% 45%'),
 'night': ('culture-trip-night.jpg', 'Team setting off on a trip', '50% 62%'),
 'lake': ('culture-trip-lake.jpg', 'Team trip to the lake', '50% 42%'),
 'snow': ('culture-trip-snow.jpg', 'Team trip to the snow-covered north', '50% 58%'),
 'celeb': ('culture-celebration.jpg', 'Independence Day celebration at the office', '50% 58%'),
 'cake': ('culture-cake.jpg', 'Celebrating together at the office', '50% 48%'),
}
def mos(rows, cls):
    o = f'<div class="mos {cls}">'
    n = 0
    for h, rev, items in rows:
        o += f'<div class="mrow{" rev" if rev else ""}{" one" if len(items) == 1 else ""}" style="--h:{h}px">'
        for k, f in items:
            src, alt, pos = CUL[k]
            o += f'<figure class="tl" style="--f:{f};--i:{n}"><img src="img/{src}" alt="{alt}" loading="lazy" style="object-position:{pos}"></figure>'
            n += 1
        o += '</div>'
    return o + '</div>'
MOS_D = mos([(330, 0, [('visit', 1.5), ('tunnel', .8), ('celeb', 1.2)]), (270, 1, [('lake', 1.3), ('dinner', 1), ('gitex', 1.1)]), (300, 0, [('snow', 1.2), ('night', 1), ('cake', 1.1)])], 'mos-d')
MOS_M = mos([(210, 0, [('visit', 1)]), (200, 1, [('tunnel', .85), ('celeb', 1.15)]), (150, 0, [('lake', 1), ('dinner', 1)]), (150, 1, [('gitex', 1.1), ('snow', .9)]), (150, 0, [('night', 1), ('cake', 1)])], 'mos-m')

CSS = r'''
.pic{position:relative;margin:0;border-radius:22px;overflow:hidden;background:var(--bg2);border:1px solid var(--line)}
.pic img{display:block;width:100%;height:100%;object-fit:cover}
.pic.wide{aspect-ratio:16/10}.pic.tall{aspect-ratio:4/5}
.pic.frame{transition:border-color .7s,box-shadow .7s}
.pic.frame.on{border-color:rgba(104,160,66,.55);box-shadow:0 30px 60px -36px rgba(104,160,66,.6)}
.dk .pic{border-color:rgba(190,215,240,.12)}
/* event: text + photo strip */
.evt{display:grid;row-gap:26px;margin-top:56px;padding-top:44px;border-top:1px solid rgba(190,215,240,.12)}
.evt .eb{font-size:12.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--lime)}
.evt h3{font-size:clamp(26px,6.6vw,34px);letter-spacing:-.03em;margin-top:10px;color:#EEF3F8}
.evt p{color:#A9B6C7;font-size:16px;line-height:1.65;margin-top:14px;max-width:56ch}
.strip{display:grid;grid-auto-flow:column;grid-auto-columns:68%;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;margin-right:-20px;padding-right:20px;padding-bottom:6px;scrollbar-width:none}
.strip::-webkit-scrollbar{display:none}
.strip .pic{aspect-ratio:3/4;scroll-snap-align:start;border-radius:18px}
.sw{font-size:12.5px;color:#8C9CB1;display:flex;align-items:center;gap:8px}
.sw:before{content:"";width:22px;height:1.5px;background:currentColor}
.solo{max-width:760px}
/* about hero: a line that has been growing since 2006 */
#grow .gr{stroke:rgba(190,215,240,.08);stroke-width:1}
#grow .ar{fill:url(#GA);opacity:0;animation:fade 1.2s 1.4s forwards}
#grow .gw{fill:none;stroke:url(#GG);stroke-width:12;opacity:.14;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:draw 2.2s .3s var(--ease) forwards}
#grow .cv{fill:none;stroke:url(#GG);stroke-width:4;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:draw 2.2s .3s var(--ease) forwards}
#grow .pd{fill:#050B14;stroke-width:4}
#grow .p0{stroke:#B4CC30}#grow .p1{stroke:#26A9DC;opacity:0;animation:fade .5s 2.3s forwards}
#grow .lb rect{fill:#0B1625;stroke:rgba(190,215,240,.2)}
#grow .lb text{font:600 17px "Inter Tight",Inter,sans-serif;fill:#EEF3F8}
#grow .l1{opacity:0;animation:fade .6s 2.4s forwards}
@keyframes draw{to{stroke-dashoffset:0}}@keyframes fade{to{opacity:1}}
.two{display:grid;row-gap:36px}
.ph.wide{aspect-ratio:16/10}
.ph.tall{aspect-ratio:4/5}
.ph.land{aspect-ratio:4/3}

/* our story: one signal from a code window (2006) through collaboration and clients worldwide to AI (today) */
.story{margin:0;border-radius:22px;overflow:hidden;border:1px solid var(--line);aspect-ratio:16/10;background:#F4F7FA}
.story svg{display:block;width:100%;height:100%}
.story .gh{fill:none;stroke:#D5DDE5;stroke-width:2;stroke-dasharray:2 6;stroke-linecap:round}
.story .ln{fill:none;stroke:url(#SGs);stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 2.3s cubic-bezier(.45,0,.2,1) .2s}
.story .ln.gw{stroke-width:11;opacity:.14}
.story.in .ln{stroke-dashoffset:0}
.story .st{fill:none;stroke:#26A9DC;stroke-opacity:.55;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .8s ease-out 1.7s}
.story.in .st{stroke-dashoffset:0}
.story .sp{fill:#fff;stroke:#26A9DC;stroke-width:2;opacity:0;transition:opacity .4s 2.3s}
.story.in .sp{opacity:1}
.story .end{fill:#fff;stroke-width:3}.story .e0{stroke:#B4CC30}.story .e1{stroke:#1E86C4;opacity:0;transition:opacity .4s 2.4s}
.story.in .e1{opacity:1}
.story .chip rect{fill:#fff;stroke:#DCE3EA}.story .chip text{font:600 13.5px "Inter Tight",Inter,sans-serif;fill:#0A1626;text-anchor:middle}
.story .c1{opacity:0;transition:opacity .5s 2.5s}.story.in .c1{opacity:1}
.story .nd .tile{fill:#fff;stroke:#DCE3EA;stroke-width:1.5}
.story .nd .tile.dk{fill:#0B1625;stroke:#0B1625}
.story .nd .ic{fill:none;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.story .nd>*{opacity:0;transform:scale(.6);transform-box:fill-box;transform-origin:center;transition:opacity .5s,transform .7s cubic-bezier(.3,1.5,.5,1);transition-delay:var(--d)}
.story.in .nd>*{opacity:1;transform:none}
.story .nd .ring{transform-origin:center}
.story.in .nd .ring{animation:sRing 2.8s ease-out 2.6s infinite}
@keyframes sRing{0%{opacity:.9;transform:scale(.8)}100%{opacity:0;transform:scale(1.5)}}
.story.in .nd .spark{animation:sSpark 2.8s ease-in-out 2.6s infinite}
@keyframes sSpark{50%{transform:scale(1.18) rotate(45deg)}}
.story.in .nd .spin{animation:sSpin 3.2s ease-in-out 1.8s infinite}
@keyframes sSpin{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.12)}}
.story.in .nd .caret{animation:sBlink 1.1s steps(1) 1s infinite}
@keyframes sBlink{50%{opacity:0}}

/* people & culture mosaic */
.cul .intro2{display:grid;row-gap:20px}
.mosw{margin-top:44px;border-radius:22px;overflow:hidden}
.mos{display:grid;gap:var(--g)}
.mos-d{display:none}
.mos{--d:22px;--g:8px}
.mrow{display:flex;height:var(--h)}
.tl{position:relative;margin:0;flex:var(--f) 1 0;min-width:0;margin-left:calc(var(--g) - var(--d));overflow:hidden;background:#DCE3EA;
 clip-path:polygon(var(--d) 0,100% 0,calc(100% - var(--d)) 100%,0 100%);
 opacity:0;transform:translateY(24px);transition:opacity .9s var(--ease),transform 1.1s var(--ease),flex-grow .8s var(--ease);transition-delay:calc(var(--i)*70ms),calc(var(--i)*70ms),0s}
.tl:first-child{margin-left:0;clip-path:polygon(0 0,100% 0,calc(100% - var(--d)) 100%,0 100%)}
.tl:last-child{clip-path:polygon(var(--d) 0,100% 0,100% 100%,0 100%)}
.mrow.rev .tl{clip-path:polygon(0 0,calc(100% - var(--d)) 0,100% 100%,var(--d) 100%)}
.mrow.rev .tl:first-child{clip-path:polygon(0 0,calc(100% - var(--d)) 0,100% 100%,0 100%)}
.mrow.rev .tl:last-child{clip-path:polygon(0 0,100% 0,100% 100%,var(--d) 100%)}
.mrow.one .tl{clip-path:none}
.tl img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.08);transition:transform 1.4s var(--ease)}
.tl:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 55%,rgba(5,11,20,.28));pointer-events:none;transition:opacity .6s}
.mosw.in .tl{opacity:1;transform:none}
.mosw.in .tl img{transform:scale(1)}
@media (min-width:861px){
 .cul .intro2{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);column-gap:70px;align-items:start}
 .mosw{margin-top:70px}
 .mos-m{display:none}.mos-d{display:grid}
 .mos{--d:44px;--g:12px}
 .mrow:hover .tl:hover{flex-grow:calc(var(--f)*1.65)}
 .tl:hover img{transform:scale(1.05)}
 .tl:hover:after{opacity:0}
}
@media (prefers-reduced-motion:reduce){.tl{opacity:1;transform:none}.tl img{transform:none}}
/* founder spotlight */
.lead-sec .two{align-items:start}
.pt{max-width:420px}
.dk .body p{color:#A9B6C7}
.ph.frame{transition:border-color .7s,box-shadow .7s}
.ph.frame.on{border-color:rgba(104,160,66,.55);box-shadow:0 30px 60px -36px rgba(104,160,66,.6)}
/* closing link */
.cta .big{display:inline-flex;align-items:center;gap:18px;flex-wrap:wrap}
.cta .big i{width:64px;height:64px;border-radius:50%;display:grid;place-items:center;background:var(--green);color:#fff;transition:transform .5s var(--ease);flex:none}
.cta .big i svg{width:24px;height:24px}
.cta .big:hover i{transform:rotate(-45deg)}
.cta .spk2{top:calc(clamp(40px,11vw,60px)*.5)}
@media (min-width:861px){
 .two{grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:80px;align-items:center}
 .two.rev>:first-child{order:2}
 .lead-sec .two{grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);align-items:center}
 .evt{grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);column-gap:70px;align-items:center;margin-top:90px;padding-top:70px}
 .strip{grid-auto-flow:row;grid-template-columns:repeat(3,minmax(0,1fr));overflow:visible;margin-right:0;padding:0;gap:16px}
 .strip .pic:nth-child(2){transform:translateY(28px)}
 .sw{display:none}
 .cta .spk2{top:calc(clamp(56px,6.2vw,104px)*.5)}
 .cta h2{font-size:clamp(56px,6.2vw,104px)}
 .cta .big i{width:96px;height:96px}.cta .big i svg{width:34px;height:34px}
}
'''

GROW = '''<svg id="grow" viewBox="0 0 520 400" preserveAspectRatio="xMidYMid meet"><defs>
<linearGradient id="GG" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#B4CC30"/><stop offset=".55" stop-color="#68A042"/><stop offset="1" stop-color="#26A9DC"/></linearGradient>
<linearGradient id="GA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26A9DC" stop-opacity=".22"/><stop offset="1" stop-color="#26A9DC" stop-opacity="0"/></linearGradient></defs>
<g class="gr"><path d="M30 340H500M30 270H500M30 200H500M30 130H500M30 60H500"/><path d="M30 40V340M147 40V340M265 40V340M382 40V340M500 40V340"/></g>
<path class="ar" d="M40 330C120 326 170 300 220 262S320 170 370 128 450 70 486 58V340H40Z"/>
<path class="gw" pathLength="1" d="M40 330C120 326 170 300 220 262S320 170 370 128 450 70 486 58"/>
<path class="cv" pathLength="1" d="M40 330C120 326 170 300 220 262S320 170 370 128 450 70 486 58"/>
<circle class="pd p0" cx="40" cy="330" r="10"/><circle class="pd p1" cx="486" cy="58" r="10"/>
<g class="lb"><rect x="22" y="268" width="72" height="34" rx="10"/><text x="58" y="291" text-anchor="middle">2006</text></g>
<g class="lb l1"><rect x="420" y="2" width="80" height="34" rx="10"/><text x="460" y="25" text-anchor="middle">Today</text></g>
</svg>'''

BODY = f'''<section class="phero dk" data-dark="1">
 <div class="cont"><div class="grid">
  <div><h1 class="t1 rv" data-node data-c="#26A9DC">Built on Experience<i class="dot">.</i> Driven by Possibilities<i class="dot">.</i></h1>
  <p class="lead rv">Since 2006, Dijital Brains has grown from an independent software development practice into a dedicated engineering team helping businesses turn ideas into reliable digital solutions.</p></div>
  <div class="hvis" aria-hidden="true">{GROW}</div>
 </div></div>
</section>
<section class="sec" aria-labelledby="story">
 <div class="cont"><div class="two">
  <div class="body"><h2 class="h2 rv" id="story" data-node data-c="#68A042">Our Story</h2>
   <div class="rv" style="margin-top:24px"><p>What started with a passion for software engineering has evolved into years of collaboration with businesses around the world.</p>
   <p>Throughout our journey, we've embraced new technologies, solved diverse engineering challenges, and built lasting client relationships. Today, we continue that journey by combining our software engineering foundation with emerging AI capabilities.</p></div></div>
  {STORY}
 </div></div>
</section>
<section class="sec dk lead-sec" data-dark="1" aria-labelledby="lead">
 <div class="cont">
  <div class="two">
   {pic('ceo.jpg','Usman Afzal, CEO of Dijital Brains, at GITEX Global Dev Slam','tall pt rv','50% 22%')}
   <div class="body"><h2 class="h2 rv" id="lead" data-node data-c="#26A9DC">Founder &amp; Leadership</h2>
    <div class="rv" style="margin-top:24px"><p>Dijital Brains was founded by Usman Afzal, a software engineer with extensive experience in software development and technical leadership.</p>
    <p>Holding an MS in Computer Software Engineering from NUST, he remains actively involved in solution architecture, technical decisions, and the company's engineering direction.</p></div></div>
  </div>
  <div class="evt" id="gal">
   <div class="rv"><span class="eb">In collaboration with atomcamp</span>
    <h3 data-node data-c="#B4CC30">Data Science and AI: The Science of the Future</h3>
    <p>A seminar where industry leaders and academics, including Usman Afzal, CEO of Dijital Brains, shared insights on bringing Data Science and AI into business, from freelancing and career opportunities to the impact of these technologies on the textile industry.</p></div>
   <div class="rv"><div class="strip">
    {pic('event2.jpg','Usman Afzal speaking at the Data Science and AI seminar','frame','62% 50%')}
    {pic('event3.jpg','Usman Afzal addressing the seminar audience','frame','50% 45%')}
    {pic('event1.jpg','Usman Afzal on stage during the seminar','frame','50% 40%')}
   </div><span class="sw">Swipe for more</span></div>
  </div>
 </div>
</section>
<section class="sec alt cul" aria-labelledby="people">
 <div class="cont">
  <div class="intro2 body"><h2 class="h2 rv" id="people" data-node data-to="#culture" data-c="#68A042">Our People. Our Culture<i class="dot">.</i></h2>
   <div class="rv"><p>We're a close-knit team of software engineers, mobile developers, quality assurance professionals, and designers who believe great solutions come from working together.</p>
   <p>Our strength lies in combining technical expertise, adaptability, and a shared commitment to our clients.</p>
   <p>Beyond the work, we make time for each other: celebrating milestones in the office, sharing meals, representing Dijital Brains at tech events and heading out on team trips, from lakeside escapes to the snow-covered north. It's how strong teams are built, together.</p></div></div>
  <div class="mosw rv" id="culture" role="group" aria-label="Life at Dijital Brains: team photos">{MOS_D}{MOS_M}</div>
 </div>
</section>
<section class="sec" aria-labelledby="work">
 <div class="cont"><div class="two">
  <div class="body"><h2 class="h2 rv" id="work" data-node data-c="#26A9DC">Our Workplace</h2>
   <div class="rv" style="margin-top:24px"><p>Based in Faisalabad, Pakistan, our office is where ideas become conversations, challenges become solutions, and teamwork drives progress.</p></div></div>
  {pic('office.jpg','Dijital Brains office in Faisalabad','wide frame rv','50% 50%',' id="pWork"')}
 </div></div>
</section>
<section class="cta" data-dark="1">
 <div class="cont">
  <span class="spk2" data-end></span>
  <h2 class="rv"><a class="big" href="contact.html">Let's Work Together <i><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 8h10M9 4l4 4-4 4"/></svg></i></a></h2>
 </div>
</section>
'''

JS_STORY = '''<script>
(function(){const f=document.getElementById('pStory'),p=document.getElementById('sPath'),dot=document.getElementById('sDot');if(!f||!p||!dot)return;
 const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let t0=null;const L=p.getTotalLength();
 (function run(now){if(!RM&&f.classList.contains('in')){if(t0===null)t0=now+2700;const t=(now-t0)/3600;
  if(t>=0){const u=t%1.25;if(u<1){const e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2,q=p.getPointAtLength(L*e);dot.style.opacity=Math.min(1,u*8,(1-u)*8);dot.setAttribute('transform','translate('+q.x+' '+q.y+')')}else dot.style.opacity=0}}
  requestAnimationFrame(run)})(performance.now());
})();
</script>'''

html = page('About Us — Dijital Brains', 'Founder-led software engineering company in Faisalabad, Pakistan, building software since 2006.',
            'about.html', CSS, BODY, JS_STORY)
open(DIST / 'about.html', 'w').write(html)
print('about ok', len(html))
