"""Generate the favicon set and the social share image from the brand files. Run when the logo changes:

    python3 tools/make_icons.py     (needs Playwright; writes into public/, commit the results)

public/favicon.ico            16/32/48 px (old browsers, and the /favicon.ico that browsers ask for by default)
public/favicon.png            96 x 96, transparent (Google Search shows a multiple of 48 px)
public/apple-touch-icon.png   180 x 180 on white (iOS home screen does not support transparency)
public/og-image.png           1200 x 630 share card (Facebook, LinkedIn, WhatsApp, X): the intro's look —
                              night background, logo, wordmark, "Making Ideas Happen."
"""
import asyncio, base64, struct
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
PUB, BRAND = ROOT / 'public', ROOT / 'public' / 'assets' / 'brand'
FONTS = ROOT / 'public' / 'assets' / 'fonts'
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()

ICON = """<body style="margin:0"><canvas id="c"></canvas><script>
async function icon(size, pad, bg){const c=document.getElementById('c');c.width=c.height=size;const x=c.getContext('2d');
 x.clearRect(0,0,size,size);if(bg){x.fillStyle=bg;x.fillRect(0,0,size,size)}
 const i=new Image();i.src='data:image/png;base64,MARK';await i.decode();
 const w=size-2*pad,h=w*i.height/i.width;x.imageSmoothingQuality='high';x.drawImage(i,pad,(size-h)/2,w,h);
 return c.toDataURL('image/png').split(',')[1]}</script></body>"""

OG = """<html><head><style>
@font-face{font-family:'Inter Tight';font-weight:600;src:url(data:font/woff2;base64,FONT) format('woff2')}
body{margin:0;width:1200px;height:630px;overflow:hidden;background:#050B14;font-family:'Inter Tight',sans-serif;
 display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;position:relative}
body:before{content:"";position:absolute;inset:0;background:radial-gradient(60% 70% at 88% 8%,rgba(180,204,48,.20),transparent 60%),
 radial-gradient(55% 65% at 8% 100%,rgba(38,169,220,.18),transparent 60%)}
.m{height:170px;position:relative;filter:drop-shadow(0 0 40px rgba(180,204,48,.25))}
.w{height:62px;position:relative}
p{margin:4px 0 0;color:#EEF3F8;font-size:46px;font-weight:600;letter-spacing:-.035em;position:relative}
p i{color:#B4CC30;font-style:normal}
</style></head><body><img class="m" src="data:image/png;base64,MARK"><img class="w" src="data:image/png;base64,WORD">
<p>Making Ideas Happen<i>.</i></p></body></html>"""


def ico(pngs):
    """An .ico file holding PNG images (supported by every browser since IE Vista era)."""
    head = struct.pack('<HHH', 0, 1, len(pngs))
    off, dirs, data = 6 + 16 * len(pngs), b'', b''
    for size, png in pngs:
        dirs += struct.pack('<BBBBHHII', size % 256, size % 256, 0, 0, 1, 32, len(png), off + len(data))
        data += png
    return head + dirs + data


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        await pg.set_content(ICON.replace('MARK', b64(BRAND / 'mark.png')))
        get = lambda size, pad, bg='': pg.evaluate('([s,p,b])=>icon(s,p,b)', [size, pad, bg])
        icos = [(s, base64.b64decode(await get(s, 0))) for s in (16, 32, 48)]
        (PUB / 'favicon.ico').write_bytes(ico(icos))
        (PUB / 'favicon.png').write_bytes(base64.b64decode(await get(96, 2)))
        (PUB / 'apple-touch-icon.png').write_bytes(base64.b64decode(await get(180, 26, '#ffffff')))
        og = await b.new_page(viewport={'width': 1200, 'height': 630})
        font = next(FONTS.glob('inter-tight-latin-[0-9a-f]*.woff2'))
        await og.set_content(OG.replace('MARK', b64(BRAND / 'mark.png')).replace('WORD', b64(BRAND / 'word.png')).replace('FONT', b64(font)))
        await og.evaluate('document.fonts.ready')
        await og.screenshot(path=str(PUB / 'og-image.png'))
        await b.close()
    for f in ('favicon.ico', 'favicon.png', 'apple-touch-icon.png', 'og-image.png'):
        print(f, (PUB / f).stat().st_size, 'bytes')


asyncio.run(main())
