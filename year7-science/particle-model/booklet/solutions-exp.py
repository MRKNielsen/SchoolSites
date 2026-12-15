# Answers for The Particle Model Experiment Booklet (Solutions copy):
# Mini-lab A and Experiments 1-3.
# Build: python3 tools/make_solutions.py year7-science/particle-model/booklet/solutions-exp.py
# Model answers follow the slide decks (deck1 Mini-lab A, deck3, deck6, deck9)
# wherever they give one. Tables of a class's own measurements say what goes
# there; open answers carry a sample marked "e.g." or "Answers will vary".
import random

STUDENT = 'Particle_Model_Experiment_Booklet_Yr7'

LABELS = [
    (r'pdftitle={The Particle Model — Experiment Booklet}',
     r'pdftitle={The Particle Model — Experiment Booklet (Solutions)}'),
    (r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Mini-lab A \textbullet\ Experiments 1--3}};',
     r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Mini-lab A \textbullet\ Experiments 1--3}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7}',
     r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'fair-test': r'A test where only one variable is changed and all the others are kept the same.',
    'variable': r'Anything that can change in an experiment.',
    'trial': r'One run of a test. Doing several trials checks the results.',
    'average': r'The total of the results divided by how many there are.',
    'observation': r'Something you notice with your senses or measure.',
    'inference': r'An explanation of what you observed.',
    'sublimation': r'A solid turning straight into a gas, without melting first.',
    'compress': r'To squash something into a smaller space.',
    'freezing-point': r'The temperature at which a liquid turns into a solid. For a pure substance it is the same as its melting point.',
    'line-graph': r'A graph of plotted points joined by a line, showing how one variable changes as another changes.',
    'axis': r'One of the two number lines a graph is drawn on: the horizontal axis and the vertical axis.',
    'plateau': r'A flat part of a graph, where the value stays the same.',
    'irregular-object': r'An object with an uneven shape, so you cannot find its volume with a ruler.',
    'density': r'How much mass is packed into a certain volume. $D = m \div V$, in g/cm\textsuperscript{3}.',
    'accuracy': r'How close a measurement is to the true value.',
    'conclusion': r'A short statement at the end of an experiment that answers the aim, using the results.',
}

OWN3 = r'\multicolumn{3}{c|}{\ans{own times, to 0.1\,s}}'
OWNM = r'\multicolumn{3}{c|}{\ans{own readings, every decimal place}}'

