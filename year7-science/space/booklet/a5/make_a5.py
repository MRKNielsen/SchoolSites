#!/usr/bin/env python3
"""Build the 2027 A5 Space lesson books (two at-level books and Advanced Space).

    cd year7-science/space/booklet/a5
    python3 make_a5.py                 # writes the three .tex files below
    python3 fill_a5.py Space_Lesson_Booklet_Yr7_A5_Book1   (and _Book2, Advanced_Space_Yr7_A5)

Rewritten in the 2027 lesson shape (Kodie, 8 Dec 2026), like Ecosystems: the
lessons are in space-lessons-1.tex (Lessons 1-4) and space-lessons-2.tex
(Lessons 5-7), each with key vocabulary and Parts A-D. Their content is the A4
unit booklet's (../Space_Unit_Booklet_Yr7_8.tex, not read or changed),
restructured, with every I do followed by a We do. Lesson 6 is trimmed to one
period. Part D of each lesson moves to Advanced Space (adv-space.tex), whose
Topics 3-5 are taught as Lessons 8-10 and Topic 6 is the rest of the old
Lesson 10. The two labs share Lessons 2 and 5 and are in the Experiment
Booklet. Until Dec 2026 this script generated one at-level book straight
from the A4 master; that version is in git history.

The preamble is the Particle Model lesson booklet's, so every Year 7 lesson
book shares one set of macros, and a5-style.tex is the shared 2027 A5 style.
The cover art is covers/earth-solar-system.jpg.
"""
from a5_fullwidth import full_width
from a5_levels import split_levels, build_advanced
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
MASTER = os.path.join(HERE, '..', '..', '..', 'particle-model', 'booklet', 'Particle_Model_Lesson_Booklet_Yr7.tex')
OUT = os.path.join(HERE, 'Space_Lesson_Booklet_Yr7_A5_Book%d.tex')
TITLES = {1: 'Earth, Moon and Sun', 2: 'Day, Night and Seasons', 3: 'The Moon: Phases and Tides',
          4: 'Reading the Rocks (optional)', 5: 'Our Solar System', 6: 'Space Technology and Sustainability',
          7: 'Aboriginal and Torres Strait Islander Astronomy'}
LABS = {2: 'The Angle of Sunlight', 5: 'Impact Craters'}
ADV = 'Advanced Space'
OUT_ADV = os.path.join(HERE, 'Advanced_Space_Yr7_A5.tex')
BOOKS_LINE = 'Two lesson books. The two experiments share Lessons 2 and 5 and are in the \\textbf{Experiment Booklet}.'
# Advanced topics: (title, at-level lessons it deepens); one book
TOPICS = {1: ('The Moon Up Close', '1--4'), 2: ("Earth's Shield and Crowded Orbits", '1, 6'),
          3: ('The Search for Life', '8'), 4: ('Gravity and Orbits', '9'),
          5: ('Stars and Galaxies', '10'), 6: ('Light from Space', '10')}
ADV_BOOKS = {1: [1, 2, 3, 4, 5, 6]}
BOOKS = {1: ([1, 2, 3, 4], 'space-lessons-1.tex', 'Lessons 1--4 \\textbullet\\ Earth, Moon and Sun'),
         2: ([5, 6, 7], 'space-lessons-2.tex', 'Lessons 5--7 \\textbullet\\ The solar system and beyond')}

# What the Space lessons draw with, beyond the Particle Model macros.
EXTRA = r"""
\usetikzlibrary{arrows.meta, calc}
% Moon phases (from the A4 master), in ink.
\colorlet{moonshadow}{black!80}\colorlet{moonlit}{white}\colorlet{moonink}{Ink}
\newcommand{\moonR}{0.55}
\newcommand{\moonGap}{1.45}
\newcommand{\moonphase}[4]{%
  \begin{scope}[shift={(#1*\moonGap,0)}]
    \fill[moonshadow] (0,0) circle[radius=\moonR cm];
    \begin{scope}[xscale=#2]
      \fill[moonlit] (0,\moonR) arc[start angle=90, end angle=-90, radius=\moonR cm]
        arc[start angle=-90, end angle=90, x radius=#3*\moonR cm, y radius=\moonR cm] -- cycle;
    \end{scope}
    \draw[moonshadow, line width=0.4pt] (0,0) circle[radius=\moonR cm];
    \node[moonink, font=\scriptsize, align=center, anchor=north] at (0,-\moonR-0.14) {#4};
  \end{scope}}
"""

