"""Answers for Advanced Ecosystems: the red Solutions copy of Advanced_Ecosystems_Yr7_A5_Book1.

    python3 tools/make_solutions.py year7-science/bio-ecosystems/booklet/a5/solutions-adv1.py

writes Advanced_Ecosystems_Yr7_A5_Book1_Solutions.tex/.pdf beside the student copy. Vocabulary
definitions are copied from the unit's slide decks (Key vocabulary) where the
deck has the word; answers are written from the booklet's own readings and
notes.
"""
STUDENT = 'Advanced_Ecosystems_Yr7_A5_Book1'

# \anscell: a table answer in \small, centred on its row and adding no
# height, so every row keeps the student copy's height
SUBS = [(r'\begin{document}', r'\begin{document}\newcommand{\anscell}[1]{\leavevmode\smash{\raisebox{-1.6pt}{\parbox{\linewidth}{\RaggedRight\hyphenpenalty10000 \exhyphenpenalty10000 \small\baselineskip11pt\color{AnsRed}\upshape #1}}}}')]

LABELS = [
    (r'pdftitle={Advanced Ecosystems}',
     r'pdftitle={Advanced Ecosystems (Solutions)}'),
    (r'{Advanced Ecosystems 1\\[-1pt]{\normalfont\headingfont\scriptsize Topics 1--4}};',
     r'{Advanced Ecosystems 1\\[-1pt]{\normalfont\headingfont\scriptsize Topics 1--4}\\[1pt]\textcolor{AnsRed}{Solutions}};'),
    (r'{\headingfont\large Book 1 \textbullet\ Topics 1--4 \textbullet\ Above the Year 7 level}',
     r'{\headingfont\large Book 1 \textbullet\ Topics 1--4 \textbullet\ Above the Year 7 level \textbullet\ \textcolor{AnsRed}{Solutions}}'),
]

VOCAB = {
    'cell-theory': r'Every living thing is made of cells; the cell is the smallest unit of life; every cell comes from an existing cell.',
    'organelle': r'A small part inside a cell with its own job, such as the nucleus or a chloroplast.',
    'nucleus': r'The control centre of a cell, wrapped in a membrane.',
    'chloroplast': r'An organelle in plant cells where light energy is captured to make food (photosynthesis).',
    'magnification': r'How many times bigger an image is than the real object: image size $\div$ actual size.',
    'prokaryote': r'A single-celled organism with no nucleus, such as a bacterium.',
    'eukaryote': r'An organism whose cells have a nucleus.',
    'common-ancestor': r'An earlier species that two or more later species are all descended from.',
    'evolutionary-tree': r'A diagram showing which groups share the most recent common ancestors.',
    'dna-sequence': r"The order of the chemical ``letters'' in a stretch of DNA.",
    'hybrid': r'The young of two different species, such as a mule.',
    'cryptic-species': r'Species that look identical but never breed together.',
    'couplet': r'One step of a key: two opposite statements, and every organism fits exactly one.',
    'dna-barcode': r'A short, standard stretch of DNA that can identify a species, like a barcode.',
    'species-richness': r'The number of different species in an area.',
    'species-evenness': r'How equal the numbers of each species are.',
    'diversity-index': r'One number that combines species richness and evenness, so places can be compared.',
    'capture-recapture': r'Catching, marking and releasing animals, then catching again, to estimate the population.',
}

GLOSS = {
    r'Capture--recapture': r'Mark, release and recatch animals to estimate a population.',
    r'Cell': r'The smallest unit of life.',
    r'Cell theory': r'All living things are made of cells that come from cells.',
    r'Chloroplast': r'Organelle where light energy is used to make food.',
    r'Common ancestor': r'A species that two later groups both came from.',
    r'Couplet': r'A pair of opposite statements in a key.',
    r'Cryptic species': r'Species that look identical but never breed together.',
    r'Diversity index': r'One number combining richness and evenness.',
    r'DNA barcode': r'A short stretch of DNA that identifies a species.',
    r'DNA sequence': r'The order of the chemical letters in DNA.',
    r'Domain': r'The top level: Bacteria, Archaea or Eukarya.',
    r'Eukaryote': r'An organism whose cells have a nucleus.',
    r'Evolutionary tree': r'A diagram of which groups share recent ancestors.',
    r'Fertile': r'Able to have young.',
    r'Hybrid': r'The young of two different species.',
    r'Magnification': r'How many times bigger the image is.',
    r'Nucleus': r"The organelle that holds the cell's DNA.",
    r'Organelle': r'A small part inside a cell with its own job.',
    r'Prokaryote': r'A cell with no nucleus.',
    r'Sample': r'A small part studied to represent the whole.',
    r'Species evenness': r'How equal the numbers of each species are.',
    r'Species richness': r'The number of species.',
}

