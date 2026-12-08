#!/usr/bin/env python3
"""Build the Year 7 Mathematics student workbook (LaTeX) from the lesson decks.

Every word, number and answer comes from the decks on the site, so the book
says exactly what the slides say. Per lesson:
  1 Numeracy practice  (slide 2)      2 Warm-up            (slide 4)
  3 Lesson intentions  (slide 3)      4 Key idea           (slide 12, summary)
  5 I Do / We Do       (slides 5-8)   6 Problem solving    (slide 10, You Do)
  7 You Do (textbook practice, slide 11, with the exercise's start page)
then a two-page review after each unit (new exit-ticket and hinge questions
in review_questions.py, not the slides' own) and a CAT review of both units: new problem-solving
questions, three per lesson, in cat_review.py (answers checked at build time).

Figures are the decks' own, exported by export_figs.py as figs/<code>-f<k>.png
in the same order this script meets them (a .graph-card, or an svg.algo set
straight into a We Do answer, on slides 5-8).

Answers sit in the student copy as \\ans{...}, which prints nothing; the teacher
wrapper defines \\teacheranswers first, and every answer prints in red inside
the space a student writes in.

  python3 build_workbook.py OUT.tex FIGDIR UNIT_SPEC [UNIT_SPEC ...]
  UNIT_SPEC = "Unit name|Chapter n|deck.html,deck.html,..."
"""
import re, sys, os, html
from bs4 import BeautifulSoup, NavigableString, Tag

OUT, FIGDIR, SPECS = sys.argv[1], sys.argv[2], sys.argv[3:]

# ---------------------------------------------------------------- HTML -> LaTeX
SPECIAL = {'&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}',
           '~': r'\textasciitilde{}', '^': r'\textasciicircum{}', '\\': r'\textbackslash{}'}
EMOJI = re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F]')

def esc(t):
    """escape text, keeping MathJax \\( ... \\) segments as LaTeX maths"""
    out = []
    for i, part in enumerate(re.split(r'(\\\(.*?\\\))', t)):
        if i % 2:
            out.append(part)
        else:
            part = EMOJI.sub('', part)
            out.append(''.join(SPECIAL.get(c, c) for c in part))
    return ''.join(out)

def tex(node, skip=()):
    if isinstance(node, NavigableString):
        return esc(str(node))
    if not isinstance(node, Tag):
        return ''
    cls = node.get('class', [])
    if node.name in ('button', 'script', 'details') or 'stepno' in cls or any(c in cls for c in skip):
        return ''
    inner = ''.join(tex(c, skip) for c in node.children)
    n = node.name
    if n in ('b', 'strong'): return r'\textbf{%s}' % inner
    if n in ('i', 'em'): return r'\emph{%s}' % inner
    if n == 'sup': return r'\textsuperscript{%s}' % inner
    if n == 'sub': return r'\textsubscript{%s}' % inner
    if n == 'br': return r'\newline '
    if n == 'p': return inner.strip() + '\n\n'
    if n in ('ul', 'ol'):
        env = 'itemize' if n == 'ul' else 'enumerate'
        return '\\begin{%s}\n%s\\end{%s}\n' % (env, ''.join(
            r'\item ' + tex(li, skip).strip() + '\n' for li in node.find_all('li', recursive=False)), env)
    return inner

def clean(s):
    s = re.sub(r'[ \t\r\n]+', ' ', s)
    s = re.sub(r'(\\newline\s*)+$', '', s.strip())
    return s.replace(' \n', '\n')

def T(node, skip=()):
    return clean(tex(node, skip)) if node is not None else ''

def lbl(box):
    l = box.find('span', class_='lbl')
    return T(l) if l else ''

def body(box):
    return T(box, skip=('lbl',))

def split_numbered(a, n):
    """'<b>1.</b> x <b>2.</b> y' -> [x, y]; falls back to one block"""
    h = str(a)
    parts = re.split(r'<b>\s*(\d+)\.\s*</b>', h)
    if len(parts) == 2 * n + 1:
        return [T(BeautifulSoup(parts[2 * i + 2], 'html.parser')) for i in range(n)]
    return None

# ---------------------------------------------------------------- figures
class Figs:
    def __init__(self, code):
        self.code, self.k = code, 0
    def next(self, width=None):
        self.k += 1
        f = '%s/%s-f%d.png' % (FIGDIR, self.code, self.k)
        assert os.path.exists(f), 'missing figure ' + f
        from PIL import Image
        cm = min(Image.open(f).width / 3 / 96 * 2.54 * 0.85, 15.5)
        return r'\fig{%s}{%.2fcm}' % (f, cm)

def fig_width(el, path=None):
    """print at the figure's on-screen size: PNGs are captured at 3x, 96 css px = 2.54 cm"""
    return None

# ---------------------------------------------------------------- one lesson
def answer_tex(a, figs):
    """a We Do / quick-fire answer: its figure (if any) then its words"""
    if a is None: return ''
    out = []
    for f in a.select('svg.algo, .graph-card'):
        if f.name == 'svg' and f.find_parent(class_='graph-card'):
            continue
        out.append(figs.next(fig_width(f)).replace(r'\fig{', r'\fig[4.4cm]{', 1))
    # the figure's own text is in the image: drop it from the words
    for s in a.select('svg'): s.decompose()
    words = T(a, skip=('graph-card',))
    return (' '.join(out) + (r'\par ' if out and words else '') + words).strip()

