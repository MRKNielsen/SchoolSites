# Answers for the Science Skills and Safety Experiment Booklet (Solutions copy).
# Build: python3 tools/make_solutions.py year7-science/science-skills/booklet/solutions-exp.py
# Model answers follow the unit's slide decks (deck2, deck3, deck6) wherever
# they give one. Results that depend on a class's own measurements carry the
# decks' example results, marked "e.g.", or a note on what to look for.

STUDENT = 'Science_Skills_Experiment_Booklet_Yr7'

LABELS = [
    (r'pdftitle={Science Skills and Safety — Experiment Booklet}',
     r'pdftitle={Science Skills and Safety — Experiment Booklet (Solutions)}'),
    (r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Experiments 1--3}};',
     r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Experiments 1--3}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7}',
     r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

# ── Key vocabulary (definitions from the decks' vocabulary slides) ─────────────
ROWS = [
    (r'\label{voc:risk}', [r'The chance that a hazard actually causes harm, and how bad the harm would be.']),
    (r'\label{voc:control}', [r'Something you do or use to make a hazard less likely to cause harm, such as safety glasses or a fire blanket.']),
    (r'\label{voc:equipment}', [r'The tools a scientist uses to do an experiment, such as a beaker or a Bunsen burner.']),
    (r'\label{voc:scientific-diagram}', [r'A simple, flat (2D) outline of equipment, drawn in pencil with a ruler and labelled, that shows how an experiment is set up.']),
    (r'\label{voc:volume}', [r'The amount of space something takes up, measured in millilitres (mL) or litres (L).']),
    (r'\label{voc:meniscus}', [r'The curved surface of a liquid in a narrow container. Read the scale at the bottom of the curve.']),
    (r'\label{voc:tare}', [r'To set a balance to zero, so it shows the mass of only what is added next.']),
    (r'\label{voc:precision}', [r'How finely a measurement can be read, and how closely repeated measurements agree.']),
    (r'\label{voc:thermometer}', [r'An instrument that measures temperature.']),
    (r'\label{voc:interval}', [r'The equal gap of time between one reading and the next, such as one minute.']),
    (r'\label{voc:safety-flame}', [r'The yellow, wavy Bunsen flame you get with the air hole closed. It is easy to see; use it whenever you are not heating.']),
    (r'\label{voc:heating-flame}', [r'The blue Bunsen flame you get with the air hole open. It is very hot and hard to see.']),

    # ── Experiment 1 · Results Part 1: equipment stations ─────────────────────
    (r'\eqcell{\eqFlask}', [r'Conical flask', r'Holding and swirling liquids without spilling; its narrow neck takes a funnel or a stopper.']),
    (r'\eqcell{\eqTestTube}', [r'Test tube', r'Holding, mixing and heating small amounts of a substance.']),
    (r'\eqcell[0.42]{\eqCylinder}', [r'Measuring cylinder', r'Measuring the volume of a liquid accurately.']),
    (r'\eqcell{\eqFunnel}', [r'Filter funnel', r'Holding filter paper to separate a solid from a liquid; pouring into a narrow neck.']),
    (r'\eqcell{\eqBasin}', [r'Evaporating basin', r'Heating a solution so the water evaporates and leaves the solid behind.']),
    (r'\eqcell{\eqTripod}', [r'Tripod and gauze mat', r'Holding a beaker steady above a Bunsen burner; the gauze spreads the heat.']),
    (r'\eqcell{\eqBunsen}', [r'Bunsen burner', r'Heating, with a gas flame that can be made hotter or safer.']),
    (r'\eqcell[0.42]{\eqThermometer}', [r'Thermometer', r'Measuring temperature.']),
    (r'\eqcell[0.42]{\eqStand}', [r'Retort stand and clamp', r'Holding equipment such as a test tube or thermometer steady in place.']),

    # ── Experiment 1 · Results Part 2: safety equipment hunt ─────────────────
    (r'& Fire extinguisher &', [r'e.g.\ beside the exit door', r'Fire: puts out a fire too big for the fire blanket']),
    (r'& Eyewash station &', [r'e.g.\ at the sink', r'Chemicals or dust in the eye: rinses them out for at least 10 minutes']),
    (r'& Safety shower &', [r'e.g.\ near the exit door', r'Chemicals on the body or clothing: washes them off']),
    (r'& First-aid kit &', [r"e.g.\ on the teacher's bench", r'Small cuts and burns: dressings and cold packs']),
    (r'& Emergency gas shut-off &', [r'e.g.\ red button by the door', r'Gas leaks and fires: turns off the gas to every bench at once']),
    (r'& Safety glasses &', [r'e.g.\ cabinet by the door', r'Splashes and flying glass: protect the eyes']),
    (r'& Broken-glass bin &', [r'e.g.\ beside the sink', r'Cuts from broken glass: keeps it out of the normal bin']),
    (r'& Spill kit &', [r'e.g.\ under the sink', r'Spilt chemicals or water: soaks them up so no one slips or is burnt']),

    # ── Experiment 1 · Task 1.4: hazards and controls ─────────────────────────
    (r"& A chemical splashes into someone's eye &", [r'Wear safety glasses; if it happens, use the eyewash station.']),
    (r'& A beaker is knocked off the bench and breaks &', [r'Keep glassware away from the bench edge; tell the teacher, and put the pieces in the broken-glass bin.']),
    (r'& Water is spilt on the floor &', [r'Wipe it up straight away (spill kit or paper towel) and warn others so no one slips.']),
    (r"& A student's sleeve catches fire &", [r'Tuck in loose sleeves; if it happens, stop, drop and roll, or use the fire blanket.']),

    # ── Experiment 3 · Task 3.1: parts of a Bunsen burner ─────────────────────
    (r'& B & \\', [r'Collar']),
    (r'& C & \\', [r'Air hole']),
    (r'& D & \\', [r'Base']),
    (r'& E & \\', [r'Gas tube']),

    # ── Experiment 3 · Task 3.4: variables ────────────────────────────────────
    (r'& Dependent & What we measure &', [r'Temperature of the water (\textdegree C)']),
    (r'& Controlled (1) & What we keep the same &', [r'Volume of water (150\,mL)']),
    (r'& Controlled (2) & What we keep the same &', [r'The same heating flame (air hole fully open), or the same beaker']),

    # ── Experiment 3 · Task 3.5: risk assessment ──────────────────────────────
    (r'& Hair or clothing catches the Bunsen flame &',
     [r'Tie hair back, tuck in sleeves; use the safety flame when not heating', r'Stop, drop and roll, or use the fire blanket; tell the teacher']),
    (r'& Gas escapes from the tap &',
     [r'Check the tube for cracks and push it on firmly; turn the tap off when finished', r'Turn the gas off, no flames, tell the teacher']),
    (r'& The glass thermometer breaks &',
     [r"Don't stir with it; lay it where it can't roll off", r"Don't touch the glass; tell the teacher; broken-glass bin"]),

    # ── Experiment 3 · Results (the deck's example results) ───────────────────
    (r'  & 0 & & \\', [r'e.g.\ 17', r'Water still and clear']),
    (r'  & 1 & & \\', [r'25', r'No change to see']),
    (r'  & 2 & & \\', [r'34', r'Tiny bubbles on the bottom of the beaker']),
    (r'  & 3 & & \\', [r'43', r'More tiny bubbles']),
    (r'  & 4 & & \\', [r'52', r'Bubbles rise from the bottom']),
    (r'  & 5 & & \\', [r'60', r'First wisps of steam']),
    (r'  & 6 & & \\', [r'68', r'Steam rising; a faint hissing sound']),
    (r'  & 7 & & \\', [r'76', r'Bubbles getting bigger']),
    (r'  & 8 & & \\', [r'84', r'Lots of steam']),
    (r'  & 9 & & \\', [r'90', r'Large bubbles reach the surface']),
    (r'  & 10 & & \\', [r'95', r'Water bubbling hard; close to boiling']),
]

