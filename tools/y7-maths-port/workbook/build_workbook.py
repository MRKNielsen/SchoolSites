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

  python3 build_workbook.py OUT.tex FIGDIR [--book "Title"] [--questions NAME] [--wedo-space 0.5] [--ps-space 0.5] UNIT_SPEC [UNIT_SPEC ...]
  UNIT_SPEC = "Unit name|Chapter n|deck.html,deck.html,..."
  --book       the book's title (cover, running head); default "Whole Numbers & Number Patterns"
  --questions  NAME: review and CAT questions from questions_NAME.py (EXIT, HINGE,
               QUESTIONS); default review_questions.py + cat_review.py (the first book)

Slides are found by place, not number, so decks may carry extra slides: title,
numeracy, intentions, warm-up, then every teaching slide up to the hinge (an
I Do | We Do pair, or a single "Compare" / "Build" slide), then hinge, problem
solving, textbook, summary, exit ticket as the last five.
"""
import re, json, sys, os, html
from bs4 import BeautifulSoup, NavigableString, Tag

args = sys.argv[1:]
def opt(name, default):
    if name in args:
        i = args.index(name); v = args[i + 1]; del args[i:i + 2]; return v
    return default
BOOK = opt('--book', 'Whole Numbers & Number Patterns')
QNAME = opt('--questions', None)
PRACMODS = opt('--practice', None)        # above-level books: al_<unit>.py modules (comma list); no textbook, no reviews
COVERSUB = opt('--cover-sub', None)
COVERBLURB = opt('--cover-blurb', None)
WEDO = float(opt('--wedo-space', '1'))   # scale the We Do working space (Whole Numbers & Number Patterns: 0.5)
PSSP = float(opt('--ps-space', '1'))     # and the problem-solving space (3.6 cm; Whole Numbers & Number Patterns: 0.5)
BW = '--bw' in args                      # black and white, condensed (workbook_preamble_bw.tex): dotted section boxes, We Do three across
if BW: args.remove('--bw')
OUT, FIGDIR, SPECS = args[0], args[1], args[2:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
PRACTICE = {}
if PRACMODS:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'above_level'))
    for _m in PRACMODS.split(','):
        _mod = __import__(_m)                        # importing it runs the answer checks
        for _L in _mod.LESSONS:
            PRACTICE[(_mod.UNIT['slug'], _L['code'])] = _L['practice']
        for _c, _P in getattr(_mod, 'EXTRA_PRACTICE', {}).items():   # the older AL1-AL2 decks
            PRACTICE[(_mod.UNIT['slug'], _c)] = _P
    EXIT = HINGE = CATQ = {}
elif QNAME:
    _q = __import__('questions_' + QNAME)            # importing it runs the answer checks
    EXIT, HINGE, CATQ = _q.EXIT, _q.HINGE, _q.QUESTIONS
else:
    from review_questions import EXIT, HINGE
    from cat_review import QUESTIONS as CATQ

# ---------------------------------------------------------------- HTML -> LaTeX
SPECIAL = {'√': r'\(\surd\)', '↔': r'\(\leftrightarrow\)', '∠': r'\(\angle\)', '∥': r'\(\parallel\)', '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}',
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
    kids = [c for c in node.children if isinstance(c, Tag)]
    if 'vwork' in cls:      # lhs / rhs pairs, aligned on =
        rows = [(tex(a, skip).strip(), tex(b, skip).strip()) for a, b in zip(kids[0::2], kids[1::2])]
        return '\\begin{tabular}[t]{@{}r@{\\,}l@{}}' + '\\\\'.join('%s & %s' % r for r in rows) + '\\end{tabular}'
    if 'solve' in cls:      # l / r rows with the operation done to both sides between them
        rows, cur = [], None
        for k in kids:
            kc = k.get('class', [])
            if 'l' in kc: cur = [tex(k, skip).strip(), '', '']; rows.append(cur)
            elif 'r' in kc and cur: cur[1] = tex(k, skip).strip()
            elif 'op' in kc and cur: cur[2] = r'{\color{Muted}\small(%s both sides)}' % tex(k, skip).strip()
        return '\\begin{tabular}[t]{@{}r@{\\,}l@{\\quad}l@{}}' + '\\\\'.join('%s & %s & %s' % tuple(r) for r in rows) + '\\end{tabular}'
    if 'ladder' in cls:     # the order-of-operations ladder: one numbered rung a line
        out = []
        for r in node.find_all(class_='rung'):
            n = r.find(class_='n')
            out.append(r'\textbf{%s.}\ %s' % (esc(n.get_text(strip=True)) if n else '', ''.join(tex(c, skip) for c in r.children if c is not n).strip()))
        return r'\par ' + r'\newline '.join(out) + r'\par '
    if 'cbox' in cls:       # one side of a right / wrong comparison
        h = node.find('h4')
        return r'\par{\bfseries\color{%s}%s}\newline %s\par ' % ('Flag' if 'bad' in cls else 'Navy', tex(h, skip).strip() if h else '', ''.join(tex(c, skip) for c in node.children if c is not h).strip())
    if 'rulebox' in cls:
        return r'\par{\centering\bfseries %s\par}' % ''.join(tex(c, skip) for c in node.children).strip()
    if 'intchip' in cls:
        return r'\fbox{%s}\ ' % ''.join(tex(c, skip) for c in node.children).strip()
    if 'fbox' in cls or ('in' in cls and node.parent is not None and 'house' in node.parent.get('class', [])):
        return r'\fbox{%s}' % ''.join(tex(c, skip) for c in node.children).strip()
    if 'fop' in cls:
        ar = r'$\leftarrow$' if 'undo' in (node.parent.get('class', []) if node.parent is not None else []) else r'$\rightarrow$'
        return r' %s %s %s ' % (ar, ''.join(tex(c, skip) for c in node.children).strip(), ar)
    if 'flow' in cls:
        return r'\par\smallskip %s\par\smallskip ' % ''.join(tex(c, skip) for c in node.children).strip()
    if 's4' in cls:
        n4 = node.find('span', class_='n')
        return r'\textbf{%s.} %s\newline ' % (esc(n4.get_text()) if n4 else '', ''.join(tex(c, skip) for c in node.children if c is not n4).strip())
    inner = ''.join(tex(c, skip) for c in node.children)
    if 'var' in cls: return r'\textit{%s}' % inner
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
    s = re.sub(r'^(\\newline\s*)+', '', s)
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
def answer_tex(a, figs, maxh='4.4cm'):
    """a We Do / quick-fire answer: its figure (if any) then its words"""
    if a is None: return ''
    out = []
    for f in a.select('svg.algo, .graph-card'):
        if f.name == 'svg' and f.find_parent(class_='graph-card'):
            continue
        out.append(figs.next(fig_width(f)).replace(r'\fig{', r'\fig[%s]{' % maxh, 1))
    # the figure's own text is in the image: drop it from the words
    for s in a.select('svg'): s.decompose()
    words = T(a, skip=('graph-card',))
    return (' '.join(out) + (r'\par ' if out and words else '') + words).strip()

def has_figure(a):
    return a is not None and bool(a.select('svg, .graph-card'))

def steps_tex(ul):
    items = []
    for i, li in enumerate(ul.find_all('li', recursive=False)):
        no = li.find('span', class_='stepno')
        n = no.get_text(strip=True) if no else str(i + 1)
        items.append(r'\step{%s}{%s}' % (esc(n), T(li)))
    return '\\begin{steplist}\n' + '\n'.join(items) + '\n\\end{steplist}\n'

def figcap(card):
    """a figure's caption: the export captures the drawing only"""
    c = card.find('p', class_='figcap')
    return (r'{\centering\footnotesize\color{Muted}%s\par}' % T(c)) if c else ''

