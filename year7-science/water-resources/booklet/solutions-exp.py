# Answers for the Water Cycle and Resources Experiment Booklet (Solutions copy):
# Experiment 1 (Model of the Water Cycle) and Experiment 2 (Household Energy Audit).
# Build: python3 tools/make_solutions.py year7-science/water-resources/booklet/solutions-exp.py
# Model answers follow the slide decks (deck2 Experiment 1, deck6 Experiment 2)
# wherever they give one. Tables of a class's or a home's own measurements say
# what goes there; open answers carry a sample marked "e.g." or "Answers will vary".

STUDENT = 'Water_Resources_Experiment_Booklet_Yr7'

LABELS = [
    (r'pdftitle={Water Cycle and Resources — Experiment Booklet}',
     r'pdftitle={Water Cycle and Resources — Experiment Booklet (Solutions)}'),
    (r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Experiments 1--2}};',
     r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Experiments 1--2}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7}',
     r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

# The first row of each vocabulary table is already filled in for students.
VOCAB = {
    'evaporation': r'Liquid water turning into water vapour, a gas, using energy from the Sun.',
    'condensation': r'Water vapour cooling and turning back into tiny drops of liquid water.',
    'precipitation': r'Water falling from clouds as rain, hail or snow.',
    'limitation': r'Something a model leaves out or shows wrongly.',
    'power': r'How fast an appliance uses energy, measured in watts (W) or kilowatts (kW).',
    'kilowatt-hour': r'The energy a 1\,kW appliance uses in 1 hour. Electricity is sold in kWh.',
    'energy-rating-label': r'A label showing how much energy an appliance uses in a year. More stars means it uses less.',
    'standby': r'When an appliance is turned off with the remote but still plugged in and using a little power.',
}

ROWS = [(r'\label{voc:%s}' % k, [v]) for k, v in VOCAB.items()]
ROWS += [
    # Task 1.1: matching the model
    (r'& Warmth of the water & & \\', [r'Energy from the Sun', r'Gives the energy for evaporation']),
    (r'& Water vapour in the air of the beaker & & \\', [r'Water vapour in the air', r'Evaporation']),
    (r'& Ice on the watch glass & & \\', [r'Cold air high in the sky', r'Cools the vapour, so it condenses']),
    (r'& Droplets under the watch glass & & \\', [r'Clouds', r'Condensation']),
    (r'& Drops falling back into the water & & \\', [r'Rain', r'Precipitation']),
    # Results: the underside of each watch glass (the class's own; the pattern is the expected one)
    (r'& First minute & & \\', [r'e.g.\ a mist of tiny droplets under the ice', r'e.g.\ a faint mist, or still clear']),
    (r'& 5 minutes & & \\', [r'e.g.\ bigger droplets over most of the glass', r'e.g.\ a light mist of tiny droplets']),
    (r'& 10 minutes & & \\', [r'e.g.\ big drops at the lowest point; some fall', r'e.g.\ small droplets; none fall']),
    (r'& 20 minutes & & \\', [r'e.g.\ drops keep falling; the ice is melting', r'e.g.\ a few droplets; few or no drops fall']),
    # Task 2.1: energy per day
    (r'& LED light globe & 10 & 5 & & \\', [r'$0.01 \times 5 = 0.05$', r'$0.05 \times 30 = 1.5$']),
    (r'& Electric heater & 2000 & 3 & & \\', [r'$2 \times 3 = 6$', r'$6 \times 30 = 180$']),
    (r'& Phone charger & 5 & 3 & & \\', [r'$0.005 \times 3 = 0.015$', r'$0.015 \times 30 = 0.45$']),
    # Table 2.3: building design checklist (the answer to the yes / no column is the household's own)
    (r'& Ceiling insulation & & \\', [r'own', r'Keeps heat in during winter and out in summer, so less heating and cooling.']),
    (r'& Draught seals on doors & & \\', [r'own', r'Stop warm air leaking out in winter, so less heating is needed.']),
    (r'& Double-glazed windows & & \\', [r'own', r'Two layers of glass slow heat loss, so less heating and cooling.']),
    (r'& Main living area has north-facing windows & & \\', [r'own', r'Let in low winter sun to warm the room for free.']),
    (r'& All light globes are LEDs & & \\', [r'own', r'Same light for much less power (10\,W, not 50\,W).']),
    (r'& Solar panels on the roof & & \\', [r'own', r'Make electricity from sunlight, so less is bought from the grid.']),
]

