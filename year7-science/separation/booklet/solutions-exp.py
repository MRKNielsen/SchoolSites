# Answers for the Separation Technologies and Techniques Experiment Booklet (Solutions copy):
# Experiments 1-9.
# Build: python3 tools/make_solutions.py year7-science/separation/booklet/solutions-exp.py
# Model answers follow the slide decks (deck3, 6, 9, 11, 13, 14, 15, 17, 18)
# wherever they give one. Tables of a class's own measurements say what goes
# there; open answers carry a sample marked "e.g." or "Answers will vary".
import os
import random
import re

HERE = os.path.dirname(os.path.abspath(__file__))

STUDENT = 'Separation_Experiment_Booklet_Yr7'

LABELS = [
    (r'pdftitle={Separation Technologies and Techniques — Experiment Booklet}',
     r'pdftitle={Separation Technologies and Techniques — Experiment Booklet (Solutions)}'),
    (r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Experiments 1--9}};',
     r'{Experiment Booklet\\[-1pt]{\normalfont\headingfont\small Experiments 1--9}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7}',
     r'{\headingfont\Large Experiment Booklet \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

# The first row of each vocabulary table is already filled in for students.
VOCAB = {
    'soluble': r'Able to dissolve in a particular liquid, such as water.',
    'insoluble': r'Not able to dissolve in a particular liquid.',
    'solution': r'A clear mixture made when a substance dissolves in a liquid.',
    'suspension': r'A cloudy mixture of tiny solid bits spread through a liquid; left alone, the bits sink.',
    'solvent': r'The liquid the solute dissolves in, such as water.',
    'surface-area': r'The total area of the outside of an object: the part the solvent can touch.',
    'rate': r'How quickly something happens: how much changes in each second, minute or day.',
    'average': r'The total of a set of values divided by how many values there are.',
    'crystal': r'A piece of solid whose particles are arranged in a regular, repeating pattern.',
    'crystallisation': r'Crystals of the solute forming as the solvent evaporates from a solution.',
    'residue': r'The solid left behind after a separation, such as the salt left in the basin.',
    'cause-and-effect': r'When changing one thing (the cause) makes another thing change (the effect).',
    'rate-of-evaporation': r'How quickly a liquid evaporates: the mass lost in each hour or day.',
    'method': r'Numbered steps that say exactly how to carry out an experiment.',
    'repeatable': r'A method someone else can follow and get similar results.',
    'mass-lost': r'The starting mass minus the final mass: here, the water that evaporated.',
    'solubility': r'The mass of a solute that dissolves in a set amount of water at a certain temperature.',
    'solubility-curve': r'A graph showing how solubility changes with temperature.',
    'anomaly': r'A result that does not fit the pattern of the others.',
    'line-of-best-fit': r'A smooth line through the middle of the points that shows the trend.',
    'hazard': r'Something that could cause harm.',
    'risk': r'What could go wrong with a hazard, and how likely it is to happen.',
    'disposal': r'Getting rid of a waste substance safely.',
    'ethical': r'Doing what is right, with respect for people, living things and the environment.',
    'filtrate': r'The liquid that passes through the filter.',
    'decanting': r'Carefully pouring off a liquid, leaving a settled solid behind.',
    'pore': r'One of the tiny holes in a filter.',
    'distillate': r'The pure liquid collected at the end of distillation.',
    'condense': r'To change from a gas back into a liquid by cooling.',
    'boiling-point': r'The temperature at which a liquid boils: 100\,\textdegree C for pure water.',
    'boiling-chip': r'A small, rough chip added to a liquid so that it boils smoothly.',
    'property': r'A feature of a substance, such as its size, whether it is magnetic, or whether it dissolves.',
    'sieving': r'Separating pieces by size, using a mesh that small pieces fall through.',
    'magnetic-separation': r'Using a magnet to pull iron or steel out of a mixture.',
    'flow-chart': r'A diagram of boxes and arrows that shows steps in order.',
}

