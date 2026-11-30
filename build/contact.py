from common import *

CSS = r'''
/* contact hero: Faisalabad on a wire globe, lines out to the world */
#globe .gb{fill:none;stroke:rgba(190,215,240,.12);stroke-width:1.2}
#globe .rim{fill:#0B1625;stroke:rgba(38,169,220,.35);stroke-width:1.5}
#globe .arc{fill:none;stroke:url(#GAc);stroke-width:2.6;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:draw 1.6s var(--ease) forwards;animation-delay:var(--d)}
#globe .end{fill:#050B14;stroke:rgba(190,215,240,.3);stroke-width:3.5;animation:endon .4s forwards;animation-delay:calc(var(--d) + 1.2s)}
#globe .pin{fill:#B4CC30}
#globe .ring{fill:none;stroke:#B4CC30;stroke-width:2;transform-box:fill-box;transform-origin:center;animation:ring 2.6s ease-out infinite}
#globe .ring.r2{animation-delay:1.3s}
@keyframes draw{to{stroke-dashoffset:0}}@keyframes endon{to{stroke:#26A9DC}}
@keyframes ring{0%{transform:scale(.4);opacity:.9}100%{transform:scale(2.6);opacity:0}}
/* form */
.cgrid{display:grid;row-gap:24px}
.fcard{background:#fff;border:1.5px solid var(--line);border-radius:24px;padding:26px 20px;transition:border-color .7s,box-shadow .7s}
.fcard.on{border-color:rgba(104,160,66,.5);box-shadow:0 34px 64px -40px rgba(104,160,66,.6)}
.fcard h2{font-size:clamp(28px,7.4vw,36px);letter-spacing:-.035em}
.fields{display:grid;gap:18px;margin-top:26px}
.f label{display:block;font-weight:600;font-size:14.5px;margin-bottom:8px}
.f label small{font-weight:500;color:var(--mute);font-size:14px}
.f .req{color:#C2410C;margin-left:2px}
.f input,.f select,.f textarea{width:100%;font:16px/1.5 Inter,system-ui,sans-serif;color:var(--ink);background:#fff;border:1.5px solid rgba(10,22,38,.16);border-radius:14px;padding:13px 15px;min-height:52px;transition:border-color .25s,box-shadow .25s;appearance:none;-webkit-appearance:none}
.f select{background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16' fill='none' stroke='%235A6A7D' stroke-width='1.8'%3E%3Cpath d='M4 6l4 4 4-4'/%3E%3C/svg%3E") no-repeat right 14px center/16px;padding-right:40px}
.f textarea{min-height:150px;resize:vertical}
.f input:focus,.f select:focus,.f textarea:focus{outline:none;border-color:var(--cyan);box-shadow:0 0 0 4px rgba(38,169,220,.16)}
.f.bad input,.f.bad textarea{border-color:#C0392B}
.f .err{display:none;margin-top:7px;font-size:13.5px;color:#B42318}
.f.bad .err{display:block}
.priv{margin-top:20px;font-size:14px;color:var(--mute);line-height:1.55}
.priv a{color:var(--ink);text-decoration:underline;text-underline-offset:3px}
.fcard .btn{margin-top:22px;width:100%;justify-content:space-between;min-height:56px}
.status{display:none;margin-top:20px;border-radius:16px;padding:16px 18px;font-size:15px;line-height:1.55}
.status.ok{display:block;background:rgba(104,160,66,.1);border:1px solid rgba(104,160,66,.35)}
.status.ok b{display:block;margin-bottom:4px}
.status small{display:block;margin-top:8px;color:var(--mute);font-size:13px}
/* direct contact */
.direct{border-radius:24px;padding:26px 22px;background:#050B14;color:#EEF3F8;position:relative;overflow:hidden}
.direct h2{font-size:clamp(26px,7vw,32px);letter-spacing:-.035em}
.direct dl{margin:24px 0 0;display:grid;gap:4px}
.direct .row{display:flex;gap:14px;align-items:center;padding:14px 0;border-bottom:1px solid rgba(190,215,240,.1)}
.direct .ic{width:44px;height:44px;flex:none;border-radius:14px;display:grid;place-items:center;background:rgba(38,169,220,.12);color:#26A9DC}
.direct .ic svg{width:20px;height:20px}
.direct dt{font-size:13.5px;color:#93A3B8}
.direct dd{margin:2px 0 0;font-weight:600;font-size:16px}
.direct dd em{font-style:normal;font-weight:500;font-size:12px;color:#B4CC30;border:1px solid rgba(180,204,48,.4);border-radius:6px;padding:1px 6px;margin-left:8px;vertical-align:2px}
.direct .ww{margin-top:22px;color:#A9B6C7;font-size:15.5px;line-height:1.6}
.endc{top:auto;bottom:-46px}
@media (min-width:861px){
 .cgrid{grid-template-columns:minmax(0,1.35fr) minmax(0,.85fr);column-gap:28px;align-items:start}
 .fcard{padding:44px}
 .fields{grid-template-columns:1fr 1fr;column-gap:18px;row-gap:20px}
 .f.full{grid-column:1/-1}
 .fcard .btn{width:auto;justify-content:flex-start}
 .direct{padding:40px 36px;position:sticky;top:110px}
 .endc{bottom:-70px}
}
'''

