"""/ (homepage): the pinned scroll scenes. Markup in src/pages/home.html, styles in src/css/home.css (+ intro.css),
scripts in src/js/home.js (scene engine, sections) and hero.js (canvas blocks). Nav and footer come from layout.py
(home=True variants), so contact details, links and member logos stay in one place."""
from pathlib import Path
from layout import *
from intro import HTML as INTRO_HTML

TITLE = 'Dijital Brains | Software Development Company in Pakistan'
DESC = 'We collaborate with businesses to turn ambitious ideas and complex challenges into powerful software and AI-driven solutions.'

# Structured data for search engines, from the approved facts only (CLAUDE.md section 8).
LD = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'Organization', '@id': SITE + '/#organization', 'name': NAME, 'url': SITE + '/',
     'logo': SITE + MARK, 'slogan': 'Making Ideas Happen.', 'foundingDate': '2006',
     'founder': {'@type': 'Person', 'name': 'Usman Afzal', 'jobTitle': 'CEO'},
     'email': EMAIL, 'telephone': PHONE_TEL, 'sameAs': [FACEBOOK, LINKEDIN]},
    {'@type': 'ProfessionalService', '@id': SITE + '/#business', 'name': NAME, 'url': SITE + '/',
     'image': SITE + OG_IMAGE, 'logo': SITE + MARK, 'email': EMAIL, 'telephone': PHONE_TEL,
     'address': {'@type': 'PostalAddress', 'streetAddress': STREET, 'addressLocality': CITY,
                 'addressRegion': 'Punjab', 'addressCountry': 'PK'},
     'areaServed': 'Worldwide', 'parentOrganization': {'@id': SITE + '/#organization'}},
    {'@type': 'WebSite', '@id': SITE + '/#website', 'name': NAME, 'url': SITE + '/',
     'publisher': {'@id': SITE + '/#organization'}},
]}


def render():
    body = (Path(__file__).with_name('home.html')).read_text()
    return 'index.html', (
        # head order matters: home-head.js tags <html> before styles apply; intro-head.js decides whether the intro plays
        head(TITLE, DESC, '/', [], scripts=[('js', 'home-head'), ('css', 'home'), ('css', 'intro'), ('js', 'intro-head')], ld=LD)
        + '<body>\n' + INTRO_HTML + nav('/', home=True) + body + '\n\n' + footer(home=True) + '\n'
        + f'<script src="{asset("vendor/lenis-1.1.13.min.js")}"></script>\n' + scripts('home', 'hero', 'footer')
        + '</body>\n</html>\n')
