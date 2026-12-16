"""Course home, topic pages and booklet pages for 10 Methods 2027.

    python3 tools/y10m-2027/build_hub.py            # write
    python3 tools/y10m-2027/build_hub.py --check    # exit 1 if any page is stale

Timing comes from the faculty's "2027 Methods Course Outline" (CAT dates
approximate). Lesson links come from lessons.json, which port_decks.py writes,
so run that first. Never hand-edit the generated pages: change SCHEDULE here.
Public holidays and PL/PPD days cost a lesson (4 a week otherwise).
"""
import json, os, sys, datetime, subprocess, html
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'year10-mathematics', '10methods-2027')
LESSONS = json.load(open(os.path.join(HERE, 'lessons.json'), encoding='utf8'))
COURSE = '10 Methods 2027'
D1, D2, D3, D5, D6, D7, D8, DR = ('Ch1_LinearRelations_Slides.html', 'Ch3A-E_4A-D_IndicesSurds_Slides.html',
  'Ch5_10BD_QuadraticAlgebra_Slides.html', 'Ch6_Trigonometry_Slides.html', 'Ch7_QuadraticFunctions_Slides.html',
  'Ch3FL_ExponentialsLogs_Slides.html', 'Ch8_Probability_Slides.html', 'Term4_RevisionExam_Slides.html')
D4 = 'Ch4_2_MeasurementGeometry_Slides.html'
MONDAY = {1: datetime.date(2027, 1, 25), 2: datetime.date(2027, 4, 12), 3: datetime.date(2027, 7, 12), 4: datetime.date(2027, 10, 4)}

def L(deck, n, code, title): return ('L', deck, n, code, title)
def T(code, title): return ('T', None, None, code, title)        # no deck slide
def B(code, title): return ('B', None, None, code, title)        # booklet lesson

