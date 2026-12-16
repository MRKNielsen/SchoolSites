"""Lesson-booklet engine for 10 Methods 2027.

A unit file (src/uN.py, gitignored because it holds the answers) builds a Unit
from lessons; build.py turns it into <stem>.tex (student booklet, no answers),
<stem>_Answers.tex (teacher answers, gitignored) and <stem>.json (lesson ->
booklet page, for the site's booklet page).

Algebra questions can be given in a small maths syntax and their answers are
then worked out by sympy, so an answer can't disagree with its question:
    SOLVE('2(x-3) = 5x+4')        SOLVE('3-2x >= 9')      FACT('x^2+5x+6')
    EXP('(2x+1)(x-3)')            SIMP('{x^2-9}/{x+3}')   EVAL('8^(2/3)')
    SIM('y = x+2', '3x+y = 10')
Syntax: {A}/{B} is a fraction, sqrt(A) a root, ^ a power, implicit products.
Everything else is LaTeX written by hand, with the answer given as ans=.
"""
import re, sympy as sp
from sympy.parsing.sympy_parser import (parse_expr, standard_transformations,
    implicit_multiplication_application, convert_xor)
TR = standard_transformations + (implicit_multiplication_application, convert_xor)

# ---------------------------------------------------------------- maths syntax
def _match(s, i, o, c):
    d = 0
    for j in range(i, len(s)):
        if s[j] == o: d += 1
        elif s[j] == c:
            d -= 1
            if d == 0: return j
    raise ValueError('unbalanced ' + s)

def tex(s):
    """mini syntax -> LaTeX"""
    out, i = '', 0
    while i < len(s):
        if s[i] == '{':
            j = _match(s, i, '{', '}')
            if s[j+1:j+3] == '/{':
                k = _match(s, j+2, '{', '}')
                out += r'\dfrac{%s}{%s}' % (tex(s[i+1:j]), tex(s[j+3:k])); i = k + 1; continue
            out += '{' + tex(s[i+1:j]) + '}'; i = j + 1; continue
        if s.startswith('sqrt(', i):
            j = _match(s, i+4, '(', ')')
            out += r'\sqrt{%s}' % tex(s[i+5:j]); i = j + 1; continue
        if s[i] == '^':
            if s[i+1] == '(':
                j = _match(s, i+1, '(', ')')
                out += '^{%s}' % tex(s[i+2:j]); i = j + 1; continue
            m = re.match(r'-?\d+(?:\.\d+)?|[A-Za-z]', s[i+1:])
            out += '^{%s}' % m.group(0); i += 1 + len(m.group(0)); continue
        if s.startswith('<=', i): out += r' \le '; i += 2; continue
        if s.startswith('>=', i): out += r' \ge '; i += 2; continue
        if s[i] == '*': out += r' \times '; i += 1; continue
        if s[i] == '<': out += ' < '; i += 1; continue
        if s[i] == '>': out += ' > '; i += 1; continue
        out += s[i]; i += 1
    out = re.sub(r'(?<=[0-9a-z)])-', ' - ', out)
    out = re.sub(r'(?<=[0-9a-z)}])\+', ' + ', out)
    out = re.sub(r'\s*=\s*', ' = ', out)
    return re.sub(' +', ' ', out).strip()

def sym(s):
    s = s.replace('{', '(').replace('}', ')')
    return parse_expr(s, transformations=TR, local_dict={'e': sp.E})

def L(e):
    return sp.latex(e, order='lex') if e.is_polynomial() else sp.latex(e)

# ---------------------------------------------------------------- content model
class P:
    """One part: text, answer, and the space to answer in.
    box: 'w' plain working (default), 'l' ruled for writing, 'g' grid for a sketch,
         's' short (one word / number), 'n' none."""
    def __init__(self, text, ans='', box='w', h=None):
        self.text, self.ans, self.box = text, ans, box
        self.h = h or {'w': '5cm', 'l': '5cm', 'g': '6.5cm', 's': '1.2cm', 'n': '0cm'}[box]

class Q:
    def __init__(self, stem='', *parts, ans='', box='w', h=None):
        self.stem = stem
        self.parts = list(parts) if parts else [P('', ans, box, h)]
        self.single = not parts

def _var(e):
    fs = sorted(e.free_symbols, key=str)
    return fs[0] if len(fs) == 1 else sp.Symbol('x')

