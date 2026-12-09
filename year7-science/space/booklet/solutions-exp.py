# Answers for the Earth in Our Solar System (Space) Experiment Booklet (Solutions copy):
# Experiments 1-2.
# Build: python3 tools/make_solutions.py year7-science/space/booklet/solutions-exp.py
# Tables of a class's own measurements say "own". The one graph that can be
# worked out (patch area against angle) is drawn from the booklet's example row
# and the geometry, and is marked as expected. No invented results.
import math

STUDENT = 'Space_Experiment_Booklet_Yr7'

LABELS = [
    (r'pdftitle={Earth in Our Solar System — Experiment Booklet}',
     r'pdftitle={Earth in Our Solar System — Experiment Booklet (Solutions)}'),
    (r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Experiments 1--2}};',
     r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Experiments 1--2}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7}',
     r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'angle-of-elevation': r'The angle of the Sun (or the torch beam) above the horizon (or the paper), in degrees.',
    'intensity': r'How much light energy falls on each square of a surface. The same light spread over a bigger area has lower intensity.',
    'solstice': r'The day the Sun is at its highest or lowest at midday: the longest day (summer) or the shortest day (winter).',
    'line-of-best-fit': r'One smooth line or curve through the middle of the points, with about as many above it as below, that shows the trend.',
    'meteorite': r'A piece of rock or metal from space that hits a planet or moon.',
    'ejecta': r'The material thrown out around a crater when something hits.',
    'diameter': r'The distance across a circle, through its centre: here, across the crater from rim to rim.',
    'anomaly': r'A result that does not fit the pattern of the others.',
}
ROWS = [(r'\label{voc:%s}' % k, [v]) for k, v in VOCAB.items()]
ROWS += [
    # Experiment 1: risk assessment
    (r'& The retort stand tips over & & \\',
     [r'Put the base well onto the bench; do not lean on the stand', r'Step back; tell the teacher; check for injuries']),
    (r'& Looking straight into the torch & & \\',
     [r'Never shine the torch at anyone\textquotesingle s face; do not look into the beam', r'Look away; tell the teacher if your eyes hurt']),
    # Experiment 1: Table 1.1
    (r'& 90 & & & & \\', [r'own', r'own', r'own', r'mean of the three']),
    (r'& 60 & & & & \\', [r'own', r'own', r'own', r'mean of the three']),
    (r'& 45 & & & & \\', [r'own', r'own', r'own', r'mean of the three']),
    (r'& 30 & & & & \\', [r'own', r'own', r'own', r'mean of the three']),
    (r'& 15 & & & & \\', [r'own', r'own', r'own', r'mean of the three']),
    # Experiment 2: risk assessment
    (r'& A marble on the floor is slipped on & & \\',
     [r'Pick up any marble that falls straight away; keep the marble in a tray when it is not in use', r'Tell the teacher; sweep up the flour']),
    (r'& Someone has a wheat or cocoa allergy & & \\',
     [r'Ask about allergies before the lesson; that person uses gloves and a mask, or only measures', r'Move away and wash hands; tell the teacher']),
    # Experiment 2: Table 2.1
    (r'& 25 & & & & \\', [r'own', r'own', r'own', r'mean of the three']),
    (r'& 50 & & & & \\', [r'own', r'own', r'own', r'mean of the three']),
    (r'& 100 & & & & \\', [r'own', r'own', r'own', r'mean of the three']),
]

BLANK_ROWS = [
    # Experiment 1: sources of error
    (r'The edge of the patch is blurry', 1, None, [
        [r'The squares were counted differently each time', r'Use the same more-than-half rule, and have a partner count it too'],
        [r'The torch moved, so the distance or angle changed', r'Clamp the torch and re-check the 30\,cm distance and the protractor reading for every angle'],
    ]),
    # Experiment 2: sources of error
    (r'The marble was pushed, not dropped', 1, None, [
        [r'The marble landed on an earlier crater', r'Drop on an untouched part of the tray; smooth the flour between drops'],
        [r'The height was judged by eye, or read from the side', r'Hold the metre ruler upright and read the height at eye level'],
    ]),
]

SEQ = [
    (r'  & Dependent & \\ \hline', [
        r'  & Dependent & \ans{Area of the light patch (cm\textsuperscript{2}), counted on the grid paper} \\ \hline',
        r'  & Dependent & \ans{Diameter of the crater (mm), rim to rim} \\ \hline',
    ]),
    (r'  & Controlled & \\ \hline', [
        r'  & Controlled & \ans{The distance from the torch to the paper (30\,cm)} \\ \hline',
        r'  & Controlled & \ans{The same torch, and the same counting rule for every patch} \\ \hline',
        r'  & Controlled & \ans{The same marble (mass and size)} \\ \hline',
        r'  & Controlled & \ans{The same flour, smoothed flat, with a thin layer of cocoa} \\ \hline',
    ]),
    (r'  & 75 & & & & \\ \hline', [
        r'  & 75 & \ans{own} & \ans{own} & \ans{own} & \ans{mean of the three} \\ \hline',
        r'  & 75 & \ans{own} & \ans{own} & \ans{own} & \ans{mean of the three} \\ \hline',
    ]),
]
SUBS = []
ALLOW_BLANK = []