BLANK_ROWS = [
    # Table 2.1: the classroom (typical ratings from the booklet's own table; counts and hours are the class's)
    (r'\thead{Appliance} & \thead{Number} & \thead{Power of each (W)}', 1, None, [
        [r'e.g.\ air conditioner', r'own', r'2500', r'own', r'$n \times 2.5 \times h$'],
        [r'e.g.\ desktop computer', r'own', r'100', r'own', r'$n \times 0.1 \times h$'],
        [r'e.g.\ laptop', r'own', r'40', r'own', r'$n \times 0.04 \times h$'],
        [r'e.g.\ fridge', r'own', r'150', r'24', r'$n \times 0.15 \times 24$'],
    ]),
]

SUBS = [
    # Table 2.2 is each student's own home: a note on the heading, adding no height
    (r'\subsubsection*{Table 2.2 --- My home}',
     r'\subsubsection*{Table 2.2 --- My home \hfill\raisebox{0pt}[0pt][0pt]{\textcolor{AnsRed}{\normalfont\small own home: ten appliances; kWh per day $=$ W $\div$ 1000 $\times$ hours}}}'),
]
# Table 2.2 rows are the student's own home audit
ALLOW_BLANK = [r'& & & & & & \\']

BOXES = [
    # ── Experiment 1: Model of the Water Cycle ─────────────────────────────────
    (r'Rewrite this observation so that it is precise',
     r'Small clear droplets, about 1\,mm across, covered the underside of the watch glass in a circle about 5\,cm wide, under the bag of ice.'),
    (r"A map of Melbourne's train lines is a model.",
     r'Strength: it shows which stations each line stops at and where the lines meet, so you can plan a trip.\newline Limitation: distances and directions are not to scale, and it does not show streets or how long a trip takes.'),
    (r'\task Predict what you will see on the underside of each watch glass',
     r'e.g.\ Watch glass A will be covered in droplets, and some drops will fall back into the water, because the ice makes the glass cold, so water vapour from the warm water condenses on it. Watch glass B will have only a few tiny droplets, because nothing cools it.'),
    (r'\task The warm water in the beaker stands for oceans',
     r'Some of the warm water was evaporating: its particles gained enough energy to escape from the surface as water vapour, a gas, which rose into the air in the beaker. This represents evaporation, which the Sun\textquotesingle s energy drives in the real cycle.'),
    (r'\task Explain what was happening to the air in the beaker',
     r'The air carried water vapour up to the watch glass. The ice made the glass cold, so the water vapour touching it lost energy and turned back into tiny drops of liquid water on the underside. This represents condensation: clouds forming in cold air high in the sky.'),
    (r'\task How was precipitation shown in this model?',
     r'The droplets joined into bigger drops at the lowest point of the watch glass until they were too heavy to hang on, then fell back into the water (e.g.\ drops were falling by 10 minutes). They cannot be melted ice: the ice is sealed in the bag on top of the glass, and the drops formed underneath it.'),
    (r'\task Compare the watch glass on Beaker A with',
     r'e.g.\ A had many more droplets, and big drops that fell; B had only a light mist of small droplets. The ice took energy from glass A, so the water vapour touching it lost energy quickly and much more of it condensed. Glass B was only a little cooler than the vapour, so less condensed.'),
    (r'\pt{a}Give one strength of the model.',
     r'It shows evaporation, condensation and precipitation in the right order, in a few minutes, with the same water going round in a cycle.'),
    (r'\pt{b}Give two limitations of the model.',
     r'Any two: the energy comes from warm tap water, not the Sun; the cold \textquotedblleft sky\textquotedblright\ is a watch glass a few centimetres above the water, cooled by ice, not cold air kilometres up; there is no land, plants or groundwater; it is far smaller and faster than the real cycle; it is not sealed, so some vapour escapes round the edge.'),
    (r'\exttask Plants release water vapour from their leaves',
     r'e.g.\ Replace the warm water with a small plant in damp soil, with plastic over the soil so no water can evaporate from it, and keep the ice on the watch glass. Predict droplets under the glass: water vapour coming out of the leaves would condense there.'),
    (r'\exttask Sea water is salty.',
     r'No. Only the water evaporates; the salt stays behind in the beaker, so the droplets are fresh water. In the same way, water evaporates from the sea and leaves its salt behind, so the clouds and rain it forms are fresh water.'),
    (r'\task Which skill will you focus on in Experiment 2?',
     r'Answers will vary. e.g.\ PA2: I will draw my axes with a ruler and choose an even scale that uses most of the grid before I plot any points.'),

    # ── Experiment 2: Household Energy Audit ──────────────────────────────────
    (r'A 120\,W television is on for 4 hours a day.',
     r'power: $120 \div 1000 = 0.12$\,kW\newline energy $= 0.12 \times 4 = 0.48$\,kWh per day'),
    (r'A friend says that leaving the TV on standby uses no electricity at all.',
     r'Trust the government website. The friend gives no evidence, but the website has nothing to sell and its figure comes from measuring appliances.'),
    (r'\task Which three appliances in your home use the most energy in winter?',
     r'Three appliances from Table 2.2, each with its kWh per day. Typical reasons: a heater, air conditioner, dryer or oven has a high power; a fridge runs all day, so its hours are long.'),
    (r'\pt{a}Total energy per day in winter and in summer:',
     r'Add up each kWh-per-day column. Two totals, each with the unit kWh. e.g.\ winter is higher because of heating.'),
    (r'\pt{b}Energy use goes up as the weather gets colder.',
     r'No. The cold does not use energy: heaters, dryers and lights on long dark evenings do. People turn them on because it is cold, so energy use goes up with the cold, but the appliances are the cause.'),
    (r'\task Melbourne has cold winters and hot summers.',
     r'It would need almost no heating, but much more cooling: air conditioners and fans, all year round. Its energy use would not drop in summer the way a Melbourne home\textquotesingle s does.'),
    (r'\task Choose two features from Table 2.3.',
     r'Any two. Ceiling insulation keeps heat in during winter and out in summer, so heaters and air conditioners run less. North-facing windows let in winter sunshine, which warms the living area for free. Draught seals stop warm air leaking out, so less heating is needed.'),
    (r'\pt{a}How much energy would Fridge B save in a year?',
     r'$450 - 300 = 150$\,kWh a year'),
    (r'\pt{b}Explain how the energy rating label helps the family choose.',
     r'Every fridge is tested the same way, so the family can compare them fairly: more stars and a lower kWh number means it costs less to run.'),
    (r'\task Write a recommendation to your household',
     r'e.g.\ The audit found that the household uses the most energy for heating: the electric heater uses 8\,kWh a day in winter. It is recommended that the heater is used less, and that draught seals are fitted, because less warm air will leak out. It is also recommended that the halogen globes are replaced with LEDs, because a 10\,W LED gives the same light as a 50\,W halogen globe. Finally, it is recommended that appliances are switched off at the wall, because standby can make up about 3\% of a home\textquotesingle s electricity use. (Own audit figures replace these.)'),
    (r'\task Write a new question about household energy use',
     r'e.g.\ How much energy does our fridge use in a hot week compared with a cold week?'),
    (r'\exttask A household replaces eight 50\,W halogen globes',
     r'Each globe saves 40\,W: $8 \times 40 = 320$\,W $= 0.32$\,kW\newline per day: $0.32 \times 5 = 1.6$\,kWh\newline per year: $1.6 \times 365 = 584$\,kWh\newline money: $584 \times 0.30 = \$175.20$ a year'),
    (r'\exttask Solar panels make the most electricity in the middle of the day',
     r'Run the dishwasher, washing machine or pool pump in the middle of the day, or on a timer. Store the daytime electricity in a home battery (or heat the hot-water tank with it) for the evening.'),
    (r'\task Fill in the \emph{End of unit} column of your skills tracker',
     r'Answers will vary. e.g.\ PA2 has improved most: I can now draw a column graph with labelled axes and a title. Next I will work on EV3, saying how an error changes my result.'),
]

