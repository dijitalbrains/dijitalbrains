"""Check the live site after a deploy (standard library only; the deploy workflow runs it):

    python3 tools/live_check.py                      # https://dijitalbrains.org
    python3 tools/live_check.py https://staging...   # another address

Pages answer 200 with this build's CSS (so the upload really landed), old and duplicate URLs 301 to the clean
ones, http and www redirect, unknown URLs 404, security headers and CSP are present, contact.php rejects GET.
Retries for up to ~1 minute, because hosts can take a moment to pick up new files.
"""
import http.client, re, ssl, sys, time
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://dijitalbrains.org').rstrip('/')
HOST = urlsplit(BASE).hostname


def req(url, method='GET'):
    u = urlsplit(url)
    C = http.client.HTTPSConnection if u.scheme == 'https' else http.client.HTTPConnection
    c = C(u.hostname, u.port, timeout=20, **({'context': ssl.create_default_context()} if u.scheme == 'https' else {}))
    c.request(method, (u.path or '/') + (f'?{u.query}' if u.query else ''), headers={'User-Agent': 'dijitalbrains-live-check'})
    r = c.getresponse()
    return r.status, {k.lower(): v for k, v in r.getheaders()}, r.read()


def run():
    fails = []

    def check(name, ok, detail=''):
        print(('ok    ' if ok else 'FAIL  ') + name + (f'  ({detail})' if detail and not ok else ''), flush=True)
        ok or fails.append(name)

    local = (ROOT / 'dist' / 'about.html').read_text() if (ROOT / 'dist' / 'about.html').exists() else ''
    want_css = re.search(r'/assets/css/site\.css\?v=[0-9a-f]+', local)
    for path in ('/', '/services', '/about', '/contact'):
        s, h, b = req(BASE + path)
        check(f'{path} -> 200', s == 200, s)
        if path == '/about' and want_css:
            check('live pages are this build', want_css.group(0).encode() in b, 'old version still served')
        if path == '/':
            csp = h.get('content-security-policy', '')
            check('CSP header', "script-src 'self'" in csp, csp or 'missing')
            for k in ('strict-transport-security', 'x-content-type-options', 'referrer-policy', 'permissions-policy'):
                check(f'header {k}', k in h)
    for old, new in (('/about.html', '/about'), ('/index.php', '/'), ('/services/', '/services')):
        s, h, _ = req(BASE + old)
        check(f'{old} -> 301 {new}', s == 301 and h.get('location', '').rstrip('/') == (BASE + new).rstrip('/'), f'{s} {h.get("location")}')
    s, *_ = req(BASE + '/this-page-does-not-exist')
    check('unknown URL -> 404', s == 404, s)
    s, *_ = req(BASE + '/contact.php')
    check('GET /contact.php -> 405 (PHP is running)', s == 405, f'{s} (200 with PHP source would mean PHP is not set up)')
    s, *_ = req(BASE + '/.git/config')
    check('hidden files not served', s == 404, s)
    if BASE == 'https://dijitalbrains.org':
        s, h, _ = req('http://dijitalbrains.org/about')
        check('http -> https', s == 301 and h.get('location') == 'https://dijitalbrains.org/about', f'{s} {h.get("location")}')
        s, h, _ = req('https://www.dijitalbrains.org/about')
        check('www -> no www', s == 301 and h.get('location') == 'https://dijitalbrains.org/about', f'{s} {h.get("location")}')
    return fails


for attempt in range(4):
    try:
        fails = run()
    except OSError as e:
        fails = [str(e)]; print('connection problem:', e)
    if not fails:
        break
    if attempt < 3:
        print(f'\n{len(fails)} failed; retrying in 20 s...\n'); time.sleep(20)
print('\nRESULT:', 'live site OK' if not fails else f'{len(fails)} FAILED')
sys.exit(1 if fails else 0)