def globe():
    g = '<circle class="rim" cx="260" cy="215" r="172"/>'
    for rx in (172, 135, 86, 30):
        g += f'<ellipse class="gb" cx="260" cy="215" rx="{rx}" ry="172"/>'
    for dy, w in ((0, 172), (60, 161), (115, 128), (-60, 161), (-115, 128)):
        g += f'<ellipse class="gb" cx="260" cy="{215+dy}" rx="{w}" ry="{w*.16:.0f}"/>'
    px, py = 300, 168
    ends = [(150, 120, 0), (128, 250, .2), (205, 335, .4), (360, 318, .1), (402, 205, .3), (346, 84, .5), (232, 74, .25)]
    arcs = ''
    for x, y, d in ends:
        mx, my = (px + x) / 2, (py + y) / 2
        dx, dy = mx - 260, my - 215
        n = max(1, (dx*dx + dy*dy) ** .5)
        mx, my = mx + dx / n * 70, my + dy / n * 70
        arcs += f'<path class="arc" pathLength="1" style="--d:{d+.3}s" d="M{px} {py}Q{mx} {my} {x} {y}"/><circle class="end" style="--d:{d+.3}s" cx="{x}" cy="{y}" r="7"/>'
    return (f'<svg id="globe" viewBox="0 0 520 430" preserveAspectRatio="xMidYMid meet"><defs><linearGradient id="GAc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B4CC30"/><stop offset="1" stop-color="#26A9DC"/></linearGradient></defs>'
            + g + arcs + f'<circle class="ring" cx="{px}" cy="{py}" r="10"/><circle class="ring r2" cx="{px}" cy="{py}" r="10"/><circle class="pin" cx="{px}" cy="{py}" r="9"/><circle cx="{px}" cy="{py}" r="3.5" fill="#050B14"/></svg>')

ICM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M4 7l8 6 8-6"/></svg>'
ICP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/></svg>'
ICO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'

OPTS = ''.join(f'<option>{s}</option>' for s in ['Custom Software &amp; Web Applications', 'Mobile App Development', 'AI Solutions &amp; Automation', 'SaaS &amp; Product Engineering', 'Vibe Coding to Production', 'Other'])