# unit: (slug, title, chapters, deck, booklet pdf stem or None, weeks)
# week: (term, week, note, theme, items)
UNITS = [
 ('unit1-linear-relations', 'Linear Relations', 'Chapter 1', D1, 'Unit1_Linear_Relations_Lesson_Booklet', [
  (1, 2, 'Students start Monday', 'Algebra review and equations', [L(D1,1,'1A','Welcome + review of algebra'), L(D1,2,'1B','Solving linear equations'), L(D1,3,'1B+','Equations with brackets'), L(D1,4,'1C','Linear inequalities')]),
  (1, 3, '', 'Algebraic fractions and straight-line graphs', [L(D1,5,'1D','Equations with algebraic fractions'), L(D1,6,'1E','Graphing straight lines'), L(D1,7,'1E/1F','Gradient and equation from a graph'), L(D1,8,'1F','Equation of a line from two points')]),
  (1, 4, 'Swimming Carnival Thursday', 'Segments, gradients and substitution', [L(D1,9,'1G','Length and midpoint of a line segment'), L(D1,10,'1H','Parallel and perpendicular lines'), L(D1,11,'1I','Simultaneous equations — substitution'), L(D1,12,'1J','Simultaneous equations — elimination')]),
  (1, 5, 'Year 12 Meet and Greet Wednesday', 'Elimination, applications, regions, review', [L(D1,13,'1J+','Elimination — multiply first'), L(D1,14,'1K','Applications of simultaneous equations'), L(D1,15,'1L','Regions on the Cartesian plane'), L(D1,16,'★','Unit 1 review and progress check')]),
 ]),
 ('unit2-indices-surds', 'Indices &amp; Surds', 'Chapters 3A&ndash;3E, 4A&ndash;4D', D2, 'Unit2_Indices_Surds_Lesson_Booklet', [
  (1, 6, '', 'Index laws to fractional indices', [L(D2,1,'3A','Review of index laws'), L(D2,2,'3B','Negative indices'), L(D2,3,'3C','Scientific notation'), L(D2,4,'3D','Fractional indices')]),
  (1, 7, 'Labour Day Monday: 3 lessons', 'Exponential equations and surds', [L(D2,5,'3E','Exponential equations'), L(D2,6,'4A','Irrational numbers including surds'), L(D2,7,'4B','Adding and subtracting surds')]),
  (1, 8, 'PTSC Wednesday', 'Surd operations, revision and CAT 1', [L(D2,8,'4C','Multiplying and dividing surds'), L(D2,9,'4D','Rationalising the denominator'), L(D2,10,'★','Revision — Units 1 &amp; 2 CAT preparation'), L(D2,11,'📋','CAT 1 — Units 1 and 2')]),
 ]),
 ('unit3-quadratic-algebra', 'Quadratic Algebra', 'Chapter 5, 10B&ndash;10D', D3, 'Unit3_Quadratic_Algebra_Lesson_Booklet', [
  (1, 9, 'PTSC Thursday · Good Friday: 3 lessons · then autumn holidays', 'Expanding, factorising, algebraic fractions', [L(D3,1,'5A','Expanding expressions'), L(D3,2,'5B','Factorising expressions'), L(D3,3,'5C','Multiplying and dividing algebraic fractions')]),
  (2, 1, '', 'Algebraic fractions and trinomials', [L(D3,4,'5C+','Algebraic fractions — harder practice'), L(D3,5,'5D','Factorising monic quadratic trinomials'), L(D3,6,'5D+','Trinomials with a common factor first'), L(D3,7,'5E','Factorising non-monic trinomials')]),
  (2, 2, '', 'Completing the square and solving', [L(D3,8,'5E+','Non-monic trinomials with negatives'), L(D3,9,'5F','Factorising by completing the square'), L(D3,10,'5G','Solving quadratic equations by factorising'), L(D3,11,'5H','Applications of quadratic equations')]),
  (2, 3, '', 'Exact solving, the formula, polynomials', [L(D3,12,'5I','Solving by completing the square'), L(D3,13,'5J','The quadratic formula'), L(D3,14,'5J+','Choosing your solving method'), L(D3,15,'10B','Introducing polynomials')]),
  (2, 4, '', 'Polynomials (10A), Advanced and revision', [L(D3,16,'10C','Expanding and simplifying polynomials'), L(D3,17,'10D','Division of polynomials'), B('A','Advanced Quadratic Algebra — booklet, Advanced section'), L(D3,18,'★','Revision — Unit 3 CAT preparation')]),
  (2, 5, 'CAT 2, then Unit 4', 'CAT 2', [L(D3,19,'📋','CAT 2 — Unit 3')]),
 ]),
 ('unit4-measurement-geometry', 'Measurement &amp; Geometry', 'Chapters 4 and 2', D4, 'Unit4_Measurement_Geometry_Lesson_Booklet', [
  (2, 5, 'CAT 2 (Unit 3) first lesson: 3 lessons of Unit 4', 'Length, area, Pythagoras, accuracy', [L(D4,1,'4E/4G','Review of length and area'), L(D4,2,'4F','Pythagoras including 3D problems'), L(D4,3,'4H','Measurement errors and accuracy')]),
  (2, 6, 'Course Expo Wednesday', 'Surface area and volume', [L(D4,4,'4I','Surface area — prisms and cylinders'), L(D4,5,'4J','Surface area — pyramids and cones'), L(D4,6,'4K','Volume — prisms and cylinders'), L(D4,7,'4L','Volume — pyramids and cones')]),
  (2, 7, "King's Birthday Monday: 3 lessons", 'Spheres, congruence, similarity', [L(D4,8,'4M','Surface area and volume of spheres'), L(D4,9,'2A/2B','Geometry review and congruent triangles'), L(D4,10,'2D','Similar figures')]),
  (2, 8, 'PPD Tuesday: 3 lessons', 'Similar triangles, circles, review', [L(D4,11,'2E','Similar triangles'), L(D4,12,'2F/2G','Circle geometry taster'), L(D4,13,'★','Unit 4 review — into exam revision')]),
  (2, 9, '', 'Semester 1 exam revision', [T('★','Revision — Units 1 and 2'), T('★','Revision — Units 3 and 4'), T('★','Practice exam under timed conditions'), T('★','Fix-it clinic from the practice exam')]),
  (2, 10, 'GAT Thursday', 'CAT 3 — Semester 1 exam', [T('📋','CAT 3 — Semester 1 Examination'), T('🛠','Exam review and feedback')]),
 ]),
 ('unit5-trigonometry', 'Trigonometry', 'Chapter 6', D5, 'Unit5_Trigonometry_Lesson_Booklet', [
  (2, 11, 'Semester 2 starts · then winter holidays', 'Right-angled trigonometry', [L(D5,1,'6A','Trigonometric ratios'), L(D5,2,'6A/6B','Finding unknown sides — including x on the bottom'), L(D5,3,'6B','Finding unknown angles'), L(D5,4,'6C','Applications in two dimensions')]),
  (3, 1, '', 'Back from the break: bearings, 3D, the sine rule', [B('★','Review after the break — right-angled trigonometry (booklet Unit review)'), L(D5,5,'6D','Directions and bearings'), L(D5,6,'6E','Applications in three dimensions'), L(D5,7,'6F','The sine rule')]),
  (3, 2, '', 'Cosine rule, area rule, unit circle, graphs', [L(D5,8,'6G','The cosine rule'), L(D5,9,'6H','Area of a triangle'), L(D5,10,'6I','The unit circle'), L(D5,11,'6J','Graphs of trigonometric functions')]),
  (3, 3, '', 'Transformations, exact values, Advanced', [L(D5,12,'6J+','Transformations of trigonometric graphs'), L(D5,13,'6K','Exact values and solving trigonometric equations'), L(D5,14,'★','Consolidation — mixed applications'), B('A','Advanced Trigonometry — booklet, Advanced section (1)')]),
  (3, 4, '', 'Advanced, revision, prepare for CAT 1', [B('A','Advanced Trigonometry — booklet, Advanced section (2)'), L(D5,15,'★','Revision — Chapter 6 review'), L(D5,16,'★','CAT revision — practice under timed conditions'), L(D5,17,'★','CAT feedback clinic')]),
 ]),
 ('unit6-quadratic-functions', 'Quadratic Functions', 'Chapter 7', D6, 'Unit6_Quadratic_Functions_Lesson_Booklet', [
  (3, 5, 'CAT 1 (Unit 5) · PL Day Wednesday: 2 lessons of Unit 6', 'CAT 1, then parabolas', [T('📋','CAT 1 — Unit 5 Trigonometry'), L(D6,1,'7A','Exploring parabolas'), L(D6,2,'7B','Sketching parabolas using transformations')]),
  (3, 6, '', 'Transformations, factorisation, completing the square', [L(D6,3,'7B+','Transformations — with technology'), L(D6,4,'7C','Sketching parabolas using factorisation'), L(D6,5,'7D','Sketching by completing the square'), L(D6,6,'7D+','x-intercepts in exact form')]),
  (3, 7, '', 'Formula, discriminant, applications, intersections', [L(D6,7,'7E','Quadratic formula and the discriminant'), L(D6,8,'7E+','Choosing the best sketching method'), L(D6,9,'7F','Applications of parabolas'), L(D6,10,'7G','Intersection of lines and parabolas')]),
  (3, 8, 'PTSC Thursday', 'Rates of change and variation', [L(D6,11,'7H','Rates of change'), L(D6,12,'7I','Average and instantaneous rates of change'), L(D6,13,'7J','Direct variation and inverse variation'), L(D6,14,'★','Consolidation — mixed sketching and applications')]),
  (3, 9, 'PTSC Friday', 'Model, revise, prepare for CAT 2', [L(D6,15,'★','Applications and modelling'), L(D6,16,'★','Revision — Chapter 7 review'), L(D6,17,'★','CAT revision — practice under timed conditions'), L(D6,18,'★','CAT feedback clinic')]),
 ]),
 ('unit7-exponentials-logs', 'Exponentials &amp; Logarithms', 'Chapters 3F&ndash;3L', D7, 'Unit7_Exponentials_Logarithms_Lesson_Booklet', [
  (3, 10, 'CAT 2 (Unit 6) · then spring holidays', 'CAT 2, then exponential graphs and growth', [T('📋','CAT 2 — Unit 6 Quadratic Functions'), L(D7,1,'3F','Exponential relations and their graphs'), L(D7,2,'3F+','Exponential graphs — with technology'), L(D7,3,'3G','Exponential growth and decay')]),
  (4, 1, '', 'Money, logarithms and log scales', [L(D7,4,'3H','Compound interest'), L(D7,5,'3I','Introducing logarithms'), L(D7,6,'3J','Logarithmic scales'), L(D7,7,'3K','Laws of logarithms')]),
  (4, 2, '', 'Solving with logs, consolidate, topic quiz', [L(D7,8,'3L','Solving exponential equations using logarithms'), L(D7,9,'★','Consolidation — mixed exponentials and logs'), L(D7,10,'★','Revision — Chapter 3F–3L review'), L(D7,11,'★','Topic quiz and feedback')]),
 ]),
 ('unit8-probability', 'Probability', 'Chapter 8', D8, 'Unit8_Probability_Lesson_Booklet', [
  (4, 3, '', 'Venn diagrams, tables and rules', [L(D8,1,'8A/8B','Review of probability and Venn diagrams'), L(D8,2,'8B+','Set notation and two-way tables'), L(D8,3,'8C','The addition rule'), L(D8,4,'8D','Conditional probability')]),
  (4, 4, '', 'Two-step experiments and independence', [L(D8,5,'8E','Two-step experiments using arrays'), L(D8,6,'8F','Using tree diagrams'), L(D8,7,'8G','Independent events'), L(D8,8,'8H','Counting principles and factorial notation')]),
  (4, 5, 'PPD Monday · Melbourne Cup Tuesday: 2 lessons', 'Counting (10A)', [L(D8,9,'8I','Arrangements'), L(D8,10,'8J','Selections')]),
 ]),
 ('wrapup-revision-cat3', 'Revision &amp; CAT 3', 'Semester review &middot; Chapter 11 enrichment', DR, None, [
  (4, 6, '', 'Semester exam revision', [L(DR,1,'U5','Unit 5 revision — Trigonometry'), L(DR,2,'U6','Unit 6 revision — Quadratic Functions'), L(DR,3,'U7','Unit 7 revision — Exponentials and Logarithms'), L(DR,4,'U8','Unit 8 revision — Probability + exam technique')]),
  (4, 7, 'PPD Tuesday: 3 lessons', 'CAT 3 Semester exam and feedback', [L(DR,5,'📋','CAT 3 — Semester Examination'), L(DR,6,'📋','CAT 3 — Semester Examination (continued)'), L(DR,7,'🛠','Exam review and feedback')]),
  (4, 8, 'Last day of Year 10 classes Thursday 26 November', 'Into Year 11', [L(DR,8,'🎯','Goal-setting for Year 11'), L(DR,9,'🧮','Ch 11 Activity 1 — Numerical methods for solving equations'), L(DR,10,'🖩','Year 11 Methods head-start — CAS familiarisation'), L(DR,11,'🏁','End of Year 10 — course wrap-up')]),
 ]),
]
MILES = [('m-test', '2027-03-15', 'CAT 1', 'Units 1 &amp; 2 &middot; Term 1 Week 8'),
         ('m-amber', '2027-05-10', 'CAT 2', 'Unit 3 &middot; Term 2 Week 5'),
         ('m-teal', '2027-06-14', 'Semester 1 exam', 'CAT 3 &middot; Term 2 Week 10'),
         ('m-test', '2027-08-09', 'CAT 1', 'Unit 5 &middot; Term 3 Week 5'),
         ('m-amber', '2027-09-13', 'CAT 2', 'Unit 6 &middot; Term 3 Week 10'),
         ('m-teal', '2027-11-15', 'Semester 2 exam', 'CAT 3 &middot; Term 4 Week 7')]