# Tables whose rows repeat word for word, or that hold the class's own data
SEQ = [
    # Task 2.1 (cylinders) then Task 3.2 (thermometers)
    (r'  & (a) & & \\ \hline', [r'  & (a) & \ans{0.2} & \ans{6.4} \\ \hline', r'  & (a) & \ans{2} & \ans{98} \\ \hline']),
    (r'  & (b) & & \\ \hline', [r'  & (b) & \ans{2} & \ans{76} \\ \hline', r'  & (b) & \ans{1} & \ans{19} \\ \hline']),
    (r'  & (c) & & \\ \hline', [r'  & (c) & \ans{10} & \ans{180} \\ \hline', r'  & (c) & \ans{1} & \ans{$-3$} \\ \hline']),
    # Task 1.1: titles under the three drawings
    (r'\nameline{Title:}', [r'\nameline{Title: \ans{e.g.\ A test tube}}',
                            r'\nameline{Title: \ans{e.g.\ A measuring cylinder}}',
                            r'\nameline{Title: \ans{e.g.\ A filter funnel}}']),
]

OWN = r'\multicolumn{3}{c|}{\ans{own readings, every digit (to 0.01\,g)}} & \ans{mean of the three}'
SETUP = r'\multicolumn{3}{c|}{\ans{from your own set-up of B1--B4}}'
SUBS = [
    # Table A: the class's own measurements
    (r'  & Marble & & & & \\ \hline', r'  & Marble & ' + OWN + r' \\ \hline'),
    (r'  & Rubber stopper & & & & \\ \hline', r'  & Rubber stopper & ' + OWN + r' \\ \hline'),
    (r'  & 10 paper clips & & & & \\ \hline', r'  & 10 paper clips & ' + OWN + r' \\ \hline'),
    (r'  & 100\,mL beaker & & & & \\ \hline', r'  & 100\,mL beaker & ' + OWN + r' \\ \hline'),
    # Table B: the cylinders the teacher filled
    (r'  & B1 & & & \\ \hline', r'  & B1 & ' + SETUP + r' \\ \hline'),
    (r'  & B2 & & & \\ \hline', r'  & B2 & ' + SETUP + r' \\ \hline'),
    (r'  & B3 & & & \\ \hline', r'  & B3 & ' + SETUP + r' \\ \hline'),
    (r'  & B4 & & & \\ \hline', r'  & B4 & ' + SETUP + r' \\ \hline'),
    # Table C: the deck's example results (Task 2.5 model answer)
    (r'  & Markings on the 250\,mL beaker & & \\ \hline',
     r'  & Markings on the 250\,mL beaker & \ans{e.g.\ 37.60} & \ans{e.g.\ $37.60 - 35.00 = 2.60$} \\ \hline'),
    (r'  & 100\,mL measuring cylinder & & \\ \hline',
     r'  & 100\,mL measuring cylinder & \ans{own result} & \ans{between the other two} \\ \hline'),
    (r'  & 50\,mL measuring cylinder & & \\ \hline',
     r'  & 50\,mL measuring cylinder & \ans{e.g.\ 35.10} & \ans{e.g.\ $35.10 - 35.00 = 0.10$} \\ \hline'),
]