# (a definition longer than three lines of \small is set in \footnotesize)
ROWS = [(r'\label{voc:%s}' % k, [r'\anscell{%s%s}' % (r'\footnotesize ' if len(v) > 115 else '', v)])
         for k, v in VOCAB.items()]
ROWS += [(r'  & %s & \pageref' % k, [r'\anscell{%s}' % v]) for k, v in GLOSS.items()]
ROWS += [
]

BOXES = [
    ('thing.\n\\end{readingbox}\n\n\\rcreset',
     r'Rows of tiny empty boxes; he called them cells because they reminded him of the small rooms monks lived in.'),
    (r'he call them cells?}{2.5cm}',
     r'Every living thing is made of one or more cells; the cell is the smallest unit of life; every cell comes from an existing cell.'),
    (r'of cell theory.}{3cm}',
     r'A small part inside a cell with its own job: the nucleus holds the DNA; chloroplasts capture light energy to make food.'),
    (r'and their jobs.}{2.5cm}',
     r'Cells are far too small to see without a microscope, and microscopes were not invented until then.'),
    (r'though it is a plant cell.',
     r'The cheek cell is an animal cell: it has no cell wall. The onion cell is a plant cell: it has a cell wall and a large vacuole. The onion bulb grows underground in the dark, so it cannot use light to photosynthesise; chloroplasts would be no use there, so its cells do not have them.'),
    (r'$\div$ magnification.)',
     r'Image size $= 16$ mm $= 16 \times 1000 = 16\,000$ \textmu m\\ Actual size $= 16\,000 \div 2000 = 8$ \textmu m'),
    (r'a plant make its own food.',
     r'A cell wall (stiff, supports the cell) and chloroplasts (also a large vacuole). Chloroplasts contain chlorophyll, which captures light energy; the plant uses it to make glucose (food) from carbon dioxide and water by photosynthesis, so it does not need to eat.'),
    (r'state your own view.',
     r'For: viruses carry genetic material (DNA or RNA) and change over time (evolve), like living things. Against: they are not made of cells and cannot respire, grow or reproduce on their own; they can only copy themselves inside a host cell. My view: viruses are not living, because they fail cell theory and most of MRS GREN on their own (they are on the border of life).'),
    (r'400$, in millimetres.',
     r'Image size $=$ actual size $\times$ magnification\\ $= 0.1 \times 400 = 40$ mm'),
    (r'volume ratio of each.',
     r'1 cm cube: surface area $= 6 \times 1 \times 1 = 6$ cm$^2$; volume $= 1$ cm$^3$; ratio $= 6 : 1$\\ 3 cm cube: surface area $= 6 \times 3 \times 3 = 54$ cm$^2$; volume $= 3 \times 3 \times 3 = 27$ cm$^3$; ratio $= 54 : 27 = 2 : 1$'),
    (r'instead of one huge cell.',
     r'As a cube gets bigger, its volume grows faster than its surface area, so the ratio falls (6 : 1 down to 2 : 1). A cell takes in oxygen and food, and gets rid of waste, through its surface. One huge cell would have too little surface for its volume, so substances could not get in and out fast enough. Many small cells keep a large surface area for their volume.'),
    ('ancestors.\n\\end{readingbox}\n\n\\rcreset',
     r"A prokaryote has no nucleus (DNA loose in the cytoplasm); a eukaryote's cells have a nucleus."),
    (r'a eukaryote?}{2.5cm}',
     r'He compared the DNA sequence of one gene, not what microbes looked like; nobody had classified by genes before.'),
    (r'why was it new?}{2.5cm}',
     r'The idea overturned the old two-group view, and it came from new gene evidence that was unfamiliar. More and more DNA evidence kept supporting the three domains, so they changed their minds.'),
    (r'change their minds?}{3cm}',
     r'They split from a common ancestor recently, so their DNA has had little time to build up differences.'),
    (r'a nucleus and a chloroplast.',
     r'Mushroom: Eukarya (a fungus; its cells have a nucleus). Yoghurt bacterium: Bacteria (a prokaryote, no nucleus). Single-celled algae: Eukarya (it has a nucleus and a chloroplast).'),
    (r'ancestor do all four share?',
     r'The kangaroo: the human and kangaroo share ancestor B, but the platypus only shares ancestor A, which lived earlier. All four share ancestor A.'),
    (r'(\textit{Sulfolobus}).',
     r'Whether the cells have a nucleus (eukaryotes) or not (prokaryotes), and, among prokaryotes, how different their genes are. Human: Eukarya (cells with a nucleus). \textit{E.\ coli}: Bacteria (prokaryote). \textit{Sulfolobus}: Archaea (a prokaryote from a hot spring, with genes unlike bacteria).'),
    (r'organisms are related.',
     r'Appearance can mislead: unrelated species can look alike because they live in similar ways, and related species can look different. DNA changes slowly and steadily over generations, so the number of differences measures how long ago two species split from a common ancestor. It can be measured exactly and compared for any organism.'),
    (r'justify a separate kingdom.',
     r'Fungi cannot photosynthesise (no chloroplasts): they soak up food from dead or living things around them. Their cell walls are made of a different substance (chitin, not cellulose), and many grow as thread-like hyphae. These are basic differences in how they live and are built, so they do not fit the plant kingdom and need their own.'),
    (r'from the others first?',
     r'W and X (only 3 letters differ). Z split off first (it differs from all the others by 19--20).'),
    ('leaf.\n\\end{readingbox}\n\n\\rcreset',
     r'Their young (mules) are almost always sterile, so they cannot have fertile young together.'),
    (r'they can breed?}{2.5cm}',
     r'Bacteria: they do not breed in pairs. Fossils: their breeding cannot be tested. (Also plants that form fertile hybrids.)'),
    (r'not work for, and why.}{3cm}',
     r'Species that look identical but never breed together; scientists find them by different behaviour (e.g. frog calls) or DNA.'),
    (r'discover one?}{2.5cm}',
     r'It works from a single hair, scale or scrap of leaf, or a young or damaged organism, which a key needs whole adults to identify.'),
    (r'is good at climbing.',
     r"2a. Skin has spots \qquad 2b. Skin has no spots\\ (Opposite halves, features seen on any adult, no colour or vague ``good at'', and every frog fits exactly one.)"),
    (r'two lines of evidence.',
     r'Two species. 1. Breeding: they do not meet or breed in the wild, and their young (ligers) are usually sterile, so they cannot have fertile young. 2. Appearance and where they live: tigers are striped and live in Asian forests; lions are not and live in African grasslands (their DNA also differs).'),
    (r'how to improve the key.',
     r"A key written for adults may describe features that young animals or one sex do not have (e.g. a male's bright colours or antlers). The young or female would answer ``no'' to that couplet and be sent to the wrong name. Improve it by using features that all members share at every age and sex, or add couplets for young and females."),
    (r'with a dichotomous key.',
     r"Advantage: it can identify the beetle from a tiny piece (even a larva or a damaged specimen), and can tell apart species that look identical. Limitation: it needs a laboratory, money and time, and only works if that species' barcode is already in the library (a new species will not match)."),
    ('no \\\\ \\hline\n\\end{tabular}\n\\end{ctab}',
     r'1a. Has feathers \dotfill Kookaburra\\ 1b. Has no feathers \dotfill go to 2\\ 2a. Body covered in scales \dotfill Blue-tongue lizard\\ 2b. Body covered in fur \dotfill go to 3\\ 3a. Lays eggs \dotfill go to 4\\ 3b. Does not lay eggs \dotfill go to 5\\ 4a. Has spines as well as fur \dotfill Echidna\\ 4b. Has fur but no spines \dotfill Platypus\\ 5a. Has a pouch \dotfill Koala\\ 5b. Has no pouch \dotfill Dingo'),
    ('is.\n\\end{readingbox}\n\n\\rcreset',
     r'Nobody can find every organism; a well-chosen sample can be scaled up to estimate the whole.'),
    (r'every organism?}{2.5cm}',
     r'Richness is the number of species; evenness is how equal their numbers are.'),
    (r'species evenness.}{2.5cm}',
     r'The first (25 of each): same richness, but no single species dominates, so it is more even.'),
    (r'biodiversity, and why?}{2.5cm}',
     r'Otherwise the scaled-up estimate will be wrong for the whole area (e.g. sampling only the wettest corner).'),
    (r'than the worked example.',
     r'$\frac{n}{N}$: $0.4,\ 0.4,\ 0.2$; squared: $0.16,\ 0.16,\ 0.04$\\ Sum $= 0.36$, so $D = 1 - 0.36 = 0.64$\\ Less diverse than the worked example ($D = 0.72$): fewer species.'),
    (r'the estimate could be wrong.',
     r'Population $\approx \dfrac{20 \times 25}{5} = \dfrac{500}{5} = 100$ bandicoots\\ It could be wrong if marked animals avoid the traps, marks fall off, or animals are born, die or move in or out between catches.'),
    (r'what the values mean.',
     r'A: $\frac{n}{N} = 0.5, 0.25, 0.15, 0.1$; squared: $0.25 + 0.0625 + 0.0225 + 0.01 = 0.345$; $D = 1 - 0.345 = 0.655$\\ B: $\frac{n}{N} = 0.9, 0.1$; squared: $0.81 + 0.01 = 0.82$; $D = 1 - 0.82 = 0.18$\\ A is much more diverse: it has more species and their numbers are more even. B is dominated by one species, so its $D$ is close to 0.'),
    (r'survive a new disease.',
     r'Individuals of a species differ slightly in their DNA. When a new disease arrives, some individuals are likely to have differences that let them resist it. They survive and breed, passing on resistance, so the species survives. With little genetic diversity, they may all catch it and die out.'),
    (r'grassland. Show your working.',
     r'Total $= 3 + 5 + 2 + 4 + 0 + 6 + 3 + 4 + 5 + 2 = 34$ orchids in 10 m$^2$\\ Mean $= 34 \div 10 = 3.4$ per m$^2$\\ Whole grassland $\approx 3.4 \times 2000 = 6800$ orchids'),
    (r'or too low? Explain.',
     r'Too high: marked animals walk into the traps more readily, so more of them are recaught than their real share.'),
    (r'the formula to explain.',
     r'Too low: population $=$ (marked $\times$ caught second time) $\div$ marked recaught. The number recaught is on the bottom, so a bigger number there gives a smaller estimate.'),
    (r'would reduce the problem.',
     r'Use different traps (or no food) the second time, or move the traps, so marked animals have no advantage.'),
]

