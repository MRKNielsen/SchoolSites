#!/usr/bin/env python3
"""Year 7 Science lab sheets: one A4 page per experiment, for lab write-ups.

    python3 tools/lab-sheets/build.py                 # build every unit + the combined PDF
    python3 tools/lab-sheets/build.py forces space    # build some units only (no combined PDF)
    python3 tools/lab-sheets/build.py --tex-only      # write the .tex files, don't compile

Each sheet has the experiment's title, apparatus, safety notes, set-up diagram
and method. All of it is read from the unit's 2027 experiment booklet source
(year7-science/<unit>/booklet/expN.tex), so a sheet can't drift from the
booklet: rebuild after editing a booklet. Labs without a booklet safety box
take their safety notes from the booklet's risk table, with the prevention
column from the booklet's solutions file (solutions-exp.py). Where the booklet
has no usable set-up diagram, the drawing comes from diagrams.tex here.
config.py holds the per-lab choices (which diagram, the few overrides).

Writes, per unit, <unit>/booklet/<Stem>_Lab_Sheets_Yr7.tex (generated: never
edit it) and year7-science/lab-sheets/N_<Stem>_Lab_Sheets_Yr7.pdf (N = 2027
teaching order), plus all of them in lab-sheets/Year7_Science_Lab_Sheets.pdf.
Every sheet must fit one page: the build shrinks a sheet's diagram until it
does, and fails if it still can't.

Needs xelatex and pdfunite. Builds in a scratch copy of each booklet folder.
"""
import os, re, sys, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
Y7 = os.path.join(ROOT, 'year7-science')
sys.path.insert(0, HERE)
from config import UNITS, LABS, FORCES1_METHOD, UNIT_NAMES  # noqa: E402

BOXES = ('technique', 'workedex', 'wedo', 'youdobox', 'infobox', 'scaffold', 'yr8box',
         'countrybox', 'lipanel', 'skillsfocus', 'skillcheck')

# ── small TeX readers ─────────────────────────────────────────────────────────
def braced(s, i):
    """s[i] == '{': (content, index after its closing brace)."""
    assert s[i] == '{', s[i:i + 30]
    d, j = 0, i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            d += 1
        elif c == '}':
            d -= 1
            if d == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError('unbalanced braces near: ' + s[i:i + 60])

def env_spans(s, name):
    """[(start, end)] of every top-level \\begin{name}...\\end{name}."""
    out, depth, a = [], 0, None
    for m in re.finditer(r'\\(begin|end)\{%s\}' % re.escape(name), s):
        if m.group(1) == 'begin':
            if depth == 0:
                a = m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                out.append((a, m.end()))
    return out

def env_body(s, name, span):
    whole = s[span[0]:span[1]]
    return whole[len('\\begin{%s}' % name):-len('\\end{%s}' % name)]

def in_any(pos, spans):
    return any(a <= pos < b for a, b in spans)

# ── the booklet's parts ───────────────────────────────────────────────────────
def header(src):
    i = src.index('\\experimentdiv') + len('\\experimentdiv')
    title, i = braced(src, i)
    _summary, i = braced(src, i)
    lesson, i = braced(src, i)
    pre = src[:src.index('\\experimentdiv')]
    renews = ''.join(re.findall(r'^\\renewcommand.*$', pre, re.M))
    return title, lesson, renews

def plan_region(src):
    a = re.search(r'\\exppart\*?\{(Plan|Method)[^}]*\}\{[^}]*\}', src)
    b = re.search(r'\\exppart\*?\{Results\}', src)
    start = a.start() if a else src.index('\\experimentdiv')
    return src[start:b.start() if b else len(src)]

def subsections(region):
    pos = []
    for m in re.finditer(r'\\subsubsection\*\{', region):
        h, e = braced(region, m.end() - 1)
        pos.append((m.start(), e, h))
    return [(h, e, pos[k + 1][0] if k + 1 < len(pos) else len(region))
            for k, (s0, e, h) in enumerate(pos)]

