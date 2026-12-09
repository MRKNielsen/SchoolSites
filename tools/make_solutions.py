#!/usr/bin/env python3
"""Build the red Solutions copy of a Year 7 Science booklet.

    python3 tools/make_solutions.py <answers file> [--tex-only]

e.g.
    python3 tools/make_solutions.py year7-science/science-skills/booklet/solutions-exp.py

The answers file sits beside its student booklet and names it (STUDENT). The
script writes <STUDENT>_Solutions.tex beside the student copy and builds the PDF
(xelatex x3). A Solutions copy is the student booklet with every writing space
filled in red: the question wording exists once, in the student booklet's own
sources, and the answers file only adds answers. It reads the STUDENT page-fill
file (.abx), so every box is the same size and on the same page as in the
student copy (checked against the student .abp after the build).

This generalises science-skills/booklet/a5/make_solutions_a5.py (the S.S.S A5
Solutions, Dec 2026) to every 2027 booklet: A4 experiment booklets as well as
A5 lesson and Advanced books, and drawing spaces and graph grids as well as
writing boxes and tables.

The answers file is a Python file that defines:

  STUDENT     job name of the student copy, e.g. 'Science_Skills_Experiment_Booklet_Yr7'
  LABELS      [(old, new)]: one-off replacements that put "Solutions" on the
              cover and the inside cover (each `old` must occur exactly once)
  BOXES       [(anchor, answer)]: \\setans{answer} goes in front of the first
              writing box at or after the anchor (\\answerbox, \\workbox,
              \\linedbox, \\rcq, \\rcqq and any EXTRA_BOX macros). A
              \\taskpair or \\ptpair holds two boxes: give [answer, answer].
  DRAWS       [(anchor, tikz)]: the answer drawn over the first \\drawbox or
              \\graphgrid at or after the anchor. TikZ, x = y = 1 cm, origin at
              the bottom left of the box's interior; \\AW and \\AH are the
              interior's width and height in cm. \\drawnote{text} writes a red
              note in the box; \\solred{...} sets red line styles for the
              unit's equipment macros (eq, eqlab, eqtext).
  ROWS        [(anchor, [cells])] or [(anchor, [cells], first)]: the table row
              (one source line) containing the anchor; its empty cells from
              column `first` (default 1, which skips a write-in table's S
              column) are filled left to right
  BLANK_ROWS  [(table anchor, first, wraps or None, [[cells], ...])]: fully
              blank rows of the table after the anchor, filled in order
  SEQ         [(old, [new, new, ...])]: successive occurrences of `old` (all of
              them) replaced in order, e.g. the "Title:" lines under drawings
  SUBS        [(old, new)]: any other one-off replacement (exactly once)
  ALLOW_BLANK [substring]: table lines allowed to keep an empty cell
  EXTRA_BOX   [macro]: more box-start macros, e.g. ['\\\\pq{']

Each anchor must occur exactly once, and the build stops if any writing space,
drawing space or table cell is left empty, so a reworded question shows up here
rather than as a missing or misplaced answer. An answer is written on the ruled
lines when it fits; otherwise it is set compactly in the box (the log notes
ANSCOMPACT), and ANSOVERFLOW means it does not fit at all (the build stops).

Cell helpers (for table answers): \\ans{...} (red, in the row), \\anstop{...}
and \\anstopc{...} (hang from the row's first line, adding no height) and
\\ansmid{...} (small, centred on the row, adding no height: glossary rows).
"""
import importlib.util, os, re, subprocess, sys

BOX_MACROS = ['\\answerbox{', '\\workbox{', '\\linedbox{', '\\rcq{', '\\rcqq{']
# macros that hold two writing boxes (the A5 books' full-width pairs)
PAIR_MACROS = ['\\taskpair{', '\\ptpair{']
DRAW_MACROS = ['\\drawbox{', '\\graphgrid{']

