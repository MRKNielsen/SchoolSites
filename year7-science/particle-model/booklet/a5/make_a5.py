#!/usr/bin/env python3
"""Build the 2027 A5 Particle Model lesson booklet from the A4 master.

    cd year7-science/particle-model/booklet/a5
    python3 make_a5.py                                  # writes Particle_Model_Lesson_Booklet_Yr7_A5.tex
    python3 fill_a5.py Particle_Model_Lesson_Booklet_Yr7_A5   # builds, grows boxes to fill pages

The master (../Particle_Model_Lesson_Booklet_Yr7.tex) is read, never changed.
What this does to it:
  * Six lessons, one for each theory lesson of the 2027 unit plan (Term 1
    Weeks 4-6), numbered as the plan numbers them. Lessons 3, 6 and 9 are the
    labs, in the Particle Model experiment booklet.
        1 States of Matter                     <- master Lesson 1
        2 What is a Scientific Model?          <- master Lesson 2
        4 The Particle Model                   <- master Lessons 4 + 5
        5 Changes of State                     <- master Lessons 7 + 8
        7 Expansion, Contraction and Diffusion <- master Lessons 10 + 11
        8 Density                              <- master Lessons 13 + 14
    Where two master lessons make one plan lesson, the lesson keeps the first
    one's reading (Part A) and both theory sections (Part B, numbered on);
    Part C keeps the first PRACTICE_PER_SOURCE tasks of each and Part D the
    first EXT_KEEP extensions of the first. Master Lessons 6 (Limits of the
    Model) and 12 (Gas Pressure) are optional in the plan and left out.
    Lessons 16-27 belong to the Separation unit.
  * Two books: Lessons 1-4 and Lessons 5-8.
  * A5 twoside with mirrored margins (copier booklet mode), padded with notes
    pages to a multiple of 4, after a glossary built from the key vocabulary.
  * The 2027 workbook style (as in the Space A5 trial and the experiment
    booklets): colour cover from the unit's cover art, black-and-white inside,
    Outfit headings, a lesson opener band with the lesson's ink symbol
    (../art/lN-ink.pdf, N = the first master lesson), and boxes told apart by
    frame and icon.
  * Any figure wider than the A5 text block is scaled down to fit it; any
    table wider than the text block has its column widths scaled to fit.
Fails if a word of a kept part is lost or an environment is cut in half.
"""
from a5_fullwidth import full_width
from a5_levels import split_levels, build_advanced, d_tasks, balanced as _bal, words_of as _wo
import re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
MASTER = os.path.join(HERE, '..', 'Particle_Model_Lesson_Booklet_Yr7.tex')
OUT = os.path.join(HERE, 'Particle_Model_Lesson_Booklet_Yr7_A5_Book%d.tex')
# (plan lesson, title, master lessons)
PLAN = [(1, None, [1]), (2, None, [2]), (4, 'The Particle Model', [4, 5]),
        (5, 'Changes of State', [7, 8]), (7, 'Expansion, Contraction and Diffusion', [10, 11]),
        (8, 'Density', [13, 14])]
BOOKS = {1: [1, 2, 4], 2: [5, 7, 8]}
MOVED = {3: 'Experiment 1 --- Matter Has Mass and Takes Up Space',
         6: 'Experiment 2 --- A Cooling Curve',
         9: 'Experiment 3 --- Density by Displacement'}
ADV = 'Advanced Particle Model'
OUT_ADV = os.path.join(HERE, 'Advanced_Particle_Model_Yr7_A5_Book%d.tex')
BOOKS_LINE = 'Two lesson books. The experiments are in the \\textbf{Experiment Booklet}.'
# Advanced topics: (title, at-level lessons it deepens). Topics 2 and 5 are the
# master's Lessons 6 and 12, which the at-level books leave out.
TOPICS = {1: ('Strange States of Matter', '1'), 2: ('Models and Their Limits', '2, 4'),
          3: ('Particles, Energy and Temperature', '4'), 4: ('Energy and Changes of State', '5'),
          5: ('Gas Pressure', '7'), 6: ('Density, Floating and Buoyancy', '8')}