STOPS = [r'\\begin\{(infobox|center|ctab|scaffold|technique|workedex|wedo|youdobox|minipage)\}',
         r'\\task\b', r'\\needspace', r'%\s*[─-]{3}', r'\\answerbox', r'\\newcommand', r'\\begin\{enumerate\}']

def cut_at(body):
    cut = len(body)
    for p in STOPS:
        m = re.search(p, body)
        if m:
            cut = min(cut, m.start())
    return body[:cut].strip()

def equipment_items(region):
    for h, a, b in subsections(region):
        if h.strip().lower().startswith('equipment'):
            body = cut_at(region[a:b])
            if '\\item' in body:
                items = re.findall(r'\\item\s+(.*?)(?=\\item|\\end\{itemize\})', body, re.S)
            else:
                items = re.split(r'\s*\\textbullet(?:\{\}|\\ )\s*', body)
            return [i.strip() for i in items if i.strip()]
    return None

def safety_box(region):
    for sp in env_spans(region, 'infobox'):
        body = env_body(region, 'infobox', sp)
        title, e = braced(body, body.index('{'))
        if 'afety' in title:
            return body[e:].strip()
    return None

def solutions_rows(unit_dir):
    """{risk text: prevention} from the booklet's solutions-exp.py."""
    p = os.path.join(unit_dir, 'solutions-exp.py')
    if not os.path.exists(p):
        return {}
    s = open(p).read()
    out = {}
    for m in re.finditer(r"\(r'&\s*([^'\n]+?)\s*&[^'\n]*',\s*\[r([\"'])(.*?)\2\s*[,\]]", s, re.S):
        out[m.group(1).strip()] = m.group(3).strip()
    for m in re.finditer(r"&\s*([^&'\n]+?)\s*&\s*\\ans\{([^}]*)\}", s):
        out.setdefault(m.group(1).strip(), m.group(2).strip())
    return out

def safety_from_risks(region, sol, key):
    """Safety notes from the booklet's risk table: each risk with its prevention."""
    for sp in env_spans(region, 'ctab'):
        t = region[sp[0]:sp[1]]
        if 'thead{Risk' not in t:
            continue
        notes = []
        for row in re.findall(r'^\s*&(.*?)\\\\\s*\\hline', t, re.M):
            cells = [c.strip() for c in re.split(r'(?<!\\)&', row)]
            if not cells or 'thead' in cells[0] or not cells[0]:
                continue
            risk = re.sub(r'^\\scaf\{(.*)\}$', r'\1', cells[0])
            if cells[0].startswith('\\scaf'):
                prev = re.sub(r'^\\scaf\{(.*)\}$', r'\1', cells[1])
            else:
                prev = sol.get(cells[0])
                if prev is None:
                    raise SystemExit('%s: no prevention in solutions-exp.py for risk "%s"' % (key, cells[0]))
            notes.append(r'\textbf{%s:} %s.' % (risk.rstrip('.'), prev[0].lower() + prev[1:] if prev[:2] != 'Do' and not prev[:1].isupper() else prev.rstrip('.')))
        if notes:
            return notes
    return None

def method_parts(region):
    """[(heading or None, [lead paragraphs], enumerate latex or None)]"""
    boxes = []
    for b in BOXES:
        boxes += env_spans(region, b)
    subs = subsections(region)
    out = []
    for h, a, b in subs:
        hl = h.strip().lower()
        if hl.startswith('table') or hl.startswith('word bank'):
            continue
        body_spans = [sp for sp in env_spans(region, 'enumerate')
                      if a <= sp[0] < b and not in_any(sp[0], boxes)]
        head = strip_chips(h)
        if hl.startswith('equipment'):
            head = None
        elif re.fullmatch(r'method', hl):
            head = None
        else:
            head = re.sub(r'^Method\s*---\s*', '', head)
        if not body_spans:
            if hl.startswith('equipment'):
                continue
            lead = cut_at(region[a:b])
            if lead:
                out.append((head, [lead], None))
            continue
        prev = a
        first = True
        for sp in body_spans:
            gap = region[prev:sp[0]]
            if hl.startswith('equipment') and first:
                gap = ''          # the equipment list itself
            lead = lead_text(gap)
            out.append((head if first else None, [lead] if lead else [], region[sp[0]:sp[1]]))
            first = False
            prev = sp[1]
    return out