# ── Drawings and graphs ───────────────────────────────────────────────────────
RED = r'line width=0.7pt, draw=AnsRed'


def diagram2d():
    """Task 1.3: Beaker A as a 2D scientific diagram (the booklet's own equipment shapes)."""
    return '\n'.join([
        r'\solred',
        r'\begin{scope}[shift={({\AW/2-4.6},{\AH/2-3.4})}, scale=1.9]',
        r'\eqBeaker',
        r'\draw[eq] (0,0.55) -- (1.8,0.55);',
        r'\begin{scope}[shift={(-0.2,2.45)}]\eqWatchGlass\end{scope}',
        r'\draw[eq] (0.28,2.62) .. controls (0.1,3.3) and (0.6,3.55) .. (0.82,3.45) -- (0.74,3.78) -- (1.06,3.78) -- (0.98,3.45) .. controls (1.2,3.55) and (1.7,3.3) .. (1.52,2.62) .. controls (1.2,2.52) and (0.6,2.52) .. cycle;',
        r'\foreach \x/\y/\a in {0.62/2.85/15,0.98/2.8/-10,1.3/2.88/30,0.82/3.15/40,1.15/3.15/5}{\draw[AnsRed, line width=0.5pt, rotate around={\a:(\x,\y)}] (\x-0.11,\y-0.11) rectangle (\x+0.11,\y+0.11);}',
        r'\eqlab{(1.45,3.2)}{(2.5,3.5)}{plastic bag of crushed ice}',
        r'\eqlab{(1.95,2.75)}{(2.5,2.75)}{watch glass}',
        r'\eqlab{(1.8,1.6)}{(2.5,1.6)}{250\,mL beaker}',
        r'\eqlab{(1.5,0.3)}{(2.5,0.3)}{50\,mL warm water (about 40\,\textdegree C)}',
        r'\node[text=AnsRed, font=\small\bfseries] at (0.9,-0.45) {Beaker A: a model of the water cycle};',
        r'\end{scope}',
        r'\node[anchor=north west, text=AnsRed, font=\small, align=left, text width={(\AW-0.8)*1cm}] at (0.4,{\AH-0.4}) {Side-on, outline only, ruler lines, each piece labelled with a label line. Beaker B is the same with no bag of ice.};',
    ])