ROWS = [(r'\label{voc:%s}' % k, [v]) for k, v in VOCAB.items()]
ROWS += [
    # Experiment 7's Residue row has no label
    (r'& \textbf{Residue} & \\', [r'The solid left behind on the filter.']),

    # ── Experiment 1 ──────────────────────────────────────────────────────────
    (r'& Dependent (what I observe) & \\', [r'Whether it dissolves: clear or cloudy, solid left or not']),
    (r'& Controlled (what I keep the same) & \\', [r'Volume of water (10\,mL)']),
    # Table 1.1 (predictions are each student's own; the rest is what the class usually sees)
    (r'& Sugar & & & & \\', [r'own', r'e.g.\ clear, colourless; no solid seen', r'no change', r'Soluble']),
    (r'& Sand & & & & \\', [r'own', r'e.g.\ cloudy; sand on the bottom', r'sand settled in a layer', r'Insoluble']),
    (r'& Chalk powder & & & & \\', [r'own', r'e.g.\ cloudy white', r'chalk settled in a layer', r'Insoluble']),
    (r'& Flour & & & & \\', [r'own', r'e.g.\ cloudy white', r'flour settled in a layer', r'Insoluble']),
    (r'& Instant coffee & & & & \\', [r'own', r'e.g.\ clear, dark brown; no solid', r'no change', r'Soluble']),
    (r'& Bicarbonate soda & & & & \\', [r'own', r'e.g.\ clear (a little may be left)', r'no change', r'Soluble']),
    (r'& Cooking oil & & & & \\', [r'own', r'e.g.\ oil floats in a layer', r'oil layer still on top', r'Insoluble']),

    # ── Experiment 2 ──────────────────────────────────────────────────────────
    (r'& Dependent & \\', [r'Time for the sugar to dissolve (s)']),
    (r'& Sugar cube & & & & \\', [r'own time', r'own time', r'own time', r'mean of the three']),
    (r'& Granulated sugar & & & & \\', [r'own time', r'own time', r'own time', r'mean of the three']),
    (r'& Caster sugar & & & & \\', [r'own time', r'own time', r'own time', r'mean of the three']),

    # ── Experiment 3 ──────────────────────────────────────────────────────────
    (r'& Fast (Bunsen) & & & \\', [r'own time (a few minutes)', r'e.g.\ small, many tiny crystals', r'e.g.\ white crust of tiny cubes']),
    (r'& Slow (windowsill) & & & \\', [r'until next lesson', r'e.g.\ larger, easy to see one by one', r'e.g.\ clear cubes, some joined']),

    # ── Experiment 4 ──────────────────────────────────────────────────────────
    (r'& Independent & \\', [r'e.g.\ (for surface area) the surface area of the container: Petri dish, beaker, test tube']),

    # ── Experiment 5: class data, five temperatures ───────────────────────────
    (r'& 20 & & & & & \\', [r'own', r'own', r'own', r'own', r'mean of the groups']),
    (r'& 30 & & & & & \\', [r'own', r'own', r'own', r'own', r'mean of the groups']),
    (r'& 40 & & & & & \\', [r'own', r'own', r'own', r'own', r'mean of the groups']),
    (r'& 50 & & & & & \\', [r'own', r'own', r'own', r'own', r'mean of the groups']),
    (r'& 60 & & & & & \\', [r'own', r'own', r'own', r'own', r'mean of the groups']),

    # ── Experiment 6 ──────────────────────────────────────────────────────────
    (r'& Copper sulfate gets in eyes or on skin & & \\',
     [r'Safety glasses and gloves on the whole time', r'Rinse at the eyewash or under running water for several minutes; tell the teacher']),
    (r'& The glass beaker breaks & & \\',
     [r'Keep beakers in the middle of the bench; carry one at a time', r'Do not touch the glass; tell the teacher; spilled solution goes in the waste']),
    (r'& Hot solution is spilled & & \\',
     [r'The teacher pours; beakers stay in the middle of the bench', r'Rinse the skin under cool running water; tell the teacher']),
    (r'& Day 0 & & \\', [r'own measurement', r'e.g.\ small blue seed crystal, four-sided']),
    (r'& Day 2 & & \\', [r'own measurement', r'own observation']),
    (r'& Day 5 & & \\', [r'own measurement', r'own observation']),
    (r'& Day 7 & & \\', [r'own measurement', r'own observation']),
    (r'& Day 10 & & \\', [r'own measurement', r'own observation']),
    (r'& Day 14 & & \\', [r'own measurement', r'e.g.\ large blue crystal; small crystals on the glass']),

    # ── Experiment 7 ──────────────────────────────────────────────────────────
    (r'& Dependent (two) & \\', [r'Time to filter (s); clearness of the filtrate (1 to 5)']),
    (r'& Filter paper & & & & \\', [r'own time', r'own volume', r'own rating', r'own observation']),
    (r'& Coffee filter & & & & \\', [r'own time', r'own volume', r'own rating', r'own observation']),
    (r'& Cotton cloth & & & & \\', [r'own time', r'own volume', r'own rating', r'own observation']),

    # ── Experiment 8 ──────────────────────────────────────────────────────────
    (r'& Conical flask & \\', [r'Holds the solution while it is heated']),
    (r'& Rubber bung & \\', [r'Seals the flask, so the vapour can only leave through the delivery tube']),
    (r'& Delivery tube & \\', [r'Carries the vapour from the flask to the collecting tube']),
    (r'& Beaker of ice water & \\', [r'Cools the vapour, so it condenses into liquid in the test tube']),
    (r'& Boiling chips & \\', [r'Make the liquid boil smoothly, not in sudden bursts']),
    (r'& Inside the flask while it boiled & \\', [r'e.g.\ bubbles, steam rising from the blue liquid']),
    (r'& Inside the delivery tube & \\', [r'e.g.\ mist, then drops of liquid running along the tube']),
    (r'& Distillate in the test tube & \\', [r'e.g.\ clear, colourless liquid']),
    (r'& Liquid left in the flask & \\', [r'e.g.\ a darker blue liquid']),
    (r'& Watch glass: drop of distillate (next lesson) & \\', [r'e.g.\ nothing left when the drop has gone']),
    (r'& Watch glass: drop of original solution & \\', [r'e.g.\ a ring of salt and blue colouring left']),

    # ── Experiment 9 ──────────────────────────────────────────────────────────
    (r'& Iron filings & & & \\', [r'Magnetic', r'Magnetic separation', r'Magnet in a plastic bag']),
    (r'& Sand & & & \\', [r'Insoluble in water', r'Dissolve the salt, then filter', r'Beaker, rod, funnel, filter paper']),
    (r'& Salt & & & \\', [r'Soluble in water', r'Evaporate the filtrate', r'Evaporating basin']),
    (r'& Green colouring & & & \\', [r'Soluble in water', r'Goes with the salt (see Task 9.9)', r'---']),
    (r'  & 2 & \\ \hline', [r'The iron filings were pulled out with a magnet in a plastic bag.']),
    (r'  & 3 & \\ \hline', [r'Water was added to the sand and salt, and the mixture was stirred until the salt dissolved.']),
    (r'  & 4 & \\ \hline', [r'The mixture was filtered, and the sand was collected as the residue.']),
    (r'  & 5 & \\ \hline', [r'The filtrate was poured into an evaporating basin.']),
    (r'  & 6 & \\ \hline', [r'The filtrate was heated gently, and the Bunsen was turned off when crystals appeared.']),
    (r'  & 7 & \\ \hline', [r'The salt was left to cool and dry, and each substance was rated for purity.']),
    (r'& Split peas & & \\', [r'own', r'e.g.\ still stained green; a little sand stuck to them']),
    (r'& Iron filings & & \\', [r'own', r'e.g.\ almost pure: only they are magnetic']),
    (r'& Sand & & \\', [r'own', r'e.g.\ a little salt still on the sand']),
    (r'& Salt & & \\', [r'own', r'e.g.\ green colouring, and some sand if the paper tore']),
]