def table_tex(t):
    """a small table set straight into a slide (Decimals' place-value tables)"""
    rows = [[T(c) for c in tr.find_all(['th', 'td'])] for tr in t.select('tr')]
    n = max(len(r) for r in rows)
    head = t.select_one('tr').find('th') is not None
    if max(len(t_.get_text(strip=True)) for t_ in t.find_all(['th', 'td'])) > 24:   # a table of words (Probability 8G): wrap, normal size
        out = [r'\par\smallskip{\small\renewcommand{\arraystretch}{1.25}\begin{tabularx}{\linewidth}{>{\raggedright\arraybackslash}p{2.6cm} *{%d}{>{\raggedright\arraybackslash}X}}' % (n - 1)]
        for i, r in enumerate(rows):
            r = r + [''] * (n - len(r))
            out.append(' & '.join((r'\textbf{\color{Navy}%s}' % c) if head and i == 0 else c for c in r) + r' \\' + (r' \hline' if head and i == 0 else ''))
        out.append(r'\end{tabularx}}\par\smallskip')
        return '\n'.join(out)
    out = [r'\begin{center}\renewcommand{\arraystretch}{1.3}\begin{tabular}{%s}' % ('c' * n)]
    for i, r in enumerate(rows):
        r = r + [''] * (n - len(r))
        out.append(' & '.join((r'\textbf{\color{Navy}%s}' % c) if head and i == 0 else (r'{\Large %s}' % c) for c in r) + r' \\' + (r' \hline' if head and i == 0 else ''))
    out.append(r'\end{tabular}\end{center}')
    return '\n'.join(out)

