# Answers for the Biodiversity and Ecosystems Experiment Booklet (Solutions copy):
# Experiments 1-5.
# Build: python3 tools/make_solutions.py year7-science/bio-ecosystems/booklet/solutions-exp.py
# Tables of a class's own measurements say "own"; open answers carry a sample
# marked "e.g." or "Answers will vary". No invented results.

STUDENT = 'Ecosystems_Experiment_Booklet_Yr7'

LABELS = [
    (r'pdftitle={Biodiversity and Ecosystems — Experiment Booklet}',
     r'pdftitle={Biodiversity and Ecosystems — Experiment Booklet (Solutions)}'),
    (r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Experiments 1--5}};',
     r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Experiments 1--5}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7}',
     r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = [
    # Experiment 1
    ('Respiration', r'The process in living cells that releases energy from food such as sugar; it can give off carbon dioxide gas.'),
    ('Micro-organism', r'A living thing too small to see without a microscope, such as yeast or bacteria.'),
    ('Control', r'A set-up that is the same as the others except for the one thing being tested.'),
    ('Circumference', r'The distance around the outside of a round object: here, around the balloon.'),
    # Experiment 2
    ('Feature', r'One part or characteristic of an organism that can be described, such as its shape, size or colour.'),
    ('Observable', r'Able to be seen or measured by anyone looking.'),
    ('Specimen', r'A sample of a living thing collected for study: here, one leaf.'),
    ('Margin', r'The edge of a leaf: smooth or toothed.'),
    # Experiment 3
    ('Biodiversity', r'The variety of living things in an area.'),
    ('Species richness', r'The number of different kinds of living things (species) in an area, not the total number.'),
    ('Sample', r'A small part of a site that is studied to stand for the whole site.'),
    ('Random sampling', r'Choosing where to sample by chance, so that the person doing the sampling cannot choose the interesting spots.'),
    # Experiment 4
    ('Structural adaptation', r'A physical feature of an organism\textquotesingle s body that helps it survive, such as the shape of a beak.'),
    ('Niche', r'The role an organism plays in its habitat: what it eats, where it lives and how it lives.'),
    ('Correlation', r'When two things change together. It does not show that one causes the other.'),
    ('Cause', r'When changing one thing makes another thing change.'),
    # Experiment 5
    ('Predator', r'An animal that hunts and eats other animals.'),
    ('Prey', r'An animal that is hunted and eaten by a predator.'),
    ('Introduced species', r'A species that people have brought into an area where it did not live naturally.'),
    ('Simulation', r'A model that imitates a real process, step by step, to show what happens over time.'),
]
ROWS = [(r'\label{voc:%s}' % w.lower().replace(' ', '-'), [d]) for w, d in VOCAB]

