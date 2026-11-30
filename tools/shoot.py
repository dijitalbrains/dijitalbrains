"""Screenshot a page at a size and scroll positions (Playwright, Chromium).
Usage: python3 tools/shoot.py index.html 390 844 m "#hero:0,#services:.5,#foot:1"
Each position is  <selector>:<fraction>  -> scrolls so that fraction of the section's pinned scroll has passed.
Writes shots/<tag><n>.png. The homepage intro is skipped automatically.
Add --zoom 1.15 to simulate an enlarged phone text size (Android font scaling)."""
import asyncio, sys
from pathlib import Path
from playwright.async_api import async_playwright
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from serve import Server, make_handler
import threading
_srv = Server(('127.0.0.1', 0), make_handler(ROOT / 'dist'))
threading.Thread(target=_srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{_srv.server_address[1]}'
def url(f):  # 'index.html' / 'about.html' / 'about' -> clean URL on the local server
    f = f.removesuffix('.html')
    return BASE + ('/' if f in ('', 'index') else '/' + f)
f, W, H, tag, ys = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5].split(',')
zoom = float(sys.argv[sys.argv.index('--zoom') + 1]) if '--zoom' in sys.argv else 0
async def main():
    (ROOT / 'shots').mkdir(exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': W, 'height': H}, has_touch=W < 600, is_mobile=W < 600)
        await pg.add_init_script("try{sessionStorage.setItem('dbnav',Date.now())}catch(e){}")
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(url(f)); await pg.wait_for_timeout(1500)
        if zoom:
            await pg.evaluate(f"""(()=>{{const els=[...document.querySelectorAll('main *')];const fs=els.map(e=>parseFloat(getComputedStyle(e).fontSize));
              els.forEach((e,i)=>e.style.fontSize=(fs[i]*(/H[1-3]/.test(e.tagName)?1+({zoom}-1)/2:{zoom}))+'px');dispatchEvent(new Event('resize'))}})()""")
            await pg.wait_for_timeout(800)
        for i, y in enumerate(ys):
            s, fr = y.split(':')
            await pg.evaluate(f"(()=>{{const e=document.querySelector('{s}');const r=e.getBoundingClientRect();scrollTo(0,scrollY+r.top+(e.offsetHeight-innerHeight)*{fr})}})()")
            await pg.wait_for_timeout(1800)
            await pg.screenshot(path=str(ROOT / 'shots' / f'{tag}{i}.png'))
        print(tag, 'errors:', errs or 'none')
        await b.close()
asyncio.run(main())