# components that print as pictures of the slide (exported by export_figs.py in
# the same order): the site's figures, and the Algebra / Equations components
FIGSEL = ('.graph-card, .balance-card, .area-card, .rectfig, .fmachine, .tiles, '
          'table.vtable, .exprbig, .moves, .lr, .subjbox, '
          '.steps4, .attempt, .work, .sq, .anlegend, .termgrid, .typegrid, .quadgrid')

FIGCLS = {x.strip().split('.')[-1] for x in FIGSEL.split(',')}
def is_fig(el):
    c = set(el.get('class', []))
    return bool(c & FIGCLS) and (el.name != 'table' or 'vtable' in c or 'graph-card' in c)

def role(s):
    h2 = s.find('h2'); h = h2.get_text(' ') if h2 else ''
    if 'exit-slide' in s.get('class', []): return 'exit'
    if 'Quick-fire' in h: return 'num'
    if 'Learning intention' in h: return 'li'
    if 'title-slide' not in s.get('class', []) and any(l.get_text(' ').strip().startswith('Learning intention') for l in s.select('.box > .lbl')):
        return 'li'   # Year 9 algebra decks (Algebra AL6-AL11): the intentions sit under a lesson heading
    if 'Hinge question' in h: return 'hinge'
    if 'Required textbook' in h or 'Booklet practice' in h: return 'tb'
    if s.select_one('.box.try'): return 'yd'
    if 'Exercise' in h and s.select_one('.phase-tag.youdo'): return 'ex'   # set work + its start page (Directed Numbers)
    if 'youdo-ans' in s.get('class', []): return 'ans'
    return ''

TEXTBLOCK = ('vwork', 'solve', 'flow', 'ladder', 'cmpgrid', 'rulebox', 'intchips')

def walk_ido(el, figs, w, qs, code):
    """an I Do column (or a single teaching slide), in document order"""
    for ch in el.find_all(recursive=False):
        c = ch.get('class', [])
        if ch.name in ('span', 'button', 'details', 'h2') or 'eyebrow' in c: continue
        if 'qcard' in c: qs.append(ch); continue
        if is_fig(ch):
            cap = ch.find('span', class_='lbl', recursive=False)
            if cap: w(r'{\centering\small\headfont\bfseries\color{Muted}%s\par}' % T(cap))
            w(figs.next(fig_width(ch)) + figcap(ch)); continue
        if 'wexq' in c or 'given' in c:
            w(r'\par\smallskip{\large\bfseries %s\par}\smallskip' % T(ch)); continue
        if any(k in c for k in TEXTBLOCK):   # working, ladders, comparisons: typeset, not walked
            w(T(ch) + r'\par'); continue
        if 'box' in c and 'question' in c: w(r'\example{%s}{%s}' % (lbl(ch), body(ch)))
        elif 'box' in c: w(r'\method{%s}{%s}' % (lbl(ch), body(ch)))
        elif 'algo-split' in c:
            f = figs.next(fig_width(ch.select_one('.graph-card')))
            w(r'\algosplit{%s}{%s}' % (f, steps_tex(ch.select_one('.steps'))))
        elif 'steps' in c: w(steps_tex(ch))
        elif ch.name == 'table': w(table_tex(ch))
        elif ch.name == 'div' and ch.find(True): walk_ido(ch, figs, w, qs, code)
        elif T(ch): w(T(ch) + r'\par')

