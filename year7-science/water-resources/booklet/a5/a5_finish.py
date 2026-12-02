"""Formatting rules for the A5 lesson and Advanced booklets (Dec 2026).

The same file sits in every unit's booklet/a5 folder. Each unit's make_a5.py
calls finish() on every book it writes, after the book is built, so the
masters and the shared helpers are never changed:

    from a5_finish import finish
    finish('Some_Book_Yr7_A5.tex', vocab=[...], layout=[...])

The rules (asked for after proofing printed Particle Model books):

  * A question (C1, Task 2.3, part (b), Q4.1 ...) is always on the same page
    as its writing box, and a task is on the same page as its table. TeX is
    told never to break between the end of a question and the box or table
    under it, so when they do not both fit it breaks before the question.
    Two boxes or tables in a row may still break between them.
  * I do worked examples and We do boxes never break across a page. One taller
    than a page has its writing boxes start smaller so it fits (fit=[(its
    first line, cm to take off)]).
  * Figure captions stay with their figures.
  * The glossary has rows about 1.8 cm high (room to write a definition),
    on as many pages as that takes; the row height is then set so the rows
    fill those pages exactly.
  * A key vocabulary table that would not fit under its lesson opener starts
    there anyway and carries on at the top of the next page (vocab=[(first
    word's label, rows on the first page)]), or, when it misses by one row,
    starts its rows a little lower so it fits (vocab=[(label, '1.3cm')]);
    page filling grows the rows again either way.
  * Page-by-page fixes found when the books were checked (layout=...): each
    is (what, old text, new text), and the old text must occur exactly once,
    so a change in the source stops the build instead of landing elsewhere.
    They move page breaks and box or column sizes only, never wording.
"""
import math, re, sys

BOXES = r'answerbox|workbox|linedbox|drawbox|abox|wbox|drawk|graphgrid'

KEEP = r"""
% ── Keep-together rules (A5 booklets, Dec 2026; added by a5_finish.py) ─────
% \abpar ends the paragraph before a writing box or table without letting it
% break across a page, and \abnb then forbids a page break before the box or
% table - unless the last thing set was itself a box, a table or a framed box
% (I do, We do, reading ...), so a question stays with its box and a task with
% its table, but two boxes in a row may still part. Every box and table starts
% with \abnext, so it gets both.
\newif\ifabboxlast
\AddToHook{para/begin}{\global\abboxlastfalse}
\newcommand{\abnb}{\ifvmode\ifabboxlast\else\nobreak\fi\fi}
\newcommand{\abpar}{\ifhmode\begingroup\interlinepenalty10000 \clubpenalty10000 \widowpenalty10000 \par\endgroup\fi\abnb}
\let\abnextplain\abnext
\renewcommand{\abnext}{\abpar\abnextplain\global\ablogpendingtrue}
% A box logs its page for fill_a5.py from inside itself (it used to log just
% after it, and a page break under the box could carry the log over).
\newif\ifablogpending
\let\ablogplain\ablog
\tcbset{every box/.append style={before upper={\ifablogpending\global\ablogpendingfalse\ablogplain\fi}}}
\renewcommand{\ablog}{\ifablogpending\global\ablogpendingfalse\ablogplain\fi\global\abboxlasttrue}
\AddToHook{env/ctab/end}{\global\ablogpendingfalse}
\AddToHook{env/ctab/after}{\global\abboxlasttrue}
% Notes box: fills whatever is left of the page (if worth it)
\providecommand{\notesfill}{\par
  \ifdim\dimexpr\pagegoal-\pagetotal\relax>3.2cm
    \vspace*{\fill}%
    \begin{tcolorbox}[enhanced, breakable=false, arc=1.2mm, colback=white, colframe=black!45,
      left=2mm, right=2mm, top=1mm, bottom=1mm, boxrule=0.8pt,
      height=\dimexpr\pagegoal-\pagetotal-1.0cm\relax]
      {\small\headingfont\color{black!60}Notes}
    \end{tcolorbox}%
  \fi}
\@for\abenv:=workedexbox,wedobox,idobox,youdobox,readingbox,keybox,countrybox,abovebox,infobox,scaffold,skillbox,yr7box,expheader,keepext\do{%
  \AddToHook{env/\abenv/after}{\global\abboxlasttrue}}
"""
BOXCALL = re.compile(r'\\(?:' + BOXES + r')\b|\\begin\{ctab\}')
GAPTOK = re.compile(r'(?:\\par\b|\\vspace\*?\{(?:[^{}]|\{[^{}]*\})*\}|(?<!\\)%[^\n]*\n|[ \t\n])\Z')
VSPACE = re.compile(r'\\vspace\*?\{(?:[^{}]|\{[^{}]*\})*\}')


