import base64
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / 'assets'
DIST = ROOT / 'dist'
MARK = base64.b64encode(open(ASSETS / 'mark.png', 'rb').read()).decode()
PSEB = base64.b64encode(open(ASSETS / 'pseb.png', 'rb').read()).decode()
FITCO = base64.b64encode(open(ASSETS / 'fitco.png', 'rb').read()).decode()
WORD = base64.b64encode(open(ASSETS / 'word.png', 'rb').read()).decode()
ARW = '<i><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 8h10M9 4l4 4-4 4"/></svg></i>'

FB_IC = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21z"/></svg>'
LI_IC = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.9 8.7H3.8V20h3.1zM5.3 3.8a1.8 1.8 0 1 0 0 3.6 1.8 1.8 0 0 0 0-3.6zM20.2 13.6c0-3-1.6-5.1-4.4-5.1-1.4 0-2.4.8-2.8 1.5V8.7H10V20h3.1v-5.6c0-1.5.3-2.9 2.1-2.9s1.9 1.7 1.9 3V20h3.1z"/></svg>'
CONNECT = ('<div><h4>Connect</h4><ul><li><a href="mailto:info@dijitalbrains.org">info@dijitalbrains.org</a></li><li><a href="tel:+92416071184">+92 (41) 6071184</a></li><li class="addr">Office # 15-16, 2nd Floor, Kohinoor Plaza 1, Jaranwala Road, Faisalabad, Pakistan</li>'
 '<li class="soc"><a href="https://www.facebook.com/dijitalbrains" target="_blank" rel="noopener" aria-label="Dijital Brains on Facebook">' + FB_IC + '</a>'
 '<a href="https://www.linkedin.com/company/dijitalbrains/home/" target="_blank" rel="noopener" aria-label="Dijital Brains on LinkedIn">' + LI_IC + '</a></li></ul></div>')