ROWS += [
    # ── Experiment 1 ─────────────────────────────────────────────────────────
    (r'& Control flask & \\', [r'Flask B: warm water and yeast, but no sugar']),
    (r'& Warm water spills & & \\',
     [r'Keep flasks in the middle of the bench; pour carefully', r'Wipe it up straight away so nobody slips; tell the teacher']),
    (r'& Someone is allergic to latex balloons & & \\',
     [r'Ask before the lesson; use latex-free balloons or gloves for that person', r'Stop handling the balloon, wash hands; tell the teacher']),
    (r'& A & & & & & \\', [r'own', r'own', r'own', r'own', r'own']),
    (r'& B & & & & & \\', [r'own', r'own', r'own', r'own', r'own']),
    (r'& C & & & & & \\', [r'own', r'own', r'own', r'own', r'own']),

    # ── Experiment 2 ─────────────────────────────────────────────────────────
    (r'& A bee or ant sting & & \\',
     [r'Look before you pick up leaves; keep away from nests and flowers with bees', r'Tell the teacher; anyone allergic follows their EpiPen plan']),
] + [
    (r'& %d & & & & & \\' % n, [r'own', r'own', r'own', r'own', r'own']) for n in range(1, 9)
] + [
    (r'& %d & & & \\' % n, [r'own', r'own', r'Yes or No']) for n in range(1, 9)
] + [
    # ── Experiment 3 ─────────────────────────────────────────────────────────
    (r'& A thrown quadrat hits someone & & \\',
     [r'Check nobody is behind you; toss gently, never throw hard', r'Tell the teacher; first aid if needed']),
    (r'& Mown oval & & & & \\', [r'own', r'own', r'own', r'mean of the three']),
    (r'& Garden bed & & & & \\', [r'own', r'own', r'own', r'mean of the three']),

    # ── Experiment 4 ─────────────────────────────────────────────────────────
    (r'& Tweezers & & & \\', [r'own', r'own', r'own']),
    (r'& Peg & & & \\', [r'own', r'own', r'own']),
    (r'& Spoon & & & \\', [r'own', r'own', r'own']),
    (r'& Straw & & & \\', [r'own', r'own', r'own']),
    (r'& Tweezers & & \\',
     [r'Superb fairy-wren', r'Small insects picked off leaves and the ground']),
    (r'& Peg & & \\',
     [r'Sulphur-crested cockatoo', r'Hard seeds and nuts, cracked with a strong beak']),
    (r'& Spoon & & \\',
     [r'Royal spoonbill', r'Small fish, shrimp and insects, swept through shallow water']),

    # ── Experiment 5: Table 5.1, 15 generations (the class's own simulation) ─
    (r'& \scaf{0} & \scaf{5} & \scaf{1} & 8 & & \\', [r'own', r'own']),
] + [
    (r'& %d & & & %d & & \\' % (g, g + 8), [r'own', r'own', r'own', r'own']) for g in range(1, 8)
]

BLANK_ROWS = [
    # Experiment 3: sources of error
    (r'Only three quadrats per site', 1, None, [
        [r'The quadrat was not really tossed at random (someone aimed at a spot)', r'Toss it over the shoulder with eyes closed, every time'],
        [r'Different people counted different kinds, or missed small ones such as ants', r'One person counts; use a hand lens; use the same names at both sites'],
    ]),
]

SEQ = [
    (r'  & Dependent & \\ \hline', [
        r'  & Dependent & \ans{Circumference of the balloon (cm) at each time} \\ \hline',
        r'  & Dependent & \ans{Species richness: the number of different kinds in a quadrat} \\ \hline',
        r'  & Dependent & \ans{Amount of food collected in 30\,s (grains, marbles or mL)} \\ \hline',
    ]),
    (r'  & Controlled & \\ \hline', [
        # Experiment 1
        r'  & Controlled & \ans{Amount of yeast (1 teaspoon) and volume of water (100\,mL)} \\ \hline',
        r'  & Controlled & \ans{Size of flask and balloon; time and way of measuring (every 5\,min, same place on the balloon)} \\ \hline',
        # Experiment 3
        r'  & Controlled & \ans{Size of quadrat (1\,m by 1\,m) and time spent searching (3\,min)} \\ \hline',
        r'  & Controlled & \ans{Number of quadrats (3) and how they are placed (random toss)} \\ \hline',
        # Experiment 4
        r'  & Controlled & \ans{Time (30\,s) and amount of each food at the start (50 grains, 20 marbles, 50\,mL)} \\ \hline',
        r'  & Controlled & \ans{Number of trials (3) and the same rules for every beak} \\ \hline',
    ]),
    (r'  & Sunburn & & \\ \hline', [
        r'  & Sunburn & \ans{Hat, sunscreen and shade breaks} & \ans{Move into the shade, drink water; tell the teacher} \\ \hline',
        r'  & Sunburn & \ans{Hat, sunscreen and shade breaks} & \ans{Move into the shade, drink water; tell the teacher} \\ \hline',
    ]),
]