ADV_BOOKS = {1: [1, 2, 3], 2: [4, 5, 6]}
PRACTICE_PER_SOURCE = 3
EXT_KEEP = 2
# A glossary spread over a set number of pages, its rows sized to fill them
# (more room to write each definition). Books not listed keep a compact glossary.
GLOSSARY_PAGES = {1: 3, 2: 4}
# Page-by-page A5 fixes asked for after proofing a printed book (Dec 2026). Each
# is (what, old text, new text); the old text must occur exactly once in the
# built book, so a change in the master stops the build here instead of landing
# somewhere else. They move page breaks and box sizes only, never wording.
# Two keep-together rules (Lesson Book 2 and the Advanced books): an I do box
# never breaks across a page, and a comprehension question moves to the next
# page with its writing box when the box will not fit under it.
WE_WHOLE = ('I do worked examples never break across a page (We do boxes already never do)',
            '\\renewtcolorbox{workedexbox}[1]{wbbase, breakable, colframe=Ink, boxrule=1pt,',
            '\\renewtcolorbox{workedexbox}[1]{wbbase, breakable=false, colframe=Ink, boxrule=1pt,')
Q_WITH_BOX = ('a comprehension question moves to the next page with its box when the box will not fit under it',
              '\\newcommand{\\rcq}[2]{%\n  \\stepcounter{rcnum}%\n  \\needspace{3\\baselineskip}',
              '\\newcommand{\\rcq}[2]{%\n  \\stepcounter{rcnum}%\n  \\needspace{\\dimexpr#2+2\\baselineskip+8pt\\relax}')
