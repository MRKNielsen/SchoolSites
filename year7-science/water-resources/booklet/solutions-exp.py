# Answers for the Water Cycle and Resources Experiment Booklet (Solutions copy):
# Experiment 1 (Water Cycle in a Bag) and Experiment 2 (Household Energy Audit).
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
    (r'& Sunlight through the window & & \\', [r'The Sun', r'The energy that drives evaporation']),
    (r'& Water vapour in the air of the bag & & \\', [r'Water vapour in the air', r'Evaporation']),
    (r'& Droplets on the top of the bag & & \\', [r'Clouds', r'Condensation']),
    (r'& Drops running down the sides & & \\', [r'Rain', r'Precipitation']),
    # Results: observations of the two bags (the class's own; the pattern is the expected one)
    (r'& Day 0 & & & \\', [r'own record', r'no droplets yet', r'no droplets']),
    (r'& Day 1 & & & \\', [r'own record', r'e.g.\ a few droplets at the top', r'e.g.\ almost no droplets']),
    (r'& Day 2 & & & \\', [r'own record', r'e.g.\ more droplets at the top', r'e.g.\ almost no droplets']),
    (r'& Day 3 & & & \\', [r'own record', r'e.g.\ droplets, some running down', r'e.g.\ almost no droplets']),
    (r'& Day 4 & & & \\', [r'own record', r'e.g.\ many droplets, drops run down', r'e.g.\ a few tiny droplets']),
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
    # ── Experiment 1: Water Cycle in a Bag ────────────────────────────────────
    (r'Rewrite this observation so that it is precise',
     r'A layer of blue water about 3\,cm deep lay along the bottom of the bag, from one side to the other.'),
    (r"A map of Melbourne's train lines is a model.",
     r'Strength: it shows which stations each line stops at and where the lines meet, so you can plan a trip.\newline Limitation: distances and directions are not to scale, and it does not show streets or how long a trip takes.'),
    (r'\task Predict what you will see inside a bag taped to a sunny window',
     r'e.g.\ The sunny bag will have droplets of water on the inside, near the top, because the Sun\textquotesingle s energy makes the water evaporate and then condense. The cupboard bag will stay almost dry, because it gets very little energy.'),
    (r'\task Describe where in the sunny bag you saw evidence of evaporation',
     r'Evaporation: the droplets at the top must have come from water that evaporated from the bottom. Condensation: small droplets formed near the top of the bag. Precipitation: larger drops ran down the sides. (Quote the observations from the table for each.)'),
    (r'\task Compare the sunny bag with the bag in the cupboard.',
     r'The sunny bag had many more droplets. Sunlight gives the water energy to evaporate. The cupboard bag got very little energy, so little water evaporated and few droplets formed.'),
    (r'\pt{a}Were they blue, or clear?', r'Clear.'),
    (r'\pt{b}Explain why. Use this to explain why rain is fresh water',
     r'Only the water evaporates; the colouring stays behind in the liquid. In the same way, water evaporates from the sea and the salt stays behind, so rain is fresh water.'),
    (r'\task The amount of water at the bottom of the bag hardly changed all week.',
     r'The bag is sealed, so no water can escape. Water that evaporates condenses at the top and runs back down: it goes round in a cycle, so the amount at the bottom stays almost the same.'),
    (r'\pt{a}Give one strength of the model.',
     r'It shows evaporation, condensation and precipitation happening in a closed system, driven by the Sun.'),
    (r'\pt{b}Give two limitations of the model.',
     r'Any two: it has no land, plants or groundwater; the \textquotedblleft sky\textquotedblright\ is a plastic wall a few centimetres away, not cold air high above; it is far smaller and faster than the real cycle; there is no wind to carry the vapour.'),
    (r'\exttask Plants release water vapour from their leaves',
     r'Seal a small potted plant (or a leafy sprig in a little water) in a large clear bag, beside a bag with no plant. Predict droplets inside the plant\textquotesingle s bag even though no water was poured in, because water vapour comes out of the leaves.'),
    (r"\exttask Earth's water cycle has been recycling",
     r'Like the sealed bag, Earth keeps its water: it evaporates, condenses and falls again, but almost none is lost to space or used up. So the same water goes round and round.'),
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


def bag(day):
    s = [r'\begin{scope}[shift={(-0.2,1.3)}]',
         r'\draw[%s, rounded corners=2pt] (1.3,0.45) rectangle (4.9,4.8);' % RED,
         r'\draw[%s] (1.3,4.35) -- (4.9,4.35);' % RED,
         r'\draw[%s, dashed] (1.3,1.45) -- (4.9,1.45);' % RED,
         r'\draw[%s] (2.0,4.0) circle (0.2) (3.4,3.9) .. controls (3.4,4.15) and (3.9,4.15) .. (3.9,3.9) -- cycle;' % RED,
         r'\node[anchor=west, text=AnsRed, font=\scriptsize, align=left, text width=2.8cm] at (5.05,0.95) {water at the bottom: clear blue, about 3\,cm deep};']
    if day == 0:
        s.append(r'\node[anchor=west, text=AnsRed, font=\scriptsize, align=left, text width=2.8cm] at (5.05,3.0) {no droplets yet};')
    else:
        for x, y in [(1.7, 3.55), (2.3, 3.45), (2.9, 3.6), (3.5, 3.4), (4.1, 3.55), (4.5, 3.3), (2.6, 3.1)]:
            s.append(r'\draw[%s, fill=white] (%.2f,%.2f) circle (0.07);' % (RED, x, y))
        for y in (2.9, 2.35):
            s.append(r'\draw[%s, fill=white] (4.75,%.2f) ellipse (0.07 and 0.13);' % (RED, y))
        s.append(r'\draw[AnsRed, ->, line width=0.6pt] (2.4,1.6) -- (2.4,2.8);')
        s.append(r'\node[anchor=west, text=AnsRed, font=\scriptsize] at (2.5,2.2) {evaporation};')
        s.append(r'\node[anchor=west, text=AnsRed, font=\scriptsize, align=left, text width=2.8cm] at (5.05,3.65) {droplets at the top (condensation)};')
        s.append(r'\node[anchor=west, text=AnsRed, font=\scriptsize, align=left, text width=2.8cm] at (5.05,2.55) {drops running down the side (precipitation)};')
    s.append(r'\end{scope}')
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
    (r'\task Sketch the sunny bag on the first day and on the last day.', bag(0)),
    (r'\nameline{Day 0}', bag(4)),
    (r'\task Draw a column graph of the winter energy use per day', GRAPH),
]