FOOT_CSS = '''footer .soc{display:flex;flex-direction:row;gap:10px;margin-top:6px}
footer .soc a{width:42px;height:42px;border-radius:50%;border:1px solid rgba(190,215,240,.18);display:grid;place-items:center;color:#C9D4E0;transition:all .3s}
footer .soc a:hover{background:#fff;color:#0A1626;border-color:#fff}
footer .soc svg{width:18px;height:18px}
@media (min-width:861px){#foot .wrap{grid-template-columns:minmax(0,1fr) repeat(3,max-content);column-gap:clamp(56px,6.5vw,120px)}}
'''
HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/png;base64,{mark}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
/*
VOICE: same calm product-engineering voice as the V1-OurContent(B) homepage; light theme only.
IDEA: the homepage signal keeps travelling: a rail runs down every page, lights a ring pad at each section and branches into the content it reaches, like the circuit lines in the logo and on the office wall.
PICTURE: dark hero band with one brand drawing per page (circuit chip, growth line, world arcs), then white and pale sections, a blue closing band that ends in a spark, and the footer where the signal lands on the "j".
COLOUR and TYPE: white #fff, pale #F4F7FA, night #050B14; green #68A042, lime #B4CC30, blue #1E86C4, cyan #26A9DC. Inter Tight display, Inter text.
LAYOUT: mobile first; one column with the rail at the left edge; from 861px the rail sits in a left gutter and sections open into two columns.
*/
:root{color-scheme:light;--bg:#fff;--bg2:#F4F7FA;--card:#fff;--ink:#0A1626;--mute:#5A6A7D;--line:rgba(10,22,38,.09);--line2:rgba(10,22,38,.17);--ghost:rgba(10,40,80,.2);
 --blue:#1E86C4;--cyan:#26A9DC;--green:#68A042;--lime:#B4CC30;--night:#050B14;--ease:cubic-bezier(.19,1,.22,1);--shadow:0 30px 60px -28px rgba(10,30,60,.25)}
.dk{--bg:#050B14;--bg2:#0B1625;--card:#0B1625;--ink:#EEF3F8;--mute:#93A3B8;--line:rgba(190,215,240,.1);--line2:rgba(190,215,240,.2);--ghost:rgba(190,215,240,.2);background:var(--night);color:var(--ink)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:#fff;color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:"Inter Tight",Inter,sans-serif;font-weight:600;letter-spacing:-.035em;line-height:1.02;margin:0;text-wrap:balance}
p{margin:0}a{color:inherit;text-decoration:none}button{font:inherit;color:inherit;cursor:pointer}
:focus-visible{outline:2px solid var(--cyan);outline-offset:3px;border-radius:8px}
.dot{color:var(--green);font-style:normal}
.cont{position:relative;max-width:1240px;margin:0 auto;padding:0 20px 0 48px}
.sec{position:relative;padding:84px 0;background:var(--bg)}
.sec.alt{background:var(--bg2)}
h1.t1{font-size:clamp(40px,11.2vw,58px);letter-spacing:-.045em}
.h2{font-size:clamp(32px,8.6vw,44px);letter-spacing:-.04em}
.lead{font-size:16.5px;color:var(--mute);line-height:1.62;max-width:56ch;margin-top:18px}
.body p{color:var(--mute);font-size:16.5px;line-height:1.7;max-width:62ch}
.body p+p{margin-top:16px}
.btn{display:inline-flex;align-items:center;gap:12px;min-height:52px;padding:0 7px 0 22px;border-radius:999px;font-weight:600;font-size:15px;border:1px solid transparent;background:var(--ink);color:var(--bg);transition:transform .5s var(--ease)}
.btn i{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--green);color:#fff;transition:transform .5s var(--ease)}
.btn i svg{width:15px;height:15px}
.btn:hover i{transform:rotate(-45deg)}
.btn.lt{background:#fff;color:#0A1626}
.rv{opacity:0;transform:translateY(26px);transition:opacity 1s var(--ease),transform 1.2s var(--ease)}
.rv.in{opacity:1;transform:none}
/* nav */
.nav{position:fixed;top:0;left:0;right:0;z-index:50;padding:12px 20px;transition:transform .6s var(--ease),background .4s,border-color .4s;border-bottom:1px solid transparent;--ink:#0A1626;--mute:#5A6A7D;--line2:rgba(10,22,38,.17);--bg:#fff}
.nav .in2{max-width:1320px;margin:0 auto;display:flex;align-items:center;gap:22px}
.nav.solid{background:rgba(255,255,255,.96);border-color:rgba(10,22,38,.09)}
.nav.ondk{--ink:#EEF3F8;--mute:#93A3B8;--line2:rgba(190,215,240,.2);--bg:#050B14}
.nav.ondk.solid{background:rgba(5,11,20,.94);border-color:rgba(190,215,240,.09)}
.nav.hide{transform:translateY(-110%)}
.brand{display:flex;align-items:center;gap:11px;flex:none;margin-right:auto}
.brand .m{height:32px}.brand .w{height:15px}
.links{display:none}
.links a{padding:9px 13px;font-size:14px;font-weight:500;color:var(--mute);transition:color .2s}
.links a:hover,.links a.cur{color:var(--ink)}
.talk{display:none;font-weight:600;font-size:14.5px;padding:12px 20px;border-radius:999px;background:var(--ink);color:var(--bg)}
.menu{width:46px;height:46px;border-radius:50%;border:1px solid var(--line2);background:none;display:grid;place-items:center;color:var(--ink)}
.menu svg{width:18px;height:18px}
.drawer{position:fixed;inset:0;z-index:49;background:#fff;padding:110px 28px 40px;display:flex;flex-direction:column;gap:4px;clip-path:inset(0 0 100% 0);transition:clip-path .8s var(--ease)}
.drawer.open{clip-path:inset(0)}
.drawer a{font:600 40px/1.3 "Inter Tight",Inter,sans-serif;letter-spacing:-.03em;color:#0A1626}
.drawer a.cur{color:var(--green)}
/* page hero */
.phero{padding:124px 0 72px;overflow:hidden}
.phero .grid{display:grid;row-gap:44px}
.phero .lead{color:#A9B6C7}
.hvis{position:relative;height:260px}
.hvis svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
/* rail */
main{position:relative;display:block}
#rail{position:absolute;left:0;top:0;width:100%;pointer-events:none;z-index:6;overflow:visible}
#rail .gh{fill:none;stroke:var(--ghost);stroke-width:1.4;stroke-dasharray:1.5 6;stroke-linecap:round}
#rail .gl{fill:none;stroke:url(#RG);stroke-width:9;opacity:.16;stroke-linecap:round}
#rail .ln{fill:none;stroke:url(#RG);stroke-width:2.6;stroke-linecap:round}
#rail .br{fill:none;stroke:url(#RG);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.1s var(--ease)}
#rail .bg{fill:none;stroke:rgba(10,40,80,.12);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
#rail .br.on{stroke-dashoffset:0}
#rail .pd{stroke:rgba(10,40,80,.22);stroke-width:3;transition:stroke .5s}
#rail .pd.on{stroke:var(--pc,#68A042)}
#rail .hd1{fill:url(#RH)}#rail .hd2{fill:#fff;stroke:var(--cyan);stroke-width:2.5}
/* photo placeholders */
.ph{position:relative;border-radius:22px;overflow:hidden;background:repeating-linear-gradient(135deg,#EEF2F6 0 14px,#F6F8FA 14px 28px);border:1px solid var(--line);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:20px;text-align:center;color:#6B7B8F;font-size:13.5px;line-height:1.4}
.ph svg{width:34px;height:34px;opacity:.7}
.ph b{display:block;color:#3A4A5E;font-weight:600}
.dk .ph{background:repeating-linear-gradient(135deg,#0B1625 0 14px,#0E1B2D 14px 28px);border-color:rgba(190,215,240,.12);color:#8C9CB1}
.dk .ph b{color:#D5DEE8}
/* closing band */
.cta{position:relative;padding:96px 0 104px;color:#fff;background:radial-gradient(70% 90% at 90% 10%,rgba(180,204,48,.26),transparent 60%),linear-gradient(135deg,#0A3A66 0%,#1468A8 55%,#1E86C4 100%);overflow:hidden;--ink:#fff;--mute:rgba(255,255,255,.8);--ghost:rgba(255,255,255,.3)}
.cta h2{font-size:clamp(40px,11vw,60px);letter-spacing:-.05em;line-height:.98}
.cta .lead{color:rgba(255,255,255,.84)}
.cta .btn{margin-top:30px}
.spk2{position:absolute;left:22px;width:16px;height:16px;border-radius:50%;transform:translate(-50%,-50%);background:rgba(255,255,255,.35);transition:all .6s var(--ease);z-index:7}
.spk2.on{background:radial-gradient(circle,#fff 0 32%,var(--lime) 33% 100%);box-shadow:0 0 0 6px rgba(180,204,48,.22),0 0 30px 8px rgba(180,204,48,.55);animation:spk 1.8s ease-in-out infinite}
@keyframes spk{50%{box-shadow:0 0 0 10px rgba(180,204,48,.12),0 0 44px 12px rgba(180,204,48,.6)}}
/* footer */
footer{position:relative;background:#050B14;color:#8C9CB1;padding:70px 20px 30px;font-size:14.5px;--ink:#EEF3F8}
footer .wrap{max-width:1320px;margin:0 auto;display:grid;grid-template-columns:1fr 1fr;gap:30px}
footer .wrap>div:first-child{grid-column:1/-1}
footer h4{color:#EEF3F8;margin:0 0 16px}
footer ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
footer a:hover{color:#fff}
footer .tag2{color:#EEF3F8;font:600 22px/1.2 "Inter Tight",Inter,sans-serif;letter-spacing:-.02em;margin:0 0 10px}
footer .brand{margin-bottom:22px}
.giant{grid-column:1/-1;font:600 clamp(56px,13.2vw,206px)/1.08 "Inter Tight",Inter,sans-serif;letter-spacing:-.055em;margin:50px 0 10px;padding-bottom:.06em;white-space:nowrap;position:relative}
.giant span{color:rgba(255,255,255,.05);transition:color 1.2s ease,text-shadow 1.2s ease;display:inline-block}
.giant span.w{color:rgba(238,243,248,.92);text-shadow:0 0 40px rgba(38,169,220,.35);transition:color .5s ease,text-shadow .5s ease}
.giant .gj{position:relative}
.giant .gj.lit{color:#C9DE3A;text-shadow:0 0 28px rgba(180,204,48,.7),0 0 80px rgba(104,160,66,.45);animation:jhop 1s cubic-bezier(.3,1.6,.5,1);transition:color .4s,text-shadow .4s}
@keyframes jhop{35%{transform:translateY(-.06em)}}
#fsig{position:absolute;left:0;top:0;width:100%;overflow:visible;pointer-events:none;z-index:3}
#fsig .ln{fill:none;stroke:url(#FG);stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
#fsig .gl{fill:none;stroke:url(#FG);stroke-width:10;stroke-linecap:round;stroke-linejoin:round;opacity:.15}
#fsig .pad{fill:#050B14;stroke:#B4CC30;stroke-width:3;opacity:0;transition:opacity .4s}
#fsig .pad.on{opacity:1}
footer .brand .m{transition:filter .8s}
footer .brand.glow .m{filter:drop-shadow(0 0 14px rgba(180,204,48,.65))}
.memb{margin-top:26px}
.memb .ml0{display:block;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#6F8097;margin-bottom:10px}
.memb .ml{display:flex;gap:10px;flex-wrap:wrap}
.memb .mt{height:54px;padding:0 14px;border-radius:12px;background:#fff;display:grid;place-items:center}
.memb .mt img{height:32px;width:auto;display:block}
.memb .mt.dkm{background:rgba(255,255,255,.04);border:1px solid rgba(190,215,240,.16)}
.memb .mt.ph2{background:transparent;border:1px dashed rgba(190,215,240,.25);color:#6F8097;font-size:12px;min-width:112px}
'''+FOOT_CSS+'''footer .addr{max-width:28ch;line-height:1.5}
.memb .mt{border:0;cursor:pointer;transition:transform .4s var(--ease),box-shadow .4s}
.memb .mt:hover{transform:translateY(-2px);box-shadow:0 10px 24px -12px rgba(180,204,48,.55)}
/* PSEB certificate popup */
.certd{border:0;padding:0;background:transparent;max-width:min(94vw,1000px);width:100%;color:#0A1626;overflow:visible}
.certd::backdrop{background:rgba(5,11,20,.82)}
.certd[open]{animation:cdIn .45s cubic-bezier(.19,1,.22,1)}
@keyframes cdIn{from{opacity:0;transform:translateY(14px) scale(.97)}}
.certd .cbox{background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 40px 90px -30px rgba(0,0,0,.6)}
.certd .chead{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 12px 12px 20px;border-bottom:1px solid rgba(10,22,38,.08)}
.certd .chead b{font:600 15px/1.3 "Inter Tight",Inter,sans-serif;letter-spacing:-.01em}
.certd .cx{width:40px;height:40px;border-radius:50%;border:1px solid rgba(10,22,38,.14);background:#fff;display:grid;place-items:center;color:#0A1626;cursor:pointer;flex:none}
.certd .cx svg{width:16px;height:16px}
.certd img{display:block;width:100%;height:auto;background:#F4F7FA}
.certd .cfoot{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;padding:12px 16px 14px 20px;font-size:13.5px;color:#5A6A7D;border-top:1px solid rgba(10,22,38,.08)}
.certd .cfoot a{display:inline-flex;align-items:center;gap:7px;font-weight:600;color:#fff;background:#0A1626;border-radius:999px;padding:9px 16px}
.certd .cfoot a svg{width:13px;height:13px}
.bot{grid-column:1/-1;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;padding-top:22px;border-top:1px solid rgba(190,215,240,.1);font-size:11.5px;letter-spacing:.01em;color:#6F8097}
@media (max-width:420px){.brand .w{display:none}footer .wrap{grid-template-columns:minmax(0,1fr)}}
@media (min-width:861px){
 .nav{padding:16px 40px}.links{display:flex;gap:2px;margin:0 auto}.brand{margin-right:0}.talk{display:inline-block}.menu,.drawer{display:none}
 .cont{padding:0 48px 0 112px}
 .sec{padding:140px 0}
 h1.t1{font-size:clamp(56px,6.2vw,104px)}
 .h2{font-size:clamp(44px,4.9vw,80px)}
 .lead{font-size:clamp(17px,1.35vw,20px)}
 .phero{padding:180px 0 120px;min-height:88svh;display:flex;align-items:center}
 .phero .cont{width:100%}
 .phero .grid{grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);column-gap:70px;align-items:center}
 .hvis{height:440px}
 .cta{padding:150px 0 150px}
 .cta h2{font-size:clamp(60px,7.6vw,128px)}
 .spk2{left:44px}
 footer{padding:80px 48px 30px}
 footer .wrap{grid-template-columns:1.5fr repeat(3,1fr)}footer .wrap>div:first-child{grid-column:auto}
 .giant{margin-top:70px}
}
@media (prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;transition:none}*{animation:none!important}}
'''

def nav(cur):
    items = [('index.html', 'Home'), ('services.html', 'Services'), ('about.html', 'About Us'), ('contact.html', 'Contact Us')]
    CUR = ' class="cur" aria-current="page"'
    links = ''.join('<a href="%s"%s>%s</a>' % (h, CUR if h == cur else '', t) for h, t in items)
    return f'''<header class="nav" id="nav"><div class="in2">
 <a class="brand" href="index.html" aria-label="Dijital Brains home"><img class="m" src="data:image/png;base64,{MARK}" alt=""><img class="w" src="data:image/png;base64,{WORD}" alt="Dijital Brains"></a>
 <nav class="links" aria-label="Main">{links}</nav>
 <a class="talk" href="contact.html">Let's Talk</a>
 <button class="menu" id="menu" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 9h16M4 15h16"/></svg></button>
</div></header>
<nav class="drawer" id="drawer" aria-label="Mobile">{links}<a href="contact.html" style="color:var(--green)">Let's Talk</a></nav>
'''

MEMB_TPL = '<div class="memb"><span class="ml0">Member of</span><div class="ml"><button type="button" class="mt" id="psebBtn" aria-haspopup="dialog" aria-controls="certd" title="View PSEB certificate of registration"><img src="data:image/png;base64,%s" alt="PSEB, Pakistan Software Export Board: view certificate"></button><a class="mt" href="https://fitco.pk/employer-listing/dijital-brains/" target="_blank" rel="noopener" title="Dijital Brains on FITCO"><img src="data:image/png;base64,%s" alt="FITCO: Dijital Brains employer listing"></a></div></div>'
CERT_DIALOG = '<dialog class="certd" id="certd" aria-labelledby="certt" data-lenis-prevent><div class="cbox"><div class="chead"><b id="certt">PSEB · Certificate of Registration</b><button type="button" class="cx" data-close aria-label="Close"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><img src="img/pseb-certificate-2026.jpg" width="1600" height="1132" alt="Pakistan Software Export Board certificate of registration for Dijital Brains, registration no. Z-25-8656/23, valid March 2026 to February 2027" loading="lazy"><div class="cfoot"><span>Valid Mar 2026 – Feb 2027</span></div></div></dialog>'
def footer(svc_href='services.html'):
    MEMB = MEMB_TPL % (PSEB, FITCO)
    s = [('Custom Software &amp; Web Applications', 'svc-1'), ('Mobile App Development', 'svc-2'), ('AI Solutions &amp; Automation', 'svc-3'), ('SaaS &amp; Product Engineering', 'svc-4'), ('Vibe Coding to Production', 'svc-5')]
    lis = ''.join(f'<li><a href="{svc_href}#{a}">{t}</a></li>' for t, a in s)
    word = 'Dijital Brains'
    spans = ''.join('<span class="gj">j</span>' if c == 'j' else ('<span>&nbsp;</span>' if c == ' ' else f'<span>{c}</span>') for c in word)
    return f'''<footer id="foot" data-dark="1">
 <div class="wrap">
  <div><div class="brand" id="fbrand"><img class="m" src="data:image/png;base64,{MARK}" alt=""><img class="w" src="data:image/png;base64,{WORD}" alt="Dijital Brains"></div><p class="tag2">Making Ideas Happen.</p><p style="max-width:34ch">Custom software, mobile applications, and practical AI solutions—built through collaboration.</p>{MEMB}</div>
  <div><h4>Services</h4><ul>{lis}</ul></div>
  <div><h4>Company</h4><ul><li><a href="about.html">About Us</a></li><li><a href="contact.html">Contact Us</a></li></ul></div>
  {CONNECT}
  <div class="giant" id="giant" aria-hidden="true">{spans}</div>
  <div class="bot"><span>© <span id="yr">2026</span> Dijital Brains. All rights reserved.</span></div>
 </div>
</footer>
{CERT_DIALOG}
'''

CAM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>'
def ph(title, note, cls='', style=''):
    return f'<div class="ph {cls}" style="{style}" role="img" aria-label="Photo placeholder: {title}">{CAM}<div><b>{title}</b>{note}</div></div>'

JS = r'''
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script>
{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
$('#yr').textContent=new Date().getFullYear();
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
/* PSEB certificate popup (footer) */
{const d=document.getElementById('certd'),b=document.getElementById('psebBtn');if(d&&b){
 const close=()=>{d.close()};b.addEventListener('click',()=>{if(d.showModal)d.showModal();else window.open('docs/PSEB-Company-Certificate-2026.pdf','_blank')});
 d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-close]'))close()});
 d.addEventListener('wheel',e=>e.stopPropagation(),{passive:true});d.addEventListener('touchmove',e=>e.stopPropagation(),{passive:true});
 d.addEventListener('close',()=>b.focus())}}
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
</script>
'''

def page(title, desc, cur, css, body, js='', svc_href='services.html'):
    return (HEAD.replace('{title}', title).replace('{desc}', desc).replace('{mark}', MARK) + css + '\n</style>\n</head>\n<body>\n' + nav(cur)
            + '<main id="main">\n<svg id="rail" aria-hidden="true"></svg>\n' + body + '</main>\n' + footer(svc_href) + js + JS + '</body>\n</html>\n')