def has_figure(a):
    return a is not None and bool(a.select('svg, .graph-card'))

def steps_tex(ul):
    items = []
    for li in ul.find_all('li', recursive=False):
        no = li.find('span', class_='stepno')
        n = no.get_text(strip=True) if no else ''
        items.append(r'\step{%s}{%s}' % (esc(n), T(li)))
    return '\\begin{steplist}\n' + '\n'.join(items) + '\n\\end{steplist}\n'

def lesson(path, num, of, unit, figs_log):
    soup = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser')
    S = soup.select('main > section')
    assert len(S) == 13, path
    code = re.match(r'(\w+?)_', os.path.basename(path)).group(1)
    figs = Figs(code)
    title = T(S[0].h1); sub = T(S[0].select_one('.subtitle'))
    L = []
    w = L.append
    w('\n%% ======================== %s ========================' % code)
    w(r'\lessonopener{%d}{%d}{%s}{%s}{%s}{%s}' % (num, of, code, title, sub, unit))

    # 1 numeracy (slide 2)
    w(r'\wbpart{1}{Numeracy practice}{%s}' % T(S[1].select_one('.cue')))
    cols = S[1].select_one('.cols').find_all('div', recursive=False)
    for c in cols:
        w(r'\numhead{%s}' % T(c.h3))
        w(r'\begin{quickrow}[4]')
        for q in c.select('.qcard'):
            w(r'\quick{%s}{%s}' % (T(q.select_one('.q')), T(q.select_one('.a'))))
        w(r'\end{quickrow}')

    # 2 warm-up (slide 4)
    w(r'\wbpart{2}{Warm-up}{%s}' % T(S[3].select_one('.cue')))
    w(r'\begin{quickrow}[%d]' % (5 if len(S[3].select('.qcard')) == 5 else 4))
    for q in S[3].select('.qcard'):
        w(r'\quick{%s}{%s}' % (T(q.select_one('.q')), T(q.select_one('.a'))))
    w(r'\end{quickrow}')

    # 3 lesson intentions (slide 3)
    w(r'\wbpart{3}{Lesson intentions}{}')
    b = S[2].select('.box')
    w(r'\intentions{%s}{%s}{%s}{%s}' % (lbl(b[0]), body(b[0]), lbl(b[1]), body(b[1])))

    # 4 key idea (slide 12: the whole idea on one page)
    w(r'\wbpart{4}{Key idea}{%s}' % T(S[11].h2))
    sb = S[11].select('.cols .box')
    w(r'\keyidea{%s}{%s}{%s}{%s}' % (lbl(sb[0]), body(sb[0]), lbl(sb[1]), body(sb[1])))
    for tb in S[11].find_all('div', class_='box', recursive=False):
        w(r'\trap{%s}{%s}' % (lbl(tb), body(tb)))

    # 5 I Do / We Do (slides 5-8)
    w(r'\wbpart{5}{I Do, then We Do}{}')
    for si in range(4, 8):
        s = S[si]
        eb = T(s.select_one('.eyebrow')); h = T(s.h2)
        w(r'\pairhead{%s}{%s}' % (eb, h))
        ido, wedo = s.select_one('.cols.split').find_all('div', recursive=False)
        w(r'\begin{ido}')
        for el in ido.find_all(recursive=False):
            c = el.get('class', [])
            if el.name in ('span', 'button'): continue
            if 'box' in c and 'question' in c:
                w(r'\example{%s}{%s}' % (lbl(el), body(el)))
            elif 'box' in c:
                w(r'\method{%s}{%s}' % (lbl(el), body(el)))
            elif 'graph-card' in c:
                w(figs.next(fig_width(el)))
            elif 'algo-split' in c:
                f = figs.next(fig_width(el.select_one('.graph-card')))
                w(r'\algosplit{%s}{%s}' % (f, steps_tex(el.select_one('.steps'))))
            elif 'steps' in c:
                w(steps_tex(el))
            else:
                raise ValueError('I Do block %s in %s' % (c, code))
        w(r'\end{ido}')
        w(r'\begin{wedo}')
        for q in wedo.select('.qcard'):
            a = q.select_one('.a')
            big = has_figure(a)
            w(r'\wedoq{%s}{%s}{%s}' % (T(q.select_one('.q')), answer_tex(a, figs), '5.6cm' if big else '3.1cm'))
        w(r'\end{wedo}')
        for tb in s.find_all('div', class_='box', recursive=False):
            w(r'\tip{%s}{%s}' % (lbl(tb), body(tb)))
    assert figs.k == figs_log.get(code, figs.k), (code, figs.k)

    # 6 problem solving (slide 10: the You Do questions, worked solutions as answers)
    yd = S[9]
    ydq = [T(li) for li in yd.select('.box.try ol > li')]
    yda = split_numbered(yd.select_one('.box.answer .a'), len(ydq))
    ydall = T(yd.select_one('.box.answer .a'))
    w(r'\Needspace{15\baselineskip}')   # heading + first question and its space
    w(r'\wbpart{6}{Problem solving}{%s}' % T(yd.h2.find_next_sibling('p')) if yd.h2.find_next_sibling('p') else r'\wbpart{6}{Problem solving}{Show your working.}')
    for i, q in enumerate(ydq, 1):
        a = yda[i - 1] if yda else (ydall if i == 1 else '')
        w(r'\psq{%d}{%s}{%s}' % (i, q, a))

    # 7 textbook practice (slide 11)
    w(r'\Needspace{16\baselineskip}')   # heading + the whole table
    w(r'\wbpart{7}{You Do}{%s}' % T(S[10].select_one('.lede')))
    tb = S[10].select_one('.box')
    rows = []
    for tr in tb.select('tr'):
        cells = [T(c) for c in tr.find_all(['th', 'td'])]
        rows.append(' & '.join(cells))
    w(r'\textbooktable{%s}{%s}{%s}' % (lbl(tb), ' \\\\ '.join(rows[1:]), T(tb.select_one('.mini'))))

    # for the reviews
    ex = S[12]
    exq = [T(li) for li in ex.select('.exit-wrap > ol > li')]
    exa = split_numbered(ex.select_one('.a'), len(exq)) or [''] * len(exq)
    hq = S[8].select_one('.qcard')
    hinge = dict(q=T(hq.select_one('.q')),
                 opts=[(T(o.b), T(o, skip=()).replace(T(o.b), '', 1).strip(), 'ok' in o.get('class', []))
                       for o in hq.select('.hopt')],
                 a=T(hq.select_one('.a')))
    return '\n'.join(L), dict(code=code, title=title, exit=list(zip(exq, exa)), hinge=hinge,
                              youdo=ydq, youdo_a=yda, youdo_all=ydall), figs.k