UNIT_LABEL = ['Unit 1', 'Unit 2', 'Unit 3', 'Unit 4', 'Unit 5', 'Unit 6', 'Unit 7', 'Unit 8', 'Wrap-up']

def monday(t, w): return MONDAY[t] + datetime.timedelta(weeks=w - 1)
def fmt(d): return '%s %d %s' % (d.strftime('%a'), d.day, d.strftime('%b'))
def span(weeks):
    (t0, w0), (t1, w1) = (weeks[0][0], weeks[0][1]), (weeks[-1][0], weeks[-1][1])
    if t0 == t1: return 'Term %d Week %d' % (t0, w0) if w0 == w1 else 'Term %d Weeks %d&ndash;%d' % (t0, w0, w1)
    return 'Term %d Wk %d &ndash; Term %d Wk %d' % (t0, w0, t1, w1)

HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%s</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Bitter:wght@500;700;800&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/css/tokens.css">
<link rel="stylesheet" href="../../assets/css/%s.css">
<link rel="stylesheet" href="../../assets/css/workbook.css">
<link rel="stylesheet" href="../../assets/css/sitenav.css">
<script src="../../assets/js/sitenav.js" defer></script>
<link rel="icon" href="../../assets/icons/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../../assets/icons/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="../../assets/icons/apple-touch-icon.png">
<link rel="manifest" href="../../site.webmanifest">
<meta name="theme-color" content="#24576f">
</head>
'''
GEN = '<!-- GENERATED by tools/y10m-2027/build_hub.py from its SCHEDULE — do not edit by hand. -->\n'

def nlessons(u): return sum(1 for wk in u[5] for it in wk[4] if it[3] != '📋' and 'CAT' not in it[4])

def item_html(it):
    kind, deck, n, code, title = it
    if kind == 'L':
        les = LESSONS[deck][n - 1]
        return '<li><a href="%s#%d"><b>%s</b> %s</a></li>' % (deck, les['slide'], code, title)
    if kind == 'B':
        return '<li><b>%s</b> %s</li>' % (code, title)
    return '<li><b>%s</b> %s</li>' % (code, title)

def topic_page(i, u):
    slug, title, chap, deck, book, weeks = u
    lab = UNIT_LABEL[i]
    nxt = UNITS[i + 1] if i + 1 < len(UNITS) else None
    prv = UNITS[i - 1] if i else None
    links = '<a class="ch-open" href="%s">Open deck &rarr;</a>' % deck
    if book:
        links = '<span class="ch-links"><a class="ch-open" href="booklet-%s.html">Lesson booklet</a> %s</span>' % (slug.split('-')[0], links)
    out = [HEAD % ('%s &middot; %s &mdash; Lessons | %s' % (lab, title, COURSE), 'hub'), '<body class="hub-page theme-primer workbook wb-maths">\n', GEN]
    out.append('''<header class="hub-head">
  <div class="head-row">
    <div>
      <h1>%s &mdash; %s</h1>
      <p>%s &middot; %s &middot; %s &middot; %d lessons</p>
    </div>
    <a href="./" class="backlink">&#8592; All topics</a>
  </div>
