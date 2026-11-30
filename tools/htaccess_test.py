"""Test public/.htaccess with a real Apache 2.4 (macOS: built in; Ubuntu/CI: apt install apache2). No root needed:

    python3 build.py && python3 tools/htaccess_test.py

Starts a private httpd on a free port serving dist/ with AllowOverride All. Phase 1 uses the real .htaccess to
check the https/no-www redirect; phase 2 uses a copy without that rule (local requests are plain http) to check
clean URLs, old-URL redirects, the 404 page, hidden files, security headers, CSP and caching.
"""
import http.client, os, re, shutil, socket, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
# macOS / Debian+Ubuntu layouts
HTTPD = next((p for p in ('/usr/sbin/httpd', '/usr/sbin/apache2') if Path(p).exists()), None)
MODS = next((Path(p) for p in ('/usr/libexec/apache2', '/usr/lib/apache2/modules') if Path(p).is_dir()), None)
MIME = next((p for p in ('/private/etc/apache2/mime.types', '/etc/mime.types') if Path(p).exists()), None)
fails = []


def check(name, ok, detail=''):
    print(('ok    ' if ok else 'FAIL  ') + name + (f'  ({detail})' if detail and not ok else ''), flush=True)
    ok or fails.append(name)


def free_port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p


def start(docroot, tmp):
    port = free_port()
    mods = ['mpm_prefork', 'unixd', 'authz_core', 'dir', 'mime', 'rewrite', 'headers', 'deflate', 'filter', 'alias', 'log_config', 'setenvif']
    conf = tmp / 'httpd.conf'
    # modules compiled into the binary (e.g. unixd, log_config on Debian) have no .so: skip those
    conf.write_text('\n'.join(f'LoadModule {m}_module {MODS}/mod_{m}.so' for m in mods if (MODS / f'mod_{m}.so').exists()) + f'''
ServerName localhost
Listen 127.0.0.1:{port}
PidFile {tmp}/httpd.pid
ErrorLog {tmp}/error.log
LogLevel warn
TypesConfig {MIME}
DocumentRoot "{docroot}"
<Directory "{docroot}">
  AllowOverride All
  Require all granted
</Directory>
''')
    p = subprocess.Popen([HTTPD, '-f', str(conf), '-DFOREGROUND'], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                         start_new_session=True)  # httpd signals its process group on shutdown
    for _ in range(50):
        try:
            socket.create_connection(('127.0.0.1', port), .1).close(); return p, port
        except OSError:
            time.sleep(.1)
    sys.exit('httpd did not start: ' + p.stderr.read().decode())


def get(port, path, host='dijitalbrains.org', method='GET'):
    c = http.client.HTTPConnection('127.0.0.1', port, timeout=5)
    c.request(method, path, headers={'Host': host, 'Accept-Encoding': 'gzip'})
    r = c.getresponse(); body = r.read()
    return r.status, {k.lower(): v for k, v in r.getheaders()}, body


