# Answers for Advanced Particle Model, Book 1 (A5): Topics 1-3.
# Build: python3 tools/make_solutions.py year7-science/particle-model/booklet/a5/solutions-adv1.py
# The Advanced books have no slides of their own, so these are model answers
# written from the booklet's readings and worked examples. Vocabulary follows the
# readings' wording.

STUDENT = 'Advanced_Particle_Model_Yr7_A5_Book1'

LABELS = [
    (r'pdftitle={The Particle Model — Lesson Booklet (A5)}',
     r'pdftitle={Advanced Particle Model — Book 1 (Solutions)}'),
    (r'{Advanced Particle Model 1\\[-1pt]{\normalfont\headingfont\scriptsize Topics 1--3}};',
     r'{Advanced Particle Model 1\\[-1pt]{\normalfont\headingfont\scriptsize Topics 1--3}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\large Book 1 \textbullet\ Topics 1--3 \textbullet\ Above the Year 7 level}',
     r'{\headingfont\large Book 1 \textbullet\ Topics 1--3 \textbullet\ Above the Year 7 level \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'amorphous-solid': r'A solid whose particles are jumbled, with no regular pattern, but locked in place, like glass.',
    'crystalline-solid': r'A solid whose particles are packed in neat, repeating rows, like salt, sugar and metals.',
    'viscosity': r'How thick or runny a liquid is: its resistance to flowing.',
    'non-newtonian-fluid': r'A fluid whose viscosity changes when it is pushed, stirred or shaken, like oobleck.',
    'limitation': r'Something a model cannot show, or shows in a way that is not accurate.',
    'scale': r'How the size of a drawing or model compares with the size of the real thing.',
    'substance': r'A particular kind of matter, such as water, copper or salt.',
    'property': r'A feature of a substance that you can observe or measure, such as colour, hardness or melting point.',
    'accurate': r'Correct, or close to the true value or the real thing.',
    'brownian-motion': r'The constant, random jiggling of tiny grains in a liquid or gas, caused by particles hitting them.',
    'absolute-zero': r'The coldest possible temperature, about $-273$\,\textdegree C (0\,K), where particles have the least possible energy.',
    'kelvin': r'A temperature scale that starts at absolute zero. Temperature in K = temperature in \textdegree C + 273.',
    'thermal-equilibrium': r'When things in contact are at the same temperature, so there is no overall flow of energy between them.',
}

GLOSS = {
    'Absolute zero': 'the coldest possible temperature, about $-273$\\,\\textdegree C (0\\,K)',
    'Accurate': 'correct, or close to the real thing',
    'Amorphous solid': 'a solid with jumbled particles locked in place, e.g.\\ glass',
    'Brownian motion': 'random jiggling of tiny grains hit by particles',
    'Crystalline solid': 'a solid with particles in neat, repeating rows, e.g.\\ salt',
    'Kelvin': 'temperature scale starting at absolute zero: K = \\textdegree C + 273',
    'Kinetic energy': 'the energy something has because it is moving',
    'Limitation': 'something a model cannot show, or shows wrongly',
    'Misconception': 'an idea many people believe that is not correct',
    'Non-Newtonian fluid': 'a fluid whose viscosity changes when pushed or shaken',
    'Plasma': 'a gas so hot its particles break into charged pieces; it glows',
    'Property': 'a feature you can observe or measure, e.g.\\ colour',
    'Scale': 'how the size of a drawing compares with the real thing',
    'Substance': 'a particular kind of matter, e.g.\\ water or copper',
    'Thermal equilibrium': 'same temperature, so no overall flow of energy',
    'Viscosity': 'how thick or runny a liquid is: its resistance to flowing',
}

ROWS = [(r'\label{voc:%s}' % k, [v]) for k, v in VOCAB.items()]
ROWS += [(r'  & %s & \pageref' % k, [r'\ansmid{%s}' % v]) for k, v in GLOSS.items()]
ROWS += [
    # Topic 2 · true or false
    (r'& The particles in an ice block are vibrating. & \\', [r'TRUE']),
    (r'& There is air between the particles of water. & \\', [r'FALSE']),
    (r'& When water boils, its particles move further apart. & \\', [r'TRUE']),
    (r'& Particles get bigger when they are heated. & \\', [r'FALSE']),
]

BLANK_ROWS = [
    # Topic 2 · the two diagrams with one mistake each
    (r'\thead{Mistake in A} & \thead{Mistake in B}', 1, None, [
     [r'The rows have gaps between them. Solid particles should touch in every direction, in a regular pattern.',
      r'The particles are all at the bottom. Gas particles spread out through the whole container.']]),
]

BOXES = [
    # ── Topic 1 · Part A ─────────────────────────────────────────────────────
    (r'\rcq{Why is plasma described as the most common state in the universe?}',
     r'The Sun and every other star are made of plasma, so most of the visible matter in the universe is plasma.'),
    (r'\rcq{How is glass different from salt, and why is it still called a solid?}',
     r'In salt the particles are in neat, repeating rows (crystalline); in glass they are jumbled like a liquid’s but locked in place (amorphous). Glass holds its shape and does not flow at room temperature, so it is a solid.'),
    (r'\rcq{What is viscosity? Give one liquid with high and one with low viscosity.}',
     r'How thick or runny a liquid is: its resistance to flowing. High: honey. Low: water.'),
    (r'\rcq{How do oobleck and tomato sauce behave differently',
     r'Oobleck gets thicker the harder you push it; tomato sauce gets runnier once you shake it.'),
    # ── Topic 1 · Part B ─────────────────────────────────────────────────────
    (r'Dry sand can be poured from a bucket and takes the shape of the container.',
     r'She is wrong: sand is a solid. A single grain keeps its own shape and volume and cannot be squashed or poured, so it passes the solid tests. A pile of sand only pours because it is made of many tiny solid grains that slide over each other, with air in the gaps between them.'),
    (r'A barbecue gas bottle has a volume of 20\,L.',
     r'times smaller $= \dfrac{4000}{20} = 200$\newline The gas is 200 times smaller in the bottle.'),
    # ── Topic 1 · Part C ─────────────────────────────────────────────────────
    (r'\pt{a}How many times smaller is the volume of the air in the tank',
     r'$2400 \div 12 = 200$ times smaller'),
    (r'\pt{b}Explain why you could not squash 2400\,L of \emph{water} into the same tank.',
     r'Water is a liquid: its particles are already touching, so it cannot be compressed. 2400\,L of water still takes up 2400\,L.'),
    (r'\pt{a}Give one property that suggests it is a liquid and one that suggests it is a solid.',
     r'Liquid: it flows to fit the bowl when tilted. Solid: it feels hard and does not splash when punched.'),
    (r'\pt{b}Explain why a scientist would say a single test is not enough to decide its state.',
     r'One test shows only one property, and oobleck behaves differently in different tests, so you need several (shape, volume, flow, squash).'),
    (r'\task There is a fourth state of matter called \emph{plasma}.',
     r'Yes. Plasma is a very hot gas, so it is made of particles. It has mass and it takes up space (the Sun is huge and has an enormous mass), so it passes both tests for matter.'),
    (r"\pt{a}What does the scientists' calculation suggest about the claim?",
     r'The claim is wrong: glass at room temperature flows far too slowly to change in a few hundred years.'),
    (r'\pt{b}Suggest a better explanation for why the bottoms of the windows are thicker.',
     r'The panes were uneven when they were made, and builders put them in with the thicker edge at the bottom.'),
    (r'\task Air is invisible, so some people think it is',
     r'Takes up space: blowing into a balloon or pumping a tyre makes it bigger. Has mass or pushes: wind pushes a kite or a sail, and a pumped-up ball has a little more mass than a flat one.'),
    (r'\task A toy shop sells',
     r'\textbf{Shape:} leave a lump on a plate for 5 minutes. Solid: it keeps its shape. Liquid: it spreads into a puddle.\newline '
     r'\textbf{Flow:} tip it into a cup of a different shape. Solid: it does not take the cup’s shape. Liquid: it flows to fill the bottom of the cup.\newline '
     r'\textbf{Quick force:} hit it or pull it fast. Solid: it feels hard and may snap. Liquid: it splashes or stretches.\newline '
     r'\textbf{Squash:} push it in a sealed syringe. Solid or liquid: its volume does not change (only a gas squashes).\newline '
     r'Use the same amount at the same temperature each time and repeat each test. Mixed results would suggest a non-Newtonian fluid.'),

    # ── Topic 2 · Part A ─────────────────────────────────────────────────────
    (r'\rcq{What is a misconception?}', r'An idea that lots of people believe but that is not correct.'),
    (r'\rcq{What happens to the particles of ice when the ice melts?}',
     r'They stay exactly the same; only their arrangement and movement change.'),
    (r'\rcq{When a metal rod gets longer as it is heated, what happens to its particles?}',
     r'They move further apart. They do not get bigger.'),
    (r'\rcq{Give two properties that the passage says belong to huge numbers of particles',
     r'Any two: colour, wetness, hardness, temperature.'),
    (r'\rcq{What is between the particles of a substance? Why can it not be air?}',
     r'Nothing: empty space. Air is made of particles too, so it cannot fill the gaps.'),
    (r'\rcq{What is a limitation of a model?}', r'Something the model cannot show, or shows in a way that is not accurate.'),
    (r'\rcq{Give two ways particle diagrams are not accurate.}',
     r'They are flat, with particles as coloured circles, and not to scale: real gas particles are about ten times further apart.'),
    (r"\rcq{Why is knowing a model's limitations part of using it well?}",
     r'So you do not draw wrong conclusions from what the model cannot show, and you know when you need a better model.'),
    # ── Topic 2 · Part B ─────────────────────────────────────────────────────
    (r'\pt{a}The mistake.', r'Particles do not expand. They stay the same size.'),
    (r'\pt{b}A correct explanation.',
     r'The sun heats the air inside, so its particles move faster and spread further apart. They hit the inside of the balloon harder and more often, so the air expands and the balloon gets bigger.'),
    (r'This pair of diagrams is meant to show the same substance as a solid and as a gas.',
     r'The gas particles are drawn much bigger than the solid particles. Particles of one substance are the same size in every state.'),
    (r'\pt{a}A way it is a good model.',
     r'Marbles are separate, hard pieces that can be packed in a pattern, roll past each other, or spread out when the tray is shaken.'),
    (r'\pt{b}A limitation.',
     r'Marbles are far too big, the tray is flat, and they stop moving unless you shake them; real particles never stop.'),
    # ── Topic 2 · Part C ─────────────────────────────────────────────────────
    (r'\task A student writes: ``The chocolate went hard in the fridge',
     r'The fridge cooled the chocolate, so its particles lost energy and slowed down. Their attraction pulled them into fixed places, so the chocolate became solid. The particles themselves did not change.'),
    (r'\task A student writes: ``Railway tracks get longer on hot days',
     r'The particles do not grow. On hot days the metal’s particles vibrate faster and move further apart, so the track expands and gets longer.'),
    (r'\taskpair{Give one thing the particle model explains well.}',
     [r'e.g.\ why a gas can be squashed but a solid or liquid cannot: gas particles have big spaces between them.',
      r'e.g.\ diagrams are flat and not to scale, and they cannot show the particles moving.']),
    (r'\task Explain why a single particle of water cannot be described as wet',
     r'Wetness is a property of huge numbers of particles together: many water particles sticking to a surface and flowing over it. One particle cannot flow or spread over anything, so it cannot be wet.'),
    (r'\pt{a}Explain how both models could be',
     r'A model explains the observations. If both explain everything seen so far, the evidence cannot tell them apart yet.'),
    (r'\pt{b}Describe a new test that could show which model is better.',
     r'A test where the two models predict different results (e.g.\ tilting the box a new way). The model whose prediction comes true is better.'),
    (r'\task A weather forecast predicts a 90\% chance of rain',
     r'Not necessarily. A 90\% chance means it should stay dry on about 1 in 10 such days. To judge the model, check many forecasts: on 90\% days it should rain about 9 times out of 10.'),
    (r"\task Democritus's idea was not accepted",
     r'Evidence that supports the model, and predictions made from it that are tested and come true (like Perrin’s measurements matching Einstein’s prediction). Democritus had an idea but no evidence.'),
    (r'\task Scientists can never open up an atom and look inside',
     r'Like: both use indirect observations to build a model of something that cannot be seen. Different: scientists use many instruments and experiments, test the model’s predictions and check each other’s results; the mystery box could be opened in the end.'),
    (r'\task Design a better model of a gas using students in the school hall.',
     r'Each student is a particle: they walk quickly in straight lines in random directions, change direction when they bump into a wall or another student, and spread through the whole hall. Shows well: random movement, filling the container, collisions. Limitation: e.g.\ students are far too big for the space and too slow, and they choose where to go.'),
    (r'\task Water is unusual: ice floats on liquid water',
     r'No. The rules are a model that works for almost every substance. A scientist notes water as an exception, looks for evidence of why (in ice the particles are held in an open pattern with gaps), and refines the model rather than throwing it out.'),
    (r'\task In air, particles are about ten particle-widths apart. If you drew',
     r'$10 \times 3\text{ mm} = 30\text{ mm} = 3$\,cm apart.\newline No: the box is only 2.6\,cm wide, less than the gap between two particles, so only one particle would fit, not eight.'),
    (r"\task ``Temperature is how fast the particles are moving on average.''",
     r'The particles do not all move at the same speed: some are fast, some slow, and they change speed as they collide. You would find a wide range of speeds, with most in the middle and a few very slow or very fast.'),

    # ── Topic 3 · Part A ─────────────────────────────────────────────────────
    (r'\rcq{What did Brown see, and why could he not explain it?}',
     r'Tiny grains from pollen in water jiggling about in random zigzags, never stopping. The water particles pushing them were far too small to see.'),
    (r"\rcq{Explain, in your own words, Einstein's explanation of Brownian motion.}",
     r'Water particles too small to see hit the grain from every side. At any moment slightly more hit one side than the other, so the grain is shoved one way, then another.'),
    (r"\rcq{Why did Perrin's measurements change scientists' minds?}",
     r'Einstein used the particle model to predict how far a grain should wander in a given time, and Perrin’s measurements matched the prediction.'),
    (r'\rcq{What does temperature measure, in terms of particles?}',
     r'The average kinetic energy of the particles: the hotter, the faster they move.'),
    # ── Topic 3 · Part B ─────────────────────────────────────────────────────
    (r'Convert to kelvin: water boiling',
     r'Water boiling: $100 + 273 = 373$\,K\newline A freezer: $-18 + 273 = 255$\,K\newline 0\,K: $0 - 273 = -273$\,\textdegree C\newline The Sun: $5800 - 273 = 5527$\,\textdegree C (about 5500\,\textdegree C)'),
    (r'Use particles to explain what happens to the ice cube and to the drink',
     r'The water’s particles move faster than the ice’s. They collide with the ice particles and pass on kinetic energy, so the ice particles vibrate faster, break free of their fixed places and the ice melts. The water particles slow down, so the drink cools. Energy flows from the drink to the ice until everything is at the same temperature (thermal equilibrium); then the change stops.'),
    # ── Topic 3 · Part C ─────────────────────────────────────────────────────
    (r'\task A balloon full of air is cooled in a freezer and shrinks a little.',
     r'The cold air particles move more slowly, so they hit the inside of the balloon less often and less hard. They push out less, so the air outside pushes the balloon in until it is a little smaller.'),
    (r'\pt{a}Why do you think diagrams are drawn this way?',
     r'So several particles fit in a small box; drawn to scale, only one or two would fit.'),
    (r'\pt{b}What wrong idea could this give someone?',
     r'That gas particles are fairly close together, with little empty space between them.'),
    (r'\task Glass is a solid, but its particles are not arranged in a regular pattern.',
     r'No. A solid is defined by its properties: it keeps its shape and volume because its particles are held in fixed places. Glass shows that a regular pattern is not needed; what matters is that the particles are locked in place.'),
    (r'\task A drop of water contains about 1\,700\,000',
     r'$1\,700\,000\,000\,000\,000\,000\,000 \div 32\,000\,000 \approx 53\,000\,000\,000\,000$\newline About 53 million million years (53 trillion years).'),
    (r'\task Bigger grains in water jiggle less than tiny grains.',
     r'A bigger grain is hit by many more particles from every side at once, so the pushes almost balance out. It also has more mass, so each push moves it less.'),
    (r'\pt{a}Explain why nothing can be colder than absolute zero.',
     r'At absolute zero the particles have the least possible kinetic energy. They cannot slow down any more, so nothing can be colder.'),
    (r'\pt{b}The temperature in deep space is about $-270$\,\textdegree C.',
     r'$-270 - (-273) = 3$ degrees above absolute zero (3\,K)'),
    (r'\task Brown at first wondered whether the pollen grains were moving because they were alive.',
     r'Dust and crushed rock are not alive, yet they jiggled in the same way, so the movement is not caused by life. It was a good test because only one thing changed (living or not living) while everything else stayed the same: tiny grains in water.'),
    (r'\task In a gas at room temperature, particles move at hundreds of metres per second',
     r'Each smell particle collides with air particles billions of times a second, so it keeps changing direction in a random zigzag. It travels a long way in total, but its overall progress across the room is slow.'),
    # ── Topic 3 · Part D ─────────────────────────────────────────────────────
    (r'\pt{a} Compare the average kinetic energy of the particles in each.',
     r'The same: both are at 40\,\textdegree C, so the average kinetic energy of their particles is the same.'),
    (r'\pt{b} Which has more energy altogether? Explain.',
     r'The bath. It has far more particles, each with the same average energy, so its total energy is much bigger.'),
    (r'\pt{c} Which would melt more ice?',
     r'The bath, because it has much more thermal energy to give to the ice. Temperature is the average energy per particle; thermal energy is the total for all the particles, so it also depends on how much water there is.'),
]