# ── Writing boxes ─────────────────────────────────────────────────────────────
BOXES = [
    # Experiment 1
    (r'\task Explain the difference between a \emph{hazard} and a \emph{risk}.',
     r'A hazard is anything that could cause harm: the Bunsen flame is a hazard. The risk is the chance that the hazard actually hurts someone, and how badly: the risk is high if long hair hangs near the flame, and low if hair is tied back and the burner is on the safety flame in the middle of the bench.'),
    (r'\task Scientists draw equipment as flat outlines',
     r'They are quick to draw, and anyone can see straight away how the experiment is set up, without shading or detail getting in the way. Everyone draws them the same way, so they are easy to read and to repeat.'),
    (r'\pt{a}Measuring exactly 35\,mL of water.', r'Measuring cylinder'),
    (r'\pt{b}Heating 100\,mL of water.', r'Beaker'),
    (r'\pt{c}Separating sand from water.', r'Filter funnel'),
    (r'\pt{d}Holding a test tube above a flame.', r'Test-tube holder'),
    (r'\pt{e}Measuring how hot some water is.', r'Thermometer'),
    (r'\exttask A measuring cylinder is never heated over a Bunsen burner',
     r'A beaker is made to be heated: it is wide and squat, so it sits steady on a gauze mat. A measuring cylinder is made to measure accurately: it is tall and narrow, so it tips easily, and heating would stretch the glass and spoil its scale.'),
    (r'\task Which piece of equipment are you least sure about?',
     r'Answers will vary. e.g.\ The retort stand and clamp: I will look at the labelled diagram in my booklet and practise setting one up at the start of the next practical.'),

    # Experiment 2
    (r'A beaker has a mass of 48.20\,g. With water in it, the balance reads 83.65\,g.',
     r'mass of water $=$ (beaker $+$ water) $-$ beaker\newline $= 83.65 - 48.20 = 35.45$\,g'),
    (r'\readcyl{0}{25}{5}{5}{17}', None),   # placeholder, replaced below
    (r'You need 45\,mL of water. You have a 10\,mL, a 50\,mL and a 250\,mL measuring cylinder.',
     r'The 50\,mL cylinder. The 10\,mL cylinder is too small to hold 45\,mL. The 50\,mL and 250\,mL both hold it, but the 50\,mL has much smaller divisions, so it gives the most precise reading.'),
    (r'\task Explain the difference between mass and volume.',
     r'Mass is the amount of matter in an object, measured in grams (g). Volume is the amount of space it takes up, measured in millilitres (mL).'),
    (r'\task Look at your three trials for each object in Table A.',
     r'e.g.\ The trials for each object were within 0.01\,g of each other, so the balance gives very precise readings.'),
    (r'\pt{a}Which reading is the anomaly?', r'5.16\,g'),
    (r'\pt{b}Suggest what might have caused it.',
     r'The digits were swapped when it was written down (5.61 became 5.16), or the balance was not tared before the marble went on.'),
    (r'\pt{c}What should the group do about it before they calculate an average?',
     r'Measure the marble again, or leave the anomaly out of the average.'),
    (r'\task Which equipment measured 35\,mL of water most precisely in Table C?',
     r'e.g.\ The 50\,mL measuring cylinder: its water had a mass of 35.10\,g, only 0.10\,g from 35.00\,g, while the beaker\textquotesingle s was 2.60\,g away.'),
    (r'\task Why is the unit written once in each column heading',
     r'Every number in the column has the same unit, so writing it once in the heading keeps the table clear and easy to read.'),
    (r'\pt{a}Describe one mistake that gives a wrong reading, and how to avoid it.',
     r'Reading from above or below the water (parallax error): bend down so your eye is level with the water.'),
    (r'\pt{b}Describe a different mistake, and how to avoid it.',
     r'Reading the top of the meniscus: read the scale at the bottom of the curve. (Also: holding the cylinder up instead of standing it on the bench, or miscounting the scale.)'),
    (r'\task A beaker has a mass of 64.15\,g. With water in it, it has a mass of 112.40\,g.',
     r'mass of water $= 112.40 - 64.15 = 48.25$\,g'),
    (r'\exttask A kitchen scale reads to the nearest 1\,g.',
     r'The lab balance. The kitchen scale would show 6\,g, which is 0.35\,g out: a big part of such a small mass. The lab balance shows 5.65\,g.'),
    (r'\exttask A student measures 7\,mL of water in a 100\,mL measuring cylinder',
     r'7\,mL barely covers the base of a 100\,mL cylinder, and it can only be read to the nearest 1\,mL. The 10\,mL cylinder reads to 0.2\,mL, so its reading is five times as precise ($1 \div 0.2 = 5$).'),
    (r'\task Which skill on this page will you focus on in the next experiment?',
     r'Answers will vary. e.g.\ PA7: I will check each reading against the others as I record it, so I spot an anomaly while I can still measure again.'),

    # Experiment 3
    (r'\readtherm{0}{40}{10}{5}{24}', None),  # placeholder, replaced below
    (r'If the heating time is increased, the temperature of the water will \dots}',
     r'If the heating time is increased, the temperature of the water will increase, because the flame keeps adding energy to the water.'),
    (r'\task Describe the pattern in your results',
     r'e.g.\ As the time increased, the temperature increased. At 0 minutes it was 17\,\textdegree C and at 10 minutes it was 95\,\textdegree C.'),
    (r'\task Calculate how much the temperature rose in the first 3 minutes',
     r'e.g.\ first 3 minutes: $43 - 17 = 26$\,\textdegree C\newline last 3 minutes: $95 - 76 = 19$\,\textdegree C\newline No: it rose more slowly as the water got hotter.'),
    (r'\pt{a}What was the highest temperature you recorded?', r'e.g.\ 95\,\textdegree C'),
    (r'\pt{b}Compare it with 100\,\textdegree C',
     r'e.g.\ 95\,\textdegree C is 5\,\textdegree C below 100\,\textdegree C. The water may not have reached boiling in 10 minutes, or the thermometer was read too early, before its liquid stopped moving.'),
    (r'\task Was there any reading that did not fit the pattern?',
     r'e.g.\ No: each minute the temperature rose by a similar amount (5--9\,\textdegree C), with no reading that jumped or dropped. (If one did, the reader may have looked before the liquid stopped moving.)'),
    (r'\task Did your results support your hypothesis?',
     r'e.g.\ Yes. The temperature rose at every reading, from 17\,\textdegree C to 95\,\textdegree C, so the results support the hypothesis. (They support it; they do not prove it.)'),
    (r'\task Why must you wait for the thermometer reading to stop moving',
     r'While the liquid is still moving it has not reached the water\textquotesingle s temperature, so the reading is too low. Reading from above or below makes the liquid look higher or lower than it is (parallax error).'),
    (r'\task Suggest one change to the method that would make your results more precise',
     r'Use a digital temperature probe that reads to 0.1\,\textdegree C and records every minute by itself: the scale is finer and no one has to read it by eye at exactly the right moment.'),
    (r'\task Write a conclusion for this experiment in the third person.',
     r'e.g.\ As the heating time increased, the temperature of the water increased, from 17\,\textdegree C to 95\,\textdegree C. This supports the hypothesis.'),
    (r'\exttask Once water starts to boil, its temperature stops rising',
     r'Into turning the liquid water into steam (water vapour). The energy changes the water\textquotesingle s state instead of making it hotter.'),
    (r'\task Fill in the \emph{End of unit} column of your skills tracker',
     r'Answers will vary. e.g.\ PC4 has improved most: I now work out the scale before I read it. In The Particle Model I will work on PA5, describing the pattern with numbers.'),
]

