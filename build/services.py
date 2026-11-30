from common import *

CSS = r'''
/* services hero chip */
#chip .tb{fill:none;stroke:rgba(190,215,240,.13);stroke-width:5;stroke-linecap:round;stroke-linejoin:round}
#chip .tr{fill:none;stroke:url(#CGc);stroke-width:5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;animation:draw 1.4s var(--ease) forwards;animation-delay:var(--d)}
#chip .pu{fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;stroke-dasharray:.05 .95;stroke-dashoffset:1;opacity:0;animation:pulse 3.2s linear infinite;animation-delay:calc(var(--d) + 1.6s)}
#chip .pad{fill:#050B14;stroke:rgba(190,215,240,.25);stroke-width:5;animation:padon .5s forwards;animation-delay:calc(var(--d) + 1.1s)}
#chip .tile{fill:#0B1625;stroke:#26A9DC;stroke-width:2}
#chip .halo{fill:url(#chipHalo);opacity:.5;animation:halo 3s ease-in-out infinite}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes pulse{0%{opacity:0;stroke-dashoffset:1}10%{opacity:1}60%{opacity:1;stroke-dashoffset:.05}61%,100%{opacity:0}}
@keyframes padon{to{stroke:var(--pc)}}
@keyframes halo{50%{opacity:.85}}
/* service cards */
.svcs{padding-top:72px}
.svc{position:relative;scroll-margin-top:90px}
.svc+.svc{margin-top:24px}
.card{position:relative;background:#fff;border:1.5px solid var(--line);border-radius:24px;padding:22px 20px 20px;display:grid;gap:22px;transition:border-color .7s,box-shadow .7s}
.card.on{border-color:color-mix(in srgb,var(--c) 60%,transparent);box-shadow:0 34px 64px -38px var(--c)}
.no{width:46px;height:46px;border-radius:14px;display:grid;place-items:center;font:600 16px "Inter Tight",Inter,sans-serif;color:var(--c);background:color-mix(in srgb,var(--c) 14%,#fff);transition:all .6s}
.card.on .no{background:var(--c);color:#fff}
.card h2{font-size:clamp(27px,7.2vw,34px);letter-spacing:-.035em;margin-top:18px}
.card p{margin-top:12px;color:var(--mute);font-size:16.5px;line-height:1.65;max-width:46ch}
.ill{border-radius:18px;background:var(--bg2);overflow:hidden}
.ill svg{display:block;width:100%;height:auto}
.ill .a{opacity:0;transform:translateY(14px);transition:opacity .8s var(--ease),transform 1s var(--ease);transition-delay:var(--d,0s)}
.on .ill .a{opacity:1;transform:none}
.ill .g{transform-box:fill-box;transform-origin:50% 100%;transform:scaleY(.15);transition:transform 1.1s var(--ease);transition-delay:var(--d,0s)}
.on .ill .g{transform:none}
.ill .fl{stroke-dasharray:5 7;animation:flow 1.2s linear infinite;animation-play-state:paused}
.on .ill .fl{animation-play-state:running}
@keyframes flow{to{stroke-dashoffset:-24}}
/* quiet loops shared by all five cards; they run while the card is lit */
.ill .lp{animation-play-state:paused!important}
.on .ill .lp{animation-play-state:running!important}
.ill .pr{transform-box:fill-box;transform-origin:center;opacity:0;animation:pring 2.6s ease-out infinite}
@keyframes pring{0%{opacity:.55;transform:scale(.7)}100%{opacity:0;transform:scale(2.3)}}
.ill .bl{animation:blink 2.4s ease-in-out infinite;animation-delay:var(--b,0s)}
@keyframes blink{0%,100%{opacity:.3}50%{opacity:.85}}
.ill .gr{transform-box:fill-box;transform-origin:0 50%;animation:grow 3s cubic-bezier(.5,0,.2,1) infinite}
@keyframes grow{0%{transform:scaleX(.15)}65%,100%{transform:scaleX(1)}}
.ill .fl2{animation:flow2 1.4s linear infinite}
@keyframes flow2{to{stroke-dashoffset:-18}}
/* the specialist offer: same rail, its own night card */
.svc.sp .card{background:#050B14;border-color:rgba(180,204,48,.25);color:#EEF3F8;--line:rgba(190,215,240,.1)}
.svc.sp .card.on{border-color:var(--lime);box-shadow:0 40px 80px -36px rgba(180,204,48,.55)}
.svc.sp .card p{color:#A9B6C7}
.svc.sp .no{background:rgba(180,204,48,.14)}
.svc.sp .ill{background:#0B1625}
.cta .spk2{top:calc(clamp(40px,11vw,60px)*.5)}
@media (min-width:861px){
 .svcs{padding-top:110px}
 .svc+.svc{margin-top:40px}
 .card{grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:60px;padding:48px;align-items:center}
 .card h2{font-size:clamp(32px,2.9vw,46px);margin-top:26px}
 .card p{font-size:18px}
 .svc.sp{margin-top:64px}
 .svc.sp .card{padding:60px 56px}
 .cta .spk2{top:calc(clamp(60px,7.6vw,128px)*.5)}
}
'''

