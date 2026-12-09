# Answers for The Particle Model, Lesson Booklet 1 (A5): Lessons 1, 2 and 4.
# Build: python3 tools/make_solutions.py year7-science/particle-model/booklet/a5/solutions-book1.py
# Model answers follow the slide decks (deck1, deck2, deck4) wherever they give
# one; vocabulary is the decks' vocabulary slides.

STUDENT = 'Particle_Model_Lesson_Booklet_Yr7_A5_Book1'

LABELS = [
    (r'pdftitle={The Particle Model — Lesson Booklet (A5)}',
     r'pdftitle={The Particle Model — Lesson Booklet 1 (Solutions)}'),
    (r'{Lesson Booklet 1\\[-1pt]{\normalfont\headingfont\scriptsize Lessons 1--4}};',
     r'{Lesson Booklet 1\\[-1pt]{\normalfont\headingfont\scriptsize Lessons 1--4}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\large Lesson Booklet 1 \textbullet\ Lessons 1--4 \textbullet\ Year 7}',
     r'{\headingfont\large Lesson Booklet 1 \textbullet\ Lessons 1--4 \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'mass': r'The amount of stuff in an object, measured in grams (g) or kilograms (kg).',
    'volume': r'The amount of space something takes up, measured in millilitres (mL) or litres (L).',
    'state-of-matter': r'The form a material is in: solid, liquid or gas.',
    'property': r'Something you can observe or measure about a material.',
    'compress': r'To squash something into a smaller volume.',
    'observation': r'Something you notice with your senses or measure with an instrument.',
    'inference': r'A conclusion you work out about something you cannot observe directly.',
    'evidence': r'The observations and measurements that support or test an idea.',
    'prediction': r'A statement of what should happen if a model or idea is right.',
    'theory': r'A model that has been tested many times and explains a huge range of evidence.',
    'particle-model': r'The scientific model that says all matter is made of tiny, moving particles with empty space between them.',
    'arrangement': r'How the particles are placed: close together or far apart, in a pattern or not.',
    'attraction': r'A pull between particles that holds them together.',
    'vibrate': r'To jiggle backwards and forwards on the spot.',
    'random': r'With no pattern, so it cannot be predicted.',
    'kinetic-energy': r'The energy something has because it is moving.',
    'temperature': r'A measure of how fast the particles of a substance are moving on average.',
    'heating': r'Giving a substance energy, so its particles move faster.',
    'cooling': r'Taking energy away from a substance, so its particles move more slowly.',
    'brownian-motion': r'The jiggling, zigzag movement of tiny grains in a liquid or gas, caused by particles hitting them.',
    'collide': r'To crash into something.',
}

# Glossary "In my own words": a short version of each meaning
GLOSS = {
    'Arrangement': 'how particles are placed: close or far apart, in a pattern or not',
    'Attraction': 'a pull between particles that holds them together',
    'Brownian motion': 'the zigzag jiggling of tiny grains, caused by particles hitting them',
    'Collide': 'to crash into something',
    'Compress': 'to squash into a smaller volume',
    'Cooling': 'taking energy away, so particles move more slowly',
    'Evidence': 'observations and measurements that support or test an idea',
    'Heating': 'giving energy, so particles move faster',
    'Inference': 'a conclusion worked out about something you cannot observe directly',
    'Kinetic energy': 'the energy something has because it is moving',
    'Mass': 'the amount of stuff in an object (g or kg)',
    'Matter': 'anything that has mass and takes up space',
    'Model': 'a simpler version of something that helps explain or predict',
    'Observation': 'something noticed with the senses or measured',
    'Particle': 'a tiny piece of matter, far too small to see',
    'Particle model': 'all matter is tiny moving particles with empty space between them',
    'Prediction': 'what should happen if a model or idea is right',
    'Property': 'something you can observe or measure about a material',
    'Random': 'with no pattern, so it cannot be predicted',
    'State of matter': 'the form a material is in: solid, liquid or gas',
    'Temperature': 'a measure of how fast the particles move on average',
    'Theory': 'a model tested many times that explains lots of evidence',
    'Vibrate': 'to jiggle backwards and forwards on the spot',
    'Volume': 'the amount of space something takes up (mL or L)',
}

# Lesson 4's vocabulary rows are only 6 mm tall: small type that adds no height
L4 = ['particle-model', 'arrangement', 'attraction', 'vibrate', 'random', 'kinetic-energy',
      'temperature', 'heating', 'cooling', 'brownian-motion', 'collide']
ROWS = [(r'\label{voc:%s}' % k, [r'\ansmid{%s}' % v if k in L4 else v]) for k, v in VOCAB.items()]
ROWS += [(r'  & %s & \pageref' % k, [r'\ansmid{%s}' % v]) for k, v in GLOSS.items()]
ROWS += [
    # Lesson 1 · Task 1.1
    (r'& The smell of perfume &', [r'YES', r'YES']),
    (r'& Music from a speaker &', [r'NO', r'YES']),
    # Task 1.2
    (r'& Liquid & & & & \\', [r'no', r'yes', r'yes', r'no']),
    (r'& Gas    & & & & \\', [r'no', r'no', r'yes', r'yes']),
    # Task 1.3
    (r'& Cooking oil & & \\', [r'Liquid', r'It flows and takes the shape of its container.']),
    (r'& A wooden ruler & & \\', [r'Solid', r'It keeps its own shape.']),
    (r'& The bubbles in a soft drink & & \\', [r'Gas', r'The gas spreads out to fill the space it escapes into.']),
    (r'& Honey & & \\', [r'Liquid', r'It flows (slowly) and takes the shape of the jar.']),
    # Lesson 2 · mystery box observations (each group's own box)
    (r'& Shake it & \\', [r'own observation, e.g.\ one soft thud']),
    (r'& Roll it & \\', [r'own observation, e.g.\ it does not roll smoothly']),
    (r'& Mass on the balance (g) & \\', [r'own reading from the balance']),
    # Task 2.1
    (r'& The road is wet &', [r'O', r'I']),
    (r'& The cake is 20\,cm wide &', [r'O', r'I']),
    # Task 2.2
    (r'& A food web drawn on paper & & \\', [r'Diagram', r'Show which living things eat which, and how energy passes through an ecosystem']),
    (r'& A video game that simulates car crashes & & \\', [r'Mathematical or computer', r'Predict what happens to a car and the people inside it in a crash']),
    (r'& A model volcano & & \\', [r'Physical', r'See the shape of a volcano and how lava flows down its sides']),
    # Lesson 4 · Task 4.1
    (r'& Liquid & & & \\', [r'close together, no pattern', r'slide past each other', r'weaker']),
    (r'  & Gas & & & \\', [r'far apart, no pattern', r'move fast in all directions', r'almost none']),
    # Task 4.4
    (r'& A metal bench in the sun &', [r'faster', r'slower']),
    (r'& Water in a kettle switched on &', [r'faster', r'slower']),
]

BLANK_ROWS = [
    # Task 4.3: name the state in boxes A, B and C
    (r'\thead{Box A}', 1, None, [[r'Gas', r'Solid', r'Liquid']]),
]

SUBS = [
    # Task 4.2: the particles drawn in each box
    (r'\pboxfig{}{Solid}\hspace{1.4cm}\pboxfig{}{Liquid}\hspace{1.4cm}\pboxfig{}{Gas}',
     r'\tikzset{pR/.style={circle, fill=white, draw=AnsRed, line width=0.7pt, minimum size=3.2mm, inner sep=0pt}}'
     r'\pboxfig{\stateIn{solid}{pR}}{Solid}\hspace{1.4cm}\pboxfig{\stateIn{liquid}{pR}}{Liquid}\hspace{1.4cm}\pboxfig{\stateIn{gas}{pR}}{Gas}'),
]

BOXES = [
    # ── Lesson 1 · Part A ────────────────────────────────────────────────────
    (r'\rcq{Give the two things something must have to count as matter.}',
     r'It must have mass, and it must take up space (have a volume).'),
    (r'\rcq{The passage says light, sound and heat are not matter.',
     r'You cannot put a torch beam on a balance, so light has no mass; and a song does not fill up a box, so sound takes up no space.'),
    (r'\rcq{Name the three states of matter, and give the example the passage uses for each.}',
     r'Solid: a brick. Liquid: milk. Gas: the air in a balloon.'),
    (r'\rcq{Which state keeps its volume but not its shape?}', r'A liquid.'),
    (r'\rcq{What does \emph{compress} mean? Which state can be compressed easily?}',
     r'To squash something into a smaller volume. A gas.'),
    (r'\rcq{How does a diver carry enough air for an hour in one small tank?',
     r'The air is a gas, so it can be compressed: a lot of air is squashed into the small tank.'),
    (r"\rcq{The passage says scientists ``do not guess from what it looks like''.",
     r'They test it: does it keep its shape, does it flow, can it be squashed?'),
    (r'\rcq{Sand pours like a liquid.',
     r'Pouring is only one property. Scientists test several properties before deciding, and one grain of sand keeps its own shape and volume.'),
    # ── Lesson 1 · Part B ────────────────────────────────────────────────────
    (r'\pt{a}The helium inside a party balloon.',
     r'Matter. The helium blows the balloon up, so it takes up space, and it has mass (a tiny amount).'),
    (r'\pt{b}The sound of a dog barking.',
     r'Not matter. Sound is energy: it has no mass and does not fill a container.'),
    (r'\pt{c}A rainbow.', r'Not matter. A rainbow is light, so it has no mass and takes up no space.'),
    (r'A sealed syringe is completely full of 40\,mL of water.',
     r'1. It could not be squashed (still 40\,mL), so it cannot be compressed and has a fixed volume.\newline'
     r'2. In the dish it flowed and took the shape of its container.\newline The water is a liquid.'),
    (r'\pt{a}Describe what you would see if you looked at a single grain of salt',
     r'A tiny, hard, cube-shaped crystal that keeps its own shape.'),
    (r'\pt{b}Is salt a solid or a liquid? Explain why it can still be poured.',
     r'A solid: each grain keeps its own shape and volume. It pours only because the grains slide past each other.'),
    # ── Lesson 1 · Part C ────────────────────────────────────────────────────
    (r'\task Explain why you can pour water out of a jug but you cannot pour a brick.',
     r'Water is a liquid: it flows and takes the shape of its container. A brick is a solid: it keeps its own shape and does not flow.'),
    (r'\task Explain why a scuba tank can hold far more air than its size suggests.',
     r'Air is a gas, and a gas can be compressed: a large volume of air is squashed into the small tank.'),
    (r'\taskpair{250\,mL of juice is poured',
     [r'250\,mL. A liquid has a fixed volume: it takes the shape of the jug, but its volume does not change.',
      r'10\,L. A gas has no fixed volume: it spreads out to fill its whole container.']),
    (r'\task Rice pours out of its bag',
     r'Rice pours only because lots of small grains slide past each other. One grain keeps its own shape and volume, so rice is a solid.'),
    (r'\task Toothpaste keeps its shape on a toothbrush',
     r'Like a solid: it keeps its shape on the brush. Like a liquid: it flows out of the tube when squeezed.'),

    # ── Lesson 2 · Part A ────────────────────────────────────────────────────
    (r'\rcq{Why do scientists need models to study things like the inside of the Earth?}',
     r'Nobody can see them directly. A model is a simpler version that helps explain what they observe and predict what will happen.'),
    (r'\rcq{What is the difference between an observation and an inference?}',
     r'An observation is something you notice with your senses or measure. An inference is a conclusion about something you cannot observe directly.'),
    (r"\rcq{In the passage's example, what is the observation and what is the inference?}",
     r'Observation: a rattle when the sealed box is shaken. Inference: there is something small and hard inside.'),
    (r"\rcq{Give the passage's meaning of the word \emph{prediction}.}",
     r'What should happen if your model is right: ``if my model is right, then this should happen''.'),
    (r'\rcq{What do scientists do when a prediction from their model does not come true?}',
     r'They change the model.'),
    (r'\rcq{What did Democritus call the tiny pieces, and what does that word mean?}',
     r'\emph{Atomos}, meaning ``uncuttable''.'),
    (r"\rcq{Why do you think most people ignored Democritus's idea",
     r'He had no way to test it, so there was no evidence for it.'),
    (r'\rcq{What is the difference between a model and a theory?}',
     r'A theory is a model that has been tested many times and explains a huge range of evidence.'),
    # ── Lesson 2 · Part B ────────────────────────────────────────────────────
    (r'\pt{a}The dog is wagging its tail.', r'Observation: you can see the tail moving.'),
    (r'\pt{b}The dog is happy.', r'Inference: you cannot see happiness; you work it out from the wagging tail.'),
    (r'\pt{c}The thermometer reads 31\,\textdegree C.', r'Observation: it is read straight off an instrument.'),
    (r'\pt{a}Give one thing the map shows well.',
     r'The order of the stations on each line, and where lines meet so you can change trains.'),
    (r'\pt{b}Give one thing it leaves out or does not show accurately.',
     r'The real distances and directions (the tracks are not straight), and the streets and buildings around them.'),
    (r'A box rattles loudly when it is shaken',
     r'Inference: many small, hard objects, such as rice, beads or dried lentils.\newline Evidence: the loud rattle suggests hard objects; sliding together like a rush suggests lots of small pieces.'),
    (r'Sailors noticed that when a ship sails away',
     r'On a round Earth the sea curves away, so the ship sinks behind the curve from the bottom up. On a flat Earth the whole ship would just get smaller and fade out all at once.'),
    # ── Lesson 2 · Part C ────────────────────────────────────────────────────
    (r'\taskpair{A school bag is left on the bus seat.',
     [r'Answers will vary. e.g.\ Observation: the bag has a footy club badge on it. Inference: its owner probably plays football.',
      r'Inference: the person started running. Evidence: running feet push in harder and land further apart.']),
    (r'\pt{a}Advantage of the globe.',
     r'It shows the Earth\textquotesingle s true shape, with the continents at their true sizes and shapes.'),
    (r'\pt{b}Advantage of the flat map.',
     r'You can see the whole Earth at once, and it folds up and is easy to carry.'),
    (r'\task A student says, ``A model is useless',
     r'Every model leaves things out: that is what makes it simpler and useful. A globe is not the real Earth, but it shows its shape. A model is useful if it explains the evidence and lets us make predictions.'),
    (r'\task Democritus said that everything is made of tiny pieces',
     r'An inference. He could not see the tiny pieces; he worked the idea out, and had no way to test it.'),
    (r"\task Another group's mystery box rattled when shaken",
     r'Partly agree. Rattling means something hard; rolling smoothly means it is round. The contents have a mass of $120 - 95 = 25$\,g, which could be one large marble or several small ones. Test: tilt it slowly and listen for one roll or many clicks, or weigh a marble and compare.'),

    # ── Lesson 4 · Part A ────────────────────────────────────────────────────
    (r'\rcq{What is a particle of water?}', r'The smallest piece that is still water.'),
    (r'\rcq{Why must the particle model be built from evidence rather than from looking?}',
     r'Particles are far too small to see, even with an ordinary microscope.'),
    (r'\rcq{List the four main ideas of the particle model.}',
     r'1. Everything is made of tiny particles.\newline 2. The particles are always moving.\newline 3. The particles attract each other.\newline 4. There is empty space between them.'),
    (r'\rcq{What does it mean for particles to have an attraction to each other?}',
     r'They pull on one another.'),
    (r'\rcq{Describe how the particles move in a solid.}',
     r'They vibrate (jiggle on the spot) in a fixed pattern, and cannot move from place to place.'),
    (r'\rcq{How are the particles in a liquid the same as in a solid',
     r'Same: they are close together. Different: in a liquid they can slide past one another.'),
    (r'\rcq{Use the passage to explain why a liquid flows.}',
     r'Its particles can slide past one another.'),
    (r'\rcq{Use the passage to explain why a gas can be squashed.}',
     r'There is a lot of empty space between its particles, so they can be pushed closer together.'),
    # ── Lesson 4 · Part B ────────────────────────────────────────────────────
    (r'Describe the particles in the steam above a boiling kettle.',
     r'Steam is a gas. Its particles are far apart, with no pattern. They move fast in straight lines in random directions, bouncing off each other. There is almost no attraction between them.'),
    (r'A sealed syringe full of water can hardly be pushed in at all.',
     r'Property: the water\textquotesingle s volume hardly changes when it is pushed.\newline Particle reason: liquid particles are close together and touching, with almost no empty space, so they cannot be pushed closer.'),
    (r'A wooden block stays the same shape whichever way up you hold it.',
     r'Property: a solid keeps its own shape.\newline Particle reason: its particles are held in fixed places in a regular pattern by strong attractions. They only vibrate, so they cannot move past each other.'),
    (r'A balloon is taken from a warm room out into the cold night air.',
     r'The air inside loses energy to the cold air, so its particles lose kinetic energy. They are still a gas, far apart and moving in random directions, but they move more slowly. The temperature of the air inside falls.'),
    (r'A student watches tiny grains of chalk dust floating in water',
     r'Jiggling: water particles move fast in random directions and collide with each grain unevenly, shoving it one way then another.\newline Warmed: the water particles gain kinetic energy and move faster, so they hit the grains harder and more often, and the grains jiggle faster.'),
    (r'A cake is baking in the oven.',
     r'Smell particles escape from the cake. They and the air particles move in random directions, so the smell particles are knocked about and spread through the house. On a hot day the particles have more kinetic energy and move faster, so the smell spreads faster.'),
    # ── Lesson 4 · Part C ────────────────────────────────────────────────────
    (r'\taskpair{Explain the difference between the particles in a cold iron nail',
     [r'They are the same particles, held in the same fixed places. In the hot nail they have more kinetic energy and vibrate faster.',
      r'Particles are always moving. In ice they cannot move from place to place, but they still vibrate on the spot, just slowly, because the ice is cold.']),
    (r'\task Robert Brown saw pollen grains jiggling in water.',
     r'Nothing visible was pushing the grains. Their zigzag is explained by invisible water particles, moving in random directions, hitting them unevenly from every side.'),
]

DRAWS = [
    # Lesson 2: the group's model of its own mystery box (an example)
    (r'Draw your model of what is inside the box, and label it.',
     r'''\drawnote[\footnotesize]{Answers will vary: the drawing must match the group\textquotesingle s own observations. e.g.\ for ``slides, then thuds; does not roll smoothly'':}
\begin{scope}[shift={({\AW/2-3},0.6)}]
  \draw[AnsRed, line width=0.9pt] (0,0) rectangle (4.5,2.4);
  \draw[AnsRed, line width=0.8pt, fill=AnsRed!12] (0.4,0.02) rectangle (1.9,0.7);
  \draw[AnsRed, line width=0.4pt] (1.9,0.5) -- (5.2,1.2) node[anchor=west, text=AnsRed, font=\footnotesize, align=left] {one flat, heavy object,\\ e.g.\ a rubber eraser};
  \node[text=AnsRed, font=\footnotesize] at (2.25,2.75) {the sealed box};
\end{scope}'''),
]
