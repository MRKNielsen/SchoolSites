"""Build the 2027 (non-ESL) Year 10 Methods decks from the 2026 primer decks.

    python3 tools/y10m-2027/port_decks.py

Reads  year10-mathematics/10methods-primer/*_Slides.html  (never changed)
Writes year10-mathematics/10methods-2027/*_Slides.html
       tools/y10m-2027/lessons.json  (lesson -> 1-based slide number, for build_hub.py)

What changes: the ESL language support goes (pronunciation column, home-language
glossary notes, "ask in any language" notes, sentence frames, say-it-aloud prompts),
vocabulary stays as a lean word + meaning table, the title slides carry the 2027
timing, and a few consolidation lessons are dropped to fit the 2027 calendar
(DROP below). Every rule must match at least once, or the build stops, so a
change to the source decks can't silently skip a step.
"""
import re, os, json, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'year10-mathematics', '10methods-primer')
DST = os.path.join(ROOT, 'year10-mathematics', '10methods-2027')

ROUTINE = ('Every lesson: key vocabulary &rarr; key idea &rarr; worked example &rarr; your turn '
           '&rarr; textbook exercise, with harder practice in the lesson booklet.')
DECKS = {
 'Ch1_LinearRelations_Slides.html': (1, 'Term 1 Weeks 2&ndash;5 &middot; CAT 1 (Units 1 &amp; 2) in Term 1 Week 8'),
 'Ch3A-E_4A-D_IndicesSurds_Slides.html': (2, 'Term 1 Weeks 6&ndash;8 &middot; CAT 1 (Units 1 &amp; 2) in Term 1 Week 8'),
 'Ch5_10BD_QuadraticAlgebra_Slides.html': (3, 'Term 1 Week 9 &ndash; Term 2 Week 4 &middot; CAT 2 in Term 2 Week 5'),
 'Ch4_2_MeasurementGeometry_Slides.html': (4, 'Term 2 Weeks 5&ndash;8 &middot; assessed in the Semester 1 exam (CAT 3, Term 2 Week 10)'),
 'Ch6_Trigonometry_Slides.html': (5, 'Term 2 Week 11 &ndash; Term 3 Week 4 &middot; CAT 1 in Term 3 Week 5'),
 'Ch7_QuadraticFunctions_Slides.html': (6, 'Term 3 Weeks 5&ndash;9 &middot; CAT 2 in Term 3 Week 10'),
 'Ch3FL_ExponentialsLogs_Slides.html': (7, 'Term 3 Week 10 &ndash; Term 4 Week 2 &middot; assessed in the semester exam (CAT 3, Term 4 Week 7)'),
 'Ch8_Probability_Slides.html': (8, 'Term 4 Weeks 3&ndash;5 &middot; assessed in the semester exam (CAT 3, Term 4 Week 7)'),
 'Term4_RevisionExam_Slides.html': (None, 'Term 4 Weeks 6&ndash;8'),
}
# Lessons (by their 2026 number in that deck) left out of the 2027 calendar.
DROP = {
 'Ch1_LinearRelations_Slides.html': [6, 13],      # 1D and 1I consolidation
 'Ch4_2_MeasurementGeometry_Slides.html': [9],    # measurement consolidation
 'Ch7_QuadraticFunctions_Slides.html': [5],       # 7C consolidation
 'Ch8_Probability_Slides.html': [11],             # Ch 8 review (now Term 4 Week 6)
 'Term4_RevisionExam_Slides.html': [10],          # Walk the Plank / Monty Hall
}

def must(pattern, repl, s, flags=0, count=0, name=''):
    new, n = re.subn(pattern, repl, s, count=count, flags=flags)
    if n == 0:
        sys.exit('rule matched nothing: %s %s' % (name, pattern[:60]))
    return new