# The two-part We do boxes (a value, then a reading) sit beside a figure, so
# their anchors are the question text of each part, made unique by a SUBS
# marker: \pt{a} / \pt{b} repeat in both experiments.
BOXES = [b for b in BOXES if b[1] is not None]
SUBS += [
    (r'''\pt{a}What is the value of one small division?
\workbox{2.2cm}
\pt{b}Read the volume of water.''',
     r'''\pt{a}What is the value of one small division?%cyl
\workbox{2.2cm}
\pt{b}Read the volume of water.'''),
    (r'''\pt{a}What is the value of one small division?
\workbox{2.2cm}
\pt{b}Read the temperature.''',
     r'''\pt{a}What is the value of one small division?%therm
\workbox{2.2cm}
\pt{b}Read the temperature.'''),
]
BOXES += [
    (r'\pt{a}What is the value of one small division?%cyl',
     r'15 and 20 are 5\,mL apart, with 5 spaces: $5 \div 5 = 1$\,mL'),
    (r'\pt{b}Read the volume of water.', r'17\,mL'),
    (r'\pt{a}What is the value of one small division?%therm',
     r'20 and 30 are 10\,\textdegree C apart, with 5 spaces: $10 \div 5 = 2$\,\textdegree C'),
    (r'\pt{b}Read the temperature.', r'24\,\textdegree C'),
]

