#!/usr/bin/env python3
"""Export the I Do / We Do figures of the Year 7 Maths decks as PNGs for the workbook.

Every figure on a deck's teaching slides (slide 5 up to the hinge: I Do | We Do
pairs, and Fractions' Compare / Build slides) -- each
.graph-card, and each finished written algorithm (svg.algo) set straight into a
We Do answer -- is captured in document order as <code>-f<k>.png (k from 1), fully built: every
staged part showing, no "current step" highlight, answers revealed. The workbook
generator (build_workbook.py) walks the same cards in the same order, so figure
k in the book is figure k on the slides.

Needs Python Playwright (Chromium). Usage:
  python3 export_figs.py SITE_ROOT OUT_DIR deck.html [deck.html ...]
"""
import asyncio, os, re, sys
from PIL import Image, ImageChops
from playwright.async_api import async_playwright

ROOT, OUT, DECKS = sys.argv[1], sys.argv[2], sys.argv[3:]

PRINT_CSS = """
.graph-card { background:#fff !important; box-shadow:none !important; }
.answers-blind .a { color: inherit !important; background: #fff !important; border-color: transparent !important; }
"""

SEL = '.graph-card, .a > svg.algo'
FORCE = """(slide) => {
  const SEL = '%s';
  const s = document.querySelectorAll('main > section')[slide];
  s.querySelectorAll('.gstage').forEach(g => { g.classList.add('on'); g.classList.remove('now', 'done'); });
  s.querySelectorAll('.a').forEach(a => a.classList.add('shown'));
  return s.querySelectorAll(SEL).length;
}""" % SEL

def trim(f, pad=18):
    """crop to the drawing: a figure on a wide plate would otherwise print tiny"""
    im = Image.open(f).convert('RGB')
    # content = anything clearly darker than paper (ignores the plate's faint edge)
    bbox = im.convert('L').point(lambda v: 255 if v < 215 else 0).getbbox()
    if bbox:
        l, t, r, b = bbox
        im.crop((max(0, l - pad), max(0, t - pad), min(im.width, r + pad), min(im.height, b + pad))).save(f)

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=3)
        total = 0
        for deck in DECKS:
            code = re.match(r'(\w+?)_', os.path.basename(deck)).group(1)
            await pg.goto('file://' + os.path.abspath(deck))
            await pg.add_style_tag(content=PRINT_CSS)
            await pg.wait_for_timeout(600)
            k = 0
            nsl = await pg.evaluate("document.querySelectorAll('main > section').length")
            for slide in range(4, nsl - 5):          # every teaching slide: after the warm-up, before the hinge
                await pg.evaluate("i=>document.dispatchEvent(new CustomEvent('deck:goto',{detail:{slide:i},cancelable:true}))", slide)
                await pg.wait_for_timeout(250)
                n = await pg.evaluate(FORCE, slide)
                await pg.wait_for_timeout(150)
                cards = await pg.query_selector_all(', '.join('main > section.active ' + x.strip() for x in SEL.split(',')))
                assert len(cards) == n
                for c in cards:
                    k += 1
                    # the drawing itself, not its plate: the plate's edge runs into its neighbours
                    target = await c.query_selector('svg.algo, .numfig, table, .colcalc') or c
                    await target.scroll_into_view_if_needed()
                    f = os.path.join(OUT, '%s-f%d.png' % (code, k))
                    await target.screenshot(path=f)
                    trim(f)
            print(code, k, 'figures')
            total += k
        print('total', total)
        await b.close()

asyncio.run(main())
