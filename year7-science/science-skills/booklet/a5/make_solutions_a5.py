#!/usr/bin/env python3
"""Build the red Solutions copies of the A5 Science Skills booklets.

    cd year7-science/science-skills/booklet/a5
    python3 make_a5.py                 # student copies .tex (as usual)
    python3 fill_a5.py Science_Skills_Lesson_Booklet_Yr7_A5    # student .abx + PDF
    python3 fill_a5.py Advanced_Science_Skills_Yr7_A5          # (each book)
    python3 make_solutions_a5.py               # both Solutions copies (.tex + PDF)
    python3 make_solutions_a5.py advanced      # just one: lesson | advanced

A Solutions copy is the student booklet with every writing space filled in
plain red text: the question wording exists once (sss-lessons.tex,
adv-science-skills.tex), and this script only adds answers to the generated
student .tex. It reads the STUDENT page-fill file (.abx), so every box is the
same size and on the same page as in the student copy; run fill_a5.py first if
a student booklet changed.

How an answer finds its space:
  * BOXES  - (anchor, answer): \\setans{answer} goes in front of the first
             \\answerbox / \\workbox / \\rcq at or after the anchor (question wording).
  * ROWS   - (anchor, [cells]): the row of a write-in table (or the glossary)
             containing the anchor; its empty cells are filled left to right.
  * BLANK_ROWS - (table anchor, first column, [cell macro per column],
             [[cells], ...]): fully blank rows of the table after the anchor,
             filled in order. First column 1 skips a write-in table's S column.
             \\ans is a cell answer centred in its row; \\anstop / \\anstopc hang
             from the row's first line without changing its height (rows that
             get their writing room from \\\\[12mm]).
Each anchor must occur exactly once, and the build stops if any writing space
is left empty, so a reworded question shows up here rather than as a missing
or misplaced answer. An answer is written on the ruled lines when it fits;
otherwise it is set compactly in the box (the log notes ANSCOMPACT), and
ANSOVERFLOW means it does not fit at all. A \\workbox (space for working) stays
unruled and the answer is set from its top-left corner.

Answers are written from the booklets' own readings, key-idea boxes and worked
examples (there are no slide decks for this unit in the repo). Open-ended tasks
carry a sample answer marked "Answers will vary".
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))

TICK, CROSS = r'\ding{51}', r'\ding{55}'

# ── Answers for the ruled writing boxes (comprehension, We do, Part C) ─────────
LESSON_BOXES = [
    # Lesson 1 — What is Science?  Part A: The Doctor Who Drank the Bacteria
    (r'\rcq{What did most doctors believe caused stomach ulcers?}',
     r'Stress, spicy food and too much acid in the stomach.'),
    (r'\rcq{What observation did Robin Warren make?}',
     r'Under a microscope, curved bacteria were in the stomach samples of ulcer patients again and again.'),
    (r'\rcq{What inference did he make from it?}',
     r'That the bacteria might be causing the ulcers.'),
    (r'\rcq{Why did Marshall and Warren need to find evidence?}',
     r'Most doctors did not believe their idea, so they had to test it and show it was supported by evidence.'),
    (r'\rcq{Write the investigable question they tested.}',
     r'Do these bacteria cause stomach illness?'),
    (r'\rcq{What does this story show about how scientific ideas can change?}',
     r'Scientific ideas are tested against evidence. Even an idea that almost everyone believes can change when new evidence comes in.'),
    # Lesson 1 Part B
    (r'\pt{a}Write one observation.',
     r'There are muddy footprints going from the back door to the fridge.'),
    (r'\pt{b}Write one inference.',
     r'Someone came inside with muddy shoes and went to the fridge to get something.'),
    (r'Rewrite \emph{Is sugar good at dissolving?} as an investigable question.',
     r'How does the temperature of the water affect the time sugar takes to dissolve?'),
    # Lesson 1 Part C
    (r'\pt{a}Write two observations.',
     r'1. The bread has green, fuzzy spots.\newline 2. The bread smells sour.'),
    (r'\pt{b}Write one inference, and say what further evidence would support it.',
     r'Inference: mould is growing on the bread.\newline Evidence: looking at the fuzzy spots with a hand lens or microscope and seeing the threads of mould.'),
    (r'\pt{a}Do paper planes fly well?',
     r"How does the length of a paper plane's wings affect the distance it flies?"),
    (r'\pt{b}Is exercise good for your heart?',
     r"How does the time spent exercising affect a person's heart rate?"),
    (r'\task Your teacher shows you a mystery object.',
     r'Answers will vary. For example (a pine cone):\newline Observation: it is brown, about 8\,cm long and made of hard, woody scales.\newline Inference: it fell from a pine tree, and the scales hold its seeds.'),

    # Lesson 4 — The Scientific Method.  Part A: The Paper Helicopter Challenge
    (r'\rcq{What question did Mia investigate?}',
     r'How does the length of the blades affect the time a paper helicopter takes to fall?'),
    (r'\rcq{What was her hypothesis?}',
     r'If the blade length is increased, the fall time will increase.'),
    (r'\rcq{Name her independent variable and her dependent variable.}',
     r'Independent: blade length. Dependent: fall time.'),
    (r'\rcq{Name two of her controlled variables.}',
     r'Any two: same paper, same paper clip, same drop height.'),
    (r'\rcq{Why was her experiment a fair test?}',
     r'Only one variable (the blade length) was changed.'),
    (r'\rcq{Why did she time each helicopter three times?}',
     r'An average of three times is more reliable than one.'),
    # Lesson 4 Part B
    (r'\pt{a}Independent variable:',
     r'The height of the ramp.'),
    (r'\pt{b}Dependent variable:',
     r'How far the toy car rolls (the distance).'),
    (r'\pt{c}Two controlled variables:',
     r'The same toy car, and the same floor surface (also: letting the car go from the same spot without pushing it).'),
    (r'Write an aim and a hypothesis for the toy-car ramp investigation.',
     r'Aim: To investigate the effect of changing the height of the ramp on the distance the toy car rolls.\newline '
     r'Hypothesis: If the height of the ramp is increased, the distance the toy car rolls will increase.'),
    # Lesson 4 Part C
    (r'\task Write a hypothesis for this question: \emph{How does the length of a pendulum affect the time of one swing?}',
     r'If the length of the pendulum is increased, the time of one swing will increase.'),
    (r'\pt{a}Name the independent and dependent variables.',
     r'Independent: the number of paper clips.\newline Dependent: the fall time.'),
    (r'\pt{b}Name two variables they must control, and explain why.',
     r'The drop height and the size of the helicopter (blade length and paper). They must stay the same so that only the number of paper clips changes; then any change in the fall time is caused by the paper clips. This makes it a fair test.'),

    # Lesson 5 — Safety.  Part A: Why Labs Have Rules
    (r'\rcq{Give three hazards found in a school laboratory.}',
     r'Any three of: gas taps, open flames, glassware, hot plates, chemicals.'),
    (r'\rcq{What is the difference between a hazard and a risk?}',
     r'A hazard is anything that could cause harm. The risk is the chance that the hazard actually hurts someone, and how badly.'),
    (r'\rcq{Explain why the acid on the edge of a crowded bench is a higher risk than the acid in the cupboard.}',
     r'On a crowded bench it can easily be knocked over and splash someone. Locked in the cupboard, no one can touch it.'),
    (r'\rcq{What is prevention? Give two examples.}',
     r'Actions or equipment that make harm less likely, e.g. wearing safety glasses and tying back long hair.'),
    (r'\rcq{What does PPE stand for? Give an example.}',
     r'Personal protective equipment, e.g. safety glasses, gloves or a lab coat.'),
    (r'\rcq{How do most lab accidents happen?}',
     r'When someone rushes, ignores an instruction or does not report a small problem.'),
    # Lesson 5 Part B
    (r'\pt{a}Hazard:',
     r'The sharp scalpel blade.'),
    (r'\pt{b}Risk:',
     r'Cutting a finger or hand.'),
    (r'\pt{c}Prevention:',
     r'Cut on a board, away from your fingers.'),
    (r'\pt{d}Responding:',
     r'Press a paper towel on the cut; tell the teacher.'),
    (r'shows the \emph{corrosive} symbol. Explain what this means',
     r'It can eat away skin, eyes and metal.\newline '
     r'Prevent: wear safety glasses and gloves.\newline '
     r'Respond: rinse with lots of running water; tell the teacher.'),
    # Lesson 5 Part C
    (r"\task Explain why ``be careful'' is not prevention.",
     r"``Be careful'' does not say what to do, so it does not make harm less likely.\newline "
     r'Prevent: let it cool first, or carry it with tongs, walking slowly.\newline '
     r'Respond: cool a burn under running water for 20 minutes; tell the teacher.'),
    (r'\task Choose three of the lab rules in your safety contract.',
     r'Answers will vary. For example:\newline '
     r'1. Tie back long hair: it could catch fire in a Bunsen flame.\newline '
     r'2. Wear safety glasses: chemicals or hot liquid could splash into your eyes.\newline '
     r'3. No eating or drinking in the lab: food could be contaminated with chemicals.'),
]

# ── Write-in table rows (vocabulary, Part C tables) and the glossary ──────────
LESSON_ROWS = [
    # Lesson 1 key vocabulary
    (r'& \textbf{Evidence}\label', [r'Observations and measurements that show whether an idea is supported or not.']),
    (r'& \textbf{Observation}\label', [r'Something you notice with your senses or measure.']),
    (r'& \textbf{Inference}\label', [r'An explanation of what you observed.']),
    (r'& \textbf{Investigable question}\label', [r'A question that can be tested by collecting evidence. It names what you change and what you measure.']),
    # Task 1.1 observation or inference
    (r'& The candle is getting shorter. &', ['O']),
    (r'& The wax is burning as fuel. &', ['I']),
    (r'& The air above the flame feels hot. &', ['O']),
    (r'& The flame needs air to keep burning. &', ['I']),
    # Task 1.3 testable?
    (r'& Which colour is the prettiest? &', [CROSS]),
    (r'& How does the length of a pendulum affect its swing time? &', [TICK]),
    (r'& Is football better than netball? &', [CROSS]),
    (r'& Does warm water dissolve sugar faster than cold water? &', [TICK]),
    # Lesson 4 key vocabulary
    (r'& \textbf{Independent variable}\label', [r'The variable you change.']),
    (r'& \textbf{Dependent variable}\label', [r'The variable you measure.']),
    (r'& \textbf{Controlled variable}\label', [r'A variable you keep the same, so the test is fair.']),
    (r'& \textbf{Fair test}\label', [r'Only one variable is changed; all the others are kept the same.']),
    (r'& \textbf{Conclusion}\label', [r'What the results show, and whether they support the hypothesis.']),
    # Task 4.1 order of steps
    (r'& Results --- record measurements in a table &', ['4']),
    (r'& Question --- decide what to find out &', ['1']),
    (r'& Conclusion --- say what the results show &', ['5']),
    (r'& Method --- write the steps to follow &', ['3']),
    (r'& Hypothesis --- predict what will happen &', ['2']),
    # Task 4.2 variables
    (r'& How does the amount of light affect plant growth? &',
     [r'Amount of light', r'Plant growth (height)', r'Amount of water; type of plant']),
    (r'& How does the mass of a ball affect how high it bounces? &',
     [r'Mass of the ball', r'Bounce height', r'Drop height; type of floor']),
    (r'& Does the type of surface change how far a marble rolls? &',
     [r'Type of surface', r'Distance rolled', r'Same marble; same ramp height']),
    # Lesson 5 key vocabulary
    (r'& \textbf{Risk}\label', [r'The chance that a hazard actually causes harm, and how bad the harm would be.']),
    (r'& \textbf{Prevention}\label', [r'Actions or equipment that make harm less likely.']),
    (r'& \textbf{Risk assessment}\label', [r'A plan listing each risk, how to prevent it and how to respond.']),
    (r'& \textbf{Hazard symbol}\label', [r'A red-bordered diamond on a label that warns of a danger.']),
    (r'& \textbf{PPE}\label', [r'Personal protective equipment, e.g. safety glasses, gloves and a lab coat.']),
    # Task 5.2 risk assessment
    (r'& Burns from the hot evaporating basin &',
     [r'Use tongs; let it cool before touching', r'Cool under running water; tell teacher']),
    (r'& Hot salt solution spits into eyes &',
     [r'Wear safety glasses; stand back', r'Rinse eyes with water; tell teacher']),
    (r'& Gas escapes from the tap &',
     [r'Check hose; turn tap off after use', r'Turn gas off; no flames; tell teacher']),
    # Glossary: in my own words
    (r'& Conclusion & \pageref', [r'What the results show']),
    (r'& Controlled variable & \pageref', [r'What you keep the same']),
    (r'& Dependent variable & \pageref', [r'What you measure']),
    (r'& Evidence & \pageref', [r'Facts that test an idea']),
    (r'& Fair test & \pageref', [r'Only one thing is changed']),
    (r'& Hazard & \pageref', [r'Anything that could cause harm']),
    (r'& Hazard symbol & \pageref', [r'A warning sign on a container']),
    (r'& Hypothesis & \pageref', [r'A prediction you can test']),
    (r'& Independent variable & \pageref', [r'What you change']),
    (r'& Inference & \pageref', [r'An explanation of what you see']),
    (r'& Investigable question & \pageref', [r'A question that can be tested']),
    (r'& Observation & \pageref', [r'What you notice or measure']),
    (r'& PPE & \pageref', [r'Safety glasses, gloves, lab coat']),
    (r'& Prevention & \pageref', [r'Actions that make harm less likely']),
    (r'& Risk & \pageref', [r'The chance a hazard hurts someone']),
    (r'& Risk assessment & \pageref', [r'A plan to prevent and respond']),
    (r'& Science & \pageref', [r'Testing ideas against evidence']),
]

LESSON_BLANK_ROWS = [
    # We do 5.3 risk assessment for Experiment 3 (burns is the worked scaffold row);
    # answers match Experiment 3's own risk table (solutions-exp.py, Task 3.5)
    (r'In Experiment 3 you will heat', 1, ['ans', 'ans', 'ans'], [
        [r'Hair or clothing catches the Bunsen flame', r'Tie hair back, tuck in sleeves; use the safety flame when not heating', r'Stop, drop and roll, or use the fire blanket; tell the teacher'],
        [r'Gas escapes from the tap', r'Check the tube for cracks and push it on firmly; turn the tap off when finished', r'Turn the gas off, no flames, tell the teacher'],
        [r'The glass thermometer breaks', r"Keep it held in the clamp; don't stir with it", r"Don't touch the glass; tell the teacher; broken-glass bin"],
    ]),
    # Task 5.1 spot the hazards (the bag is the worked scaffold row)
    (r'\task Spot the hazards.', 1, ['ans', 'ans'], [
        [r'Long hair hanging loose', r'Tie it back so it cannot catch in the flame.'],
        [r'Safety glasses pushed up on their head', r'Wear them over the eyes the whole time.'],
        [r'Bunsen burner left on with nobody using it', r'Turn the gas off when it is not being used.'],
        [r'Broken test tube in the paper bin', r'Tell the teacher; put it in the broken-glass bin.'],
    ]),
]


# ══════════════════════════════════════════════════════════════════════════════
#  ADVANCED SCIENCE SKILLS (Topics 1-3)
# ══════════════════════════════════════════════════════════════════════════════
ADV_BOXES = [
    # Topic 1 — How Science Changes Its Mind.  Part A: Too Good to Be True
    (r'\rcq{What does it mean to replicate an experiment?}',
     r'To repeat it and get the same result.'),
    (r'\rcq{How did replication settle the cold fusion claim?}',
     r'Labs everywhere repeated it, but almost none got the same result, so it was judged a mistake.'),
    (r'\rcq{Why was the ulcer idea eventually accepted, even though many doubted it at first?}',
     r"Other researchers replicated Marshall and Warren's findings, so the evidence became strong."),
    (r'\rcq{What is the difference between a correlation and a cause?}',
     r'A correlation is two things that tend to happen together. A cause is when one thing makes the other happen.'),
    # Topic 1 Part B
    (r'Use the five questions to judge the claim. What else would you want to know?',
     r'Fairly strong: a university (no obvious gain), measured test scores, a large sample (4000) and a comparison group of non-users.\newline '
     r'Want to know: were the groups alike? Keen students may choose to use the app, a third factor. Has anyone replicated it?'),
    (r'Explain why, and name the third factor.',
     r'Older students have bigger feet, and they have also had more years to learn spelling. The third factor is age: it causes both.'),
    # Topic 1 Part C
    (r'\task Most doctors did not accept Marshall and Warren',
     r'An accepted idea is backed by lots of evidence, and one new result could be a mistake (like cold fusion). '
     r'But when new evidence is replicated, scientists must change their minds, or wrong ideas would never be fixed (like the cause of ulcers).'),
    (r'\task A website says that wearing a copper bracelet cures sore joints.',
     r'Take a large group of people with sore joints. Give half a copper bracelet and half a look-alike that is not copper, without telling them which. '
     r'Measure their pain the same way in both groups for several weeks and compare. Repeat the test.'),
    # Topic 1 Part D
    (r'\task A company has a new cream it says eases sore muscles. Design a fair trial.',
     r'Find a large group with sore muscles and split them at random into two groups. One group gets the new cream; the other gets a placebo cream that looks and smells the same. '
     r'Both use the same amount, the same way, for the same time, and soreness is scored (e.g. 1 to 10) before and after.\newline '
     r'Placebo: people often feel better just because they think they are being treated, so the placebo group shows how much of the effect is really the cream.\newline '
     r'Blind: if people knew which cream they had, their expectations could change how sore they say they are.\newline '
     r'Double blind: researchers who know might, without meaning to, judge or encourage the two groups differently.'),

    # Topic 2 — Designing Better Experiments.  Part A: Once Is Never Enough
    (r'\rcq{Why do repeated trials give slightly different results?}',
     r'No two drops are exactly the same: reaction time, draughts and the angle of release all vary.'),
    (r'\rcq{Why does taking a mean give a better answer than one trial?}',
     r'Random errors in one direction tend to cancel errors in the other.'),
    (r'\rcq{What should a scientist do about an outlier?}',
     r'Look for a reason. If it was a mistake, leave it out of the mean and say so.'),
    (r'\rcq{Explain how scales can be precise but not accurate.}',
     r'Their readings agree with each other (precise), but they are all 50\,g too heavy, so not close to the true value.'),
    # Topic 2 Part B
    (r'Identify the outlier, suggest a reason for it, and calculate the mean without it.',
     r'Outlier: 29\,cm (far from the others).\newline '
     r'Reason: e.g. the ball was dropped from lower down, or the height was read wrongly.\newline '
     r'Mean $= (42 + 44 + 43) \div 3 = 129 \div 3 = \mathbf{43\ cm}$'),
    (r'Describe each as accurate or not, and precise or not. Which would you trust least, and why?',
     r'C: accurate (its readings average 100.0\,\textdegree C) but not precise (they spread over 4.5\,\textdegree C).\newline '
     r'D: not accurate (about 94\,\textdegree C) and not precise (spread over 6\,\textdegree C).\newline '
     r'Trust D least: its readings are both wrong and inconsistent.'),
    # Topic 2 Part C
    (r'\task Sam tests two paper helicopters.',
     r'He changed two variables at once (blade length and paper thickness), so he cannot tell which one made it fall more slowly. '
     r'Fix: use the same paper and change only the blade length, keeping everything else the same; repeat each drop and take the mean.'),
    (r"\task Mia's results did not support a classmate's hypothesis.",
     r'Testing it still gave real evidence. It rules out one idea, so scientists can move on to a better hypothesis. '
     r'Finding out an idea is wrong is how science learns.'),
    # Topic 2 Part D
    (r'\task A student tests whether fertiliser makes bean plants grow taller.',
     r'1. The plants got different light (sunny or shady): keep both in the same place.\newline '
     r"2. Watering ``when they look dry'' is not controlled: give both the same volume of water on the same days.\newline "
     r'3. Only one plant each, measured once: use several plants in each group and take the mean.\newline '
     r'4. The ruler starts 5\,mm from the end, so every reading is 5\,mm out (a systematic error): measure from the zero mark, or take 5\,mm off.\newline '
     r'Also: measure the heights at the start, and grow them for longer than a week.'),

    # Topic 3 — Measuring and Controlling Risk.  Part A: How Safety Officers Think
    (r'\rcq{What two questions does a safety officer ask to judge a risk?}',
     r'What is the likelihood that someone is harmed? What is the consequence: how serious would the harm be?'),
    (r'\rcq{Why is removing a hazard better than wearing gloves?}',
     r'With the hazard gone it cannot hurt anyone. Gloves only protect the wearer, and only if worn properly.'),
    (r'\rcq{Why are rules and signs lower on the hierarchy than a guard on a machine?}',
     r'Rules and signs only work if people follow them. A guard keeps people away from the hazard even if they forget.'),
    (r'\rcq{What is residual risk?}',
     r'The risk that is left after the controls are in place.'),
    # Topic 3 Part B
    (r'Rate the risk before and after controls, and name the controls you would use.',
     r'Before: possible (2) $\times$ moderate (2) $=$ 4, medium.\newline '
     r'Controls: cut on a board, away from your fingers; hold the flower with forceps; carry the scalpel with the blade down.\newline '
     r'After: unlikely (1) $\times$ moderate (2) $=$ 2, low.'),
    (r'Suggest one control from each of three different levels of the hierarchy, and say which you think would work best.',
     r'Eliminate: throw out every chipped beaker.\newline '
     r'Substitute: use plastic beakers when nothing is heated.\newline '
     r'Administrative: check beakers and report any chips.\newline '
     r'Best: throwing them out, as it removes the hazard.'),
    # Topic 3 Part C
    (r"\task A teacher says: ``We cannot remove every hazard from a lab",
     r'Some hazards, like boiling water, are needed for the experiment, so they cannot be removed. '
     r'But controls make harm unlikely: a beaker on a tripod and gauze, standing up, and letting the water cool before moving it take the risk from medium (4) to low (2).'),
    (r'\task Some chemicals are only used by teachers, in a fume cupboard.',
     r'They give off harmful or flammable fumes that could be breathed in, so they need training to use safely. '
     r'A fume cupboard is an engineering control: it draws gases and vapours away from people.'),
]

ADV_ROWS = [
    # Topic 1 key vocabulary
    (r'& \textbf{Replicate}\label', [r'To repeat an experiment and get the same result.']),
    (r'& \textbf{Correlation}\label', [r'When two things tend to happen together.']),
    (r'& \textbf{Cause}\label', [r'When one thing makes another thing happen.']),
    (r'& \textbf{Placebo}\label', [r'A fake treatment that looks the same as the real one but has no active ingredient.']),
    (r'& \textbf{Blind trial}\label', [r'Nobody taking part knows if they have the real treatment or the placebo.']),
    # Topic 2 key vocabulary
    (r'& \textbf{Mean}\label', [r'The average: add the results and divide by how many there are.']),
    (r'& \textbf{Outlier}\label', [r'A result that does not fit the pattern of the others.']),
    (r'& \textbf{Accurate}\label', [r'Close to the true value.']),
    (r'& \textbf{Precise}\label', [r'Close to each other: repeated measurements agree.']),
    (r'& \textbf{Reliable}\label', [r'Giving much the same results when the experiment is repeated.']),
    # Topic 3 key vocabulary
    (r'& \textbf{Consequence}\label', [r'How serious the harm would be.']),
    (r'& \textbf{Risk matrix}\label', [r'A table that combines likelihood and consequence into one risk rating.']),
    (r'& \textbf{Hierarchy of controls}\label', [r'A ranking of ways to reduce risk, from removing the hazard (best) to PPE (least).']),
    (r'& \textbf{Residual risk}\label', [r'The risk that is left after the controls are in place.']),
    # Glossary: in my own words
    (r'  Accurate & \pageref', [r'Close to the true value']),
    (r'  Blind trial & \pageref', [r"People don't know which they got"]),
    (r'  Cause & \pageref', [r'One thing makes another happen']),
    (r'  Consequence & \pageref', [r'How bad the harm would be']),
    (r'  Correlation & \pageref', [r'Two things happen together']),
    (r'  Hierarchy of controls & \pageref', [r'Ways to cut risk, best to worst']),
    (r'  Likelihood & \pageref', [r'How likely harm is']),
    (r'  Mean & \pageref', [r'The average of the results']),
    (r'  Outlier & \pageref', [r"A result that doesn't fit"]),
    (r'  Peer review & \pageref', [r'Other experts check the work']),
    (r'  Placebo & \pageref', [r'A fake treatment']),
    (r'  Precise & \pageref', [r'Results close to each other']),
    (r'  Reliable & \pageref', [r'Same results when repeated']),
    (r'  Replicate & \pageref', [r'Repeat and get the same result']),
    (r'  Residual risk & \pageref', [r'Risk left after controls']),
    (r'  Risk matrix & \pageref', [r'A table that rates a risk']),
    (r'  Trial & \pageref', [r'One run of an experiment']),
]

ADV_BLANK_ROWS = [
    # Topic 3 Part D: risk assessment for heating salt water to dryness (no S column;
    # each row's writing room is \\[12mm], so the answers hang from the first line)
    (r'\task Write a full risk assessment for heating salt water to dryness', 0,
     ['anstop', 'anstopc', 'anstop', 'anstopc'], [
        [r'Burns from the hot basin and tripod', r'2$\times$2 $=$ 4\newline medium',
         r'Let it cool before moving; use tongs (administrative); heatproof mat (engineering)', r'1$\times$2 $=$ 2\newline low'],
        [r'Hot salt spitting into eyes', r'2$\times$2 $=$ 4\newline medium',
         r'Stop heating as crystals form (administrative); safety glasses (PPE)', r'1$\times$2 $=$ 2\newline low'],
        [r'Hair or sleeve catching fire', r'2$\times$3 $=$ 6\newline high',
         r'Tie hair back; use the safety flame when not heating (administrative)', r'1$\times$3 $=$ 3\newline medium'],
    ]),
]

BOOKS = {
    'lesson': dict(
        student='Science_Skills_Lesson_Booklet_Yr7_A5',
        boxes=LESSON_BOXES, rows=LESSON_ROWS, blank_rows=LESSON_BLANK_ROWS,
        labels=[
            (r'pdftitle={Science Skills and Safety — Lesson Booklet}',
             r'pdftitle={Science Skills and Safety — Lesson Booklet (Solutions)}'),
            (r'Lesson Booklet\\[-1pt]{\normalfont\headingfont\scriptsize Lessons 1, 4 and 5}',
             r'Lesson Booklet\\[-1pt]{\normalfont\headingfont\scriptsize Lessons 1, 4 and 5}\\[1pt]\textcolor{AnsRed}{Solutions}'),
            (r'{\headingfont\large Lesson Booklet \textbullet\ Year 7}',
             r'{\headingfont\large Lesson Booklet \textbullet\ Year 7 \textbullet\ \textcolor{AnsRed}{Solutions}}'),
        ]),
    'advanced': dict(
        student='Advanced_Science_Skills_Yr7_A5',
        boxes=ADV_BOXES, rows=ADV_ROWS, blank_rows=ADV_BLANK_ROWS,
        labels=[
            (r'pdftitle={Advanced Science Skills}', r'pdftitle={Advanced Science Skills (Solutions)}'),
            (r'Advanced Science Skills\\[-1pt]{\normalfont\headingfont\scriptsize Topics 1--3}',
             r'Advanced Science Skills\\[-1pt]{\normalfont\headingfont\scriptsize Topics 1--3}\\[1pt]\textcolor{AnsRed}{Solutions}'),
            (r'{\headingfont\bfseries\fontsize{22}{26}\selectfont Advanced Science Skills}',
             r'{\headingfont\bfseries\fontsize{22}{26}\selectfont Advanced Science Skills\hfill{\normalfont\headingfont\large\textcolor{AnsRed}{Solutions}}}'),
        ]),
}

# ── Preamble added to the student copy ────────────────────────────────────────
PREAMBLE = r"""
% ══════════════════════════════════════════════════════════════════════════════
%  SOLUTIONS COPY (added by make_solutions_a5.py): answers in plain red, written
%  on the ruled lines of each box; same boxes, same pages as the student copy.
% ══════════════════════════════════════════════════════════════════════════════
\definecolor{AnsRed}{HTML}{D0021B}
% (no inner group: a table cell is its own group, so the no-hyphenation setting
% reaches the end of the cell's paragraph)
\newcommand{\ans}[1]{\leavevmode\hyphenpenalty10000 \exhyphenpenalty10000 \color{AnsRed}\upshape #1}
% a cell answer that hangs down from the row's first line and adds no height to the
% row (for rows whose writing room comes from \\[..], which is small: four short
% lines of \scriptsize fit); \anstopc is centred
\newcommand{\anstop}[1]{\leavevmode\smash{\parbox[t]{\linewidth}{\RaggedRight\hyphenpenalty10000 \exhyphenpenalty10000 \scriptsize\color{AnsRed}\upshape #1}}}
\newcommand{\anstopc}[1]{\leavevmode\smash{\parbox[t]{\linewidth}{\Centering\hyphenpenalty10000 \exhyphenpenalty10000 \scriptsize\color{AnsRed}\upshape #1}}}
\makeatletter
\newcommand{\setans}[1]{\gdef\ans@next{#1}}
\newsavebox\ans@b
\newcount\ans@n
\newlength\ans@W
\newif\ifans@lines
\newif\ifans@plain
% set the answer in a \vtop (baseline = first line) at size #1 with leading #2
% (\color inside its own group, so its reset stays inside the box and the
% colour stack is balanced wherever the box is used)
\newcommand{\ans@set}[2]{\setbox\ans@b\vtop{\color@begingroup\hsize\ans@W \linewidth\hsize
  \parindent0pt \parskip0pt \RaggedRight \hyphenpenalty10000 \exhyphenpenalty10000 #1\baselineskip#2\relax
  \ifans@lines\lineskiplimit-\maxdimen\lineskip0pt\fi
  \leavevmode\color{AnsRed}\ans@text\par\color@endgroup}%
  \global\ans@n=\numexpr(\dimexpr\dp\ans@b-1.5pt\relax)/\dimexpr#2\relax+1\relax}
\renewcommand{\linedbox}[1]{%
  \abnext
  \setlength\lbH{\dimexpr\abh{#1}-2pt\relax}%
  \lbN=\numexpr(\dimexpr\lbH-6mm-\thirdrow/2\relax)/\thirdrow\relax
  \ifnum\lbN<1 \lbN=1 \fi
  \setlength\lbO{\dimexpr(\lbH-\lbN\thirdrow)/2\relax}%
  \ifx\ans@next\@undefined
    \PackageWarningNoLine{solutions}{ANSMISSING box \theabox\space on page \thepage}\def\ans@text{}%
  \else\let\ans@text\ans@next\global\let\ans@next\@undefined\fi
  \setlength\ans@W{\dimexpr\linewidth-2pt-8mm\relax}%
  \ifans@plain
    % space for working: no ruling, the answer set from the top-left corner
    \ans@linesfalse
    \ans@set{\normalsize}{\normalbaselineskip}%
    \ifdim\dimexpr\ht\ans@b+\dp\ans@b\relax>\dimexpr\lbH-5mm\relax
      \PackageWarningNoLine{solutions}{ANSOVERFLOW box \theabox\space on page \thepage}\fi
  \else
  \ans@linestrue
  \ans@set{\normalsize}{\thirdrow}%
  \ifnum\ans@n>\lbN \ans@set{\small}{\thirdrow}\fi
  \ifnum\ans@n>\lbN
    \ans@linesfalse
    \ans@set{\small}{13pt}%
    \ifdim\dimexpr\ht\ans@b+\dp\ans@b\relax>\dimexpr\lbH-4mm\relax \ans@set{\footnotesize}{11pt}\fi
    \ifdim\dimexpr\ht\ans@b+\dp\ans@b\relax>\dimexpr\lbH-2mm\relax
      \PackageWarningNoLine{solutions}{ANSOVERFLOW box \theabox\space on page \thepage}\fi
    \PackageWarningNoLine{solutions}{ANSCOMPACT box \theabox\space on page \thepage}%
  \fi\fi
  \begin{tcolorbox}[enhanced, breakable=false, arc=2mm, colback=Paper, colframe=Line,
    left=2mm, right=2mm, top=1mm, bottom=1mm, boxrule=1pt, height=\abh{#1},
    underlay={\ifans@lines\begin{tcbclipinterior}
      \foreach \i in {1,...,\the\lbN}{
        \draw[thirddot] ([xshift=3mm,yshift=-\lbO-(\i-1)*\thirdrow]interior.north west) -- ([xshift=-3mm,yshift=-\lbO-(\i-1)*\thirdrow]interior.north east);
        \draw[thirddot] ([xshift=3mm,yshift=-\lbO-(\i-1)*\thirdrow-\thirdrow/3]interior.north west) -- ([xshift=-3mm,yshift=-\lbO-(\i-1)*\thirdrow-\thirdrow/3]interior.north east);
        \draw[thirdsolid] ([xshift=3mm,yshift=-\lbO-(\i-1)*\thirdrow-2*\thirdrow/3]interior.north west) -- ([xshift=-3mm,yshift=-\lbO-(\i-1)*\thirdrow-2*\thirdrow/3]interior.north east);}
      \draw[thirddot] ([xshift=3mm,yshift=-\lbO-\lbN\thirdrow]interior.north west) -- ([xshift=-3mm,yshift=-\lbO-\lbN\thirdrow]interior.north east);
    \end{tcbclipinterior}\fi},
    overlay={\ifans@lines
        \node[anchor=base west, inner sep=0pt] at ([xshift=4mm,yshift=-\lbO-2*\thirdrow/3+0.7pt]interior.north west) {\usebox\ans@b};
      \else\ifans@plain
        \node[anchor=north west, inner sep=0pt] at ([xshift=4mm,yshift=-3mm]interior.north west) {\usebox\ans@b};
      \else
        \node[anchor=west, inner sep=0pt] at ([xshift=4mm]interior.west) {\usebox\ans@b};
      \fi\fi}]
  \end{tcolorbox}\ablog%
}
\let\answerbox\linedbox
\renewcommand{\workbox}[1]{\ans@plaintrue\linedbox{#1}\ans@plainfalse}
\makeatother
% "Solutions" in red on the inner side of every running head
\fancypagestyle{fancy}{\fancyhf{}%
  \renewcommand{\headrulewidth}{0.4pt}%
  \renewcommand{\headrule}{\hbox to\headwidth{\color{Ink}\leaders\hrule height \headrulewidth\hfill}}%
  \fancyhead[LE]{\headingfont\footnotesize \unitname}%
  \fancyhead[RO]{\headingfont\footnotesize\leftmark}%
  \fancyhead[RE,LO]{\headingfont\footnotesize\bfseries\textcolor{AnsRed}{Solutions}}%
  \fancyfoot[LE,RO]{\headingfont\footnotesize\thepage}}
\fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}%
  \fancyhead[RE,LO]{\headingfont\footnotesize\bfseries\textcolor{AnsRed}{Solutions}}%
  \fancyfoot[LE,RO]{\headingfont\footnotesize\thepage}}
\fancypagestyle{opener}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}%
  \fancyhead[RE,LO]{\headingfont\footnotesize\bfseries\textcolor{AnsRed}{Solutions}}%
  \fancyfoot[LE,RO]{\headingfont\footnotesize\thepage}}
\pagestyle{fancy}
"""


def one(s, sub, what):
    n = s.count(sub)
    if n != 1:
        sys.exit('make_solutions_a5: %s %r found %d times (want 1)' % (what, sub, n))
    return s.index(sub)


def fill_row(line, cells, where, first=1, wraps=None):
    """Fill the empty cells (from column `first`) of one table row, left to right."""
    head, sep, tail = line.partition('\\\\')
    parts = head.split('&')
    blanks = [i for i in range(first, len(parts)) if parts[i].strip() == '']
    if len(blanks) != len(cells):
        sys.exit('make_solutions_a5: %s: %d empty cells, %d answers\n  %s' % (where, len(blanks), len(cells), line))
    for i, c in zip(blanks, cells):
        parts[i] = ' \\%s{%s} ' % ((wraps[i - first] if wraps else 'ans'), c)
    return '&'.join(parts) + sep + tail


def build_tex(book):
    B = BOOKS[book]
    student, out = B['student'], B['student'] + '_Solutions'
    src = open(os.path.join(HERE, student + '.tex'), encoding='utf-8').read()
    m = re.search(r'(?m)^\\begin\{document\}', src)
    pre, body = src[:m.start()], src[m.start():]

    # page fill: read the student layout; the .abp it writes is this copy's own
    old = r'\InputIfFileExists{\jobname.abx}{}{}'
    one(pre, old, 'page-fill input')
    pre = pre.replace(old, r'\InputIfFileExists{%s.abx}{}{}' % student)
    # "Solutions" on the cover, the inside cover and in the PDF title
    for old, new in B['labels']:
        where = 'pre' if old.startswith('pdftitle') else 'body'
        if where == 'pre':
            one(pre, old, 'label'); pre = pre.replace(old, new)
        else:
            one(body, old, 'label'); body = body.replace(old, new)
    pre += PREAMBLE

    # writing boxes: insert \setans{...} before the box each anchor leads to
    inserts = []
    for anchor, answer in B['boxes']:
        a = one(body, anchor, 'box anchor')
        nxt = [i for i in (body.find('\\answerbox{', a), body.find('\\workbox{', a), body.find('\\rcq{', a)) if i >= 0]
        b = min(nxt)
        if anchor.startswith('\\rcq{') and b != a:
            sys.exit('make_solutions_a5: rcq anchor is not a box start: %r' % anchor)
        inserts.append((b, '\\setans{%s}' % answer))
    if len({b for b, _ in inserts}) != len(inserts):
        sys.exit('make_solutions_a5: two answers point at the same box')
    for b, t in sorted(inserts, reverse=True):
        body = body[:b] + t + body[b:]

    # write-in table rows and the glossary
    lines = body.split('\n')
    for anchor, cells in B['rows']:
        hits = [k for k, l in enumerate(lines) if anchor in l]
        if len(hits) != 1:
            sys.exit('make_solutions_a5: row anchor %r found %d times' % (anchor, len(hits)))
        lines[hits[0]] = fill_row(lines[hits[0]], cells, anchor)
    body = '\n'.join(lines)
    for anchor, first, wraps, rows in B['blank_rows']:
        a = one(body, anchor, 'table anchor')
        e = body.index('\\end{tabular}', a)
        tab = body[a:e].split('\n')
        k = 0
        for j, l in enumerate(tab):
            if '&' in l and re.search(r'\\\\(\[[^]]*\])?\s*\\hline\s*$', l) \
                    and all(c.strip() == '' for c in l.partition('\\\\')[0].split('&')):
                if k >= len(rows):
                    sys.exit('make_solutions_a5: more blank rows than answers after %r' % anchor)
                tab[j] = fill_row(l, rows[k], anchor, first, wraps); k += 1
        if k != len(rows):
            sys.exit('make_solutions_a5: %d blank rows, %d answers after %r' % (k, len(rows), anchor))
        body = body[:a] + '\n'.join(tab) + body[e:]

    # nothing left empty: every box has an answer, no blank table cell remains
    nbox = len(re.findall(r'\\answerbox\{|\\workbox\{|\\rcq\{', body))
    nset = body.count('\\setans{')
    if nbox != nset:
        sys.exit('make_solutions_a5: %d writing boxes, %d answers' % (nbox, nset))
    for l in body.split('\n'):
        # (the contents table, with its links, has deliberate blanks)
        if '&' in l and re.search(r'\\\\(\[[^]]*\])?\s*\\hline\s*$', l) and '\\hd' not in l and '\\hyperlink' not in l:
            cells = l.partition('\\\\')[0].split('&')
            if any(c.strip() == '' for c in cells[1:]):
                sys.exit('make_solutions_a5: empty table cell left:\n  ' + l)
    open(os.path.join(HERE, out + '.tex'), 'w', encoding='utf-8').write(pre + body)
    return nbox, len(B['rows']) + sum(len(r) for *_, r in B['blank_rows'])


def build_pdf(book):
    student = BOOKS[book]['student']
    out = student + '_Solutions'
    os.chdir(HERE)
    for _ in range(3):
        r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', out + '.tex'],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode:
            sys.exit('xelatex failed, see ' + out + '.log')
    log = open(out + '.log', encoding='utf-8', errors='replace').read()
    for tag in ('ANSMISSING', 'ANSOVERFLOW'):
        if tag in log:
            sys.exit('make_solutions_a5: %s in %s.log' % (tag, out))
    compact = re.findall(r'ANSCOMPACT box (\d+) on page (\d+)', log)
    # same layout as the student copy: every box on the same page
    if os.path.exists(student + '.abp'):
        a = open(student + '.abp').read().split('\n')
        b = open(out + '.abp').read().split('\n')
        if a != b:
            sys.exit('make_solutions_a5: a box is on a different page from the student copy (compare the .abp files)')
    return compact


if __name__ == '__main__':
    books = sys.argv[1:] or list(BOOKS)
    for book in books:
        if book not in BOOKS:
            sys.exit('make_solutions_a5: unknown book %r (choose from %s)' % (book, ', '.join(BOOKS)))
    for book in books:
        nbox, nrows = build_tex(book)
        compact = build_pdf(book)
        print('wrote %s_Solutions.pdf - %d boxes, %d table rows answered' % (BOOKS[book]['student'], nbox, nrows))
        if compact:
            print('  set compactly (too long for the ruled lines):', ', '.join('box %s p.%s' % c for c in sorted(set(compact), key=lambda c: int(c[0]))))