SUBS = [
    # Experiment 3: lists of living things
    (r'  \rule{0pt}{4cm} & \\ \hline',
     r'  \begin{minipage}[t][4cm]{7.0cm}\ans{e.g.\ short broad grass, clover, a flat-weed, a small black ant}\end{minipage} & \begin{minipage}[t][4cm]{7.0cm}\ans{e.g.\ broad grass, thin grass, clover, flowering weed, slater, snail, earthworm, small black ant}\end{minipage} \\ \hline'),
    # Experiment 5: judge the model
    (r'  What it shows well & \rule{0pt}{1.6cm} \\ \hline',
     r'  What it shows well & \begin{minipage}[t][1.6cm]{10.0cm}\ans{How the two populations are linked: when rabbits increase, foxes increase a generation later, and then rabbits fall.}\end{minipage} \\ \hline'),
    (r'  What it leaves out (give two) & \rule{0pt}{2.2cm} \\ \hline',
     r'  What it leaves out (give two) & \begin{minipage}[t][2.2cm]{10.0cm}\ans{e.g.\ grass (food) for the rabbits; disease and weather; other prey for the foxes; real animals do not all breed once a generation.}\end{minipage} \\ \hline'),
    (r'  How to make it better & \rule{0pt}{1.6cm} \\ \hline',
     r'  How to make it better & \begin{minipage}[t][1.6cm]{10.0cm}\ans{e.g.\ add grass that runs out; add a disease rule; run it several times and average the results.}\end{minipage} \\ \hline'),
]
ALLOW_BLANK = []