LAYOUT = {1: [
    ('Task 1.5 starts p.17, with its box',
     '\\taskpair{Explain why you can pour water out of a jug but you cannot pour a brick.}{2.6cm}\n'
     '         {Explain why a scuba tank can hold far more air than its size suggests.}{2.6cm}\n',
     '\\par\\needspace{6\\baselineskip}\\vspace{2pt}%\n'
     '\\task Explain why you can pour water out of a jug but you cannot pour a brick.\\par\\vspace{2pt}\\answerbox{2.6cm}\n'
     '\\newpage\n'
     '\\task Explain why a scuba tank can hold far more air than its size suggests.\\par\\vspace{2pt}\\answerbox{2.6cm}\\par\\vspace{2pt}\n'),
    ('Task 1.8 starts p.18, with Task 1.9 (its box no bigger than 1.8\'s, so both fit)',
     '\\needspace{10\\baselineskip}\n\\task Rice pours out of its bag',
     '\\newpage\n\\task Rice pours out of its bag'),
    ('C7 starts p.22',
     '\\rcq{Why do you think most people ignored Democritus',
     '\\newpage\n\\rcq{Why do you think most people ignored Democritus'),
    ('Task 2.2 starts p.30, with its table (the room it leaves on p.29 is a Notes box,\n'
     'so Task 2.1\'s table keeps its usual rows instead of growing to fill the page)',
     '\\needspace{12\\baselineskip}\n\\task For each model, name the kind of model',
     '\\notesfill\\newpage\n\\task For each model, name the kind of model'),
    # ...and Tasks 2.3 and 2.4 still fit under it, each with its box: the table's rows
    # and the two boxes start a little smaller (page filling then grows them to fill p.30)
    ('Task 2.2 table rows start at 1.2 cm',
     '\\begin{ctab}\n\\begin{tabular}{|SW{3.13cm}|Z{2.28cm}|W{5.13cm}|}',
     '\\begin{ctab}\\renewcommand{\\whbase}{1.2cm}\n\\begin{tabular}{|SW{3.13cm}|Z{2.28cm}|W{5.13cm}|}'),
    ('Task 2.3 and 2.4 boxes start at 2.2 cm',
     '\\taskpair{A school bag is left on the bus seat. Write one observation and one inference about its owner.}{2.6cm}\n'
     '         {Footprints in sand get deeper and further apart. Write one inference and the evidence for it.}{2.6cm}',
     '\\taskpair{A school bag is left on the bus seat. Write one observation and one inference about its owner.}{2.2cm}\n'
     '         {Footprints in sand get deeper and further apart. Write one inference and the evidence for it.}{2.2cm}'),
    # a write-in row is 1.5 cm high before page filling; \\whbase lets one table
    # start lower (set inside its ctab group, so only that table changes)
    ('write-in row height as \\whbase',
     '\\newcommand{\\wh}{\\global\\advance\\wtrows1 \\rule[\\dimexpr-0.75cm-\\tbcur/2\\relax]{0pt}{\\dimexpr1.5cm+\\tbcur\\relax}}',
     '\\newcommand{\\whbase}{1.5cm}\n'
     '\\newcommand{\\wh}{\\global\\advance\\wtrows1 \\rule[\\dimexpr-\\whbase/2-\\tbcur/2\\relax]{0pt}{\\dimexpr\\whbase+\\tbcur\\relax}}'),
    ('Lesson 4 key vocabulary fits p.33, under the lesson opener',
     '\\begin{ctab}\n\\begin{tabular}{|SW{2.91cm}|W{8.05cm}|}\n'
     '  \\hd & \\thead{Word} & \\thead{Definition (copy from the slide)} \\\\ \\hline\n'
     '  & \\scaf{\\textbf{Particle}\\label{voc:particle}}',
     '\\begin{ctab}\\renewcommand{\\whbase}{6mm}\n\\begin{tabular}{|SW{2.91cm}|W{8.05cm}|}\n'
     '  \\hd & \\thead{Word} & \\thead{Definition (copy from the slide)} \\\\ \\hline\n'
     '  & \\scaf{\\textbf{Particle}\\label{voc:particle}}'),
], 2: [
    WE_WHOLE,
    ('Worked example 5.2 starts p.11',
     '\\begin{workedex}{Which state?}\nMercury melts at',
     '\\newpage\n\\begin{workedex}{Which state?}\nMercury melts at'),
    ('the 5.4 heating curve at 55% of its height (full width, labels full size), held together with its caption and closer to it, so both fit on p.11',
     '\\diagHeatingCurve{1}\n\\figcap{Heating curve for ice, starting at $-20$\\,\\textdegree C. The flat parts are changes of state.}',
     '\\par\\noindent\\begin{minipage}{\\linewidth}\\setlength\\topsep{1pt}\\setlength\\partopsep{0pt}'
     '{\\tikzset{every picture/.append style={yscale=0.55}}\\diagHeatingCurve{1}}\n'
     '\\figcap{Heating curve for ice, starting at $-20$\\,\\textdegree C. The flat parts are changes of state.}\\end{minipage}\\par'),
    Q_WITH_BOX,
    ('Task 5.2 starts p.17 (the room it leaves on p.16 is a Notes box, so Task 5.1\'s table keeps its usual rows)',
     '\\needspace{14\\baselineskip}\n\\task Use the melting points to decide',
     '\\notesfill\\newpage\n\\task Use the melting points to decide'),
    ('the 7.2 prac Method starts p.27',
     '\\subsubsection*{Method}',
     '\\newpage\n\\subsubsection*{Method}'),
    ('7.3 starts p.28',
     '\\subsection{Temperature and the Rate of Diffusion}',
     '\\newpage\n\\subsection{Temperature and the Rate of Diffusion}'),
    ('C2 (Lesson 8) starts p.38, with its box',
     '\\rcq{Use the passage to write a definition of density.}',
     '\\newpage\n\\rcq{Use the passage to write a definition of density.}'),
    ('Worked example 8.2 starts p.42',
     '\\begin{workedex}{Float or sink?}',
     '\\newpage\n\\begin{workedex}{Float or sink?}'),
    ('Task 8.8 (c) starts p.50, with its box',
     '\\pt{c}Will it float in water? Explain.',
     '\\newpage\n\\pt{c}Will it float in water? Explain.'),
    # Lesson 8 Part B: each section from 8.3 on starts a page (8.3 p.43 ... 8.6 p.46);
    # the Notes box at the end of Part B takes whatever room is left on p.46
    ('8.3 starts p.43', '\\subsection{Density of the Three States}', '\\newpage\n\\subsection{Density of the Three States}'),
    ('8.4 starts p.44', '\\subsection{The Density Formula}', '\\newpage\n\\subsection{The Density Formula}'),
    ('8.5 starts p.45', '\\subsection{Volume of a Block}', '\\newpage\n\\subsection{Volume of a Block}'),
    ('8.6 starts p.46', '\\subsection{Identifying a Substance}', '\\newpage\n\\subsection{Identifying a Substance}'),
    # Task 7.1 and 7.5 answer columns wide enough for their headings and for the
    # longest answer (Diffusion? is 1.76 cm, CONTRACTS 2.11 cm); the event columns give way
    ('Task 7.1 answer columns fit "Diffusion?"',
     '\\begin{tabular}{|SW{3.91cm}|Z{1.21cm}|W{3.78cm}|Z{1.21cm}|}\n  \\hd & \\thead{Example} & \\thead{Diffusion?}',
     '\\begin{tabular}{|SW{3.21cm}|Z{1.90cm}|W{3.10cm}|Z{1.90cm}|}\n  \\hd & \\thead{Example} & \\thead{Diffusion?}'),
    ('Task 7.5 answer columns fit "CONTRACTS"',
     '\\begin{tabular}{|SW{3.46cm}|Z{1.60cm}|W{3.46cm}|Z{1.60cm}|}\n  \\hd & \\thead{Event} & \\thead{Expands or contracts?}',
     '\\begin{tabular}{|SW{2.86cm}|Z{2.20cm}|W{2.86cm}|Z{2.20cm}|}\n  \\hd & \\thead{Event} & \\thead{Expands or contracts?}'),
]}
# Key vocabulary tables split over two pages: (book) -> [(first word, rows on the
# first page)]. The rest go at the top of the next page under a repeated head
# row, and Part A starts on the page after that, as it did before the split.
VOCAB_SPLIT = {2: [('Change of state', 5), ('Diffusion', 5), ('Density', 5)]}
# Advanced Particle Model books (built by a5_levels.build_advanced, finished here):
# the same keep-together rules, a glossary over three pages, and any page fixes.
ADV_GLOSSARY_PAGES = {1: 3, 2: 3}
ADV_LAYOUT = {1: [WE_WHOLE, Q_WITH_BOX,
    # Worked example 2.2, kept whole, now starts p.20: We do 2.2's box starts smaller so
    # it fits under it (page filling grows it again), and Topic 2 keeps its pages
    ('We do 2.2 box starts at 2.4 cm',
     'solid}\\hspace{4mm}\\pboxfig{\\foreach \\x/\\y in \\gaspos{\\node[pB, minimum size=6mm] at (\\x,\\y) {};}}{gas}\\end{center}\n\\answerbox{3.6cm}',
     'solid}\\hspace{4mm}\\pboxfig{\\foreach \\x/\\y in \\gaspos{\\node[pB, minimum size=6mm] at (\\x,\\y) {};}}{gas}\\end{center}\n\\answerbox{2.4cm}'),
], 2: [WE_WHOLE, Q_WITH_BOX]}
TEXT_W = 11.8          # cm: A5 148 mm less inner 17 + outer 13
COL_PAD = 0.42         # cm of \tabcolsep padding per column