def main():
    if not (HTTPD and MODS and MIME and (MODS / 'mod_rewrite.so').exists()):
        sys.exit('needs Apache 2.4 (macOS built-in, or: sudo apt install apache2)')
    tmp = Path(tempfile.mkdtemp(prefix='dbhtaccess'))
    site = tmp / 'site'
    shutil.copytree(DIST, site)
    (site / 'legacy').mkdir()                       # stands in for other uploads on the hosting account
    (site / 'legacy' / 'page.html').write_text('<p>other</p>')
    (site / '.well-known' / 'acme-challenge').mkdir(parents=True)
    (site / '.well-known' / 'acme-challenge' / 'token').write_text('validation')

    # ---- phase 1: real file, canonical redirect
    p, port = start(site, tmp)
    try:
        s, h, _ = get(port, '/about', host='dijitalbrains.org')
        check('http -> https://dijitalbrains.org (301)', s == 301 and h.get('location') == 'https://dijitalbrains.org/about', f'{s} {h.get("location")}')
        s, h, _ = get(port, '/services?x=1', host='www.dijitalbrains.org')
        check('www -> no www, query kept', s == 301 and h.get('location') == 'https://dijitalbrains.org/services?x=1', f'{s} {h.get("location")}')
        s, h, b = get(port, '/.well-known/acme-challenge/token')
        check('/.well-known/ served over http (SSL validation)', s == 200 and b == b'validation', f'{s}')
        s, h, _ = get(port, '/.well-known/acme-challenge/missing')
        check('missing /.well-known/ file -> 404, not a redirect', s == 404, f'{s} {h.get("location")}')
    finally:
        p.terminate(); p.wait()

    # ---- phase 2: without the https rule
    ht = (site / '.htaccess').read_text()
    ht2, n = re.subn(r'# 1\. One canonical address.*?\[R=301,L,NE\]\n', '', ht, flags=re.S)
    assert n == 1, 'could not find rule 1'
    (site / '.htaccess').write_text(ht2)
    p, port = start(site, tmp)
    try:
        for path in ('/', '/services', '/about', '/contact'):
            s, h, b = get(port, path)
            check(f'{path} -> 200 page', s == 200 and b'<html' in (b if h.get('content-encoding') != 'gzip' else __import__('gzip').decompress(b)), f'{s}')
        for old, new in (('/about.html', '/about'), ('/services.html', '/services'), ('/contact.html', '/contact'),
                         ('/index.html', '/'), ('/index.php', '/'), ('/about/', '/about'), ('/about.html?ref=x', '/about?ref=x')):
            s, h, _ = get(port, old)
            check(f'{old} -> 301 {new}', s == 301 and h.get('location', '').endswith(new), f'{s} {h.get("location")}')
        s, h, b = get(port, '/no-such-page')
        check('unknown URL -> 404 with the 404 page', s == 404 and h.get('content-type', '').startswith('text/html'), f'{s}')
        s, *_ = get(port, '/old/deep/path')
        check('unknown deep URL -> 404', s == 404, f'{s}')
        s, *_ = get(port, '/.git/config')
        check('hidden files -> 404', s == 404, f'{s}')
        s, *_ = get(port, '/assets/')
        check('no folder listings', s in (403, 404), f'{s}')
        s, *_ = get(port, '/legacy/page.html')
        check('other folders on the account still served as-is', s == 200, f'{s}')

        s, h, _ = get(port, '/about')
        csp = h.get('content-security-policy', '')
        check('CSP on pages', "script-src 'self'" in csp and "object-src 'none'" in csp, csp)
        for k, v in (('strict-transport-security', 'max-age=31536000'), ('x-content-type-options', 'nosniff'),
                     ('referrer-policy', 'strict-origin-when-cross-origin'), ('x-frame-options', 'SAMEORIGIN'),
                     ('permissions-policy', 'camera=()'), ('cross-origin-opener-policy', 'same-origin')):
            check(f'header {k}', v in h.get(k, ''), h.get(k))
        check('pages: Cache-Control no-cache', h.get('cache-control') == 'no-cache', h.get('cache-control'))
        check('pages are compressed', h.get('content-encoding') == 'gzip', h.get('content-encoding'))
        s, h, _ = get(port, '/no-such-page')
        check('404 page also has CSP', "script-src 'self'" in h.get('content-security-policy', ''))
        s, h, _ = get(port, '/legacy/page.html')
        check('other folders get no CSP', 'content-security-policy' not in h, h.get('content-security-policy'))

        css = re.search(r'href="(/assets/css/site\.css\?v=[0-9a-f]+)"', (DIST / 'about.html').read_text()).group(1)
        s, h, _ = get(port, css)
        check('versioned CSS cached 1 year', s == 200 and 'max-age=31536000' in h.get('cache-control', '') and 'immutable' in h.get('cache-control', ''), h.get('cache-control'))
        check('CSS is text/css + compressed', h.get('content-type', '').startswith('text/css') and h.get('content-encoding') == 'gzip', f'{h.get("content-type")} {h.get("content-encoding")}')
        font = next((DIST / 'assets/fonts').glob('*.woff2')).name
        s, h, _ = get(port, '/assets/fonts/' + font)
        check('fonts: font/woff2, cached 1 year', h.get('content-type') == 'font/woff2' and 'max-age=31536000' in h.get('cache-control', ''), f'{h.get("content-type")} {h.get("cache-control")}')
        s, h, _ = get(port, '/img/office.jpg')
        check('images cached 1 week', 'max-age=604800' in h.get('cache-control', ''), h.get('cache-control'))
        s, h, _ = get(port, '/sitemap.xml')
        check('sitemap.xml served', s == 200 and 'xml' in h.get('content-type', ''), f'{s} {h.get("content-type")}')
        s, h, _ = get(port, '/robots.txt')
        check('robots.txt served', s == 200, f'{s}')
        err = (tmp / 'error.log').read_text()
        bad = [l for l in err.splitlines() if '.htaccess:' in l or ':error]' in l or ':alert]' in l]
        check('no .htaccess errors in Apache log', not bad, '\n'.join(bad[-3:]))
    finally:
        p.terminate(); p.wait()
    shutil.rmtree(tmp, ignore_errors=True)
    print('\nRESULT:', 'all passed' if not fails else f'{len(fails)} FAILED')
    sys.exit(1 if fails else 0)


main()
