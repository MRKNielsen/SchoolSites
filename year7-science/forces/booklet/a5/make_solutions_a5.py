#!/usr/bin/env python3
"""Build the red Solutions copy of a Forces A5 lesson or Advanced booklet.

    python3 year7-science/forces/booklet/a5/make_solutions_a5.py <answers file> [--tex-only]

e.g.
    python3 year7-science/forces/booklet/a5/make_solutions_a5.py year7-science/forces/booklet/a5/solutions-book1.py

The Forces booklets key every answer space (\\abox, \\wbox, \\rcqk, \\cell,
\\drawk, \\graphgrid; see the header of each booklet) and already know how to
print a model answer in red in each one: the teacher switch (\\teacheranswers,
\\defans, \\getans). tools/make_solutions.py, which finds spaces by the
question's wording, does not fit them, so the Forces A5 books keep this
script, as the S.S.S A5 books keep their make_solutions_a5.py.

The answers file is a Python file beside the student copy that defines:

  STUDENT  job name of the student copy, e.g. 'Forces_Lesson_Booklet_Yr7_A5_Book1'
  LABELS   [(old, new)]: one-off replacements that put "Solutions" on the
           cover and the inside cover (each `old` must occur exactly once)
  ANS      {key: answer}: one answer for every key in the student copy's .akp
           log. Writing boxes and cells take text; \\drawk and \\graphgrid
           keys take TikZ (x = y = 1 cm, origin at the bottom left of the
           box's interior; \\AW and \\AH are its width and height in cm)
  GLOSS    {word: meaning}: the glossary's "In my own words" column

The script writes <STUDENT>_Solutions.tex beside the student copy (the student
source with every \\defans in its preamble, red answers, "Solutions" on the
cover and a SOLUTIONS mark on every page) and builds the PDF (xelatex x3). It
reads the student page-fill file (.abx), so every box is the same size and on
the same page, and it stops if a key has no answer or an answer no key, if an
answer does not fit its box (ANSOVERFLOW) or if any key lands on a different
page from the student copy (the two .akp logs are compared). Build the student
copy first.
"""
import importlib.util, os, re, subprocess, sys

STAMP = r"""
% ══════════════════════════════════════════════════════════════════════════════
%  SOLUTIONS COPY (added by make_solutions_a5.py): every keyed answer space
%  printed in red by the booklet's own teacher switch; same boxes, same pages.
% ══════════════════════════════════════════════════════════════════════════════
\definecolor{AnsRed}{HTML}{D0021B}
\renewcommand{\anscolor}{\color{AnsRed}}
% a glossary answer: \footnotesize, centred on its row (the Forces glossary
% rows are slim), adding no height
\newcommand{\anscell}[1]{\leavevmode\smash{\raisebox{0.4pt}{\parbox{\linewidth}{\RaggedRight\hyphenpenalty10000 \exhyphenpenalty10000 \footnotesize\baselineskip9pt\color{AnsRed}\upshape #1}}}}
% "SOLUTIONS" in red at the top centre of every page after the cover
\newdimen\solmarkdrop
\AddToHook{shipout/foreground}{\ifnum\value{page}>1
  \solmarkdrop=\dimexpr1in+\voffset+\topmargin+\headheight-1pt\relax
  \ifdim\solmarkdrop>13mm \solmarkdrop=9mm \fi
  \put(0,0){\makebox[\paperwidth][c]{\raisebox{-\solmarkdrop}[0pt][0pt]{%
    \headingfont\footnotesize\bfseries\addfontfeatures{LetterSpace=10}\textcolor{AnsRed}{SOLUTIONS}}}}\fi}
"""


def die(msg):
    sys.exit('make_solutions_a5: ' + msg)


def one(s, sub, what):
    n = s.count(sub)
    if n != 1:
        die('%s %r found %d times (want 1)' % (what, sub, n))


def slug(w):
    return re.sub(r'[^a-z0-9]+', '-', w.lower()).strip('-')