BLANK_ROWS = [
    # Experiment 2: sources of error
    (r'Deciding when the last sugar has gone', 1, None, [
        [r'Stirring faster in some trials than others', r'Count the stirs aloud, or follow a metronome app'],
        [r'Starting the stopwatch late', r'The person tipping in the sugar starts the stopwatch'],
    ]),
    # Experiment 4: Table 4.1 (the class's own containers)
    (r'\scaf{Petri dish} & \scaf{62.4}', 1, None, [
        [r'e.g.\ beaker', r'own', r'own', r'own', r'own', r'start $-$ last'],
        [r'e.g.\ test tube', r'own', r'own', r'own', r'own', r'start $-$ last'],
        [r'own container', r'own', r'own', r'own', r'own', r'start $-$ last'],
    ]),
    # Experiment 4: sources of error
    (r'Water spilled when moving the container', 1, None, [
        [r'Weighing on different balances', r'Use the same balance every time, and check it reads 0.0\,g empty'],
        [r'Containers in different places get more sun or draught', r'Keep them side by side, unless place is your factor'],
    ]),
    # Experiment 7: sources of error
    (r'The mud settled, so later pours were less muddy', 1, None, [
        [r'Different people judged the clearness', r'One person rates every filtrate, against the same white card'],
        [r'Mixture ran down the outside of the paper', r'Keep the paper below the rim and pour down a rod'],
    ]),
    # Experiment 9: risk assessment
    (r'Iron filings get in eyes', 1, None, [
        [r'Hot salt spits from the basin', r'Turn the Bunsen off when crystals appear', r'Cool the skin under running water; tell the teacher'],
        [r'Spilled peas or sand on the floor', r'Work over a tray', r'Sweep up straight away so nobody slips'],
    ]),
]

CTRL = r'  & Controlled & \\ \hline'


def ctrl(text):
    return r'  & Controlled & \ans{%s} \\ \hline' % text


SEQ = [
    (CTRL, [
        # Experiment 1
        ctrl(r'Amount of solid (one level spatula)'),
        ctrl(r'Stirring time (30\,s); temperature of the water'),
        # Experiment 2
        ctrl(r'Mass of sugar (4\,g) and volume of water (100\,mL)'),
        ctrl(r'Water temperature; stirring rate (one stir a second)'),
        # Experiment 4 (the surface-area example)
        ctrl(r'e.g.\ volume of water (the same in every container)'),
        ctrl(r'e.g.\ place: all containers side by side'),
        ctrl(r'e.g.\ the same balance, and the same days for weighing'),
        # Experiment 7
        ctrl(r'Volume of muddy water (50\,mL), stirred the same before each pour'),
        ctrl(r'The same funnel; the same rule for stopping the stopwatch'),
    ]),
]

SUBS = [
    # Experiment 1 · Task 1.3: the two lists
    (r'  \rule{0pt}{3.2cm} & \\ \hline',
     r'  \rule{0pt}{3.2cm}\ans{salt, sugar, instant coffee, bicarbonate soda} & \ans{sand, chalk powder, flour, cooking oil (floats in a layer)} \\ \hline'),
]
ALLOW_BLANK = []