QNUM = re.compile(r'^\d{1,2}\.(?:\s+|\\ |~)')
def qtext(q):
    """a numeracy / warm-up question without its "1." — the boxes separate
    them, and "1. 0.5 × 4" reads like a decimal (George, 14 Dec 2026)"""
    return QNUM.sub('', T(q.select_one('.q')), count=1)

def lesson(path, num, of, unit, figs_log):
    soup = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser')
    S = soup.select('main > section')
    R = [role(s) for s in S]
    code = re.match(r'(\w+?)_', os.path.basename(path)).group(1)
    slug = os.path.basename(os.path.dirname(os.path.abspath(path)))
    PRAC = PRACTICE.get((slug, code))
    lab = code if not PRACTICE else '%s-%s' % (slug, code)   # AL3 is in both units of an above-level book
    get = lambda r: S[R.index(r)] if r in R else None
    NUM, LI, HING, YD, TB, EXITS = get('num'), get('li'), get('hinge'), get('yd'), get('tb'), get('exit')
    EX = get('ex')
    ANS = get('ans') or YD
    SUMM = S[R.index('exit') - 1]
    warm = max(R.index('li'), R.index('num') if NUM else 0) + 1
    # the hinge closes the teaching slides; decks without one (Algebra AL6-AL11) stop at the first You Do slide
    stop = R.index('hinge') if HING else min(R.index(r) for r in ('yd', 'tb', 'ex') if r in R)
    WARM, TEACH = S[warm], S[warm + 1:stop]
    assert LI and (YD or TB or EX) and EXITS, (path, R)
    figs = Figs('%s-%s' % (slug, code) if code.startswith('AL') else code)   # above-level figures are named slug-ALn (two units per book)
    title = T(S[0].h1); sub = T(S[0].select_one('.subtitle'))
    L = []
    w = L.append
    part = [0]
    def wbpart(t, lead):
        part[0] += 1
        if BW:   # each section in its own dotted box (closed by the next section, or the end of the lesson)
            return (r'\end{wbsec}' + '\n' if part[0] > 1 else '') + r'\begin{wbsec}{%d}{%s}{%s}' % (part[0], t, lead)
        return r'\wbpart{%d}{%s}{%s}' % (part[0], t, lead)
    w('\n%% ======================== %s ========================' % code)
    w(r'\lessonopener{%d}{%d}{%s}{%s}{%s}{%s}' % (num, of, code, title, sub, unit))
    # slide -> workbook page marks (\wbmark is a zref label; wb_pagemap.py reads them from the .aux)
    marks = {}
    def mark(sl):
        i = S.index(sl)
        marks[i] = '%s:%d' % (lab, i)
        w(r'\wbmark{%s}{%d}' % (lab, i))
    mark(S[0])

    # numeracy (V1 decks only)
    if NUM:
        w(wbpart('Numeracy practice', T(NUM.select_one('.cue'))))
        mark(NUM)
        cols = NUM.select_one('.cols').find_all('div', recursive=False)
        for c in cols:
            w(r'\numhead{%s}' % T(c.h3))
            w(r'\begin{quickrow}[4]')
            for q in c.select('.qcard'):
                w(r'\quick{%s}{%s}' % (qtext(q), T(q.select_one('.a'))))
            w(r'\end{quickrow}')

    # warm-up
    wq = WARM.select('.qcard')
    w(wbpart('Warm-up', T(WARM.select_one('.cue'))))
    mark(WARM)
    w(r'\begin{quickrow}[%d]' % (5 if len(wq) == 5 else 4))
    for q in wq:
        w(r'\quick{%s}{%s}' % (qtext(q), T(q.select_one('.a'))))
    w(r'\end{quickrow}')

    # lesson intentions
    w(wbpart('Lesson intentions', ''))
    mark(LI)
    b = LI.select('.box')
    w(r'\intentions{%s}{%s}{%s}{%s}' % (lbl(b[0]), body(b[0]), lbl(b[1]), body(b[1])))
    for cb in b[2:]:   # the above-level decks name their curriculum ideas under the intentions
        if lbl(cb).startswith('Victorian Curriculum'): w(r'\tip{%s}{%s}' % (lbl(cb), body(cb)))

    # key idea (the summary slide)
    w(wbpart('Key idea', T(SUMM.h2)))
    mark(SUMM)
    sb = SUMM.select('.cols .box')
    if len(sb) >= 2:
        w(r'\keyidea{%s}{%s}{%s}{%s}' % (lbl(sb[0]), body(sb[0]), lbl(sb[1]), body(sb[1])))
    else:   # a one-box summary (Algebra AL6-AL11): the method box, without the "next lesson" note
        for kb in SUMM.select('.box.key'):
            w(r'\method{%s}{%s}' % (lbl(kb), body(kb)))
    for tb in (SUMM.find_all('div', class_='box', recursive=False) if len(sb) >= 2 else []):
        w(r'\trap{%s}{%s}' % (lbl(tb), body(tb)))

    # I Do / We Do: every teaching slide
    w(wbpart('I Do, then We Do', ''))
    for s in TEACH:
        eb = T(s.select_one('.eyebrow')); h = T(s.h2, skip=('phase-tag',))
        w(r'\pairhead{%s}{%s}' % (eb, h))
        qs = []
        split = s.select_one('.cols.split')
        if split:
            ido, *wedo = split.find_all('div', recursive=False)   # 10I: a stray We Do card after the two columns
            w(r'\begin{ido}')
            mark(s)   # inside the box: a heading left at the foot of a page doesn't count
            walk_ido(ido, figs, w, qs, code)
            w(r'\end{ido}')
            qs += [q for x in wedo for q in ([x] if 'qcard' in x.get('class', []) else x.select('.qcard'))]
        else:
            tag = s.select_one('h2 .phase-tag')
            w(r'\begin{ido}[%s]' % (T(tag).upper() if tag else 'I DO'))
            mark(s)
            walk_ido(s, figs, w, qs, code)
            w(r'\end{ido}')
        if qs and BW:   # three across, the question at the top of its box
            w(r'\begin{wedorow}[%d]' % (2 if len(qs) in (2, 4) else min(3, len(qs))))
            for q in qs:
                a = q.select_one('.a')
                h = round((5.6 if has_figure(a) else 3.1) * WEDO, 2)
                w(r'\wedocell{%s}{%s}{%gcm}' % (T(q.select_one('.q')), answer_tex(a, figs, '%gcm' % round(min(4.4, h - 0.3), 2)), h))
            w(r'\end{wedorow}')
        elif qs:
            w(r'\begin{wedo}')
            for q in qs:
                a = q.select_one('.a')
                h = round((5.6 if has_figure(a) else 3.1) * WEDO, 2)   # before answer_tex, which drops the svgs
                maxh = '4.4cm' if WEDO == 1 else '%gcm' % round(min(4.4, h - 0.9), 2)
                w(r'\wedoq{%s}{%s}{%gcm}' % (T(q.select_one('.q')), answer_tex(a, figs, maxh), h))
            w(r'\end{wedo}')
        if split:
            for tb in s.find_all('div', class_='box', recursive=False):
                w(r'\tip{%s}{%s}' % (lbl(tb), body(tb)))
    assert figs.k == figs_log.get(code, figs.k), (code, figs.k)

    # problem solving (the You Do questions, worked solutions as answers); not every deck has them
    ydq, yda, ydall = [], None, ''
    if YD:
        ydq = [T(li) for li in YD.select('.box.try ol > li')]
        aa = ANS.select_one('.box.answer .a')
        yda = split_numbered(aa, len(ydq))
        ydall = T(aa)
        lead = YD.h2.find_next_sibling('p')
        w(r'\Needspace{15\baselineskip}')   # heading + first question and its space
        w(wbpart('Problem solving', T(lead) if lead is not None and 'lede' not in lead.get('class', []) else 'Show your working.'))
        for i, q in enumerate(ydq, 1):
            a = yda[i - 1] if yda else (ydall if i == 1 else '')
            w(r'\psq{%d}{%s}{%s}' % (i, q, a))
            if i == 1: mark(YD)


    # You Do: the textbook exercise (a table of levels where the deck has one)
    if TB and PRAC:
        H = lambda x: T(BeautifulSoup(x, 'html.parser'))
        w(r'\Needspace{12\baselineskip}')
        w(wbpart('You Do', 'Booklet practice: fluency, then problem solving, then reasoning. Start at your level (see the slide), then push up. Show your working.'))
        mark(TB)
        n = 0
        for key, head, h in (('fluency', 'Fluency', '2.1cm'), ('ps', 'Problem solving', '3.6cm'), ('reasoning', 'Reasoning', '3.4cm')):
            w(r'\practicehead{%s}' % head)
            for q, a in PRAC[key]:
                n += 1
                w(r'\pq{%d}{%s}{%s}{%s}' % (n, H(q), H(a), h))
    elif TB:
        w(r'\Needspace{16\baselineskip}')   # heading + the whole table
        w(wbpart('You Do', T(TB.select_one('.lede'))))
        mark(TB)
        tb = TB.select_one('.box')
        rows = []
        for tr in tb.select('tr'):
            cells = [T(c) for c in tr.find_all(['th', 'td'])]
            rows.append(' & '.join(cells))
        w(r'\textbooktable{%s}{%s}{%s}' % (lbl(tb), ' \\\\ '.join(rows[1:]), T(tb.select_one('.mini'))))
    elif YD is not None and YD.select_one('p.lede'):
        w(r'\Needspace{5\baselineskip}')
        w(wbpart('You Do', T(YD.select_one('p.lede'))))
    elif EX is not None and EX.select_one('p.lede'):
        w(r'\Needspace{5\baselineskip}')
        w(wbpart('You Do', T(EX.select_one('p.lede'))))
        mark(EX)

    if BW and part[0]:
        w(r'\end{wbsec}')
    # for the reviews
    ex = EXITS
    exq = [T(li) for li in ex.select('.exit-wrap > ol > li')]
    exa = split_numbered(ex.select_one('.a'), len(exq)) or [''] * len(exq)
    hq = HING.select_one('.qcard') if HING else None
    hinge = None if hq is None else dict(q=T(hq.select_one('.q')),
                 opts=[(T(o.b), T(o, skip=()).replace(T(o.b), '', 1).strip(), 'ok' in o.get('class', []))
                       for o in hq.select('.hopt')],
                 a=T(hq.select_one('.a')))
    tex = '\n'.join(L)
    if BW:   # a section's \Needspace belongs before its box, not at the end of the one before
        tex = re.sub(r'(\\Needspace\{[^\n]*\})\n(\\end\{wbsec\})', r'\2\n\1', tex)
    return tex, dict(code=code, title=title, exit=list(zip(exq, exa)), hinge=hinge,
                              youdo=ydq, youdo_a=yda, youdo_all=ydall,
                              deck=path, nslides=len(S), marks=marks, none=[R.index('exit')]), figs.k