src = open(MASTER, encoding='utf-8').read()
pre, rest = src.split('\n\\begin{document}', 1)

# ---- lessons ----------------------------------------------------------------
heads = [(m.start(), int(m.group(1))) for m in
         re.finditer(r'^% ═+\n%  LESSON (\d+) ', rest, re.M)]
blocks = {}
for i, (pos, n) in enumerate(heads):
    end = heads[i + 1][0] if i + 1 < len(heads) else rest.index('\\end{document}')
    blocks[n] = rest[pos:end]

# ---- preamble ---------------------------------------------------------------
pre = pre.replace('\\documentclass[11pt,a4paper]{article}', '\\documentclass[11pt,a5paper,twoside]{article}')
pre, n = re.subn(r'\\usepackage\[a4paper[^\]]*\]\{geometry\}',
                 r'\\usepackage[a5paper, inner=17mm, outer=13mm, top=12mm, bottom=10mm, headheight=14pt, headsep=3.5mm, footskip=5mm]{geometry}', pre)
assert n == 1, 'geometry'
pre = pre.replace('Path=./fonts/', 'Path=../fonts/')
pre = pre.replace('{The Particle Model — Lesson Booklet}', '{The Particle Model — Lesson Booklet (A5)}')
pre = pre.replace('\\usepackage{longtable}', '\\usepackage{longtable}\n\\usepackage{graphicx}')


def fit_table(m):
    spec = m.group(1)
    widths = [float(w) for w in re.findall(r'[WZLCpm]\{([\d.]+)cm\}', spec)]
    if not widths:
        return m.group(0)
    total = sum(widths) + COL_PAD * len(widths)
    if total <= TEXT_W:
        return m.group(0)
    f = (TEXT_W - COL_PAD * len(widths)) / sum(widths)
    spec2 = re.sub(r'([WZLCpm])\{([\d.]+)cm\}', lambda k: '%s{%.2fcm}' % (k.group(1), float(k.group(2)) * f), spec)
    return '\\begin{tabular}{%s}' % spec2