BOXES = [
    # ── Experiment 1: Solubility ──────────────────────────────────────────────
    (r'No solid could be seen.} Classify the substance and give your reason.',
     r'Soluble. The colour does not matter: the liquid is clear, so you can see through it, and no solid is left. It made a clear solution.'),
    (r'\task Predict whether each substance in the results table will dissolve in water.',
     r'e.g.\ Sugar will dissolve, because it disappears when it is stirred into a drink. Sand will not dissolve, because it stays as grains in water. (Own predictions go in Table 1.1.)'),
    (r'\task How many of your predictions were correct?',
     r'Answers will vary. e.g.\ Seven of the eight were correct. Flour was wrong: I predicted it would dissolve, because it is a white powder like sugar, but it made a cloudy mixture and settled.'),
    (r'\task Instant coffee made a dark liquid.',
     r'Dissolved does not mean colourless. The coffee made a clear liquid (you can see through it) with no solid left, so it dissolved; its particles are spread through the water, colouring it.'),
    (r'\task Explain why it was important to use the same volume of water',
     r'To keep the test fair: only the substance changed. If one substance had more water or less solid, it might dissolve because of that, not because of what it is.'),
    (r'\task Write a conclusion for this experiment.',
     r'e.g.\ Sugar and instant coffee were found to be soluble in water: each formed a clear solution with no solid left. Sand and flour were found to be insoluble: each formed a cloudy mixture and the solid settled to the bottom.'),
    (r'\exttask Oil did not dissolve in water',
     r'Independent: the liquid (water, eucalyptus oil and a third liquid). Dependent: how many of the substances dissolve in each liquid (clear, with no solid left). Controlled: 10\,mL of each liquid, one level spatula of each substance, the same stirring time, the same temperature. Test every substance in each liquid the same way, and count how many dissolve.'),
    (r'\task Which skill will you focus on in Experiment 2?',
     r'Answers will vary. e.g.\ PA3: I will write out my working for each average and check the units.'),

    # ── Experiment 2: Surface Area and Dissolving ─────────────────────────────
    (r'Write a hypothesis for an experiment that tests whether stirring changes how fast salt dissolves.',
     r'If the stirring rate is increased, the time for the salt to dissolve will decrease, because stirring keeps bringing fresh water particles to the salt.'),
    (r'\pt{a}55\,s, 61\,s, 58\,s',
     r'$55 + 61 + 58 = 174$\newline $174 \div 3 = 58$\,s'),
    (r'\pt{b}20\,s, 23\,s, 47\,s',
     r'47\,s is an outlier: leave it out.\newline $20 + 23 = 43$, and $43 \div 2 = 21.5$\,s'),
    (r'\task Write your hypothesis. \skr{QP1}' + '\n' + r'\answerbox{2.4cm}',
     r'If the size of the sugar pieces is decreased, the time for the sugar to dissolve will decrease, because smaller pieces have more surface area for the water particles to hit.'),
    (r'\task Show your working for one of the averages.',
     r'Check the example: $150 + 162 + 141 = 453$\newline $453 \div 3 = 151$\,s'),
    (r'\task Describe the trend in your results. Use numbers from your table.',
     r'As the size of the pieces decreased, the time to dissolve decreased. Quote two averages with units, e.g.\ from the cube\textquotesingle s average to caster sugar\textquotesingle s average.'),
    (r'from Table 2.1, and say \emph{supported}',
     r'e.g.\ Supported: the time to dissolve fell as the pieces got smaller, from the cube\textquotesingle s average to caster sugar\textquotesingle s average (quote both, with units). One experiment cannot prove a hypothesis.'),
    (r'\task Use the particle model to explain why caster sugar dissolves faster',
     r'The tiny grains of caster sugar have a much larger surface area than one cube of the same mass. More solute particles are on the outside, where the solvent particles can hit them and pull them away, so more dissolve each second.'),
    (r'\exttask A sugar cube is 1\,cm on each side.',
     r'One cube: $6 \times 1 \times 1 = 6$\,cm\textsuperscript{2}\newline Eight small cubes: $8 \times 6 \times 0.5 \times 0.5 = 12$\,cm\textsuperscript{2}\newline Cutting a solid into smaller pieces gives it more surface area: here, twice as much.'),
    (r'\task Which skill will you focus on in Experiment 3?',
     r'Answers will vary. e.g.\ PC8: I will start the stopwatch at the same moment as I tip in the solid, every time.'),

    # ── Experiment 3: Fast and Slow Evaporation ───────────────────────────────
    (r'A student drew the set-up in pen, shaded the flame',
     r'Draw in pencil, with a ruler, so mistakes can be fixed.\newline Draw outlines only: no shading.\newline Put the labels to the side, each joined to its part by a straight line that does not cross another.'),
    (r'\task Predict which method will make the larger crystals.',
     r'e.g.\ Slow evaporation will make the larger crystals, because the particles have more time to join the crystals in a regular pattern.'),
    (r'\task Was your prediction correct? Use your observations to answer.',
     r'Answers will vary. e.g.\ Yes: I predicted slow evaporation would make larger crystals. The crystals on the watch glass were larger and could be seen one by one; the fast crystals were small and formed a crust.'),
    (r'\task Complete the sentence:',
     r'\dots smaller the crystals. In fast evaporation many tiny crystals start at once, with no time for particles to line up. In slow evaporation a few crystals start, and the particles have time to join them in a regular pattern, so they grow large.'),
    (r'\task The salt crystals were white, but there was no sign of water',
     r'It went into the air as water vapour. The change of state is evaporation: liquid to gas.'),
    (r'\task Salt farms in South Australia',
     r'Water evaporates from the surface. A wide, shallow pond has a large surface for the volume of water, and the Sun warms it through, so the water evaporates much faster.'),
    (r'\task Write one question about crystals that you could test',
     r'e.g.\ Does the temperature of the room affect the size of the salt crystals that form?'),
    (r'\exttask A student says, ``The crystals were bigger on the windowsill',
     r'Only something that happened at the same time: slow evaporation is the likely cause. Test it with two watch glasses of the same solution, one in the sun and one in the shade, everything else the same, and compare the crystals.'),
    (r'\task Which skill will you focus on in Experiment 4?',
     r'Answers will vary. e.g.\ CO2: I will draw in pencil with a ruler and put every label to the side.'),

    # ── Experiment 4: Rates of Evaporation ────────────────────────────────────
    (r'Write an aim for an experiment that tests whether a fan',
     r'To investigate the effect of changing the air movement (fan on or off) on the time a wet towel takes to dry.'),
    (r'\pt{a}Weigh it.',
     r'Weigh the Petri dish and its water on the electronic balance, and record the mass to 0.1\,g.'),
    (r'\pt{b}Leave it somewhere for a while.',
     r'Leave the Petri dish on the back bench, away from the window and heater, until the start of the next lesson.'),
    (r'\task Write your aim.',
     r'e.g.\ (surface area) To investigate the effect of changing the surface area of water on the mass of water lost by evaporation.'),
    (r'\task Write your hypothesis. \skr{QP1}' + '\n' + r'\answerbox{3.5cm}',
     r'e.g.\ If the surface area of the water is increased, the mass of water lost will increase, because more particles are at the surface where they can escape.'),
    (r'\task Write your method as numbered steps.',
     r'e.g.\ (surface area)\newline 1.\ Measure 20\,mL of water with a measuring cylinder and pour it into a Petri dish.\newline 2.\ Do the same for a beaker and a test tube, and label each with masking tape.\newline 3.\ Weigh each container and its water on the electronic balance, to 0.1\,g, and record the masses in Table 4.1.\newline 4.\ Leave the containers side by side on the back bench, away from the window and heater.\newline 5.\ At the start of each of the next three lessons, weigh each one again on the same balance and record the mass.\newline 6.\ Calculate the mass lost by each container.'),
    (r'\task Show how you calculated one mass lost.',
     r'Check the example: $62.4 - 49.5 = 12.9$\,g'),
    (r'\task Which container or condition had the fastest rate of evaporation?',
     r'The one that lost the most mass in the same time, with its mass lost quoted from Table 4.1 and compared with the others. e.g.\ the Petri dish, 12.9\,g, compared with the beaker and test tube (own masses).'),
    (r'from Table 4.1, and say \emph{supported}',
     r'The trend, backed by numbers from Table 4.1, and \emph{supported} or \emph{not supported}. e.g.\ Supported: the wider the container, the more mass it lost (quote two masses with units). One experiment cannot prove a hypothesis.'),
    (r'\task Explain your results using the particle model.',
     r'Only particles at the surface with enough energy can escape. More surface, a warmer place or moving air (which carries escaped particles away) lets more escape each minute. A cover traps them, so few are lost.'),
    (r'\task Was your method repeatable?',
     r'Answers will vary. e.g.\ Step 4 (\textquotedblleft leave them somewhere for a while\textquotedblright) was hard to follow: another group did not know where to put the containers. Rewritten: Leave the three containers side by side on the back bench, away from the window and heater, until the start of the next lesson.'),
    (r'\exttask Rate means \emph{how much per unit of time}.',
     r'$\text{rate} = \text{mass lost} \div \text{number of days}$, in g per day\newline $\text{days left} = \text{water remaining} \div \text{rate}$\newline (own numbers for the fastest container)'),
    (r'\task Which skill will you focus on in Experiment 5?',
     r'Answers will vary. e.g.\ PA2: I will choose an even scale that uses most of the grid before I plot any points.'),

    # ── Experiment 5: Solubility and Temperature ──────────────────────────────
    (r'Choose a scale for the horizontal axis and explain your choice.',
     r'The range is $60 - 20 = 40$\,\textdegree C, across 20 squares.\newline $40 \div 20 = 2$\,\textdegree C per square.\newline Start at 20\,\textdegree C with 2\,\textdegree C a square: it fills the grid, and 2s are easy to count.'),
    (r'\task Write a hypothesis: ',
     r'\dots will increase, because faster-moving water particles hit the solid harder and more often, pulling more of its particles away into the solution.'),
    (r'\task Describe the trend shown by your solubility curve.',
     r'As the temperature increased, the mass of potassium nitrate that dissolved increased. Quote two values from the curve with units, e.g.\ from about 3\,g at 20\,\textdegree C to (own value) at 60\,\textdegree C. The curve rises more steeply at higher temperatures.'),
    (r'\task Look at the results of each group in Table 5.1.',
     r'One group\textquotesingle s value far from the others at the same temperature, circled. A cause that fits: too low, the tube cooled while adding; too high, a portion was counted that had not fully dissolved.'),
    (r'\task Use your curve to estimate the mass',
     r'Draw a line up from 45\,\textdegree C to the curve, then across to the mass axis, and read the value with its unit. With the published values it is about 7.4\,g.'),
    (r'\task The published solubility of potassium nitrate is shown below.',
     r'Class values are usually lower, e.g.\ at 40\,\textdegree C the class average is below 6.4\,g. Adding 0.5\,g at a time means the last part-portion is never counted, and the tube cools a little each time solid goes in.'),
    (r'\task A saturated solution at 60',
     r'Crystals of potassium nitrate appear. At 60\,\textdegree C, 11.0\,g dissolves in 10\,mL; at 20\,\textdegree C only 3.2\,g can. So $11.0 - 3.2 = 7.8$\,g comes out of solution.'),
    (r'\exttask The solubility of table salt hardly changes',
     r'An almost flat line (36\,g to 39\,g per 100\,g of water). Cooling barely changes how much salt can dissolve, so almost none comes out. Evaporate the water instead.'),
    (r'\task Which skill will you focus on in Experiment 6?',
     r'Answers will vary. e.g.\ PC3: I will write a prevention and a response for every risk before I start.'),

    # ── Experiment 6: Growing Copper Sulfate Crystals ─────────────────────────
    (r'Explain why the class still uses the waste container.',
     r'A few drops from every student, in every class, every year, add up to a lot. The sewage plant cannot remove all of it, so it reaches rivers and the bay, where it harms water life. Scientists are responsible for the environment, not only themselves.'),
    (r'\task Explain how the crystal grew.',
     r'The solution was saturated. As water evaporated, there was not enough water left to hold all the copper sulfate, so some particles came out of solution and built onto the seed crystal in a regular pattern.'),
    (r'\task Small crystals often formed on the sides of the beaker too.',
     r'Scratches in the glass, and the drying edge at the water line, give places for new crystals to start. Copper sulfate that builds onto them is copper sulfate that cannot build onto the seed crystal.'),
    (r'\task Why must the solution be saturated before the seed crystal goes in?',
     r'If it were not, the solution could still dissolve more copper sulfate, so the seed crystal would start to dissolve, and might disappear completely.'),
    (r'\task Explain why the leftover solution went into the waste container',
     r'Copper sulfate is toxic to fish and other water life. The sewage plant does not remove all of it, so from the sink it would reach rivers and the bay. The waste container lets it be disposed of safely.'),
    (r'\task Suggest one change that could grow a larger crystal',
     r'One change and one measurement, e.g.\ Does a cooler, stiller place grow a longer copper sulfate crystal in two weeks? (Slower evaporation means fewer rival crystals.)'),
    (r'\exttask Copper sulfate crystals are blue, but if you heat them',
     r'Water, held inside the crystal. Heat some in a test tube and condense the steam in a cold tube; if the liquid is water, a few drops turn the white powder blue again.'),
    (r'\task Which skill will you focus on in Experiment 7?',
     r'Answers will vary. e.g.\ PC6: I will measure with a ruler at every lesson and record it straight away.'),

    # ── Experiment 7: Filtration ──────────────────────────────────────────────
    (r'Name the residue and the filtrate, and explain why the salt does not stay on the filter paper.',
     r'Residue: sand. Filtrate: salt water. The salt is dissolved: its particles are spread through the water and are far smaller than the pores, so they pass through with it.'),
    (r'\task Predict which filter will give the clearest filtrate',
     r'Filter paper will be clearest, because it has the smallest pores; the cloth will be fastest, because its gaps are biggest.'),
    (r'\task Which filter gave the clearest filtrate, and which was fastest?',
     r'Answers will vary. e.g.\ Filter paper gave the clearest filtrate and the cotton cloth was fastest. Quote both from Table 7.1: the clearness rating and the time, with units.'),
    (r'\task The clearest filter was not the fastest.',
     r'Small pores trap even small bits of mud, so the filtrate is clearer. But water has to squeeze through narrow holes, and the residue soon blocks them, so it filters slowly. Big pores let water through fast, and fine mud with it.'),
    (r'\task Even the clearest filtrate may not be safe to drink.',
     r'Germs and dissolved substances are far smaller than the pores, so they pass through. Boiling the water, or disinfecting it with chlorine, kills the germs.'),
    (r'\task Decanting is quicker than filtering.',
     r'When there is a lot of solid that settles quickly: pour off most of the clear liquid first, so the filter does not clog, then filter the rest.'),
    (r"\exttask Melbourne's drinking water passes through layers of sand and gravel",
     r'Bits of dirt are trapped in the tiny spaces between sand grains. Fine sand on top catches the smallest bits; the gravel underneath holds the sand up and lets the clean water drain away.'),
    (r'\task Which skill will you focus on in Experiment 8?',
     r'Answers will vary. e.g.\ PC7: I will check each piece of equipment before I start and say what it is for.'),

    # ── Experiment 8: Distillation ────────────────────────────────────────────
    (r'\task Predict the colour of the distillate',
     r'The distillate will be colourless, because only the water boils off. The salt and blue colouring stay in the flask, which turns a darker blue as the water leaves.'),
    (r'\task Describe what happened to the water, naming the two changes of state.',
     r'In the flask the water boiled (liquid to gas). The vapour travelled down the delivery tube and condensed (gas to liquid) in the cold test tube.'),
    (r'\task How do the watch glasses show that the distillate was pure water?',
     r'The distillate drop left nothing behind when it evaporated. The original solution left a ring of salt and blue colouring. So nothing was dissolved in the distillate.'),
    (r'\task Why did the salt and colouring stay in the flask?',
     r'Water boils at 100\,\textdegree C. Salt\textquotesingle s boiling point is over 1400\,\textdegree C, and the colouring does not boil either, so at the flask\textquotesingle s temperature only the water turned into vapour.'),
    (r'\task Compare distillation with the water cycle.',
     r'The Bunsen is like the Sun, giving water the energy to evaporate. The ice water is like the cold air high up, where vapour condenses into clouds and falls as rain.'),
    (r'\task Never taste the distillate',
     r'Lab glassware may hold traces of chemicals from other experiments; and salt water may have splashed or been sucked across, so it may not be pure. (Never taste anything in the lab.)'),
    (r"\exttask Wonthaggi's desalination plant",
     r'Boiling water takes a huge amount of energy: every litre must be heated to 100\,\textdegree C and turned into vapour. Reverse osmosis pumps water through a very fine membrane, which uses far less energy.'),
    (r'\task Which skill will you focus on in Experiment 9?',
     r'Answers will vary. e.g.\ PC1: I will write my method as numbered steps in the third person, with the amounts and units.'),

    # ── Experiment 9: The Great Green Mix Up ──────────────────────────────────
    (r'A mixture contains rice, flour and salt.',
     r'1.\ Sieve while it is dry: the rice stays in the sieve (size of the pieces).\newline 2.\ Add water and stir: the salt dissolves, the flour does not.\newline 3.\ Filter: the flour is the residue, the salt water is the filtrate (insoluble).\newline 4.\ Evaporate the filtrate to leave the salt. Sieve first: wet flour would stick to the rice.'),
    (r'\task Write the aim of the challenge.',
     r'To separate a mixture of split peas, sand, iron filings and salt into its substances, as pure as possible.'),
    (r'\task Which separation worked best?',
     r'One separation, its purity rating from Table 9.1, and the property it relied on. e.g.\ the iron filings were almost pure, because only they are magnetic.'),
    (r'\task Which substance was least pure?',
     r'The substance, what was in it, and the step that let it in. e.g.\ the salt, with sand in it, because the filter paper tore or the filtrate overflowed the paper.'),
    (r'\task Did the order you planned work?',
     r'Yes or no, and the reason, linked to a property. e.g.\ the magnet had to come before the water, because wet sand would stick to the iron; or the wet peas carried sand with them.'),
    (r'\task The green colouring dissolved in the water',
     r'Dissolve the salt and let it crystallise slowly: pure salt crystals form, and most colouring stays in the leftover liquid, which is poured off. Distillation would get the water back, but leaves the colouring with the salt.'),
    (r'\task Suggest two improvements to your method',
     r'Two changes, each tied to one substance. e.g.\ Rinse the peas with a little water over the beaker, so sand and salt wash off into the next step. Filter twice, so less sand reaches the salt.'),
    (r'\exttask Recycling plants separate mixed household waste.',
     r'Steel cans: magnetic, so big magnets lift them out. Glass: breaks into small pieces, so it is sieved out through screens. Paper and cardboard: large and light, so screens and blowers lift them off.'),
    (r'\task Look back over all nine experiments.',
     r'Answers will vary. e.g.\ PC2 has improved most: in Experiment 1 I forgot the controlled variables, but in Experiment 7 I named the volume of muddy water, the funnel and the stopping rule before I began.'),
]

