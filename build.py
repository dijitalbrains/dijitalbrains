"""Build the website into dist/ (the folder that is deployed). Standard library only.

    python3 build.py

1. dist/ is wiped and public/ is copied in as-is (images, docs, fonts, brand logos, .htaccess, contact.php, ...).
2. src/css and src/js are copied to dist/assets/css and dist/assets/js.
3. Every page in src/pages is rendered; {{asset:...}} tokens become /assets/... URLs with a content hash (?v=...).
4. sitemap.xml is written for the indexable pages.
Never edit dist/ by hand: it is rebuilt from src/ and public/ every time (and is not in git).
"""
import hashlib, re, shutil, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC, PUBLIC, DIST = ROOT / 'src', ROOT / 'public', ROOT / 'dist'
sys.path[:0] = [str(SRC), str(SRC / 'pages')]
import layout  # noqa: E402

PAGES = ['home', 'services', 'about', 'contact', 'notfound']


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(PUBLIC, DIST, ignore=shutil.ignore_patterns('.DS_Store'))
    for kind in ('css', 'js'):
        shutil.copytree(SRC / kind, DIST / 'assets' / kind, ignore=shutil.ignore_patterns('.DS_Store'))

    def resolve(m):
        f = DIST / 'assets' / m.group(1)
        if not f.is_file():
            sys.exit(f'build: missing asset {m.group(1)}')
        return '/assets/%s?v=%s' % (m.group(1), hashlib.sha256(f.read_bytes()).hexdigest()[:10])

    built = []
    for name in PAGES:
        filename, html = __import__(name).render()
        html = re.sub(r'\{\{asset:([^}]+)\}\}', resolve, html)
        if '{{' in html:
            sys.exit(f'build: unresolved token in {filename}')
        (DIST / filename).write_text(html)
        built.append((filename, len(html)))

    urls = [layout.SITE + p for p, _ in layout.NAV]
    (DIST / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{u}</loc><lastmod>{date.today().isoformat()}</lastmod></url>\n' for u in urls)
        + '</urlset>\n')
    for f, n in built:
        print(f'  {f:14} {n / 1024:6.1f} KB')
    print('built dist/')


if __name__ == '__main__':
    main()