ROWS = [(r'\label{voc:%s}' % k, [v]) for k, v in VOCAB.items()]
ROWS += [
    # Mini-lab A · We do A.1: variables
    (r'& Independent & \\', [r'Which liquid races (the type of liquid)']),
    (r'& Dependent & \\', [r'The time for the liquid to run from the start line to the finish line']),
    (r'& Controlled (1) & \\', [r'The amount of liquid: one level 5\,mL spoon']),
    (r'& Controlled (2) & \\', [r'The slope of the tile and the 20\,cm between the lines (also: the room temperature)']),
    # Task A.1: averages
    (r'& Shampoo & 18.2 & 17.6 & 18.4 &', [r'$54.2 \div 3 \approx 18.1$']),
    (r'& Tomato sauce & 31.0 & 29.4 & 30.2 &', [r'$90.6 \div 3 = 30.2$']),
    # Experiment 1 · We do 1.1
    (r'& The piece of dry ice is getting smaller. &', [r'Observation: it can be seen']),
    (r'& The dry ice is turning straight into a gas. &', [r'Inference: it explains why it is shrinking']),
    (r'& The balloon on the flask inflated. &', [r'Observation: it can be seen']),
    # Table 1.1: the dry ice demonstration
    (r'& on the bench & & \\', [r'It shrank and gave off white fog, but left no puddle.', r'It turns straight from a solid into a gas (it sublimes).']),
    (r'& in warm water & & \\', [r'The water bubbled hard and white fog spilled over the side.', r'Gas is coming off the dry ice: the bubbles are carbon dioxide gas.']),
    (r'& in a flask with a balloon & & \\', [r'The balloon blew up (inflated).', r'The gas from the dry ice takes up space, so it filled the balloon.']),
    # Table 1.2: masses (the class's own readings)
    (r'& 50\,g mass & & --- & \\', [r'own reading, about 50.00', r'own reading']),
    (r'& Water in the beaker & & & \\', [r'own reading', r'own reading', r'difference, about 50 for 50\,mL']),
    (r'& Blown-up balloon & & --- & \\', [r'own reading, a few grams', r'own reading']),
    # Table 1.3: compression
    (r'& Air in the syringe & \\', [r'The plunger went in part of the way, then pushed back when I let go: the air was squashed.']),
    (r'& Water in the syringe & \\', [r'The plunger hardly moved: the water could not be squashed.']),
    (r'& 50\,g mass squeezed & \\', [r'Nothing changed: the mass could not be squashed.']),
    # Table 1.4: properties
    (r'& 50\,g mass & & & & & & \\', [r'solid', r'yes', r'yes', r'yes', r'no', r'no']),
    (r'& Water & & & & & & \\', [r'liquid', r'yes', r'yes', r'no', r'no', r'yes']),
    (r'& Air in the balloon & & & & & & \\', [r'gas', r'yes', r'yes', r'no', r'yes', r'yes']),
    # Experiment 2 · Task 2.3: risk assessment
    (r'& Coconut oil gets in the eyes &',
     [r'Wear safety glasses the whole time', r'Rinse with lots of water at the eyewash; tell the teacher']),
    (r'& The glass thermometer breaks &',
     [r'Stir gently; never pull it out of solid coconut oil', r"Don't touch the glass; tell the teacher; broken-glass bin"]),
    (r'& Someone tastes the coconut oil &',
     [r'Never eat or drink anything in the lab', r'Rinse the mouth with water; tell the teacher']),
    # Results: the class's own readings
    (r'  & 0 & & 7 & \\', [r'own reading (about 40)', r'own reading']),
    (r'  & 1 & & 8 & \\', [r'own reading', r'own reading']),
    (r'  & 2 & & 9 & \\', [r'own reading', r'own reading']),
    (r'  & 3 & & 10 & \\', [r'own reading', r'own reading']),
    (r'  & 4 & & 11 & \\', [r'own reading', r'own reading']),
    (r'  & 5 & & 12 & \\', [r'own reading', r'own reading']),
    # Experiment 3 · results: the block
    (r'& Block & & \multicolumn{2}', [r'own reading', r'$l \times w \times h$', r'mass $\div$ volume']),
]

BLANK_ROWS = [
    # Experiment 3 · results: four irregular objects (the deck's suggestions)
    (r'\thead{Object} & \thead{Mass (g)} & \thead{Water before (mL)}', 1, None, [
        [r'e.g.\ rock', r'own', r'own', r'own', r'after $-$ before', r'mass $\div$ volume'],
        [r'e.g.\ sinker', r'own', r'own', r'own', r'after $-$ before', r'mass $\div$ volume'],
        [r'e.g.\ marble', r'own', r'own', r'own', r'after $-$ before', r'mass $\div$ volume'],
        [r'e.g.\ rubber stopper', r'own', r'own', r'own', r'after $-$ before', r'mass $\div$ volume'],
    ]),
]

SUBS = [
    # Mini-lab A · results: own times, the usual ranking
    (r'  & Water & & & & & \\ \hline', r'  & Water & ' + OWN3 + r' & \ans{mean} & \ans{1} \\ \hline'),
    (r'  & Cooking oil & & & & & \\ \hline', r'  & Cooking oil & ' + OWN3 + r' & \ans{mean} & \ans{2} \\ \hline'),
    (r'  & Dishwashing liquid & & & & & \\ \hline', r'  & Dishwashing liquid & ' + OWN3 + r' & \ans{mean} & \ans{3} \\ \hline'),
    (r'  & PVA glue & & & & & \\ \hline', r'  & PVA glue & ' + OWN3 + r' & \ans{mean} & \ans{4} \\ \hline'),
    # Experiment 2 · results: row 6 has no second time
    (r'  & 6 & & & \\ \hline', r'  & 6 & \ans{own reading} & & \\ \hline'),
    (r'Solid first seen at \rule{2.2cm}{0.4pt} minutes. \qquad All solid at \rule{2.2cm}{0.4pt} minutes.',
     r'Solid first seen at \underline{\makebox[2.2cm]{\ans{\small start of plateau}}} minutes. \qquad All solid at \underline{\makebox[2.2cm]{\ans{\small end of plateau}}} minutes.'),
]
ALLOW_BLANK = [r'& 6 & \ans{own reading} & & \\']