def glass(t):
    """Task 1.4: the underside of watch glass A at 1, 5 and 10 minutes."""
    s = [r'\begin{scope}[shift={({\AW/2-2.08},{\AH-3.9})}, scale=1.3]',
         r'\draw[AnsRed, line width=0.8pt] (0,0.45) .. controls (0.8,-0.1) and (2.4,-0.1) .. (3.2,0.45);',
         r'\draw[AnsRed, line width=0.6pt] (0.9,0.38) .. controls (0.75,1.1) and (1.4,1.25) .. (1.6,1.18) .. controls (1.8,1.25) and (2.45,1.1) .. (2.3,0.38);',
         r'\node[text=AnsRed, font=\scriptsize] at (1.6,0.75) {ice};']
    if t == 1:
        for x in (1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 1.15, 1.4, 1.65, 1.9, 2.15):
            y = -0.02 if x in (1.0, 1.25, 1.5, 1.75, 2.0, 2.25) else -0.1
            s.append(r'\fill[AnsRed] (%.2f,%.2f) circle (0.025);' % (x, y + 0.06 * abs(x - 1.6)))
        note = r'A mist of tiny droplets on the underside, under the ice.'
    elif t == 5:
        for x in (0.5, 0.85, 1.2, 1.6, 2.0, 2.35, 2.7):
            y = 0.18 * ((x - 1.6) / 1.6) ** 2 * 4 - 0.02
            s.append(r'\draw[AnsRed, line width=0.5pt] (%.2f,%.2f) circle (0.08);' % (x, y - 0.06))
        note = r'Bigger droplets over most of the glass. Some have joined up.'
    else:
        for x in (0.7, 1.1, 2.1, 2.5):
            y = 0.18 * ((x - 1.6) / 1.6) ** 2 * 4 - 0.02
            s.append(r'\draw[AnsRed, line width=0.5pt] (%.2f,%.2f) circle (0.09);' % (x, y - 0.08))
        s.append(r'\draw[AnsRed, line width=0.6pt] (1.6,-0.05) .. controls (1.42,-0.3) and (1.45,-0.45) .. (1.6,-0.45) .. controls (1.75,-0.45) and (1.78,-0.3) .. (1.6,-0.05);')
        s.append(r'\draw[AnsRed, line width=0.6pt] (1.6,-0.9) .. controls (1.47,-1.08) and (1.5,-1.2) .. (1.6,-1.2) .. controls (1.7,-1.2) and (1.73,-1.08) .. (1.6,-0.9);')
        s.append(r'\draw[AnsRed, ->, line width=0.6pt] (1.95,-0.75) -- (1.95,-1.35);')
        note = r'Big drops gather at the lowest point. Some fall back into the water (precipitation).'
    s.append(r'\end{scope}')
    s.append(r'\node[anchor=north west, text=AnsRed, font=\small, align=left, text width={(\AW-0.8)*1cm}] at (0.4,{\AH-6.2}) {%s};' % note)
    s.append(r'\node[anchor=north west, text=AnsRed, font=\scriptsize] at (0.4,{\AH-0.35}) {watch glass A, side-on};')
    return '\n'.join(s)


