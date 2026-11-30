"""Pixel-compare two builds of the site, screen by screen, to prove a code change did not change the design.

  python3 tools/visual_diff.py OLD_DIR NEW_DIR [--pages index,services,about,contact,404]
         [--sizes 390x844,411x760z,1440x900,1100x800] [--modes static,motion] [--step .9]

Both folders are served with tools/serve.py rules (clean URLs), so an old build with about.html and a new one
served at /about compare like for like. For every page, size and mode it scrolls down the page one step at a time
and screenshots both builds at the same position.

Determinism: the page clock is faked (setTimeout, requestAnimationFrame, Date, performance.now), so JS-driven
animation is at exactly the same time in both builds; CSS transitions are finished and infinite CSS loops are
parked at t=0 before each screenshot (SVG SMIL timelines too).
 - mode static: prefers-reduced-motion (static final states)
 - mode motion: normal motion (Lenis, pinned scenes, reveals)
 - size suffix z: Android-style enlarged text (x1.15), as in tools/shoot.py

Also fails on page errors and on any request that 404s or fails in the new build.
A screen must differ on all --attempts (default 3) fresh runs to count. Diff images go to shots/diff/. Exit code 1 if anything differs.
Needs: pip install playwright && python3 -m playwright install chromium
"""
import asyncio, base64, sys, threading
from datetime import datetime, timedelta, timezone
from pathlib import Path
from playwright.async_api import async_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from serve import Server, make_handler

ROOT = Path(__file__).resolve().parent.parent
PATHS = {'index': '/', 'services': '/services', 'about': '/about', 'contact': '/contact', '404': '/no-such-page'}


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


OLD, NEW = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
PAGES = arg('--pages', 'index,services,about,contact,404').split(',')
SIZES = arg('--sizes', '390x844,411x760z,1440x900,1100x800').split(',')
MODES = arg('--modes', 'static,motion').split(',')
STEP = float(arg('--step', '.9'))
ATTEMPTS = int(arg('--attempts', '3'))
OUT = ROOT / 'shots' / 'diff'
T0 = datetime(2026, 7, 1, 12, tzinfo=timezone.utc)

# skip the homepage intro, and make Math.random repeatable (hero packets, 404 particles)
SEED = """try{sessionStorage.setItem('dbnav',Date.now())}catch(e){}
{let s=20061;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648}}"""
SETTLE = """()=>{document.getAnimations().forEach(a=>{try{const t=a.effect.getComputedTiming();
 if(t.iterations===Infinity){a.pause();a.currentTime=0}else a.finish()}catch(e){}});
 document.querySelectorAll('svg').forEach(v=>{if(v.pauseAnimations){v.pauseAnimations();v.setCurrentTime(0)}})}"""
ZOOM = """z=>{const els=[...document.querySelectorAll('main *')];const fs=els.map(e=>parseFloat(getComputedStyle(e).fontSize));
 els.forEach((e,i)=>e.style.fontSize=(fs[i]*(/H[1-3]/.test(e.tagName)?1+(z-1)/2:z))+'px');dispatchEvent(new Event('resize'))}"""
COMPARE = """async ([a,b])=>{const ld=s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src='data:image/png;base64,'+s});
 const [A,B]=await Promise.all([ld(a),ld(b)]);if(A.width!==B.width||A.height!==B.height)return {n:-1};
 const c=document.createElement('canvas');c.width=A.width;c.height=A.height;const x=c.getContext('2d');
 x.drawImage(A,0,0);const da=x.getImageData(0,0,c.width,c.height);x.drawImage(B,0,0);const db=x.getImageData(0,0,c.width,c.height);
 let n=0;for(let i=0;i<da.data.length;i+=4){const d=Math.abs(da.data[i]-db.data[i])+Math.abs(da.data[i+1]-db.data[i+1])+Math.abs(da.data[i+2]-db.data[i+2]);
  if(d>0){n++;db.data[i]=255;db.data[i+1]=0;db.data[i+2]=60}else{const g=(db.data[i]+db.data[i+1]+db.data[i+2])/3*.3+170;db.data[i]=db.data[i+1]=db.data[i+2]=g}}
 if(!n)return {n};x.putImageData(db,0,0);return {n,img:c.toDataURL('image/png').split(',')[1]}}"""


def serve(root):
    s = Server(('127.0.0.1', 0), make_handler(root))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{s.server_address[1]}'


