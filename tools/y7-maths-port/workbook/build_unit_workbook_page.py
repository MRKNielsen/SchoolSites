#!/usr/bin/env python3
"""Write <unit>/workbook.html for a one-unit Year 7 maths workbook (Statistics
and Data, Fractions and Percentages, ...): the PDF in a frame, then each
lesson's slides with the page it starts on (read from the built PDF's
contents page), and add the workbook card to the unit's index.html once.

Run from year7-mathematics/ after a rebuild:
  python3 ../tools/y7-maths-port/workbook/build_unit_workbook_page.py statistics \\
      booklet/Statistics_and_Data_Workbook_Yr7.pdf "Statistics and Data" 8

A book that covers two units (built with two unit specs, e.g. Algebra &
Equations for one CAT) names the first unit's title with --title and each
further unit with --also unit:chapter:Title. The page lives in the first
unit's folder; every unit's index.html gets the card:
  python3 ../tools/y7-maths-port/workbook/build_unit_workbook_page.py algebra \\
      booklet/Algebra_and_Equations_Workbook_Yr7.pdf "Algebra & Equations" 4 \\
      --title Algebra --also equations:9:Equations

(The first book, Whole Numbers & Number Patterns, has its own page script:
build_workbook_page.py.)
"""
import re, sys, glob, os, subprocess, html

UNIT, PDF, BOOK, CHAP = sys.argv[1:5]
opts = sys.argv[5:]
TITLE = opts[opts.index('--title') + 1] if '--title' in opts else BOOK
UNITS = [(UNIT, CHAP, TITLE)] + [tuple(opts[i + 1].split(':', 2)) for i, o in enumerate(opts) if o == '--also']
os.chdir(UNIT)
PDFREL = '../' + PDF
idx = open('index.html', encoding='utf-8').read()
head = idx[:idx.index('<body')]
head = re.sub(r'<title>.*?</title>', '<title>%s workbook · Year 7 Mathematics</title>' % html.escape(BOOK), head)