def build_tex(A, here):
    student = A.STUDENT
    src = open(os.path.join(here, student + '.tex'), encoding='utf-8').read()
    keys = [l.split(' ')[0] for l in open(os.path.join(here, student + '.akp')).read().splitlines() if l.strip()]
    ans = dict(A.ANS)
    missing = [k for k in keys if not str(ans.get(k, '')).strip()]
    extra = [k for k in ans if k not in keys]
    if missing:
        die('%d keys have no answer, e.g. %s' % (len(missing), missing[:8]))
    if extra:
        die('%d answers have no key in the booklet, e.g. %s' % (len(extra), extra[:8]))
    m = re.search(r'(?m)^\\begin\{document\}', src)
    pre, body = src[:m.start()], src[m.start():]
    # the teacher switch, with every answer defined in place
    sw = '\\ifdefined\\teacheranswers \\teachertrue \\teacheranswers \\fi'
    one(pre, sw, 'teacher switch')
    defs = '\n'.join('\\defans{%s}{%s}' % (k, ans[k]) for k in keys)
    pre = pre.replace(sw, '\\teachertrue\n' + defs)
    # page-fill files keep the student copy's name
    one(pre, '\\providecommand\\abbase{\\jobname}', 'abbase')
    pre = pre.replace('\\providecommand\\abbase{\\jobname}', '\\providecommand\\abbase{%s}' % student)
    # the running head's "Teacher copy" gives way to the SOLUTIONS mark
    tc = '\\ifteacher\\textcolor{ScaffoldRed}{\\bfseries Teacher copy}\\ \\textbar{}\\ \\fi'
    one(pre, tc, 'teacher-copy head')
    pre = pre.replace(tc, '')
    # the student copy writes its page-fill log after every box and write-in
    # table; those \\write nodes stop TeX removing the glue before them, so
    # the Solutions copy writes them too (to the log, as \\abpos is not
    # opened), keeping every line where it is in the student copy
    for a, b in (('\\newcommand{\\ablog}{\\ifteacher\\else', '\\newcommand{\\ablog}{\\iftrue'),
                 ('\\ifteacher\\else\\ifnum\\wtrows>0', '\\iftrue\\ifnum\\wtrows>0')):
        one(pre, a, 'page-fill write')
        pre = pre.replace(a, b)
    for old, new in getattr(A, 'LABELS', []):
        if old in pre:
            one(pre, old, 'label'); pre = pre.replace(old, new)
        else:
            one(body, old, 'label'); body = body.replace(old, new)
    pre += STAMP
    # glossary: "In my own words"
    gl = dict(getattr(A, 'GLOSS', {}))
    rows = re.findall(r'(?m)^(\s*)(.+?) & \\pageref\{voc:([^}]*)\} & \\\\ \\hline', body)
    words = [r[1].strip() for r in rows]
    gm = [w for w in words if not gl.get(w)]
    gx = [w for w in gl if w not in words]
    if gm:
        die('%d glossary words have no meaning, e.g. %s' % (len(gm), gm[:8]))
    if gx:
        die('%d meanings have no glossary word, e.g. %s' % (len(gx), gx[:8]))
    for ind, w, s in rows:
        old = '%s%s & \\pageref{voc:%s} & \\\\ \\hline' % (ind, w, s)
        one(body, old, 'glossary row')
        body = body.replace(old, '%s%s & \\pageref{voc:%s} & \\anscell{%s} \\\\ \\hline' % (ind, w, s, gl[w.strip()]))
    out = student + '_Solutions'
    open(os.path.join(here, out + '.tex'), 'w', encoding='utf-8').write(pre + body)
    return len(keys), len(rows)


def build_pdf(A, here):
    student = A.STUDENT
    out = student + '_Solutions'
    for _ in range(3):
        r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', out + '.tex'],
                           cwd=here, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode:
            die('xelatex failed, see %s.log' % os.path.join(here, out))
    log = open(os.path.join(here, out + '.log'), encoding='utf-8', errors='replace').read()
    over = re.findall(r'ANSOVERFLOW (\S+)', log)
    if over:
        die('answers too long for their space: ' + ', '.join(sorted(set(over))))
    a = open(os.path.join(here, student + '.akp')).read().split('\n')
    b = open(os.path.join(here, out + '.akp')).read().split('\n')
    if a != b:
        diffs = [(x, y) for x, y in zip(a, b) if x != y][:5]
        die('a key is on a different page from the student copy (compare the .akp files): %r' % diffs)
    for ext in ('.aux', '.log', '.out', '.toc', '.synctex.gz', '.akp'):
        p = os.path.join(here, out + ext)
        if os.path.exists(p):
            os.remove(p)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 1:
        sys.exit(__doc__)
    path = os.path.abspath(args[0])
    spec = importlib.util.spec_from_file_location('answers', path)
    A = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(A)
    here = os.path.dirname(path)
    nkeys, ngloss = build_tex(A, here)
    if '--tex-only' in sys.argv:
        print('wrote %s_Solutions.tex - %d keys, %d glossary rows' % (A.STUDENT, nkeys, ngloss))
        sys.exit(0)
    build_pdf(A, here)
    print('wrote %s_Solutions.pdf - %d keys, %d glossary rows' % (A.STUDENT, nkeys, ngloss))