def SOLVE(s, box='w', h=None, var=None):
    m = re.search(r'(<=|>=|<|>)', s)
    if m:
        lhs, rhs = s.split(m.group(1))
        rel = {'<=': sp.Le, '>=': sp.Ge, '<': sp.Lt, '>': sp.Gt}[m.group(1)](sym(lhs), sym(rhs))
        x = sp.Symbol(var) if var else _var(sym(lhs) - sym(rhs))
        r = sp.solve_univariate_inequality(rel, x, relational=False)
        a, b = r.start, r.end
        if a == -sp.oo: ans = '%s %s %s' % (x, r'\le' if not r.right_open else '<', sp.latex(b))
        else: ans = '%s %s %s' % (x, r'\ge' if not r.left_open else '>', sp.latex(a))
        return P('$%s$' % tex(s), '$%s$' % ans, box, h)
    lhs, rhs = s.split('=')
    e = sym(lhs) - sym(rhs)
    x = sp.Symbol(var) if var else _var(e)
    sols = [v for v in sp.solve(e, x) if v.is_real is not False]
    assert sols, 'no solution: ' + s
    sols = sorted(sols, key=lambda v: float(v)) if all(v.is_real for v in sols) else sols
    ans = r'\ \text{or}\ '.join('%s = %s' % (x, sp.latex(sp.nsimplify(v) if v.is_Rational else sp.radsimp(v))) for v in sols)
    return P('$%s$' % tex(s), '$%s$' % ans, box, h)

def FACT(s, box='w', h=None):
    f = sp.factor(sym(s))
    assert sp.expand(f - sym(s)) == 0
    return P('$%s$' % tex(s), '$%s$' % sp.latex(f), box, h)

def EXP(s, box='w', h=None):
    return P('$%s$' % tex(s), '$%s$' % L(sp.expand(sym(s))), box, h)

def SIMP(s, box='w', h=None):
    e = sp.factor(sp.cancel(sym(s)))
    return P('$%s$' % tex(s), '$%s$' % sp.latex(e), box, h)

def EVAL(s, box='w', h=None):
    e = sp.expand(sp.radsimp(sym(s)))
    return P('$%s$' % tex(s), '$%s$' % sp.latex(e), box, h)

def SIM(e1, e2, box='w', h=None):
    a = sym(e1.split('=')[0]) - sym(e1.split('=')[1]); b = sym(e2.split('=')[0]) - sym(e2.split('=')[1])
    x, y = sp.symbols('x y')
    r = sp.solve([a, b], [x, y], dict=True)
    assert len(r) == 1, (e1, e2, r)
    r = r[0]
    return P('$%s$ \\quad and \\quad $%s$' % (tex(e1), tex(e2)), '$x = %s,\\ y = %s$' % (sp.latex(r[x]), sp.latex(r[y])), box, h)

class Lesson:
    def __init__(self, code, title, n=None, when='', vocab=(), key='', ido=None, wedo=None,
                 practice=(), textbook='', kind='lesson', intro=''):
        self.code, self.title, self.n, self.when = code, title, n, when
        self.vocab, self.key, self.ido, self.wedo = list(vocab), key, ido, wedo
        self.practice, self.textbook, self.kind, self.intro = list(practice), textbook, kind, intro

class Unit:
    def __init__(self, num, title, chapters, deck, stem, when):
        self.num, self.title, self.chapters, self.deck, self.stem, self.when = num, title, chapters, deck, stem, when
        self.lessons = []
    def add(self, *ls): self.lessons.extend(ls)

# ---------------------------------------------------------------- LaTeX output
BOXCMD = {'w': 'workbox', 'l': 'linedbox', 'g': 'gridbox', 's': 'shortbox'}

def part_tex(p, label=None):
    s = ''
    if label: s += r'\plabel{%s}' % label
    if p.text: s += p.text
    if p.box != 'n': s += '\\par\\vspace{2pt}\\%s{%s}' % (BOXCMD[p.box], p.h)
    return s

def q_tex(q, head=None, pre=''):
    out = []
    labels = 'abcdefghij'
    for i, p in enumerate(q.parts):
        body = ''
        if i == 0:
            body += pre
            if head: body += head + r'\par\vspace{1pt}'
            if q.stem: body += q.stem + r'\par'
        body += part_tex(p, None if (q.single or len(q.parts) == 1) else labels[i])
        out.append('\\qb{%s}' % body)
    return '\n'.join(out)