def fit_pictures(t):
    t = t.replace('\\begin{tikzpicture}', '\\begin{fitbox}\\begin{tikzpicture}')
    return t.replace('\\end{tikzpicture}', '\\end{tikzpicture}\\end{fitbox}')


def tabspec(t):
    # balanced-brace column spec after \begin{tabular}
    out, i = [], 0
    while True:
        j = t.find('\\begin{tabular}{', i)
        if j < 0:
            out.append(t[i:]); break
        k = j + len('\\begin{tabular}{'); depth = 1
        while depth:
            depth += {'{': 1, '}': -1}.get(t[k], 0); k += 1
        out.append(t[i:j])
        out.append(re.sub(r'\\begin\{tabular\}\{(.*)\}$', fit_table, t[j:k], flags=re.S))
        i = k
    return ''.join(out)


# diagrams are defined in the preamble: fit their pictures too
dpos = pre.index('%  DIAGRAM DEFINITIONS')
pre = pre[:dpos] + fit_pictures(tabspec(pre[dpos:]))

style = open(os.path.join(HERE, 'a5-style.tex'), encoding='utf-8').read()

def parts_of(b):
    pos = {m.group(1): m.start() for m in re.finditer(r'\\lessonpart\{(\w)\}', b)}
    assert sorted(pos) == ['A', 'B', 'C', 'D'], pos
    return {'head': b[:pos['A']], 'A': b[pos['A']:pos['B']], 'B': b[pos['B']:pos['C']],
            'C': b[pos['C']:pos['D']], 'D': b[pos['D']:]}


def balanced(t, what):
    for env in set(re.findall(r'\\begin\{(\w+)\}', t)) | set(re.findall(r'\\end\{(\w+)\}', t)):
        assert t.count('\\begin{%s}' % env) == t.count('\\end{%s}' % env), (what, env)
    return t


def tasks(c, k):
    # intro + the first k tasks of a Part C
    starts = [m.start() for m in re.finditer(r'^(?:\\needspace\{[^}]*\}\n)?\\(?:task|taskpair)\b', c, re.M)]
    if len(starts) <= k:
        return c[:starts[0]], c[starts[0]:]
    return c[:starts[0]], balanced(c[starts[0]:starts[k]], 'tasks')


def exts(d, k):
    ends = [m.end() for m in re.finditer(r'\\end\{keepext\}', d)]
    if len(ends) <= k:
        return d
    return balanced(d[:ends[k - 1]] + '\n\n\\end{yr8box}\n\\newpage\n', 'ext')


def plan_lesson(num, title, srcs):
    if len(srcs) == 1:
        return blocks[srcs[0]], [blocks[srcs[0]]]
    p1, p2 = parts_of(blocks[srcs[0]]), parts_of(blocks[srcs[1]])
    head = p1['head']
    # one opener: the plan's title, both summaries
    m1 = re.search(r'\\sectiondiv\{([^}]*)\}\{(.*)\}\\label', p1['head'])
    m2 = re.search(r'\\sectiondiv\{([^}]*)\}\{(.*)\}\\label', p2['head'])
    bul = lambda t: t.split(' \\textbullet{} ')
    summary = ' \\textbullet{} '.join(bul(m1.group(2))[:2] + bul(m2.group(2))[:2])
    head = head.replace(m1.group(0), '\\sectiondiv{%s}{%s}\\label' % (title, summary))
    # both vocabulary lists in one table (the second's example row left blank)
    v2 = p2['head'][p2['head'].index('\\vocabhead'):]
    rows = re.findall(r'^  & .*\\\\ \\hline$', v2, re.M)
    rows = [re.sub(r'\\scaf\{(\\textbf\{[^}]*\})\} & \\scaf\{.*\} (\\\\ \\hline)$', r'\1 & \2', r) for r in rows]
    vend = head.index('\\end{tabular}', head.index('\\vocabhead'))
    head = head[:vend] + '\n'.join(rows) + '\n' + head[vend:]
    i1, t1 = tasks(p1['C'], PRACTICE_PER_SOURCE)
    _, t2 = tasks(p2['C'], PRACTICE_PER_SOURCE)
    b2 = p2['B'][p2['B'].index('\n') + 1:]       # theory without its Part B heading
    d1 = exts(p1['D'], EXT_KEEP)
    out = head + p1['A'] + p1['B'] + b2 + i1 + t1 + t2 + d1
    # cross-references between the two master lessons now point inside one lesson
    out = out.replace('This lesson is about melting and freezing; Lesson 8 covers the rest.', 'Melting and freezing come first; the rest follow.')
    return balanced(out, num), [p1['A'], p1['B'], b2, t1, t2]


