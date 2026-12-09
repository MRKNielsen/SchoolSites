# Answers for the Forces and Motion Experiment Booklet (Solutions copy): Experiments 1-5.
# Build: python3 tools/make_solutions.py year7-science/forces/booklet/solutions-exp.py
# The booklet marks every writing box and table cell with an id (\abox{3.A1a},
# \cell{6.v2}); the answers below are keyed by those ids. Tables of a class's
# own measurements say "own". Values that follow from the physics (the law of
# the lever, g = 9.8 m/s^2) are marked with a tilde. Open answers carry a sample
# marked "e.g." or "Answers will vary". No invented results.

STUDENT = 'Forces_Experiment_Booklet_Yr7'

LABELS = [
    (r'pdftitle={Forces and Motion — Experiment Booklet}',
     r'pdftitle={Forces and Motion — Experiment Booklet (Solutions)}'),
]

EXTRA_BOX = ['\\abox{', '\\wbox{', '\\rcqk{']

# ── Writing boxes, keyed by id ───────────────────────────────────────────────
A = {
    # Experiment 1: Everyday Forces
    '3.wd1': r'Observation: the paper stays stuck on the fridge door under the magnet. Inference: a magnetic force pulls the magnet towards the steel door and presses the paper against it, so friction stops the paper sliding down.',
    '3.A1a': r'The ball slows down (and may stop or roll back): the push from the air acts against its motion.',
    '3.A1b': r'The ball speeds up and rolls away faster: the push acts in the same direction as its motion.',
    '3.A1c': r'The ball is pushed sideways, so its path bends away from the straw.',
    '3.B2a': r'The gravitational force pulled both down. Air resistance pushed up on both, but it is a much bigger part of the light paper\textquotesingle s weight, so the paper speeds up less and lands later. The coin lands first.',
    '3.B3b': r'The screwed-up paper landed at about the same time as the coin. Its surface is much smaller, so air resistance (up) is small compared with the gravitational force (down), and it falls like the coin.',
    '3.C1a': r'The pieces of paper jump up and stick to the rod: they are attracted to it.',
    '3.C1b': r'No: the rod does not need to touch the paper. The electrostatic force acts over a distance (a non-contact force).',
    '3.C1c': r'The stream of water bends towards the rod: the charged rod attracts the water.',
    '3.D1': r'e.g.\ The magnets pulled together (or pushed apart), depending on which ends faced each other. Unlike poles (N and S) attract; the drawing shows an arrow for each force.',
    '3.D2': r'The other end gave the opposite result: where the magnets attracted before they now pushed apart (or the reverse).',
    '3.D3': r'Whenever two like poles (N and N, or S and S) are brought together, they repel; whenever two unlike poles (N and S) are brought together, they attract.',
    '3.E2': r'Gravitational force acts downwards (the ball\textquotesingle s weight) and buoyancy force acts upwards (the water pushing up). Which one is bigger decides whether the ball sinks or floats.',
    '3.E2a': r'Light balls such as the table tennis ball and the Styrofoam ball float, and heavy ones such as the golf ball sink. Whenever the upward buoyancy force is greater than the weight, a ball floats.',
    '3.t2': r'Both have the same mass, so the same gravitational force. The flat paper has a large surface, so air resistance (up) is big compared with its weight, and it falls slowly. Screwed up, air resistance is small, so it falls almost as fast as the coin.',
    '3.t3': r'Answers will vary. e.g.\ Workstation B: it is hard to see which lands first. Film the drop in slow motion, and drop from higher up.',
    '3.sc': r'Answers will vary. e.g.\ PC6: I will write what I observe before I write the inference.',

    # Experiment 2: Friction and Mass
    '6.c1': r'Each step, your shoe pushes back on the ground and friction pushes you forwards. On ice friction is tiny, so your foot slips backwards and you go nowhere.',
    '6.c2': r'Pressing harder pushes the bumps on the two surfaces further into each other, so they catch more and resist sliding more.',
    '6.c3': r'More friction: car tyres, running shoe soles or skateboard grip tape. Less friction: oil in an engine, or wax on skis.',
    '6.c4': r'The pull equals the friction only when the speed is steady. If the block speeds up or slows down, the forces are not balanced, so the reading is not the friction.',
    '6.wd1a': r'The temperature of the water (20, 40 and 60\,\textdegree C).',
    '6.wd1b': r'The time for the sugar to dissolve.',
    '6.wd1c': r'Any two of: the amount of sugar (one spoonful), the volume of water, the stirring, the type of sugar.',
    '6.wd2': r'$(1.9 + 2.1 + 2.3) \div 3 = 6.3 \div 3 = 2.1$\,N',
    '6.pred': r'If the mass on the block is increased, the friction force will increase, because the block presses harder on the bench, so the bumps on the surfaces push further into each other and catch more.',
    '6.t2': r'As the mass added increased from 0\,g to 1000\,g, the mean friction force increased from (own) N to (own) N. Quote both means with units. (The example row starts at 0.9\,N.)',
    '6.t4': r'$(2.1 + 2.3 + 2.2) \div 3 = 6.6 \div 3 = 2.2$\,N',
    '6.t5': r'2.6\,N looks wrong (it is the anomaly). Mean of the other two: $(1.6 + 1.7) \div 2 = 3.3 \div 2 = 1.65$\,N',
    '6.t6': r'More mass presses the block harder onto the bench, so the bumps on the two surfaces are pushed further into each other and catch more: the friction force is bigger. In everyday life: a heavy box is harder to push across the floor than an empty one.',
    '6.t3a': r'One trial might be an anomaly. The mean of three trials evens out small random errors, so it is more reliable.',
    '6.t3b': r'Answers will vary. e.g.\ The block did not move at a steady speed, so the balance reading was not equal to the friction.',
    '6.t3c': r'e.g.\ Have the same person pull the block slowly each time, watching the balance at eye level.',
    '6.concl': r'As the mass added increased from 0\,g to 1000\,g, the mean friction force increased from (own) N to (own) N. This supports the hypothesis: more mass presses the surfaces together harder, so the friction is bigger.',
    '6.x8': r'The block itself has mass, so it already presses on the bench and there is friction. With a lighter and lighter block, the line of best fit would come down towards the origin: no mass, no friction.',
    '6.x9': r'Sandpaper has bigger bumps, so there would be more friction for each mass: the line would be steeper.',
    '6.sc': r'Answers will vary. e.g.\ PA2: I will draw one smooth line of best fit through the middle of the points, not dot to dot.',

    # Experiment 3: Bounce Efficiency
    '8.c1': r'From 254\,cm. To be approved it must bounce back between 135 and 147\,cm.',
    '8.c2': r'When the ball hits the ground it squashes, and its energy is stored as elastic potential energy, like a squashed spring. It then springs back and pushes itself up.',
    '8.c3': r'Some energy is wasted at every bounce, as thermal energy (the rubber warms up) and sound. So there is less energy left to lift the ball.',
    '8.c4': r'Hitting the ball warms it. The air inside pushes harder and the rubber is springier, so the ball bounces higher.',
    '8.wd1a': r'$44 \div 80 \times 100\% = 55\%$',
    '8.wd1b': r'$100\% - 55\% = 45\%$ is wasted, as thermal energy and sound.',
    '8.pred': r'If the drop height is increased, the bounce height will increase, because the ball starts with more gravitational potential energy, so it can rise higher.',
    '8.t2': r'As the drop height increased from 40\,cm to 160\,cm, the mean bounce height increased from (own) cm to (own) cm: the higher the drop, the higher the bounce. Use two means, with units.',
    '8.t3': r'e.g.\ The efficiency stayed about the same (the example row is 55\%): the ball loses about the same fraction of its energy each time. Quote two efficiencies from the table.',
    '8.t4': r'$90 \div 150 \times 100\% = 60\%$',
    '8.t5': r'41\,cm is the anomaly. Mean of the other two: $(52 + 55) \div 2 = 107 \div 2 = 53.5$\,cm',
    '8.t6': r'At the top the ball has gravitational potential energy. It falls and this becomes kinetic energy. When it hits the floor it squashes (elastic potential energy) and springs back. Some energy becomes thermal energy (and sound) each time, so less is left as gravitational potential energy at the top: the bounce is lower.',
    '8.t8': r'e.g.\ Reading the height from above or below the ball (parallax). Crouch at eye level, or film in slow motion and pause at the top.',
    '8.concl': r'As the drop height increased from 40\,cm to 160\,cm, the mean bounce height increased from (own) cm to (own) cm, while the efficiency stayed near (own)\%. This supports the hypothesis.',
    '8.x8': r'The line is straight and passes close to the origin: a drop of 0\,cm gives a bounce of 0\,cm. Gradient = bounce $\div$ drop (the example: $22 \div 40 = 0.55$). The gradient is the efficiency as a decimal: 0.55 = 55\%.',
    '8.x11a': r'Independent: the temperature of the ball. Dependent: the bounce height (then the efficiency).',
    '8.x11b': r'Any two of: the type of ball, the drop height, the floor surface.',
    '8.x11c': r'Warm: leave the ball in a sealed bag in a bucket of warm tap water (not hot). Cold: leave it in the fridge for an hour. Handle with dry hands, and let it reach the temperature before the test.',
    '8.sc': r'Answers will vary. e.g.\ PC6: I will measure with the ruler and write the unit every time.',

    # Experiment 4: Mechanical Advantage
    '10.c1': r'The seller hangs the goods near the pivot and slides the weight along the marked scale until the bar hangs level, then reads the weight of the goods from the scale.',
    '10.c2': r'Far from the pivot, a small weight turns the bar as much as a big load close to it. Balance depends on weight $\times$ distance from the pivot, so a long distance makes up for a small weight.',
    '10.c3': r'Ten times as heavy as the sliding weight.',
    '10.c4': r'I will balance a load (100\,g) with an effort mass, and measure the effort arm and the load arm to work out the mechanical advantage.',
    '10.wd1a': r'$30 \div 10 = 3$',
    '10.wd1b': r'$150 \div 50 = 3$',
    '10.wd1c': r'$150 \times 10 = 1500$ and $50 \times 30 = 1500$: both sides are equal.',
    '10.pred': r'If the effort mass is increased, the effort arm needed to balance the lever will decrease, because a bigger effort turns the lever as much from a shorter distance: effort $\times$ effort arm = load $\times$ load arm.',
    '10.t2': r'The effort arm decreased as the effort mass increased: from (own, about 40) cm at 50\,g to (own, about 10) cm at 200\,g. The MA decreased too, from about 2 to about 0.5.',
    '10.t3': r'They should agree closely (the example gives 2 both ways). They may differ a little because arms are measured to the nearest mm, the stick may not be exactly level, or the masses are not exactly their labels.',
    '10.t4': r'$100 \times 20 = 80 \times \text{effort arm}$, so the effort arm is $2000 \div 80 = 25$\,cm.',
    '10.t5': r'27\,cm looks wrong. Mean of the other two: $(19 + 21) \div 2 = 20$\,cm.',
    '10.t6': r'The lever balances when effort $\times$ effort arm = load $\times$ load arm. The load side stays the same ($100 \times 20 = 2000$), so a bigger effort needs a shorter arm to give the same turning effect.',
    '10.concl': r'As the effort mass increased from 50\,g to 200\,g, the mean effort arm decreased from (own) cm to (own) cm. This supports the hypothesis: a bigger effort balances the load from closer to the fulcrum.',
    '10.x8': r'Effort mass $\times$ mean arm is about 2000 each time ($50 \times 40$, $100 \times 20$, $150 \times 13.3$, $200 \times 10$). It should always equal the load side, $100 \times 20 = 2000$, which never changes.',
    '10.x9': r'In a trebuchet the load (the projectile) is on the long arm, and the effort (the counterweight) is on the short arm close to the pivot, so MA $< 1$. The load moves further and faster than the effort: it is built to throw something far, not to lift something heavy.',
    '10.sc': r'Answers will vary. e.g.\ PA2: I will draw one smooth curve of best fit through the middle of the points.',

    # Experiment 5: Measuring g
    '13.c1': r'It falls in about half a second, which is too quick to start and stop a stopwatch accurately.',
    '13.c2': r'Aristotle taught that heavy objects fall faster than light ones. Galileo said that, without air in the way, heavy and light objects fall at the same rate.',
    '13.c3': r'The hammer and the feather hit the ground at the same moment. On Earth, air resistance would slow the feather much more than the hammer.',
    '13.c4': r'It sends out short pulses of sound and times how long each echo takes to come back. The longer the echo, the further away the object is. It does this 50 times a second.',
    '13.wd1a': r'$4.5 - 0.1 = 4.4$\,m/s',
    '13.wd1b': r'$4.4 \div 0.45 = 9.8$\,m/s\textsuperscript{2}',
    '13.wd2a': r'$10.3 - 9.8 = 0.5$\,m/s\textsuperscript{2}',
    '13.wd2b': r'$0.5 \div 9.8 \times 100\% \approx 5\%$',
    '13.pred': r'If the mass of the falling weight is increased, its acceleration will stay the same, because gravity pulls a heavier weight harder but it also has more mass to speed up, so every weight accelerates at about 9.8\,m/s\textsuperscript{2}.',
    '13.t2a': r'No. The mean accelerations were (own) m/s\textsuperscript{2} for 50\,g, 100\,g and 200\,g, all close to 9.8\,m/s\textsuperscript{2}, so the mass did not change the acceleration.',
    '13.t4a': r'Answers will vary. e.g.\ A trial far from the other two (such as 7.5 when the others were 9.3 and 9.5) is an anomaly. The weight may have been pushed or tilted when it was let go.',
    '13.t4b': r'One trial might be an anomaly. The mean of three trials (leaving out any anomaly) evens out small random errors, so it is more reliable.',
    '13.t5': r'$3.9 - 0.3 = 3.6$\,m/s\newline $3.6 \div 0.37 = 9.7$\,m/s\textsuperscript{2}',
    '13.t6': r'$9.8 - 9.5 = 0.3$\newline $0.3 \div 9.8 \times 100\% \approx 3\%$',
    '13.t7': r'They land together. My results show that mass does not change acceleration: both fall at about 9.8\,m/s\textsuperscript{2}. (In real air, the bowling ball may land very slightly first.)',
    '13.t8a': r'e.g.\ The weight was pushed or tilted when released. Use the same flat, still release every time, and keep the hand clear.',
    '13.t8b': r'e.g.\ Reading the start and end points off the graph by eye. Use the slope from the software as a check, and repeat the trial.',
    '13.concl': r'The mean accelerations of the 50\,g, 100\,g and 200\,g weights were (own), (own) and (own) m/s\textsuperscript{2}, within (own)\% of 9.8\,m/s\textsuperscript{2}. This supports the hypothesis: the mass did not change the acceleration.',
    '13.x9': r'$1 \div 50 = 0.02$\,s between readings. In a 0.45\,s fall: $0.45 \times 50 \approx 22$ readings. At 5 readings a second there would be only about 2, too few points to find the slope accurately, so the value of $g$ would be much less precise.',
    '13.x10': r'Air resistance pushes up, so net force = weight $-$ air resistance. Air resistance is a bigger part of the 50\,g weight\textquotesingle s smaller weight, so its net force, and its acceleration, are slightly smaller. For the 200\,g weight it is a smaller part, so the acceleration is closer to $g$.',
    '13.sc': r'Answers will vary. e.g.\ PA3: I will show each step of a calculation, with units, and check it.',
}
# ids that are \wbox in the student copy
WBOX = {'6.wd2', '6.t4', '6.t5', '8.wd1a', '8.wd1b', '8.t4', '8.t5', '8.x8',
        '10.wd1a', '10.wd1b', '10.wd1c', '10.t4', '10.t5', '10.x8',
        '13.wd1a', '13.wd1b', '13.wd2a', '13.wd2b', '13.t5', '13.t6', '13.x9'}
