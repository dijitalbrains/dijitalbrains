"""Functional smoke test of the built site, served by PHP's built-in server like production (needs php + Playwright):

    python3 build.py && python3 tools/smoke.py

Contact form end to end (mail is not sent: CONTACT_DRY_RUN writes it to a temp file), server-side guards of
contact.php, clean URLs and the 404 status, the mobile menu and the PSEB certificate popup. Exit code 1 on failure.
"""
import json, os, socket, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
fails = []


def check(name, ok, detail=''):
    print(('ok    ' if ok else 'FAIL  ') + name + (f'  ({detail})' if detail and not ok else ''))
    ok or fails.append(name)


def free_port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p


def post(base, data, origin=None, accept='application/json'):
    req = urllib.request.Request(base + '/contact.php', data=urllib.parse.urlencode(data).encode(), method='POST',
                                 headers={'Accept': accept, **({'Origin': origin} if origin else {})})
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def status(base, path):
    try:
        with urllib.request.urlopen(base + path) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code


def main():
    tmp = Path(tempfile.mkdtemp(prefix='dbsmoke'))
    eml = tmp / 'db-contact-last.eml'
    port = free_port(); base = f'http://127.0.0.1:{port}'
    env = {**os.environ, 'CONTACT_DRY_RUN': '1', 'TMPDIR': str(tmp)}
    srv = subprocess.Popen(['php', '-S', f'127.0.0.1:{port}', '-t', str(ROOT / 'dist'), str(ROOT / 'tools/php-router.php')],
                           env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                socket.create_connection(('127.0.0.1', port), .1).close(); break
            except OSError:
                time.sleep(.1)

        # ---- URLs
        for p in ('/', '/services', '/about', '/contact'):
            check(f'GET {p} -> 200', status(base, p) == 200)
        check('unknown URL -> 404 page', status(base, '/no-such-page') == 404)
        check('GET /contact.php -> 405', status(base, '/contact.php') == 405)

        # ---- contact.php guards (no browser)
        t_ok = str(int(time.time() * 1000) - 10000)
        good = {'name': 'Test Person', 'email': 'test@example.com', 'org': 'ACME', 'help': 'Other', 'msg': 'Hello there, a project.', 't': t_ok, 'website': ''}
        c, b = post(base, good, origin='https://evil.example')
        check('cross-origin POST -> 403', c == 403, f'{c} {b}')
        c, b = post(base, {**good, 'email': 'nope'})
        check('invalid email -> 422 with field', c == 422 and 'email' in json.loads(b).get('fields', []), f'{c} {b}')
        c, b = post(base, {**good, 'website': 'http://spam'})
        check('honeypot -> fake success, nothing sent', c == 200 and not eml.exists(), f'{c} {b}')
        c, b = post(base, {**good, 't': str(int(time.time() * 1000))})
        check('too fast -> fake success, nothing sent', c == 200 and not eml.exists(), f'{c} {b}')
        c, b = post(base, {**good, 'name': 'Evil\r\nBcc: victim@example.com'})
        raw = eml.read_bytes().decode() if eml.exists() else ''
        hdr_lines = raw.split('\r\n\r\n', 1)[0].split('\r\n')
        check('header injection is neutralised', c == 200 and raw != '' and not any(l.lower().startswith('bcc') for l in hdr_lines),
              f'{c} {hdr_lines}')
        eml.unlink(missing_ok=True)

        # ---- the real form in a browser
        with sync_playwright() as p:
            br = p.chromium.launch()
            pg = br.new_page(viewport={'width': 1440, 'height': 900})
            errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(base + '/contact', wait_until='networkidle')
            pg.click('#form button[type=submit]')
            check('empty submit shows the 3 field errors', pg.locator('.f.bad').count() == 3)
            pg.fill('#name', 'Jane Client'); pg.fill('#email', 'jane@example.com'); pg.fill('#org', 'Client Co')
            pg.select_option('#help', label='AI Solutions & Automation')
            pg.fill('#msg', 'We would like to build an AI assistant.\nSecond line.')
            pg.wait_for_timeout(3200)  # the time trap wants > 3 s since page load
            pg.click('#form button[type=submit]')
            pg.wait_for_selector('#status.ok', timeout=5000)
            check('valid submit shows the success message', 'Thanks for reaching out.' in pg.inner_text('#status'))
            check('success message has no "preview" note', 'Preview' not in pg.inner_text('#status'))
            check('form is cleared after sending', pg.input_value('#msg') == '')
            mail = eml.read_bytes().decode() if eml.exists() else ''
            import base64, re
            payload = base64.b64decode(''.join(mail.split('\r\n\r\n', 1)[1].split())).decode() if mail else ''
            check('email written with the enquiry', 'Jane Client' in payload and 'AI Solutions & Automation' in payload and 'Second line.' in payload, payload[:200])
            check('email Reply-To is the visitor', 'Reply-To: jane@example.com' in mail)
            check('email From is the site address', 'From: Dijital Brains Website <no-reply@dijitalbrains.org>' in mail)

            # server failure -> error panel
            pg.route('**/contact.php', lambda r: r.fulfill(status=500, body='{"ok":false}', content_type='application/json'))
            pg.fill('#name', 'Jane Client'); pg.fill('#email', 'jane@example.com'); pg.fill('#msg', 'Another message here.')
            pg.click('#form button[type=submit]')
            pg.wait_for_selector('#status.bad', timeout=5000)
            check('send failure shows the error message', "wasn't sent" in pg.inner_text('#status'))
            check('no page errors on /contact', not errs, '; '.join(errs))

            # rate limit: 5 accepted per hour per IP (2 used above: the injection test and the browser send)
            codes = [post(base, good)[0] for _ in range(4)]
            check('rate limit kicks in after 5 per hour', codes[:3] == [200, 200, 200] and codes[3] == 429, str(codes))

            # the production Content-Security-Policy (read from public/.htaccess) must not block anything
            import re as _re
            csp = _re.search(r'Content-Security-Policy "([^"]+)"', (ROOT / 'public/.htaccess').read_text()).group(1)
            for path in ('/', '/services', '/about', '/contact', '/no-such-page'):
                for w, h in ((1440, 900), (390, 844)):
                    cp = br.new_page(viewport={'width': w, 'height': h}, is_mobile=w < 600, has_touch=w < 600)
                    viol = []
                    cp.on('console', lambda m: 'Content Security Policy' in m.text and viol.append(m.text[:160]))
                    cp.on('pageerror', lambda e: viol.append('pageerror: ' + str(e)[:160]))
                    def add_csp(route):
                        r = route.fetch()
                        hd = {**r.headers}
                        if 'text/html' in hd.get('content-type', ''):
                            hd['content-security-policy'] = csp
                        route.fulfill(response=r, headers=hd)
                    cp.route('**/*', add_csp)
                    cp.goto(base + path, wait_until='networkidle')
                    cp.evaluate('async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=innerHeight/2){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}}')
                    cp.wait_for_timeout(500)
                    check(f'CSP: no violations on {path} at {w}px', not viol, '; '.join(viol[:3]))
                    cp.close()

            # PSEB popup and mobile menu
            pg.goto(base + '/about', wait_until='networkidle')
            pg.click('#psebBtn')
            check('PSEB certificate popup opens', pg.evaluate("document.getElementById('certd').open"))
            m = br.new_page(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
            m.goto(base + '/services', wait_until='networkidle')
            m.click('#menu')
            m.wait_for_timeout(900)
            check('mobile menu opens', m.evaluate("document.getElementById('drawer').classList.contains('open')"))
            check('no horizontal overflow at 390px', m.evaluate('document.documentElement.scrollWidth===innerWidth'))

            # homepage hero buttons really receive clicks (the hero canvas once sat on top of them)
            for w, h, mob in ((1440, 900, False), (390, 844, True)):
                for sel, want in (('.hcopy .btn.pri', '/contact'), ('.hcopy .btn.gho', '/services')):
                    hp = br.new_page(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob)
                    hp.add_init_script("sessionStorage.setItem('dbnav', Date.now())")   # skip the intro
                    hp.goto(base + '/', wait_until='networkidle')
                    hp.evaluate("scrollTo(0, document.getElementById('hero').offsetHeight - innerHeight)")
                    hp.wait_for_timeout(1500)
                    box = hp.locator(sel).bounding_box()
                    hp.mouse.click(box['x'] + box['width'] / 2, box['y'] + box['height'] / 2)
                    try:
                        hp.wait_for_url(base + want, timeout=5000)
                    except Exception:
                        pass
                    check(f'hero button {sel.split(".")[-1]} at {w}px opens {want}', hp.url == base + want, hp.url)
                    hp.close()
            br.close()
    finally:
        srv.terminate()
    print('\nRESULT:', 'all passed' if not fails else f'{len(fails)} FAILED')
    sys.exit(1 if fails else 0)


main()