def split_vocab(out, word, k, book):
    """Split the key-vocabulary table whose worked row is `word` after its first k
    rows: the rest start the next page under the same head row, then a new page."""
    i = out.find('\\scaf{\\textbf{%s}\\label' % word)
    if i < 0 or out.count('\\scaf{\\textbf{%s}\\label' % word) != 1:
        sys.exit('vocabulary split: no single table for "%s" in Book %d' % (word, book))
    a = out.rindex('\\begin{ctab}\n', 0, i)
    e = out.index('\\end{ctab}\n', i) + len('\\end{ctab}\n')
    lines = out[a:e].split('\n')
    # \begin{ctab}, \begin{tabular}{..}, head row, rows..., \end{tabular}, \end{ctab}, ''
    assert lines[0] == '\\begin{ctab}' and lines[1].startswith('\\begin{tabular}') and '\\hd' in lines[2], lines[:3]
    assert lines[-3:] == ['\\end{tabular}', '\\end{ctab}', ''], lines[-3:]
    rows = lines[3:-3]
    if not 0 < k < len(rows):
        sys.exit('vocabulary split: "%s" has %d rows, cannot keep %d' % (word, len(rows), k))
    part = lambda r: '\n'.join(lines[:3] + r + ['\\end{tabular}', '\\end{ctab}'])
    return out[:a] + part(rows[:k]) + '\n\\newpage\n' + part(rows[k:]) + '\n\\newpage\n' + out[e:]


def glossary_lines(words, pages=None):
    """The glossary at the back of a book: every key word and its page, with a
    column to write it in your own words. With `pages`, its rows are sized to
    fill that many pages (more room to write); without, it is compact."""
    gloss = ['\\clearpage\\markboth{Glossary}{Glossary}\\hypertarget{glossary}{}\\pdfbookmark[1]{Glossary}{glossarybm}',
             '{\\headingfont\\bfseries\\LARGE Glossary}\\label{sec:glossary}\\par\\vspace{1mm}\\noindent\\rule{\\linewidth}{0.6pt}\\par',
             '{\\small Every key word in this booklet and the page it is introduced on.}\\par\\smallskip',
             '\\renewcommand{\\arraystretch}{1.3}']
    if pages:
        P, N = pages, len(words)
        # Every row the same height, the tallest with which all N rows fit on P pages:
        # the room under the heading on the first page and a whole page after that
        # (less the repeated head row). Rows never split, so a page holds
        # floor(room/row) of them; the best row height is room/k for some k.
        # Words are centred in their rows like the booklet's write-in tables; G is a
        # zero-width strut column (as S is in those tables) that sets the height.
        gloss += [
             '\\newcolumntype{G}{@{}>{}c<{\\ifnowh\\else\\rule[-0.5\\glrow]{0pt}{\\glrow}\\fi\\global\\nowhfalse}@{\\hspace{\\tabcolsep}}}',
             '\\newcolumntype{Q}{|G>{\\RaggedRight}m{34mm}|m{9mm}|m{\\dimexpr\\linewidth-43mm-6\\tabcolsep-4\\arrayrulewidth-1pt\\relax}|}',
             '\\newcommand{\\glhead}{\\hline\\hd & \\rule{0pt}{4mm}\\headingfont\\bfseries Word & \\headingfont\\bfseries Page & \\headingfont\\bfseries In my own words \\\\ \\hline}',
             '\\newlength\\glrow \\newlength\\glA \\newlength\\glB \\newlength\\glH \\newlength\\glh \\newcount\\glk \\newcount\\glc \\newcount\\glt',
             '\\setlength\\glrow{0pt}\\setbox0\\hbox{\\begin{tabular}{Q}\\glhead\\end{tabular}}\\setlength\\glH{\\dimexpr\\ht0+\\dp0\\relax}',
             '\\penalty10000 \\setlength\\glA{\\dimexpr\\pagegoal-\\pagetotal-\\LTpre-\\glH-1.5mm\\relax}\\setlength\\glB{\\dimexpr\\textheight-\\glH-1.5mm\\relax}',
             '\\def\\gltry#1{\\setlength\\glh{\\dimexpr#1/\\glk-1sp\\relax}\\ifdim\\glh>\\glrow \\glc=\\glA \\divide\\glc by \\glh \\glt=\\glB \\divide\\glt by \\glh '
             '\\multiply\\glt by %d \\advance\\glc by \\glt \\ifnum\\glc<%d \\else\\setlength\\glrow{\\glh}\\fi\\fi}' % (P - 1, N),
             '\\glk=0 \\loop\\advance\\glk by 1 \\gltry\\glA\\gltry\\glB\\ifnum\\glk<%d \\repeat' % N,
             '\\addtolength\\glrow{-\\arrayrulewidth}',
             '\\begin{longtable}{Q}',
             '\\glhead \\endhead']
        for w, s in sorted(words, key=lambda x: x[0].lower()):
            gloss.append('  & %s & \\pageref{voc:%s} & \\\\ \\hline' % (w, s))
    else:
        gloss += [
             '\\begin{longtable}{|>{\\RaggedRight}p{34mm}|p{9mm}|p{\\dimexpr\\linewidth-43mm-6\\tabcolsep-4\\arrayrulewidth-1pt\\relax}|}',
             '\\hline \\rule{0pt}{4mm}\\headingfont\\bfseries Word & \\headingfont\\bfseries Page & \\headingfont\\bfseries In my own words \\\\ \\hline \\endhead']
        for w, s in sorted(words, key=lambda x: x[0].lower()):
            gloss.append('  %s & \\pageref{voc:%s} & \\\\ \\hline' % (w, s))
    gloss += ['\\end{longtable}', '\\padtofour']
    return gloss