def card(i, title, desc, color, ill, sp=False):
    return f'''<article class="svc{' sp' if sp else ''}" id="svc-{i}" style="--c:{color}">
  <div class="card rv" id="c{i}">
   <div class="tx"><span class="no">0{i}</span><h2 data-node data-to="#c{i}" data-c="{color}">{title}</h2><p>{desc}</p></div>
   <div class="ill" aria-hidden="true">{ill}</div>
  </div>
 </article>
'''

ILL1 = '''<svg viewBox="0 0 360 240"><rect x="18" y="18" width="324" height="204" rx="14" fill="#fff" stroke="#DCE3EA"/><path d="M18 32a14 14 0 0 1 14-14h296a14 14 0 0 1 14 14v14H18z" fill="#EEF2F6"/>
<circle cx="36" cy="32" r="4" fill="#D5DDE5"/><circle cx="50" cy="32" r="4" fill="#D5DDE5"/><circle cx="64" cy="32" r="4" fill="#D5DDE5"/>
<rect x="18" y="46" width="74" height="176" fill="#F7F9FB"/><rect x="32" y="64" width="44" height="7" rx="3.5" fill="var(--c)"/><rect x="32" y="84" width="38" height="7" rx="3.5" fill="#DCE3EA"/><rect x="32" y="104" width="42" height="7" rx="3.5" fill="#DCE3EA"/><rect x="32" y="124" width="34" height="7" rx="3.5" fill="#DCE3EA"/>
<g class="a" style="--d:.1s"><rect x="108" y="62" width="62" height="38" rx="8" fill="#fff" stroke="#E4EAF0"/><rect x="118" y="72" width="26" height="6" rx="3" fill="#C9D3DD"/><rect x="118" y="84" width="38" height="8" rx="4" fill="var(--c)"/></g>
<g class="a" style="--d:.2s"><rect x="180" y="62" width="62" height="38" rx="8" fill="#fff" stroke="#E4EAF0"/><rect x="190" y="72" width="26" height="6" rx="3" fill="#C9D3DD"/><rect x="190" y="84" width="30" height="8" rx="4" fill="#26A9DC"/></g>
<g class="a" style="--d:.3s"><rect x="252" y="62" width="74" height="38" rx="8" fill="#fff" stroke="#E4EAF0"/><path d="M262 92l12-10 10 6 14-14 18 8" fill="none" stroke="#68A042" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path class="fl lp" d="M262 92l12-10 10 6 14-14 18 8" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/><circle class="pr lp" cx="316" cy="82" r="4" fill="none" stroke="#68A042" stroke-width="2"/><circle cx="316" cy="82" r="3.2" fill="#68A042"/></g>
<g class="a" style="--d:.4s"><rect x="108" y="114" width="218" height="22" rx="6" fill="#F7F9FB"/><rect x="118" y="122" width="70" height="6" rx="3" fill="#C9D3DD"/><rect x="208" y="122" width="44" height="6" rx="3" fill="#DCE3EA"/><rect class="bl lp" style="--b:0s" x="282" y="119" width="34" height="12" rx="6" fill="var(--c)" opacity=".35"/></g>
<g class="a" style="--d:.5s"><rect x="108" y="142" width="218" height="22" rx="6" fill="#fff"/><rect x="118" y="150" width="58" height="6" rx="3" fill="#C9D3DD"/><rect x="208" y="150" width="52" height="6" rx="3" fill="#DCE3EA"/><rect class="bl lp" style="--b:.8s" x="282" y="147" width="34" height="12" rx="6" fill="#26A9DC" opacity=".35"/></g>
<g class="a" style="--d:.6s"><rect x="108" y="170" width="218" height="22" rx="6" fill="#F7F9FB"/><rect x="118" y="178" width="78" height="6" rx="3" fill="#C9D3DD"/><rect x="208" y="178" width="38" height="6" rx="3" fill="#DCE3EA"/><rect class="bl lp" style="--b:1.6s" x="282" y="175" width="34" height="12" rx="6" fill="#68A042" opacity=".35"/></g>
</svg>'''

