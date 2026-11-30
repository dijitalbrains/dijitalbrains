"""/about: story, founder, event, people and culture, workplace (CSS: src/css/about.css, JS: src/js/about.js)."""
from layout import *

def pic(src, alt, cls='', pos='50% 50%', extra=''):
    return f'<figure class="pic {cls}"{extra}><img src="/img/{src}" alt="{alt}" loading="lazy" style="object-position:{pos}"></figure>'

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
            o += f'<figure class="tl" style="--f:{f};--i:{n}"><img src="/img/{src}" alt="{alt}" loading="lazy" style="object-position:{pos}"></figure>'
            n += 1
        o += '</div>'
    return o + '</div>'
MOS_D = mos([(330, 0, [('visit', 1.5), ('tunnel', .8), ('celeb', 1.2)]), (270, 1, [('lake', 1.3), ('dinner', 1), ('gitex', 1.1)]), (300, 0, [('snow', 1.2), ('night', 1), ('cake', 1.1)])], 'mos-d')
MOS_M = mos([(210, 0, [('visit', 1)]), (200, 1, [('tunnel', .85), ('celeb', 1.15)]), (150, 0, [('lake', 1), ('dinner', 1)]), (150, 1, [('gitex', 1.1), ('snow', .9)]), (150, 0, [('night', 1), ('cake', 1)])], 'mos-m')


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
  <h2 class="rv"><a class="big" href="/contact">Let's Work Together <i><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 8h10M9 4l4 4-4 4"/></svg></i></a></h2>
 </div>
</section>
'''



def render():
    return 'about.html', page('About Dijital Brains | Software Engineering Since 2006', 'Founder-led software engineering company in Faisalabad, Pakistan, building software since 2006.',
                              '/about', BODY, css=['about'], js=['about'])