</header>

<main class="topic-main">
  <section class="chapter">
    <div class="ch-head">
      <div>
        <h2>Lessons by week</h2>
        <p class="ch-meta">Every lesson links straight to its opening slide. Each lesson: key vocabulary &rarr; key idea &rarr; worked example &rarr; We do &rarr; harder practice in the lesson booklet &rarr; textbook exercise.</p>
      </div>
      %s
    </div>
    <div class="grid" id="weeks">
''' % (lab if i < 8 else 'Wrap-up', title, COURSE, chap, span(weeks), nlessons(u), links))
    for (t, w, note, theme, items) in weeks:
        m = monday(t, w)
        end = m + datetime.timedelta(days=5)
        if (t, w) == (4, 8): end = datetime.date(2027, 11, 27)
        h3 = 'Term %d &middot; Week %d (%s)' % (t, w, fmt(m))
        dates = theme + (' (%s)' % note if note else '')
        out.append('      <div class="week" data-start="%s" data-end="%s">\n        <div class="wk-head"><h3>%s</h3><span class="dates">%s</span></div>\n        <ul class="periods">\n' % (m, end, h3, dates))
        for it in items: out.append('          %s\n' % item_html(it))
        out.append('        </ul>\n      </div>\n')
    out.append('    </div>\n  </section>\n\n  <nav class="topic-pager" aria-label="Topics">\n')
    out.append('    <a class="ch-open" href="%s">&larr; %s</a>\n' % ((prv[0] + '.html', '%s: %s' % (UNIT_LABEL[i-1], prv[1])) if prv else ('./', 'All topics')))
    out.append('    <a class="ch-open" href="%s">%s &rarr;</a>\n' % ((nxt[0] + '.html', '%s: %s' % (UNIT_LABEL[i+1], nxt[1])) if nxt else ('./', 'All topics')))
    out.append('  </nav>\n</main>\n\n<footer>%s &middot; %s &middot; %s &middot; Year 10 Mathematical Methods 2027</footer>\n\n<script src="../../assets/js/hub.js" defer></script>\n</body>\n</html>\n' % (lab, title, COURSE))
    return ''.join(out)

def home():
    out = [HEAD % (COURSE + ' — Course Home', 'hub'), '<body class="hub-page theme-primer workbook wb-maths">\n', GEN]
    out.append('''<header class="hub-head">
  <div class="head-row">
    <div>
      <h1>10 Methods 2027</h1>
      <p>Year 10 Mathematical Methods &middot; Essential Mathematics VIC 10 &amp; 10A (3rd ed.) &middot; lesson decks and a lesson booklet for every unit &middot; CAT dates approximate</p>
    </div>
    <a href="../" class="backlink">&#8592; Year 10 Mathematics</a>
  </div>
  <div class="timeline" id="timeline">