ILL2 = '''<svg viewBox="0 0 360 240"><ellipse cx="180" cy="222" rx="120" ry="8" fill="#0A1626" opacity=".06"/>
<rect x="92" y="26" width="104" height="196" rx="20" fill="#0B1625"/><rect x="100" y="38" width="88" height="172" rx="13" fill="#12243A"/><rect x="128" y="30" width="32" height="5" rx="2.5" fill="#22344A"/>
<rect x="110" y="50" width="44" height="7" rx="3.5" fill="#B4CC30"/><rect x="110" y="66" width="68" height="44" rx="9" fill="#26A9DC"/><rect x="110" y="118" width="68" height="16" rx="6" fill="#1B3048"/><rect x="110" y="140" width="68" height="16" rx="6" fill="#1B3048"/><rect x="110" y="162" width="68" height="16" rx="6" fill="#1B3048"/><circle class="pr lp" style="animation-delay:1.3s" cx="144" cy="196" r="6" fill="none" stroke="#68A042" stroke-width="2"/><circle cx="144" cy="196" r="6" fill="#68A042"/>
<g class="a" style="--d:.25s"><rect x="170" y="44" width="104" height="182" rx="20" fill="#fff" stroke="#DCE3EA" stroke-width="1.5"/><rect x="178" y="56" width="88" height="158" rx="13" fill="#F4F7FA"/>
<circle class="pr lp" cx="200" cy="80" r="12" fill="none" stroke="var(--c)" stroke-width="2"/><circle cx="200" cy="80" r="12" fill="var(--c)" opacity=".85"/><rect x="218" y="72" width="38" height="6" rx="3" fill="#C9D3DD"/><rect x="218" y="84" width="26" height="6" rx="3" fill="#DCE3EA"/>
<rect x="188" y="104" width="68" height="34" rx="8" fill="#fff"/><rect x="196" y="112" width="40" height="6" rx="3" fill="#C9D3DD"/><rect x="196" y="124" width="26" height="6" rx="3" fill="#26A9DC"/>
<rect x="188" y="146" width="68" height="34" rx="8" fill="#fff"/><rect x="196" y="154" width="46" height="6" rx="3" fill="#C9D3DD"/><rect x="196" y="166" width="46" height="6" rx="3" fill="#E2E8F0"/><rect class="gr lp" x="196" y="166" width="46" height="6" rx="3" fill="#B4CC30"/>
<rect x="196" y="192" width="52" height="12" rx="6" fill="#0A1626"/></g></svg>'''

ILL3 = '''<svg viewBox="0 0 360 240">
<g class="a" style="--d:.05s"><rect x="28" y="58" width="78" height="96" rx="10" fill="#fff" stroke="#DCE3EA"/><rect x="40" y="72" width="44" height="6" rx="3" fill="#C9D3DD"/><rect x="40" y="86" width="54" height="5" rx="2.5" fill="#E2E8F0"/><rect x="40" y="98" width="50" height="5" rx="2.5" fill="#E2E8F0"/><rect x="40" y="110" width="54" height="5" rx="2.5" fill="#E2E8F0"/></g>
<g class="a" style="--d:.15s"><rect x="40" y="96" width="78" height="96" rx="10" fill="#fff" stroke="#DCE3EA"/><rect x="52" y="110" width="40" height="6" rx="3" fill="var(--c)" opacity=".6"/><rect x="52" y="124" width="54" height="5" rx="2.5" fill="#E2E8F0"/><rect x="52" y="136" width="46" height="5" rx="2.5" fill="#E2E8F0"/><rect x="52" y="148" width="54" height="5" rx="2.5" fill="#E2E8F0"/></g>
<path class="fl" d="M120 140H160" stroke="var(--c)" stroke-width="2.5" fill="none" stroke-linecap="round"/><path class="fl" d="M210 110l24-24h20" stroke="#68A042" stroke-width="2.5" fill="none" stroke-linecap="round"/><path class="fl" d="M210 160l24 24h20" stroke="#26A9DC" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<circle cx="186" cy="136" r="34" fill="#0B1625"/><circle cx="186" cy="136" r="44" fill="none" stroke="var(--c)" stroke-opacity=".3" stroke-width="2"/><path d="M186 114c3 14 8 19 22 22-14 3-19 8-22 22-3-14-8-19-22-22 14-3 19-8 22-22z" fill="#B4CC30"/>
<g class="a" style="--d:.35s"><rect x="256" y="64" width="82" height="40" rx="14" fill="#fff" stroke="#DCE3EA"/><rect x="268" y="77" width="52" height="6" rx="3" fill="#C9D3DD"/><rect x="268" y="89" width="34" height="6" rx="3" fill="#E2E8F0"/></g>
<g class="a" style="--d:.5s"><rect x="256" y="166" width="82" height="40" rx="14" fill="var(--c)"/><rect x="268" y="179" width="56" height="6" rx="3" fill="#fff" opacity=".85"/><rect x="268" y="191" width="38" height="6" rx="3" fill="#fff" opacity=".6"/></g>
</svg>'''