def lead_text(gap):
    g = gap
    for name in BOXES + ('center', 'ctab', 'multicols', 'itemize', 'minipage', 'tabular'):
        for sp in reversed(env_spans(g, name)):
            g = g[:sp[0]] + g[sp[1]:]
    g = re.sub(r'\\task\b.*', '', g)
    g = re.sub(r'\\(answerbox|workbox|abox|wbox|needspace)\{[^}]*\}(\{[^}]*\})?', '', g)
    g = re.sub(r'%.*', '', g)
    g = g.strip()
    return g if g and len(g) < 500 else ''

# ── clean-up so a sheet stands on its own ─────────────────────────────────────
def strip_chips(t):
    t = re.sub(r'\\hfill\s*\\sk\{[A-Z]+\d\}', '', t)
    t = re.sub(r'\\skr\{[A-Z]+\d\}', '', t)
    t = re.sub(r'\\sk\{[A-Z]+\d\}', '', t)
    return t.strip()

def clean(t):
    t = strip_chips(t)
    t = re.sub(r'\\label\{[^}]*\}', '', t)
    t = re.sub(r'\s*\(Task~?\s*\d+\.\d+[a-z]?\)', '', t)
    t = re.sub(r'(record (?:it|them|both|everything|each|all four|both masses|the mass|the time|both observations|each reading)?)?\s*in Table~?\s*[A-Z\d]+(\.\d+)?', lambda m: (m.group(1) or '') + ' in your results table', t)
    t = re.sub(r'\s+in your results table', ' in your results table', t)
    t = re.sub(r'Table~?\s*\d+\.\d+', 'your results table', t)
    t = re.sub(r'Tables~?\s*\d+\.\d+(--|–)\d+\.\d+', 'your results tables', t)
    t = re.sub(r'Figure~?\s*E\d+\.(\d+)', r'Diagram \1', t)
    t = re.sub(r'\\par\\smallskip\s*Teacher.s initials:.*', '', t)
    t = re.sub(r'\\skr\{[^}]*\}', '', t)
    return t.strip()

def cap(t):
    t = t.strip()
    return t[0].upper() + t[1:] if t and t[0].islower() else t

# ── diagrams ──────────────────────────────────────────────────────────────────
def tikz_blocks(src):
    return [src[a:b] for a, b in env_spans(src, 'tikzpicture')]

def tikz_caption(src, n):
    a, b = env_spans(src, 'tikzpicture')[n - 1]
    m = re.match(r'\s*(?:\\end\{minipage\}\s*)?\\expfigcap\{', src[b:b + 200])
    if m:
        c, _ = braced(src, b + m.end() - 1)
        return c
    return None

def exp_newcommands(src):
    out = []
    for m in re.finditer(r'^\\newcommand\{(\\\w+)\}(\[\d\](\[[^\]]*\])?)?', src, re.M):
        body, e = braced(src, m.end())
        out.append((m.group(1), src[m.start():e]))
    return out