# ---------------------------------------------------------------- reviews
def P(s):
    """question-module text is LaTeX, but a bare % ("40%") would start a comment"""
    return re.sub(r'(?<!\\)%', r'\\%', s)

def unit_review(unit, chap, lessons):
    """new exit-ticket and hinge questions (EXIT, HINGE), not the slides' own"""
    L = [r'\reviewopener{%s review}{%s}{New exit-ticket and hinge questions on every lesson in the unit.}' % (unit, chap)]
    L.append(r'\reviewpart{A}{Exit-ticket questions}')
    L.append(r'\begin{exitgrid}')
    for d in lessons:
        L.append(r'\exithead{%s}{%s}' % (d['code'], d['title']))
        for i, (q, a) in enumerate(EXIT[d['code']], 1):
            L.append(r'\exitq{%d}{%s}{%s}' % (i, P(q), P(a)))
    L.append(r'\end{exitgrid}')
    L.append(r'\reviewpart{B}{Hinge questions \textmd{— circle one letter}}')
    L.append(r'\begin{hingegrid}')
    for d in lessons:
        q, opts, a = HINGE[d['code']]
        ok = 'ABCD'[[o[1] for o in opts].index(1)]
        # a stacked fraction is taller than a line: give its row room (a tall strut)
        tall = lambda t: (r'\rule[-2.4ex]{0pt}{6ex}' if r'\dfrac' in t else '') + t
        o = ''.join(r'\hopt{\textbf{%s}}{%s}{%d}' % (l, tall(P(t)), c) for l, (t, c) in zip('ABCD', opts))
        L.append(r'\hinge{%s}{%s}{%s}{\textbf{Answer: %s.} %s}' % (d['code'], P(q), o, ok, P(a)))
    L.append(r'\end{hingegrid}')
    return '\n'.join(L)