# ── Drawings and graphs ───────────────────────────────────────────────────────
RED = r'line width=0.7pt, draw=AnsRed'
TXT = r'text=AnsRed, font=\scriptsize'


def reuse(fname, scale, shift):
    """Redraw one of the booklet's own worked-example diagrams in red."""
    s = open(os.path.join(HERE, fname), encoding='utf-8').read()
    m = re.search(r'\\begin\{tikzpicture\}\[scale=[0-9.]+\](.*?)\\end\{tikzpicture\}', s, re.S)
    body = m.group(1).replace('black!', 'AnsRed!').replace('Ink', 'AnsRed')
    return r'\solred\begin{scope}[shift={(%s)}, scale=%s]%s\end{scope}' % (shift, scale, body)


def columns_graph(ytop, step, yscale, bars, xlabel, ylabel, title, note):
    """Column graph on the grid. bars = [(label, height or None, solid?)]; None heights are 'own'."""
    s = [r'\draw[AnsRed, line width=0.8pt, ->] (2,1.3) -- ({\AW-0.5},1.3);',
         r'\draw[AnsRed, line width=0.8pt, ->] (2,1.3) -- (2,{\AH-1.3});']
    v = 0
    while v <= ytop:
        s.append(r'\draw[AnsRed] (2,%.2f) -- (1.85,%.2f) node[left, font=\scriptsize, text=AnsRed, fill=white, inner sep=1pt] {%d};'
                 % (1.3 + v * yscale, 1.3 + v * yscale, v))
        v += step
    x0 = 3.4
    for i, (lab, h, solid, ph) in enumerate(bars):
        x = x0 + i * 3.6
        hh = (h if h is not None else ph) * yscale
        style = 'AnsRed, line width=0.8pt, fill=white' if solid else 'AnsRed, dashed, line width=0.8pt, fill=white'
        s.append(r'\draw[%s] (%.2f,1.3) rectangle (%.2f,%.2f);' % (style, x, x + 2.0, 1.3 + hh))
        s.append(r'\node[%s, fill=white, inner sep=1pt] at (%.2f,0.75) {%s};' % (TXT, x + 1.0, lab))
        if h is not None:
            s.append(r'\node[%s, fill=white, inner sep=1pt] at (%.2f,%.2f) {%s};' % (TXT, x + 1.0, 1.3 + hh + 0.3, ('%g' % h)))
        else:
            s.append(r'\node[%s, fill=white, inner sep=1pt] at (%.2f,%.2f) {own};' % (TXT, x + 1.0, 1.3 + hh + 0.3))
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small, rotate=90] at (0.6,{(\AH+0.2)/2}) {%s};' % ylabel)
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small] at (9,0.2) {%s};' % xlabel)
    s.append(r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small\bfseries] at ({\AW/2+1},{\AH-0.45}) {%s};' % title)
    s.append(r'\node[anchor=north west, text=AnsRed, fill=white, inner sep=2pt, font=\small, align=left, text width=5.2cm] at ({\AW-6.0},{\AH-1.1}) {%s};' % note)
    return '\n'.join(s)


