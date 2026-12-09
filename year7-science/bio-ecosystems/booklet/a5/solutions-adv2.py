"""Answers for Advanced Ecosystems: the red Solutions copy of Advanced_Ecosystems_Yr7_A5_Book2.

    python3 tools/make_solutions.py year7-science/bio-ecosystems/booklet/a5/solutions-adv2.py

writes Advanced_Ecosystems_Yr7_A5_Book2_Solutions.tex/.pdf beside the student copy. Vocabulary
definitions are copied from the unit's slide decks (Key vocabulary) where the
deck has the word; answers are written from the booklet's own readings and
notes.
"""
STUDENT = 'Advanced_Ecosystems_Yr7_A5_Book2'

# \anscell: a table answer in \small, centred on its row and adding no
# height, so every row keeps the student copy's height
SUBS = [(r'\begin{document}', r'\begin{document}\newcommand{\anscell}[1]{\leavevmode\smash{\raisebox{-1.6pt}{\parbox{\linewidth}{\RaggedRight\hyphenpenalty10000 \exhyphenpenalty10000 \small\baselineskip11pt\color{AnsRed}\upshape #1}}}}')]

LABELS = [
    (r'pdftitle={Advanced Ecosystems}',
     r'pdftitle={Advanced Ecosystems (Solutions)}'),
    (r'{Advanced Ecosystems 2\\[-1pt]{\normalfont\headingfont\scriptsize Topics 5--7}};',
     r'{Advanced Ecosystems 2\\[-1pt]{\normalfont\headingfont\scriptsize Topics 5--7}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\large Book 2 \textbullet\ Topics 5--7 \textbullet\ Above the Year 7 level}',
     r'{\headingfont\large Book 2 \textbullet\ Topics 5--7 \textbullet\ Above the Year 7 level \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'pyramid-of-energy': r'Stacked bars showing the energy at each trophic level; each level is about one-tenth of the one below.',
    'photosynthesis': r'How plants make their own food from sunlight, water and carbon dioxide.',
    'respiration': r'The chemical reaction in every cell that releases energy from food.',
    'carbon-cycle': r'The loop in which carbon moves from the air into living things and back, by photosynthesis, feeding, respiration, decomposition and fire.',
    'tipping-point': r'The point past which an ecosystem flips into a different, poorer state and cannot easily recover.',
    'natural-selection': r'Individuals with helpful inherited features survive and breed more, so those features become common.',
    'evolution': r'Change in a species over many generations.',
    'mutation': r'A small, random change in DNA.',
    'homologous-structures': r'Body parts with the same set of bones, inherited from a shared ancestor but used for different jobs.',
    'convergent-evolution': r'Unrelated species evolving similar features because they live in similar ways.',
    'exponential-growth': r'Growth in which a population keeps doubling when nothing holds it back.',
    'carrying-capacity': r'The largest population an area can support for a long time.',
    'limiting-factor': r'Something that holds a population back, such as food, water, shelter, predators or disease.',
    'inbreeding': r'Breeding between close relatives, which reduces genetic diversity.',
    'genetic-rescue': r'Bringing in a few animals from another population to add genetic diversity to an inbred one.',
}

GLOSS = {
    r'Carbon cycle': r'Carbon moving between air, living things, soil and rock.',
    r'Carrying capacity': r'The largest population the area can support.',
    r'Convergent evolution': r'Unrelated species evolving similar features.',
    r'Evolution': r'Species changing over many generations.',
    r'Exponential growth': r'Numbers doubling again and again.',
    r'Genetic rescue': r'Adding new individuals to boost genetic diversity.',
    r'Homologous structures': r'Same bone plan, different jobs: a shared ancestor.',
    r'Inbreeding': r'Breeding between close relatives.',
    r'Limiting factor': r'Something in short supply that stops growth.',
    r'Mutation': r'A change in DNA.',
    r'Natural selection': r'Better-suited individuals survive and breed more.',
    r'Photosynthesis': r'Plants making glucose from light, CO$_2$ and water.',
    r'Population': r'All the members of one species in an area.',
    r'Pyramid of energy': r'Diagram of energy at each feeding level.',
    r'Respiration': r'Releasing energy from glucose in every cell.',
    r'Tipping point': r'A point after which change cannot easily be reversed.',
    r'Trophic level': r'A feeding level in a food chain.',
    r'Variation': r'Differences between individuals of a species.',
}

# (a definition longer than three lines of \small is set in \footnotesize)
ROWS = [(r'\label{voc:%s}' % k, [r'\anscell{%s%s}' % (r'\footnotesize ' if len(v) > 115 else '', v)])
         for k, v in VOCAB.items()]
ROWS += [(r'  & %s & \pageref' % k, [r'\anscell{%s}' % v]) for k, v in GLOSS.items()]
ROWS += [
]

BOXES = [
    ('scrub.\n\\end{readingbox}\n\n\\rcreset',
     r'Most is used to stay alive and released as heat in respiration; some is in parts never eaten (roots, bones); some passes out as waste.'),
    (r'reach the next.}{3cm}',
     r'Only about one-tenth of the energy passes up each level, so there is far less energy to support eagles.'),
    (r'in a grassland?}{2.5cm}',
     r'Energy flows one way and is lost as heat; carbon is recycled round and round between the air and living things.'),
    (r'way energy moves?}{3cm}',
     r'Mountain ash take about twenty years to make seed; a second fire kills the young trees before they seed, so the forest cannot regrow.'),
    (r'reaches the third consumer.',
     r'Primary: $50\,000 \times 0.1 = 5000$ kJ\\ Secondary: $5000 \times 0.1 = 500$ kJ\\ Tertiary: $500 \times 0.1 = 50$ kJ\\ $50 \div 50\,000 \times 100\% = 0.1\%$ reaches the third consumer.'),
    (r'a bushfire. Name the processes.',
     r'The eucalyptus leaf takes in carbon dioxide from the air and, by photosynthesis, builds the carbon atom into glucose and then into the leaf. When the leaf burns in a bushfire (combustion), the carbon combines with oxygen and is released into the air again as carbon dioxide.'),
    (r'the primary consumers.',
     r'$10\,000 \times 10\% = 1000$ units'),
    (r'the tertiary consumers.',
     r'Secondary: $1000 \times 10\% = 100$ units\\ Tertiary: $100 \times 10\% = 10$ units'),
    (r'grassland would do to it.',
     r'They are the reverse of each other: photosynthesis uses carbon dioxide and water and gives out oxygen; respiration uses oxygen and gives out carbon dioxide and water. Together they keep the oxygen and carbon dioxide in the air in balance. Clearing a large grassland removes photosynthesis, while decomposition and burning release stored carbon, so carbon dioxide in the air would rise and oxygen would fall slightly.'),
    (r'dollar value on nature.',
     r"Advantages: it shows governments and businesses how much nature is worth, so it can be weighed fairly against the money from clearing or developing land; it can justify spending on conservation. Limitation: some things cannot really be priced, such as a species' right to exist or the cultural and spiritual value of Country, and a price may suggest nature can be bought and replaced."),
    (r'that could prevent it.',
     r'The mountain ash forest of the Central Highlands. If two bushfires (or logging then fire) happen within about twenty years, the young trees die before they make seed, and the forest turns permanently into scrub. Action: stop logging in these forests and reduce fire risk (e.g. careful fire management), so the trees can reach seeding age.'),
    (r'carbon dioxide in the air.',
     r'The mountain ash forest is a huge carbon store: the trees took in carbon dioxide by photosynthesis and built the carbon into wood. Logging removes the old trees, and young regrowth is thick and burns easily. If a bushfire then burns within twenty years, the young trees die before they can make seed, so the forest passes a tipping point and turns into scrub. Burning releases the carbon in the trees and soil back into the air as carbon dioxide, and the scrub that replaces the forest stores far less carbon and takes in less by photosynthesis. So carbon dioxide in the air rises, adding to climate change, which makes more fires likely.'),
    ('plan.\n\\end{readingbox}\n\n\\rcreset',
     r'Toads at the very front had longer legs than toads in older populations, and they were moving faster every year.'),
    (r'invasion front?}{2.5cm}',
     r"Small, random changes in DNA (mutations) and the mixing of parents' genes."),
    (r'individuals come from?}{2.5cm}',
     r'They travel further, reach new land first where there is plenty of food and no competition, and breed there; their young inherit long legs.'),
    (r'young at the front.}{3cm}',
     r'No. Each toad was born with its legs; long-leggedness spread because long-legged toads had more young.'),
    (r'antibiotic no longer cures.',
     r'Variation: a few bacteria happen to be more resistant to the antibiotic. Selection: stopping early kills the weak bacteria, but the resistant ones survive. Inheritance: they reproduce, and their offspring inherit resistance. Time: over many generations, resistant bacteria become most of the population, so the antibiotic no longer cures the infection.'),
    (r'are closely related.',
     r"The wings do the same job but are built from different parts, so they did not come from a shared ancestor's wing. They evolved separately because flying helped each group survive (convergent evolution), so similar wings are not evidence of a close relationship."),
    (r'over 50 generations.',
     r'Variation: the possums differ in colour, some dark, some pale. Inheritance: colour is passed from parents to young. Selection: the eagle spots pale possums against dark granite more easily, so more pale possums are eaten; dark possums survive. More young: dark survivors breed and have more young, which inherit dark colour. Over 50 generations, dark possums become most of the population.'),
    (r'convergent evolution}.',
     r'They are not closely related, but both live underground and dig through soil. Natural selection favoured the same features in each (a streamlined body, strong digging claws, tiny or no eyes), so they evolved to look alike. This is convergent evolution: similar features evolving separately in unrelated species.'),
    (r'with this explanation.',
     r"It says the change happened during each giraffe's life and was then passed on. Stretching does not change an animal's DNA, so a stretched neck cannot be inherited. Changes made during life are not passed to the young."),
    (r'of natural selection.',
     r'Variation: giraffes were born with necks of different lengths. Inheritance: neck length is inherited. Selection: giraffes with longer necks could reach more high leaves, so they survived better when food was short. More young for the survivors: they had more young, which inherited long necks. Over many generations, long necks became common.'),
    ('rescue}.\n\\end{readingbox}\n\n\\rcreset',
     r'Plenty of grass, few predators, and each pair could raise dozens of young a year.'),
    (r'so fast after 1859?}{2.5cm}',
     r'Food, water, shelter, predators (or disease).'),
    (r'limiting factors.}{2cm}',
     r'The largest population the area can support for a long time.'),
    (r'capacity of an area?}{2cm}',
     r'Relatives breed together, so genetic diversity falls and harmful features become common; fewer young survive and the population shrinks further.'),
    (r'smaller still.}{3cm}',
     r'They added new genes: the young were larger and survived better, and the population grew.'),
    (r'eventually stop growing?',
     r'10 years $= 5$ doublings\\ $100 \times 2^5 = 100 \times 32 = 3200$ toads\\ Limiting factors (food, water, shelter, predators, disease) will hold it back near the carrying capacity.'),
    (r'one risk of doing so.',
     r'Each small, separate population would become inbred over time. Moving bandicoots between populations brings in new genes, keeping genetic diversity up (genetic rescue), so the young are healthier. Risk: moving animals can spread disease between populations, and the stress of being moved can kill them.'),
    (r'control that went wrong.)',
     r'How it worked: the myxoma virus was released in 1950 and spread between rabbits, killing most infected rabbits. Evidence: it killed over 99\% of infected rabbits, and rabbit numbers crashed. But within a few decades most rabbits survived it, because resistant rabbits were selected. Risk: a control organism can attack native species or become a pest itself, as cane toads did.'),
    (r'a Victorian example.',
     r'Island animals evolved without those predators, so they have no behaviours or defences to escape them, and they cannot move away. A small island population can be wiped out quickly. Example: on Phillip Island, foxes killed little penguins (and eastern barred bandicoots disappeared from the mainland).'),
    (r'and \emph{inbreeding}.',
     r'1. Inbreeding: with no new animals arriving, relatives breed together, genetic diversity falls, harmful features become common and fewer young survive, so the population shrinks further. 2. Low genetic diversity also means that if a new disease or change in climate arrives, few individuals have features to survive it. And one disaster, such as a fire, flood or disease outbreak, could kill the whole population at once.'),
    (r'or supplies of fresh water.',
     r'Ecosystems provide services that help with these problems. Forests and wetlands store carbon, slowing climate change; healthy catchments filter and supply fresh water; diverse ecosystems recover better from droughts and fires. When biodiversity is lost, these services weaken, so problems such as climate change and water shortages get worse and cost more to fix.'),
    (r'improvement you would make.',
     r"The law is meant to protect threatened species and ecological communities: projects that could harm them must be assessed and approved. The evidence it is failing: biodiversity keeps falling and the list of threatened species keeps growing, and the 2020 review found it ``not fit for purpose''. Improvement: set national environmental standards that must be met, with an independent regulator to enforce them (and include First Nations knowledge in decisions)."),
    (r'should decide, and why.',
     r"Benefit: devils compete with and scare foxes and cats, reducing predation on native mammals such as bandicoots. Concern: farmers worry devils could kill lambs or poultry, and they might spread facial tumour disease (or be killed on roads). Who decides: scientists, Traditional Owners and the local community together, because the decision affects the ecosystem, Country and people's livelihoods."),
    (r'whether it is working.',
     r"1. Fox and cat control (threat: predation): fence each patch with a predator-proof fence and bait or trap foxes and cats nearby. Measure: count skinks in pitfall traps or camera traps each year; numbers should rise, and fewer predators should appear on cameras.\\ 2. Weed control and replanting (threat: habitat loss and change): remove the weed and replant native grasses. Measure: percentage of each patch covered by native grasses in quadrats.\\ 3. Habitat corridor and genetic rescue (threat: fragmentation and inbreeding in the population of 50): plant a corridor of native grassland across the farmland, and move a few skinks between the two patches. Measure: capture--recapture to estimate each population, and check that skinks use the corridor and that the small population's numbers grow."),
]

