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
    'mass': r'The amount of matter in an object, measured in grams (g) or kilograms (kg).',
    'electronic-balance': r'An instrument that measures mass; ours read to the nearest 0.1\,g.',
    'mass-by-difference': r'Finding the mass of a substance by weighing its container with and without it, then subtracting.',
    'conservation-of-mass': r'Mass is not made or destroyed when substances are mixed or separated.',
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
    (r'& Fast (highest setting) & & & \\', [r'own time', r'e.g.\ small, many tiny crystals', r'e.g.\ white crust of tiny cubes']),
    (r'& Slow (setting 3) & & & \\', [r'own time (longer than fast)', r'e.g.\ larger, easy to see one by one', r'e.g.\ clear cubes, some joined']),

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
    (r'& Chalk and water & & \\', [r'e.g.\ white chalk, because chalk does not dissolve', r'e.g.\ clear water, because the chalk stays behind']),
    (r'& Copper sulfate solution & & \\', [r'e.g.\ nothing, or a faint blue stain', r'e.g.\ the same blue solution, because the copper sulfate is dissolved']),
    (r'& Chalk and water & & & \\', [r'e.g.\ white and cloudy', r'own; e.g.\ clear and colourless', r'own; e.g.\ a white layer of chalk']),
    (r'& Copper sulfate solution & & & \\', [r'e.g.\ clear and blue', r'own; e.g.\ clear and blue, the same as before', r'own; e.g.\ no solid, but the paper is stained blue']),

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
    (r'& Watch glass: drop of original solution & \\', [r'e.g.\ a ring of blue copper sulfate crystals left']),

    # ── Experiment 9 ──────────────────────────────────────────────────────────
    (r'& A & Empty measuring cylinder & \\', [r'own']),
    (r'& B & Measuring cylinder with the Great Green Mix Up & \\', [r'own']),
    (r'& C & Empty conical flask & \\', [r'own']),
    (r'& D & Conical flask after filtration & \\', [r'own']),
    (r'& E & Conical flask after distillation & \\', [r'own']),
    (r'& F & Measuring cylinder after distillation & \\', [r'own']),
    (r'& Residue in the filter paper & \\', [r'own; e.g.\ a damp solid, stained by the colouring']),
    (r'& Filtrate in the conical flask & \\', [r'own; e.g.\ clearer than the mixture, but still coloured']),
    (r'& Inside the flask while it was heated & \\', [r'e.g.\ bubbles, and steam rising into the tubing']),
    (r'& Left in the conical flask after distillation & \\', [r'own; e.g.\ a little dark, coloured liquid or a coloured solid']),
    (r'& Liquid collected in the boiling tube & \\', [r'e.g.\ clear and colourless']),
    (r'& Great Green Mix Up & B $-$ A & \\', [r'own']),
    (r'& Filtrate & D $-$ C & \\', [r'own']),
    (r'& Residue (left in the filter paper) & mixture $-$ filtrate & \\', [r'own']),
    (r'& Solids left after distillation & E $-$ C & \\', [r'own']),
    (r'& Water collected & F $-$ A & \\', [r'own']),
]
BLANK_ROWS = [
    # Experiment 2: sources of error
    (r'Deciding when the last sugar has gone', 1, None, [
        [r'Stirring faster in some trials than others', r'Count the stirs aloud, or follow a metronome app'],
        [r'Starting the stopwatch late', r'The person tipping in the sugar starts the stopwatch'],
    ]),
    # Experiment 4: Table 4.1 (the class's own containers)
    (r'\scaf{Petri dish} & \scaf{62.4}', 1, None, [
        [r'e.g.\ beaker', r'own', r'own', r'start $-$ end'],
        [r'e.g.\ test tube', r'own', r'own', r'start $-$ end'],
        [r'own container', r'own', r'own', r'start $-$ end'],
    ]),
    # Experiment 4: sources of error
    (r'Water spilled when moving the container', 1, None, [
        [r'Weighing on different balances', r'Use the same balance every time, and check it reads 0.0\,g empty'],
        [r'Containers in different places get more sun or draught', r'Keep them side by side, unless place is your factor'],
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
    (r'A student drew the set-up in pen, drew the hot plate as a 3D box',
     r'Draw in pencil, with a ruler, so mistakes can be fixed.\newline Draw a 2D side view, in outline only.\newline Put the labels to the side, each joined to its part by a straight line that does not cross another.'),
    (r'\task Predict which method will make the larger crystals.',
     r'e.g.\ Slow evaporation will make the larger crystals, because the particles have more time to join the crystals in a regular pattern.'),
    (r'\task Was your prediction correct? Use your observations to answer.',
     r'Answers will vary. e.g.\ Yes: I predicted slow evaporation would make larger crystals. The crystals from setting 3 were larger and could be seen one by one; the fast crystals were small and formed a crust.'),
    (r'\task Complete the sentence:',
     r'\dots smaller the crystals. In fast evaporation many tiny crystals start at once, with no time for particles to line up. In slow evaporation a few crystals start, and the particles have time to join them in a regular pattern, so they grow large.'),
    (r'\task The salt crystals were white, but there was no sign of water',
     r'It went into the air as water vapour. The change of state is evaporation: liquid to gas.'),
    (r'\task Salt farms in South Australia',
     r'Water evaporates from the surface. A wide, shallow pond has a large surface for the volume of water, and the Sun warms it through, so the water evaporates much faster.'),
    (r'\task Write one question about crystals that you could test',
     r'e.g.\ Does the temperature of the room affect the size of the salt crystals that form?'),
    (r'\exttask A student says, ``The slow crystals were bigger because that evaporating basin',
     r'Only something that happened at the same time: slow evaporation is the likely cause. Test it with two basins of different shapes, both on the same setting, with the same volume of the same solution, and compare the crystals.'),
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
     r'e.g.\ (surface area)\newline 1.\ Measure 20\,mL of water with a measuring cylinder and pour it into a Petri dish.\newline 2.\ Do the same for a beaker and a test tube, and label each with masking tape.\newline 3.\ Weigh each container and its water on the electronic balance, to 0.1\,g, and record the masses in Table 4.1.\newline 4.\ Leave the containers side by side on the back bench, away from the window and heater.\newline 5.\ At the end of the experiment, weigh each one again on the same balance and record the mass.\newline 6.\ Calculate the mass lost by each container: start mass $-$ end mass.'),
    (r'\task Show how you calculated one mass lost.',
     r'Check the example: $62.4 - 49.5 = 12.9$\,g'),
    (r'\task Which container or condition had the fastest rate of evaporation?',
     r'The one that lost the most mass in the same time, with its mass lost quoted from Table 4.1 and compared with the others. e.g.\ the Petri dish, 12.9\,g, compared with the beaker and test tube (own masses).'),
    (r'from Table 4.1, and say \emph{supported}',
     r'The trend, backed by numbers from Table 4.1, and \emph{supported} or \emph{not supported}. e.g.\ Supported: the wider the container, the more mass it lost (quote two masses with units). One experiment cannot prove a hypothesis.'),
    (r'\task Explain your results using the particle model.',
     r'Only particles at the surface with enough energy can escape. More surface or a warmer place lets more escape each minute. A cover traps them, so few are lost.'),
    (r'\task Was your method repeatable?',
     r'Answers will vary. e.g.\ Step 4 (\textquotedblleft leave them somewhere for a while\textquotedblright) was hard to follow: another group did not know where to put the containers. Rewritten: Leave the three containers side by side on the back bench, away from the window and heater, until the end of the experiment.'),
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
     r'As the temperature increased, the mass of sodium bicarbonate that dissolved increased. Quote two values from the curve with units, e.g.\ from about 1.9\,g at 20\,\textdegree C to (own value) at 60\,\textdegree C. The curve rises steadily, a little more steeply at higher temperatures.'),
    (r'\task Look at the results of each group in Table 5.1.',
     r'One group\textquotesingle s value far from the others at the same temperature, circled. A cause that fits: too low, the tube cooled while adding; too high, a portion was counted that had not fully dissolved.'),
    (r'\task Use your curve to estimate the mass',
     r'Draw a line up from 45\,\textdegree C to the curve, then across to the mass axis, and read the value with its unit. With the published values it is about 2.7\,g.'),
    (r'\task The published solubility of sodium bicarbonate is shown below.',
     r'Class values are usually lower, e.g.\ at 40\,\textdegree C the class average is below 2.5\,g. Adding 0.2\,g at a time means the last part-portion is never counted; sodium bicarbonate dissolves slowly, so a minute of stirring may not be enough; and the tube cools a little each time solid goes in.'),
    (r'\task A saturated solution at 60',
     r'Crystals of sodium bicarbonate appear. At 60\,\textdegree C, 3.3\,g dissolves in 20\,mL; at 20\,\textdegree C only 1.9\,g can. So $3.3 - 1.9 = 1.4$\,g comes out of solution.'),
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
    (r'\pt{a}Chalk and water',
     r'Residue: chalk. Filtrate: water, clear and colourless.'),
    (r'\pt{b}Copper sulfate solution',
     r'No residue, only a blue stain on the paper. Filtrate: the copper sulfate solution, still blue.'),
    (r'\task Which substance is soluble in water, and which is insoluble?',
     r'Copper sulfate is soluble: it passed through the filter paper and the filtrate stayed blue. Chalk is insoluble: it was left on the filter paper and the filtrate was clear.'),
    (r'\task Explain why the copper sulfate passed through the filter paper',
     r'Dissolved copper sulfate is spread through the water as particles far smaller than the pores in the filter paper, so they pass through with the water. Chalk does not dissolve: it stays as pieces much bigger than the pores, so it is trapped.'),
    (r'\task Compare your results with your predictions.',
     r'Answers will vary. e.g.\ My prediction for the chalk was right. I expected some blue to stay on the paper, but the filtrate was just as blue as the solution.'),
    (r'\task The copper sulfate filtrate is clear, but it is not pure water.',
     r'Evaporate the water: heat the filtrate gently in an evaporating basin (Experiment 3), or leave it somewhere still so that copper sulfate crystals grow slowly (Experiment 6).'),
    (r'\task Decanting is quicker than filtering.',
     r'When there is a lot of solid that settles quickly: pour off most of the clear liquid first, so the filter does not clog, then filter the rest.'),
    (r"\exttask Melbourne's drinking water passes through layers of sand and gravel",
     r'Bits of dirt are trapped in the tiny spaces between sand grains. Fine sand on top catches the smallest bits; the gravel underneath holds the sand up and lets the clean water drain away.'),
    (r'\task Which skill will you focus on in Experiment 8?',
     r'Answers will vary. e.g.\ PC7: I will check each piece of equipment before I start and say what it is for.'),

    # ── Experiment 8: Distillation ────────────────────────────────────────────
    (r'\task Predict the colour of the distillate',
     r'The distillate will be colourless, because only the water boils off. The blue copper sulfate stays in the flask, which turns a darker blue as the water leaves.'),
    (r'\task Describe what happened to the water, naming the two changes of state.',
     r'In the flask the water boiled (liquid to gas). The vapour travelled down the delivery tube and condensed (gas to liquid) in the cold test tube.'),
    (r'\task How do the watch glasses show that the distillate was pure water?',
     r'The distillate drop left nothing behind when it evaporated. The original solution left a ring of blue copper sulfate crystals. So nothing was dissolved in the distillate.'),
    (r'\task Why did the copper sulfate stay in the flask?',
     r'Water boils at 100\,\textdegree C. Copper sulfate does not boil anywhere near the temperature in the flask, so only the water turns to vapour and leaves; the copper sulfate stays behind and the solution gets darker blue.'),
    (r'\task Compare distillation with the water cycle.',
     r'The hot plate is like the Sun, giving water the energy to evaporate. The ice water is like the cold air high up, where vapour condenses into clouds and falls as rain.'),
    (r'\task Never taste the distillate',
     r'Lab glassware may hold traces of chemicals from other experiments; and copper sulfate solution may have splashed or been sucked across, so it may not be pure. (Never taste anything in the lab.)'),
    (r"\exttask Wonthaggi's desalination plant",
     r'Boiling water takes a huge amount of energy: every litre must be heated to 100\,\textdegree C and turned into vapour. Reverse osmosis pumps water through a very fine membrane, which uses far less energy.'),
    (r'\task Which skill will you focus on in Experiment 9?',
     r'Answers will vary. e.g.\ PC1: I will write my method as numbered steps in the third person, with the amounts and units.'),

    # ── Experiment 9: The Great Green Mix Up ──────────────────────────────────
    (r'Find the mass of the salt.',
     r'54.1\,g $-$ 52.8\,g $=$ \textbf{1.3\,g} of salt'),
    (r'Calculate the missing mass and suggest where it went.',
     r'20.0\,g $-$ (17.5\,g $+$ 0.6\,g) $=$ \textbf{1.9\,g} missing.\newline e.g.\ steam escaped before it condensed in the collecting tube; drops stayed inside the delivery tube and the flask.'),
    (r'\task Predict what will be left in the filter paper',
     r'e.g.\ Filter paper: the insoluble solid, because its pieces are too big for the pores.\newline Flask: the dissolved solids and the green colouring, because they do not boil away.\newline Boiling tube: clear, colourless water, because only the water boils and condenses.'),
    (r'\task Show your working for the mass of the filtrate.',
     r'Mass of filtrate $=$ D $-$ C, using own masses from Table 9.1.'),
    (r'\pt{a}Filtration',
     r'The insoluble solid stayed in the filter paper as the residue, because its pieces are too big to pass through the pores. The water and the dissolved substances passed through.'),
    (r'\pt{b}Distillation',
     r'The water boiled off and condensed in the boiling tube. The dissolved solids and the colouring stayed in the flask, because their boiling points are much higher.'),
    (r'\task Add up the residue,',
     r'Own values. The total is usually a little less than the mass of the Great Green Mix Up; the difference is the mass that was lost.'),
    (r'\task Give two places where mass was lost',
     r'Any two, e.g.\ water soaked into the filter paper, so it never reached the filtrate; steam escaped from the end of the tubing before it condensed; drops stayed on the inside of the measuring cylinder, flask or tubing.'),
    (r'\task The measuring cylinder was rinsed',
     r'Rinse water left in the cylinder is weighed with the distillate, so F is too big and the mass of water collected comes out too large. Dry the cylinder, or weigh it again after rinsing.'),
    (r'\task Why was the hot plate turned off before the flask boiled dry?',
     r'A dry flask overheats and can crack, and the solids left in it can spit or burn. The hot plate stays hot, so it finishes evaporating the last of the liquid.'),
    (r'\task Was the liquid in the boiling tube pure water?',
     r'e.g.\ Probably, if it was clear and colourless. Put a drop on a watch glass and let it evaporate: pure water leaves nothing behind, but a drop of the mixture leaves a ring of solid.'),
    (r'\task Suggest two improvements to the method',
     r'Any two, each linked to accuracy. e.g.\ Dry the measuring cylinder before step 11, so rinse water is not weighed as distillate. Stand the boiling tube in ice water, so less steam escapes. Dry and weigh the filter paper before and after, to find the residue directly.'),
    (r'\exttask A student says, \emph{``The parts weighed less',
     r'Mass cannot be destroyed: every part of the mixture is still somewhere. The missing mass is water soaked into the filter paper, liquid stuck to the glass, and steam that escaped into the room. If all of it were collected, the parts would add up to the mass of the mixture.'),
    (r'\task Look back over all nine experiments.',
     r'Answers will vary. e.g.\ PC2 has improved most: in Experiment 1 I forgot the controlled variables, but in Experiment 4 I named the volume of water, the place and the balance before I began.'),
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
PUB = [(20, 1.9), (30, 2.2), (40, 2.5), (50, 2.9), (60, 3.3)]


def gx(t):
    return 2 + (t - 20) * 0.3


def gy(m):
    return 1.2 + m * 2.0


GRAPH_EXP5 = '\n'.join([
    r'\draw[AnsRed, line width=0.8pt, ->] (2,1.2) -- (14.8,1.2);',
    r'\draw[AnsRed, line width=0.8pt, ->] (2,1.2) -- (2,{\AH-1.2});',
    '\n'.join(r'\draw[AnsRed] (%.2f,1.2) -- (%.2f,1.05) node[below, font=\scriptsize, text=AnsRed, fill=white, inner sep=1pt] {%d};' % (gx(t), gx(t), t)
              for t in range(20, 61, 10)),
    '\n'.join(r'\draw[AnsRed] (2,%.2f) -- (1.85,%.2f) node[left, font=\scriptsize, text=AnsRed, fill=white, inner sep=1pt] {%.1f};' % (gy(k / 2), gy(k / 2), k / 2)
              for k in range(0, 8)),
    r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small] at (8,0.3) {Temperature (\textdegree C)};',
    r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small, rotate=90] at (0.6,{(\AH+0.2)/2}) {Mass dissolved in 20\,mL (g)};',
    r'\node[text=AnsRed, fill=white, inner sep=1pt, font=\small\bfseries] at (8.4,{\AH-0.45}) {Mass of sodium bicarbonate that dissolves in 20\,mL of water};',
    '\n'.join(r'\draw[AnsRed, line width=0.8pt] (%.2f,%.2f) -- ++(0.2,0.2) (%.2f,%.2f) -- ++(-0.2,0.2) ;' % (gx(t) - 0.1, gy(m) - 0.1, gx(t) + 0.1, gy(m) - 0.1) for t, m in PUB),
    r'\draw[AnsRed, line width=0.9pt] plot[smooth] coordinates {%s};' % ' '.join('(%.2f,%.2f)' % (gx(t), gy(m) + 0.0) for t, m in PUB),
    r'\draw[AnsRed, dashed] (%.2f,1.2) -- (%.2f,%.2f) -- (2,%.2f);' % (gx(45), gx(45), gy(2.7), gy(2.7)),
    r'\node[%s, fill=white, inner sep=1pt, anchor=west] at (%.2f,%.2f) {45\,\textdegree C: about 2.7\,g};' % (TXT, gx(45) + 0.15, gy(2.7) - 0.5),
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


# Experiment 7: filtration set-up, drawn from the booklet's own equipment shapes
FILTER = r'''\solred
\begin{scope}[shift={(3.5,1.2)}]
  \fill[AnsRed!8] (0.08,0.02) -- (2.12,0.02) -- (1.77,0.7) -- (0.43,0.7) -- cycle;
  \draw[AnsRed, line width=0.8pt] (0.43,0.7) -- (1.77,0.7);
  \draw[eq] (0.75,2.7) -- (0.8,2.6) -- (0.8,1.4) -- (0,0) -- (2.2,0) -- (1.4,1.4) -- (1.4,2.6) -- (1.45,2.7);
  \begin{scope}[shift={(0,-0.55)}]
    \draw[AnsRed, line width=0.8pt, fill=white] (0.32,4.15) -- (1.88,4.15) -- (1.1,3.1) -- cycle;
    \fill[AnsRed!35] (0.75,3.62) -- (1.45,3.62) -- (1.1,3.15) -- cycle;
    \draw[eq] (0.1,4.3) -- (0.97,3.05) -- (0.97,1.6) (2.1,4.3) -- (1.23,3.05) -- (1.23,1.5) -- (0.97,1.6);
  \end{scope}
  \eqlab{(1.95,3.67)}{(3.4,3.95)}{filter funnel}
  \eqlab{(1.62,3.35)}{(3.4,3.35)}{filter paper}
  \eqlab{(1.3,2.85)}{(3.4,2.75)}{residue: chalk}
  \eqlab{(1.4,1.9)}{(3.4,2.0)}{conical flask}
  \eqlab{(1.6,0.4)}{(3.4,0.6)}{filtrate: clear water}
\end{scope}'''

# Experiment 8: the distillation set-up, redrawn from the technique box
DISTIL = reuse('exp8.tex', '0.95', '6.0,1.6')
# Experiment 3: the evaporation set-up, redrawn from the worked example
BASIN = reuse('exp3.tex', '1.5', '4.0,1.2')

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
    (r'\task Draw a scientific diagram of your filtration set-up for the chalk and water.', FILTER),
    # Experiment 8 · Task 8.3
    (r'\task Draw a scientific diagram of your set-up without looking at the technique box.', DISTIL),
]