def unit_lessons(u):
    pre = '' if u == UNIT else '../%s/' % u
    out = []
    for f in sorted(glob.glob(pre + '*_Slides.html'), key=lambda f: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', f)]):
        b = os.path.basename(f)
        if b.startswith('AL'):
            continue
        t = re.search(r'<h1>(.*?)</h1>', open(f, encoding='utf-8').read()).group(1)
        out.append((b.split('_')[0], f, t))
    return out
per_unit = [(u, c, t, unit_lessons(u)) for u, c, t in UNITS]
lessons = [l for *_, ls in per_unit for l in ls]
REVIEWS = [t + ' review' for _, _, t in UNITS] + ['CAT review']

info = subprocess.run(['pdfinfo', '../' + PDF], capture_output=True, text=True).stdout
PAGES = re.search(r'Pages:\s+(\d+)', info).group(1)
txt = subprocess.run(['pdftotext', '-f', '2', '-l', '2', '-layout', '../' + PDF, '-'], capture_output=True, text=True).stdout
toc = {}
for m in re.finditer(r'Lesson \d+\s*\S\s*(\w+)\b.*?(\d+)\s*$', txt, re.M):
    toc[m.group(1)] = m.group(2)
for name in REVIEWS:
    toc[name] = re.search(re.escape(name) + r'[\s.]*(\d+)', txt).group(1)
assert all(c in toc for c, _, _ in lessons if not re.fullmatch(r'\d+[A-Z][A-Z0-9]', c)), (toc, lessons)
# alternative decks (Measurement's 10D2, 10IJ) aren't in the book: no workbook link for them
per_unit = [(u, c, t, [l for l in ls if l[0] in toc]) for u, c, t, ls in per_unit]

strips = ['\n'.join('  <a class="ws-link" href="%s"><span class="wl-num">%s</span><span class="wl-title">%s</span><span class="wl-marks">p.&nbsp;%s</span></a>'
                  % (h, c, t, toc[c]) for c, h, t in ls) for *_, ls in per_unit]
B = html.escape(BOOK)
ONE = len(UNITS) == 1
NUM = 'Numeracy' in subprocess.run(['pdftotext', '-f', '3', '-l', '8', '../' + PDF, '-'], capture_output=True, text=True).stdout
PS = 'Problem solving' in subprocess.run(['pdftotext', '../' + PDF, '-'], capture_output=True, text=True).stdout
PARTS = ['five', 'six', 'seven'][NUM + PS] + ' parts'
NUMPART = 'numeracy practice, ' if NUM else ''
PSPART = 'problem-solving questions, ' if PS else ''
CHAPS = 'Chapter ' + CHAP if ONE else ' and '.join('Chapter %s (%s)' % (c, html.escape(t)) for _, c, t in UNITS)
REVS = 'A unit review + a CAT review' if ONE else '%d unit reviews + a CAT review' % len(UNITS)
SECTIONS = '\n'.join(f'''<h2 class="section-head">{html.escape(t)} &middot; Chapter {c}</h2>
<p class="section-sub">Each lesson&rsquo;s slides, and the page it starts on in the workbook. The {'unit' if ONE else html.escape(t)} review is on page {toc[t + ' review']}{', and the CAT review on page ' + toc['CAT review'] if ONE or k == len(UNITS) - 1 else ''}.</p>

<div class="ws-strip">
{strips[k]}
</div>
''' for k, (u, c, t) in enumerate(UNITS))
if not ONE:
    SECTIONS = SECTIONS.replace('the CAT review on page', 'the CAT review, covering both units, on page')
page = head + f'''<body class="course-page theme-maths workbook wb-maths">

<a class="backlink" href="./">&#8592; {html.escape(TITLE)}</a>

<header>
  <div class="unit-tag">Student workbook</div>
  <h1>{B}</h1>
  <p class="sub">The workbook for {CHAPS}, written from the lesson slides &mdash; the same questions, numbers and worked examples the class sees on the board.</p>
  <div class="meta-row">
    <span>{len(lessons)} lessons</span>
    <span>&middot;</span>
    <span>{PAGES} pages, A4</span>
    <span>&middot;</span>
    <span>{REVS}</span>
  </div>
</header>

<h2 class="section-head">The workbook</h2>
<p class="section-sub">Every lesson has {PARTS}: {NUMPART}warm-up, lesson intentions, the key idea, I&nbsp;Do worked examples each followed by We&nbsp;Do questions with working space, {PSPART}and the You&nbsp;Do textbook questions. Print double-sided for students to write into.</p>

<div class="pdf-frame">
  <object data="{PDFREL}" type="application/pdf">
    <div class="pdf-fallback">
      <strong>This browser won&rsquo;t display the PDF inline.</strong>
      <p>Most phones and tablets can&rsquo;t embed a PDF &mdash; open or download it instead.</p>
      <a class="pdf-btn" href="{PDFREL}">Open the workbook &rarr;</a>
    </div>
  </object>
</div>

<div class="pdf-actions">
  <a class="pdf-btn" href="{PDFREL}" target="_blank" rel="noopener">Open in a new tab &#8599;</a>
  <a class="pdf-btn" href="{PDFREL}" download>Download PDF</a>
</div>

{SECTIONS}
<footer>Year 7 &middot; Mathematics &middot; Northcote High School</footer>

</body>
</html>
'''
open('workbook.html', 'w', encoding='utf-8', newline='\n').write(page)

# each unit page's workbook card, once
for u, c, t in UNITS:
    p = 'index.html' if u == UNIT else '../%s/index.html' % u
    href = 'workbook.html' if u == UNIT else '../%s/workbook.html' % UNIT
    idx = open(p, encoding='utf-8').read()
    if 'href="%s"' % href in idx:
        continue
    o = '<h2 class="section-head">Lessons</h2>'
    assert idx.count(o) == 1, p
    what = 'lessons, a unit review and a CAT review' if ONE else 'both units in one book, with a review for each and a CAT review'
    idx = idx.replace(o, f'''<h2 class="section-head">Workbook</h2>
<p class="section-sub">Every lesson in this unit is in the student workbook, with working space for each question.</p>

<div class="deck-grid">
  <a class="deck-card feature" href="{href}">
    <div class="fi">&#128210;</div>
    <div class="fbody">
      <div class="dc-title">Student workbook (PDF)</div>
      <div class="dc-desc">{B} &mdash; {what}</div>
    </div>
    <div class="dc-kind">PDF</div>
  </a>
</div>

''' + o)
    open(p, 'w', encoding='utf-8', newline='\n').write(idx)
print(toc)