BODY = f'''<section class="phero dk" data-dark="1">
 <div class="cont"><div class="grid">
  <div><h1 class="t1 rv" data-node data-c="#26A9DC">Let's Talk About Your Next Big Idea<i class="dot">.</i></h1>
  <p class="lead rv">Have a project in mind, a challenge to solve, or an existing product that needs expert attention? We'd love to hear about it.</p></div>
  <div class="hvis" aria-hidden="true">{globe()}</div>
 </div></div>
</section>
<section class="sec alt" aria-label="Contact form and details">
 <div class="cont">
  <div class="cgrid">
   <form class="fcard rv" id="form" novalidate>
    <h2 data-node data-to="#form" data-c="#68A042">Tell Us What You're Working On</h2>
    <div class="fields">
     <div class="f" id="fName"><label for="name">Your Name<span class="req" aria-hidden="true">*</span></label><input id="name" name="name" autocomplete="name" required aria-describedby="eName"><p class="err" id="eName">Please enter your name.</p></div>
     <div class="f" id="fMail"><label for="email">Email<span class="req" aria-hidden="true">*</span></label><input id="email" name="email" type="email" autocomplete="email" inputmode="email" required aria-describedby="eMail"><p class="err" id="eMail">Please enter a valid email address.</p></div>
     <div class="f"><label for="org">Company / Organization <small>(optional)</small></label><input id="org" name="org" autocomplete="organization"></div>
     <div class="f"><label for="help">How Can We Help?</label><select id="help" name="help"><option value="">Select</option>{OPTS}</select></div>
     <div class="f full" id="fMsg"><label for="msg">Tell Us About Your Project<span class="req" aria-hidden="true">*</span></label><textarea id="msg" name="msg" required aria-describedby="eMsg"></textarea><p class="err" id="eMsg">Please tell us about your project.</p></div>
    </div>
    <button class="btn" type="submit">Start a Conversation {ARW}</button>
    <div class="status" id="status" role="status" aria-live="polite"></div>
   </form>
   <aside class="direct rv" id="direct" aria-labelledby="dh">
    <h2 id="dh" data-node data-mob data-to="#direct" data-c="#26A9DC">Prefer to Reach Us Directly?</h2>
    <dl>
     <div class="row"><span class="ic">{ICM}</span><div><dt>Email</dt><dd><a href="mailto:info@dijitalbrains.org">info@dijitalbrains.org</a></dd></div></div>
     <div class="row"><span class="ic">{ICP}</span><div><dt>Phone</dt><dd><a href="tel:+92416071184">+92 (41) 6071184</a></dd></div></div>
     <div class="row"><span class="ic">{ICO}</span><div><dt>Office</dt><dd>Office # 15-16, 2nd Floor, Kohinoor Plaza 1, Jaranwala Road, Faisalabad, Pakistan</dd></div></div>
    </dl>
    <p class="ww">We're open to collaborating with businesses and entrepreneurs worldwide.</p>
   </aside>
  </div>
  <span class="spk2 endc" data-end></span>
 </div>
</section>
'''

JSP = r'''<script>
{
const f=document.getElementById('form'),st=document.getElementById('status');
const chk=[['fName','name',v=>v.trim().length>1],['fMail','email',v=>/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim())],['fMsg','msg',v=>v.trim().length>4]];
chk.forEach(([w,id,ok])=>{const i=document.getElementById(id);i.addEventListener('input',()=>{if(document.getElementById(w).classList.contains('bad')&&ok(i.value)){document.getElementById(w).classList.remove('bad');i.removeAttribute('aria-invalid')}})});
f.addEventListener('submit',e=>{e.preventDefault();let first=null;
 chk.forEach(([w,id,ok])=>{const i=document.getElementById(id),bad=!ok(i.value);document.getElementById(w).classList.toggle('bad',bad);bad?i.setAttribute('aria-invalid','true'):i.removeAttribute('aria-invalid');if(bad&&!first)first=i});
 if(first){st.className='status';st.textContent='';first.focus();return}
 st.className='status ok';st.innerHTML='<b>Thanks for reaching out.</b>Your message has been received. We\'ll get back to you as soon as we can.<small>Preview of the success message only. This form isn\'t connected yet, so nothing was sent.</small>'});
}
</script>
'''

html = page("Contact Us — Dijital Brains", "Tell us what you're working on. Dijital Brains, Faisalabad, Pakistan, collaborating with businesses worldwide.",
            'contact.html', CSS, BODY, JSP)
open(DIST / 'contact.html', 'w').write(html)
print('contact ok', len(html))