PREAMBLE = r"""
% ══════════════════════════════════════════════════════════════════════════════
%  SOLUTIONS COPY (added by tools/make_solutions.py): answers in red, written on
%  the ruled lines of each box; same boxes, same pages as the student copy.
% ══════════════════════════════════════════════════════════════════════════════
\definecolor{AnsRed}{HTML}{D0021B}
\newcommand{\ans}[1]{\leavevmode\hyphenpenalty10000 \exhyphenpenalty10000 \color{AnsRed}\upshape #1}
\newcommand{\anstop}[1]{\leavevmode\smash{\parbox[t]{\linewidth}{\RaggedRight\hyphenpenalty10000 \exhyphenpenalty10000 \scriptsize\color{AnsRed}\upshape #1}}}
\newcommand{\ansmid}[1]{\leavevmode\smash{\raisebox{-1.6pt}{\parbox{\linewidth}{\RaggedRight\hyphenpenalty10000 \exhyphenpenalty10000 \scriptsize\baselineskip7.4pt\color{AnsRed}\upshape #1}}}}
\newcommand{\anstopc}[1]{\leavevmode\smash{\parbox[t]{\linewidth}{\Centering\hyphenpenalty10000 \exhyphenpenalty10000 \scriptsize\color{AnsRed}\upshape #1}}}
\makeatletter
% answers queue up (a \taskpair or \ptpair takes two); each box takes the next
% (each answer is wrapped in \ans@item, so popping one never strips the
% braces from the next)
\gdef\ans@q{}
\let\ans@item\@gobble
\newcommand{\setans}[1]{\g@addto@macro\ans@q{\ans@item{#1}}}
\def\ans@pop\ans@item#1#2\@nil{\def\ans@text{#1}\gdef\ans@q{#2}}
\newsavebox\ans@b
\newcount\ans@n
\newlength\ans@W
\newif\ifans@lines
\newif\ifans@plain
\newcommand{\ans@set}[2]{\setbox\ans@b\vtop{\color@begingroup\hsize\ans@W \linewidth\hsize
  \parindent0pt \parskip0pt \RaggedRight \hyphenpenalty10000 \exhyphenpenalty10000 #1\baselineskip#2\relax
  \ifans@lines\lineskiplimit-\maxdimen\lineskip0pt\fi
  \leavevmode\color{AnsRed}\ans@text\par\color@endgroup}%
  \global\ans@n=\numexpr(\dimexpr\dp\ans@b-1.5pt\relax)/\dimexpr#2\relax+1\relax}
\renewcommand{\linedbox}[1]{%
  \abnext
  \setlength\lbH{\dimexpr\abh{#1}-2pt\relax}%
  \lbN=\numexpr(\dimexpr\lbH-6mm-\thirdrow/2\relax)/\thirdrow\relax
  \ifnum\lbN<1 \lbN=1 \fi
  \setlength\lbO{\dimexpr(\lbH-\lbN\thirdrow)/2\relax}%
  \ifx\ans@q\@empty
    \PackageWarningNoLine{solutions}{ANSMISSING box \theabox\space on page \thepage}\def\ans@text{}%
  \else\expandafter\ans@pop\ans@q\@nil\fi
  \setlength\ans@W{\dimexpr\linewidth-2pt-12mm\relax}% 4 mm in from each side of the interior
  \ifans@plain
    \ans@linesfalse
    \ans@set{\normalsize}{\normalbaselineskip}%
    \ifdim\dimexpr\ht\ans@b+\dp\ans@b\relax>\dimexpr\lbH-5mm\relax
      \ans@set{\small}{13pt}\fi
    \ifdim\dimexpr\ht\ans@b+\dp\ans@b\relax>\dimexpr\lbH-5mm\relax
      \ans@set{\footnotesize}{11pt}\fi
    \ifdim\dimexpr\ht\ans@b+\dp\ans@b\relax>\dimexpr\lbH-4mm\relax
      \PackageWarningNoLine{solutions}{ANSOVERFLOW box \theabox\space on page \thepage}\fi
  \else
  \ans@linestrue
  \ans@set{\normalsize}{\thirdrow}%
  \ifnum\ans@n>\lbN \ans@set{\small}{\thirdrow}\fi
  \ifnum\ans@n>\lbN
    \ans@linesfalse
    \ans@set{\small}{13pt}%
    \ifdim\dimexpr\ht\ans@b+\dp\ans@b\relax>\dimexpr\lbH-4mm\relax \ans@set{\footnotesize}{11pt}\fi
    \ifdim\dimexpr\ht\ans@b+\dp\ans@b\relax>\dimexpr\lbH-4mm\relax \ans@set{\scriptsize}{9pt}\fi
    \ifdim\dimexpr\ht\ans@b+\dp\ans@b\relax>\dimexpr\lbH-2mm\relax
      \PackageWarningNoLine{solutions}{ANSOVERFLOW box \theabox\space on page \thepage}\fi
    \PackageWarningNoLine{solutions}{ANSCOMPACT box \theabox\space on page \thepage}%
  \fi\fi
  \begin{tcolorbox}[enhanced, breakable=false, arc=2mm, colback=Paper, colframe=Line,
    left=2mm, right=2mm, top=1mm, bottom=1mm, boxrule=1pt, height=\abh{#1},
    underlay={\ifans@lines\begin{tcbclipinterior}
      \foreach \i in {1,...,\the\lbN}{
        \draw[thirddot] ([xshift=3mm,yshift=-\lbO-(\i-1)*\thirdrow]interior.north west) -- ([xshift=-3mm,yshift=-\lbO-(\i-1)*\thirdrow]interior.north east);
        \draw[thirddot] ([xshift=3mm,yshift=-\lbO-(\i-1)*\thirdrow-\thirdrow/3]interior.north west) -- ([xshift=-3mm,yshift=-\lbO-(\i-1)*\thirdrow-\thirdrow/3]interior.north east);
        \draw[thirdsolid] ([xshift=3mm,yshift=-\lbO-(\i-1)*\thirdrow-2*\thirdrow/3]interior.north west) -- ([xshift=-3mm,yshift=-\lbO-(\i-1)*\thirdrow-2*\thirdrow/3]interior.north east);}
      \draw[thirddot] ([xshift=3mm,yshift=-\lbO-\lbN\thirdrow]interior.north west) -- ([xshift=-3mm,yshift=-\lbO-\lbN\thirdrow]interior.north east);
    \end{tcbclipinterior}\fi},
    overlay={\ifans@lines
        \node[anchor=base west, inner sep=0pt] at ([xshift=4mm,yshift=-\lbO-2*\thirdrow/3+0.7pt]interior.north west) {\usebox\ans@b};
      \else\ifans@plain
        \node[anchor=north west, inner sep=0pt] at ([xshift=4mm,yshift=-2.5mm]interior.north west) {\usebox\ans@b};
      \else
        \node[anchor=west, inner sep=0pt] at ([xshift=4mm]interior.west) {\usebox\ans@b};
      \fi\fi}]
  \end{tcolorbox}\ablog%
}
\let\answerbox\linedbox
\renewcommand{\workbox}[1]{\ans@plaintrue\linedbox{#1}\ans@plainfalse}
% Drawing spaces and graph grids: the answer is TikZ drawn over the box,
% x = y = 1 cm from the bottom left of the interior; \AW, \AH = its size in cm.
\newcommand{\setdraw}[1]{\gdef\sol@nextdraw{#1}}
\newcommand{\sol@takedraw}{%
  \ifx\sol@nextdraw\@undefined
    \PackageWarningNoLine{solutions}{DRAWMISSING on page \thepage}\def\sol@draw{}%
  \else\let\sol@draw\sol@nextdraw\global\let\sol@nextdraw\@undefined\fi}
\newcommand{\sol@drawover}{\begin{scope}[shift={(interior.south west)}, x=1cm, y=1cm]%
  \pgfpointdiff{\pgfpointanchor{interior}{south west}}{\pgfpointanchor{interior}{north east}}%
  \pgfmathsetmacro{\AW}{\pgf@x/28.45274}\pgfmathsetmacro{\AH}{\pgf@y/28.45274}%
  \sol@draw\end{scope}}
\newcommand{\drawnote}[2][\small]{\node[anchor=north west, inner sep=0pt, text=AnsRed, font=#1,
  align=left, text width=\dimexpr\AW cm-8mm\relax] at (0.4,{\AH-0.4}) {#2};}
\newcommand{\solred}{\tikzset{eq/.append style={draw=AnsRed}, eqlab/.append style={draw=AnsRed},
  eqtext/.append style={text=AnsRed}}}
\makeatother
% "SOLUTIONS" in red at the top centre of every page after the cover: level
% with the running head, or 9 mm from the top where the head sits lower (A5),
% so a long running head never runs into it
\newdimen\solmarkdrop
\AddToHook{shipout/foreground}{\ifnum\value{page}>1
  \solmarkdrop=\dimexpr1in+\voffset+\topmargin+\headheight-1pt\relax
  \ifdim\solmarkdrop>13mm \solmarkdrop=9mm \fi
  \put(0,0){\makebox[\paperwidth][c]{\raisebox{-\solmarkdrop}[0pt][0pt]{%
    \headingfont\footnotesize\bfseries\addfontfeatures{LetterSpace=10}\textcolor{AnsRed}{SOLUTIONS}}}}\fi}
"""