BOXES = []
for k, v in A.items():
    tail = k.split('.', 1)[1]
    if tail.startswith('c') and tail[1:].isdigit():
        BOXES.append((r'\rcqk{%s}' % k, v))
    elif k in WBOX:
        BOXES.append((r'\wbox{%s}' % k, v))
    else:
        BOXES.append((r'\abox{%s}' % k, v))

# ── Table cells, keyed by id ─────────────────────────────────────────────────
CELLS = {
    # vocabulary
    '3.v2': r'A force between objects that have an electric charge. It can pull or push without touching.',
    '3.v3': r'A force between magnets, or on magnetic materials such as iron. Like poles repel; unlike poles attract.',
    '3.v4': r'The upward force of a liquid or gas on an object in it.',
    '3.v5': r'A rule that fits all your observations, not just one.',
    '6.v2': r'The variable you change on purpose.',
    '6.v3': r'The variable you measure; it changes because of the independent variable.',
    '6.v4': r'A variable you keep the same, so the test is fair.',
    '6.v5': r'One go at the experiment. Repeating trials makes the results more reliable.',
    '6.v6': r'The total of the values divided by how many there are.',
    '8.v2': r'Energy of the moving particles in an object; the ball warms up.',
    '8.v3': r'The height the ball is let go from, measured to the bottom of the ball.',
    '8.v4': r'The height of the top of the first bounce, measured to the bottom of the ball.',
    '8.v5': r'Energy that is not turned back into height: thermal energy and sound.',
    '8.v6': r'A result that does not fit the pattern of the others.',
    '10.v2': r'The point a lever turns about (the fulcrum).',
    '10.v3': r'The distance from the pivot to where the effort is.',
    '10.v4': r'The distance from the pivot to where the load is.',
    '10.v5': r'A lever that hangs level because the turning effects on both sides are equal.',
    '13.v2': r'How fast an object moves, and in which direction (m/s).',
    '13.v6': r'How quickly velocity changes: change in velocity $\div$ time (m/s\textsuperscript{2}).',
    '13.v3': r'The value agreed from many careful measurements: for $g$, 9.8\,m/s\textsuperscript{2}.',
    '13.v4': r'How far your value is from the accepted value, as a percentage of it.',
    # variables tables
    '6.t1-r2': r'The friction force on the block (N), read from the spring balance',
    '6.t1-r3': r'The same wooden block and the same bench surface',
    '6.t1-r4': r'Pulling at a steady speed, with the balance level with the bench',
    '8.t1-r2': r'The bounce height of the ball (cm), then the efficiency',
    '8.t1-r3': r'The same ball and the same hard floor',
    '8.t1-r4': r'Reading at eye level, to the bottom of the ball; letting go without pushing',
    '10.t1-r2': r'The effort arm needed to balance the lever (cm)',
    '10.t1-r3': r'The 100\,g load and its 20\,cm load arm',
    '10.t1-r4': r'The same fulcrum (50\,cm mark) and the same metre stick',
    '13.t1-r2': r'The acceleration of the falling weight (m/s\textsuperscript{2})',
    '13.t1-r3': r'The same sensor, the same release point (40\,cm below it) and the same cushion',
    '13.t1-r4': r'Letting go without pushing, the same way each time',
    # Experiment 1: blowball
    '3.A2-r1c2': r'own', '3.A2-r1c3': r'own',
}
# Table 2.1: friction (6.res), 6 rows
for r in range(2, 8):
    for c, v in ((2, 'own'), (3, 'own'), (4, 'own'), (5, 'mean')):
        CELLS['6.res-r%dc%d' % (r, c)] = v
