#!/usr/bin/env python3
"""Write <unit>/workbook.html for a one-unit Year 7 maths workbook (Statistics
and Data, Fractions and Percentages, ...): the PDF in a frame, then each
lesson's slides with the page it starts on (read from the built PDF's
contents page), and add the workbook card to the unit's index.html once.

Run from year7-mathematics/ after a rebuild:
  python3 ../tools/y7-maths-port/workbook/build_unit_workbook_page.py statistics \\
      booklet/Statistics_and_Data_Workbook_Yr7.pdf "Statistics and Data" 8

(The first book, Whole Numbers & Number Patterns, has its own page script:
build_workbook_page.py.)
"""
import re, sys, glob, os, subprocess, html

UNIT, PDF, BOOK, CHAP = sys.argv[1:5]
os.chdir(UNIT)
PDFREL = '../' + PDF
idx = open('index.html', encoding='utf-8').read()
head = idx[:idx.index('<body')]
head = re.sub(r'<title>.*?</title>', '<title>%s workbook · Year 7 Mathematics</title>' % html.escape(BOOK), head)

lessons = []
for f in sorted(glob.glob('*_Slides.html'), key=lambda f: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', f)]):
    if f.startswith('AL'):
        continue
    t = re.search(r'<h1>(.*?)</h1>', open(f, encoding='utf-8').read()).group(1)
    lessons.append((f.split('_')[0], f, t))

info = subprocess.run(['pdfinfo', '../' + PDF], capture_output=True, text=True).stdout
PAGES = re.search(r'Pages:\s+(\d+)', info).group(1)
txt = subprocess.run(['pdftotext', '-f', '2', '-l', '2', '-layout', '../' + PDF, '-'], capture_output=True, text=True).stdout
toc = {}
for m in re.finditer(r'Lesson \d+\s*\S\s*(\w+)\b.*?(\d+)\s*$', txt, re.M):
    toc[m.group(1)] = m.group(2)
for name in (BOOK + ' review', 'CAT review'):
    toc[name] = re.search(re.escape(name) + r'[\s.]*(\d+)', txt).group(1)
assert all(c in toc for c, _, _ in lessons), (toc, lessons)

strip = '\n'.join('  <a class="ws-link" href="%s"><span class="wl-num">%s</span><span class="wl-title">%s</span><span class="wl-marks">p.&nbsp;%s</span></a>'
                  % (h, c, t, toc[c]) for c, h, t in lessons)
B = html.escape(BOOK)
page = head + f'''<body class="course-page theme-maths workbook wb-maths">

<a class="backlink" href="./">&#8592; {B}</a>

<header>
  <div class="unit-tag">Student workbook</div>
  <h1>{B}</h1>
  <p class="sub">The workbook for Chapter {CHAP}, written from the lesson slides &mdash; the same questions, numbers and worked examples the class sees on the board.</p>
  <div class="meta-row">
    <span>{len(lessons)} lessons</span>
    <span>&middot;</span>
    <span>{PAGES} pages, A4</span>
    <span>&middot;</span>
    <span>A unit review + a CAT review</span>
  </div>
</header>

<h2 class="section-head">The workbook</h2>
<p class="section-sub">Every lesson has seven parts: numeracy practice, warm-up, lesson intentions, the key idea, I&nbsp;Do worked examples each followed by We&nbsp;Do questions with working space, problem-solving questions, and the You&nbsp;Do textbook questions. Print double-sided for students to write into.</p>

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

<h2 class="section-head">{B} &middot; Chapter {CHAP}</h2>
<p class="section-sub">Each lesson&rsquo;s slides, and the page it starts on in the workbook. The unit review is on page {toc[BOOK + ' review']}, and the CAT review on page {toc['CAT review']}.</p>

<div class="ws-strip">
{strip}
</div>

<footer>Year 7 &middot; Mathematics &middot; Northcote High School</footer>

</body>
</html>
'''
open('workbook.html', 'w', encoding='utf-8', newline='\n').write(page)

# the unit page's workbook card, once
if 'href="workbook.html"' not in idx:
    o = '<h2 class="section-head">Lessons</h2>'
    assert idx.count(o) == 1
    idx = idx.replace(o, f'''<h2 class="section-head">Workbook</h2>
<p class="section-sub">Every lesson in this unit is in the student workbook, with working space for each question.</p>

<div class="deck-grid">
  <a class="deck-card feature" href="workbook.html">
    <div class="fi">&#128210;</div>
    <div class="fbody">
      <div class="dc-title">Student workbook (PDF)</div>
      <div class="dc-desc">{B} &mdash; lessons, a unit review and a CAT review</div>
    </div>
    <div class="dc-kind">PDF</div>
  </a>
</div>

''' + o)
    open('index.html', 'w', encoding='utf-8', newline='\n').write(idx)
print(toc)