def die(msg):
    sys.exit('make_solutions: ' + msg)


def one(s, sub, what):
    n = s.count(sub)
    if n != 1:
        die('%s %r found %d times (want 1)' % (what, sub, n))
    return s.index(sub)


def fill_row(line, cells, where, first=1, wraps=None):
    """Fill the empty cells (from column `first`) of one table row, left to right."""
    head, sep, tail = line.partition('\\\\')
    parts = head.split('&')
    blanks = [i for i in range(first, len(parts)) if parts[i].strip() == '']
    if len(blanks) != len(cells):
        die('%s: %d empty cells, %d answers\n  %s' % (where, len(blanks), len(cells), line))
    for i, c in zip(blanks, cells):
        w = wraps[i - first] if wraps else 'ans'
        parts[i] = ' \\%s{%s} ' % (w, c)
    return '&'.join(parts) + sep + tail


def patch_def(pre, macro, what):
    """Add the drawing overlay to a \\drawbox / \\graphgrid definition (if any)."""
    m = re.search(r'\\(?:re)?newcommand\{\\%s\}' % macro, pre)
    if not m:
        return pre
    i = pre.index('\\begin{tcolorbox}[', m.end())
    j = i + len('\\begin{tcolorbox}[')
    opts = 'overlay={\\sol@drawover}, '
    if 'enhanced' not in pre[j:j + 200].split(']')[0]:
        opts = 'enhanced, ' + opts
    pre = pre[:i] + '\\sol@takedraw' + pre[i:j] + opts + pre[j:]
    return pre