ILL4 = '''<svg viewBox="0 0 360 240"><path d="M30 206H330" stroke="#DCE3EA" stroke-width="2"/>
<rect class="g" style="--d:.05s" x="44" y="152" width="64" height="54" rx="10" fill="#fff" stroke="#DCE3EA"/>
<rect class="g" style="--d:.2s" x="148" y="104" width="64" height="102" rx="10" fill="#26A9DC" opacity=".85"/>
<rect class="g" style="--d:.35s" x="252" y="50" width="64" height="156" rx="10" fill="var(--c)"/>
<g class="a" style="--d:.6s"><path class="fl2 lp" d="M76 138L180 90L284 36" fill="none" stroke="#0A1626" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="2 7"/><circle class="pr lp" cx="284" cy="36" r="7" fill="none" stroke="#1E86C4" stroke-width="2.5"/><circle cx="76" cy="138" r="7" fill="#fff" stroke="#68A042" stroke-width="3.5"/><circle cx="180" cy="90" r="7" fill="#fff" stroke="#26A9DC" stroke-width="3.5"/><circle cx="284" cy="36" r="7" fill="#fff" stroke="#1E86C4" stroke-width="3.5"/></g>
<rect x="56" y="168" width="40" height="6" rx="3" fill="#C9D3DD"/><rect x="56" y="182" width="26" height="6" rx="3" fill="#E2E8F0"/>
</svg>'''

ILL5 = '''<svg viewBox="0 0 360 240">
<g fill="none" stroke="#5B6C82" stroke-width="2" stroke-linecap="round" stroke-dasharray="5 6"><path d="M26 52c22-4 66-3 92 1 3 26 2 52-1 74-28 3-66 2-90-1-3-24-4-50-1-74z"/><path d="M38 72c18-2 40 0 58 2"/><path d="M38 90c12 1 26-1 44 1"/><path d="M28 146c30-3 60-2 88 2 2 18 1 32-2 46-28 2-58 1-86-2-2-14-3-30 0-46z"/><path d="M40 166c16 2 34-1 52 1"/></g>
<path d="M132 120H222" stroke="#B4CC30" stroke-width="2.6" stroke-linecap="round"/><path class="fl" d="M132 120H222" stroke="#fff" stroke-width="2.6" stroke-linecap="round" opacity=".6"/><circle cx="132" cy="120" r="6" fill="#050B14" stroke="#B4CC30" stroke-width="3"/><path d="M216 112l10 8-10 8" fill="none" stroke="#B4CC30" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
<g class="a" style="--d:.15s"><rect x="236" y="40" width="100" height="44" rx="10" fill="#12243A" stroke="#26A9DC" stroke-opacity=".5"/><rect x="248" y="54" width="48" height="6" rx="3" fill="#5B6C82"/><rect x="248" y="66" width="30" height="6" rx="3" fill="#26A9DC"/><circle cx="320" cy="62" r="7" fill="#68A042"/><path d="M316.5 62l2.5 2.5 4.5-5" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></g>
<g class="a" style="--d:.3s"><rect x="236" y="98" width="100" height="44" rx="10" fill="#12243A" stroke="#26A9DC" stroke-opacity=".5"/><rect x="248" y="112" width="56" height="6" rx="3" fill="#5B6C82"/><rect x="248" y="124" width="38" height="6" rx="3" fill="#B4CC30"/><circle cx="320" cy="120" r="7" fill="#68A042"/><path d="M316.5 120l2.5 2.5 4.5-5" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></g>
<g class="a" style="--d:.45s"><rect x="236" y="156" width="100" height="44" rx="10" fill="#12243A" stroke="#26A9DC" stroke-opacity=".5"/><rect x="248" y="170" width="44" height="6" rx="3" fill="#5B6C82"/><rect x="248" y="182" width="34" height="6" rx="3" fill="#26A9DC"/><circle cx="320" cy="178" r="7" fill="#68A042"/><path d="M316.5 178l2.5 2.5 4.5-5" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></g>
</svg>'''