def cat_review(units):
    """new problem-solving questions (CATQ), not the lessons' own You Do ones"""
    L = [r'\reviewopener{CAT review}{%s}{New problem-solving questions on every lesson%s. Show your working.}' % (esc(BOOK), ' in both units' if len(units) > 1 else '')]
    for unit, chap, lessons in units:
        L.append(r'\reviewpart{}{%s}' % unit)
        for d in lessons:
            L.append(r'\catlesson{%s}{%s}' % (d['code'], d['title']))
            for i, (q, a) in enumerate(CATQ[d['code']], 1):
                L.append(r'\catq{%d}{%s}{%s}' % (i, P(q), P(a)))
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
    if not PRACTICE:
        body_parts.append(unit_review(unit, chap, lessons))
    units.append((unit, chap, lessons))
if not PRACTICE:
    body_parts.append(cat_review(units))

pre = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'workbook_preamble.tex'), encoding='utf-8').read()
if PRACTICE:   # the above-level book: cover wording, and the practice-question macros
    pre = pre.replace('Student workbook', COVERSUB or 'Above-level workbook')
    pre = pre.replace('#3 lessons, then a unit review', '#3 above-level lessons, each with fluency, problem-solving and reasoning questions')
    pre = re.sub(r'Every lesson follows its slides:.*?textbook questions\.', lambda m: COVERBLURB or m.group(0), pre, flags=re.S)
    pre = pre.replace('\\begin{document}', '') + r'''
\newcommand{\practicehead}[1]{\Needspace{8\baselineskip}\vspace{4pt}{\headfont\small\bfseries\color{Navy}\MakeUppercase{#1}}\par\vspace{2pt}}
\newcommand{\pq}[4]{%
  \Needspace{\dimexpr #4+3\baselineskip\relax}{\bfseries #1.}\ #2\par
  \begin{tcolorbox}[colback=Space, colframe=Line, boxrule=0.5pt, arc=2pt, height=#4, left=6pt, right=6pt, top=4pt, bottom=4pt, before skip=2pt, after skip=6pt]
    \small\ans{#3}\end{tcolorbox}}
'''
if BW:
    pre = pre.replace('\\begin{document}', '') + '\n' + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'workbook_preamble_bw.tex'), encoding='utf-8').read().replace('%%PSH%%', '%gcm' % round(3.6 * PSSP, 2))
if PSSP != 1:
    assert pre.count('3.6cm') == 2
    pre = pre.replace('3.6cm', '%gcm' % round(3.6 * PSSP, 2))
open(OUT, 'w', encoding='utf-8', newline='\n').write(
    pre.replace('%%BOOK%%', esc(BOOK)).replace('%%COVERTITLE%%', esc(BOOK).replace(' \\& ', '\\par \\& '))
    + '\n\\begin{document}\n\\coverpage\n\\tableofcontents\n' + '\n'.join(body_parts) + '\n\\end{document}\n')
# sidecar for wb_pagemap.py: which label belongs to which slide of which deck
def site_rel(p):
    a = os.path.abspath(p).replace(os.sep, '/')
    return a[a.index('year7-mathematics/'):]
json.dump({'book': BOOK, 'pdf': 'year7-mathematics/booklet/' + os.path.basename(OUT)[:-4] + '.pdf',   # the books live in booklet/
           'decks': {site_rel(d['deck']): dict(n=d['nslides'], marks=d['marks'], none=d['none']) for _, _, ls in units for d in ls}},
          open(OUT[:-4] + '.slides.json', 'w', encoding='utf-8', newline='\n'), indent=1, ensure_ascii=False)
print('wrote', OUT)