# Table 3.1: bounce (8.res), 4 rows
for r in range(2, 6):
    for c, v in ((2, 'own'), (3, 'own'), (4, 'own'), (5, 'mean'), (6, 'calc')):
        CELLS['8.res-r%dc%d' % (r, c)] = v
# Table 4.1: lever (10.res). Expected from the law of the lever: arm = 2000 / effort mass.
EXP10 = {2: (r'$\approx 40$', r'$\approx 2$', r'2'),
         3: (r'$\approx 20$', r'$\approx 1$', r'1'),
         4: (r'$\approx 13$', r'$\approx 0.67$', r'0.67'),
         5: (r'$\approx 10$', r'$\approx 0.5$', r'0.5')}
for r in range(2, 6):
    for c in (2, 3, 4):
        CELLS['10.res-r%dc%d' % (r, c)] = 'own'
    CELLS['10.res-r%dc5' % r], CELLS['10.res-r%dc6' % r], CELLS['10.res-r%dc7' % r] = EXP10[r]
# Table 5.1 and 5.2: g
for r in range(2, 11):
    for c, v in ((2, 'own'), (3, 'own'), (4, 'own'), (5, 'calc'), (6, 'own')):
        CELLS['13.res-r%dc%d' % (r, c)] = v
for r, m in ((2, '0.05'), (3, '0.10'), (4, '0.20')):
    CELLS['13.mean-r%dc2' % r] = m
    CELLS['13.mean-r%dc3' % r] = 'own mean'
    CELLS['13.mean-r%dc4' % r] = 'calc'