''')
    for cls, d, b, s in MILES:
        out.append('    <div class="mile %s" data-date="%s"><b>%s</b><span>%s</span></div>\n' % (cls, d, b, s))
    out.append('''  </div>
</header>

<main>
  <h2>Topics</h2>
  <p class="legend">Choose a topic for its lessons, week by week &mdash; every lesson opens at its first slide. Each unit has a lesson booklet with harder practice and an Advanced section.</p>
  <nav class="topic-grid" aria-label="Topics">
''')
    for i, u in enumerate(UNITS):
        meta = '%s &middot; %d lessons' % (u[2], nlessons(u)) + (' &middot; lesson booklet' if u[4] else '')
        out.append('    <a class="topic" href="%s.html">\n      <span class="tp-eyebrow">%s &middot; %s</span>\n      <span class="tp-title">%s</span>\n      <span class="tp-meta">%s</span>\n    </a>\n'
                   % (u[0], UNIT_LABEL[i], span(u[5]), u[1], meta))
    out.append('  </nav>\n</main>\n\n<script src="../../assets/js/hub.js" defer></script>\n</body>\n</html>\n')
    return ''.join(out)

def pages_of(pdf):
    try:
        info = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
        return int(next(l.split()[-1] for l in info.splitlines() if l.startswith('Pages:')))
    except Exception:
        return None

def booklet_page(i, u):
    slug, title, chap, deck, book, weeks = u
    meta = json.load(open(os.path.join(OUT, 'booklet', book + '.json'), encoding='utf8'))
    n = pages_of(os.path.join(OUT, 'booklet', book + '.pdf'))
    pdf = 'booklet/%s.pdf' % book
    out = [HEAD % ('%s %s &mdash; Lesson Booklet | %s' % (UNIT_LABEL[i], title, COURSE), 'course'), '<body class="course-page theme-primer workbook wb-maths">\n', GEN]
    out.append('''