# ── Drawing spaces ────────────────────────────────────────────────────────────
DRAWS = [
    # We do 1.1: a filter funnel in a conical flask
    (r'Draw a filter funnel sitting in the neck of a conical flask',
     r'''\solred
\begin{scope}[shift={({\AW/2-2.2},0.75)}, scale=0.72]
  \eqFlask
  \begin{scope}[shift={(0.025,2.2)}]\eqFunnel\end{scope}
  \eqlab{(1.36,3.6)}{(3.2,3.6)}{filter funnel}
  \eqlab{(1.6,0.9)}{(3.2,0.9)}{conical flask}
\end{scope}
\node[text=AnsRed, font=\footnotesize\bfseries] at ({\AW/2-1.1},0.35) {A filter funnel in a conical flask};'''),
    # Task 1.1: three pieces of equipment (any three; these are examples)
    (r'\task Choose three pieces of equipment from the stations.',
     r'''\solred
\begin{scope}[shift={({\AW/2-1.3},{\AH/2-2.1})}, scale=1.4]
  \eqTestTube
  \eqlab{(0.6,2.0)}{(1.25,2.0)}{test tube}
\end{scope}'''),
    (r'\drawbox{6cm}{}\nameline{Title: \ans{e.g.\ A measuring cylinder}}', None),
    (r'\drawbox{6cm}{}\nameline{Title: \ans{e.g.\ A filter funnel}}', None),
    # Task 1.2: the lab map (every lab differs: an example)
    (r"\task Draw a bird's-eye map of the lab",
     r'''\solred
\drawnote[\footnotesize]{Example only: every lab is different. Check for walls, doors and benches seen from above, each piece of safety equipment marked, and a key.}
\begin{scope}[shift={(0.6,0.5)}]
  \draw[AnsRed, line width=0.9pt] (3.2,0) -- (0,0) -- (0,5.4) -- (9.6,5.4) -- (9.6,0) -- (4.4,0);
  \node[text=AnsRed, font=\scriptsize] at (3.8,0.25) {door};
  \foreach \y in {1.2,2.6,4.0}{\draw[AnsRed, line width=0.6pt] (2.0,\y) rectangle (7.6,\y+0.6);}
  \node[text=AnsRed, font=\scriptsize] at (4.8,1.5) {bench};
  \draw[AnsRed, line width=0.6pt] (8.2,0.6) rectangle (9.3,1.6);
  \node[text=AnsRed, font=\scriptsize, align=center] at (8.75,1.1) {sink};
  \foreach \x/\y/\t in {2.6/0.3/FB, 4.9/0.3/FE, 1.0/0.5/SS, 8.75/2.0/EW, 9.1/4.9/K, 0.5/4.8/G, 1.2/2.6/SG, 7.9/0.35/BG, 8.6/0.25/SP}
    {\node[text=AnsRed, font=\scriptsize\bfseries, draw=AnsRed, circle, inner sep=0.8pt] at (\x,\y) {\t};}
\end{scope}
\node[anchor=north west, text=AnsRed, font=\scriptsize, align=left] at (10.9,{\AH-1.4}) {%
  \textbf{Key}\\ FB\ \ fire blanket\\ FE\ \ fire extinguisher\\ EW\ \ eyewash station\\ SS\ \ safety shower\\ K\ \ \ first-aid kit\\
  G\ \ \ gas shut-off\\ SG\ \ safety glasses\\ BG\ \ broken-glass bin\\ SP\ \ spill kit};'''),
]
DRAWS = [d for d in DRAWS if d[1] is not None]
# The three Task 1.1 boxes are identical in the source, so the second and third
# take their anchors from the titles the SEQ above puts after each one: the
# answer goes to the first drawing space at or after the anchor, so these
# anchors are the end of the previous minipage.
DRAWS += [
    (r'\nameline{Title: \ans{e.g.\ A test tube}}',
     r'''\solred
\begin{scope}[shift={({\AW/2-1.9},{\AH/2-2.35})}, scale=1.3]
  \eqCylinder
  \eqlab{(0.6,2.6)}{(1.05,2.6)}{measuring cylinder}
\end{scope}'''),
    (r'\nameline{Title: \ans{e.g.\ A measuring cylinder}}',
     r'''\solred
\begin{scope}[shift={({\AW/2-2.1},{\AH/2-1.55})}, scale=1.4]
  \eqFunnel
  \eqlab{(1.47,1.6)}{(2.05,1.6)}{filter funnel}
\end{scope}'''),
]