SUBS = [(r'\cell{%s}' % k, r'\ans{%s}' % v) for k, v in CELLS.items()]
SUBS += [
    (r'\drawk{3.D1-draw}{4cm}{}', r'\drawbox{4cm}{}'),
    (r'\drawk{3.x1}{6cm}{}', r'\drawbox{6cm}{}'),
]

# ── Plain blank table rows ───────────────────────────────────────────────────
ROWS = [
    # Experiment 1: risk assessment
    (r'& A ball on the floor makes someone slip (A, E) & & \\',
     [r'Pick up any ball that falls straight away; no running', r'Tell the teacher; first aid for a bump or bruise']),
    (r'& Water spills from the tub (C, E) & & \\',
     [r'Fill the tub only part-way; wipe up spills straight away', r'Mop up with paper towel; tell the teacher']),
    (r'& A magnet damages a phone or laptop (D) & & \\',
     [r'Keep magnets away from electronic devices; phones stay in bags', r'Move the magnet away; tell the teacher']),
    # Experiment 1: summary of the five forces
    (r'& Gravitational & & & \\',
     [r'Non-contact', r'Down, towards the centre of Earth', r'Workstation B: the coin and the paper fell']),
    (r'& Electrostatic & & & \\',
     [r'Non-contact', r'Towards the charged rod (attraction)', r'Workstation C: paper and water moved towards the rod']),
    (r'& Magnetic & & & \\',
     [r'Non-contact', r'Towards or away from the other magnet, depending on the poles', r'Workstation D: the magnets pulled together or pushed apart']),
    (r'& Buoyancy & & & \\',
     [r'Contact (the water touches the ball)', r'Up', r'Workstation E: balls were pushed up to the surface']),
    # Experiment 2
    (r'& Masses slide off the block and fall & & \\',
     [r'Do not stack the masses too high; keep feet clear of the bench edge', r'Tell the teacher; first aid if anyone is hurt']),
    # Experiment 3
    (r'& Tripping over bags while chasing the ball & & \\',
     [r'Keep bags away from the drop area; do not chase the ball while others are working', r'Tell the teacher; first aid if needed']),
    # Experiment 4
    (r'& Masses roll off the bench & & \\',
     [r'Keep the masses away from the edge of the bench; use sticky tack', r'Stand clear; tell the teacher if anyone is hit']),
    # Experiment 5
    (r'& A falling weight hits a foot or hand & & \\',
     [r'Keep feet and hands clear of the landing; use the cushion', r'Tell the teacher; first aid if needed']),
    (r'& Someone climbs to reach the sensor & & \\',
     [r'The sensor is clamped before the lesson; never climb on benches or chairs', r'Tell the teacher straight away; first aid if needed']),
]
BLANK_ROWS = []
SEQ = []
ALLOW_BLANK = []

