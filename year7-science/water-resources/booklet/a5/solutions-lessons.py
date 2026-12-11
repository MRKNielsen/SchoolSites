# Answers for Water Cycle and Resources, Lesson Booklet (A5): Lessons 1, 3, 4, 5.
# Build: python3 tools/make_solutions.py year7-science/water-resources/booklet/a5/solutions-lessons.py
# Model answers follow the slide decks (deck1, deck3, deck4, deck5) wherever they
# give one; vocabulary is the decks' vocabulary slides.

STUDENT = 'Water_Resources_Lesson_Booklet_Yr7_A5'

LABELS = [
    (r'pdftitle={Water Cycle and Resources — Lesson Booklet}',
     r'pdftitle={Water Cycle and Resources — Lesson Booklet (Solutions)}'),
    (r'{Lesson Booklet\\[-1pt]{\normalfont\headingfont\scriptsize Lessons 1, 3, 4 and 5}};',
     r'{Lesson Booklet\\[-1pt]{\normalfont\headingfont\scriptsize Lessons 1, 3, 4 and 5}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\large Lesson Booklet \textbullet\ Year 7}',
     r'{\headingfont\large Lesson Booklet \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'evaporation': r'Liquid water turning into water vapour, a gas, using energy from the Sun.',
    'condensation': r'Water vapour cooling and turning back into tiny drops of liquid water.',
    'precipitation': r'Water falling from clouds as rain, hail or snow.',
    'transpiration': r'Plants releasing water vapour through tiny holes in their leaves.',
    'renewable-resource': r'A resource that nature replaces within a human lifetime.',
    'renewable': r'Replaced by nature within a human lifetime, such as timber, sunlight and wind.',
    'non-renewable': r'Takes thousands or millions of years to form, so once it is used it is gone, such as coal and metals.',
    'ore': r'A rock with enough metal in it to be worth mining.',
    'fossil-fuel': r'A fuel formed over millions of years from the remains of ancient plants and animals: coal, oil and natural gas.',
    'extraction': r'Getting a resource out of the ground or the natural world.',
    'conserve': r'To protect a resource by using less of it and not wasting it.',
    'reduce': r'To use less of a resource in the first place.',
    'reuse': r'To use something again, for the same job or a new one.',
    'recycle': r'To break a material down and make it into something new.',
    'substitute': r'To use a different, more sustainable resource instead.',
    'turbine': r'A wheel of blades that is spun by steam, wind or moving water.',
    'renewable-energy': r'Energy from a source that nature keeps replacing, such as the Sun, wind and moving water.',
    'greenhouse-gas': r'A gas, such as carbon dioxide, that traps heat in the atmosphere and adds to climate change.',
    'reliability': r'How dependably an energy source can make electricity whenever it is needed.',
}

GLOSS = {
    'Condensation': 'water vapour cooling back into drops of liquid water',
    'Conserve': 'protect a resource by using less and not wasting it',
    'Evaporation': 'liquid water turning into water vapour, using the Sun\'s energy',
    'Extraction': 'getting a resource out of the ground',
    'Fossil fuel': 'coal, oil or gas, formed over millions of years from ancient life',
    'Generator': 'turns the spinning of a turbine into electricity',
    'Greenhouse gas': 'a gas, e.g.\\ carbon dioxide, that traps heat in the atmosphere',
    'Non-renewable': 'takes thousands or millions of years to form; once used, it is gone',
    'Ore': 'a rock with enough metal in it to be worth mining',
    'Precipitation': 'water falling from clouds as rain, hail or snow',
    'Recycle': 'break a material down and make something new',
    'Reduce': 'use less in the first place',
    'Reliability': 'how dependably a source makes electricity when needed',
    'Renewable': 'replaced by nature within a human lifetime',
    'Renewable energy': 'energy from a source nature keeps replacing: Sun, wind, water',
    'Renewable resource': 'a resource nature replaces within a human lifetime',
    'Resource': 'something from the natural world that people use',
    'Reuse': 'use something again, for the same or a new job',
    'Substitute': 'use a different, more sustainable resource instead',
    'Sustainable': 'used in a way that leaves enough for the future',
    'Transpiration': 'plants releasing water vapour from their leaves',
    'Turbine': 'a wheel of blades spun by steam, wind or moving water',
    'Water cycle': 'the continuous movement of water between land, oceans and air',
}

ROWS = [(r'\label{voc:%s}' % k, [v]) for k, v in VOCAB.items()]
ROWS += [(r'  & %s & \pageref' % k, [r'\ansmid{%s}' % v]) for k, v in GLOSS.items()]
ROWS += [
    # Lesson 1 · Task 1.1
    (r'  & 2 & & \\', [r'Transpiration', r'Liquid to gas']),
    (r'  & 3 & & \\', [r'Condensation', r'Gas to liquid']),
    (r'  & 4 & & \\', [r'Precipitation', r'None (unless it freezes into hail or snow)']),
    (r'  & 5 & & \\', [r'Collection', r'None']),
    (r'  & 6 & & \\', [r'Infiltration', r'None']),
    # Lesson 3 · Task 3.1
    (r'& Wind & & \\', [r'R', r'It keeps blowing; nature keeps replacing it.']),
    (r'& Iron ore & & \\', [r'N', r'Ore takes millions of years to form.']),
    (r'& Cotton & & \\', [r'R', r'New cotton grows every year.']),
    (r'& Oil & & \\', [r'N', r'A fossil fuel: it took millions of years to form.']),
    (r'& Fresh water & & \\', [r'R', r'Renewed by the water cycle, but it can run low if used faster than rain replaces it.']),
    # Lesson 4 · Task 4.1
    (r'& Using a glass jar to store pencils & \\', [r'Reuse']),
    (r'& Putting old newspaper in the recycling bin & \\', [r'Recycle']),
    (r'& Using rainwater to flush the toilet & \\', [r'Substitute']),
    (r'& Taking shorter showers & \\', [r'Reduce']),
    # Lesson 5 · Task 5.1
    (r'& Solar & & & \\', [r'Yes', r'No greenhouse gas', r'No power at night']),
    (r'& Wind & & & \\', [r'Yes', r'No greenhouse gas', r'No power when calm']),
    (r'& Hydro & & & \\', [r'Yes', r'Switched on when needed', r'Dams flood land']),
    (r'& Gas & & & \\', [r'No', r'Reliable; quick start', r'Releases greenhouse gases']),
]

BOXES = [
    # ── Lesson 1 · Part A ────────────────────────────────────────────────────
    (r'\rcq{What drives the water cycle?}', r'The Sun: its energy warms the water so it evaporates.'),
    (r'\rcq{What is the difference between evaporation and transpiration?}',
     r'Evaporation is surface water from oceans, lakes and rivers turning into water vapour. Transpiration is plants releasing water vapour through tiny holes in their leaves.'),
    (r'\rcq{Explain how clouds form.}',
     r'Warm, moist air rises and cools high in the sky. The water vapour condenses into tiny liquid droplets, which gather into clouds.'),
    (r'\rcq{Name three forms of precipitation.}', r'Rain, hail and snow.'),
    (r'\rcq{Give three places rain goes after it reaches the ground.}',
     r'It runs into creeks and rivers, soaks into the soil as groundwater, or collects in lakes, dams and the sea.'),
    (r'\rcq{If water is a renewable resource, why is fresh water still limited?}',
     r'About 97\% of Earth\textquoteright s water is salty sea water and most of the fresh water is frozen in ice sheets. Less than 1\% is fresh water we can easily reach.'),
    # ── Lesson 1 · Part B ────────────────────────────────────────────────────
    (r'Snow falls on a mountain, and in spring it melts into a creek.',
     r'Snow falls: precipitation. The snow formed when water in the cloud froze: liquid $\rightarrow$ solid.\newline '
     r'In spring the snow melts: solid $\rightarrow$ liquid (melting).\newline '
     r'The meltwater runs into the creek: collection. No change of state.'),
    (r'Use the bucket to explain to a friend why we should not waste fresh water',
     r'Of every 10 litres of water on Earth, only about 0.3 litres is fresh, and most of that is frozen, so the fresh water we can use is less than a cupful in the whole bucket. The water cycle renews it only as fast as rain falls. If we use it faster than that, our dams and rivers run low.'),
    # ── Lesson 1 · Part C ────────────────────────────────────────────────────
    (r'\task Wet washing dries faster on a hot, windy day.',
     r'On a hot day the water gets more energy, so it evaporates faster. The wind carries the water vapour away, so more water can evaporate from the clothes.'),
    (r'\task A cold can of drink gets wet on the outside on a warm day.',
     r'From the air, not from inside the can. Water vapour in the warm air touches the cold can, cools, and condenses into liquid drops on the outside.'),
    (r'\task Explain why water is called a renewable resource, but fresh water is still limited.',
     r'The water cycle keeps renewing water by evaporation and precipitation. But about 97\% is salty and most fresh water is frozen, so less than 1\% is fresh water we can reach, and it runs low if we use it faster than rain replaces it.'),

    # ── Lesson 3 · Part A ────────────────────────────────────────────────────
    (r'\rcq{Name three resources mined in Australia, and where each is found.}',
     r'Iron ore: the Pilbara (WA). Coal: Queensland, NSW and Victoria\textquoteright s Latrobe Valley. Natural gas: from under the sea.'),
    (r'\rcq{What makes a resource renewable?}', r'Nature replaces it within a human lifetime, like timber, sunlight and wind.'),
    (r'\rcq{Why are fossil fuels non-renewable?}',
     r'They formed over millions of years from the remains of ancient plants and animals. Once they are used, they are gone.'),
    (r'\rcq{What is an ore?}', r'A rock with enough metal in it to be worth mining.'),
    (r'\rcq{Give two benefits of extraction.}',
     r'Any two: jobs, money for the country, materials for everything from phones to bridges.'),
    (r'\rcq{Give two risks of extraction.}',
     r'Any two: cleared land, lost habitat, polluted water and dust, greenhouse gases.'),
    # ── Lesson 3 · Part B ────────────────────────────────────────────────────
    (r'Classify sunlight and natural gas as renewable or non-renewable',
     r'Sunlight: renewable. The Sun shines again every day, and will for billions of years.\newline '
     r'Natural gas: non-renewable. It is a fossil fuel that took millions of years to form, and once it is burned it is gone.'),
    (r'Lithium is used in the batteries of phones and electric cars.',
     r'Benefit: lithium for batteries, including the batteries that store renewable electricity, plus jobs and money.\newline '
     r'Risk: cleared land and lost habitat, or polluted water near the mine.'),
    # ── Lesson 3 · Part C ────────────────────────────────────────────────────
    (r'\task Describe the steps to get a metal from its ore',
     r'The ore is blasted and dug from the mine, crushed, then processed (for example, heated in a furnace) to separate the metal from the rest of the rock.'),
    (r'\pt{a}Give two benefits for the town.',
     r'Any two: jobs; more business for local shops; money for roads and services.'),
    (r'\pt{b}Give two risks for the environment.',
     r'Any two: cleared land and lost habitat; dust and noise; polluted water; waste rock and a large hole left behind.'),
    (r'\task Fish are a renewable resource, yet some fish populations have collapsed.',
     r'Fish replace themselves by breeding. If people catch them faster than they breed, there are fewer and fewer to breed each year, until the population collapses.'),

    # ── Lesson 4 · Part A ────────────────────────────────────────────────────
    (r'\rcq{What was the Millennium Drought?}',
     r'One of the longest dry spells on record in south-eastern Australia, from about 1997 to 2009.'),
    (r"\rcq{How full were Melbourne's dams by 2009?}", r'About a quarter full.'),
    (r'\rcq{What daily target were households given?}', r'155 litres per person each day.'),
    (r'\rcq{Give one example each of reducing, reusing and substituting water.}',
     r'Reduce: shorter showers or water-saving taps. Reuse: laundry water on gardens. Substitute: rainwater tanks for toilets and gardens.'),
    (r'\rcq{What does a desalination plant do?}', r'It takes the salt out of sea water to make fresh water.'),
    (r'\rcq{Give one benefit and one drawback of the desalination plant.}',
     r'Benefit: a source of water that does not depend on rain. Drawback: it uses a great deal of energy to run.'),
    # ── Lesson 4 · Part B ────────────────────────────────────────────────────
    (r'A school prints every worksheet single-sided',
     r'Not sustainable. Single-sided printing uses about twice the paper it needs: more trees, water and energy. Paper in the general rubbish goes to landfill, so none of it is recovered. Printing double-sided (reduce) and recycling used paper would make it more sustainable.'),
    (r'Give one way to reduce, reuse, recycle and substitute the packaging in a school lunch.',
     r'Reduce: buy food in bulk instead of in single-serve packets.\newline '
     r'Reuse: pack lunch in a lunchbox and containers used every day.\newline '
     r'Recycle: put cans, bottles and clean paper in the recycling bin.\newline '
     r'Substitute: wrap sandwiches in a beeswax wrap instead of plastic wrap.'),
    # ── Lesson 4 · Part C ────────────────────────────────────────────────────
    (r'\task Suggest three ways our school could use water more sustainably.',
     r'e.g.\ Fix dripping taps and leaking toilets: stops water being wasted.\newline '
     r'Collect rainwater in tanks for gardens and toilets: substitutes for drinking water.\newline '
     r'Water gardens in the evening, or plant native plants: less water evaporates or is needed.'),
    (r'\task Is it sustainable to burn coal for electricity?',
     r'No. Coal is non-renewable, so it will run out, and burning it releases carbon dioxide, a greenhouse gas that damages the environment. It cannot go on for a very long time.'),
    (r'\task Explain why recycling is better than throwing things away',
     r'Recycling recovers the material, so less new resource has to be extracted. But recycling still uses energy and water, and some material is lost. Reducing avoids using the resource, and the energy, in the first place.'),

    # ── Lesson 5 · Part A ────────────────────────────────────────────────────
    (r"\rcq{Where has most of Victoria's electricity come from in the past?}",
     r'Brown coal from the open-cut mines in the Latrobe Valley.'),
    (r'\rcq{Describe how a coal power station makes electricity.}',
     r'The coal is burned to boil water. The steam spins a turbine, and the turbine turns a generator, which makes electricity.'),
    (r'\rcq{Why is burning coal a problem for the climate?}',
     r'It releases carbon dioxide, a greenhouse gas that traps heat in the atmosphere and adds to climate change.'),
    (r'\rcq{Name three renewable sources of electricity.}', r'Wind, solar and hydroelectric power.'),
    (r'\rcq{What does reliability mean for an energy source?}',
     r'How dependably it can make electricity whenever it is needed, day and night.'),
    (r'\rcq{Why does renewable electricity sometimes need to be stored?}',
     r'The Sun does not shine at night and the wind does not always blow, so electricity is stored in batteries for those times.'),
    # ── Lesson 5 · Part B ────────────────────────────────────────────────────
    (r'Water stored behind a dam falls through pipes to the power station.',
     r'As the water falls through the pipes, it speeds up: it gains moving energy. The fast-moving water spins the turbine. The turbine turns the generator, which makes electricity. No fuel is burned.'),
    (r'Give one benefit and one drawback of wind power.',
     r'Benefit: it is renewable, and releases no greenhouse gases while it runs.\newline '
     r'Drawback: it makes no electricity when the wind is not blowing, so it needs storage or another source.'),
    # ── Lesson 5 · Part C ────────────────────────────────────────────────────
    (r'\task Explain why a solar power system often has a battery.',
     r'Solar panels only make electricity while the Sun shines. A battery stores the extra electricity made during the day so it can be used at night.'),
    (r'\task A town must choose between a new gas power station and a wind farm with batteries.',
     r'e.g.\ The wind farm: it is renewable and releases no greenhouse gases while running, and the batteries cover calm times. (Choosing gas also needs two reasons: reliable day and night, quick to switch on.)'),
    (r'\task Explain why electricity from a coal power station is not sustainable in the long term.',
     r'Coal is non-renewable, so it will run out. Burning it releases greenhouse gases that add to climate change.'),
]