def _gap_start(body, lo, j):
    """Start of the run of spaces, comments, \\par and \\vspace ending at j."""
    while True:
        g = GAPTOK.search(body, lo, j)
        if not g or g.end() != j or g.start() == j:
            return j
        j = g.start()


def _held(gap):
    """A gap rewritten so the paragraph before it cannot break or part from
    what follows (its \\vspace kept), or None if it needs no change."""
    if '\\par' in gap or '\\vspace' in gap or re.search(r'\n[ \t]*\n', gap):
        return '\\abpar' + ''.join(VSPACE.findall(gap)) + '\n'
    return None


def _sub(t, pattern, repl, what, at_least=1, flags=0):
    t2, n = re.subn(pattern, repl, t, flags=flags)
    if n < at_least:
        sys.exit('a5_finish: %s: found %d, expected at least %d' % (what, n, at_least))
    return t2


def keep_rules(t):
    """The keep-together rules above, applied to a whole book."""
    i = t.index('\n\\begin{document}')
    pre, body = t[:i], t[i:]
    # in the macros: a question's \par before its box becomes \abpar
    pre = re.sub(r'(#\d)\\par((?:[ \t\n]|%\n)*(?:\\vspace\{[^{}]*\}(?:[ \t\n]|%\n)*)?)(?=\\(?:' + BOXES + r')\{)',
                 r'\1\\abpar\2', pre)
    # a table's own space above it; a caption with its figure; Space's questions
    pre = pre.replace('\\newenvironment{ctab}{\\par\\smallskip\\begingroup', '\\newenvironment{ctab}{\\abpar\\smallskip\\begingroup')
    pre = pre.replace('\\newcommand{\\figcap}[2][]{%\n', '\\newcommand{\\figcap}[2][]{\\abpar%\n')
    pre = pre.replace('\\noindent #2\\par\\nobreak\\vspace{2pt}}', '\\noindent #2\\abpar\\vspace{2pt}}')
    # I do and We do boxes are never broken
    pre = _sub(pre, r'(\\(?:re)?newtcolorbox\{(?:workedexbox|idobox|wedobox)\}(?:\[[^]]*\])*\{wbbase, )breakable,',
               r'\1breakable=false,', 'I do / We do boxes')
    # write-in rows are 1.5 cm before page filling; \whbase lets one table start lower
    pre = pre.replace('\\newcommand{\\wh}{\\global\\advance\\wtrows1 \\rule[\\dimexpr-0.75cm-\\tbcur/2\\relax]{0pt}{\\dimexpr1.5cm+\\tbcur\\relax}}',
                      '\\newcommand{\\whbase}{1.5cm}\n\\newcommand{\\wh}{\\global\\advance\\wtrows1 \\rule[\\dimexpr-\\whbase/2-\\tbcur/2\\relax]{0pt}{\\dimexpr\\whbase+\\tbcur\\relax}}')
    pre += '\\makeatletter' + KEEP + '\\makeatother\n'
    # in the text: however the paragraph before a box or table was ended (\par,
    # a blank line, a \vspace gap), it now ends with \abpar; gaps keep their size
    # A figure set in a center environment just above a box or table goes with
    # it, and so does the question above the figure.
    edits = {}
    for m in BOXCALL.finditer(body):
        k = m.start()
        while True:
            j = _gap_start(body, max(0, k - 3000), k)
            h = _held(body[j:k])
            if h is not None:
                edits[j] = (k, h)
            if body[:j].endswith('\\end{center}'):
                e = j - len('\\end{center}')
                b = body.rindex('\\begin{center}', 0, e)
                if '\\begin{center}' in body[b + 1:e] or b < e - 1500:
                    break
                edits[e] = (e, '\\abpar')      # the figure itself cannot break from the table
                k = b
                continue
            break
    out, last = [], 0
    for j in sorted(edits):
        k, h = edits[j]
        if j < last:
            continue
        out.append(body[last:j] + h)
        last = k
    body = ''.join(out) + body[last:]
    return pre + body