BOXES = [
    # ── Experiment 1: Is Yeast Alive? ────────────────────────────────────────
    (r'Write a hypothesis for flask C',
     r'If the temperature of the water is decreased, the circumference of the balloon will increase more slowly, because the yeast respires more slowly when it is cold.'),
    (r'\task Write your hypothesis for flask A.',
     r'If the yeast has sugar and warm water, the circumference of the balloon will increase over 20 minutes, because the yeast uses the sugar for respiration and gives off carbon dioxide gas.'),
    (r'\task Describe what you saw in each flask',
     r'e.g.\ A: foam and bubbles on the top, a yeasty smell, the balloon inflated. B: very few bubbles, the balloon stayed almost flat. C: a few bubbles and little foam; the balloon grew slowly.'),
    (r'\task Describe the trend in flask A.',
     r'The circumference kept increasing: from (own start) cm at 0 minutes to (own end) cm at 20 minutes. (The example row rises from 6.0 to 18.0\,cm, an increase of 12.0\,cm.)'),
    (r'\task Flask B is a control.',
     r'Flask B has everything flask A has except the sugar, and its balloon hardly grew. So the warm water, the yeast on its own and the flask did not inflate the balloon: the sugar made the difference in flask A.'),
    (r'\task Explain the result in flask C.',
     r'The balloon grew less than in flask A. The cold water slowed the yeast, so it respired the sugar more slowly and gave off gas more slowly. Some growth shows the yeast was still alive.'),
    (r'\task Which life processes (MRS GREN)',
     r'Respiration: the yeast used the sugar and gave off gas (bubbles, inflated balloon). Nutrition: the yeast took in sugar as food. Excretion: the gas is a waste product given off. (Growth and reproduction: the foam, if the class saw it.)'),
    (r'\task Write a conclusion: state the trend, back it',
     r'The yeast with sugar in warm water made the balloon grow from (own) cm to (own) cm in 20 minutes, while flask B stayed close to its start. This supports the hypothesis. Giving off gas shows the yeast respires, so yeast is alive.'),
    (r'\exttask A student boils yeast',
     r'The balloon will hardly grow. Boiling kills the yeast, and dead yeast cannot respire the sugar. Living things carry out life processes such as respiration; dead things do not.'),
    (r'\task Which skill will you focus on in Experiment 2?',
     r'Answers will vary. e.g.\ PC2: I will name the controlled variables before I start, so my test is fair.'),

    # ── Experiment 2: Key the Schoolyard ─────────────────────────────────────
    (r"A student's key asks",
     r'\textquotedblleft Nice\textquotedblright{} is an opinion: different people would answer differently. A better question uses something anyone can see or measure: \emph{Is the leaf longer than 5\,cm?}'),
    (r'\task How many leaves did the other group identify',
     r'Answers will vary. e.g.\ Six of the eight were named correctly. Leaf 5 went wrong at the question \textquotedblleft Is the leaf big?\textquotedblright, because the other group did not agree what \textquotedblleft big\textquotedblright{} meant.'),
    (r'\task Rewrite that question',
     r'e.g.\ \emph{Is the leaf longer than 5\,cm?} It uses a number and a unit, so anyone gets the same answer.'),
    (r'\task A key is a \emph{model}',
     r'Does well: it separates every specimen into its own group using features anyone can see. Could not do: identify a leaf from a ninth plant that is not in the key; it would be forced into the wrong group.'),
    (r'\task Why should a key use features you can see',
     r'Anyone can check a feature by looking, so everyone gets the same answer. Where a leaf was found or the season may change, and are not part of the leaf. They would not help someone who finds the same leaf somewhere else.'),
    (r'\exttask Field guides to Australian birds',
     r'Colour changes with age, sex and season. A young bird is often duller than an adult, and a male may be brighter than a female, so the same species could look like three different birds. Size and bill shape change much less.'),
    (r'\task Which skill will you focus on in Experiment 3?',
     r'Answers will vary. e.g.\ PC6: I will record the length of each leaf with a ruler, and its unit, straight away.'),

    # ── Experiment 3: Quadrat Survey ─────────────────────────────────────────
    (r'The quadrat in the picture above holds',
     r'3. There are three different kinds: grass, a flowering weed and an ant. Count kinds, not individuals.'),
    (r'\task Write a hypothesis. \skr{QP1}',
     r'If the site is changed from the mown oval to a garden bed, the species richness will increase, because the garden bed has more kinds of plants, shelter and moisture for other living things.'),
    (r'\task Show your working for one average.',
     r'Check the example: $(4 + 6 + 5) \div 3 = 15 \div 3 = 5$ species'),
    (r'\task Which site had greater biodiversity?',
     r'Answers will vary. e.g.\ The garden bed: its average species richness was (own) species, compared with (own) species on the mown oval. Quote both averages with units.'),
    (r'\task Explain the difference between the sites.',
     r'Abiotic: mowing keeps plants short and removes shade and shelter, and the oval is more exposed and drier. Biotic: more kinds of plants in the garden bed give food and shelter to more kinds of insects and other animals.'),
    (r'\task Write a conclusion: the trend, the numbers',
     r'e.g.\ The garden bed had greater species richness than the mown oval: (own average) species compared with (own average) species. This supports / does not support the hypothesis.'),
    (r'\exttask Species richness counts kinds',
     r'Garden A is more diverse. Both have 9 kinds, but in Garden B one grass makes up 90\% of the individuals, so the others are rare. Richness only counts kinds; it does not show how evenly they are spread.'),
    (r'\task Which skill will you focus on in Experiment 4?',
     r'Answers will vary. e.g.\ PA2: I will label both axes with units and give my graph a title.'),

    # ── Experiment 4: Beaks and Food ─────────────────────────────────────────
    (r'Students who eat breakfast get higher test marks.',
     r'Not necessarily: it is a correlation. Something else could explain it, such as getting enough sleep, or having more support at home, which may also lead to higher marks.'),
    (r'\task Choose one food. Write a hypothesis',
     r'e.g.\ (rice) If the beak is changed from tweezers to a spoon, more rice will be collected in 30 seconds, because the spoon can scoop up many grains at once.'),
    (r'\task Which beak was best for each food?',
     r'Answers will vary. e.g.\ Rice: (own best beak), with its average. Marbles: (own best beak), with its average. Nectar: the straw, the only beak that could carry liquid. Quote the numbers from Table 4.1, with units.'),
    (r'\task Did the beak shape \emph{cause}',
     r'Yes, in the model. The beak was the only thing changed. The food, the 30 seconds and the rules were the same for every beak, and each was tried three times, so the difference was caused by the beak shape. Whether it also applies to real birds needs evidence from real birds.'),
    (r'\task Give two ways this model is different',
     r'Real birds do not hold their beaks in one hand, and a real beak, tongue and head work together. Real food moves and hides, birds feed with other birds competing, and they eat a mix of foods. Any two.'),
    (r'\task Write a conclusion for the food you chose',
     r'e.g.\ (rice) The spoon collected the most rice: (own average) grains, compared with (own average) for the tweezers. This supports / does not support the hypothesis.'),
    (r'\exttask On the Gal',
     r'Finches vary in beak depth. After the drought, those with deeper beaks could crack the large hard seeds that were left, so they survived and had young that inherited deep beaks. Beaks did not change by choice: the birds with the helpful feature simply lived and bred more.'),
    (r'\task Which skill will you focus on in Experiment 5?',
     r'Answers will vary. e.g.\ PA6: I will say \emph{correlation} unless I changed one thing myself and kept the rest the same.'),

    # ── Experiment 5: The Rabbit and Fox Model ───────────────────────────────
    (r'A globe is a model of Earth.',
     r'Shows well: the shape of Earth and where the continents and oceans are. Leaves out: real size, the detail of the land, weather, and people.'),
    (r'\task Describe the pattern of the rabbit line.',
     r'Answers will vary. e.g.\ The rabbits rose at first, from 5 at generation 0 to (own peak), then fell as the foxes increased, and then rose again: the line goes up and down in cycles.'),
    (r'\task What happened to the foxes soon after',
     r'The foxes increased a generation or two later. With more rabbits on the field, more foxes caught 3 or more, so they survived and had cubs.'),
    (r'\task What happened to the rabbits after the foxes increased?',
     r'The rabbits fell. More foxes meant more rabbits eaten each generation, so fewer were left to have babies.'),
    (r'\task Fox baiting is used',
     r'The rabbits would increase quickly, with no foxes to eat them, until they filled the field. Farmers could suffer because the rabbits eat crops and pasture, and damage the soil.'),
    (r'\exttask Calicivirus was released',
     r'e.g.\ Rule: after the hunt, remove one rabbit in every three. The rabbit numbers fall and stay lower. The foxes catch fewer than 3 rabbits each and die off, until rabbits recover and foxes return. (Own results go here.)'),
    (r'\task Look back over all five experiments.',
     r'Answers will vary. e.g.\ PA2 has improved: in Experiment 3 I forgot units on my axes, but in Experiment 5 my graph had a title, a key and labelled axes.'),
]


