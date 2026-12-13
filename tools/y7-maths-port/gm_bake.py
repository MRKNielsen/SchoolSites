"""Bake George's JS-drawn figures (Geometry .fig*[data-fig], Measurement .fig[data-kind],
the protractor .pr) into static SVG in a copy of each source deck, so old2v1/port_unit can
take them like any other SVG. A figure staged with a step list (data-sync) keeps its
.gstage groups and becomes data-steps-for."""
import asyncio, glob, os, re, sys
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright
SEL = '[data-fig], .fig[data-kind], .pr'
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
        for f in sorted(glob.glob(os.path.join(SRC, '*.html'))):
            await pg.goto('file://' + os.path.abspath(f)); await pg.wait_for_timeout(700)
            inner = await pg.evaluate("s => [...document.querySelectorAll(s)].map(e => e.innerHTML)", SEL)
            soup = BeautifulSoup(open(f, encoding='utf-8').read(), 'html.parser')
            els = soup.select(SEL)
            assert len(els) == len(inner), (f, len(els), len(inner))
            for el, h in zip(els, inner):
                if not h.strip():
                    print('  empty figure in', os.path.basename(f), el.attrs); continue
                el.clear(); el.append(BeautifulSoup(h, 'html.parser'))
                for a in ('data-fig', 'data-kind', 'data-meas', 'data-pr'):
                    if el.has_attr(a): del el[a]
                if el.has_attr('data-sync'):
                    el['data-steps-for'] = '#' + el['data-sync']; del el['data-sync']
                el['class'] = el.get('class', []) + ['figbake']
            for k, el in enumerate(els):   # marker/clip ids repeat from figure to figure: make them unique
                for d in el.select('[id]'):
                    old = d['id']; new = '%s-f%d' % (old, k)
                    d['id'] = new
                    for r in el.find_all(True):
                        for at, v in list(r.attrs.items()):
                            if isinstance(v, str) and 'url(#%s)' % old in v:
                                r[at] = v.replace('url(#%s)' % old, 'url(#%s)' % new)
                            if at in ('href', 'xlink:href') and v == '#' + old:
                                r[at] = '#' + new
                for g in el.select('.gstage'):
                    if g.has_attr('style'): del g['style']
            # inline scripts/styles inside slides go (the site's pages carry none); 10F's
            # cut-and-slide parallelogram becomes a staged figure on its step list
            for sec in soup.select('section'):
                for x in sec.find_all(['script', 'style']): x.decompose()
            pgsvg = soup.find('svg', id='pgSvg')
            if pgsvg:
                btn = soup.find(id='pgBtn'); btn.decompose()
                wrap = soup.new_tag('div', attrs={'class': 'fig figbake', 'data-steps-for': '#ex1'})
                pgsvg.wrap(wrap)
                tri = pgsvg.find(id='pgTri'); del tri['id']
                moved = BeautifulSoup(str(tri), 'html.parser').g
                tri['class'] = ['gstage']; tri['data-stage'] = '0'; tri['data-done'] = '1'
                moved['class'] = ['gstage']; moved['data-stage'] = '1'; moved['transform'] = 'translate(150 0)'
                tri.insert_after(moved)
                cp, cr = pgsvg.find(id='pgCapP'), pgsvg.find(id='pgCapR')
                for t, st, done in ((cp, '0', '1'), (cr, '1', None)):
                    del t['id']
                    if t.has_attr('style'): del t['style']
                    g = soup.new_tag('g', attrs={'class': 'gstage', 'data-stage': st})
                    if done: g['data-done'] = done
                    t.wrap(g)
                del pgsvg['id']
            open(os.path.join(OUT, os.path.basename(f)), 'w', encoding='utf-8').write(str(soup))
            print(os.path.basename(f)[:50], len(els), 'figures')
        await b.close()
asyncio.run(main())