# ── the sheet ─────────────────────────────────────────────────────────────────
def sheet(unit, unit_dir, n, sol, height):
    key = '%s/%d' % (unit, n)
    cfg = LABS.get(key, {})
    src = open(os.path.join(unit_dir, 'exp%d.tex' % n)).read()
    title, lesson, renews = header(src)
    title = cfg.get('title', title)
    region = plan_region(src)

    eq = cfg.get('equipment')
    if eq is None and cfg.get('method') == 'workstations':
        eq = []
        for m in re.finditer(r'\\subsubsection\*\{Workstation (\w)[^}]*\}\s*\\textbf\{Materials:\}\s*(.*?)\\par', src, re.S):
            eq.append(r'\textbf{%s:} %s' % (m.group(1), re.sub(r'\s*\\textbullet\{\}\s*', ', ', m.group(2).strip())))
    if eq is None:
        eq = equipment_items(region)
    if not eq:
        raise SystemExit(key + ': no equipment found')
    eq = [cap(clean(e)) for e in eq]

    saf = cfg.get('safety')
    if saf is None:
        saf = safety_box(region)
    if saf is None:
        notes = safety_from_risks(region, sol, key)
        if notes:
            saf = '\\begin{itemize}[leftmargin=1.1em, itemsep=1pt, topsep=0pt]\n' + \
                  '\n'.join('  \\item ' + x for x in notes) + '\n\\end{itemize}'
    if not saf:
        raise SystemExit(key + ': no safety notes found')
    saf = clean(saf)

    mode = cfg.get('method')
    if isinstance(mode, list):      # a method written in config.py: [(heading, [steps], lead?)]
        parts = [(m[0], [m[2]] if len(m) > 2 else [],
                  '\\begin{enumerate}\n' + '\n'.join('  \\item ' + st for st in m[1]) + '\n\\end{enumerate}' if m[1] else None)
                 for m in mode]
    elif mode == 'workstations':
        parts = [(h, [], '\\begin{enumerate}\n' + '\n'.join('  \\item ' + s for s in steps) + '\n\\end{enumerate}')
                 for h, steps in FORCES1_METHOD]
    elif mode == 'checklist':
        chk = re.search(r'\\begin\{itemize\}[^\n]*\n((?:\s*\\item\[\\tickbox\].*\n)+)\\end\{itemize\}', src)
        k = src.index('Choose \\textbf{one} factor')
        sp = env_spans(src[k:], 'tabular')[0]
        tab = env_body(src[k:], 'tabular', sp)
        _, e = braced(tab, 0)
        fl = [re.sub(r'\\tickbox\\enspace\s*', '', c).strip() for c in re.split(r'&|\\\\(?:\[\d+pt\])?', tab[e:])]
        fl = [f for f in fl if f]
        task = re.search(r'\\task (Write your method as numbered steps\..*?)\\skr', src, re.S).group(1).strip()
        task = task.replace('Write your method as numbered steps.', '').strip()
        parts = [('Choose one factor to test', [], '\\begin{itemize}[leftmargin=1.2em, itemsep=0pt]\n' + '\n'.join('  \\item ' + f for f in fl) + '\n\\end{itemize}'),
                 ('Write your own method', ['Write your method as numbered steps, and have your teacher check it before you start. ' + task],
                  None),
                 ('Method checklist', [], '\\begin{multicols}{2}\\begin{itemize}[leftmargin=1.4em, itemsep=1pt, topsep=0pt]\n' + chk.group(1) + '\\end{itemize}\\end{multicols}')]
    else:
        parts = method_parts(region)
    if not parts or not any(p[2] for p in parts):
        raise SystemExit(key + ': no method found')

    # diagram(s)
    blocks = tikz_blocks(src)
    figs = []
    for spec in cfg.get('diagram', []):
        kind, val = spec[0], spec[1]
        capt = spec[2] if len(spec) > 2 else None
        if kind == 'tikz':
            body = blocks[val - 1]
            capt = capt or tikz_caption(src, val)
        elif kind == 'macro':
            body = '{\\renewenvironment{center}{}{}%s}' % val   # some unit macros centre themselves
        else:
            body = val
        figs.append((body, capt))
    if not figs:
        raise SystemExit(key + ': no diagram configured')

    L = []
    L.append('%% ── %s · %s %s ──' % (unit, 'experiment', n))
    reset = ('\\renewcommand{\\thesection}{\\arabic{section}}\\renewcommand{\\symid}{\\thesection}'
             '\\renewcommand{\\expword}{Experiment}\\renewcommand{\\expcaps}{EXPERIMENT}')
    L.append('\\setcounter{section}{%d}%s%s' % (n - 1, reset, renews))
    ln = lesson if lesson.strip().startswith('Lesson') else 'Lesson ' + lesson
    L.append('\\lsband{%s}{%s}\\label{lsA:%s-%d}' % (title, ln, unit, n))
    L.append('\\lshead{Apparatus}')
    cols = 2
    L.append('\\begin{multicols}{%d}\\raggedcolumns\\interlinepenalty=10000\\begin{itemize}[leftmargin=1.1em, itemsep=0pt, topsep=0pt]' % cols)
    L += ['  \\item ' + e for e in eq]
    L.append('\\end{itemize}\\end{multicols}')
    L.append('\\begin{infobox}{Safety}\\small\n%s\n\\end{infobox}' % saf)
    L.append('\\lshead{Set-up diagram}')
    if len(figs) == 1:
        L.append('\\lsdiagram{%s}{%%\n%s}{%s}' % (height, figs[0][0], clean(figs[0][1] or '')))
    else:
        ws = cfg.get('widths') or [0.98 / len(figs)] * len(figs)
        L.append('\\noindent' + '\\hfill'.join(
            '\\begin{minipage}[b]{%.3f\\linewidth}\\lsdiagram{%s}{%%\n%s}{%s}\\end{minipage}' % (w, height, b, clean(c or ''))
            for (b, c), w in zip(figs, ws)))
    L.append('\\lshead{Method}')
    L.append('\\begin{lsmethod}' + ('\\small' if cfg.get('compact') else ''))
    for head, leads, lst in parts:
        if head:
            L.append('\\lssub{%s}' % clean(head))
        for ld in leads:
            L.append(clean(ld) + '\\par')
        if lst:
            L.append(clean(lst))
    if cfg.get('method_cols'):
        i = L.index(next(x for x in L if x.startswith('\\begin{lsmethod}')))
        L.insert(i + 1, '\\begin{multicols}{2}\\raggedcolumns')
        L.append('\\end{multicols}')
    L.append('\\end{lsmethod}')
    L.append('\\label{lsZ:%s-%d}' % (unit, n))
    text = '\n'.join(L) + '\n'
    for old, new in cfg.get('replace', []):   # small wording changes; each must still match the booklet
        if old not in text:
            raise SystemExit('%s: replace text no longer in the sheet: %r' % (key, old))
        text = text.replace(old, new)
    return text