# ── Drawings ──────────────────────────────────────────────────────────────────
TXT = r'text=AnsRed, font=\scriptsize'


def columns_graph(ytop, step, yscale, bars, xlabel, ylabel, title, note):
    """Column graph. bars = [(label, height or None, solid?, placeholder height)]."""
    s = [r'\draw[AnsRed, line width=0.8pt, ->] (2,1.3) -- ({\AW-0.5},1.3);',
         r'\draw[AnsRed, line width=0.8pt, ->] (2,1.3) -- (2,{\AH-1.3});']
    v = 0
    while v <= ytop:
        s.append(r'\draw[AnsRed] (2,%.2f) -- (1.85,%.2f) node[left, font=\scriptsize, text=AnsRed, fill=white, inner sep=1pt] {%d};'
                 % (1.3 + v * yscale, 1.3 + v * yscale, v))
        v += step
    x0 = 3.4
    for i, (lab, h, solid, ph) in enumerate(bars):
        x = x0 + i * 3.0
        hh = (h if h is not None else ph) * yscale
        style = 'AnsRed, line width=0.8pt, fill=white' if solid else 'AnsRed, dashed, line width=0.8pt, fill=white'
        s.append(r'\draw[%s] (%.2f,1.3) rectangle (%.2f,%.2f);' % (style, x, x + 2.0, 1.3 + hh))
        s.append(r'\node[%s, fill=white, inner sep=1pt] at (%.2f,0.75) {%s};' % (TXT, x + 1.0, lab))
        s.append(r'\node[%s, fill=white, inner sep=1pt] at (%.2f,%.2f) {%s};'
                 % (TXT, x + 1.0, 1.3 + hh + 0.3, ('%g' % h) if h is not None else 'own'))
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small, rotate=90] at (0.6,{(\AH+0.2)/2}) {%s};' % ylabel)
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small] at ({\AW/2+1},0.2) {%s};' % xlabel)
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small\bfseries] at ({\AW/2+1},{\AH-0.45}) {%s};' % title)
    s.append(r'\node[anchor=north west, text=AnsRed, fill=white, inner sep=2pt, font=\small, align=left, text width=5.2cm] at ({\AW-6.0},{\AH-1.1}) {%s};' % note)
    return '\n'.join(s)