def build(book, keep):
  global words
  words = []
  body = []
  kept = []
  for num, title, srcs in PLAN:
      if num not in keep:
          continue
      b, pieces = plan_lesson(num, title, srcs)
      kept += pieces if len(srcs) > 1 else [pieces[0][:pieces[0].index('\\lessonpart{D}')]]
      b = fit_pictures(tabspec(b))
      body.append('\\setcounter{section}{%d}\\renewcommand{\\lessonart}{%d}\n' % (num - 1, srcs[0]) + b)

  # ---- glossary from the key vocabulary tables -------------------------------
  words = []
  def label_vocab(block):
      a = block.find('\\vocabhead'); bend = block.find('\\end{ctab}', a)
      if a < 0:
          return block
      v = block[a:bend]
      def lab(m):
          w = m.group(2); slug = re.sub(r'[^a-z0-9]+', '-', w.lower()).strip('-')
          if any(s == slug for _, s in words):
              return m.group(0)
          words.append((w, slug))
          return m.group(1) + '\\label{voc:%s}' % slug + m.group(3)
      v = re.sub(r'(\\textbf\{([^}\\]+)\})(\}?\s*&)', lab, v)
      return block[:a] + v + block[bend:]
  body = [label_vocab(b) for b in body]

  gloss = glossary_lines(words, GLOSSARY_PAGES.get(book))

  # ---- front matter ------------------------------------------------------------
  titles = {}
  for num, title, srcs in PLAN:
      titles[num] = (title or re.search(r'\\sectiondiv\{([^}]*)\}', blocks[srcs[0]]).group(1), srcs[0])
  rows = []
  for n in range(1, 10):
      if n in MOVED:
          rows.append('  %d & \\textit{%s} & Experiment Booklet \\\\ \\hline' % (n, MOVED[n]))
      elif n in keep:
          t, s0 = titles[n]
          rows.append('  %d & \\hyperlink{lesson.%d.1}{%s} & \\hyperlink{lesson.%d.1}{p.\\ \\pageref{sec:%d}} \\\\ \\hline' % (n, n, t, n, s0))
      else:
          other = [b for b, ls in BOOKS.items() if n in ls][0]
          rows.append('  %d & %s & Book %d \\\\ \\hline' % (n, titles[n][0], other))
  rng = 'Lessons %d--%d' % (min(keep), max(keep))
  front = (open(os.path.join(HERE, 'a5-front.tex'), encoding='utf-8').read()
           .replace('%%CONTENTS%%', '\n'.join(rows)).replace('%%BOOK%%', str(book)).replace('%%RANGE%%', rng))

  out = pre + style + '\\begin{document}\n' + front + ''.join(body) + '\n'.join(gloss) + '\n\\end{document}\n'
  out, _ = split_levels(out, BOOKS_LINE, ADV)
  out = full_width(out)
  for word, k in VOCAB_SPLIT.get(book, []):
      out = split_vocab(out, word, k, book)
  for what, old, new in LAYOUT.get(book, []):
      if out.count(old) != 1:
          sys.exit('layout tweak "%s": its text is found %d times in Book %d (want 1)' % (what, out.count(old), book))
      out = out.replace(old, new)
  open(OUT % book, 'w', encoding='utf-8').write(out)

  # ---- no word lost: every word of every kept lesson is still in the output ----
  def words_of(t):
      t = re.sub(r'%.*', '', t)
      return re.findall(r'[A-Za-z]{4,}', t)
  missing = set(w for p in kept for w in words_of(p)) - set(words_of(out))
  if missing:
      sys.exit('lost words: %s' % sorted(missing)[:20])
  print('wrote', os.path.basename(OUT % book), '-', len(keep), 'lessons,', len(words), 'glossary words')