LAYER = r'''
% ══════════════════════════════════════════════════════════════════════════════
%  LAB SHEET LAYER (tools/lab-sheets/build.py)
% ══════════════════════════════════════════════════════════════════════════════
\usepackage{adjustbox}
\newcommand{\lshead}[1]{\par\vspace{2.2mm}{\headingfont\bfseries\large #1}\par\vspace{0.3mm}\noindent\rule{\linewidth}{0.6pt}\par\vspace{1mm}}
\newcommand{\lssub}[1]{\par\vspace{1.2mm}{\headingfont\bfseries\normalsize #1}\par\nobreak\vspace{0.3mm}}
% \lsdiagram{max height}{tikz}{caption}: up to 1.8 times its drawn size, then shrunk to fit
\newcommand{\lsdiagram}[3]{\par\begin{center}\begin{adjustbox}{scale=1.8, max width=0.94\linewidth, max totalheight=#1}#2\end{adjustbox}%
  \ifx\relax#3\relax\else\par\vspace{1.2mm}{\small\itshape\color{DarkGrey}#3\par}\fi\end{center}\vspace{-2mm}}
\newenvironment{lsmethod}{\setlist[enumerate]{itemsep=1.5pt, topsep=1pt, leftmargin=1.7em}\interlinepenalty=10000 \csname @beginparpenalty\endcsname=10000 }{}
\providecommand{\expword}{Experiment}\providecommand{\expcaps}{EXPERIMENT}\providecommand{\symid}{\thesection}
\newcounter{lsnum}
% \lsband{title}{lesson line}: a slimmer opener than the booklet's, same parts
\newcommand{\lsband}[2]{\clearpage\thispagestyle{opener}\refstepcounter{section}\stepcounter{lsnum}%
  \pdfbookmark[1]{\expword\ \thesection{} --- #1}{ls.\thelsnum}%
  \noindent\begin{minipage}[b]{\dimexpr\linewidth-30mm\relax}
    {\headingfont\bfseries\footnotesize\addfontfeatures{LetterSpace=14}\unitcaps\ \textbullet\ \expcaps\ \textbullet\ LAB SHEET}\par\vspace{1.5mm}
    \parbox[b]{13mm}{\headingfont\bfseries\fontsize{34}{34}\selectfont\thesection}%
    \parbox[b]{\dimexpr\linewidth-13mm\relax}{\headingfont\bfseries\fontsize{19}{22}\selectfont\RaggedRight #1}\par\vspace{1mm}
    {\headingfont\footnotesize #2}
  \end{minipage}\hfill
  \begin{minipage}[b]{28mm}\raggedleft\resizebox{!}{19mm}{\expsymbol{\symid}}\end{minipage}\par
  \vspace{1.5mm}\noindent\rule{\linewidth}{1.6pt}\par\vspace{0.5mm}}
\fancypagestyle{opener}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}%
  \fancyfoot[C]{\headingfont\footnotesize Year 7 Science \textbullet\ \unitname\ \textbullet\ Lab sheet}}
'''

