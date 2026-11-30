"""Shared building blocks for every page: site facts, <head>, nav, footer, certificate dialog and page assembly.

Single source of truth: the nav, footer, contact details and member logos are written once here and rendered into
every page, including the homepage (which uses the `home=True` variants: same content, the homepage's own markup
hooks for its CSS and footer animation).

Asset references are written as {{asset:css/site.css}} tokens; build.py swaps them for /assets/... URLs with a
content hash (?v=...), so browsers can cache them for a year and still pick up every change.
"""
import json

SITE = 'https://dijitalbrains.org'          # canonical origin (https, no www)
NAME = 'Dijital Brains'

# Approved contact details (CLAUDE.md section 8). Change them here and every page follows.
EMAIL = 'info@dijitalbrains.org'
PHONE, PHONE_TEL = '+92 (41) 6071184', '+92416071184'
STREET = 'Office # 15-16, 2nd Floor, Kohinoor Plaza 1, Jaranwala Road'
CITY, COUNTRY = 'Faisalabad', 'Pakistan'
ADDRESS = f'{STREET}, {CITY}, {COUNTRY}'
FACEBOOK = 'https://www.facebook.com/dijitalbrains'
LINKEDIN = 'https://www.linkedin.com/company/dijitalbrains/home/'
FITCO_URL = 'https://fitco.pk/employer-listing/dijital-brains/'

# Clean URLs (no .html, no trailing slash). The .htaccess maps /about -> about.html and 301s the old forms.
NAV = [('/', 'Home'), ('/services', 'Services'), ('/about', 'About Us'), ('/contact', 'Contact Us')]
SERVICES = [('Custom Software &amp; Web Applications', 'svc-1'), ('Mobile App Development', 'svc-2'),
            ('AI Solutions &amp; Automation', 'svc-3'), ('SaaS &amp; Product Engineering', 'svc-4'),
            ('Vibe Coding to Production', 'svc-5')]

MARK, WORD = '/assets/brand/mark.png', '/assets/brand/word.png'
PSEB_LOGO, FITCO_LOGO = '/assets/brand/pseb.png', '/assets/brand/fitco.png'
OG_IMAGE = '/og-image.png'


def asset(rel):
    """Token for a file under dist/assets/, resolved to a cache-busted URL by build.py."""
    return '{{asset:%s}}' % rel


ARW = '<i><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 8h10M9 4l4 4-4 4"/></svg></i>'
FB_IC = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21z"/></svg>'
LI_IC = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.9 8.7H3.8V20h3.1zM5.3 3.8a1.8 1.8 0 1 0 0 3.6 1.8 1.8 0 0 0 0-3.6zM20.2 13.6c0-3-1.6-5.1-4.4-5.1-1.4 0-2.4.8-2.8 1.5V8.7H10V20h3.1v-5.6c0-1.5.3-2.9 2.1-2.9s1.9 1.7 1.9 3V20h3.1z"/></svg>'
MENU_IC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 9h16M4 15h16"/></svg>'
CLOSE_IC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
CAM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>'


# ---------------------------------------------------------------- <head>

def head(title, desc, path, css, scripts=(), noindex=False, ld=None):
    """path: the page's clean URL ('/', '/about', ...); css: names under src/css/ in cascade order;
    scripts: head scripts as ('css'|'js', name) pairs in document order (the homepage interleaves them)."""
    url = SITE + path
    seo = (f'<meta name="robots" content="noindex">\n' if noindex else
           f'<link rel="canonical" href="{url}">\n'
           f'<meta property="og:type" content="website">\n'
           f'<meta property="og:site_name" content="{NAME}">\n'
           f'<meta property="og:locale" content="en_US">\n'
           f'<meta property="og:title" content="{title}">\n'
           f'<meta property="og:description" content="{desc}">\n'
           f'<meta property="og:url" content="{url}">\n'
           f'<meta property="og:image" content="{SITE}{OG_IMAGE}">\n'
           f'<meta property="og:image:width" content="1200">\n'
           f'<meta property="og:image:height" content="630">\n'
           f'<meta property="og:image:alt" content="{NAME}: Making Ideas Happen.">\n'
           f'<meta name="twitter:card" content="summary_large_image">\n')
    links = ''.join(f'<link rel="stylesheet" href="{asset("css/%s.css" % c)}">\n' for c in ['fonts'] + list(css))
    for kind, name in scripts:
        links += (f'<link rel="stylesheet" href="{asset("css/%s.css" % name)}">\n' if kind == 'css'
                  else f'<script src="{asset("js/%s.js" % name)}"></script>\n')
    jsonld = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>\n' if ld else ''
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{title}</title>\n<meta name="description" content="{desc}">\n{seo}'
            '<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
            '<link rel="icon" href="/favicon.png" type="image/png" sizes="96x96">\n'
            '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
            f'{links}{jsonld}</head>\n')


# ---------------------------------------------------------------- nav