def glossary(t, row_cm=1.8):
    """Glossary rows about row_cm high, on as many pages as that takes, then
    sized to fill those pages exactly (every row the same height)."""
    a = t.index('\\clearpage\\markboth{Glossary}')
    b = t.index('\\begin{longtable}', a)
    e = t.index('\\end{longtable}', b) + len('\\end{longtable}')
    spec = re.match(r'\\begin\{longtable\}\{\|>\{\\RaggedRight\}p\{(\d+)mm\}\|p\{(\d+)mm\}\|p\{\\dimexpr\\linewidth-(\d+)mm-6\\tabcolsep-4\\arrayrulewidth-1pt\\relax\}\|\}', t[b:])
    words = re.findall(r'^  (.+?) & \\pageref\{voc:([^}]+)\} & \\\\ \\hline$', t[b:e], re.M)
    if not spec or not words or len(words) != t[b:e].count('\\pageref{voc:'):
        sys.exit('a5_finish: could not read the glossary')
    w1, w2, w12 = spec.groups()
    N = len(words)
    # a first page holds 7 rows of 1.8 cm under the heading, later pages 9
    first, later = int(404.5 / (row_cm * 28.4528)), int(471.9 / (row_cm * 28.4528))
    P = 1 + max(0, math.ceil((N - first) / later))
    head = t[a:b].replace('\\renewcommand{\\arraystretch}{1.3}\n', '')
    g = [head.rstrip('\n'),
         '\\renewcommand{\\arraystretch}{1.3}',
         # every row the same height, the tallest with which all N rows fit on P
         # pages: the room under the heading on the first page, then whole pages
         # (less the repeated head row). G is a zero-width strut column.
         '\\expandafter\\ifx\\csname ifnowh\\endcsname\\relax\\expandafter\\newif\\csname ifnowh\\endcsname\\fi\\providecommand{\\hd}{\\global\\nowhtrue}',
         '\\newcolumntype{G}{@{}>{}c<{\\ifnowh\\else\\rule[-0.5\\glrow]{0pt}{\\glrow}\\fi\\global\\nowhfalse}@{\\hspace{\\tabcolsep}}}',
         '\\newcolumntype{Q}{|G>{\\RaggedRight}m{%smm}|m{%smm}|m{\\dimexpr\\linewidth-%smm-6\\tabcolsep-4\\arrayrulewidth-1pt\\relax}|}' % (w1, w2, w12),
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
    g += ['  & %s & \\pageref{voc:%s} & \\\\ \\hline' % w for w in words]
    g += ['\\end{longtable}']
    return t[:a] + '\n'.join(g) + t[e:], N, P


def split_vocab(t, slug, k):
    """Split the key vocabulary table whose first word is voc:slug after its
    first k rows; the rest start the next page under the same head row."""
    i = t.find('\\label{voc:%s}' % slug)
    if i < 0 or t.count('\\label{voc:%s}' % slug) != 1:
        sys.exit('a5_finish: vocabulary split: no single table for "%s"' % slug)
    a = t.rindex('\\begin{ctab}\n', 0, i)
    e = t.index('\\end{ctab}\n', i) + len('\\end{ctab}\n')
    lines = t[a:e].split('\n')
    assert lines[0] == '\\begin{ctab}' and lines[1].startswith('\\begin{tabular}') and '\\hd' in lines[2], lines[:3]
    assert lines[-3:] == ['\\end{tabular}', '\\end{ctab}', ''], lines[-3:]
    rows = lines[3:-3]
    if not 0 < k < len(rows):
        sys.exit('a5_finish: vocabulary split: "%s" has %d rows, cannot keep %d' % (slug, len(rows), k))
    part = lambda r: '\n'.join(lines[:3] + r + ['\\end{tabular}', '\\end{ctab}'])
    return t[:a] + part(rows[:k]) + '\n\\newpage\n' + part(rows[k:]) + '\n' + t[e:]


def shrink_vocab(t, slug, h):
    """Start the rows of the key vocabulary table whose first word is voc:slug
    at height h (page filling then grows them), so it fits under its opener."""
    i = t.find('\\label{voc:%s}' % slug)
    if i < 0 or t.count('\\label{voc:%s}' % slug) != 1 or '\\newcommand{\\whbase}' not in t:
        sys.exit('a5_finish: vocabulary rows: no single table for "%s"' % slug)
    a = t.rindex('\\begin{ctab}\n', 0, i) + len('\\begin{ctab}')
    return t[:a] + '\\renewcommand{\\whbase}{%s}' % h + t[a:]


FITBOX = re.compile(r'(\\(?:answerbox|workbox|linedbox|drawbox)\{|\\(?:abox|wbox)\{[^{}]*\}\{)([\d.]+)cm\}')


def fit_box(t, anchor, cm):
    """An I do / We do box taller than a page: its writing boxes start smaller,
    sharing out cm between them (by size, none below 1.2 cm), so the whole box
    fits on one page (under its heading, if it has one); page filling then
    grows them to fill it. Without a heading, a Notes box takes the room it
    leaves on the page before."""
    if t.count(anchor) != 1:
        sys.exit('a5_finish: fit: "%s" found %d times (want 1)' % (anchor[:50], t.count(anchor)))
    a = t.index(anchor)
    env = re.match(r'\\begin\{(\w+)\}', anchor).group(1)
    e = t.index('\\end{%s}' % env, a)
    seg = t[a:e]
    hs = [float(m.group(2)) for m in FITBOX.finditer(seg)]
    if not hs or sum(h - 1.2 for h in hs) < cm:
        sys.exit('a5_finish: fit: cannot take %.1f cm from the boxes in "%s"' % (cm, anchor[:50]))
    tot = sum(h - 1.2 for h in hs)
    seg = FITBOX.sub(lambda m: '%s%.1fcm}' % (m.group(1), math.floor((float(m.group(2)) - cm * (float(m.group(2)) - 1.2) / tot) * 10) / 10), seg)
    # a Notes box takes the room left on the page before, unless the box sits
    # under a heading (then the heading goes with it and the cm include its height)
    headed = re.search(r'\\subsection\*?\{[^{}]*\}(?:\\label\{[^{}]*\})?\s*\Z', t[:a])
    return t[:a] + ('' if headed else '\\notesfill\n') + seg + t[e:]


def finish(path, vocab=(), layout=(), fit=(), glossary_rows=1.8):
    t = open(path, encoding='utf-8').read()
    t = keep_rules(t)
    t, n, p = glossary(t, glossary_rows)
    for anchor, cm in fit:
        t = fit_box(t, anchor, cm)
    for slug, k in vocab:
        if isinstance(k, str):
            t = shrink_vocab(t, slug, k)
        else:
            t = split_vocab(t, slug, k)
    for what, old, new in layout:
        if t.count(old) != 1:
            sys.exit('a5_finish: layout fix "%s": its text is found %d times in %s (want 1)' % (what, t.count(old), path))
        t = t.replace(old, new)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
    return n, p
