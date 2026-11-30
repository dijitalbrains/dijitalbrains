"""404.html: the web server serves it for any unknown address (CSS: src/css/404.css, JS: src/js/404.js)."""
from layout import *
BODY = f'''<section class="nf" id="nf" aria-label="Page not found">
 <div class="stage" id="stage">
  <canvas id="nfc" aria-hidden="true"></canvas>
  <div class="hint" aria-hidden="true"><svg viewBox="0 0 18 26" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="1" width="16" height="24" rx="8"/><path class="wh" d="M9 6v4" stroke-linecap="round"/></svg><span class="t1">Scroll to reconnect the signal</span><span class="t2">Swipe up to reconnect the signal</span></div>
  <div class="txt"><div class="cont">
   <span class="chip" aria-live="polite"><i></i><span class="a">Signal lost · 404</span><span class="b">Signal restored · 404</span></span>
   <h1 class="t1">This Page Isn't Here<i class="dot">.</i></h1>
   <a class="btn" href="/">Back to Home {ARW}</a>
  </div></div>
 </div>
 <div class="cont" style="position:absolute;left:0;right:0;bottom:0;height:0"><span class="spk2" data-end></span></div>
</section>
'''

def render():
    # Served at any unknown address (e.g. /old/path): every URL in it is root-absolute. The <base href="/"> is kept
    # from the approved build: it is what fragment refs such as url(#id) resolve against on this page.
    html = page("Page Not Found | Dijital Brains", "This page isn't here.", '/404', BODY, css=['404'], js=['404'], noindex=True)
    return '404.html', html.replace('<head>\n', '<head>\n<base href="/">\n', 1)