async def open_page(browser, base, path, w, h, zoom, mode, problems, label):
    ctx = await browser.new_context(viewport={'width': w, 'height': h}, is_mobile=w < 600, has_touch=w < 600,
                                    reduced_motion='reduce' if mode == 'static' else 'no-preference')
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e: problems.append(f'{label} page error: {e}'))
    pg.on('requestfailed', lambda r: problems.append(f'{label} request failed: {r.url}'))
    pg.on('response', lambda r: r.status >= 400 and not r.url.endswith('/no-such-page') and problems.append(f'{label} HTTP {r.status}: {r.url}'))
    await pg.add_init_script(SEED)
    await pg.clock.install(time=T0)  # fixed date so the © year and Date-based state match
    await pg.clock.pause_at(T0 + timedelta(seconds=1))  # time moves only when we advance it (run_for)
    await pg.goto(base + path, wait_until='networkidle')
    await pg.evaluate('async()=>{await document.fonts.ready;await Promise.all([...document.fonts].filter(f=>f.status==="loading").map(f=>f.loaded))}')
    await pg.wait_for_timeout(200)
    await pg.clock.run_for(1500)
    if zoom:
        await pg.evaluate(ZOOM, 1.15)
        await pg.clock.run_for(800)
    return ctx, pg


async def shot(pg, y):
    await pg.evaluate(f'scrollTo(0,{y})')
    await pg.wait_for_timeout(60)
    for _ in range(3):
        await pg.clock.run_for(600)
        await pg.wait_for_timeout(30)
    await pg.evaluate(SETTLE)
    return await pg.screenshot()


async def compare_once(browser, cmp, bases, page, w, h, zoom, mode, problems, tag, keep):
    (co, po), (cn, pn) = await asyncio.gather(
        open_page(browser, bases[0], PATHS[page], w, h, zoom, mode, [], 'old'),
        open_page(browser, bases[1], PATHS[page], w, h, zoom, mode, problems, f'new {tag}'))
    ho, hn = await po.evaluate('document.documentElement.scrollHeight'), await pn.evaluate('document.documentElement.scrollHeight')
    diffs, y, i = {}, 0, 0
    if ho != hn:
        diffs['height'] = f'page height {ho} -> {hn}'
    while True:
        a, b = await asyncio.gather(shot(po, y), shot(pn, y))
        r = await cmp.evaluate(COMPARE, [base64.b64encode(a).decode(), base64.b64encode(b).decode()])
        if r['n']:
            diffs[i] = f'y={y}: {r["n"]} px differ'
            if keep and r.get('img'):
                OUT.mkdir(parents=True, exist_ok=True)
                for suf, data in (('', base64.b64decode(r['img'])), ('-old', a), ('-new', b)):
                    (OUT / f'{tag}-{i:02d}{suf}.png').write_bytes(data)
        if y >= max(ho, hn) - h:
            break
        y = min(int(y + h * STEP), max(ho, hn) - h)
        i += 1
    await co.close(); await cn.close()
    return diffs, i + 1


async def run_case(browser, cmp, bases, page, size, mode, problems):
    """A screen only counts as different if it differs on every attempt: the site has a few real-time races of its
    own (random 404 probe packets, rebuilds on font/resize events), which come and go; a real regression stays."""
    zoom = size.endswith('z')
    w, h = map(int, size.rstrip('z').split('x'))
    tag = f'{page}-{size}-{mode}'
    stable, n = None, 0
    for attempt in range(ATTEMPTS):
        diffs, n = await compare_once(browser, cmp, bases, page, w, h, zoom, mode, problems, tag, attempt == ATTEMPTS - 1)
        stable = diffs if stable is None else {k: v for k, v in diffs.items() if k in stable}
        if not stable:
            break
    bad = list(stable.values())
    print(f'{"FAIL" if bad else "ok  "} {tag:32} {n} screens' + (': ' + '; '.join(bad[:6]) if bad else ''), flush=True)
    return not bad


async def main():
    bases = serve(OLD), serve(NEW)
    problems = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=['--font-render-hinting=none', '--disable-lcd-text', '--disable-gpu', '--disable-partial-raster', '--force-color-profile=srgb', '--disable-skia-runtime-opts'])
        cmp = await (await browser.new_context()).new_page()
        sem = asyncio.Semaphore(4)

        async def guarded(*a):
            async with sem:
                return await run_case(browser, cmp, bases, *a, problems)
        res = await asyncio.gather(*[guarded(pg, s, m) for pg in PAGES for s in SIZES for m in MODES])
        await browser.close()
    for x in sorted(set(problems)):
        print('PROBLEM', x)
    ok = all(res) and not problems
    print('\nRESULT:', 'identical' if ok else 'DIFFERENCES FOUND (see shots/diff/)')
    sys.exit(0 if ok else 1)


asyncio.run(main())