GRAPH = r'''\draw[AnsRed, line width=0.8pt, ->] (2,1.2) -- ({\AW-0.5},1.2);
\draw[AnsRed, line width=0.8pt, ->] (2,1.2) -- (2,{\AH-1.2});
\foreach \k in {0,2,4,6,8}{\draw[AnsRed] (2,{1.2+0.6*\k}) -- (1.85,{1.2+0.6*\k}) node[left, font=\scriptsize, text=AnsRed] {\k};}
\node[text=AnsRed, fill=white, inner sep=1pt, font=\small, rotate=90] at (0.55,{(\AH+0.2)/2}) {Energy per day in winter (kWh)};
\node[text=AnsRed, fill=white, inner sep=1pt, font=\small] at ({\AW/2+1},0.5) {Appliance (tallest column first)};
\node[text=AnsRed, fill=white, inner sep=1pt, font=\small\bfseries] at ({\AW/2+1},{\AH-0.5}) {Winter energy use per day: six biggest users};
\draw[AnsRed, line width=0.8pt, fill=white] (3,1.2) rectangle (4.6,{1.2+0.6*8});
\node[text=AnsRed, font=\scriptsize] at (3.8,{1.2+0.6*8+0.3}) {heater};
\node[anchor=north west, text=AnsRed, fill=white, inner sep=2pt, font=\small, align=left, text width=9cm] at (6.2,{\AH-1.5}) {Own data from Table 2.2: one column for each of the six biggest users, tallest first. e.g.\ the example heater, 8\,kWh a day, is the column shown. Even widths, even scale, both axes labelled, and a title.};'''

DRAWS = [
    (r'\task Figure~E1.1 shows the equipment in 3D.', diagram2d()),
    (r'\task Sketch the underside of Beaker A', glass(1)),
    (r'\nameline{First minute}', glass(5)),
    (r'\nameline{5 minutes}', glass(10)),
    (r'\task Draw a column graph of the winter energy use per day', GRAPH),
]