def next_at(body, start, macros):
    hits = [i for i in (body.find(m, start) for m in macros) if i >= 0]
    return min(hits) if hits else -1


def build_tex(A, here):
    student = A.STUDENT
    out = student + '_Solutions'
    src = open(os.path.join(here, student + '.tex'), encoding='utf-8').read()
    m = re.search(r'(?m)^\\begin\{document\}', src)
    pre, body = src[:m.start()], src[m.start():]
    boxes = BOX_MACROS + PAIR_MACROS + list(getattr(A, 'EXTRA_BOX', []))

    # page fill: read the student layout
    if '\\InputIfFileExists{\\jobname.abx}{}{}' in pre:
        pre = pre.replace('\\InputIfFileExists{\\jobname.abx}{}{}',
                          '\\InputIfFileExists{%s.abx}{}{}' % student)
    elif student + '.abx' not in pre:
        die('no page-fill input found in the preamble')
    for old, new in getattr(A, 'LABELS', []):
        if old in pre:
            one(pre, old, 'label'); pre = pre.replace(old, new)
        else:
            one(body, old, 'label'); body = body.replace(old, new)
    pre += PREAMBLE
    # the drawing overlay goes into copies of the student's own \drawbox and
    # \graphgrid, redefined after the preamble
    tail = ''
    for mac in ('drawbox', 'graphgrid'):
        defs = list(re.finditer(r'\\(re)?newcommand\{\\%s\}' % mac, src[:m.start()]))
        if not defs:
            continue
        d = defs[-1]
        # take the definition text up to the matching close of \end{tcolorbox}...}
        k = src.index('\\end{tcolorbox}', d.end())
        k = src.index('}', k + len('\\end{tcolorbox}'))
        # extend to the end of that line
        k = src.index('\n', k)
        text = src[d.start():k]
        text = re.sub(r'^\\(re)?newcommand', r'\\renewcommand', text)
        tail += patch_def(text, mac, mac) + '\n'
    pre += '\\makeatletter\n' + tail + '\\makeatother\n'

    # every substitution first (they can carry anchors' surroundings)
    for old, new in getattr(A, 'SUBS', []):
        one(body, old, 'sub'); body = body.replace(old, new)
    for old, news in getattr(A, 'SEQ', []):
        n = body.count(old)
        if n != len(news):
            die('SEQ %r found %d times, %d replacements' % (old, n, len(news)))
        for new in news:
            body = body.replace(old, new, 1)

    # writing boxes and drawings: insert \setans / \setdraw before each target
    inserts = []
    for anchor, answer in getattr(A, 'BOXES', []):
        a = one(body, anchor, 'box anchor')
        b = next_at(body, a, boxes)
        if b < 0:
            die('no box after %r' % anchor)
        if isinstance(answer, (list, tuple)):
            if body.startswith(tuple(PAIR_MACROS), b) != (len(answer) == 2):
                die('a pair of answers must lead to a \\taskpair or \\ptpair, and only there: %r' % anchor)
            t = ''.join('\\setans{%s}' % x for x in answer)
        else:
            if body.startswith(tuple(PAIR_MACROS), b):
                die('%r leads to a pair of boxes: give two answers' % anchor)
            t = '\\setans{%s}' % answer
        inserts.append((b, t, anchor))
    for anchor, tikz in getattr(A, 'DRAWS', []):
        a = one(body, anchor, 'draw anchor')
        b = next_at(body, a, DRAW_MACROS)
        if b < 0:
            die('no drawing space after %r' % anchor)
        inserts.append((b, '\\setdraw{%s}' % tikz, anchor))
    seen = {}
    for b, t, anchor in inserts:
        kind = t[:7]
        if (b, kind) in seen:
            die('two answers point at the same space: %r and %r' % (seen[(b, kind)], anchor))
        seen[(b, kind)] = anchor
    for b, t, _ in sorted(inserts, key=lambda x: x[0], reverse=True):
        body = body[:b] + t + body[b:]

    # write-in table rows
    lines = body.split('\n')
    for row in getattr(A, 'ROWS', []):
        anchor, cells = row[0], row[1]
        first = row[2] if len(row) > 2 else 1
        hits = [k for k, l in enumerate(lines) if anchor in l]
        if len(hits) != 1:
            die('row anchor %r found %d times' % (anchor, len(hits)))
        lines[hits[0]] = fill_row(lines[hits[0]], cells, anchor, first)
    body = '\n'.join(lines)
    for anchor, first, wraps, rows in getattr(A, 'BLANK_ROWS', []):
        a = one(body, anchor, 'table anchor')
        e = body.index('\\end{tabular}', a)
        tab = body[a:e].split('\n')
        k = 0
        for j, l in enumerate(tab):
            if '&' in l and re.search(r'\\\\(\[[^]]*\])?\s*\\hline\s*$', l) \
                    and all(c.strip() == '' for c in l.partition('\\\\')[0].split('&')):
                if k >= len(rows):
                    die('more blank rows than answers after %r' % anchor)
                tab[j] = fill_row(l, rows[k], anchor, first, wraps); k += 1
        if k != len(rows):
            die('%d blank rows, %d answers after %r' % (k, len(rows), anchor))
        body = body[:a] + '\n'.join(tab) + body[e:]

    # nothing left empty
    nbox = sum(body.count(mac) * (2 if mac in PAIR_MACROS else 1) for mac in boxes)
    nset = body.count('\\setans{')
    if nbox != nset:
        # name the first box with no answer in front of it
        pat = '|'.join(re.escape(x) for x in boxes)
        for mt in re.finditer(pat, body):
            if not re.search(r'\\setans\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}$', body[:mt.start()]):
                ctx = re.sub(r'\s+', ' ', body[max(0, mt.start() - 220):mt.start()])
                die('%d writing boxes, %d answers; first unanswered box follows:\n  ...%s' % (nbox, nset, ctx))
        die('%d writing boxes, %d answers' % (nbox, nset))
    ndraw = sum(body.count(mac) for mac in DRAW_MACROS)
    nsetd = body.count('\\setdraw{')
    if ndraw != nsetd:
        die('%d drawing spaces, %d drawn answers' % (ndraw, nsetd))
    allow = list(getattr(A, 'ALLOW_BLANK', []))
    for l in body.split('\n'):
        if '&' in l and re.search(r'\\\\(\[[^]]*\])?\s*\\hline\s*$', l) and '\\hd' not in l \
                and '\\hyperlink' not in l and not any(x in l for x in allow):
            cells = l.partition('\\\\')[0].split('&')
            if any(c.strip() == '' for c in cells[1:]):
                die('empty table cell left:\n  ' + l)
    open(os.path.join(here, out + '.tex'), 'w', encoding='utf-8').write(pre + body)
    return nbox, ndraw


