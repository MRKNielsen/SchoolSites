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
import asyncio, json, os, re, sys
from PIL import Image, ImageChops
from playwright.async_api import async_playwright

ROOT, OUT, DECKS = sys.argv[1], sys.argv[2], sys.argv[3:]

PRINT_CSS = """
.graph-card, .balance-card, .area-card, .rectfig, .fmachine, .tiles, .exprbig, .moves, .lr, .subjbox, .sq, .anlegend, .termgrid, .typegrid, .quadgrid { background:#fff !important; box-shadow:none !important; }
.reveal-btn { display:none !important; }
.graph-card .figcap { display:none !important; }   /* the book prints the caption itself (figcap) */
.answers-blind .a { color: inherit !important; background: #fff !important; border-color: transparent !important; }
"""

# the figures, in the order build_workbook.py meets them (keep the two in step):
# walk each teaching slide's I Do column (or the whole slide if it isn't a pair),
# stopping at a figure; then the figures in its question cards' answers
FIGSEL = ('.graph-card, .balance-card, .area-card, .rectfig, .fmachine, .tiles, '
          'table.vtable, .exprbig, .moves, .lr, .subjbox, '
          '.steps4, .attempt, .work, .sq, .anlegend, .termgrid, .typegrid, .quadgrid')
FIND = """(slide) => {
  const FIGCLS = new Set(%s);
  const s = document.querySelectorAll('main > section')[slide];
  s.querySelectorAll('.gstage').forEach(g => { g.classList.add('on'); g.classList.remove('now', 'done'); });
  s.querySelectorAll('.a, .sol-group, .steps > li').forEach(a => a.classList.add('shown'));
  const isFig = el => [...el.classList].some(c => FIGCLS.has(c)) && (el.tagName !== 'TABLE' || el.classList.contains('vtable') || el.classList.contains('graph-card'));
  const out = [], qs = [];
  const walk = el => { for (const ch of el.children) {
    const c = ch.classList;
    if (['SPAN', 'BUTTON', 'DETAILS', 'H2'].includes(ch.tagName) || c.contains('eyebrow')) continue;
    if (c.contains('qcard')) { qs.push(ch); continue; }
    if (isFig(ch)) { out.push(ch); continue; }
    if (c.contains('algo-split')) { out.push(ch.querySelector('.graph-card')); continue; }
    if (c.contains('box') || c.contains('steps') || ch.tagName === 'TABLE') continue;
    if (ch.tagName === 'DIV' && ch.firstElementChild) walk(ch);
  } };
  const split = s.querySelector('.cols.split');
  if (split) { walk(split.children[0]); qs.push(...split.children[1].querySelectorAll('.qcard')); }
  else walk(s);
  for (const q of qs) { const a = q.querySelector('.a'); if (!a) continue;
    a.querySelectorAll('svg.algo, .graph-card').forEach(f => { if (!(f.matches('svg') && f.closest('.graph-card'))) out.push(f); }); }
  out.forEach((el, i) => el.setAttribute('data-figk', i + 1));
  return out.length;
}""" % json.dumps(sorted({x.strip().split('.')[-1] for x in FIGSEL.split(',')}))

def roles(path):
    """teaching slides: after the warm-up, before the hinge (as build_workbook.py)"""
    secs = re.findall(r'<section[^>]*>.*?</section>', open(path, encoding='utf-8').read(), re.S)
    h2 = [re.sub(r'<[^>]+>', ' ', (re.search(r'<h2[^>]*>(.*?)</h2>', x, re.S) or [None, ''])[1]) for x in secs]
    lbl = lambda x: re.search(r'class="lbl"[^>]*>\s*Learning intention', x) is not None
    li = next(i for i, (h, x) in enumerate(zip(h2, secs)) if 'Learning intention' in h or (i and lbl(x)))
    num = next((i for i, h in enumerate(h2) if 'Quick-fire' in h), 0)
    # the hinge closes the teaching slides; decks without one (Algebra AL6-AL11) stop at the first You Do slide
    hinge = next((i for i, h in enumerate(h2) if 'Hinge question' in h), None)
    if hinge is None:
        hinge = next(i for i, x in enumerate(secs) if 'box try' in x or 'Booklet practice' in h2[i] or 'Required textbook' in h2[i])
    return range(max(li, num) + 2, hinge)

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
            if code.startswith('AL'):   # above-level books hold two units, each with its own AL1, AL2, ...
                code = '%s-%s' % (os.path.basename(os.path.dirname(os.path.abspath(deck))), code)
            await pg.goto('file://' + os.path.abspath(deck))
            await pg.add_style_tag(content=PRINT_CSS)
            await pg.wait_for_timeout(600)
            k = 0
            for slide in roles(deck):
                await pg.evaluate("i=>document.dispatchEvent(new CustomEvent('deck:goto',{detail:{slide:i},cancelable:true}))", slide)
                await pg.wait_for_timeout(250)
                n = await pg.evaluate(FIND, slide)
                await pg.wait_for_timeout(200)
                for i in range(1, n + 1):
                    c = await pg.query_selector('main > section.active [data-figk="%d"]' % i)
                    k += 1
                    # the drawing itself, not its plate: the plate's edge runs into its neighbours
                    target = (await c.query_selector('svg.algo, .numfig, table, .colcalc')) if await c.evaluate("e => e.classList.contains('graph-card')") else None
                    target = target or c
                    await target.scroll_into_view_if_needed()
                    f = os.path.join(OUT, '%s-f%d.png' % (code, k))
                    await target.screenshot(path=f)
                    trim(f)
            print(code, k, 'figures')
            total += k
        print('total', total)
        await b.close()

asyncio.run(main())