BOXES = [
    # ── Experiment 1: The Angle of Sunlight ──────────────────────────────────
    (r'Count the marked squares in the patch in the technique box.',
     r'There are 15 marked squares (5 across and 3 down), so the area is 15\,cm\textsuperscript{2}.'),
    (r'\task Write a hypothesis. \skr{QP1}',
     r'If the angle of the beam is decreased, the area of the light patch will increase, because the same light is spread out over a longer, larger area.'),
    (r'\task Describe the trend in your results.',
     r'As the angle of the beam decreased from 90\textdegree{} to 15\textdegree, the average area of the patch increased from (own) cm\textsuperscript{2} to (own) cm\textsuperscript{2}. The area grows faster at low angles, so the curve gets steeper.'),
    (r'\task The torch gives out the same amount of light at every angle.',
     r'The same amount of light is spread over more squares of paper, so each square gets less light. The intensity of the light is lower when the patch is bigger.'),
    (r'\task At midday in Melbourne the Sun is about 75',
     r'At 75\textdegree{} (December) the light makes a small patch on the graph, so the Sun\textquotesingle s energy is concentrated on a small area and the ground heats up more. At 28\textdegree{} (June) the patch is many times bigger (read both areas from your graph), so the same energy is spread out, the intensity is lower and the ground heats less.'),
    (r'\task A student says,',
     r'My results show that angle alone changes how much light each square gets, even with the torch at the same distance. Earth\textquotesingle s axis is tilted 23.5\textdegree, so in summer Melbourne leans towards the Sun and the Sun is higher in the sky. Both hemispheres are the same distance from the Sun but have opposite seasons, so distance cannot be the cause.'),
    ('\\task Write a conclusion: the trend, the numbers that back it, and whether your hypothesis was supported. \\skr{EV1}\n\\answerbox{4.5cm}\n\n\\begin{yr8box}\n\\begin{keepext}\n\\exttask Relative',
     r'e.g.\ As the angle of the beam decreased from 90\textdegree{} to 15\textdegree, the average area increased from (own) cm\textsuperscript{2} to (own) cm\textsuperscript{2}. This supports the hypothesis: a lower angle spreads the light over a bigger area.'),
    (r'\exttask Relative brightness',
     r'Relative brightness at 30\textdegree{} $=$ area at 90\textdegree{} $\div$ area at 30\textdegree{} (own averages), and it should be close to 0.5. $\sin 30^\circ = 0.5$. They agree, so the brightness follows $\sin$ of the angle, and the area is proportional to $1 \div \sin$ of the angle: the graph is a curve that gets steeper at low angles.'),
    (r'\task Which skill will you focus on in Experiment 2?',
     r'Answers will vary. e.g.\ PC4: I will count each patch with the same rule and write the number straight away, with its unit.'),

    # ── Experiment 2: Impact Craters ─────────────────────────────────────────
    (r'Drops from 75\,cm: 46, 31 and 48\,mm.',
     r'31\,mm is the anomaly (the marble may have bounced or hit an earlier crater). Average of the other two: $(46 + 48) \div 2 = 94 \div 2 = 47$\,mm'),
    (r'\task Write a hypothesis. Add a reason if you can.',
     r'If the drop height is increased, the diameter of the crater will increase, because the marble hits the flour faster, with more energy, so it pushes out more flour.'),
    (r'\task Circle any anomaly in Table 2.1',
     r'Check the example: $(29 + 31 + 30) \div 3 = 90 \div 3 = 30.0$\,mm. An anomaly is left out of the average.'),
    (r'\task Describe the trend. Use numbers from Table 2.1.',
     r'As the drop height increased from 25\,cm to 100\,cm, the average crater diameter increased from (own) mm to (own) mm. The higher the drop, the wider the crater.'),
    (r'\task Explain why a higher drop made a bigger crater.',
     r'The marble falls for longer, so it speeds up more and hits the flour faster. A faster marble has more energy, and it pushes more flour out of the way, so the crater is wider.'),
    (r'\task Describe any anomaly you found',
     r'Answers will vary. e.g.\ One drop gave a much smaller crater than the other two from the same height. The marble may have been pushed or have bounced, or hit an earlier crater. If none: any of those could cause one.'),
    (r'\task The Moon is covered in craters',
     r'Earth\textquotesingle s atmosphere burns up or slows many small meteorites before they land. Weather (wind and water) and plate movement wear away or bury craters, while the Moon has no air, water or plate movement, so its craters last for billions of years.'),
    ('\\task Write a conclusion: the trend, the numbers that back it, and whether your hypothesis was supported. \\skr{EV1}\n\\answerbox{4.5cm}\n\n\\begin{yr8box}\n\\begin{keepext}\n\\exttask Tnorala',
     r'e.g.\ As the drop height increased from 25\,cm to 100\,cm, the average diameter increased from (own) mm to (own) mm. This supports the hypothesis: a faster marble makes a wider crater.'),
    (r'\exttask Tnorala (Gosses Bluff)',
     r'Agree: both say something came from the sky and hit the Earth, making the crater; the story and the science describe the same kind of event in different ways. Test: independent: the mass of the marble (use marbles of different mass); dependent: crater diameter; controlled: the same drop height (50\,cm), the same smooth flour and cocoa. Three drops for each, then averages.'),
    (r'\task Look back over both experiments and the whole year.',
     r'Answers will vary. e.g.\ PA7: in Experiment 1 I did not notice an odd result, but by Experiment 2 I circled the anomaly, said what caused it and left it out of the average.'),
]