def xelatex(job, cwd, n=3):
    for _ in range(n):
        r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', job + '.tex'],
                           cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode:
            die('xelatex failed, see %s.log' % os.path.join(cwd, job))


def build_pdf(A, here):
    student = A.STUDENT
    out = student + '_Solutions'
    xelatex(out, here)
    log = open(os.path.join(here, out + '.log'), encoding='utf-8', errors='replace').read()
    for tag in ('ANSMISSING', 'ANSOVERFLOW', 'DRAWMISSING'):
        if tag in log:
            die('%s in %s.log:\n  ' % (tag, out) + '\n  '.join(
                l for l in log.split('\n') if tag in l))
    compact = re.findall(r'ANSCOMPACT box (\d+) on page (\d+)', log)
    a = open(os.path.join(here, student + '.abp')).read().split('\n')
    b = open(os.path.join(here, out + '.abp')).read().split('\n')
    if a != b:
        diffs = [(x, y) for x, y in zip(a, b) if x != y][:5]
        die('a box is on a different page from the student copy (compare the .abp files): %r' % diffs)
    for ext in ('.aux', '.log', '.out', '.toc', '.synctex.gz'):
        p = os.path.join(here, out + ext)
        if os.path.exists(p):
            os.remove(p)
    os.remove(os.path.join(here, out + '.abp'))
    return compact


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 1:
        sys.exit(__doc__)
    path = os.path.abspath(args[0])
    spec = importlib.util.spec_from_file_location('answers', path)
    A = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(A)
    here = os.path.dirname(path)
    nbox, ndraw = build_tex(A, here)
    if '--tex-only' in sys.argv:
        print('wrote %s_Solutions.tex - %d boxes, %d drawings' % (A.STUDENT, nbox, ndraw))
        sys.exit(0)
    compact = build_pdf(A, here)
    print('wrote %s_Solutions.pdf - %d boxes, %d drawings, %d table rows' % (
        A.STUDENT, nbox, ndraw,
        len(getattr(A, 'ROWS', [])) + sum(len(r) for *_, r in getattr(A, 'BLANK_ROWS', []))))
    if compact:
        print('  set compactly (too long for the ruled lines):',
              ', '.join('box %s p.%s' % c for c in sorted(set(compact), key=lambda c: int(c[0]))))