def preamble_parts(unit_dir):
    s = open(os.path.join(unit_dir, 'assemble.py')).read()
    parts = eval(re.search(r'parts\s*=\s*(\[[^\]]*\])', s).group(1))
    out = []
    for p in parts:
        if p == 'front.tex':
            break
        if 'cover' in p:
            continue
        out.append(p)
    return out

def write_tex(unit, stem, exps, heights):
    unit_dir = os.path.join(Y7, unit, 'booklet')
    sol = solutions_rows(unit_dir)
    pre = ''.join(open(os.path.join(unit_dir, p)).read() for p in preamble_parts(unit_dir))
    pre = re.sub(r'pdftitle=\{[^}]*\}', 'pdftitle={%s --- Lab Sheets}' % stem.replace('_', ' '), pre)
    defs, seen = [], set()
    for n in exps:
        for name, d in exp_newcommands(open(os.path.join(unit_dir, 'exp%d.tex' % n)).read()):
            if name not in seen:
                seen.add(name); defs.append(d)
    body = [sheet(unit, unit_dir, n, sol, heights.get('%s-%d' % (unit, n), '9cm')) for n in exps]
    tex = ('%% GENERATED by tools/lab-sheets/build.py from this folder\'s exp*.tex --- do not edit.\n'
           '%% One A4 lab sheet per experiment. Rebuild: python3 tools/lab-sheets/build.py %s\n' % unit
           + pre + '\\providecommand{\\unitname}{%s}\\providecommand{\\unitcaps}{%s}\n' % (UNIT_NAMES[unit], UNIT_NAMES[unit].upper())
           + LAYER + open(os.path.join(HERE, 'diagrams.tex')).read() + '\n'
           + '\n'.join(defs) + '\n\\begin{document}\n'
           + '\\newgeometry{top=1.3cm, bottom=1.6cm, left=1.6cm, right=1.6cm, footskip=0.8cm}\n'
           + '\n'.join(body) + '\\end{document}\n')
    path = os.path.join(unit_dir, '%s_Lab_Sheets_Yr7.tex' % stem)
    open(path, 'w').write(tex)
    return path

