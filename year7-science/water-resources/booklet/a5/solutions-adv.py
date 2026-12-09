"""Answers for Advanced Water and Resources: the red Solutions copy of Advanced_Water_Resources_Yr7_A5.

    python3 tools/make_solutions.py year7-science/water-resources/booklet/a5/solutions-adv.py

writes Advanced_Water_Resources_Yr7_A5_Solutions.tex/.pdf beside the student copy. Vocabulary
definitions are copied from the unit's slide decks (Key vocabulary) where the
deck has the word; answers are written from the booklet's own readings and
notes.
"""
STUDENT = 'Advanced_Water_Resources_Yr7_A5'

# \anscell: a table answer in \small, centred on its row and adding no
# height, so every row keeps the student copy's height
SUBS = [(r'\begin{document}', r'\begin{document}\newcommand{\anscell}[1]{\leavevmode\smash{\raisebox{-1.6pt}{\parbox{\linewidth}{\RaggedRight\hyphenpenalty10000 \exhyphenpenalty10000 \small\baselineskip11pt\color{AnsRed}\upshape #1}}}}')]

LABELS = [
    (r'pdftitle={Advanced Water and Resources}',
     r'pdftitle={Advanced Water and Resources (Solutions)}'),
    (r'{Advanced Water and Resources\\[-1pt]{\normalfont\headingfont\scriptsize Topics 1--4}};',
     r'{Advanced Water and Resources\\[-1pt]{\normalfont\headingfont\scriptsize Topics 1--4}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\large Topics 1--4 \textbullet\ Above the Year 7 level}',
     r'{\headingfont\large Topics 1--4 \textbullet\ Above the Year 7 level \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'flux': r'A flow of water from one store to another, such as evaporation, rain or runoff.',
    'residence-time': r'How long water stays in a store on average: the amount in the store divided by the rate it flows out.',
    'transpiration': r'Plants releasing water vapour through tiny holes in their leaves.',
    'groundwater': r'Water held underground in the soil and in cracks and spaces in rock.',
    'life-cycle-assessment': r"Adding up the energy, water, materials and pollution of every stage of a product's life cycle.",
    'embodied-energy': r'The total energy used across every stage of making, transporting and getting rid of a product.',
    'circular-economy': r'A system where products are designed to be repaired, reused and recycled, so materials go round instead of to landfill.',
    'e-waste': r'Old or broken electronic items, such as phones, computers and batteries.',
    'virtual-water': r'The water used to grow, process and transport a product.',
    'flow-rate': r'How much water flows each minute, in litres per minute (L/min).',
    'per-capita': r'For each person.',
    'target': r'A goal to aim for, such as using no more than 155 L per person per day.',
    'power': r'How fast an appliance uses energy, measured in watts (W) or kilowatts (kW).',
    'kilowatt-hour-kwh': r'The energy used by a 1 kW appliance in 1 hour; electricity is charged per kWh.',
    'demand': r'The amount of electricity that people are using at a given time.',
    'energy-storage': r'Storing spare energy, in batteries or pumped hydro, to release when it is needed.',
}

GLOSS = {
    r'Circular economy': r'Materials are repaired, reused and recycled, not thrown out.',
    r'Demand': r'How much electricity people are using.',
    r'E-waste': r'Old phones, computers, batteries and other electronics.',
    r'Efficiency': r'The share of energy in that comes out useful.',
    r'Embodied energy': r'All the energy used to make and deliver a product.',
    r'Energy storage': r'Saving spare energy to use later.',
    r'Flow rate': r'Litres of water flowing each minute.',
    r'Flux': r'A flow of water between stores.',
    r'Groundwater': r'Water stored underground in soil and rock.',
    r'Kilowatt-hour (kWh)': r'Energy of 1 kW used for 1 hour.',
    r'Life cycle': r'Every stage of a product, from raw materials to disposal.',
    r'Life cycle assessment': r'Adding up the impacts of every stage.',
    r'Per capita': r'For each person.',
    r'Power': r'How fast energy is used, in watts.',
    r'Residence time': r'How long water stays in a store.',
    r'Store': r'A place where water is held.',
    r'Target': r'A goal to aim for.',
    r'Transpiration': r"Water evaporating from plants' leaves.",
    r'Virtual water': r'Water used to make a product.',
    r'Water footprint': r'All the fresh water used to make what we use.',
}

# (a definition longer than three lines of \small is set in \footnotesize)
ROWS = [(r'\label{voc:%s}' % k, [r'\anscell{%s%s}' % (r'\footnotesize ' if len(v) > 115 else '', v)])
         for k, v in VOCAB.items()]
ROWS += [(r'  & %s & \pageref' % k, [r'\anscell{%s}' % v]) for k, v in GLOSS.items()]
ROWS += [
]

BOXES = [
    ('places.\n\\end{readingbox}\n\n\\rcreset',
     r'From the Sun: each gram of water needs about 2400 J to evaporate. When the vapour condenses into cloud droplets, the energy is released and warms the surrounding air.'),
    (r'vapour condenses?}{3cm}',
     r'A store is where water is held (e.g. the ocean, groundwater, the air); a flux is a flow between stores (e.g. evaporation, rain, transpiration).'),
    (r'an example of each.}{2.5cm}',
     r'It fell as rain hundreds of thousands of years ago and is not being replaced, so, like a fossil fuel, once it is used it is gone.'),
    (r"``fossil water''?}{2.5cm}",
     r'Warmer air holds about 7\% more water vapour per $^\circ$C, so more water evaporates (drier soils, longer droughts) and more can fall at once when it rains.'),
    (r'a violent thunderstorm.',
     r'On a hot afternoon the Sun evaporates a lot of water, and warm moist air rises. As the vapour condenses into cloud, it releases the energy it took to evaporate (about 2400 J per gram). This heats the air, so it rises faster, drawing up more moist air, and more condenses. The released energy drives strong winds, heavy rain and lightning.'),
    (r'from using river water.',
     r'Residence time $= 13\,000 \div 1400 \approx 9.3$ days.\\ Water in the air (and in rivers) is replaced within days to weeks by the water cycle. Groundwater that took 100\,000 years to collect is replaced far more slowly than we pump it, so it is like a non-renewable resource: once it is used, it is gone for a human lifetime.'),
    (r'cycle to suggest why.',
     r'Trees draw water from the soil and transpire it into the air, and much of that water vapour condenses and falls nearby as rain. With the forest cleared, there is much less transpiration, so less water vapour enters the air above the area, fewer clouds form and less rain falls. More rain also runs off instead of soaking in.'),
    (r'technique that copies it.',
     r'When sea water evaporates, only the water turns into vapour; the salt particles stay behind in the sea. The vapour then cools and condenses into clouds, and falls as fresh rain. The technique that copies this is distillation (evaporating then condensing water; also used in desalination).'),
    (r'soil} and \emph{runoff}.',
     r'Warmer temperatures make more water evaporate from the soil and from open water, and make trees transpire more water. So, of the rain that falls, more goes back into the air instead of reaching the streams. A little less rain plus more evaporation and transpiration means the soil is drier, so more of each rainfall soaks into the dry soil to refill it. Less water is left over to run off into the streams that feed the reservoirs. So the runoff drops by much more than the rainfall: each small cut in rain and each rise in temperature both take water away before it reaches the reservoir.'),
    ('apart.\n\\end{readingbox}\n\n\\rcreset',
     r'Bauxite is mined, refined into alumina, smelted into aluminium, rolled, shaped, printed, filled, transported, used, then buried, burnt or recycled.'),
    (r'aluminium can.}{2.5cm}',
     r'Recycling skips mining, refining and smelting, the stages that use the most energy (smelting needs huge amounts of electricity). It saves about 95\% of the energy.'),
    (r'so much energy?}{2.5cm}',
     r"The impacts of every stage of a product's life (energy, water, materials, waste), so products can be fairly compared."),
    (r'up, and why?}{2.5cm}',
     r'Products are designed from the start to be repaired, reused and recycled, so materials go round and round instead of ending in landfill.'),
    (r'$14 + 0.1n = 0.5n$.)',
     r'$14 + 0.1n = 0.5n$\\ $14 = 0.4n$\\ $n = 14 \div 0.4 = 35$ uses.\\ After 35 uses the two are equal, so from the 36th use the ceramic cup is the better choice.'),
    (r'reduce its total impact.',
     r"Making: spinning, weaving and dyeing the cloth uses energy and water, and dyes can pollute rivers. Using: washing in hot water and tumble drying uses energy over the shirt's whole life. Disposal: thrown-out shirts fill landfill. Biggest change: wear it for longer (buy fewer shirts), so the 2700 L for the cotton is spread over many more wears; wash in cold water and line dry."),
    (r'risks of extraction.',
     r'Recycled metal is already pure metal, so it only needs to be melted and reshaped. This skips mining, crushing, refining and smelting the ore, which use most of the energy (for aluminium, recycling saves about 95\%). Less ore has to be dug up, so there is less land cleared, habitat lost, water polluted and dust and greenhouse gases released.'),
    (r'extracting resources.',
     r'Electric cars remove the risks of extracting oil (drilling, spills, greenhouse gases from burning petrol). But mining lithium (and other metals for batteries) clears land and can pollute water. A battery lasts many years and can be recycled, while petrol is burned once, so overall they reduce extraction risks, especially if batteries are recycled.'),
    (r'cost, and who should pay.',
     r"Yes, the law should require it. A phone holds valuable gold, copper, aluminium and rare metals. Mining these takes huge amounts of energy, clears land and pollutes water, and the ore is non-renewable. Old phones in drawers or landfill waste these materials, and e-waste in landfill can leak toxic substances. Recovering the metals saves energy (recycling aluminium saves about 95\%) and means less mining. It costs money to collect and take apart phones, so the makers should pay, building it into the phone's price: then they have a reason to design phones that are easy to repair and recycle (a circular economy). Against: phones may cost more, and recycling must be done safely; but these costs are smaller than the harm of mining new metals."),
    ('footprint.\n\\end{readingbox}\n\n\\rcreset',
     r'The tap water used at home each day (showers, toilets, washing, gardens). It left out the virtual water in the food and things we buy.'),
    (r'it leave out?}{2.5cm}',
     r'The water used to grow, process and transport a product, e.g. about 1800 L for 1 kg of wheat.'),
    (r'Give an example.}{2.5cm}',
     r'Cattle eat a lot of grass and grain, which need rain and irrigation water: about 15\,000 L per kg of beef.'),
    (r'water footprint?}{2.5cm}',
     r'All the virtual water used to grow, process and transport the food is wasted with it.'),
    (r'Is it under Target 155?',
     r'Shower: $6 \times 9 = 54$ L\\ Toilet: $4 \times 4.5 = 18$ L\\ Teeth: $2 \times 2 \times 6 = 24$ L\\ Washing machine: 30 L\\ Total $= 54 + 18 + 24 + 30 = 126$ L. Yes, under Target 155 (by 29 L).'),
    (r'with the burger patty.',
     r'Wheat: $0.08 \times 1800 = 144$ L of virtual water in the bread.\\ The 150 g patty used 2250 L, about 15 times as much as the bread.'),
    (r'or less sustainable.',
     r'More sustainable for supply: it gives water that does not depend on rain, so Melbourne will not run dry in a drought and rivers and dams are not overused. Less sustainable for energy: it uses a lot of electricity, and if that comes from coal it adds greenhouse gases. Overall it can be sustainable if it is run on renewable energy and only used when needed, while people still save water.'),
    (r'9-litre buckets is that?',
     r'Per day: $15 \times 155 = 2325$ L\\ Per year: $2325 \times 365 = 848\,625$ L\\ Buckets: $848\,625 \div 9 \approx 94\,292$ buckets'),
    (r'use each day? And each year?',
     r'Each person: $200 - 155 = 45$ L less\\ Family each day: $4 \times 45 = 180$ L less\\ Family each year: $180 \times 365 = 65\,700$ L less'),
    (r'Use numbers for each change.',
     r'1. Water-saving shower heads (6 L/min instead of 9 L/min) for 6-minute showers: each saves 18 L, so $4 \times 18 = 72$ L.\\ 2. Showers 2 minutes shorter: $4 \times 2 \times 6 = 48$ L.\\ 3. Turn the tap off while brushing teeth (2 min at 6 L/min, twice a day): $4 \times 24 = 96$ L.\\ Total saved $= 72 + 48 + 96 = 216$ L a day, more than 180 L.'),
    ('is needed.\n\\end{readingbox}\n\n\\rcreset',
     r'Most of it becomes heat: the globe gets hot, and the engine, exhaust and air are heated.'),
    (r'a car engine?}{2.5cm}',
     r'Energy is the amount (J or kWh); power is how fast it is used (W or kW).'),
    (r'power and energy?}{2.5cm}',
     r'Demand peaks in the evening (air conditioners, ovens) just as solar panels stop producing.'),
    (r'of solar power?}{2.5cm}',
     r'It stores spare energy from sunny, windy times and releases it when demand is high.'),
    (r'the rest of the energy goes.',
     r'Efficiency $= 100 \div 400 \times 100\% = 25\%$\\ The other 300 kJ heats the engine and the exhaust gases and the air around the car (some becomes sound).'),
    (r'at 30 cents per kWh.',
     r'Old globe: $0.06 \times 5 \times 365 = 109.5$ kWh\\ LED: $0.009 \times 5 \times 365 = 16.4$ kWh\\ Saving: $109.5 - 16.4 = 93.1$ kWh\\ $93.1 \times 30 = 2793$ cents, so the LED saves about \$27.93 a year.'),
    (r'solar and wind power.',
     r'Solar and wind make electricity only when the Sun shines or the wind blows, not always when people need it. When there is spare electricity, it pumps water up into a high dam, storing the energy. When demand is high (e.g. on a still evening), the water falls back through turbines to make electricity. This matches supply to demand, so the grid stays reliable.'),
    (r'its environmental cost.',
     r'Hydroelectricity: a dam floods a valley, destroying habitat and cultural sites, and changes how the river flows downstream, harming fish and wetlands. (Solar: mining materials for panels and clearing land for solar farms; wind: turbines can kill birds and bats.)'),
    (r'disadvantage of your solution.',
     r'The problem: supply and demand do not match. From 10 am to 3 pm the panels make more than the town needs, and that spare electricity is wasted; but after sunset they make nothing, just when demand is highest (6 pm to 9 pm). Solution: install a large community battery (or home batteries). It charges from the spare solar electricity in the middle of the day and discharges in the evening to meet the peak demand. Advantage: the town can use its own clean, renewable solar electricity at night, so it needs no coal or gas and saves money. Disadvantage: batteries are expensive, need mined lithium and other metals, and only store a limited amount, so a run of cloudy days could still leave the town short (it may still need a backup grid connection).'),
]