# (pattern, replacement, files or None for all decks that contain it)
COMMON = [
    # pronunciation column
    (r'<th>Say it</th>', ''),
    (r'<td class="s">.*?</td>', ''),
    (r'<h2>🗣 New words first</h2>', '<h2>Key vocabulary</h2>'),
    (r'\s*<p class="note">✏ Copy new words into your maths glossary\. Write the word in your home language too\.</p>', ''),
    (r'\s*<p class="note">Ask for help in any language[^\n]*?</p>', ''),
    (r'<li>(?:Sentence frame|Conclusion frame|Frame)[^\n]*?</li>', ''),
    (r'<li>Pair up: explain one fixed question (?:to your partner )?using the sentence frames</li>', '<li>Pair up: explain one fixed question to your partner, step by step</li>'),
    (r'\s*<p class="note">Bilingual dictionary rules[^\n]*?</p>', ''),
    (r'<h2>Formula wall — say each one aloud</h2>', '<h2>Formula wall</h2>'),
    (r'Complete the (?:sentence )?frames:', 'Complete each statement:'),
    (r' ?(?:—|;) ?bilingual dictionary permitted \(check with your teacher\)', ''),
]
SPECIFIC = {
 'Ch1_LinearRelations_Slides.html': [
    (r'<li>set up my maths glossary and class routines</li>', '<li>learn how our lessons and booklet work</li>'),
    (r'<div class="box key"><span class="lbl">Our routine \(every single lesson\)</span>\s*🗣 <b>New words first</b>',
     '<div class="box key"><span class="lbl">Our routine (every lesson)</span>\n  📖 <b>Key vocabulary</b>'),
    (r'<div class="box key frag"><span class="lbl">Your two tools</span>.*?</div>\n\s*<div class="box try frag">Practice one now:.*?</div>',
     '<div class="box key frag"><span class="lbl">Your lesson booklet</span>Every lesson has a page in the <b>Unit 1 lesson booklet</b>: write the definitions of the key words, follow the worked example, do the <b>We do</b> with the class, then the <b>harder practice</b> questions. Finished early? Each booklet ends with an <b>Advanced</b> section.</div>'),
    (r'CAT 1 \(Units 1 & 2\) is in Week 8', 'CAT 1 (Units 1 & 2) is in Term 1 Week 8'),
    (r'<li>Start your glossary with today’s six words</li>', '<li>Booklet: write today’s six definitions in the key vocabulary table</li>'),
    (r'<li>Glossary check: you should own ~30 words from this unit</li>', '<li>Booklet check: every key vocabulary table complete and every practice question attempted</li>'),
 ],
 'Ch3FL_ExponentialsLogs_Slides.html': [
    (r'<div class="box try frag">Say it: ', '<div class="box try frag">Remember: '),
    (r'<li>Say every log aloud as a “what power\?” question</li>', '<li>Read every log as a “what power?” question</li>'),
    (r'<span class="lbl">Read it aloud</span>', '<span class="lbl">Read it as a power</span>'),
 ],
 'Ch4_2_MeasurementGeometry_Slides.html': [
    (r'Revision plan frame: ', 'Revision plan: '),
    (r'<tr><td>Week 8 \(Kings Birthday Mon — 3 lessons\)</td>.*?</tr>\s*<tr><td>Week 9 \(GAT Tuesday\)</td>.*?</tr>\s*<tr><td>Week 10</td>.*?</tr>',
     '<tr><td>Week 9</td><td>whole-course revision: Units 1–4, practice exam under time</td></tr>\n  <tr><td>Week 10 (GAT Thursday)</td><td><b>CAT 3 — Semester 1 Examination</b></td></tr>\n  <tr><td>Week 11</td><td>Semester 2 begins: Unit 5 Trigonometry</td></tr>'),
    (r'<li>Collect: glossary, fix-it lists from Units 1–4', '<li>Collect: your lesson booklets and fix-it lists from Units 1–4'),
 ],
 'Ch5_10BD_QuadraticAlgebra_Slides.html': [
    (r'<li>Say it: “multiply to a-c, add to b\.”</li>', '<li>Remember: “multiply to ac, add to b.”</li>'),
    (r'<li>Add the decision guide to your glossary page</li>', '<li>Copy the decision guide into your booklet notes</li>'),
    (r' Say the chain aloud\.', ' Write the chain at the top of your working.'),
 ],
 'Ch6_Trigonometry_Slides.html': [
    (r'<div class="box try frag">Say it: ', '<div class="box try frag">Remember: '),
    (r'\s*<br><span class="say">Say it: “theta equals inverse sine of k”\.</span>', ''),
    (r'<li>Say each answer aloud: “220 degrees is in quadrant 3, so sine is negative\.”</li>', '<li>Justify each sign: “220° is in quadrant 3, so sine is negative.”</li>'),
    (r'Sentence frame: “x is <b>opposite</b>', 'Justify the ratio: “x is <b>opposite</b>'),
    (r'<span class="lbl">Say it</span>“\\\(n\\\) tells me', '<span class="lbl">Remember</span>“\\(n\\) tells me'),
    (r'is next lesson \(Week 5\)', 'is next lesson (Term 3 Week 5)'),
    (r'<span class="lbl">Sentence frame</span>“The amplitude', '<span class="lbl">Explain</span>“The amplitude'),
    (r'“I know ___ and I want ___, so I will use ___\.” — say this before you start every question today\.',
     'Before each question, write one line: what you know, what you want, and which rule links them.'),
 ],
 'Ch7_QuadraticFunctions_Slides.html': [
    (r'<div class="box try frag">Say it: ', '<div class="box try frag">Remember: '),
    (r'<li>Say it: “\(x − 4\)\(x \+ 2\) = 0, so x = 4 or x = −2\.”</li>', '<li>Write the null factor law line: “(x − 4)(x + 2) = 0, so x = 4 or x = −2.”</li>'),
    (r'is next lesson \(Week 10\)', 'is next lesson (Term 3 Week 10)'),
    (r'<div class="box try frag">Check frame: ', '<div class="box try frag">Check: '),
    (r'<li>Add “which method” sentences to your glossary page</li>', '<li>Write a one-line reason for the method you chose on each sketch</li>'),
 ],
 'Ch8_Probability_Slides.html': [
    (r'<li>Say it: “A intersection B means A AND B\.”</li>', '<li>Remember: A ∩ B means A <b>and</b> B; A ∪ B means A <b>or</b> B (or both).</li>'),
    (r'<li>Say it: “multiply along, add between\.”</li>', '<li>Remember: multiply along the branches, add between the paths.</li>'),
 ],
 'Term4_RevisionExam_Slides.html': [
    (r'\(e\.g\. keep my glossary, do corrections the same day, ask one question per class\)', '(e.g. do corrections the same day, attempt every Advanced question, ask one question per class)'),
    (r'<li>file my glossary and corrections journal for January</li>', '<li>file my lesson booklets and corrections journal for January</li>'),
    (r'\s*<div class="box try frag">Look at your glossary — count the words.*?</div>', ''),
    (r' \(say it aloud!\)', ''),
    (r'<li>Teach one topic from this semester to someone at home — in any language</li>', '<li>Teach one topic from this semester to someone at home</li>'),
    (r'<li>Keep your glossary and corrections journal safe', '<li>Keep your lesson booklets and corrections journal safe'),
 ],
}