def lesson_tex(u, i, l):
    adv = l.kind == 'adv'
    col = 'adv' if adv else 'navy'
    if adv:
        kick = r'UNIT %d \textbullet\ ADVANCED \textbullet\ TOPIC %s' % (u.num, l.n)
    elif l.kind == 'review':
        kick = r'UNIT %d \textbullet\ REVIEW' % u.num
    else:
        kick = r'UNIT %d \textbullet\ LESSON %d' % (u.num, l.n)
    out = [r'\lessonband{%s}{%s}{%s}{%s}{%s}\label{les:%d}' % (kick, l.code, l.title, l.when, col, i)]
    if l.intro: out.append(l.intro)
    if l.vocab:
        out.append(r'\secthead{Key vocabulary}')
        rows = []
        for j, (w, d) in enumerate(l.vocab):
            rows.append(r'\vword{%s}{%s}' % (w, r'\red{%s}' % d if j == 0 else ''))
        out.append('\\begin{vocab}%s\\end{vocab}\\global\\lastboxfalse' % ''.join(rows))
    if l.key:
        out.append(r'\par\vspace{8pt}\begin{keybox}%s\end{keybox}\global\lastboxfalse' % l.key)
    if l.ido:
        title, stem, steps = l.ido
        body = stem + r'\par\vspace{3pt}'
        for st in steps:
            if isinstance(st, tuple):
                m, why = st
                body += (r'\step{%s}{%s}' if not m.startswith('T:') else r'\steptext{%s}{%s}') % (m[2:] if m.startswith('T:') else m, why)
            else:
                body += r'\answerline{%s}' % st
        out.append(r'\par\vspace{6pt}\begin{idobox}{%s}%s\end{idobox}\global\lastboxfalse' % (title, body))
    if l.wedo:
        out.append(q_tex(l.wedo, r'\phase{wedo}{WE DO}\ \ \qhead{wedo}{With the class}'))
    if l.practice:
        sh = r'{\headfont\large\color{%s}%s}\par\vspace{2pt}' % ('adv' if adv else 'youdo', 'Challenge questions' if adv else ('Exam-style review' if l.kind == 'review' else 'Harder practice'))
        for k, q in enumerate(l.practice):
            out.append(q_tex(q, r'\qhead{%s}{Question %s.%d}' % ('adv' if adv else 'youdo', l.code if not adv else 'A%s' % l.n, k + 1), sh if k == 0 else ''))
    if l.textbook:
        out.append(r'\booklink{%s}' % l.textbook)
    return '\n'.join(out)

def front_tex(u):
    rows = []
    for i, l in enumerate(u.lessons):
        lab = ('Advanced %s' % l.n) if l.kind == 'adv' else ('Review' if l.kind == 'review' else 'Lesson %d' % l.n)
        rows.append(r'%s & \textbf{%s} & %s & \pageref{les:%d}\\' % (lab, l.code, l.title, i))
    return r'''\thispagestyle{plain}
\begin{tcolorbox}[enhanced,colback=navy,colframe=navy,arc=0pt,boxrule=0pt,left=14pt,right=14pt,top=16pt,bottom=16pt]
{\color{white}\headfont\large 10 METHODS 2027 \textbullet\ LESSON BOOKLET}\par\vspace{6pt}
{\color{white}\headfont\fontsize{34}{38}\selectfont Unit %d}\par\vspace{2pt}
{\color{white}\headfont\fontsize{26}{30}\selectfont %s}\par\vspace{8pt}
{\color{white}%s \textbullet\ Essential Mathematics VIC 10 \& 10A (3rd ed.) \textbullet\ %s}
\end{tcolorbox}
{\color{mustard}\rule{\linewidth}{3pt}}\par\vspace{10pt}
\namebox
\vspace{6pt}
{\headfont\large\color{navy}How this booklet works}\par
Each lesson has its own section, in the order we teach them.\par\vspace{2pt}
\begin{tabularx}{\linewidth}{@{}l X@{}}
{\headfont\color{navy}Key vocabulary} & Write the meaning of each new word. The first one is done for you in red. Check your definitions against the lesson slides and correct them in another colour.\\[2pt]
\phase{ido}{I DO} & The worked example from the slides, set out in full. Use it as your model.\\[2pt]
\phase{wedo}{WE DO} & A question we work through together in class.\\[2pt]
\phase{youdo}{PRACTICE} & Harder practice: multi-step and exam-style questions, after the textbook exercise.\\[2pt]
\phase{adv}{ADVANCED} & The Advanced section at the back goes deeper. Start it whenever you finish early.\\
\end{tabularx}\par\vspace{4pt}
Working boxes for calculations are plain. Boxes for written explanations are ruled. Show every step.\par
\vspace{8pt}{\headfont\large\color{navy}Contents}\par\vspace{2pt}
{\small\renewcommand{\arraystretch}{1.12}\begin{tabularx}{\linewidth}{@{}l l X r@{}}
%s
\end{tabularx}}
''' % (u.num, u.title, u.chapters, u.when, '\n'.join(rows))