<a class="backlink" href="%s.html">&#8592; %s: %s</a>

<header>
  <div class="unit-tag">Lesson Booklet</div>
  <h1>%s &mdash; %s</h1>
  <p class="sub">One section per lesson: key vocabulary to define, the key idea, the worked example from the slides, a We do to complete with the class, then harder practice. The Advanced section at the back goes deeper for students who finish early.</p>
  <div class="meta-row">
    <span>%d lessons</span><span>&middot;</span><span>%s</span><span>&middot;</span><span>%s A4 pages</span><span>&middot;</span><span>%s</span>
  </div>
</header>

<h2 class="section-head">The booklet</h2>
<p class="section-sub">Print double-sided and write straight into it. Working boxes for calculations are plain; written explanations are ruled.</p>

<div class="pdf-frame">
  <object data="%s" type="application/pdf">
    <div class="pdf-fallback">
      <strong>This browser won&rsquo;t display the PDF inline.</strong>
      <p>Most phones and tablets can&rsquo;t embed a PDF &mdash; open or download it instead.</p>
      <a class="pdf-btn" href="%s">Open the booklet &rarr;</a>
    </div>
  </object>
</div>

<div class="pdf-actions">
  <a class="pdf-btn" href="%s" target="_blank" rel="noopener">Open in a new tab &#8599;</a>
  <a class="pdf-btn" href="%s" download>Download PDF</a>
  <a class="pdf-btn" href="%s">%s deck &rarr;</a>
