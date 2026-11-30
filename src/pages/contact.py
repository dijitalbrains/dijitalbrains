"""/contact: globe hero, enquiry form, direct details (CSS: src/css/contact.css, JS: src/js/contact.js).
The form posts to /contact.php (public/contact.php), which emails the enquiry to EMAIL."""
from layout import *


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

OPTS = ''.join(f'<option>{s}</option>' for s in [t for t, _ in SERVICES] + ['Other'])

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
   <form class="fcard rv" id="form" action="/contact.php" method="post" novalidate>
    <h2 data-node data-to="#form" data-c="#68A042">Tell Us What You're Working On</h2>
    <div class="fields">
     <div class="f" id="fName"><label for="name">Your Name<span class="req" aria-hidden="true">*</span></label><input id="name" name="name" autocomplete="name" required aria-describedby="eName"><p class="err" id="eName">Please enter your name.</p></div>
     <div class="f" id="fMail"><label for="email">Email<span class="req" aria-hidden="true">*</span></label><input id="email" name="email" type="email" autocomplete="email" inputmode="email" required aria-describedby="eMail"><p class="err" id="eMail">Please enter a valid email address.</p></div>
     <div class="f"><label for="org">Company / Organization <small>(optional)</small></label><input id="org" name="org" autocomplete="organization"></div>
     <div class="f"><label for="help">How Can We Help?</label><select id="help" name="help"><option value="">Select</option>{OPTS}</select></div>
     <div class="f full" id="fMsg"><label for="msg">Tell Us About Your Project<span class="req" aria-hidden="true">*</span></label><textarea id="msg" name="msg" required aria-describedby="eMsg"></textarea><p class="err" id="eMsg">Please tell us about your project.</p></div>
    </div>
    <div class="hp" aria-hidden="true"><label for="website">Leave this field empty</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div><input type="hidden" name="t" id="t">
    <button class="btn" type="submit">Start a Conversation {ARW}</button>
    <div class="status" id="status" role="status" aria-live="polite"></div>
   </form>
   <aside class="direct rv" id="direct" aria-labelledby="dh">
    <h2 id="dh" data-node data-mob data-to="#direct" data-c="#26A9DC">Prefer to Reach Us Directly?</h2>
    <dl>
     <div class="row"><span class="ic">{ICM}</span><div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div></div>
     <div class="row"><span class="ic">{ICP}</span><div><dt>Phone</dt><dd><a href="tel:{PHONE_TEL}">{PHONE}</a></dd></div></div>
     <div class="row"><span class="ic">{ICO}</span><div><dt>Office</dt><dd>{ADDRESS}</dd></div></div>
    </dl>
    <p class="ww">We're open to collaborating with businesses and entrepreneurs worldwide.</p>
   </aside>
  </div>
  <span class="spk2 endc" data-end></span>
 </div>
</section>
'''



def render():
    return 'contact.html', page("Contact Us | Dijital Brains, Faisalabad, Pakistan", "Tell us what you're working on. Dijital Brains, Faisalabad, Pakistan, collaborating with businesses worldwide.",
                                '/contact', BODY, css=['contact'], js=['contact'])