GRAPH3 = columns_graph(
    8, 2, 0.6, [(r'Mown oval', None, False, 3), (r'Garden bed', None, False, 5)],
    r'Site', r'Average species richness (species)',
    r'Average species richness at two sites',
    r'Own averages from Table 3.1. Dashed columns show where they go; the path-edge example is 5 species.')
GRAPH4 = columns_graph(
    15, 5, 0.36, [(r'Tweezers', None, False, 6), (r'Peg', None, False, 8), (r'Spoon', None, False, 11), (r'Straw', None, False, 3)],
    r'Beak', r'Average rice collected (grains)',
    r'Average rice collected in 30\,s by each beak',
    r'Own averages from Table 4.1. Dashed columns show where they go; chopsticks (11.3 grains) is the example.')

# Experiment 5: schematic of the two lines (shape only; the heights come from the class's own table)
import math


def _fx(g):
    return 2 + g * 0.0 if False else None


def line_schematic():
    s = [r'\draw[AnsRed, line width=0.8pt, ->] (2,1.3) -- ({\AW-0.5},1.3);',
         r'\draw[AnsRed, line width=0.8pt, ->] (2,1.3) -- (2,{\AH-1.1});']
    for g in (0, 5, 10, 15):
        s.append(r'\draw[AnsRed] ({2+%.4f*(\AW-3.4)},1.3) -- ({2+%.4f*(\AW-3.4)},1.15) node[below, font=\scriptsize, text=AnsRed, fill=white, inner sep=1pt] {%d};'
                 % (g / 15.0, g / 15.0, g))
    rab = [0.05, 0.14, 0.34, 0.62, 0.86, 0.72, 0.46, 0.26, 0.14, 0.26, 0.50, 0.76, 0.80, 0.58, 0.36, 0.20]
    fox = [0.04, 0.05, 0.08, 0.16, 0.34, 0.56, 0.66, 0.50, 0.30, 0.18, 0.20, 0.34, 0.52, 0.60, 0.46, 0.30]

    def pts(v):
        return ' '.join('({2+%.4f*(\\AW-3.4)},{1.3+%.4f*(\\AH-3.4)})' % (g / 15.0, v[g]) for g in range(16))
    s.append(r'\draw[AnsRed, line width=0.9pt] plot[smooth] coordinates {%s};' % pts(rab))
    s.append(r'\draw[AnsRed, line width=0.9pt, dashed] plot[smooth] coordinates {%s};' % pts(fox))
    for g in range(16):
        s.append(r'\draw[AnsRed, line width=0.7pt] ({2+%.4f*(\AW-3.4)-0.09},{1.3+%.4f*(\AH-3.4)-0.09}) -- ++(0.18,0.18) ({2+%.4f*(\AW-3.4)-0.09},{1.3+%.4f*(\AH-3.4)+0.09}) -- ++(0.18,-0.18);'
                 % (g / 15.0, rab[g], g / 15.0, rab[g]))
        s.append(r'\draw[AnsRed, line width=0.7pt, fill=white] ({2+%.4f*(\AW-3.4)},{1.3+%.4f*(\AH-3.4)}) circle (0.09);' % (g / 15.0, fox[g]))
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small] at ({\AW/2+1},0.3) {Generation};')
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small, rotate=90] at (0.6,{(\AH+0.2)/2}) {Number of animals};')
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small\bfseries] at ({\AW/2+1},{\AH-0.45}) {Rabbits and foxes over 15 generations};')
    s.append(r'\draw[AnsRed, fill=white] ({\AW-5.9},{\AH-1.0}) rectangle ++(5.2,-1.35);')
    s.append(r'\draw[AnsRed, line width=0.9pt] ({\AW-5.7},{\AH-1.45}) -- ++(0.8,0); \draw[AnsRed, line width=0.7pt] ({\AW-5.3-0.09},{\AH-1.45-0.09}) -- ++(0.18,0.18) ({\AW-5.3-0.09},{\AH-1.45+0.09}) -- ++(0.18,-0.18);')
    s.append(r'\node[%s, anchor=west] at ({\AW-4.8},{\AH-1.45}) {rabbits};' % TXT)
    s.append(r'\draw[AnsRed, line width=0.9pt, dashed] ({\AW-5.7},{\AH-1.95}) -- ++(0.8,0); \draw[AnsRed, fill=white] ({\AW-5.3},{\AH-1.95}) circle (0.09);')
    s.append(r'\node[%s, anchor=west] at ({\AW-4.8},{\AH-1.95}) {foxes};' % TXT)
    s.append(r'\node[anchor=north west, text=AnsRed, fill=white, inner sep=2pt, font=\small, align=left, text width=5.4cm] at (2.6,{\AH-1.0}) '
             r'{Shape only: your own heights come from Table 5.1. The foxes peak after the rabbits, and fall after them.};')
    return '\n'.join(s)