SLIDE = re.compile(r'<section class="slide[^"]*"[^>]*>.*?</section>\s*', re.S)

def drop_lessons(s, drops):
    main_start = s.index('<main class="deck">') + len('<main class="deck">')
    main_end = s.index('</main>')
    body = s[main_start:main_end]
    slides = SLIDE.findall(body)
    assert ''.join(slides).strip() == body.strip(), 'slide split lost text'
    out, n, skipping = [], 0, False
    for sl in slides:
        if re.match(r'<section class="slide section-slide"', sl) and re.search(r'<div class="kicker">', sl) and out:
            n += 1
            skipping = n in drops
        if not skipping:
            out.append(sl)
    return s[:main_start] + '\n\n' + ''.join(out) + s[main_end:], len(slides) - len(out)

def renumber(s):
    """Renumber 'LESSON N —' kickers and data-lesson (1–9) in order."""
    k = [0]
    def kick(m):
        k[0] += 1
        return m.group(1) + str(k[0]) + ' —'
    s = re.sub(r'(<div class="kicker">LESSON )\d+ —', kick, s)
    s = re.sub(r' data-lesson="\d+"', '', s)
    j = [0]
    def dl(m):
        if 'class="kicker">10 Methods' in m.group(0): return m.group(0)
        j[0] += 1
        return m.group(0).replace('section-slide"', 'section-slide" data-lesson="%d"' % j[0]) if j[0] <= 9 else m.group(0)
    first = s.index('<section class="slide section-slide"')  # title slide stays unnumbered
    s = s[:first] + s[first:first+40] + re.sub(r'<section class="slide section-slide">\s*<div class="kicker">', dl, s[first+40:])
    return s

def lesson_index(s):
    body = s[s.index('<main class="deck">'):s.index('</main>')]
    out = []
    for i, sl in enumerate(SLIDE.findall(body)):
        m = re.match(r'<section class="slide section-slide[^>]*>\s*<div class="kicker">(.*?)</div>\s*<h1>(.*?)</h1>', sl, re.S)
        if m and i > 0:
            out.append({'slide': i + 1, 'kicker': m.group(1), 'title': m.group(2)})
    return out

def main():
    os.makedirs(DST, exist_ok=True)
    index = {}
    for f, (unit, timing) in DECKS.items():
        s = open(os.path.join(SRC, f), encoding='utf8').read()
        s = s.replace('<div class="kicker">10 Methods Primer</div>', '<div class="kicker">10 Methods 2027</div>')
        s = s.replace('— 10 Methods Primer</title>', '— 10 Methods 2027</title>')
        p = re.search(r'<p>10 Methods ·.*?</p>', s).group(0)
        if unit:
            newp = ('<p>10 Methods · Unit %d · Essential Mathematics VIC 10 &amp; 10A (3rd ed.) · %s · %s</p>'
                    % (unit, timing, ROUTINE.replace('the lesson booklet', 'the Unit %d lesson booklet' % unit)))
        else:
            newp = p.replace('Term 4 Weeks 6–8', timing)
        s = s.replace(p, newp)
        for pat, rep in COMMON:
            s = re.sub(pat, rep, s)
        for pat, rep in SPECIFIC.get(f, []):
            s = must(pat, rep, s, flags=re.S, name=f)
        if f in DROP:
            s, gone = drop_lessons(s, DROP[f])
            print('%-40s dropped %d slides' % (f, gone))
        s = renumber(s)
        open(os.path.join(DST, f), 'w', encoding='utf8').write(s)
        index[f] = lesson_index(s)
    json.dump(index, open(os.path.join(os.path.dirname(__file__), 'lessons.json'), 'w'), indent=1, ensure_ascii=False)
    # nothing ESL-specific may survive
    bad = re.compile(r'Say it|glossary|home language|any language|[Ss]entence frame|Frame:|Bilingual|aloud|ESL', re.I)
    for f in DECKS:
        t = open(os.path.join(DST, f), encoding='utf8').read()
        for m in bad.finditer(t):
            print('LEFT', f, t[max(0, m.start()-80):m.end()+60].replace('\n', ' '))

main()