BOXES = [
    # ── Mini-lab A ────────────────────────────────────────────────────────────
    (r'\task Predict the order the four liquids will finish in',
     r'e.g.\ Water first, then cooking oil, then dishwashing liquid, and PVA glue last. PVA glue is the thickest (highest viscosity), so it resists flowing the most; water is the runniest.'),
    (r'\task Write down anything you observed while the liquids ran',
     r'Answers will vary. e.g.\ Water ran down fast in a thin stream. The oil spread wider than the water. The PVA glue stayed in a thick blob and crept down slowly.'),
    (r'\task List the four liquids from lowest viscosity to highest viscosity.',
     r'Water, cooking oil, dishwashing liquid, PVA glue (the usual result).'),
    (r"\task Describe the relationship between a liquid's race time and its viscosity.",
     r'The longer a liquid took to reach the finish line, the higher its viscosity. e.g.\ PVA glue took the longest time and water the shortest (students quote their own two times).'),
    (r'\task Was your prediction correct? Use your results to explain.',
     r'Answers will vary. e.g.\ Yes: water finished first and PVA glue last, as predicted, because PVA glue has the highest viscosity.'),
    (r'\task Explain why each liquid was timed three times instead of once.',
     r'One trial could be thrown off by a mistake, such as starting the stopwatch late. The average of three trials is more reliable, and shows whether the times agree.'),
    (r'\pt{a}Which controlled variable did they change?', r'The amount of liquid.'),
    (r'\pt{b}Explain why this makes their race unfair.',
     r'More liquid is heavier and flows differently, so the difference in times could come from the amount, not from the type of liquid.'),
    (r'\exttask PVA glue flows much more easily when it is warm.',
     r'Warm PVA glue would finish faster: its viscosity is lower. Race the same spoonful of PVA glue on the same tile at the same slope, once at room temperature and once warmed to 40\,\textdegree C, three trials each, changing only the temperature.'),
    (r'\exttask Toothpaste does not flow down the tile at all',
     r'Test its properties one at a time. A blob on a plate keeps its shape (like a solid), but it flows when it is pushed or squeezed (like a liquid). So it is neither simply: it is a paste, a solid that flows under a force.'),
    (r'\task Which skill will you focus on in Experiment 1?',
     r'Answers will vary. e.g.\ PC6: I will write each time in the table the moment it is called, so no reading is lost.'),

    # ── Experiment 1 ─────────────────────────────────────────────────────────
    (r'An empty plastic cup has a mass of 8.30\,g.',
     r'mass of sand $=$ mass with sand $-$ mass of empty cup\newline $= 126.80 - 8.30 = 118.50$\,g'),
    (r'\taskpair{An empty beaker has a mass of 48.20\,g.',
     [r'mass of water $= 97.85 - 48.20 = 49.65$\,g',
      r'average $= (49.98 + 50.02 + 50.03) \div 3$\newline $= 150.03 \div 3 = 50.01$\,g']),
    (r'\task Three samples will be tested: a 50\,g mass',
     r'e.g.\ Only the air. The particles in a gas are far apart, so they can be pushed closer together; a solid and a liquid have no room to squash into.'),
    (r'\task Which samples could be compressed? Was your prediction correct?',
     r'Only the air: the plunger went in when the syringe held air, but hardly moved with water, and the 50\,g mass did not change. e.g.\ My prediction was correct.'),
    (r'\task Use Table 1.4 to describe how solids, liquids and gases are different.',
     r'All three have mass and take up space. A solid keeps its shape, does not flow and cannot be compressed. A liquid flows and takes the shape of its container but cannot be compressed. A gas flows, fills its container and can be compressed.'),
    (r'\task The balloon had mass, but a balloon is not just air.',
     r'The reading includes the rubber of the balloon, so it does not show how much of it is air. Weigh the same balloon flat, then blown up: the difference is the air. (A firm ball pumped up on the balance shows it best.)'),
    (r'\task Air could be squashed into a smaller space, but water could not.',
     r'The particles in air are far apart with empty space between them, so they can be pushed closer together. The particles in water are already touching, so there is no space to squash them into.'),
    (r'\task The balloon on the flask inflated even though nothing was blown into it.',
     r'The dry ice sublimed: the solid carbon dioxide turned straight into a gas. The gas took up space, so it filled and stretched the balloon. Gases are matter.'),
    (r'\pt{a}Why must the balance read 0.00\,g before each sample goes on?',
     r'Otherwise the reading includes whatever was left on the pan (or a starting error), so every mass would be wrong by that amount.'),
    (r'\pt{b}Identify one thing that could have made one of your readings less accurate.',
     r'e.g.\ Water left in the beaker or spilt while pouring; reading the measuring cylinder from above, not at eye level; the balloon touching the edge of the balance.'),
    (r'\pt{c}Suggest one improvement to the method.',
     r'e.g.\ Weigh the balloon flat and blown up to find the mass of the air; read the cylinder at eye level at the bottom of the meniscus; repeat each reading three times.'),
    (r'\pt{a}About how many litres of extra air were pushed into the ball?',
     r'$3.6 \div 1.2 = 3$: about 3 litres'),
    (r'\pt{b}The ball itself holds only about 7 litres.',
     r'Air is a gas, and a gas can be compressed: the extra 3 litres are squashed into the same 7 litres of space.'),
    (r'\exttask A classroom is 8\,m long, 7\,m wide and 3\,m high.',
     r'volume $= 8 \times 7 \times 3 = 168$\,m\textsuperscript{3}\newline mass $= 168 \times 1.2 = 201.6$\,kg, about 200\,kg of air'),
    (r'\exttask A student weighs a balloon before and after blowing it up and finds',
     r'The air in a floppy balloon is hardly squashed, so it weighs about the same as the air it pushes out of the way, and the balance cannot see the difference. Pumping extra air into a firm ball squashes much more air into the same space, so the extra mass shows up.'),
    (r'\task Which skill will you focus on in Experiment 2?',
     r'Answers will vary. e.g.\ PC4: I will check the balance reads 0.00\,g before every reading.'),

    # ── Experiment 2 ─────────────────────────────────────────────────────────
    (r'Times in a set of results go from 0 to 12 minutes.',
     r'Start at 0 minutes. 2 minutes per big square uses only 6 squares: less than half the grid.\newline 1 minute per big square: 15 squares reach 15 minutes, so 0--12 fits and uses most of the grid.'),
    (r'\task Sketch what you think the temperature of the coconut oil will do as it cools',
     r'e.g.\ It will fall quickly at first, then stay nearly level for a few minutes while it freezes, then fall again. (Many students predict a steady fall; Task 2.7 checks this.)'),
    (r'\task Describe the shape of your cooling curve, from start to finish.',
     r'The temperature fell quickly at first, then more slowly, until it reached a little below 25\,\textdegree C. It stayed nearly flat for several minutes (the plateau), sloping down gently while the coconut oil froze, then fell quickly again towards 0\,\textdegree C.'),
    (r'\pt{a}Read the freezing point of coconut oil from your graph',
     r'The temperature where the curve flattened: a little below 25\,\textdegree C (own value)'),
    (r'\pt{b}Coconut oil is usually said to go solid below about 25\,\textdegree C.',
     r'Own value, how many degrees above or below 25\,\textdegree C, and one reason, e.g.\ the thermometer was read from above or below eye level, its bulb touched the cold side of the tube, or coconut oil is a mixture that freezes over a range, so its flat part is not at one temperature.'),
    (r'\pt{c}For how many minutes was the curve nearly flat (the plateau)?',
     r'end time of the flat part $-$ start time (from own graph)'),
    (r'\task Was your prediction correct? Explain, using your graph.',
     r'Not if a steady fall was predicted: the graph has a nearly flat part a little below 25\,\textdegree C, where the temperature almost stopped falling while the coconut oil froze.'),
    (r'\task Explain, using particles, what was happening to the coconut oil during the plateau',
     r'The coconut oil was freezing. As the particles\textquotesingle\ attraction pulled them into fixed places, energy was given out, and that energy made up for most of the energy lost to the ice water. So the particles\textquotesingle\ speed (the temperature) stayed nearly the same until all of it had frozen.'),
    (r'\pt{a}Which reading does not fit the pattern?', r'31\,\textdegree C at 3 minutes'),
    (r'\pt{b}Suggest what might have caused it.',
     r'A cooling liquid cannot warm up: the thermometer was read from the wrong angle, or touched the warmer side of the tube, or the number was written down wrongly.'),
    (r'\pt{c}What freezing point do their results show?', r'about 23\,\textdegree C: the curve flattens from 23 to 20\,\textdegree C (4 to 8 minutes), then falls quickly again'),
    (r'\pt{a}Identify one source of error in this experiment.',
     r'Reading the thermometer at the wrong angle, or not exactly on each minute.'),
    (r'\pt{b}Suggest one way to make the results more reliable.',
     r'Use a digital temperature probe that logs every minute, or repeat the experiment and compare the freezing points.'),
    (r'\exttask A group used twice as much coconut oil in their tube.',
     r'The same freezing point, a little below 25\,\textdegree C: it is still coconut oil. A longer plateau and slower cooling, because there is more of it to lose energy and freeze.'),
    (r'\exttask Lauric acid is a pure substance, and its cooling curve',
     r'Coconut oil is made of several fats with different freezing points. They freeze one after another as the temperature falls, so it freezes over a range of temperatures instead of at one. A pure substance has only one kind of particle, so all of it freezes at the same temperature.'),
    (r'\exttask Before it began to freeze, the coconut oil cooled quickly',
     r'The further an object\textquotesingle s temperature is above its surroundings, the faster it cools. As it gets close to the temperature of its surroundings, it cools more and more slowly.'),
    (r'\task Which skill will you focus on in Experiment 3?',
     r'Answers will vary. e.g.\ PA2: I will choose an even scale that uses most of the grid before I plot any points.'),

    # ── Experiment 3 ─────────────────────────────────────────────────────────
    (r'A pebble has a mass of 37.5\,g.',
     r'Volume: $75 - 60 = 15$\,mL $= 15$\,cm\textsuperscript{3}\newline Density: $D = \dfrac{m}{V} = \dfrac{37.5}{15} = 2.5$\,g/cm\textsuperscript{3}\newline 2.5 matches glass, not iron.'),
    (r'\taskpair{A key has a mass of 34\,g',
     [r'$V = 54 - 50 = 4$\,cm\textsuperscript{3}\newline $D = \dfrac{34}{4} = 8.5$\,g/cm\textsuperscript{3} (brass)',
      r'$V = 35 - 30 = 5$\,cm\textsuperscript{3}\newline $D = \dfrac{12.5}{5} = 2.5$\,g/cm\textsuperscript{3} (glass)']),
    (r'\task Look at your objects and feel how heavy each one is for its size.',
     r'Answers will vary. e.g.\ The metal sinker: it feels very heavy for its small size.'),
    (r'\task Show your working for the volume and density of your block.',
     r'$V = \text{length} \times \text{width} \times \text{height}$ (own measurements, in cm\textsuperscript{3})\newline $D = \dfrac{m}{V}$, rounded to two decimal places'),
    (r'\task Identify the material of two of your objects.',
     r'Own densities, each matched to the closest known density. e.g.\ The sinker\textquotesingle s density was 8.85\,g/cm\textsuperscript{3}, closest to copper (8.9\,g/cm\textsuperscript{3}), so it is probably copper.'),
    (r'\task Was your prediction about the densest object correct?',
     r'Name the object with the highest density in the table, quote its density with the unit, and say whether it was the one predicted. e.g.\ Yes: the sinker had the highest density, 8.85\,g/cm\textsuperscript{3}.'),
    (r'\task Which of your objects would float in water',
     r'Any object with a density less than 1.0\,g/cm\textsuperscript{3} would float. Objects that sank in the cylinder must be denser than water: compare each density with 1.0.'),
    (r'\pt{a}An air bubble stuck to an object as it went into the water.',
     r'Too small. The bubble pushes up the water too, so the volume reading is too big; dividing the mass by a bigger volume gives a smaller density.'),
    (r'\pt{b}Suggest one way to make the volume measurements more accurate.',
     r'Jiggle the thread to free any bubbles; read at eye level, at the bottom of the meniscus; or use a narrower cylinder with finer markings.'),
    (r'\task Write a conclusion for this experiment in the third person.',
     r'e.g.\ The densities of the objects were measured by displacement. The densest object was the sinker, at 8.85\,g/cm\textsuperscript{3}, closest to copper. The marble (2.5\,g/cm\textsuperscript{3}) was probably glass. None of the objects would float, because every density was greater than 1.0\,g/cm\textsuperscript{3}.'),
    (r'\exttask A cork floats, so you cannot sink it',
     r'Tie the cork to a sinker. Measure the rise with the sinker alone, then with the sinker and cork together. The cork\textquotesingle s volume is the difference. (Or push it under with a thin pin, whose own volume is tiny.)'),
    (r'\exttask A student uses a 100\,mL measuring cylinder with 10\,mL markings',
     r'The water rises only 2\,mL, much less than one 10\,mL marking, so the change cannot be read accurately. Use a small cylinder with fine markings, or measure 20 buttons together and divide by 20.'),
    (r'\pt{a}Calculate its density.', r'$D = \dfrac{45}{18} = 2.5$\,g/cm\textsuperscript{3}'),
    (r'\pt{b}Explain why an overflow can is useful',
     r'The object only has to fit in the can, not in a measuring cylinder. The water it pushes out is caught and measured.'),
    (r'\task Fill in the \emph{End of unit} column of your skills tracker',
     r'Answers will vary. e.g.\ PA2 has improved most: I can now draw a line graph with even scales. Next I will work on EV3, saying how an error changes my result.'),
]

