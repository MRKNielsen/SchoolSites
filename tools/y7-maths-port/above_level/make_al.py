#!/usr/bin/env python3
"""Build the Year 7 above-level decks from the lesson data (al_<unit>.py).

  python3 tools/y7-maths-port/above_level/make_al.py SITE_ROOT al_whole_numbers al_number_patterns

Writes year7-mathematics/<unit>/<code>_<Title>_Slides.html in the site's V1
deck markup (the same as the ported decks), so deck.js, the page chips and
build_workbook.py all treat them like any other deck. The You Do slide points
to the above-level booklet (questions in each lesson's PRACTICE), not a textbook.
"""
import html, importlib, os, re, sys

ROOT, MODS = sys.argv[1], sys.argv[2:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Victorian Curriculum 2.0 content descriptions (VCAA wording)
VC = {
 'VC2M8N01': (8, 'recognise irrational numbers in applied contexts, including π and numbers that develop from the square root of positive real numbers that are not perfect squares, and recognise that irrational numbers cannot develop from the division of integer values by natural numbers'),
 'VC2M8N02': (8, 'establish and apply the exponent laws with integer exponents and the zero exponent, using exponent notation with numbers'),
 'VC2M8N04': (8, 'use the 4 operations with integers and with rational numbers, choosing and using efficient mental and written strategies, and digital tools where appropriate, and making estimates for these computations'),
 'VC2M8A01': (8, 'create, expand, factorise, rearrange and simplify linear expressions, applying the associative, commutative, identity, distributive and inverse properties'),
 'VC2M8A02': (8, 'graph linear relations on the Cartesian plane using digital tools where appropriate; solve linear equations and one-variable inequalities using graphical and algebraic techniques; verify solutions by substitution'),
 'VC2M8A04': (8, 'use algorithms and related testing procedures to identify and correct errors'),
 'VC2M8A05': (8, 'experiment with linear functions and relations using digital tools, making and testing conjectures and generalising emerging patterns'),
 'VC2M9N01': (9, 'recognise that the real number system includes the rational numbers and the irrational numbers, and solve problems involving real numbers with and without using digital tools'),
 'VC2M9A01': (9, 'apply the exponent laws to numerical expressions with integer exponents and the zero exponent, and extend to variables'),
 'VC2M9M02': (9, 'solve problems involving very small and very large measurements, timescales and intervals expressed in scientific notation'),
 'VC2M8ST01': (8, 'distinguish between a population and a sample, and investigate techniques for data collection including census, sampling, experiment and observation, and explain the practicalities and implications of obtaining data through these techniques'),
 'VC2M8ST02': (8, 'analyse and report on the distribution of data from primary and secondary sources using random and non-random sampling techniques'),
 'VC2M8ST03': (8, 'compare variations in distributions and proportions obtained from random samples of the same size drawn from a population and recognise the effect of sample size on this variation'),
 'VC2M8ST04': (8, 'plan and conduct statistical investigations involving samples of a population; use ethical and fair methods to make inferences about the population and report findings, acknowledging uncertainty'),
 'VC2M9ST01': (9, 'analyse reports of surveys in digital media and elsewhere for information on how data was obtained around everyday questions and issues involving at least one numerical and at least one categorical variable, to estimate population means and medians'),
 'VC2M9ST02': (9, 'analyse how different sampling methods, and different samples using the same method, can affect the results of surveys and how choice of representation can be used to support a particular point of view'),
 'VC2M9ST03': (9, 'represent the distribution of multiple data sets for numerical variables using comparative representations such as back-to-back stem-and-leaf plots and histograms; describe data, using terms including ‘skewed’, ‘symmetric’ and ‘bi-modal’; compare data distributions using mean, median and range to describe and interpret numerical data sets with consideration of centre, spread and shape, and the effect of outliers on these measures'),
 'VC2M9ST04': (9, 'choose appropriate forms of display or visualisation for a given type of data; justify selections and interpret displays for a given context'),
 'VC2M8N03': (8, 'convert between fractions and terminating or recurring decimals, using digital tools as appropriate'),
 'VC2M8N05': (8, 'solve problems involving the use of percentages, including percentage increases and decreases and percentage error, with and without digital tools'),
 'VC2M8N06': (8, 'use mathematical modelling to solve practical problems involving rational numbers and percentages, including financial contexts involving profit and loss; formulate problems, choosing efficient mental and written calculation strategies and using digital tools where appropriate; interpret and communicate solutions in terms of the context, reviewing the appropriateness of the model'),
 'VC2M8A03': (8, 'use mathematical modelling to solve applied problems involving linear relations, including financial contexts involving profit and loss; formulate problems with linear functions, and choose a representation; interpret and communicate solutions in terms of the context, and review the appropriateness of the model'),
 'VC2M8M05': (8, 'recognise and use rates to solve problems involving the comparison of 2 related quantities of different units of measure'),
 'VC2M8M07': (8, 'use mathematical modelling to solve practical problems involving ratios and rates, including distance-time problems for travel at a constant speed and financial contexts; formulate problems; interpret and communicate solutions in terms of the situation, reviewing the appropriateness of the model'),
 'VC2M9A06': (9, 'use mathematical modelling to solve applied problems involving change, including financial contexts involving simple interest; formulate problems, choosing to use either linear or quadratic functions or other simple variations; interpret solutions in terms of the context; evaluate the model and report methods and findings'),
 'VC2M10A05': (10, 'substitute values into formulas to determine an unknown and rearrange formulas to solve for a particular term'),
 'VC2M10A08': (10, 'solve linear inequalities and graph their solutions on a number line'),
 'VC2M8SP01': (8, 'identify the conditions for congruence and similarity of triangles and explain the conditions for other sets of common shapes to be congruent or similar, including those formed by transformations'),
 'VC2M8SP02': (8, 'establish properties of quadrilaterals using congruent triangles and angle properties, and solve related problems explaining reasoning'),
 'VC2M9SP02': (9, 'apply the enlargement transformation to shapes and objects using dynamic geometry software as appropriate; identify and explain, using language of similarity, ratio and scale, aspects that remain the same and those that change'),
 'VC2M10ST01': (10, 'compare data distributions for continuous numerical variables using quartiles and interquartile range and appropriate data displays including boxplots, histograms and dot plots; discuss the shapes of these distributions in terms of centre, spread, shape and outliers in the context of the data'),
 'VC2M9M04': (9, 'calculate and interpret absolute, relative and percentage errors in measurements'),
}

HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<script>
  window.MathJax = {
    tex: { inlineMath: [['\\\\(', '\\\\)']], displayMath: [['\\\\[', '\\\\]']] },
    svg: { fontCache: 'global' },
    options: { skipHtmlTags: ['script','noscript','style','textarea','pre','code'] },
    startup: { pageReady: () => MathJax.startup.defaultPageReady()
      .then(() => window.dispatchEvent(new Event('resize'))) }
  };
</script>
<script src="../../assets/vendor/mathjax/tex-svg.js" async></script>
<title>%(code)s &mdash; %(title)s | %(unit)s</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bitter:wght@500;700;800&family=Outfit:wght@400;500;600;700&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/css/tokens.css">
<link rel="stylesheet" href="../../assets/css/deck.css">
<link rel="stylesheet" href="../../assets/css/workbook.css">
<script src="../../assets/js/workbook.js"></script>
<link rel="stylesheet" href="../../assets/css/teachtools.css">
<link rel="stylesheet" href="../../assets/css/sitenav.css">
<script src="../../assets/js/sitenav.js" defer></script>
<link rel="icon" href="../../assets/icons/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../../assets/icons/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="../../assets/icons/apple-touch-icon.png">
<link rel="manifest" href="../../site.webmanifest">
<meta name="theme-color" content="#24576f">
</head>
<body class="deck-page theme-maths workbook wb-maths">
<div class="progress"></div>
<div class="lessontag">%(unit)s &middot; %(code)s</div>
<a class="homebtn" href="index.html" title="%(unit)s home">&#8962; %(unit)s</a>
<main class="deck answers-blind">
'''
TAIL = '''</main>

<div class="keyhint"><span class="key">&rarr;</span> reveals then advances &middot; <span class="key">&larr;</span> back &middot; <span class="key">M</span> slide menu &middot; <span class="key">F</span> fullscreen &middot; tools on the right edge</div>
<div class="chrome">
  <button class="navbtn" data-nav="prev" aria-label="Previous slide">&larr;</button>
  <span class="counter">1 / %(n)d</span>
  <button class="navbtn" data-nav="next" aria-label="Next slide">&rarr;</button>
  <button class="navbtn menubtn" aria-label="Slide menu">&#9776;</button>
</div>
<div class="slidemenu" hidden>
  <button class="menuclose" aria-label="Close menu">&times;</button>
  <h2>%(code)s &mdash; %(title)s &mdash; slide overview</h2>
  <div class="menugrid"></div>
</div>

<script src="../../assets/js/deck.js" defer></script>
<script src="../../assets/js/teachtools.js" defer></script>
</body>
</html>
'''

def menu(t):
    return html.escape(re.sub(r'<[^>]+>', '', html.unescape(t)), quote=True)

def qcard(q, a, btn='Show answer'):
    return '<div class="qcard"><div class="q">%s</div>\n        <button class="reveal-btn">%s</button><div class="a">%s</div></div>' % (q, btn, a)

def ul(items):
    return '<ul>' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'

def curric(codes):
    return ('<div class="box hint"><span class="lbl">Victorian Curriculum 2.0 &mdash; above level</span><ul>'
            + ''.join('<li><b>%s</b> (Level %d): %s.</li>' % (c, VC[c][0], VC[c][1]) for c in codes) + '</ul></div>')

def deck(L, unit, n, of):
    code, title = L['code'], L['title'].replace('&', '&amp;')
    S = []
    add = S.append
    pills = ''.join('<span class="pill">Level %d &middot; %s</span>' % (VC[c][0], c) for c in L['codes'])
    add('''<section data-menu="Title" class="slide title-slide active">
  <p class="eyebrow">Year 7 %s &middot; <b>Above level</b></p>
  <h1>%s</h1>
  <p class="subtitle">%s</p>
  <div class="box key"><p><b>%s</b></p></div>
  <div class="head-meta">
    <span class="pill">Above level &middot; Lesson %d of %d</span>
    <span class="pill">%s</span>
    %s
  </div>
  <p class="start-hint">Press <span class="key">&rarr;</span> or <span class="key">Space</span> to begin. <span class="key">F</span> for fullscreen.</p>
</section>''' % (unit['name'], title, L['sub'], L['key'], n, of, L['focus'], pills))
    add('''<section data-menu="Learning intentions" class="slide">
  <p class="eyebrow">Where we're going &middot; <b>above level</b></p>
  <h2>Learning intentions</h2>
  <div class="cols even">
    <div class="box key"><span class="lbl">By the end you can&hellip;</span>%s</div>
    <div class="box key"><span class="lbl">Success criteria</span>%s</div>
  </div>
  %s
  <details class="teacher"><summary>Teacher notes</summary><div class="inner-d">%s</div></details>
</section>''' % (ul(L['li']), ul(L['sc']), curric(L['codes']), ul(L['notes'])))
    add('''<section data-menu="5 questions — %s" class="slide">
  <p class="eyebrow">Retrieve &middot; <b>Mini-whiteboards</b></p>
  <h2><span class="phase-tag warm">Warm-up</span> 5 questions &mdash; %s</h2>
  <div class="cue">Write each answer, hold up on &ldquo;three&rdquo;, then we check together.</div>
  <div class="qgrid">
    %s
  </div>
</section>''' % (menu(L['warm_title']), L['warm_title'], '\n    '.join(qcard(q, a) for q, a in L['warm'])))
    for k, e in enumerate(L['ex'], 1):
        steps = ''.join('<li><span class="stepno">%d</span>%s</li>' % (i, s) for i, s in enumerate(e['steps'], 1))
        steps += '<li class="ans"><span class="stepno">=</span>%s</li>' % e['ans']
        flag = '\n  <div class="box flag"><span class="lbl">%s</span><p>%s</p></div>' % e['flag'] if e.get('flag') else ''
        add('''<section data-menu="%s" class="slide">
  <p class="eyebrow">%s</p>
  <h2>%s</h2>
  <div class="cols even split">
    <div>
      <span class="phase-tag ido">I Do</span>
      <div class="box key"><span class="lbl">%s</span><p>%s</p></div>
      <div class="box question"><span class="lbl">Example %d</span><p><b>%s</b></p></div>%s
      <button class="reveal-btn" data-target="#ex%d">Reveal &rarr;</button>
      <ul class="steps" id="ex%d">%s</ul>
    </div>
    <div>
      <span class="phase-tag wedo">We Do</span>
      %s
    </div>
  </div>%s
</section>''' % (menu(e['h']), e['eb'].replace('·', '&middot;'), e['h'], e['key'][0], e['key'][1], k, e['q'], ('\n      <div class="graph-card fit">%s</div>' % e['fig']) if e.get('fig') else '', k, k, steps,
                 '\n      '.join(qcard('%s. %s' % ('abcdefgh'[i], q), a) for i, (q, a) in enumerate(e['wedo'])), flag))
    h = L['hinge']
    add('''<section data-menu="Hinge question — hold up A, B, C or D" class="slide">
  <p class="eyebrow">Check &middot; <b>Mini-whiteboards</b></p>
  <h2><span class="phase-tag warm">Check</span> Hinge question &mdash; hold up A, B, C or D</h2>
  <div class="cue">On the count of three, hold up your letter &mdash; everyone answers at once.</div>
  <div class="qcard">
    <div class="q">%s</div>
    <div class="hopts">
      %s
    </div>
    <button class="reveal-btn">Show answer</button>
    <div class="a"><b>Answer: %s.</b> %s</div>
  </div>
</section>''' % (h['q'], '\n      '.join('<div class="hopt%s"><b>%s</b>&nbsp; %s</div>' % (' ok' if i == h['ok'] else '', 'ABCD'[i], o) for i, o in enumerate(h['opts'])),
                 'ABCD'[h['ok']], h['a']))
    aid = 'ans-%s-%s' % (unit['slug'][:2], code.lower())
    add('''<section data-menu="Problem solving" class="slide">
  <p class="eyebrow">%02d &middot; Problem solving</p>
  <h2><span class="phase-tag youdo">You Do</span> Problem solving</h2>
  <div class="box try"><span class="lbl">Problem Solving Practice</span>
    <ol>%s</ol></div>
  <div class="box answer"><span class="lbl">Answers &mdash; worked solutions</span>
    <button class="reveal-btn" data-answer="#%s">Show answers</button>
    <div class="a" id="%s">
      %s
    </div></div>
</section>''' % (len(L['ex']) + 1, ''.join('<li>%s</li>' % q for q, _ in L['ps']), aid, aid,
                 '<br>'.join('<b>%d.</b> %s' % (i, a) for i, (_, a) in enumerate(L['ps'], 1))))
    add(booklet_slide(code, L['practice_label'], L['practice']))
    b1, b2 = L['summary']
    add('''<section data-menu="The whole idea on one page" class="slide">
  <p class="eyebrow">%02d &middot; Summary %s</p>
  <h2>The whole idea on one page</h2>
  <div class="cols even">
    <div class="box key"><span class="lbl">%s</span>%s</div>
    <div class="box hint"><span class="lbl">%s</span>%s</div>
  </div>
  <div class="box flag"><span class="lbl">The #1 trap</span><p>%s</p></div>
</section>''' % (len(L['ex']) + 2, code, b1[0], ul(b1[1]), b2[0], ul(b2[1]), L['trap']))
    add('''<section data-menu="Exit ticket" class="slide exit-slide">
  <div class="exit-wrap">
    <p class="eyebrow">Exit ticket</p>
    <h1>Before you go</h1>
    <ol>
      %s
    </ol>
    <div class="qcard">
      <button class="reveal-btn">Show key</button>
      <div class="a">
        %s
      </div>
    </div>
    <p class="start-hint">Next: <b>%s</b>.</p>
  </div>
</section>''' % ('\n      '.join('<li>%s</li>' % q for q, _ in L['exit']),
                 ' &nbsp; '.join('<b>%d.</b> %s.' % (i, a) for i, (_, a) in enumerate(L['exit'], 1)), L['next']))
    meta = dict(code=code, title=title, unit=unit['name'], n=len(S))
    return HEAD % meta + '\n\n'.join(S) + '\n\n' + TAIL % meta

def booklet_slide(code, label, P):
    """the You Do slide: the booklet's practice set (there is no textbook exercise)"""
    nf, np_, nr = len(P['fluency']), len(P['ps']), len(P['reasoning'])
    f1, f2 = 1, nf; p1, p2 = nf + 1, nf + np_; r1, r2 = nf + np_ + 1, nf + np_ + nr
    return ('''<section data-menu="Booklet practice" class="slide">
  <p class="eyebrow">Independent practice &middot; <b>Above-level booklet</b></p>
  <h2><span class="phase-tag youdo">You Do</span> Booklet practice</h2>
  <p class="lede">Turn to %s practice in your above-level booklet. Start at your level, then push up.</p>
  <div class="box example"><span class="lbl">Above-level booklet &mdash; %s %s</span>
    <table class="tbl">
      <tr><th>%s practice</th><th class="c-green">Mild</th><th class="c-amber">Medium</th><th class="c-red">Spicy &#127798;</th></tr>
      <tr><td><b>Fluency</b> %d&ndash;%d</td><td>%d&ndash;%d</td><td>%d&ndash;%d</td><td>%d&ndash;%d</td></tr>
      <tr><td><b>Problem solving</b> %d&ndash;%d</td><td>%d, %d</td><td>%d&ndash;%d</td><td>%d&ndash;%d</td></tr>
      <tr><td><b>Reasoning</b> %d&ndash;%d</td><td>%d</td><td>%d, %d</td><td>%d&ndash;%d</td></tr>
    </table>
    <p class="mini">No textbook for this lesson: every question is in the booklet, with working space.</p>
  </div>
</section>''' % (code, code, label, code, f1, f2, f1, f2 - 2, f1 + 1, f2, f2 - 4, f2,
                 p1, p2, p1, p1 + 1, p1, p2 - 1, p1 + 1, p2, r1, r2, r1, r1, r1 + 1, r1, r2))

def fname(L):
    return '%s_%s_Slides.html' % (L['code'], re.sub(r'[^A-Za-z0-9]+', '_', L['title'].replace('&', 'and')).strip('_'))

def patch_existing(mod):
    """the older AL decks: their textbook slide becomes the booklet practice slide"""
    import glob
    for code, P in getattr(mod, 'EXTRA_PRACTICE', {}).items():
        f = glob.glob(os.path.join(ROOT, 'year7-mathematics', mod.UNIT['slug'], code + '_*_Slides.html'))[0]
        s = open(f, encoding='utf-8').read()
        s2 = re.sub(r'<section data-menu="Required textbook questions".*?</section>', lambda m: booklet_slide(code, P['label'], P), s, count=1, flags=re.S)
        if s2 == s and 'Booklet practice' not in s and '<section data-menu="Exit ticket"' in s:
            # older decks with no textbook slide (Directed Numbers AL1-AL2, Algebra, Measurement, Probability):
            # add the booklet slide before the summary, i.e. the slide just before the exit ticket
            e = s.index('<section data-menu="Exit ticket"')
            i = s.rindex('<section', 0, e)
            s2 = s[:i] + booklet_slide(code, P['label'], P) + '\n\n' + s[i:]
        if s2 != s:
            open(f, 'w', encoding='utf-8', newline='\n').write(s2); print('patched', f)

if __name__ == '__main__':
    for m in MODS:
        mod = importlib.import_module(m)
        patch_existing(mod)
        for i, L in enumerate(mod.LESSONS, 1):
            out = os.path.join(ROOT, 'year7-mathematics', mod.UNIT['slug'], fname(L))
            open(out, 'w', encoding='utf-8', newline='\n').write(deck(L, mod.UNIT, i, len(mod.LESSONS)))
            print(out)