GRAPH_EXP2 = columns_graph(
    200, 50, 0.025, [(r'sugar cube', 151, True, 0), (r'granulated', None, False, 105), (r'caster', None, False, 60)],
    r'Size of pieces', r'Average time to dissolve (s)',
    r'Time for 4\,g of sugar to dissolve, by size of pieces',
    r'Own averages. Expected shape: the cube tallest, caster sugar shortest. The cube (151\,s) is the booklet\textquotesingle s example; dashed columns show where the other two go.')
GRAPH_EXP4 = columns_graph(
    15, 5, 0.38, [(r'Petri dish', 12.9, True, 0), (r'own container', None, False, 8), (r'own container', None, False, 5)],
    r'Container or condition', r'Mass lost (g)',
    r'Mass of water lost by each container',
    r'Own masses lost from Table 4.1. The Petri dish (12.9\,g) is the booklet\textquotesingle s example; dashed columns show where the others go.')

# Experiment 5: the published values give the expected shape of the solubility curve
PUB = [(20, 3.2), (30, 4.6), (40, 6.4), (50, 8.5), (60, 11.0)]


def gx(t):
    return 2 + (t - 20) * 0.3


def gy(m):
    return 1.2 + m * 0.62


GRAPH_EXP5 = '\n'.join([
    r'\draw[AnsRed, line width=0.8pt, ->] (2,1.2) -- (14.8,1.2);',
    r'\draw[AnsRed, line width=0.8pt, ->] (2,1.2) -- (2,{\AH-1.2});',
    '\n'.join(r'\draw[AnsRed] (%.2f,1.2) -- (%.2f,1.05) node[below, font=\scriptsize, text=AnsRed, fill=white, inner sep=1pt] {%d};' % (gx(t), gx(t), t)
              for t in range(20, 61, 10)),
    '\n'.join(r'\draw[AnsRed] (2,%.2f) -- (1.85,%.2f) node[left, font=\scriptsize, text=AnsRed, fill=white, inner sep=1pt] {%d};' % (gy(m), gy(m), m)
              for m in range(0, 13, 2)),
    r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small] at (8,0.3) {Temperature (\textdegree C)};',
    r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small, rotate=90] at (0.6,{(\AH+0.2)/2}) {Mass dissolved in 10\,mL (g)};',
    r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small\bfseries] at (8.4,{\AH-0.45}) {Mass of potassium nitrate that dissolves in 10\,mL of water};',
    '\n'.join(r'\draw[AnsRed, line width=0.8pt] (%.2f,%.2f) -- ++(0.2,0.2) (%.2f,%.2f) -- ++(-0.2,0.2) ;' % (gx(t) - 0.1, gy(m) - 0.1, gx(t) + 0.1, gy(m) - 0.1) for t, m in PUB),
    r'\draw[AnsRed, line width=0.9pt] plot[smooth] coordinates {%s};' % ' '.join('(%.2f,%.2f)' % (gx(t), gy(m) + 0.0) for t, m in PUB),
    r'\draw[AnsRed, dashed] (%.2f,1.2) -- (%.2f,%.2f) -- (2,%.2f);' % (gx(45), gx(45), gy(7.4), gy(7.4)),
    r'\node[%s, fill=white, inner sep=1pt, anchor=west] at (%.2f,%.2f) {45\,\textdegree C: about 7.4\,g};' % (TXT, gx(45) + 0.15, gy(7.4) - 0.5),
    r'\node[anchor=north west, text=AnsRed, fill=white, inner sep=2pt, font=\small, align=left, text width=5.4cm] at (2.6,{\AH-1.1}) '
    r'{Shape shown with the published values. The class averages should follow it, a little lower. Smooth line of best fit, not dot-to-dot.};',
])