# ── Drawings and graphs ───────────────────────────────────────────────────────
RED = r'line width=0.6pt, draw=AnsRed'


def particles(pts, r=0.17):
    return '\n'.join(r'\draw[%s, fill=white] (%.2f,%.2f) circle (%.2f);' % (RED, x, y, r) for x, y in pts)


SP = 0.36
solid = [(c * SP, r * SP) for r in range(4) for c in range(6)]
rnd = random.Random(7)
liquid = []
for r in range(4):
    for c in range(6):
        liquid.append((c * SP + (0.11 if r % 2 else -0.02) + rnd.uniform(-0.04, 0.04),
                       r * 0.33 + rnd.uniform(-0.03, 0.03)))
during = solid[:12] + [(x, y + 0.08) for x, y in liquid[12:]]


def tube(pts, label):
    return (r'\begin{scope}[shift={({\AW/2-0.95},0.75)}]' '\n'
            r'\draw[AnsRed, line width=0.8pt] (-0.35,1.75) -- (-0.35,-0.3) -- (2.2,-0.3) -- (2.2,1.75);' '\n'
            + particles(pts) + '\n'
            r'\node[text=AnsRed, font=\scriptsize, align=center] at (0.92,2.25) {%s};' % label + '\n'
            r'\end{scope}')


