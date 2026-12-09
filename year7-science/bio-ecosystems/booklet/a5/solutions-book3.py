"""Answers for Biodiversity and Ecosystems — Lesson Booklet: the red Solutions copy of Ecosystems_Lesson_Booklet_Yr7_A5_Book3.

    python3 tools/make_solutions.py year7-science/bio-ecosystems/booklet/a5/solutions-book3.py

writes Ecosystems_Lesson_Booklet_Yr7_A5_Book3_Solutions.tex/.pdf beside the student copy. Vocabulary
definitions are copied from the unit's slide decks (Key vocabulary) where the
deck has the word; answers are written from the booklet's own readings and
notes.
"""
STUDENT = 'Ecosystems_Lesson_Booklet_Yr7_A5_Book3'

# \anscell: a table answer in \small, centred on its row and adding no
# height, so every row keeps the student copy's height
SUBS = [(r'\begin{document}', r'\begin{document}\newcommand{\anscell}[1]{\leavevmode\smash{\raisebox{-1.6pt}{\parbox{\linewidth}{\RaggedRight\hyphenpenalty10000 \exhyphenpenalty10000 \small\baselineskip11pt\color{AnsRed}\upshape #1}}}}')]

LABELS = [
    (r'pdftitle={Biodiversity and Ecosystems — Lesson Booklet}',
     r'pdftitle={Biodiversity and Ecosystems — Lesson Booklet (Solutions)}'),
    (r'{Lesson Booklet 3\\[-1pt]{\normalfont\headingfont\scriptsize Lessons 9--11}};',
     r'{Lesson Booklet 3\\[-1pt]{\normalfont\headingfont\scriptsize Lessons 9--11}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\large Lesson Booklet 3 \textbullet\ Lessons 9--11 \textbullet\ Year 7}',
     r'{\headingfont\large Lesson Booklet 3 \textbullet\ Lessons 9--11 \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'introduced-species': r'A species brought to a new place by people, on purpose or by accident.',
    'invasive-species': r'An introduced species that spreads quickly and does real harm.',
    'predation': r'One animal hunting and eating another.',
    'competition': r'Organisms trying to get the same food, water or shelter.',
    'biological-control': r'Using a living thing, such as a virus, to control a pest.',
    'fragmentation': r'Cutting habitat into small, separate patches, such as by roads and paddocks.',
    'pollution': r'Adding harmful substances to the environment, such as plastic, pesticides or fertiliser.',
    'eutrophication': r'Too many nutrients in water make algae grow wildly, then rot and use up the oxygen.',
    'over-harvesting': r'Taking fish, animals or plants faster than they can breed.',
    'endangered': r'At serious risk of dying out.',
    'in-situ': r'Conservation “in place”: protecting a species where it lives.',
    'ex-situ': r'Conservation “out of place”: protecting a species away from the wild, as in zoos and seed banks.',
    'captive-breeding': r'Breeding animals in safety, such as in a zoo, to increase their numbers.',
    'reintroduction': r'Releasing animals back into the wild.',
    'habitat-corridor': r'A strip of bush that joins separate patches so animals can move between them.',
}

GLOSS = {
    r'Biological control': r'Using a living thing to control a pest.',
    r'Captive breeding': r'Breeding animals safely, as in zoos.',
    r'Competition': r'Organisms after the same food, water or shelter.',
    r'Conservation': r'Protecting species and ecosystems.',
    r'Endangered': r'At serious risk of dying out.',
    r'Eutrophication': r'Extra nutrients cause algae blooms that use up oxygen.',
    r'Ex-situ': r'Protecting a species away from the wild.',
    r'Fragmentation': r'Habitat cut into small, separate patches.',
    r'Habitat corridor': r'A strip of bush joining habitat patches.',
    r'Habitat loss': r"A species' home destroyed or changed.",
    r'In-situ': r'Protecting a species where it lives.',
    r'Introduced species': r'Brought to a new place by people.',
    r'Invasive species': r'An introduced species that spreads and harms.',
    r'Native species': r'Always lived here; not brought by people.',
    r'Over-harvesting': r'Taking living things faster than they breed.',
    r'Pollution': r'Harmful substances added to the environment.',
    r'Predation': r'One animal hunting and eating another.',
    r'Reintroduction': r'Releasing animals back into the wild.',
}

# (a definition longer than three lines of \small is set in \footnotesize)
ROWS = [(r'\label{voc:%s}' % k, [r'\anscell{%s%s}' % (r'\footnotesize ' if len(v) > 115 else '', v)])
         for k, v in VOCAB.items()]
ROWS += [(r'  & %s & \pageref' % k, [r'\anscell{%s}' % v]) for k, v in GLOSS.items()]
ROWS += [
    (r'& Fertiliser runoff causes an algal bloom in the Gippsland Lakes & \\ \hline',
     [r'\anscell{Pollution (eutrophication)}']),
    (r'& Snow cover in the Victorian Alps has fallen since 1980 & \\ \hline',
     [r'Climate change']),
    (r'& Rabbits eat the grass native grazers need & \\ \hline',
     [r'\anscell{Invasive species (competition)}']),
    (r'& A freeway splits a forest into two patches & \\ \hline',
     [r'\anscell{Habitat loss (fragmentation)}']),
    (r'& Too many abalone are taken from Port Phillip Bay & \\ \hline',
     [r'Over-harvesting']),
    (r'& \scaf{Create a new national park} & \scaf{In-situ} & \\ \hline',
     [r'1']),
    (r'& Run a captive breeding program & & \\ \hline',
     [r'Ex-situ', r'4']),
    (r'& Plant corridors between bush patches & & \\ \hline',
     [r'In-situ', r'2']),
    (r'& Freeze seeds in a seed bank & & \\ \hline',
     [r'Ex-situ', r'6']),
    (r'& Pass a law banning a harmful pesticide & & \\ \hline',
     [r'In-situ', r'3']),
    (r'& Teach the community about pest species & & \\ \hline',
     [r'In-situ', r'5']),
]

BLANK_ROWS = [
    (r'\begin{tabular}{|SW{3.0cm}|W{2', 1, None, [
        [r'\anscell{Eastern grey kangaroo}', r'Native', r'None: native'],
        [r'Red fox', r'Introduced', r'\anscell{Predation: kills bandicoots and birds}'],
        [r'Tawny frogmouth', r'Native', r'None: native'],
        [r'Blackberry', r'Introduced', r'\anscell{Changes habitat: smothers creek banks}'],
        [r'Common starling', r'Introduced', r'\anscell{Competition for tree hollows}'],
        [r'Platypus', r'Native', r'None: native'],
        [r'European carp', r'Introduced', r'\anscell{Muddies water; competes with native fish}'],
    ]),
]

BOXES = [
    ('resistant.\n\\end{readingbox}\n\n\\rcreset',
     r'Plenty of grass and few predators, so they bred very fast.'),
    (r'in Australia?}{2.5cm}',
     r'An introduced species was brought by people; an invasive species is an introduced one that spreads quickly and does real harm.'),
    (r'an invasive species?}{2.5cm}',
     r'Predation, competition, changing habitats, and spreading disease.'),
    (r'species cause harm.}{2.5cm}',
     r'Using a living thing to control a pest, e.g. the myxoma virus released against rabbits in 1950.'),
    (r'Give an example.}{2.5cm}',
     r'Some rabbits survived and slowly became resistant to it.'),
    (r'eating bandicoots and ground-nesting birds.',
     r'Foxes eat bandicoots and ground-nesting birds, which never evolved to escape them. $\rightarrow$ These native animals become rare and some disappear from areas. $\rightarrow$ Bandicoots no longer dig the soil (and fewer birds eat insects), so the soil, plants and insect numbers change. $\rightarrow$ Other animals that depend on them lose food, and biodiversity falls.'),
    (r'alongside foxes. Suggest why.',
     r'Rabbits breed very fast (many young, many times a year), so their numbers recover even when foxes eat many. Bandicoots breed more slowly and never evolved to escape foxes, so foxes kill them faster than they can be replaced. (Rabbits also come from places with foxes and escape into burrows.)'),
    (r'an invasive species.',
     r'A pet is an introduced species. If pets escape or are let go, they can breed in the wild with no owner feeding them. Cats hunt small native mammals, birds and reptiles that never evolved to escape them. Because they spread and do real harm, feral cats are an invasive species.'),
    ('out.\n\\end{readingbox}\n\n\\rcreset',
     r'Habitat loss.'),
    (r'wildlife in Victoria?}{2cm}',
     r'Bush cut into small, separate patches by roads and paddocks; animals cannot reach mates or food in other patches, and patch edges get hotter and weedier.'),
    (r'is it harmful?}{2.5cm}',
     r'Fertiliser washes into the lake, and the extra nutrients make algae grow wildly. The algae die and rot, and the bacteria that rot them use up the oxygen, so the fish suffocate.'),
    (r'fish in a lake.}{3cm}',
     r'Less snow, hotter summers and bigger fires (any two).'),
    (r'Victorian ecosystems.}{2cm}',
     r'At serious risk of dying out.'),
    (r'explain how each helps.',
     r'1. Build wildlife bridges or underpasses: animals can cross safely, so the two patches stay connected. 2. Plant habitat corridors and fence the road: animals reach the crossings and are not killed by cars.'),
    (r'are worse than either alone.',
     r'Each threat alone weakens the possum, but together they leave it no way out. With less snow, it cannot hibernate safely and uses more energy; with fewer moths, it cannot build up the fat it needs. So it needs more food just when there is less food, and the population falls much faster than with either threat alone.'),
    (r'nutrients come from?',
     r'Fertiliser (and other runoff) washed from farms into the rivers and lakes.'),
    (r'happens to the algae?',
     r'The extra nutrients make the algae grow wildly (an algal bloom), then die.'),
    (r'and the water plants?',
     r'The water becomes cloudy and green, so less light reaches the water plants, and they die.'),
    (r'oxygen and the fish?',
     r'Bacteria that rot the dead algae and plants use up the oxygen, so fish suffocate and die.'),
    (r'either threat alone.',
     r'Mountain pygmy possum. Threats: shrinking snow cover (climate change) and fewer bogong moths (drought). With less snow it cannot hibernate well and uses more energy; with fewer moths it cannot get the food it needs. Together it needs more food when there is less food, so the population falls faster than with either threat alone.'),
    ("``endangered''.\n\\end{readingbox}\n\n\\rcreset",
     r'Foxes, cats and the loss of its grassland habitat.'),
    (r'from the wild?}{2.5cm}',
     r'In-situ protects species where they live; ex-situ protects them away from the wild (zoos, seed banks).'),
    (r'conservation?}{2.5cm}',
     r'A strip of bush joining separate patches, so animals can move between them to find mates and food.'),
    (r'help animals?}{2.5cm}',
     r'Predator-free areas on the mainland and fox-free islands.'),
    (r'reintroduced?}{2.5cm}',
     r"It moved from ``extinct in the wild'' to ``endangered'': the first in Australia."),
    (r'evaluate captive breeding.',
     r'How it works: animals are bred in safety in zoos, then released into the wild.\\ Advantage: it saves a species that would otherwise die out, and builds up numbers quickly (e.g. the eastern barred bandicoot).\\ Limitation: it is expensive, and if the threats in the wild (foxes, cats, habitat loss) are not removed, released animals die.\\ Judgement: effective as a rescue, but only when used with in-situ protection of habitat.'),
    (r'Justify your top choice.',
     r'A national park protects the whole habitat, so all the species living there, and their food webs, are protected at once in the wild. It deals with habitat loss, the biggest threat to wildlife. (Any reasoned top choice is acceptable.)'),
    (r'ex-situ or both? Explain.',
     r'Both. Breeding bandicoots in zoos is ex-situ (out of place); releasing them into fox-free enclosures and islands and protecting them there is in-situ (in place).'),
    (r'What worries remain?',
     r'The program worked: bandicoots went from almost none in the wild to more than 1500, so captive breeding and reintroduction can bring a species back. Worries: most live in fenced or island areas, so foxes and cats getting in, disease, low genetic diversity, fire or drought could still harm them.'),
    (r'a} What is the action?',
     r'Plant a habitat corridor of native plants along the Merri Creek, joining two bush patches.'),
    (r'an idea from this unit.',
     r'Native animals such as birds and possums could move safely between patches to find mates and food, reducing the harm of fragmentation. More native plants also give more habitat and food, increasing biodiversity.'),
    (r'limitation of your action.',
     r'It takes years for plants to grow, and weeds, pests (foxes, cats) and fire can spread along the corridor too.'),
    (r'world? Write a paragraph.',
     r"(Sample paragraph.) The idea that changed my thinking most is that everything in an ecosystem is connected. Before this unit, I thought of animals one at a time. Now I can see that removing one species, like the grasshoppers in a food web, changes the numbers of the falcons that eat them and the grass they eat. Introduced species such as foxes and rabbits showed me how one change can spread through a whole ecosystem, and ecosystem services showed me that people depend on these connections for clean water, food and pollination. Wurundjeri Woi-wurrung people's view of Country as one living, connected system says the same thing. It makes me think that protecting the living world means protecting whole ecosystems, not just single animals."),
]

