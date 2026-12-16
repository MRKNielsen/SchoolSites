"""Add a "PowerPoint" link under every Year 7 maths lesson card on the unit pages.

    python3 tools/deck-to-pptx/link_maths.py .

Each <a class="deck-card" href="X_Slides.html">…</a> becomes
    <div class="deck-item">
      <a class="deck-card" …>…</a>
      <a class="dc-wslink" href="pptx/X.pptx" download="…">PowerPoint .pptx</a>
    </div>
(the .deck-item / .dc-wslink pattern in assets/css/course.css). Only cards whose
pptx/X.pptx exists get a link. Safe to rerun: a card already inside a
.deck-item is left alone.
"""
import sys, os, re, glob, html

root = sys.argv[1] if len(sys.argv) > 1 else "."
CARD = re.compile(r'(?P<ind>[ \t]*)(?P<card><a class="deck-card(?P<cls>[^"]*)" href="(?P<href>[^"]*_Slides\.html)">.*?</a>)', re.S)

def nice(base):
    # 1C_Adding_and_Subtracting_Positive_Integers -> "1C Adding and Subtracting Positive Integers"
    return base.replace("_", " ")

total = 0
for page in sorted(glob.glob(os.path.join(root, "year7-mathematics", "*", "index.html"))):
    src = open(page, encoding="utf-8").read()
    unit = os.path.dirname(page)

    def wrap(m):
        start = m.start()
        before = src[max(0, start - 80):start]
        if 'class="deck-item"' in before.split("</div>")[-1]:
            return m.group(0)            # already wrapped
        href = m.group("href")
        d, f = os.path.split(href)
        base = f[:-len("_Slides.html")]
        pptx = (d + "/" if d else "") + "pptx/" + base + ".pptx"
        if not os.path.exists(os.path.normpath(os.path.join(unit, pptx))):
            return m.group(0)
        ind = m.group("ind")
        nonlocal_added[0] += 1
        return (f'{ind}<div class="deck-item">\n'
                f'{ind}{m.group("card")}\n'
                f'{ind}<a class="dc-wslink" href="{pptx}" download="{html.escape(nice(base))}.pptx">'
                f'<span class="wl-ico">&#8681;</span><span class="wl-label">PowerPoint</span>'
                f'<span class="wl-marks">.pptx</span></a>\n'
                f'{ind}</div>')

    nonlocal_added = [0]
    out = CARD.sub(wrap, src)
    if out != src:
        open(page, "w", encoding="utf-8").write(out)
    total += nonlocal_added[0]
    print(f"{os.path.relpath(page, root)}: {nonlocal_added[0]} PowerPoint links")
print("total", total)