# Experiment 3: salt crystals seen through the hand lens
_r = random.Random(11)


def lens_fast(cx, cy):
    s = [r'\draw[%s] (%.2f,%.2f) circle (2.35);' % (RED, cx, cy)]
    n = 0
    while n < 70:
        x, y = _r.uniform(-2.1, 2.1), _r.uniform(-2.1, 2.1)
        if x * x + y * y < 2.05 ** 2:
            s.append(r'\draw[AnsRed, line width=0.5pt] (%.2f,%.2f) rectangle ++(0.11,0.11);' % (cx + x, cy + y))
            n += 1
    s.append(r'\node[%s] at (%.2f,%.2f) {many tiny crystals};' % (TXT, cx, cy - 2.75))
    return '\n'.join(s)


def cube(x, y, a):
    d = a * 0.35
    return (r'\draw[AnsRed, line width=0.6pt] (%.2f,%.2f) rectangle ++(%.2f,%.2f) '
            r'(%.2f,%.2f) -- ++(%.2f,%.2f) -- ++(%.2f,0) -- ++(0,%.2f) -- ++(%.2f,%.2f) '
            r'(%.2f,%.2f) -- ++(%.2f,%.2f);' % (x, y, a, a, x, y + a, d, d, a, -a, -d, -d, x + a, y + a, d, d))


def lens_slow(cx, cy):
    s = [r'\draw[%s] (%.2f,%.2f) circle (2.35);' % (RED, cx, cy)]
    for dx, dy, a in [(-1.1, 0.5, 0.8), (0.3, 0.9, 0.7), (0.4, -0.7, 0.9), (-1.2, -0.8, 0.65), (-0.2, -0.1, 0.5)]:
        s.append(cube(cx + dx, cy + dy, a))
    s.append(r'\node[%s] at (%.2f,%.2f) {a few large crystals (cubes)};' % (TXT, cx, cy - 2.75))
    return '\n'.join(s)