DRAWS = [
    (r'key difference between them.',
     r'\begin{scope}[shift={({(\AW-10.2)/2},{(\AH-4.9)/2})},color=AnsRed]\tikzset{lab/.style={font=\scriptsize,align=left}}\draw[line width=1pt] (2.1,2.2) ellipse (1.3 and 0.8);\draw[line width=0.8pt] plot[smooth] coordinates {(1.4,2.3) (1.7,2.6) (2.0,2.1) (2.3,2.5) (2.6,2.1) (2.8,2.4)};\node[font=\small\bfseries] at (2.1,4.55) {Prokaryote (bacterium)};\draw (2.4,2.3) -- (3.1,3.35) node[above,lab] {DNA loose in the cytoplasm};\draw (1.0,1.8) -- (0.5,1.0) node[below,lab] {cell membrane};\draw (2.2,1.8) -- (2.6,0.9) node[below,lab] {cytoplasm};\node[lab,font=\scriptsize\bfseries] at (2.1,0.2) {no nucleus};\draw[line width=1pt] (7.4,2.2) ellipse (2.1 and 1.3);\draw[line width=1pt] (7.8,2.4) circle (0.6);\draw[line width=0.8pt] plot[smooth] coordinates {(7.4,2.4) (7.6,2.65) (7.8,2.25) (8.0,2.6) (8.2,2.35)};\node[font=\small\bfseries] at (7.4,4.55) {Eukaryote (animal cell)};\draw (8.3,2.8) -- (9.2,3.55) node[above,lab] {nucleus: holds the DNA};\draw (5.6,1.7) -- (5.1,0.9) node[below,lab] {cell membrane};\draw (6.7,1.6) -- (7.0,0.65) node[below,lab] {cytoplasm};\node[lab,font=\scriptsize\bfseries] at (8.9,0.6) {has a nucleus};\end{scope}'),
    (r'like the one in Part B.',
     r'\begin{scope}[shift={({(\AW-7.2)/2},{\AH/2+1.0})},color=AnsRed,line width=0.9pt]\draw (0.5,0) -- (1.5,0);\draw (1.5,0) -- (1.5,1.6) -- (6.5,1.6) node[right,font=\small] {Z};\draw (1.5,0) -- (1.5,-0.8) -- (3.3,-0.8);\draw (3.3,-0.8) -- (3.3,0.4) -- (6.5,0.4) node[right,font=\small] {Y};\draw (3.3,-0.8) -- (3.3,-1.6) -- (5.2,-1.6);\draw (5.2,-1.6) -- (5.2,-1.0) -- (6.5,-1.0) node[right,font=\small] {W};\draw (5.2,-1.6) -- (5.2,-2.2) -- (6.5,-2.2) node[right,font=\small] {X};\fill (1.5,0) circle (2.2pt) (3.3,-0.8) circle (2.2pt) (5.2,-1.6) circle (2.2pt);\draw[->,line width=0.6pt] (0.5,-2.8) -- (6.5,-2.8) node[midway,below,font=\scriptsize] {time: past to present};\node[anchor=north west,font=\footnotesize,align=left] at (0.5,-3.4) {Z split off first (19--20 letters differ), then Y (11--12);\\W and X split most recently (only 3 differ).};\end{scope}'),
]