# ── Graphs ────────────────────────────────────────────────────────────────────
def xy_graph(xmax, xstep, ymax, ystep, xl, yl, title, note, pts=(), crosses=(), curve=None, dashed=False, left=True):
    X0, Y0 = 2.3, 1.5

    def px(x):
        return '{%.2f+%.5f*(\\AW-3.7)}' % (X0, x / float(xmax))

    def py(y):
        return '{%.2f+%.5f*(\\AH-3.0)}' % (Y0, y / float(ymax))
    s = [r'\draw[AnsRed, line width=0.8pt, ->] (%.2f,%.2f) -- ({\AW-0.5},%.2f);' % (X0, Y0, Y0),
         r'\draw[AnsRed, line width=0.8pt, ->] (%.2f,%.2f) -- (%.2f,{\AH-1.2});' % (X0, Y0, X0)]
    x = 0
    while x <= xmax + 1e-9:
        s.append(r'\draw[AnsRed] (%s,%.2f) -- (%s,%.2f) node[below, font=\scriptsize, text=AnsRed, fill=white, inner sep=1pt] {%g};' % (px(x), Y0, px(x), Y0 - 0.15, x))
        x += xstep
    y = 0
    while y <= ymax + 1e-9:
        s.append(r'\draw[AnsRed] (%.2f,%s) -- (%.2f,%s) node[left, font=\scriptsize, text=AnsRed, fill=white, inner sep=1pt] {%g};' % (X0, py(y), X0 - 0.15, py(y), y))
        y += ystep
    if curve:
        st = 'AnsRed, line width=0.9pt' + (', dashed' if dashed else '')
        s.append(r'\draw[%s] plot[smooth] coordinates {%s};' % (st, ' '.join('(%s,%s)' % (px(a), py(b)) for a, b in curve)))
    for a, b in crosses:
        s.append(r'\draw[AnsRed, line width=0.9pt] (%s,%s) ++(-0.12,-0.12) -- ++(0.24,0.24) ++(-0.24,0) -- ++(0.24,-0.24);' % (px(a), py(b)))
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small] at ({\AW/2+1},0.3) {%s};' % xl)
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small, rotate=90] at (0.65,{(\AH+0.2)/2}) {%s};' % yl)
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small\bfseries] at ({\AW/2+1},{\AH-0.5}) {%s};' % title)
    nx = '3.0' if left else '{\\AW-6.8}'
    s.append(r'\node[anchor=north west, text=AnsRed, fill=white, inner sep=2pt, font=\small, align=left, text width=5.8cm] at (%s,{\AH-1.3}) {%s};' % (nx, note))
    return '\n'.join(s)


# Expected: patch area is proportional to 1 / sin(angle). Scaled to the booklet's example (50 degrees, 32 cm^2).
K = 32 * math.sin(math.radians(50))
ANG = [90, 75, 60, 45, 30, 15]
EXP1 = [(a, K / math.sin(math.radians(a))) for a in ANG]
G1 = xy_graph(
    90, 15, 100, 20, r'Angle of the beam (\textdegree)', r'Average area of the patch (cm\textsuperscript{2})',
    r'Area of the light patch at each angle',
    r'Expected shape (area $\propto 1 \div \sin$ of the angle, scaled to the example: 50\textdegree, 32\,cm\textsuperscript{2}). Your own averages should lie close to this curve: smooth line, not dot to dot.',
    crosses=[(a, v) for a, v in EXP1], curve=sorted(EXP1), dashed=True, left=False)
# Experiment 2: the shape only (no values are given)
G2 = xy_graph(
    100, 25, 80, 20, r'Drop height (cm)', r'Average crater diameter (mm)',
    r'Crater diameter and drop height',
    r'Shape only: own averages from Table 2.1. The line rises, and flattens a little at greater heights. The example (10\,cm, 30\,mm) is below the first point.',
    curve=[(10, 30), (25, 38), (50, 46), (75, 52), (100, 56)], dashed=True)

DRAWS = [
    (r'\task Draw a line graph of the average area against the angle.', G1),
    (r'\task Draw a line graph of the average diameter against drop height', G2),
]