# Experiment 6: the copper sulfate crystal through the hand lens
def crystal(cx, cy, a, length):
    d = a * 0.4
    return '\n'.join([
        r'\draw[AnsRed, line width=0.8pt] (%.2f,%.2f) rectangle ++(%.2f,%.2f);' % (cx, cy, a, a),
        r'\draw[AnsRed, line width=0.8pt] (%.2f,%.2f) -- ++(%.2f,%.2f) -- ++(%.2f,0) -- ++(0,%.2f) -- ++(%.2f,%.2f) (%.2f,%.2f) -- ++(%.2f,%.2f);'
        % (cx, cy + a, d, d, a, -a, -d, -d, cx + a, cy + a, d, d),
        r'\draw[AnsRed, line width=0.5pt] (%.2f,%.2f) -- (%.2f,%.2f) node[%s, anchor=west] {face};' % (cx + a / 2, cy + a / 2, cx + a + d + 0.5, cy + a * 0.2, TXT),
        r'\draw[AnsRed, line width=0.5pt] (%.2f,%.2f) -- (%.2f,%.2f) node[%s, anchor=east] {edge};' % (cx, cy + a * 0.3, cx - 0.5, cy + a * 0.3 - 0.4, TXT),
        r'\node[%s] at (%.2f,0.7) {length: %s};' % (TXT, cx + a / 2 + d / 2, length),
    ])


# Experiment 9: flow chart
FB = r'\tikzset{fb/.style={draw=AnsRed, rounded corners=2pt, fill=white, text=AnsRed, font=\small, align=center, inner sep=3pt, minimum height=0.75cm}}'
FLOW = FB + r'''
\node[fb, text width=7cm] (a) at (6,8.2) {Whole mixture: split peas, sand, iron filings, salt, green colouring};
\node[fb, text width=7cm] (b) at (6,6.3) {Sand, iron filings, salt, green colouring};
\node[fb, text width=7cm] (c) at (6,4.5) {Sand, salt, green colouring};
\node[fb, text width=7cm] (d) at (6,2.7) {Salt water with the colouring (filtrate)};
\node[fb, text width=7cm] (e) at (6,1.0) {Salt (with the colouring)};
\draw[AnsRed, ->] (a.south) -- (b.north) node[midway, left=0.1cm, text=AnsRed, font=\scriptsize] {sieving};
\draw[AnsRed, ->] (b.south) -- (c.north) node[midway, left=0.1cm, text=AnsRed, font=\scriptsize] {magnetic separation};
\draw[AnsRed, ->] (c.south) -- (d.north) node[midway, left=0.1cm, text=AnsRed, font=\scriptsize, align=right] {add water, stir, filter};
\draw[AnsRed, ->] (d.south) -- (e.north) node[midway, left=0.1cm, text=AnsRed, font=\scriptsize] {evaporation};
\node[fb, text width=2.6cm] (p) at (13.6,7.25) {Split peas};
\node[fb, text width=2.6cm] (i) at (13.6,5.4) {Iron filings};
\node[fb, text width=2.6cm] (s) at (13.6,3.6) {Sand (residue)};
\draw[AnsRed, ->] (6,7.25) -- (p.west);
\draw[AnsRed, ->] (6,5.4) -- (i.west);
\draw[AnsRed, ->] (6,3.6) -- (s.west);'''

# Experiment 7: filtration set-up, drawn from the booklet's own equipment shapes
FILTER = r'''\solred
\begin{scope}[shift={(3.0,1.0)}]
  \begin{scope}[shift={(-0.57,1.0)}]\eqStand\end{scope}
  \begin{scope}[shift={(0.8,0)}]\eqBeaker\end{scope}
  \fill[AnsRed!12] (0.82,0.02) rectangle (2.58,0.85);
  \draw[AnsRed, line width=0.8pt] (0.82,0.85) -- (2.58,0.85);
  \begin{scope}[shift={(0.75,2.2)}]\eqFunnel\end{scope}
  \draw[AnsRed, line width=1.1pt, fill=AnsRed!10] (1.0,4.25) -- (1.675,3.2) -- (2.35,4.25) -- cycle;
  \draw[AnsRed, line width=0.8pt] (1.15,3.95) -- (2.2,3.95);
  \foreach \p in {(1.55,3.45),(1.75,3.4),(1.65,3.6),(1.85,3.55),(1.45,3.7)}{\fill[AnsRed] \p circle (0.05);}
  \draw[AnsRed, line width=1.6pt] (3.9,5.3) -- (2.1,4.1);
  \eqlab{(3.5,5.05)}{(4.3,5.5)}{stirring rod}
  \eqlab{(2.45,4.4)}{(4.3,4.7)}{funnel}
  \eqlab{(2.2,3.95)}{(4.3,4.0)}{muddy water (the mixture)}
  \eqlab{(2.0,3.6)}{(4.3,3.4)}{filter paper}
  \eqlab{(1.65,3.45)}{(4.3,2.8)}{residue (stays in the paper)}
  \eqlab{(2.6,1.6)}{(4.3,1.7)}{beaker}
  \eqlab{(2.58,0.5)}{(4.3,0.7)}{filtrate (passes through)}
  \eqlabl{(0.1,4.3)}{(-0.7,4.6)}{retort stand}
\end{scope}'''

# Experiment 8: the distillation set-up, redrawn from the technique box
DISTIL = reuse('exp8.tex', '0.95', '6.0,1.6')
# Experiment 3: the evaporation set-up, redrawn from the worked example
BASIN = reuse('exp3.tex', '0.9', '3.0,0.8')

DRAWS = [
    # Experiment 2 · Task 2.5
    (r'\task Draw a column graph of the average times.', GRAPH_EXP2),
    # Experiment 3 · Task 3.2 and 3.3
    (r'\task Draw a scientific diagram of the fast-evaporation set-up.', BASIN),
    (r'\task Draw what you saw through the hand lens.', lens_fast(4.0, 3.2)),
    (r'\nameline{Fast evaporation}', lens_slow(4.0, 3.2)),
    # Experiment 4 · Task 4.7
    (r'\task Draw a column graph of the mass lost by each container or condition.', GRAPH_EXP4),
    # Experiment 5 · Task 5.2
    (r'\task Plot the class averages as a line graph', GRAPH_EXP5),
    # Experiment 6 · Task 6.2
    (r'\task Draw your crystal through the hand lens on the first and last days.',
     crystal(2.6, 2.0, 0.8, r'own measurement (smallest)')),
    (r'\nameline{Day 0}', crystal(2.0, 1.6, 2.6, r'own measurement (the longest side)')),
    # Experiment 7 · Task 7.3
    (r'\task Draw a scientific diagram of your filtration set-up.', FILTER),
    # Experiment 8 · Task 8.3
    (r'\task Draw a scientific diagram of your set-up without looking at the technique box.', DISTIL),
    # Experiment 9 · Task 9.3
    (r'\task Draw a flow chart of your separations', FLOW),
]
