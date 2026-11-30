"""Scroll each page top to bottom and report frame times (dropped frames > 25 ms with their scrollY).
Usage: python3 tools/perf.py index.html,services.html 1440 900     (desktop: mouse wheel, Lenis active)
       python3 tools/perf.py index.html 390 844                    (phone: scripted scroll)"""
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
pages = sys.argv[1].split(','); W, H = int(sys.argv[2]), int(sys.argv[3])
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for f in pages:
            pg = await b.new_page(viewport={'width': W, 'height': H}, has_touch=W < 600, is_mobile=W < 600)
            await pg.add_init_script("try{sessionStorage.setItem('dbnav',Date.now())}catch(e){};window.__ft=[];(function r(t){if(window.__lt)window.__ft.push([t-window.__lt,scrollY]);window.__lt=t;requestAnimationFrame(r)})(0)")
            await pg.goto(url(f)); await pg.wait_for_timeout(1500)
            await pg.evaluate("window.__ft=[]")
            tot = await pg.evaluate("document.documentElement.scrollHeight-innerHeight"); y = 0
            while y < tot:
                if W < 600: await pg.evaluate(f"scrollTo(0,{y})")
                else: await pg.mouse.wheel(0, 100)
                y += 100; await pg.wait_for_timeout(40)
            ft = await pg.evaluate("window.__ft"); d = sorted(x[0] for x in ft); n = len(d)
            bad = [(round(x[0]), round(x[1])) for x in ft if x[0] > 25]
            print(f, 'frames', n, 'median', round(d[n // 2], 1), 'p95', round(d[int(n * .95)], 1), 'dropped', len(bad), bad[:20])
            await pg.close()
        await b.close()
asyncio.run(main())