def compile_unit(unit, stem):
    unit_dir = os.path.join(Y7, unit, 'booklet')
    job = '%s_Lab_Sheets_Yr7' % stem
    tmp = os.path.join(os.path.expanduser('~'), '.labsheets-build', unit)
    os.makedirs(tmp, exist_ok=True)
    subprocess.run(['rsync', '-a', '--delete', '--exclude=a5', '--exclude=a5-test', '--exclude=pages',
                    '--exclude=*-pages', '--exclude=archive', '--exclude=_to_delete',
                    '--exclude=/*.pdf', '--exclude=*.synctex.gz', unit_dir + '/', tmp + '/'], check=True)
    for _ in range(2):
        r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', job + '.tex'],
                           cwd=tmp, capture_output=True, text=True)
        if r.returncode != 0:
            log = open(os.path.join(tmp, job + '.log'), errors='replace').read()
            i = log.find('\n!')
            raise SystemExit('%s: xelatex failed\n%s' % (unit, log[i:i + 1500] if i >= 0 else log[-1500:]))
    aux = open(os.path.join(tmp, job + '.aux'), errors='replace').read()
    pages = {}
    for m in re.finditer(r'\\newlabel\{ls([AZ]):([^}]*)\}\{\{[^}]*\}\{(\d+)\}', aux):
        pages.setdefault(m.group(2), {})[m.group(1)] = int(m.group(3))
    return os.path.join(tmp, job + '.pdf'), pages

def build_unit(unit, stem, exps, tex_only=False):
    heights = {}
    for attempt in range(12):
        write_tex(unit, stem, exps, heights)
        if tex_only:
            return None
        pdf, pages = compile_unit(unit, stem)
        over = [k for k, v in pages.items() if v.get('A') != v.get('Z')]
        if not over:
            break
        stuck = []
        for k in over:
            h = float(heights.get(k, '9cm')[:-2]) - 0.75
            if h < 3.5:
                stuck.append(k)
            else:
                heights[k] = '%.2fcm' % h
        if stuck:
            FAILED.extend(stuck)
            print('  %s: DOES NOT FIT ONE PAGE even with a 3.5 cm diagram: %s' % (unit, ', '.join(stuck)))
            break
        print('  %s: shrinking diagrams for %s' % (unit, ', '.join(over)))
    n_pages = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    if n_pages != len(exps) and not FAILED:
        raise SystemExit('%s: %d pages for %d sheets' % (unit, n_pages, len(exps)))
    d = os.path.join(Y7, 'lab-sheets')
    os.makedirs(d, exist_ok=True)
    order = [u for u, _, _ in UNITS].index(unit) + 1
    out = os.path.join(d, '%d_%s_Lab_Sheets_Yr7.pdf' % (order, stem))
    shutil.copyfile(pdf, out)
    print('%-16s %d sheets  %s' % (unit, len(exps), os.path.relpath(out, ROOT)))
    return out

FAILED = []

def main(argv):
    tex_only = '--tex-only' in argv
    want = [a for a in argv if not a.startswith('--')]
    outs = []
    for unit, stem, exps in UNITS:
        if want and unit not in want:
            continue
        outs.append(build_unit(unit, stem, exps, tex_only))
    if not want and not tex_only:
        d = os.path.join(Y7, 'lab-sheets')
        os.makedirs(d, exist_ok=True)
        dest = os.path.join(d, 'Year7_Science_Lab_Sheets.pdf')
        subprocess.run(['pdfunite'] + outs + [dest], check=True)
        print('combined         %s' % os.path.relpath(dest, ROOT))
    if FAILED:
        raise SystemExit('Sheets longer than one page: ' + ', '.join(FAILED))

if __name__ == '__main__':
    main(sys.argv[1:])