for book, keep in BOOKS.items():
    build(book, keep)


# ---- Advanced Particle Model ---------------------------------------------------
def master_d(n):
    b = blocks[n]
    return d_tasks(b[b.index('\\lessonpart{D}'):])


def whole_lesson(n, more):
    """A master lesson left out of the at-level books, as an Advanced topic:
    from its vocabulary on, its Part D a Challenge, with the Part D of at-level
    lesson `more` added to its practice."""
    b = blocks[n]
    b = b[b.index('\\vocabhead'):]
    i = b.index('\\lessonpart{D}')
    core, d = b[:i], b[i:]
    d = '\\lessonpart{D}{Challenge}{Violet}\n' + d_tasks(d)
    b = (core + '\\needspace{14\\baselineskip}\\par\\medskip{\\headingfont\\bfseries\\large More practice}\\par\\smallskip\n'
         + '%%%%PARTD:%d%%%%\n' % more + d)
    return fit_pictures(tabspec(_bal(b, n)))


adv_parts = {1: master_d(1), 2: master_d(2), 4: master_d(4) + master_d(5), 5: master_d(7) + master_d(8),
             7: master_d(10) + master_d(11), 8: master_d(13) + master_d(14)}
lessons = {'%%LESSON:6%%': whole_lesson(6, 2), '%%LESSON:12%%': whole_lesson(12, 7)}
outs = build_advanced(here=HERE, pre=pre, style=style, front_tpl=open(os.path.join(HERE, 'a5-front.tex'), encoding='utf-8').read(),
                      adv_src='adv-particle-model.tex', topics=TOPICS, books=ADV_BOOKS, out_pattern=OUT_ADV, parts=adv_parts,
                      unit='The Particle Model', adv=ADV, cover='covers/particle-model.jpg',
                      vc='VC2S8U05 \\textbullet\\ VC2S10U14 \\textbullet\\ VC2S10U15',
                      fit=lambda t: fit_pictures(tabspec(t)), full_width=full_width, extra=lessons)
lost = set(w for t in lessons.values() for w in _wo(t)) - set(_wo(''.join(outs)))
if lost:
    sys.exit('advanced lost words: %s' % sorted(lost)[:20])


def finish_advanced(book):
    """Apply ADV_LAYOUT and the ADV_GLOSSARY_PAGES glossary to a built Advanced book."""
    path = OUT_ADV % book
    t = open(path, encoding='utf-8').read()
    if book in ADV_GLOSSARY_PAGES:
        a = t.index('\\clearpage\\markboth{Glossary}')
        e = t.index('\\padtofour', a) + len('\\padtofour')
        words = re.findall(r'^  (.+?) & \\pageref\{voc:([^}]+)\} & \\\\ \\hline$', t[a:e], re.M)
        if not words or len(words) != t[a:e].count('\\pageref{voc:'):
            sys.exit('Advanced Book %d: could not read its glossary' % book)
        t = t[:a] + '\n'.join(glossary_lines(words, ADV_GLOSSARY_PAGES[book])) + t[e:]
    for what, old, new in ADV_LAYOUT.get(book, []):
        if t.count(old) != 1:
            sys.exit('layout tweak "%s": its text is found %d times in Advanced Book %d (want 1)' % (what, t.count(old), book))
        t = t.replace(old, new)
    open(path, 'w', encoding='utf-8').write(t)


for book in ADV_BOOKS:
    finish_advanced(book)