# ---------------------------------------------------------------- reviews
def unit_review(unit, chap, lessons):
    """new exit-ticket and hinge questions (review_questions.py), not the slides' own"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from review_questions import EXIT, HINGE      # importing it runs the answer checks
    L = [r'\reviewopener{%s review}{%s}{New exit-ticket and hinge questions on every lesson in the unit.}' % (unit, chap)]
    L.append(r'\reviewpart{A}{Exit-ticket questions}')
    L.append(r'\begin{exitgrid}')
    for d in lessons:
        L.append(r'\exithead{%s}{%s}' % (d['code'], d['title']))
        for i, (q, a) in enumerate(EXIT[d['code']], 1):
            L.append(r'\exitq{%d}{%s}{%s}' % (i, q, a))
    L.append(r'\end{exitgrid}')
    L.append(r'\reviewpart{B}{Hinge questions \textmd{— circle one letter}}')
    L.append(r'\begin{hingegrid}')
    for d in lessons:
        q, opts, a = HINGE[d['code']]
        ok = 'ABCD'[[o[1] for o in opts].index(1)]
        o = ''.join(r'\hopt{\textbf{%s}}{%s}{%d}' % (l, t, c) for l, (t, c) in zip('ABCD', opts))
        L.append(r'\hinge{%s}{%s}{%s}{\textbf{Answer: %s.} %s}' % (d['code'], q, o, ok, a))
    L.append(r'\end{hingegrid}')
    return '\n'.join(L)

def cat_review(units):
    """new problem-solving questions (cat_review.py), not the lessons' own You Do ones"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from cat_review import QUESTIONS          # importing it runs the answer checks
    L = [r'\reviewopener{CAT review}{Whole Numbers \& Number Patterns}{New problem-solving questions on every lesson in both units. Show your working.}']
    for unit, chap, lessons in units:
        L.append(r'\reviewpart{}{%s}' % unit)
        for d in lessons:
            L.append(r'\catlesson{%s}{%s}' % (d['code'], d['title']))
            for i, (q, a) in enumerate(QUESTIONS[d['code']], 1):
                L.append(r'\catq{%d}{%s}{%s}' % (i, q, a))
    return '\n'.join(L)

# ---------------------------------------------------------------- main
units = []
body_parts = []
num = 0
for spec in SPECS:
    unit, chap, decks = spec.split('|')
    decks = decks.split(',')
    body_parts.append(r'\unitdivider{%s}{%s}{%d}' % (unit, chap, len(decks)))
    lessons = []
    for i, d in enumerate(decks, 1):
        t, data, k = lesson(d, i, len(decks), unit, {})
        body_parts.append(t)
        lessons.append(data)
    body_parts.append(unit_review(unit, chap, lessons))
    units.append((unit, chap, lessons))
body_parts.append(cat_review(units))

pre = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'workbook_preamble.tex'), encoding='utf-8').read()
open(OUT, 'w', encoding='utf-8', newline='\n').write(
    pre + '\n\\begin{document}\n\\coverpage\n\\tableofcontents\n' + '\n'.join(body_parts) + '\n\\end{document}\n')
print('wrote', OUT)
