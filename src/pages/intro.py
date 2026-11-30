"""The homepage intro ("power-on") overlay: a spark splits into the two halves of the logo, the wordmark sweeps in,
the doors open. Markup only; styles in src/css/intro.css, the head gate in src/js/intro-head.js (decides whether it
plays: first visit or refresh only) and the counter in src/js/intro.js. home.py places the pieces."""
from layout import MARK, WORD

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

HTML = f'''<div id="intro" aria-hidden="true">
 <div class="ip l"></div><div class="ip r"></div>
 <div class="ic">
  <div class="im">{SVG}<img src="{MARK}" alt=""></div>
  <div class="iw-w"><img class="iw" src="{WORD}" alt=""><span class="ijw"><span class="ij" style="--wm:url({WORD})"></span></span></div>
  <p class="it">Making Ideas Happen<i>.</i></p>
  <div class="ib"><b></b><span id="inum">000</span></div>
 </div>
 <span class="seam"></span>
</div>
'''