# Experiment 2: a dichotomous key for the eight leaves (example questions and names; each leaf ends on its own)
def key_diagram():
    Q = r'draw=AnsRed, line width=0.7pt, rounded corners=1.5pt, fill=white, text=AnsRed, font=\scriptsize, align=center, inner sep=2pt, text width=%s'
    s = [r'\begin{scope}[shift={(0,{\AH-12.4})}]']
    root = (r'\AW/2', 10.9)
    lvl2 = [(0.27, 8.1), (0.73, 8.1)]
    lvl3 = [(0.135, 5.3), (0.385, 5.3), (0.615, 5.3), (0.865, 5.3)]
    leaves = [(0.0625 + i * 0.125, 2.0) for i in range(8)]
    qs1 = r'Is the leaf longer than 5\,cm?'
    qs2 = [r'Is the margin toothed?', r'Is the leaf split into leaflets?']
    qs3 = [r'Is the leaf waxy?', r'Does it have a stalk?', r'Is it longer than 10\,cm?', r'Is the leaf hairy?']

    def nd(name, x, y, text, w):
        return r'\node[%s] (%s) at (%s,%s) {%s};' % (Q % w, name, x, y, text)
    s.append(nd('r1', r'{\AW/2}', 10.9, qs1, '3.6cm'))
    for i, (fx, y) in enumerate(lvl2):
        s.append(nd('b%d' % i, r'{%.3f*\AW}' % fx, y, qs2[i], '3.4cm'))
    for i, (fx, y) in enumerate(lvl3):
        s.append(nd('c%d' % i, r'{%.3f*\AW}' % fx, y, qs3[i], '2.8cm'))
    for i, (fx, y) in enumerate(leaves):
        s.append(r'\node[draw=AnsRed, line width=1.2pt, fill=white, text=AnsRed, font=\scriptsize\bfseries, inner sep=2pt] (l%d) at ({%.4f*\AW},%s) {Leaf %d};' % (i, fx, y, i + 1))
    arrows = [('r1', 'b0', 'yes'), ('r1', 'b1', 'no')]
    arrows += [('b0', 'c0', 'yes'), ('b0', 'c1', 'no'), ('b1', 'c2', 'yes'), ('b1', 'c3', 'no')]
    arrows += [('c%d' % (i // 2), 'l%d' % i, 'yes' if i % 2 == 0 else 'no') for i in range(8)]
    for a, b, lab in arrows:
        s.append(r'\draw[AnsRed, -{Stealth[length=2mm]}, line width=0.6pt] (%s) -- node[midway, fill=white, inner sep=1pt, font=\tiny, text=AnsRed] {%s} (%s);' % (a, lab, b))
    s.append(r'\end{scope}')
    s.append(r'\node[anchor=north west, text=AnsRed, fill=white, inner sep=2pt, font=\scriptsize, align=left] at (0.3,{\AH-0.1}) {e.g.\ key: your questions and names will differ.\\Every leaf must end on its own.};')
    return '\n'.join(s)


DRAWS = [
    (r'\task Draw your dichotomous key as a branching diagram.', key_diagram()),
    (r'\task Draw a column graph of the average species richness at each site.', GRAPH3),
    (r'\task Draw a column graph of the average rice collected by each beak.', GRAPH4),
    (r'\task Draw both populations on one line graph.', line_schematic()),
]