pre = open(MASTER, encoding='utf-8').read().split('\n\\begin{document}', 1)[0]
pre = pre.replace('\\documentclass[11pt,a4paper]{article}',
    '\\documentclass[11pt,a5paper,twoside]{article}\n\\newcommand{\\wrcoverfile}{../../../covers/earth-solar-system.jpg}'
    '\\newcommand{\\unitname}{Space}\\newcommand{\\unitcaps}{SPACE}')
pre, n = re.subn(r'\\usepackage\[a4paper[^\]]*\]\{geometry\}',
    r'\\usepackage[a5paper, inner=17mm, outer=13mm, top=12mm, bottom=10mm, headheight=14pt, headsep=3.5mm, footskip=5mm]{geometry}', pre)
assert n == 1
pre = pre.replace('Path=./fonts/', 'Path=../fonts/')
pre = pre.replace('{The Particle Model — Lesson Booklet}', '{Space — Lesson Booklet}')
pre = pre.replace('\\usepackage{longtable}', '\\usepackage{longtable}\n\\usepackage{graphicx}\n\\usepackage{pifont}')
pre = pre[:pre.index('% ══════════════════════════════════════════════════════════════════════════════\n%  SHARED DIAGRAMS')] + '\\usetikzlibrary{patterns}\n' + EXTRA
style = open(os.path.join(HERE, 'a5-style.tex'), encoding='utf-8').read() + open(os.path.join(HERE, '..', 'exp-cover.tex'), encoding='utf-8').read()
style = style.replace('{The Particle Model}', '{Space}').replace('{THE PARTICLE MODEL}', '{SPACE}')
FIT = lambda t: t.replace('\\begin{tikzpicture}', '\\begin{fitbox}\\begin{tikzpicture}').replace('\\end{tikzpicture}', '\\end{tikzpicture}\\end{fitbox}')


def build(book, lessons, src, rng):
    body = FIT(open(os.path.join(HERE, src), encoding='utf-8').read())
    # glossary from the key vocabulary tables
    words = []
    def lab(m):
        w = m.group(2); slug = re.sub(r'[^a-z0-9]+', '-', w.lower()).strip('-')
        if any(s == slug for _, s in words):
            return m.group(0)
        words.append((w, slug))
        return m.group(1) + '\\label{voc:%s}' % slug + m.group(3)
    parts = body.split('\\vocabhead')
    for i in range(1, len(parts)):
        e = parts[i].find('\\end{ctab}')
        parts[i] = re.sub(r'(\\textbf\{([^}\\]+)\})(\}?\s*&)', lab, parts[i][:e]) + parts[i][e:]
    body = '\\vocabhead'.join(parts)
    found = [int(x) for x in re.findall(r'\\label\{sec:(\d+)\}', body)]
    assert found == lessons, (book, found)

    gloss = ['\\clearpage\\markboth{Glossary}{Glossary}\\hypertarget{glossary}{}\\pdfbookmark[1]{Glossary}{glossarybm}',
             '{\\headingfont\\bfseries\\LARGE Glossary}\\label{sec:glossary}\\par\\vspace{1mm}\\noindent\\rule{\\linewidth}{0.6pt}\\par',
             '{\\small Every key word in this booklet and the page it is introduced on.}\\par\\smallskip',
             '\\renewcommand{\\arraystretch}{1.3}',
             '\\begin{longtable}{|>{\\RaggedRight}p{34mm}|p{9mm}|p{\\dimexpr\\linewidth-43mm-6\\tabcolsep-4\\arrayrulewidth-1pt\\relax}|}',
             '\\hline \\rule{0pt}{4mm}\\headingfont\\bfseries Word & \\headingfont\\bfseries Page & \\headingfont\\bfseries In my own words \\\\ \\hline \\endhead']
    for w, s in sorted(words, key=lambda x: x[0].lower()):
        gloss.append('  %s & \\pageref{voc:%s} & \\\\ \\hline' % (w, s))
    gloss += ['\\end{longtable}', '\\padtofour']

    rows = []
    for n in range(1, 8):
        lab_ = (' \\newline{\\footnotesize\\itshape + Experiment: %s (Experiment Booklet)}' % LABS[n]) if n in LABS else ''
        if n in lessons:
            rows.append('  %d & \\hyperlink{lesson.%d.1}{%s}%s & \\hyperlink{lesson.%d.1}{p.\\ \\pageref{sec:%d}} \\\\ \\hline' % (n, n, TITLES[n], lab_, n, n))
        else:
            other = [b for b, v in BOOKS.items() if n in v[0]][0]
            rows.append('  %d & \\textit{%s}%s & Book %d \\\\ \\hline' % (n, TITLES[n], lab_, other))
    rows.append('  8--10 & \\textit{The search for life; gravity and orbits; stars and galaxies} & Advanced Space \\\\ \\hline')
    front = open(os.path.join(HERE, 'a5-front.tex'), encoding='utf-8').read()
    front = (front.replace('%%CONTENTS%%', '\n'.join(rows)).replace('%%BOOK%%', str(book)).replace('%%RANGE%%', rng.split(' \\textbullet')[0])
             .replace('covers/particle-model.jpg', 'covers/earth-solar-system.jpg')
             .replace('The Particle Model}', 'Space}')
             .replace('VC2S8U05 \\textbullet\\ VC2S8I01--I08 \\textbullet\\ VC2S8H01',
                      'VC2S8U11 \\textbullet\\ VC2S8U12 \\textbullet\\ VC2S8I01--I08 \\textbullet\\ VC2S8H01--H04'))
    assert '%%' not in front and 'particle-model.jpg' not in front, front
    out = pre + style + '\\begin{document}\n' + front + body + '\n'.join(gloss) + '\n\\end{document}\n'
    out, parts = split_levels(out, BOOKS_LINE, ADV)
    open(OUT % book, 'w', encoding='utf-8').write(full_width(out))
    print('wrote', os.path.basename(OUT % book), '-', len(lessons), 'lessons,', len(words), 'glossary words')
    return parts