</div>

<h2 class="section-head">Lessons, and where each one is taught</h2>
<p class="section-sub">Each row opens that lesson&rsquo;s slides; the page number is where it starts in the booklet.</p>

<div class="ws-strip">
''' % (slug, UNIT_LABEL[i], title, UNIT_LABEL[i], title, len([x for x in meta['lessons'] if x.get('slide')]), chap, n or '?', span(weeks), pdf, pdf, pdf, pdf, deck, UNIT_LABEL[i]))
    for x in meta['lessons']:
        href = '%s#%d' % (deck, x['slide']) if x.get('slide') else pdf
        out.append('  <a class="ws-link" href="%s"><span class="wl-num">%s</span><span class="wl-title">%s</span><span class="wl-marks">p.&nbsp;%s</span></a>\n'
                   % (href, html.escape(x['code']), html.escape(x['title']), x['page']))
    out.append('</div>\n\n<footer>%s %s &middot; Lesson Booklet &middot; %s &middot; Year 10 Mathematical Methods 2027</footer>\n\n</body>\n</html>\n' % (UNIT_LABEL[i], title, COURSE))
    return ''.join(out)

def main():
    check = '--check' in sys.argv
    files = {'index.html': home()}
    for i, u in enumerate(UNITS):
        files[u[0] + '.html'] = topic_page(i, u)
        if u[4] and os.path.exists(os.path.join(OUT, 'booklet', u[4] + '.json')):
            files['booklet-%s.html' % u[0].split('-')[0]] = booklet_page(i, u)
    stale = []
    for name, text in files.items():
        p = os.path.join(OUT, name)
        old = open(p, encoding='utf8').read() if os.path.exists(p) else None
        if old != text:
            stale.append(name)
            if not check: open(p, 'w', encoding='utf8').write(text)
    print(('stale: ' if check else 'wrote: ') + (', '.join(stale) or 'nothing'))
    if check and stale: sys.exit(1)

main()
