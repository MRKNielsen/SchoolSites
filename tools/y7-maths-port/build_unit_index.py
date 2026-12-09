#!/usr/bin/env python3
"""Write year7-mathematics/<unit>/index.html: one card per lesson deck (and an
Above level section if the unit has AL decks), from each deck's title slide.

  cd year7-mathematics
  python3 ../tools/y7-maths-port/build_unit_index.py algebra "Algebra" 4 "Lesson blurb ..."

Keeps a Workbook section already on the page (build_unit_workbook_page.py
adds it).
"""
import re, sys, glob, os

UNIT, TITLE, CHAP, BLURB = sys.argv[1:5]
def key(f):
    return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', os.path.basename(f))]

def card(f):
    s = open(f, encoding='utf-8').read()
    ts = s[s.index('title-slide'):]; ts = ts[:ts.index('</section>')]
    h1 = re.search(r'<h1>(.*?)</h1>', ts, re.S).group(1).strip()
    sub = re.search(r'<p class="subtitle">(.*?)</p>', ts, re.S)
    sub = sub.group(1).strip() if sub else ''
    sub = re.sub(r'\\\(\\dfrac\{(.*?)\}\{(.*?)\}\\\)', r'\1/\2', sub)     # the unit page has no MathJax
    code = os.path.basename(f).split('_')[0]
    return '''  <a class="deck-card" href="%s">
    <div class="dc-num">%s</div>
    <div class="dc-title">%s</div>
    <div class="dc-desc">%s</div>
  </a>
''' % (os.path.basename(f), code, h1, sub)

decks = sorted(glob.glob(UNIT + '/*_Slides.html'), key=key)
les = [f for f in decks if not os.path.basename(f).startswith('AL')]
al = [f for f in decks if os.path.basename(f).startswith('AL')]
first, last = os.path.basename(les[0]).split('_')[0], os.path.basename(les[-1]).split('_')[0]

src = open('number-patterns/index.html', encoding='utf-8').read()
head = re.sub(r'<title>.*?</title>', '<title>%s · Year 7 Mathematics</title>' % TITLE, src[:src.index('<header>')])
old = open(UNIT + '/index.html', encoding='utf-8').read() if os.path.exists(UNIT + '/index.html') else ''
wb = ''
if '<h2 class="section-head">Workbook</h2>' in old:
    i = old.index('<h2 class="section-head">Workbook</h2>'); wb = old[i:old.index('<h2 class="section-head">Lessons</h2>')]

page = head + '''<header>
  <div class="unit-tag">Year 7 &middot; Victorian Curriculum 2.0 &middot; Chapter %s</div>
  <h1>%s</h1>
  <p class="sub">Lesson slides for Chapter %s. Each card opens a deck &mdash; arrow keys or space to advance.</p>
  <div class="meta-row">
    <span>%d lessons &middot; %s&ndash;%s</span>
%s    <span>&middot;</span>
    <span>Cambridge Essential Mathematics 7</span>
  </div>
</header>

%s<h2 class="section-head">Lessons</h2>
<p class="section-sub">%s</p>

<div class="deck-grid">

%s
</div>
''' % (CHAP, TITLE, CHAP, len(les), first, last,
       ('    <span>&middot;</span>\n    <span>%d above-level lessons</span>\n' % len(al)) if al else '',
       wb, BLURB, '\n'.join(card(f) for f in les))
if al:
    page += '''
<h2 class="section-head">Above level</h2>
<p class="section-sub">Extension lessons for students working beyond Year 7.</p>

<div class="deck-grid">

%s
</div>
''' % '\n'.join(card(f) for f in al)
page += '''
<footer>Year 7 &middot; Chapter %s &middot; %s &middot; Northcote High School</footer>

</body>
</html>
''' % (CHAP, TITLE)
open(UNIT + '/index.html', 'w', encoding='utf-8', newline='\n').write(page)
print(UNIT, len(les), 'lessons', len(al), 'above level')