def booklet_tex(u):
    head = r'''%% GENERATED by tools/y10m-2027/booklets/build.py -- do not edit; change the unit source and rebuild.
\input{../../../tools/y10m-2027/booklets/preamble.tex}
\newcommand{\BookUnit}{Unit %d}\newcommand{\BookTitle}{%s}
\begin{document}
''' % (u.num, u.title)
    body = [front_tex(u)] + [lesson_tex(u, i, l) for i, l in enumerate(u.lessons)]
    return fix_quotes(head + '\n\n'.join(body) + '\n\\end{document}\n')

def fix_quotes(t):
    # unit files escape apostrophes inside '...' strings (ball\'s, A\'); in LaTeX \' is an
    # accent, so make them plain apostrophes again -- except caf\'e, which wants the accent
    return re.sub(r"\\'(?!e)", "'", t)

def answers_tex(u):
    out = [r'''%% GENERATED -- teacher answers, gitignored. Do not commit.
\documentclass[10pt]{article}
\usepackage[a4paper,margin=16mm]{geometry}
\usepackage{amsmath,amssymb,xcolor,fontspec,multicol}
\setmainfont{Lato}[Path=fonts/, Extension=.ttf, UprightFont=*-Regular, BoldFont=*-Bold, ItalicFont=*-Italic, BoldItalicFont=*-BoldItalic]
\definecolor{scaf}{HTML}{C62828}\setlength{\parindent}{0pt}\setlength{\parskip}{2pt}
\begin{document}
{\Large\bfseries Unit %d %s --- answers (teacher copy)}\par\vspace{4pt}
\begin{multicols}{2}''' % (u.num, u.title)]
    labels = 'abcdefghij'
    for l in u.lessons:
        out.append(r'\par\vspace{6pt}{\large\bfseries %s\ \ %s}\par' % (l.code, l.title))
        if l.vocab:
            out.append(r'\textit{Vocabulary.} ' + '; '.join(r'\textbf{%s}: %s' % v for v in l.vocab) + r'\par')
        def qa(q, name):
            if q.single:
                return r'\textbf{%s} %s\par' % (name, q.parts[0].ans or r'\textit{(see working)}')
            return r'\textbf{%s} ' % name + ' \\quad '.join(r'(%s) %s' % (labels[i], p.ans or '---') for i, p in enumerate(q.parts)) + r'\par'
        if l.wedo: out.append(qa(l.wedo, 'We do.'))
        for k, q in enumerate(l.practice):
            out.append(qa(q, '%s.%d' % (l.code if l.kind != 'adv' else 'A%s' % l.n, k + 1)))
    out.append(r'\end{multicols}\end{document}')
    return fix_quotes('\n'.join(out))

def check(u):
    """every practice part needs an answer"""
    miss = []
    for l in u.lessons:
        for k, q in enumerate(l.practice + ([l.wedo] if l.wedo else [])):
            for p in q.parts:
                if not p.ans: miss.append('%s Q%d' % (l.code, k + 1))
    return miss

def graph(x0, x1, y0, y1, body='', unit='0.5cm', ticks=True, w=None):
    """a small coordinate grid for a printed figure (raw TikZ body in grid units)"""
    t = ''
    if ticks:
        t = ''.join(r'\node[below,font=\tiny,inksoft] at (%d,0) {$%d$};' % (k, k) for k in range(x0 + 1, x1) if k and k % 2 == 0)
        t += ''.join(r'\node[left,font=\tiny,inksoft] at (0,%d) {$%d$};' % (k, k) for k in range(y0 + 1, y1) if k and k % 2 == 0)
    return (r'\begin{tikzpicture}[x=%s,y=%s,font=\small]\draw[navy!12] (%d,%d) grid (%d,%d);'
            r'\draw[->,inksoft] (%d,0)--(%g,0) node[right]{$x$};\draw[->,inksoft] (0,%d)--(0,%g) node[above]{$y$};%s%s\end{tikzpicture}'
            % (unit, unit, x0, y0, x1, y1, x0, x1 + 0.4, y0, y1 + 0.4, t, body))

def side(fig, text, wfig='0.42'):
    """figure beside text"""
    return (r'\par\noindent\begin{minipage}[t]{%s\linewidth}\vspace{0pt}%s\end{minipage}\hfill'
            r'\begin{minipage}[t]{%.2f\linewidth}\vspace{0pt}%s\end{minipage}\par' % (wfig, fig, 0.96 - float(wfig), text))