def nav(cur, home=False):
    """cur: the current page's path. home=True renders the homepage's markup (its links scroll to #hero)."""
    CUR = ' class="cur" aria-current="page"'
    if home:
        links = ''.join(f'<a href="#hero"{CUR}>Home</a>' if h == '/' else f'<a href="{h}">{t}</a>' for h, t in NAV)
        drawer = ''.join(f'<a href="{"#hero" if h == "/" else h}">{t}</a>' for h, t in NAV)
        return f'''<header class="nav" id="nav"><div class="in2">
 <a class="brand" href="#hero" aria-label="{NAME} home"><img class="m" src="{MARK}" alt=""><img class="w" src="{WORD}" alt="{NAME}"></a>
 <nav class="links" aria-label="Main">{links}</nav>
 <div class="act">
  <a class="talk" href="/contact">Let's Talk</a>
  <button class="ico menu" id="menu" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">{MENU_IC}</button>
 </div>
</div></header>
<nav class="drawer" id="drawer" aria-label="Mobile">{drawer}<a href="/contact" style="color:var(--green)">Let's Talk</a></nav>
'''
    links = ''.join('<a href="%s"%s>%s</a>' % (h, CUR if h == cur else '', t) for h, t in NAV)
    return f'''<header class="nav" id="nav"><div class="in2">
 <a class="brand" href="/" aria-label="{NAME} home"><img class="m" src="{MARK}" alt=""><img class="w" src="{WORD}" alt="{NAME}"></a>
 <nav class="links" aria-label="Main">{links}</nav>
 <a class="talk" href="/contact">Let's Talk</a>
 <button class="menu" id="menu" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">{MENU_IC}</button>
</div></header>
<nav class="drawer" id="drawer" aria-label="Mobile">{links}<a href="/contact" style="color:var(--green)">Let's Talk</a></nav>
'''


# ---------------------------------------------------------------- footer

CONNECT = (f'<div><h4>Connect</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:{PHONE_TEL}">{PHONE}</a></li><li class="addr">{ADDRESS}</li>'
           f'<li class="soc"><a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="{NAME} on Facebook">{FB_IC}</a>'
           f'<a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="{NAME} on LinkedIn">{LI_IC}</a></li></ul></div>')
MEMB = ('<div class="memb"><span class="ml0">Member of</span><div class="ml">'
        f'<button type="button" class="mt" id="psebBtn" aria-haspopup="dialog" aria-controls="certd" title="View PSEB certificate of registration"><img src="{PSEB_LOGO}" alt="PSEB, Pakistan Software Export Board: view certificate"></button>'
        f'<a class="mt" href="{FITCO_URL}" target="_blank" rel="noopener" title="{NAME} on FITCO"><img src="{FITCO_LOGO}" alt="FITCO: {NAME} employer listing"></a></div></div>')
CERT_DIALOG = ('<dialog class="certd" id="certd" aria-labelledby="certt" data-lenis-prevent><div class="cbox"><div class="chead"><b id="certt">PSEB · Certificate of Registration</b>'
               f'<button type="button" class="cx" data-close aria-label="Close">{CLOSE_IC}</button></div>'
               '<img src="/img/pseb-certificate-2026.jpg" width="1600" height="1132" alt="Pakistan Software Export Board certificate of registration for Dijital Brains, registration no. Z-25-8656/23, valid March 2026 to February 2027" loading="lazy">'
               '<div class="cfoot"><span>Valid Mar 2026 – Feb 2027</span></div></div></dialog>')


def footer(svc_href='/services', home=False, year=2026):
    """svc_href: where the Services links point ('' on the services page itself, so they jump in-page).
    home=True: the homepage's footer, which carries the #fsig signal SVG and is not a [data-dark] nav zone."""
    lis = ''.join(f'<li><a href="{svc_href}#{a}">{t}</a></li>' for t, a in SERVICES)
    spans = ''.join('<span class="gj">j</span>' if c == 'j' else ('<span>&nbsp;</span>' if c == ' ' else f'<span>{c}</span>') for c in NAME)
    top = '<footer id="foot">\n <svg id="fsig" aria-hidden="true"></svg>' if home else '<footer id="foot" data-dark="1">'
    brand = ' style="margin-bottom:22px"' if home else ''
    return f'''{top}
 <div class="wrap">
  <div><div class="brand" id="fbrand"{brand}><img class="m" src="{MARK}" alt=""><img class="w" src="{WORD}" alt="{NAME}"></div><p class="tag2">Making Ideas Happen.</p><p style="max-width:34ch">Custom software, mobile applications, and practical AI solutions—built through collaboration.</p>{MEMB}</div>
  <div><h4>Services</h4><ul>{lis}</ul></div>
  <div><h4>Company</h4><ul><li><a href="/about">About Us</a></li><li><a href="/contact">Contact Us</a></li></ul></div>
  {CONNECT}
  <div class="giant" id="giant" aria-hidden="true">{spans}</div>
  <div class="bot"><span>© <span id="yr">{year}</span> {NAME}. All rights reserved.</span></div>
 </div>
</footer>
{CERT_DIALOG}
'''


def ph(title, note, cls='', style=''):
    """Striped photo placeholder: only where the client said a photo will come later."""
    return f'<div class="ph {cls}" style="{style}" role="img" aria-label="Photo placeholder: {title}">{CAM}<div><b>{title}</b>{note}</div></div>'


def scripts(*names):
    return ''.join(f'<script src="{asset("js/%s.js" % n)}"></script>\n' for n in names)


# ---------------------------------------------------------------- inner page

def page(title, desc, path, body, css=(), js=(), svc_href='/services', noindex=False):
    """An inner page: dark hero, rail, sections, closing band (see CLAUDE.md section 7).
    css/js: page-specific files under src/css and src/js (the shared site.css/site.js are always included)."""
    return (head(title, desc, path, ['site'] + list(css), noindex=noindex) + '<body>\n' + nav(path)
            + '<main id="main">\n<svg id="rail" aria-hidden="true"></svg>\n' + body + '</main>\n' + footer(svc_href)
            + scripts(*js) + f'<script src="{asset("vendor/lenis-1.1.13.min.js")}"></script>\n' + scripts('site', 'footer')
            + '</body>\n</html>\n')
