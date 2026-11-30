"""Static checks of the built site (standard library only; runs in CI before every deploy):

    python3 build.py && python3 tools/check.py

- every internal link, image, script and stylesheet resolves (clean URLs, #anchors included)
- nothing is loaded from another site (no third-party scripts, styles, fonts or images)
- no inline JavaScript (the CSP allows scripts from 'self' only); JSON-LD data blocks are fine
- each indexable page has a title, description, canonical, Open Graph tags and exactly one <h1>; 404 is noindex
- sitemap.xml lists exactly the indexable pages; JSON-LD parses
- contact.php has no syntax errors (when php is installed)
Exit code 1 on any problem.
"""
import html.parser, json, re, shutil, subprocess, sys, xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
sys.path.insert(0, str(ROOT / 'src'))
import layout  # noqa: E402

problems = []
PAGES = {'/': 'index.html', '/services': 'services.html', '/about': 'about.html', '/contact': 'contact.html'}


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs, self.ids, self.meta, self.h1, self.inline_js, self.ld, self.title = [], set(), {}, 0, 0, [], ''
        self._in, self._buf = None, ''

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.add(a['id'])
        if tag == 'h1':
            self.h1 += 1
        if tag == 'meta':
            k = a.get('name') or a.get('property')
            if k:
                self.meta[k] = a.get('content', '')
        if tag == 'link':
            self.meta['link:' + a.get('rel', '')] = a.get('href', '')
        for attr in ('href', 'src'):
            if a.get(attr) and not (tag == 'link' and a.get('rel') == 'canonical'):
                self.refs.append((tag, attr, a[attr], a.get('rel')))
        if tag == 'script':
            self._in, self._buf = ('ld' if a.get('type') == 'application/ld+json' else 'js' if 'src' not in a else None), ''
        if tag == 'title':
            self._in, self._buf = 'title', ''

    def handle_data(self, d):
        if self._in:
            self._buf += d

    def handle_endtag(self, tag):
        if tag == 'script' and self._in == 'js' and self._buf.strip():
            self.inline_js += 1
        if tag == 'script' and self._in == 'ld':
            self.ld.append(self._buf)
        if tag == 'title' and self._in == 'title':
            self.title = self._buf
        if tag in ('script', 'title'):
            self._in = None


def resolve(path):
    """Clean URL / file path -> file in dist (as the .htaccess does), or None."""
    p = path.split('?')[0]
    if p in PAGES:
        return DIST / PAGES[p]
    f = DIST / p.lstrip('/')
    if f.is_file():
        return f
    if (DIST / (p.lstrip('/') + '.html')).is_file():
        return DIST / (p.lstrip('/') + '.html')
    return None


def main():
    if not (DIST / 'index.html').exists():
        sys.exit('dist/ is empty: run python3 build.py first')
    parsed = {}
    for f in sorted(DIST.glob('*.html')):
        pg = Page(); pg.feed(f.read_text()); parsed[f.name] = pg
    allowed_out = {layout.FACEBOOK, layout.LINKEDIN, layout.FITCO_URL}

    for name, pg in parsed.items():
        where = f'{name}:'
        for tag, attr, ref, rel in pg.refs:
            u = urlsplit(ref)
            if u.scheme in ('mailto', 'tel'):
                continue
            if u.scheme in ('http', 'https'):
                if tag == 'a' and ref in allowed_out:
                    continue
                problems.append(f'{where} external {tag} {attr}={ref}')
                continue
            if ref.startswith('data:'):
                problems.append(f'{where} inlined data URI in {tag} (use a file)')
                continue
            if not ref.startswith(('/', '#')):
                problems.append(f'{where} relative URL {ref} (use root-absolute /...)')
                continue
            if u.path:
                target = resolve(u.path)
                if not target:
                    problems.append(f'{where} broken {tag} {attr}={ref}')
                    continue
            else:
                target = DIST / name
            if u.fragment and target.suffix == '.html':
                ids = parsed[target.name].ids if target.name in parsed else set()
                if u.fragment not in ids:
                    problems.append(f'{where} missing anchor {ref}')
        if pg.inline_js:
            problems.append(f'{where} {pg.inline_js} inline <script> block(s): the CSP only allows script files')
        for ld in pg.ld:
            try:
                json.loads(ld)
            except ValueError as e:
                problems.append(f'{where} JSON-LD does not parse: {e}')
        if pg.h1 != 1:
            problems.append(f'{where} {pg.h1} <h1> elements (want exactly 1)')
        if not pg.title.strip() or not pg.meta.get('description'):
            problems.append(f'{where} missing <title> or meta description')
        if name == '404.html':
            if 'noindex' not in pg.meta.get('robots', ''):
                problems.append(f'{where} 404 page must be noindex')
            continue
        path = next(p for p, f in PAGES.items() if f == name)
        if pg.meta.get('link:canonical') != layout.SITE + path:
            problems.append(f'{where} canonical is {pg.meta.get("link:canonical")!r}, want {layout.SITE + path!r}')
        for k in ('og:title', 'og:description', 'og:url', 'og:image', 'twitter:card'):
            if not pg.meta.get(k):
                problems.append(f'{where} missing {k}')
        if pg.meta.get('og:image', '').startswith(layout.SITE) and not resolve(pg.meta['og:image'][len(layout.SITE):]):
            problems.append(f'{where} og:image file missing')

    extra = set(parsed) - set(PAGES.values()) - {'404.html'}
    if extra:
        problems.append(f'pages not in the sitemap/URL map: {sorted(extra)} (add them to check.py PAGES and layout.NAV)')
    locs = {e.text for e in ET.parse(DIST / 'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
    if locs != {layout.SITE + p for p in PAGES}:
        problems.append(f'sitemap.xml lists {sorted(locs)}')
    if shutil.which('php'):
        r = subprocess.run(['php', '-l', str(DIST / 'contact.php')], capture_output=True, text=True)
        if r.returncode:
            problems.append('contact.php: ' + r.stdout.strip() + r.stderr.strip())
    for p in problems:
        print('PROBLEM', p)
    print(f'checked {len(parsed)} pages:', 'all good' if not problems else f'{len(problems)} problem(s)')
    sys.exit(1 if problems else 0)


main()