# ── Drawings and graphs ──────────────────────────────────────────────────────
TXT = r'text=AnsRed, font=\scriptsize'


def magnets():
    return r'''\begin{scope}[shift={(0,{\AH/2-1.2})}]
  \draw[AnsRed, line width=0.8pt, fill=white] (3.2,0) rectangle (5.9,0.9); \draw[AnsRed, line width=0.8pt] (4.55,0) -- (4.55,0.9);
  \node[AnsRed, font=\small\bfseries] at (3.85,0.45) {N}; \node[AnsRed, font=\small\bfseries] at (5.2,0.45) {S};
  \draw[AnsRed, line width=0.8pt, fill=white] (7.5,0) rectangle (10.2,0.9); \draw[AnsRed, line width=0.8pt] (8.85,0) -- (8.85,0.9);
  \node[AnsRed, font=\small\bfseries] at (8.15,0.45) {N}; \node[AnsRed, font=\small\bfseries] at (9.5,0.45) {S};
  \draw[AnsRed, -{Stealth[length=3mm]}, line width=1.6pt] (4.3,1.4) -- (6.2,1.4);
  \draw[AnsRed, -{Stealth[length=3mm]}, line width=1.6pt] (9.1,1.4) -- (7.2,1.4);
  \node[%s, anchor=south] at (5.25,1.55) {force on left magnet};
  \node[%s, anchor=south] at (8.15,1.55) {force on right magnet};
  \node[%s, anchor=north] at (6.85,-0.3) {S faces N: unlike poles attract. (N facing N, or S facing S: the arrows point apart.)};
\end{scope}''' % (TXT, TXT, TXT)