AXES = r'''\draw[AnsRed, line width=0.8pt, ->] (2,1.5) -- (14,1.5);
\draw[AnsRed, line width=0.8pt, ->] (2,1.5) -- (2,13.3);
\foreach \t in {0,...,10}{\draw[AnsRed] (\t+2,1.5) -- (\t+2,1.35) node[below, font=\scriptsize, text=AnsRed] {\t};}
\foreach \T in {0,10,...,100}{\draw[AnsRed] (2,1.5+\T/10) -- (1.85,1.5+\T/10) node[left, font=\scriptsize, text=AnsRed] {\T};}
\node[text=AnsRed, font=\small] at (7,0.55) {Time (minutes)};
\node[text=AnsRed, font=\small, rotate=90] at (0.75,6.5) {Temperature (\textdegree C)};
\node[text=AnsRed, font=\small\bfseries] at (8,14.1) {The temperature of water as it is heated};'''
HEAT = [18, 27, 36, 45, 53, 61, 69, 77, 84, 91, 97]
heat_pts = ' -- '.join('(%d,%.2f)' % (t + 2, 1.5 + T / 10) for t, T in enumerate(HEAT))
heat_x = '\n'.join(r'\draw[AnsRed, line width=0.8pt] (%.2f,%.2f) -- ++(0.24,0.24) (%.2f,%.2f) -- ++(-0.24,0.24);'
                   % (t + 2 - 0.12, 1.5 + T / 10 - 0.12, t + 2 + 0.12, 1.5 + T / 10 - 0.12) for t, T in enumerate(HEAT))

