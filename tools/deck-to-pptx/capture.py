"""Render a deck in headless Chromium and dump every slide's shapes + images.

usage: python3 capture.py SITE_ROOT OUT_DIR unit/deckN.html [...]
Writes OUT_DIR/<unit>/<deck>/slides.json and pictures beside it.
"""
import asyncio, json, os, sys, zlib
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = open(os.path.join(HERE, "extract.js"), encoding="utf8").read()

# Seeded Math.random, so the review-quiz questions are reproducible per deck.
SEED_JS = """
(() => { let a = %d >>> 0;
  Math.random = function () { a |= 0; a = a + 0x6D2B79F5 | 0;
    let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296; }; })();
"""
# Calibri-metric Carlito, so text measured here wraps the same in PowerPoint.
CSS = """
* { font-family: Carlito, Calibri, sans-serif !important; }
.progress, .lessontag, .homebtn, .navbar, .nav, .controls, .keyhint, .sn-tab, .sn-drawer,
.tt-tab, #sitenav, .sitenav, .counter { visibility: hidden !important; }
"""


def walk(nodes):
    for n in nodes:
        yield n
        for k in ("kids",):
            if n.get(k): yield from walk(n[k])
        if n.get("t") == "cols":
            for c in n["cols"]: yield from walk(c)
        if n.get("t") in ("steps", "list"):
            for it in n["items"]: yield from walk(it.get("kids") or [])


async def capture(page, site, out, rel):
    unit, deck = rel.split("/")[-2], os.path.splitext(rel.split("/")[-1])[0]
    d = os.path.join(out, unit, deck)
    os.makedirs(d, exist_ok=True)
    await page.add_init_script(SEED_JS % zlib.crc32(rel.encode()))
    await page.goto("file://" + os.path.join(site, rel))
    await page.add_style_tag(content=CSS)
    await page.add_script_tag(content=EXTRACT)
    await page.wait_for_timeout(600)
    await page.evaluate("() => window.MathJax && MathJax.startup && MathJax.startup.promise ? MathJax.startup.promise : null")
    await page.wait_for_timeout(300)
    meta = await page.evaluate("""() => ({
        title: document.title,
        tag: (document.querySelector('.lessontag') || {}).textContent || '',
        n: document.querySelectorAll('main.deck > section.slide').length })""")
    slides = []
    for i in range(meta["n"]):
        npre = await page.evaluate("i => window.__pptx2.activate(i)", i)
        await page.wait_for_timeout(120)
        for k in range(1, npre + 1):
            el = await page.query_selector(f'section.slide.active svg[data-ppt-pre="{k}"]')
            try:
                await el.screenshot(path=os.path.join(d, f"s{i}_pre{k}.png"), animations="disabled")
            except Exception as e:
                print("  pre-shot failed", rel, i, k, e)
        clicks = await page.evaluate("i => window.__pptx2.prepare(i)", i)
        await page.wait_for_timeout(250)
        info = await page.evaluate("i => window.__pptx2.read(i)", i)
        info["clicks"] = clicks
        if not info["skip"]:
            for sh in walk(info["body"]):
                if sh.get("t") != "fig":
                    continue
                el = await page.query_selector(f'[data-ppt-id="{sh["id"]}"]')
                fn = f's{i}_img{sh["id"]}.png'
                try:
                    await el.screenshot(path=os.path.join(d, fn), animations="disabled")
                    sh["file"] = fn
                except Exception as e:
                    print("  shot failed", rel, i, sh["id"], e)
                if sh.get("pre"):
                    sh["prefile"] = f's{i}_pre{sh["pre"]}.png'
        slides.append(info)
    meta["slides"] = slides
    meta["rel"] = rel
    with open(os.path.join(d, "slides.json"), "w", encoding="utf8") as f:
        json.dump(meta, f)
    print("captured", rel, len(slides), "slides", flush=True)


async def main(site, out, rels):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for rel in rels:
            ctx = await b.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=2)
            page = await ctx.new_page()
            await page.route(lambda u: not u.startswith("file:"), lambda r: r.abort())
            try:
                await capture(page, site, out, rel)
            except Exception as e:
                print("FAILED", rel, e, flush=True)
            await ctx.close()
        await b.close()

if __name__ == "__main__":
    asyncio.run(main(os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3:]))
