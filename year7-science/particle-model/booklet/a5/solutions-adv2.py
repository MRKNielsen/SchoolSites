# Answers for Advanced Particle Model, Book 2 (A5): Topics 4-6.
# Build: python3 tools/make_solutions.py year7-science/particle-model/booklet/a5/solutions-adv2.py
# The Advanced books have no slides of their own, so these are model answers
# written from the booklet's readings and worked examples. Vocabulary follows the
# readings' wording (sublimation as on the Lesson 5 slide).

STUDENT = 'Advanced_Particle_Model_Yr7_A5_Book2'

LABELS = [
    (r'pdftitle={The Particle Model — Lesson Booklet (A5)}',
     r'pdftitle={Advanced Particle Model — Book 2 (Solutions)}'),
    (r'{Advanced Particle Model 2\\[-1pt]{\normalfont\headingfont\scriptsize Topics 4--6}};',
     r'{Advanced Particle Model 2\\[-1pt]{\normalfont\headingfont\scriptsize Topics 4--6}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\large Book 2 \textbullet\ Topics 4--6 \textbullet\ Above the Year 7 level}',
     r'{\headingfont\large Book 2 \textbullet\ Topics 4--6 \textbullet\ Above the Year 7 level \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'latent-heat': r"Energy that changes the state of a substance without changing its temperature (from a Latin word for ``hidden'').",
    'plateau': r'A flat part of a heating or cooling curve, where the temperature stays the same while the substance changes state.',
    'sublimation': r'A solid turning straight into a gas, without melting first.',
    'pressure-cooker': r'A sealed pot that traps steam and raises the pressure, so water boils at about 120\,\textdegree C and food cooks faster.',
    'collision': r'When a particle crashes into another particle or into the walls of its container.',
    'air-pressure': r'The push of the air on everything in it, caused by the weight of the air above. About 101\,kPa at sea level.',
    'sealed': r'Closed so that nothing can get in or out.',
    'kilopascal-kpa': r'The unit used to measure pressure.',
    'vacuum': r'A space with no particles in it at all, so there is no pressure.',
    'displace': r'To push something out of the way and take its place, as an object does to water.',
    'average-density': r'The total mass of an object divided by its total volume, including any air spaces inside.',
    'archimedes-principle': r'The buoyant force on an object equals the weight of the liquid or gas it displaces.',
    'ballast': r'Heavy material, or water in tanks, carried to make a ship or submarine heavier or steadier.',
}

GLOSS = {
    'Air pressure': 'the push of the air, from the weight of air above us',
    "Archimedes' principle": 'buoyant force = weight of the liquid or gas displaced',
    'Average density': 'total mass $\\div$ total volume, air spaces included',
    'Ballast': 'weight, or water in tanks, carried to sink or steady a vessel',
    'Buoyant force': 'the upward push of a liquid or gas on an object in it',
    'Collision': 'a particle crashing into another particle or a wall',
    'Displace': 'push out of the way and take the place of',
    'Gas pressure': 'the push of a gas on its container, from particles hitting it',
    'Heating curve': 'a graph of temperature against time while heating',
    'Kilopascal (kPa)': 'the unit of pressure',
    'Latent heat': 'energy that changes state without changing temperature',
    'Plateau': 'a flat part of a heating or cooling curve',
    'Pressure cooker': 'a sealed pot: higher pressure, water boils at about 120\\,\\textdegree C',
    'Sealed': 'closed so nothing can get in or out',
    'Sublimation': 'a solid turning straight into a gas',
    'Vacuum': 'a space with no particles, so no pressure',
}

ROWS = [(r'\label{voc:%s}' % k, [v]) for k, v in VOCAB.items()]
ROWS += [(r'  & %s & \pageref' % k, [r'\ansmid{%s}' % v]) for k, v in GLOSS.items()]
ROWS += [
    # Topic 5 · up or down
    (r'& A sealed jar is left in the sun & & A sealed syringe is pulled out & \\', [r'UP', r'DOWN']),
    (r'& More air is pumped into a tyre & & Air is let out of a tyre & \\', [r'UP', r'DOWN']),
]

# temperature T (deg C) on the cooling-curve sketch: 20 at the axis, 90 near the top
def y(t):
    return r'{0.9+(%s-20)*(\AH-1.5)/70}' % t

DRAWS = [
    # Topic 4 · We do: the cooling curve of wax
    (r'Hot liquid wax cools from 90\,\textdegree C.',
     r'\draw[AnsRed, line width=0.7pt, ->] (1.3,0.9) -- ({\AW-0.3},0.9);' '\n'
     r'\draw[AnsRed, line width=0.7pt, ->] (1.3,0.9) -- (1.3,{\AH-0.2});' '\n'
     r'\node[text=AnsRed, font=\scriptsize, anchor=north east] at ({\AW-0.3},0.85) {Time (minutes)};' '\n'
     r'\node[text=AnsRed, font=\scriptsize, rotate=90] at (0.35,{0.9+(\AH-1.5)/2}) {Temperature (\textdegree C)};' '\n'
     + ''.join(r'\draw[AnsRed] (1.3,%s) -- (1.2,%s) node[left, font=\scriptsize, text=AnsRed] {%d};' % (y(t), y(t), t) + '\n'
               for t in (20, 54, 90)) +
     r'\draw[AnsRed, dashed] (1.3,' + y(54) + r') -- (3.2,' + y(54) + r');' '\n'
     r'\draw[AnsRed, line width=1.1pt] (1.4,' + y(90) + r') .. controls (2.1,' + y(68) + r') and (2.6,' + y(56) + r') .. (3.2,' + y(54) + r') -- (6.2,' + y(54) + r') .. controls (6.9,' + y(46) + r') and (7.6,' + y(24) + r') .. ({\AW-0.5},' + y(22) + r');' '\n'
     r'\draw[AnsRed, <->] (3.2,' + y(49) + r') -- node[below, font=\scriptsize, text=AnsRed] {6 minutes} (6.2,' + y(49) + r');' '\n'
     r'\node[text=AnsRed, font=\scriptsize, anchor=south] at (4.7,' + y(55) + r') {freezing point 54\,\textdegree C};' '\n'
     r'\node[anchor=north west, text=AnsRed, font=\scriptsize, text width=4.4cm, align=left] at (4.9,{\AH-0.25}) '
     r'{Flat part: the liquid wax is freezing. The particles slow down and their attractions pull them into fixed places. Energy is \textbf{given out}, so the temperature stays at 54\,\textdegree C until all the wax is solid.};'),
]

BOXES = [
    # ── Topic 4 · Part A ─────────────────────────────────────────────────────
    (r'\rcq{Describe what happens to the temperature of ice as it is heated to boiling.}',
     r'It rises to 0\,\textdegree C and stays there until all the ice has melted, then rises to 100\,\textdegree C and stays there while the water boils.'),
    (r'\rcq{During a plateau, what is the energy from the stove doing?}',
     r'Pulling the particles apart against the attractions holding them together, not making them move faster (latent heat).'),
    (r'\rcq{Why does water boil below 100\,\textdegree C on a high mountain?}',
     r'The air presses less on the water, so particles escape more easily and the water boils at a lower temperature.'),
    (r'\rcq{How does a pressure cooker cook food faster?}',
     r'It traps steam and raises the pressure, so the water reaches about 120\,\textdegree C. The hotter water cooks food faster.'),
    # ── Topic 4 · Part B ─────────────────────────────────────────────────────
    (r'An ice tray holds 200\,g of water.',
     r'Freezing: $200 \times 334 = 66\,800$\,J removed by the freezer\newline Boiling: $200 \times 2260 = 452\,000$\,J'),
    # ── Topic 4 · Part C ─────────────────────────────────────────────────────
    (r'\task Salt is spread on icy roads in cold countries.',
     r'At $-5$\,\textdegree C pure water freezes into slippery ice. Salty water stays liquid down to about $-10$\,\textdegree C, so at $-5$\,\textdegree C the water on a salted road stays liquid and no ice forms.'),
    (r'\task A pure substance has a sharp melting point.',
     r'Heat a small sample slowly with a thermometer and watch it melt. If it melts at one sharp temperature (the pure substance\textquoteright s melting point), it is pure; if it melts gradually over a range of temperatures, it is a mixture.'),
    (r'\task A drink is cooled with 100\,g of ice instead of 100\,g of cold water',
     r'The ice. Before it can warm up, it must melt, and melting takes 334\,J from the drink for every gram ($100 \times 334 = 33\,400$\,J) while the ice stays at 0\,\textdegree C. Cold water at 0\,\textdegree C can only take energy by warming up.'),
    (r'\task Gallium is a metal that melts at about 30\,\textdegree C.',
     r'The spoon melts. The tea at 70\,\textdegree C is above gallium\textquoteright s melting point, so it gives the spoon\textquoteright s particles energy. They vibrate faster, break free of their fixed places and slide past each other: the spoon becomes liquid metal.'),
    (r'\task Sweating cools you down.',
     r'Only the fastest-moving water particles have enough energy to escape from the surface. The slower ones are left behind, so the average kinetic energy of the sweat drops: it is cooler, and it takes energy from your skin.'),
    (r'\pt{a}How many degrees lower is this than at sea level?', r'$100 - 70 = 30$ degrees lower'),
    (r'\pt{b}Climbers say it is very hard to cook pasta there. Explain why.',
     r'Boiling water there can never get hotter than about 70\,\textdegree C, so the pasta is cooked in much cooler water and takes far longer to cook.'),
    (r'\task Ethanol boils at 78\,\textdegree C and water at 100\,\textdegree C.',
     r'The attractions between ethanol particles are weaker than between water particles, so less energy is needed to pull them apart. Ethanol boils at a lower temperature, and more of its particles escape from the surface each second, so it evaporates faster.'),
    (r'\task Mothballs slowly get smaller in a wardrobe',
     r'Sublimation. Particles at the surface of the solid gain enough energy to escape straight into the air as a gas, without becoming a liquid, so the mothball slowly shrinks.'),
    (r'\task A burn from steam at 100\,\textdegree C is much worse',
     r'Steam holds the latent heat of boiling. When it touches your skin it condenses back into water and gives out all of that energy, 2260\,J for every gram, before it is even boiling water at 100\,\textdegree C. A splash of boiling water does not have this extra energy to give.\newline '
     r'Extra energy from 1\,g of steam: $1 \times 2260 = 2260$\,J more than 1\,g of boiling water.'),

    # ── Topic 5 · Part A ─────────────────────────────────────────────────────
    (r'\rcq{What keeps a blown-up balloon round?}',
     r'The air particles inside crash into the rubber; billions of tiny pushes make a steady force outwards on every part.'),
    (r'\rcq{What is a collision, and how does it make pressure?}',
     r'A particle crashing into something. Each collision is a tiny push; together they make the pressure.'),
    (r'\rcq{What unit is gas pressure measured in?}', r'Kilopascals (kPa).'),
    (r'\rcq{Give two ways to make more collisions with the walls of a sealed container.}',
     r'Squash the gas into a smaller space, or heat it.'),
    (r'\rcq{Why does heating a gas make its particles hit the walls harder?}',
     r'The particles move faster, so each one hits with more force.'),
    (r'\rcq{What causes air pressure?}', r'The weight of all the air above us.'),
    (r"\rcq{Why don't you feel the air pressure pushing on you?}", r'The air inside your body pushes out just as hard.'),
    (r'\rcq{Why is there no pressure in a vacuum?}', r'There are no particles to hit anything.'),
    # ── Topic 5 · Part B ─────────────────────────────────────────────────────
    (r'A diver breathes out a bubble of air deep underwater.',
     r'Deep down the water pushes harder on the bubble and squashes it until the air inside pushes back just as hard. The same number of air particles in a smaller space hit the bubble\textquoteright s surface more often, so their pressure matches the water\textquoteright s. As the bubble rises the water pushes less, so the bubble grows.'),
    (r"A car's tyre pressure is lower on a cold morning",
     r'On a cold morning the air particles in the tyre have less kinetic energy and move more slowly. They hit the inside of the tyre less often and less hard, so the pressure is lower. In the warm afternoon they move faster again and the pressure rises.'),
    # ── Topic 5 · Part C ─────────────────────────────────────────────────────
    (r'\taskpair{Explain what causes the pressure of the air inside a football.}',
     [r'The air particles inside move fast and hit the inside of the ball. Billions of collisions every second push outwards on the ball.',
      r'The same particles are squashed into a smaller and smaller space, so they hit the walls and plunger more and more often. The pressure keeps rising and pushes back harder.']),
    (r'\task Explain, using particles, why a balloon left in a hot car might burst.',
     r'The heat gives the air particles more kinetic energy, so they move faster and hit the rubber more often and harder. The pressure inside rises and stretches the rubber until it bursts.'),
    (r'\task A packet of chips is sealed at the beach.',
     r'The packet was sealed full of air at beach pressure. On the mountain the air outside pushes less, but the particles inside still hit the packet as often and as hard, so they push it out until it puffs up.'),
    (r"\task Tom says, ``When you heat a gas in a sealed can",
     r'Particles do not get bigger when heated. They gain kinetic energy and move faster, so they hit the walls of the can more often and harder, and the pressure rises.'),
    (r'\pt{a}What happens to the steam inside the can when it touches the cold water?',
     r'It cools and condenses into a few drops of liquid water.'),
    (r'\pt{b}Explain why the can is crushed.',
     r'The steam had pushed the air out of the can. When it condenses, very few particles are left inside to hit the walls, so the pressure inside is very low. The air pressure outside (about 101\,kPa) is no longer balanced and crushes the can.'),
    (r'\task Oxygen moves from the air in your lungs into your blood by diffusion.',
     r'Diffusion goes from high to low concentration. Breathing in keeps the concentration of oxygen in the lungs high, and the blood carries oxygen away so its concentration stays low. The difference never disappears, so oxygen keeps diffusing into the blood.'),
    (r'\task Design a fair test to find out whether diffusion is faster in water or in cooking oil.',
     r'Change: the liquid (water or cooking oil).\newline Measure: the time for a drop of a dye that mixes with both to spread evenly through the liquid.\newline Keep the same (any two): the volume of liquid, its temperature, the size of the drop, the same type of container, no stirring.'),
    (r'\task Perfume particles are much heavier than the particles',
     r'Ammonia. At the same temperature heavier particles move more slowly, so the light ammonia particles move faster and spread across the room sooner.'),
    (r'\task A gold block and a lead block were clamped tightly together',
     r'Diffusion does happen in solids, but extremely slowly, because the particles are held in place and only very rarely move.'),
    (r'\task A steel rail gets 0.012\,mm longer for every metre',
     r'Temperature rise: $40 - 10 = 30$\,\textdegree C\newline Longer by: $0.012 \times 20 \times 30 = 7.2$\,mm'),
    (r'\task A bimetallic strip is made of brass and steel joined together.',
     r'It bends towards the steel side, with the steel on the inside of the curve. The brass expands more and gets longer than the steel, and the only way the joined strip can fit a longer brass side is to curve.'),
    (r'\task Thick glass cups sometimes crack when boiling water is poured into them',
     r'Thick glass passes heat through slowly, so the inside heats and expands while the outside is still cool. The expanding inside pushes on the outside and the glass cracks. Thin glass heats through almost at once, so it expands evenly.'),
    (r'\task Water is unusual. Between 0\,\textdegree C and 4\,\textdegree C',
     r'Water at 4\,\textdegree C is the densest, so it sinks to the bottom; colder water and ice float above it. The ice on top keeps the water below from freezing, so the bottom stays liquid at 4\,\textdegree C and fish can live there.'),
    (r'\task At a fixed temperature, halving the volume of a gas doubles its pressure.',
     r'60\,mL: 100\,kPa\newline 30\,mL (volume halved): $100 \times 2 = 200$\,kPa\newline 15\,mL (halved again): $200 \times 2 = 400$\,kPa'),
    (r'\task You drink through a straw by sucking some air out of the straw.',
     r'Sucking lowers the air pressure inside the straw. The air pressure on the surface of the drink outside the straw is now greater, so it pushes the drink up the straw.'),
    (r'\task Your ears sometimes ``pop',
     r'As the plane climbs, the air pressure in the cabin falls, but the air behind your eardrum is still at the higher ground pressure. It pushes the eardrum outwards, which feels uncomfortable. The pop is air escaping from behind the eardrum until the pressure is equal on both sides.'),
    (r'\task Space is almost a vacuum.',
     r'In a vacuum nothing pushes on the body from outside, but the gases and liquids inside the body still push out. With nothing to balance them the body would swell and gases in the blood would form bubbles. A pressurised suit pushes back on the body the way air pressure does on Earth.'),

    # ── Topic 6 · Part A ─────────────────────────────────────────────────────
    (r'\rcq{Why does a steel ship float when a steel bolt sinks?}',
     r'The ship\textquoteright s steel is a thin hull around a huge space of air, so its average density is less than water\textquoteright s. The bolt is solid steel, denser than water.'),
    (r"\rcq{State Archimedes' principle in your own words.}",
     r'The upward push of the water on an object equals the weight of the water the object pushes out of the way.'),
    (r'\rcq{Why does a ship float higher in sea water than in fresh water?}',
     r'Sea water is denser, so the ship displaces its own weight of water with less volume and does not sink in as far.'),
    (r'\rcq{How does a submarine change its average density to dive and rise?}',
     r'It lets sea water into its ballast tanks to raise its average density and dive, and blows the water out with compressed air to lower it and rise.'),
    # ── Topic 6 · Part B ─────────────────────────────────────────────────────
    (r'A piece of cork has a mass of 12\,g. Cork has a density of 0.24',
     r'$V = \dfrac{m}{D} = \dfrac{12}{0.24} = 50$\,cm\textsuperscript{3}'),
    (r'A canoe has a mass of 30\,kg',
     r'It swamps when its average density reaches 1\,g/cm\textsuperscript{3}: total mass $1 \times 300\,000 = 300\,000$\,g $= 300$\,kg.\newline '
     r'Paddlers and gear: $300 - 30 = 270$\,kg\newline '
     r'Sea water: $1.03 \times 300\,000 = 309\,000$\,g $= 309$\,kg\newline So $309 - 30 = 279$\,kg: 9\,kg more.'),
    # ── Topic 6 · Part C ─────────────────────────────────────────────────────
    (r'\task Steel has a density of 7.9\,g/cm\textsuperscript{3}, yet huge steel ships float.',
     r'The ship\textquoteright s mass is mostly steel, but its volume includes all the air inside. Its average density (total mass $\div$ total volume) is less than 1\,g/cm\textsuperscript{3}, the density of water, so the whole ship floats.'),
    (r'\task A hot-air balloon rises when the air inside it is heated.',
     r'Heating makes the air particles move faster and spread further apart, so there are fewer particles, and less mass, in each cm\textsuperscript{3}. The hot air is less dense than the cold air around it, so it floats up through it, carrying the balloon.'),
    (r'\task An egg sinks in tap water but floats in very salty water.',
     r'The egg is denser than tap water, so it sinks, but less dense than very salty water, so it floats. Its density is between the two.'),
    (r'\task Most substances are denser as solids than as liquids, but ice is less dense than water.',
     r'The ice would sink to the bottom, and more would form on top and sink, so the lake would freeze from the bottom up, perhaps solid. Fish and other living things would have no liquid water to live in.'),
    (r'\task A 50\,cm\textsuperscript{3} block of aluminium', r'$m = D \times V = 2.7 \times 50 = 135$\,g'),
    (r'\task A gold bar has a mass of 1000\,g.', r'$V = \dfrac{m}{D} = \dfrac{1000}{19.3} = 51.8$\,cm\textsuperscript{3}'),
    (r"\pt{a}Calculate the crown's density.", r'$D = \dfrac{m}{V} = \dfrac{1000}{60} = 16.7$\,g/cm\textsuperscript{3}'),
    (r'\pt{b}What does this tell you about the crown?',
     r'It is less dense than gold (19.3), so it is not pure gold: it has been mixed with a less dense metal such as silver (10.5).'),
    (r'\task Water has a density of 1\,g/mL.', r'$1.5$\,L $= 1500$\,mL\newline $m = D \times V = 1 \times 1500 = 1500$\,g (1.5\,kg)'),
    (r'\task An egg sinks in a glass of tap water. As salt is stirred in',
     r'At first the egg is denser than the water, so it sinks. Dissolving salt makes the water denser. Once the salty water is denser than the egg, the egg rises and floats.'),
    (r'\task You need the density of a cork, which floats',
     r'1. Find the mass of the cork, $m$, on the balance.\newline '
     r'2. Half fill a measuring cylinder with water. Lower the sinker in on the string until it is under water and read the volume, $V_1$.\newline '
     r'3. Tie the cork to the sinker and lower both until the cork is completely under water. Read the volume again, $V_2$.\newline '
     r'4. Volume of the cork $= V_2 - V_1$, so density $= m \div (V_2 - V_1)$.\newline '
     r'e.g.\ $m = 6$\,g, $V_1 = 60$\,mL, $V_2 = 85$\,mL: volume $= 25$\,cm\textsuperscript{3}, density $= 6 \div 25 = 0.24$\,g/cm\textsuperscript{3}.'),
]