def buoyancy():
    return r'''\fill[AnsRed!8] (0.8,0.3) rectangle ({\AW-0.8},4.3);
\draw[AnsRed, line width=0.8pt] (0.8,4.9) -- (0.8,0.3) -- ({\AW-0.8},0.3) -- ({\AW-0.8},4.9);
\draw[AnsRed, dashed] (0.8,4.3) -- ({\AW-0.8},4.3);
\draw[AnsRed, line width=0.8pt, fill=white] (4.0,1.6) circle (0.45);
\draw[AnsRed, -{Stealth[length=3mm]}, line width=1.8pt] (4.0,1.6) -- (4.0,0.5);
\draw[AnsRed, -{Stealth[length=3mm]}, line width=1.8pt] (4.0,1.6) -- (4.0,2.3);
\node[%s, anchor=west] at (4.6,0.8) {weight: large};
\node[%s, anchor=west] at (4.6,2.1) {buoyancy force: small};
\node[%s] at (4.0,2.9) {golf ball (sinks)};
\draw[AnsRed, line width=0.8pt, fill=white] ({\AW-5.0},4.2) circle (0.4);
\draw[AnsRed, -{Stealth[length=3mm]}, line width=1.8pt] ({\AW-5.0},4.2) -- ({\AW-5.0},3.2);
\draw[AnsRed, -{Stealth[length=3mm]}, line width=1.8pt] ({\AW-5.0},4.2) -- ({\AW-5.0},5.2);
\node[%s, anchor=west] at ({\AW-4.4},3.3) {weight};
\node[%s, anchor=west] at ({\AW-4.4},5.1) {buoyancy force: equal to the weight};
\node[%s] at ({\AW-5.0},2.5) {table tennis ball (floats)};''' % ((TXT,) * 6)


