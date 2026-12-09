"""Answers for Space — Lesson Booklet: the red Solutions copy of Space_Lesson_Booklet_Yr7_A5_Book2.

    python3 tools/make_solutions.py year7-science/space/booklet/a5/solutions-book2.py

writes Space_Lesson_Booklet_Yr7_A5_Book2_Solutions.tex/.pdf beside the student copy. Vocabulary
definitions are copied from the unit's slide decks (Key vocabulary) where the
deck has the word; answers are written from the booklet's own readings and
notes.
"""
STUDENT = 'Space_Lesson_Booklet_Yr7_A5_Book2'

# \anscell: a table answer in \small, centred on its row and adding no
# height, so every row keeps the student copy's height
SUBS = [(r'\begin{document}', r'\begin{document}\newcommand{\anscell}[1]{\leavevmode\smash{\raisebox{-1.6pt}{\parbox{\linewidth}{\RaggedRight\hyphenpenalty10000 \exhyphenpenalty10000 \small\baselineskip11pt\color{AnsRed}\upshape #1}}}}')]

LABELS = [
    (r'pdftitle={Space — Lesson Booklet}',
     r'pdftitle={Space — Lesson Booklet (Solutions)}'),
    (r'{Lesson Booklet 2\\[-1pt]{\normalfont\headingfont\scriptsize Lessons 5--7}};',
     r'{Lesson Booklet 2\\[-1pt]{\normalfont\headingfont\scriptsize Lessons 5--7}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\large Lesson Booklet 2 \textbullet\ Lessons 5--7 \textbullet\ Year 7}',
     r'{\headingfont\large Lesson Booklet 2 \textbullet\ Lessons 5--7 \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'geocentric-model': r'A model with Earth at the centre and everything circling it.',
    'heliocentric-model': r'A model with the Sun at the centre and the planets circling it.',
    'astronomical-unit': r'The average distance from Earth to the Sun: 150 million km (1 AU).',
    'terrestrial-planet': r'A small, rocky planet with a solid surface: Mercury, Venus, Earth, Mars.',
    'gas-giant': r'A huge planet made mostly of gas, with no solid surface: Jupiter and Saturn.',
    'dwarf-planet': r'A round body orbiting the Sun that has not cleared its path, such as Pluto.',
    'artificial-satellite': r'A human-made object put into orbit around Earth or another body.',
    'low-earth-orbit': r'An orbit up to about 2000 km above Earth; the ISS is about 400 km up.',
    'space-probe': r'An uncrewed spacecraft sent to explore space beyond Earth’s orbit.',
    'space-debris': r'Dead satellites, old rocket parts and broken pieces left in orbit.',
    'kessler-syndrome': r'A chain reaction of collisions: each crash makes fragments that cause more crashes.',
    'sustainable': r'Able to keep going without using up or ruining something for people in the future.',
    'molecular-cloud': r'A cold cloud of gas and dust where stars form; it blocks the light of stars behind it.',
    'oral-tradition': r'Knowledge passed on through speech, song, dance, art and ceremony rather than writing.',
    'star-catalogue': r'A list of stars and other sky objects, with their names.',
    'seasonal-calendar': r'A calendar marked by changes in weather, plants, animals and stars.',
    'navigation': r'Finding your way from one place to another.',
    'two-way-science': r'Indigenous and Western knowledge systems working side by side.',
}

GLOSS = {
    r'Artificial satellite': r'A human-made object in orbit.',
    r'Astronomical unit': r'Average Earth--Sun distance: 150 million km.',
    r'Dark constellation': r'A figure made by dark dust in the Milky Way.',
    r'Dwarf planet': r"Round, orbits the Sun, but hasn't cleared its path.",
    r'Gas giant': r'A huge planet made mostly of gas.',
    r'Geocentric model': r'Earth at the centre.',
    r'Heliocentric model': r'The Sun at the centre.',
    r'Kessler syndrome': r'Chain reaction of collisions in orbit.',
    r'Low Earth orbit': r'An orbit up to about 2000 km high.',
    r'Molecular cloud': r'Cold gas and dust where stars form.',
    r'Navigation': r'Finding your way.',
    r'Oral tradition': r'Knowledge passed on by speech, song and dance.',
    r'Orbit': r'The curved path around a planet, moon or star.',
    r'Planet': r'Large round body orbiting the Sun, path cleared.',
    r'Seasonal calendar': r"Calendar marked by nature's changes.",
    r'Space debris': r'Junk left in orbit.',
    r'Space probe': r'Uncrewed spacecraft exploring space.',
    r'Star catalogue': r'A named list of stars.',
    r'Sustainable': r'Can keep going without harming the future.',
    r'Terrestrial planet': r'A small, rocky planet.',
    r'Two-way science': r'Indigenous and Western science together.',
}

# (a definition longer than three lines of \small is set in \footnotesize)
ROWS = [(r'\label{voc:%s}' % k, [r'\anscell{%s%s}' % (r'\footnotesize ' if len(v) > 115 else '', v)])
         for k, v in VOCAB.items()]
ROWS += [(r'  & %s & \pageref' % k, [r'\anscell{%s}' % v]) for k, v in GLOSS.items()]
ROWS += [
    (r'& 6 & & \\ \hline',
     [r'Saturn', r'gas giant']),
    (r'& 7 & & \\ \hline',
     [r'Uranus', r'ice giant']),
    (r'& 8 & & \\ \hline',
     [r'Neptune', r'ice giant']),
]

# rows that appear word for word in two tables: filled in page order
SEQ = [
    (r'& 2 & & \\ \hline', [
        r'& 2 & \ans{Venus} & \ans{terrestrial} \\ \hline',
        r"& 2 & \ans{\anscell{Yuri Gagarin's flight (1961)}} & \ans{\anscell{first person in space}} \\ \hline",
    ]),
    (r'& 3 & & \\ \hline', [
        r'& 3 & \ans{Earth} & \ans{terrestrial} \\ \hline',
        r'& 3 & \ans{Apollo 11 (1969)} & \ans{\anscell{first people on the Moon}} \\ \hline',
    ]),
    (r'& 4 & & \\ \hline', [
        r'& 4 & \ans{Mars} & \ans{terrestrial} \\ \hline',
        r'& 4 & \ans{\anscell{Hubble Space Telescope launched (1990)}} & \ans{\anscell{looked deeper into space than ever}} \\ \hline',
    ]),
    (r'& 5 & & \\ \hline', [
        r'& 5 & \ans{Jupiter} & \ans{gas giant} \\ \hline',
        r'& 5 & \ans{\anscell{James Webb Space Telescope launched (2021)}} & \ans{\anscell{sees even further, in infrared}} \\ \hline',
    ]),
]

BOXES = [
    ('planets}.\n\\end{readingbox}\n\n\\rcreset',
     r'Earth, sitting still.'),
    (r'at the centre?}{1.5cm}',
     r'Four moons circling Jupiter: objects that did not go around Earth, so the geocentric model was hard to keep.'),
    (r'did it matter?}{2.5cm}',
     r'Eight; Mercury, Venus, Earth and Mars.'),
    (r'terrestrial planets?}{2cm}',
     r'The average distance from Earth to the Sun: 150 million km.'),
    (r'astronomical unit?}{1.5cm}',
     r'Finding Eris (2005), beyond Pluto and about the same size.'),
    (r'is 9.54\,AU from the Sun. Convert this to kilometres.',
     r'$9.54 \times 150\,000\,000 = 1\,431\,000\,000$ km\\ (about 1.43 billion km)'),
    (r'with numbers for both.',
     r'Distance: Saturn is 9.54 AU from the Sun and Mars only 1.52 AU, so Saturn is about 6 times farther away. Size: Saturn is 116\,460 km across and Mars 6779 km, so Saturn is about 17 times wider. (Moons: Mars has 2, Saturn about 290.)'),
    (r'whether it is a planet.',
     r'Test 1: it does not orbit the Sun; it orbits Jupiter. Fail. Test 2: it is round. Pass. So Ganymede is not a planet, even though it is wider than Mercury: it is a moon.'),
    (r'distance into kilometres.',
     r'$5.20 \times 150\,000\,000 = 780\,000\,000$ km'),
    (r'is Neptune than Mars?',
     r'$30.1 \div 1.52 \approx 19.8$\\ Neptune is about 20 times farther from the Sun than Mars.'),
    (r'it is called instead.',
     r'Pluto passes tests 1 (it orbits the Sun) and 2 (it is round). It fails test 3: it has not cleared its path, because it shares the Kuiper Belt with thousands of icy bodies. So it is called a dwarf planet.'),
    (r'comes close to the Sun.',
     r'Far from the Sun a comet is a frozen ball of ice and dust. As it comes close, the Sun heats it and the ice turns to gas, releasing dust. This forms a glowing cloud (coma) around it, and long tails of gas and dust that point away from the Sun.'),
    (r'everything circles Earth.',
     r'In the geocentric model everything circles Earth. Galileo saw four moons going around Jupiter, so here were objects that did not circle Earth. This showed the model was wrong, and supported the heliocentric idea that not everything revolves around Earth.'),
    ('science.\n\\end{readingbox}\n\n\\rcreset',
     r'The first artificial satellite, launched by the Soviet Union on 4 October 1957.'),
    (r'was it launched?}{2cm}',
     r'They received most of the TV pictures of the Moon walk, watched by about 600 million people.'),
    (r'play in Apollo 11?}{2cm}',
     r'About 400 km up; one orbit takes about 90 minutes.'),
    (r'one orbit take?}{2cm}',
     r'WRESAT launched from Woomera (1967); CSIRO invented a key part of Wi-Fi (also Parkes, the SKA-Low).'),
    (r'to space science.}{2cm}',
     r'Dead satellites, old rocket stages and broken pieces left circling Earth.'),
    (r'is space debris?}{2cm}',
     r'Using space so it stays usable for people in the future, without filling it with debris.'),
    (r'GPS, then make a judgement.',
     r'Benefit: GPS lets people, planes, ships and emergency services find exactly where they are. Risk or cost: about 30 satellites cost a lot to build and launch, and become space debris at the end of their lives. Judgement: worth it, because so much depends on it, if old satellites are removed safely.'),
    (r'your answer in minutes.',
     r'time $= 42\,000 \div 7.8 \approx 5385$ s\\ $5385 \div 60 \approx 90$ minutes'),
    (r'trade-off, and a judgement.',
     r'Helps: removing a large dead satellite takes away a big target that could smash into thousands of fragments. Trade-off: each mission is very expensive and removes only one object, while thousands remain. Judgement: worth doing for the largest, most dangerous objects, but it must be combined with rules that stop new debris.'),
    (r'a huge dish was needed.',
     r'The signal from the Moon, 384\,400 km away, was extremely weak by the time it reached Earth, because it spread out over a huge area. A huge dish collects much more of the signal and focuses it, so the weak signal could be picked up clearly enough to show TV pictures.'),
    (r'cost, then make a judgement.',
     r'Weather satellites. Benefit: they show cyclones and storms forming, so warnings come days earlier and lives are saved; they help farmers and pilots. Risk or cost: they cost hundreds of millions of dollars and become space debris when they stop working. Judgement: worth it, because the lives saved outweigh the cost, as long as old satellites are moved out of the way.'),
    (r'dangerous to a spacecraft.',
     r'In orbit it travels at about 7.8 km every second, so even a tiny fragment has a huge amount of energy. It can punch a hole in a spacecraft or spacesuit, and it is too small to track and avoid.'),
    (r'can lead to many more.',
     r'When objects crowd one orbit, one collision breaks the objects into many fragments. Each fragment can hit another satellite, making even more fragments. Those cause more collisions, in a chain reaction, so the debris keeps multiplying and could make some orbits unusable for years.'),
    (r'would need to agree.',
     r"The five-year rule: every satellite must steer down and burn up in the atmosphere within five years of its mission ending. Trade-off: it must carry extra fuel, so it is heavier and costs more to launch. Every country would need to agree, because space is shared: debris from any country's satellite threatens everyone's."),
    ('science}.\n\\end{readingbox}\n\n\\rcreset',
     r'There are hundreds of peoples, each with its own language, Country and knowledge of the sky.'),
    (r"``Aboriginal astronomy''?}{2cm}",
     r'Story, song, dance (also art and ceremony).'),
    (r'oral tradition.}{2cm}',
     r'Molecular clouds: cold clouds of gas and dust that block the light of stars behind them.'),
    (r'the Milky Way made of?}{2cm}',
     r'Two Boorong men, at Lake Tyrrell in north-western Victoria.'),
    (r'catalogue, and where?}{2cm}',
     r'As a seasonal calendar (when to harvest, fish or burn) and for navigation.'),
    (r'people learn from the sky?',
     r'In late June the emu looks as if it is sitting: on the ground, male emus are sitting on their nests, keeping the eggs warm. People learn from the sky that it is the time when emu eggs can be found, and when to leave the nests alone so emus keep breeding.'),
    (r'the Boorong watched the sky?',
     r"The Boorong must have watched the sky very carefully over many nights, noticing that a few ``stars'' slowly moved against the fixed pattern of the others. Naming them shows careful, repeated observation."),
    (r'and what food is ready?',
     r'Poorneet (tadpole season), September--October: yam daisies flower, so their tubers are ready to dig and eat.'),
    (r'Sky as your example.',
     r'A Western constellation is made by joining bright stars with imaginary lines. A dark constellation is made from the dark shapes between the stars. The Emu in the Sky is made by the dark dust lanes of the Milky Way: its head is the dark Coalsack near the Southern Cross, and its neck and body stretch along the Milky Way.'),
    (r'and why they look dark.',
     r'They are cold clouds of gas and dust in space, where new stars form. The dust blocks the light of the stars behind them, so they appear as dark shapes against the bright band of the Milky Way.'),
    (r'is scientifically important.',
     r'Two independent records, made by different people in different places with different methods, describe the same star brightening and fading at the same time. Each checks the other, so the event is confirmed. It also shows the Boorong watched individual stars closely enough to notice a change, and passed it on accurately for years.'),
    (r'differences between them.',
     r"1. The Wurundjeri calendar has seven seasons of different lengths (e.g. Iuk is one month, Waring is four); the European calendar has four equal seasons of three months. 2. Wurundjeri seasons are marked by signs in nature (plants flowering, animals' behaviour, stars), while European seasons begin on fixed dates."),
    (r'a piece of evidence.',
     r"1. Oral tradition is reliable: knowledge is passed on through story, song, dance and ceremony, and each way checks the others, so it is hard to lose or change. 2. It agrees with other evidence: the Boorong record of Eta Carinae brightening in the 1840s matches European telescope records. 3. It makes correct predictions: the Emu in the Sky's shape matches emu breeding, and biologists' records agree with the sky calendar."),
    (r'how each side benefits.',
     r"The SKA-Low radio telescope on Wajarri Yamaji Country: Traditional Owners named it Inyarrimanha Ilgari Bundara (``sharing sky and stars''). Astronomers gain land, knowledge and a name for the observatory; the Wajarri people have their sites and culture protected by agreement and their language used on site. (Or: rangers using satellite fire maps for cultural burns.)"),
]