parts = {}
for book, (lessons, src, rng) in BOOKS.items():
    parts.update(build(book, lessons, src, rng))

build_advanced(here=HERE, pre=pre, style=style, front_tpl=open(os.path.join(HERE, 'a5-front.tex'), encoding='utf-8').read(),
               adv_src='adv-space.tex', topics=TOPICS, books=ADV_BOOKS, out_pattern=OUT_ADV, parts=parts,
               unit='Space', adv=ADV, cover='covers/earth-solar-system.jpg',
               vc='VC2S8U12 \\textbullet\\ VC2S8U14 \\textbullet\\ VC2S10U12--U14 \\textbullet\\ VC2S10U17',
               fit=FIT, full_width=full_width)


# ---- A5 formatting rules (Dec 2026) --------------------------------------------
# Every book gets the keep-together rules (a question on the same page as its box,
# a task with its table, I do and We do boxes never broken), a glossary with rows
# about 1.8 cm on as many pages as that takes, and the page fixes listed here,
# found by building each book and checking where everything fell (see a5_finish.py):
#   vocab  - a key vocabulary table split after n rows, or its rows started lower, so
#            it starts under its lesson opener
#   fit    - a We do box taller than a page: its writing boxes start smaller by this much
#   layout - (what, old text, new text): page breaks, Notes boxes and sizes, never wording
from a5_finish import finish
FINISH = {
    'Space_Lesson_Booklet_Yr7_A5_Book1': dict(vocab=[('diameter', 6), ('rotation', 6), ('phase', 6), ('sedimentary-rock', 6)]),
    'Space_Lesson_Booklet_Yr7_A5_Book2': dict(vocab=[('planet', 6), ('orbit', 6), ('dark-constellation', 6)], layout=[
        ('the AU box whole on one page (it broke one line onto p.8)',
         '\\begin{skillbox}{The astronomical unit}', '\\needspace{8\\baselineskip}\\begin{skillbox}{The astronomical unit}'),
        ('the two-way science box whole on one page (it broke one line onto p.38)',
         '\\begin{countrybox}{Two-way science: sharing sky and stars}', '\\needspace{10\\baselineskip}\\begin{countrybox}{Two-way science: sharing sky and stars}'),
    ]),
    'Advanced_Space_Yr7_A5': dict(vocab=[('astrobiology', 6), ('light-year', 6), ('electromagnetic-spectrum', 6)]),
}
for name, fixes in FINISH.items():
    finish(os.path.join(HERE, name + '.tex'), **fixes)