def xy_graph(xmax, xstep, ymax, ystep, xl, yl, title, note, pts=(), dashed=None, curve=None, left=False):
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
    if dashed:
        (xa, ya), (xb, yb) = dashed
        s.append(r'\draw[AnsRed, dashed, line width=0.9pt] (%s,%s) -- (%s,%s);' % (px(xa), py(ya), px(xb), py(yb)))
    if curve:
        s.append(r'\draw[AnsRed, line width=0.9pt] plot[smooth] coordinates {%s};' % ' '.join('(%s,%s)' % (px(a), py(b)) for a, b in curve))
    for a, b in pts:
        s.append(r'\draw[AnsRed, line width=0.9pt] (%s,%s) ++(-0.12,-0.12) -- ++(0.24,0.24) ++(-0.24,0) -- ++(0.24,-0.24);' % (px(a), py(b)))
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small] at ({\AW/2+1},0.3) {%s};' % xl)
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small, rotate=90] at (0.65,{(\AH+0.2)/2}) {%s};' % yl)
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small\bfseries] at ({\AW/2+1},{\AH-0.5}) {%s};' % title)
    nx = '3.0' if left else '{\\AW-6.8}'
    s.append(r'\node[anchor=north west, text=AnsRed, fill=white, inner sep=2pt, font=\small, align=left, text width=5.8cm] at (%s,{\AH-1.3}) {%s};' % (nx, note))
    return '\n'.join(s)


G_FRICTION = xy_graph(
    1000, 200, 4, 1, r'Mass added (g)', r'Mean friction force (N)',
    r'Friction force and the mass on the block',
    r'Shape only: own means from Table 2.1. Start at the example (0\,g, 0.9\,N) and draw one straight line of best fit that rises.',
    pts=[(0, 0.9)], dashed=((0, 0.9), (1000, 3.3)), left=True)
G_BOUNCE = xy_graph(
    160, 40, 100, 20, r'Drop height (cm)', r'Mean bounce height (cm)',
    r'Bounce height and drop height',
    r'Own means from Table 3.1. Dashed line: if the efficiency stays at the example\textquotesingle s 55\%, the points lie on a straight line through the origin and (40, 22).',
    pts=[(40, 22)], dashed=((0, 0), (160, 88)), left=True)
G_LEVER = xy_graph(
    200, 50, 50, 10, r'Effort mass (g)', r'Mean effort arm (cm)',
    r'Effort arm needed to balance the lever',
    r'Expected from the law of the lever (arm $= 2000 \div$ mass): your points should be close to the curve. Smooth curve, not dot to dot.',
    pts=[(50, 40), (100, 20), (150, 13.3), (200, 10)],
    curve=[(50, 40), (75, 26.7), (100, 20), (150, 13.3), (200, 10)])

DRAWS = [
    (r'\wsstep{1}Hold one magnet in each hand.', magnets()),
    (r'\exttask A golf ball sinks and a table tennis ball floats', buoyancy()),
    (r'\task Draw a line graph of your results. Put \textbf{mass added (g)}', G_FRICTION),
    (r'\task Draw a line graph of your results. Put \textbf{drop height (cm)}', G_BOUNCE),
    (r'\task Draw a line graph of your results. Put \textbf{effort mass (g)}', G_LEVER),
]