# hero chip: the logo mark on a tile, circuit traces in the logo's 45-degree style
TR = [('M205 195H130L95 160H40', 40, 160, '#B4CC30', 0), ('M205 245H150L110 285V365', 110, 365, '#68A042', .15),
      ('M235 165V95L195 55', 195, 55, '#B4CC30', .3), ('M315 195H395L435 155V75', 435, 75, '#26A9DC', .1),
      ('M315 245H420L470 295', 470, 295, '#1E86C4', .25), ('M285 275V345L325 385H390', 390, 385, '#26A9DC', .4),
      ('M285 165V115L325 75H360', 360, 75, '#68A042', .2), ('M235 275V330L200 365', 200, 365, '#26A9DC', .35)]
CHIP = ('<svg id="chip" viewBox="0 0 520 430" preserveAspectRatio="xMidYMid meet"><defs><linearGradient id="CGc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B4CC30"/><stop offset=".5" stop-color="#68A042"/><stop offset="1" stop-color="#26A9DC"/></linearGradient></defs>'
        + ''.join(f'<path class="tb" d="{d}"/>' for d, *_ in TR)
        + ''.join(f'<path class="tr" pathLength="1" style="--d:{dl}s" d="{d}"/><path class="pu" pathLength="1" style="--d:{dl}s" d="{d}"/>' for d, x, y, c, dl in TR)
        + ''.join(f'<circle class="pad" style="--d:{dl}s;--pc:{c}" cx="{x}" cy="{y}" r="11"/>' for d, x, y, c, dl in TR)
        + f'<radialGradient id="chipHalo"><stop offset="0" stop-color="#26A9DC" stop-opacity=".45"/><stop offset="1" stop-color="#26A9DC" stop-opacity="0"/></radialGradient><circle class="halo" cx="260" cy="220" r="130"/><rect class="tile" x="200" y="160" width="120" height="120" rx="26"/><image href="data:image/png;base64,{MARK}" x="222" y="190" width="76" height="59"/></svg>')

BODY = f'''<section class="phero dk" data-dark="1">
 <div class="cont"><div class="grid">
  <div><h1 class="t1 rv" data-node data-c="#26A9DC">Build New<i class="dot">.</i> Improve Existing<i class="dot">.</i> Add Intelligence<i class="dot">.</i></h1>
  <p class="lead rv">From business applications to AI-powered products, we bring the engineering expertise to turn requirements into working software.</p></div>
  <div class="hvis" aria-hidden="true">{CHIP}</div>
 </div></div>
</section>
<section class="sec svcs" aria-label="Services">
 <div class="cont">
{card(1, 'Custom Software &amp; Web Applications', 'Build software around your business—not the other way around. From CRM and ERP systems to custom platforms, portals, and integrations.', '#68A042', ILL1)}
{card(2, 'Mobile App Development', 'Create engaging mobile experiences for customers and teams, with applications built for iOS and Android.', '#26A9DC', ILL2)}
{card(3, 'AI Solutions &amp; Automation', 'Make your software smarter with LLM integrations, AI-powered assistants, knowledge retrieval, and intelligent workflow automation.', '#B4CC30', ILL3)}
{card(4, 'SaaS &amp; Product Engineering', 'Take your product idea from concept to launch, with MVP development, scalable architecture, and continuous product evolution.', '#1E86C4', ILL4)}
{card(5, 'Vibe Coding to Production', 'Built something with AI but need to take it further? We transform AI-generated prototypes and MVPs into reliable, production-ready applications through professional software engineering.', '#B4CC30', ILL5, sp=True)}
 </div>
</section>
<section class="cta" data-dark="1">
 <div class="cont">
  <span class="spk2" data-end></span>
  <h2 class="rv">Your Team<i class="dot" style="color:var(--lime)">.</i> Our Expertise<i class="dot" style="color:var(--lime)">.</i> Working Together<i class="dot" style="color:var(--lime)">.</i></h2>
  <p class="lead rv">Whether you need an entire solution built from scratch, additional engineering expertise, or a long-term technology partner, we adapt to the way you work.</p>
  <a class="btn lt rv" href="contact.html">Let's Discuss Your Project {ARW}</a>
 </div>
</section>
'''

html = page('Services — Dijital Brains', 'Custom software and web applications, mobile apps, AI solutions and automation, SaaS and product engineering, and vibe coding to production.',
            'services.html', CSS, BODY, svc_href='')
open(DIST / 'services.html', 'w').write(html)
print('services ok', len(html))