DRAWS = [
    # Task 2.1: the heating data as a line graph, points joined
    (r'\task A student heated 150\,mL of water and recorded its temperature every minute.',
     AXES + '\n' + heat_x + '\n' + r'\draw[AnsRed, line width=0.6pt] ' + heat_pts + ';\n'
     r'\node[anchor=north west, text=AnsRed, font=\small, align=left, text width=5cm] at (2.6,13.0) '
     r'{A line of best fit would look hardly different: the points already lie on a smooth curve that bends slightly as the water gets hotter.};'),
    # Task 2.2: the expected shape (prediction)
    (r'\task Sketch what you think the temperature of the coconut oil will do as it cools',
     r'''\draw[AnsRed, line width=0.6pt] (0.5,{\AH-0.6}) -- (0.5,0.5) -- ({\AW-0.3},0.5);
\draw[AnsRed, line width=1pt] (0.6,{\AH-0.9}) .. controls (1.3,2.4) and (1.6,2.0) .. (2.3,1.9) -- (4.1,1.9) .. controls (4.8,1.85) and (5.2,1.2) .. ({\AW-0.5},0.9);
\node[text=AnsRed, font=\scriptsize] at (3.2,2.25) {plateau: freezing};
\node[text=AnsRed, font=\scriptsize\itshape] at ({\AW-1.0},{\AH-1.0}) {e.g.};'''),
    # Task 2.4: the expected shape of the cooling curve
    (r'\task Draw a cooling curve of your results.',
     r'''\drawnote{Expected shape only: plot the class\textquotesingle s own readings, with a smooth line of best fit.}
\draw[AnsRed, line width=0.8pt, ->] (2,1.5) -- (15.2,1.5);
\draw[AnsRed, line width=0.8pt, ->] (2,1.5) -- (2,11.5);
\foreach \t in {0,...,12}{\draw[AnsRed] (\t+2,1.5) -- (\t+2,1.35) node[below, font=\scriptsize, text=AnsRed] {\t};}
\foreach \T in {0,5,...,40}{\draw[AnsRed] (2,{1.5+\T/4}) -- (1.85,{1.5+\T/4}) node[left, font=\scriptsize, text=AnsRed] {\T};}
\node[text=AnsRed, font=\small] at (8,0.55) {Time (minutes)};
\node[text=AnsRed, font=\small, rotate=90] at (0.75,6.5) {Temperature (\textdegree C)};
\draw[AnsRed, line width=1.1pt] (2,{1.5+40/4}) .. controls (3.0,{1.5+30/4}) and (3.8,{1.5+25/4}) .. (5,{1.5+24/4}) -- (10,{1.5+20/4}) .. controls (11,{1.5+17/4}) and (12.2,{1.5+10/4}) .. (14,{1.5+7/4});
\draw[AnsRed, dashed] (2,{1.5+24/4}) -- (5,{1.5+24/4});
\node[text=AnsRed, font=\small, align=center] at (7.6,{2.6+24/4}) {plateau a little below 25\,\textdegree C, sloping gently:\\ the coconut oil is freezing};
\node[text=AnsRed, font=\small] at (4.9,{1.5+33/4}) {falls quickly};
\node[text=AnsRed, font=\small] at (13.2,{1.5+15/4}) {falls again};
\node[text=AnsRed, font=\small\bfseries] at (8,{\AH-1.6}) {The temperature of coconut oil as it cools};'''),
    # Task 2.8: particle diagrams before, during and after the plateau (24 each)
    (r'\task Draw particle diagrams of the coconut oil before, during and after the plateau.',
     tube(liquid, r'jumbled, touching')),
    (r'{\small Before: liquid}', tube(during, r'some in a pattern')),
    (r'{\small During: freezing}', tube(solid, r'regular pattern')),
]
