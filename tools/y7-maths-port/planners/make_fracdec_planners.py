#!/usr/bin/env python3
"""Write the Fractions & Percentages and Decimals & Percentages unit plans (Dec 2026):

  year7-mathematics/fractions/planner-data.json, planner-ace-data.json   17 lessons each
  year7-mathematics/decimals/planner-data.json,  planner-ace-data.json   14 lessons each

Standard plans follow George's Units 1-5 planner (Unit 5 sections); ACE plans take the
at-level decks faster and weave in AL1-AL5 of each unit. Dated to the 2027 course outline.
Then: node tools/build-planners.js fractions ; node tools/build-planners.js decimals
Run from the repo root.
"""
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
VC = open(os.path.join(ROOT, 'assets', 'js', 'vc2-curriculum.js'), encoding='utf-8').read()
def desc(c): return re.search(r'"code":\s*"%s",\s*"text":\s*"([^"]+)"' % c, VC).group(1)

STD_REVIEW = 'Warm-up on mini-whiteboards; hinge question before the We Do; exit ticket'
def deck(href, label): return '[%s](%s) slides' % (label, href)
def tbk(ex, pg): return 'Cambridge Essential Mathematics 7, **Exercise %s** from p. %d (Mild / Medium / Spicy on the deck’s You Do slide)' % (ex, pg)
def pages(book, label):
    def f(a, b): return '[%s pp. %d–%d](%s#page=%d)' % (label, a, b, book, a)
    return f

def lesson(codes, title, li, sc, explicit, guided, review=None, **kw):
    d = dict(title=title, codes=codes, li=li, sc=sc, explicit=explicit, guided=guided, review=review or [STD_REVIEW]); d.update(kw); return d

def al(code, href, title, codes, li, sc, ab_pages, ab):
    return dict(title=title, above=True, codes=codes, li=li, sc=sc, explicit=[deck(href, '%s · %s' % (code, title))],
                guided=[ab(*ab_pages) + ': worked examples, then Fluency 1–8, Problem solving 9–12, Reasoning 13–15'],
                review=[STD_REVIEW, 'Booklet practice checked against the teacher copy'])

def merge(title, items, li, sc, extra_guided=None):
    codes = []
    for l in items:
        codes += [c for c in l['codes'] if c not in codes]
    return dict(title=title, codes=codes, li=li, sc=sc, explicit=[x for l in items for x in l['explicit']],
                guided=[x for l in items for x in l['guided'][:2]] + (extra_guided or []), review=[STD_REVIEW])

def number(ls, weeks, weeklist):
    assert len(ls) == len(weeklist), (len(ls), len(weeklist))
    out = []
    for i, (l, wk) in enumerate(zip(ls, weeklist), 1):
        l = dict(l); l['n'] = str(i); l['wk'] = weeks[wk]; out.append(l)
    return out

def write(folder, std, ace):
    out = os.path.join(ROOT, 'year7-mathematics', folder)
    for name, data in (('planner-data.json', std), ('planner-ace-data.json', ace)):
        with open(os.path.join(out, name), 'w', encoding='utf-8', newline='\n') as f:
            json.dump(data, f, ensure_ascii=False, indent=1); f.write('\n')
        print(folder, name, len(data['lessons']), 'lessons')

ACH = ('Students use all 4 operations in calculations involving positive fractions and decimals, choosing efficient mental and written calculation strategies. '
       'Students choose between equivalent representations of rational numbers and percentages to assist in calculations and make simple estimates to judge the reasonableness of results. '
       'They use mathematical modelling to solve practical problems involving rational numbers, percentages and ratios in spatial, financial and other applied contexts, justifying choices of representation.')
DIFF = ['Every worked example is revealed one step at a time; the workbook repeats each I Do with We Do working space.',
        'Textbook levels Mild / Medium / Spicy on each You Do slide: start at Mild and push up.',
        'Fraction walls, number lines and bar models for students who need a picture; calculators for checking, not for the method.']

# ====================================================================== FRACTIONS
F_WB = '../booklet/Fractions_and_Percentages_Workbook_Yr7.pdf'
F_AB = '../booklet/Fractions_and_Percentages_Above_Level_Yr7.pdf'
fwb, fab = pages(F_WB, 'Workbook'), pages(F_AB, 'Above-level workbook')
FAT = ['VC2M7N03', 'VC2M7N05', 'VC2M7N06', 'VC2M7N07']
FABOVE = ['VC2M8N04', 'VC2M8N05', 'VC2M8N06', 'VC2M8A03']

FL = {
 '3A': lesson(['VC2M7N03'], 'Introduction to fractions',
   ['Name the **numerator** and **denominator** of a fraction.', 'Explain that a fraction is a **division**: \\(\\dfrac{3}{4}\\) = 3 ÷ 4.', 'Reduce a fraction to simplest form using the **HCF**.'],
   ['I can say what 5/8 means with a diagram and write 6/8 in simplest form.'],
   [deck('3A_Introduction_to_Fractions_Slides.html', '3A · Introduction to fractions')],
   [fwb(4, 9), tbk('3A', 147), 'Desmos activity: *What Fraction Am I?*', 'Mathspace 5.01; Topic 05 · Simplifying fractions']),
 '3B1': lesson(['VC2M7N03'], 'Simplifying fractions',
   ['Find the common factors of a numerator and denominator.', 'Use the **HCF** to simplify in one step, and check a fraction is in simplest form.'],
   ['I can simplify 36/48 by dividing by the HCF 12.'],
   [deck('3B1_Simplifying_Fractions_Slides.html', '3B · Simplifying fractions')],
   [fwb(10, 15), tbk('3B', 154), 'Simplifying fractions codebreaker; extending: simplifying fractions with algebra', 'Mathspace 5.03']),
 '3B2': lesson(['VC2M7N03'], 'Equivalent fractions',
   ['Recognise **equivalent fractions** from diagrams and numbers.', 'Write equivalent fractions and find a missing numerator or denominator.'],
   ['I can write three fractions equal to 1/2 and find the missing number in 3/4 = ?/16.'],
   [deck('3B2_Equivalent_Fractions_Slides.html', '3B · Equivalent fractions')],
   [fwb(16, 21), tbk('3B', 154), 'Equivalent fractions PowerPoint; Equivalent Fractions Match 3; equivalent fractions shading', 'Extending: equivalent fractions worksheet']),
 '3C': lesson(['VC2M7N03'], 'Mixed numerals & improper fractions',
   ['Convert a **mixed numeral** to an **improper fraction**, and back.', 'Write improper fractions as mixed numerals in simplest form.'],
   ['I can write 2 3/4 as 11/4 and 17/5 as 3 2/5.'],
   [deck('3C_Mixed_Numerals_and_Improper_Fractions_Slides.html', '3C · Mixed numerals & improper fractions')],
   [fwb(22, 28), tbk('3C', 161), 'Improper fractions and mixed numbers activity; extending: mixed number magic squares']),
 '3D': lesson(['VC2M7N03'], 'Ordering fractions',
   ['Write fractions with a **common denominator** to compare them.', 'Order mixed, improper and proper fractions, using <, = and >.'],
   ['I can order 1/2, 3/4 and 5/8 using eighths.'],
   [deck('3D_Ordering_Fractions_Slides.html', '3D · Ordering fractions')],
   [fwb(29, 35), tbk('3D', 166), 'Improper fractions and mixed numbers activity (ordering); extending: mixed number magic squares']),
 '3E1': lesson(['VC2M7N06'], 'Adding fractions with the same denominator',
   ['Add fractions with the **same denominator** by adding the numerators.', 'Write answers greater than 1 as mixed numerals in simplest form.'],
   ['I can add 3/5 + 4/5 = 1 2/5 and add mixed numerals such as 1 3/8 + 2 4/8.'],
   [deck('3E1_Adding_Fractions_with_the_Same_Denominator_Slides.html', '3E · Adding fractions with the same denominator')],
   [fwb(36, 42), tbk('3E', 172), 'Adding and subtracting fractions (differentiated); extending: adding fractions in the blanks', 'Mathspace 5.04; Topic 05 · Adding and subtracting fractions with the same denominators']),
 '3E2': lesson(['VC2M7N06'], 'Adding fractions in context',
   ['Solve **word problems** with fractions with the same denominator.', 'Find a missing fraction in an addition; add mixed numerals in context.'],
   ['I can find the total of two fractions in a recipe, and solve 2/9 + ? = 7/9.'],
   [deck('3E2_Adding_Fractions_in_Context_Slides.html', '3E · Adding fractions in context')],
   [fwb(43, 49), tbk('3E', 172) + ' — Problem-solving rows', 'Extending: adding and subtracting using fractions']),
 '3F1': lesson(['VC2M7N06'], 'Adding fractions with different denominators',
   ['Find a **common denominator** and rewrite both fractions.', 'Add, simplify, and write the answer as a mixed numeral when needed.'],
   ['I can add 1/2 + 1/3 and 2/3 + 1/4 using a common denominator.'],
   [deck('3F1_Adding_Fractions_with_Different_Denominators_Slides.html', '3F · Adding fractions with different denominators')],
   [fwb(50, 56), tbk('3F', 178), 'Adding fractions fill in the blanks; extending: fraction addition and subtraction pyramids', 'Mathspace 5.04']),
 '3F2': lesson(['VC2M7N06'], 'Subtracting fractions',
   ['Subtract fractions with **different denominators**.', 'Subtract mixed numerals, **borrowing** a whole when needed.'],
   ['I can work out 5/6 − 1/4 = 7/12 and 3 1/4 − 1 3/4 by borrowing.'],
   [deck('3F2_Subtracting_Fractions_Slides.html', '3F · Subtracting fractions')],
   [fwb(57, 63), tbk('3F', 178), 'Desmos *Adding Fraction Challenge*; Desmos *Adding and Subtracting Fractions*']),
 '3G1': lesson(['VC2M7N05', 'VC2M7N06'], 'Multiplying fractions',
   ['Multiply two fractions: tops × tops, bottoms × bottoms.', 'Multiply a fraction by a whole number; **cancel** common factors first.'],
   ['I can work out 2/3 × 4/5 = 8/15 and 3/8 × 4/9 = 1/6 by cancelling.'],
   [deck('3G1_Multiplying_Fractions_Slides.html', '3G · Multiplying fractions')],
   [fwb(64, 71), tbk('3G', 184), 'Fractions of amounts starter; supporting: fractions of whole numbers worksheet; extending: multiplying fractions starter', 'Mathspace 5.05, 5.06']),
 '3G2': lesson(['VC2M7N05', 'VC2M7N06'], 'Multiplying mixed numerals & fractions of amounts',
   ['Multiply mixed numerals by converting to improper fractions first.', 'Find a fraction of an amount in a worded problem.'],
   ['I can work out 2 1/2 × 3/5 = 1 1/2 and find 3/8 of 24.'],
   [deck('3G2_Multiplying_Mixed_Numerals_and_Amounts_Slides.html', '3G · Multiplying mixed numerals & amounts')],
   [fwb(72, 78), tbk('3G', 184) + ' — Problem-solving rows', 'Mathspace 5.05, 5.06']),
 '3H': lesson(['VC2M7N05', 'VC2M7N06'], 'Dividing fractions',
   ['Find the **reciprocal** of a fraction or whole number.', 'Divide by a whole number and by a fraction using reciprocals.'],
   ['I can work out 3/4 ÷ 2 = 3/8 and 2/3 ÷ 4/9 = 1 1/2.'],
   [deck('3H_Dividing_Fractions_Slides.html', '3H · Dividing fractions')],
   [fwb(79, 85), tbk('3H', 192), 'Dividing fractions worksheet; extending: dividing fractions starter', 'CAT 3 skills checklist', 'Mathspace 5.07']),
 '3I': lesson(['VC2M7N03', 'VC2M7N07'], 'Fractions & percentages',
   ['Convert a fraction to a **percentage** using an equivalent fraction out of 100.', 'Convert a percentage to a fraction in simplest form; use benchmarks.'],
   ['I can write 45% as 9/20, 3/5 as 60% and 3/8 as 37.5%.'],
   [deck('3I_Fractions_and_Percentages_Slides.html', '3I · Fractions & percentages')],
   [fwb(86, 91), tbk('3I', 197), 'Mathspace 7.01']),
 '3J': lesson(['VC2M7N07'], 'Finding a percentage of a number',
   ['Find a percentage of a number from 1%, 10% or 50%.', 'Solve worded problems such as **discounts**, and check the answer is reasonable.'],
   ['I can find 35% of 60 = 21 and the price of a $120 jacket with 25% off.'],
   [deck('3J_Finding_a_Percentage_of_a_Number_Slides.html', '3J · Finding a percentage of a number')],
   [fwb(92, 97), tbk('3J', 201), 'Mathspace 7.03, 7.04']),
 'REV': lesson(FAT, 'Fractions review',
   ['Review every Fractions lesson: equivalence, the four operations, and fractions and percentages.'],
   ['I can answer the Fractions review questions and fix my own errors from the answers.'],
   ['Short reteach of the most-missed hinge questions'],
   ['[Fractions review](%s#page=98), workbook pp. 98–100' % F_WB, 'Cambridge Chapter 3 review questions'], ['Self-check against the teacher copy; note gaps for CAT 3']),
 'CREV': lesson(FAT, 'CAT review',
   ['Practise CAT-style problem solving across the unit.'], ['I can answer the CAT review questions and know which lessons to revisit.'],
   ['Reteach the two or three most-missed ideas'],
   ['[CAT review](%s#page=101), workbook pp. 101–109' % F_WB, 'CAT 3 skills checklist'], ['Self-check against the teacher copy; CAT checklist']),
 'CAT': lesson(FAT, 'CAT 3 — Fractions & Percentages', ['Show what I know across Fractions and Percentages.'], ['I can show my working and check answers with an estimate.'],
   [], ['Task and marking guide are staff-only and not on this site'], ['CAT 3 — Fractions & Percentages (Week 7)'], cat=True),
}
FA = {
 'AL1': al('AL1', 'AL1_Efficient_Strategies_with_Fractions_Slides.html', 'Efficient strategies with fractions', ['VC2M8N04'],
           ['Compare fractions by **cross-multiplying**; find the **LCD** from prime factors.', '**Cancel** before multiplying and **estimate** fraction calculations.'],
           ['I can show 5/7 > 7/10 and add 7/12 + 5/18 with the LCD 36.'], (4, 11), fab),
 'AL2': al('AL2', 'AL2_Multi_Step_Fraction_Problems_Slides.html', 'Multi-step fraction problems', ['VC2M8N04', 'VC2M8N06'],
           ['Use the **order of operations** with fractions and simplify **complex fractions**.', 'Solve **fraction-of-the-remainder** problems, forwards and backwards.'],
           ['I can find the starting amount when $36 is left after spending 1/3, then 1/4 of the rest.'], (12, 19), fab),
 'AL3': al('AL3', 'AL3_Percentage_Increase_and_Decrease_Slides.html', 'Percentage increase & decrease', ['VC2M8N05'],
           ['Increase or decrease by a percentage with one **multiplier**.', 'Find the **percentage change** between two amounts.'],
           ['I can decrease 240 by 35% using × 0.65 and show 50 → 65 is a 30% increase.'], (20, 26), fab),
 'AL4': al('AL4', 'AL4_Profit_Loss_and_Discounts_Slides.html', 'Profit, loss & discounts', ['VC2M8N06', 'VC2M8A03'],
           ['Find **profit and loss**; calculate **mark-ups** and **discounts**.', 'Express a profit or loss as a percentage of the **cost price**.'],
           ['I can mark up $60 by 40% to $84 and show a $10 profit on $40 is 25%.'], (27, 34), fab),
 'AL5': al('AL5', 'AL5_Reverse_Percentages_and_Repeated_Change_Slides.html', 'Reverse percentages & repeated change', ['VC2M8N05', 'VC2M8N06'],
           ['Find the **original amount** before a percentage change.', 'Combine **successive** changes by multiplying the multipliers.'],
           ['I can find the $60 original when 20% off gives $48, and show 10% then 20% up is × 1.32.'], (35, 41), fab),
}
# 2027: Term 2 Weeks 3-7, CAT 3 in Week 7. Week 6 is Y7 camp (Mon-Wed): 2 lessons; Week 7 King's Birthday: 3.
FWEEKS = {3: '3 (T2) · from 26 Apr', 4: '4 (T2) · from 3 May', 5: '5 (T2) · from 10 May', 6: '6 (T2) · from 17 May', 7: '7 (T2) · from 24 May'}
FWL = [3] * 4 + [4] * 4 + [5] * 4 + [6] * 2 + [7] * 3

F_STD = number([FL[k] for k in ['3A', '3B1', '3B2', '3C', '3D', '3E1', '3E2', '3F1', '3F2', '3G1', '3G2', '3H', '3I', '3J', 'REV', 'CREV', 'CAT']], FWEEKS, FWL)
F_ACE = number([
 merge('Fractions: meaning and simplest form', [FL['3A'], FL['3B1']],
       ['Explain a fraction as a **division**; name numerator and denominator.', 'Simplify in one step with the **HCF**.'], ['I can write 36/48 in simplest form in one step and say why 3/4 = 3 ÷ 4.']),
 merge('Equivalent fractions, mixed numerals & improper fractions', [FL['3B2'], FL['3C']],
       ['Write **equivalent fractions** and find missing numbers.', 'Convert between **mixed numerals** and **improper fractions**.'], ['I can find ?/16 = 3/4 and write 17/5 as 3 2/5.']),
 FL['3D'],
 FA['AL1'],
 merge('Adding fractions: same and different denominators', [FL['3E1'], FL['3F1']],
       ['Add fractions with the **same** denominator, then with **different** denominators.', 'Write answers as mixed numerals in simplest form.'], ['I can add 3/5 + 4/5 and 2/3 + 1/4, and add mixed numerals.'],
       extra_guided=['Word problems from [workbook pp. 43–49](%s#page=43) (3E in context)' % F_WB]),
 FL['3F2'],
 merge('Multiplying fractions, mixed numerals & amounts', [FL['3G1'], FL['3G2']],
       ['Multiply fractions, **cancelling** first.', 'Multiply mixed numerals and find fractions of amounts.'], ['I can work out 3/8 × 4/9 = 1/6 and 2 2/5 × 1 1/4 = 3.']),
 FL['3H'],
 FA['AL2'],
 FL['3I'],
 FL['3J'],
 FA['AL3'],
 FA['AL4'],
 FA['AL5'],
 dict(FL['REV'], title='Fractions review & CAT review', guided=FL['REV']['guided'][:1] + FL['CREV']['guided']),
 dict(FL['CREV'], title='CAT preparation', guided=['Above-level booklet: any unfinished Reasoning questions (13–15) from AL1–AL5', 'Cambridge Chapter 3 Problems and challenges']),
 FL['CAT'],
], FWEEKS, FWL)

FCOMMON = dict(theme='theme-maths', accent='24576F', back='./', backLabel='Back to Fractions and Percentages', curricDots=True,
  achievement=[dict(strand='Number', text=ACH)],
  prepare=['Fraction walls and number lines on the wall for the whole unit; a quick fractions diagnostic in Lesson 1 (as in the faculty planner, the Desmos *What Fraction Am I?* activity works well).',
           'Every deck opens with a five-question warm-up on the lesson before.'],
  review=['Hinge question in every deck before independent work; exit ticket at the end of every lesson.',
          '[Fractions review](%s#page=98) and [CAT review](%s#page=101) in the workbook; CAT 3 skills checklist after dividing fractions.' % (F_WB, F_WB)],
  diff=DIFF,
  print=[dict(text='Student workbook — Fractions and Percentages (A4, 109 pp.)', href=F_WB), dict(text='Workbook page with every lesson’s pages', href='workbook.html')])
F_NOTES_DATES = ('Dated to the **2027 course outline**: Term 2 Weeks 3–7, at most 4 lessons a week. Week 6 has Year 7 camp (Mon–Wed), so it is planned as 2 lessons; '
                 'Week 7 has the King’s Birthday (Mon), so 3 lessons with CAT 3 last.')
f_std = dict(FCOMMON, slug='fractions', unit='Fractions and Percentages',
  length='2027 · Term 2, Weeks 3–7 · 17 lessons, at most 4 a week · CAT 3 (Fractions & Percentages) in Week 7',
  description='Students build fraction sense — fractions as division, simplest form, equivalence, mixed numerals and ordering — then add, subtract, multiply and divide fractions and mixed numerals, and connect fractions to percentages, finding percentages of amounts. The plan follows the faculty’s Units 1–5 planner; every lesson has a slide deck and workbook pages, and the unit ends with CAT 3.',
  descriptors=[dict(code=c, text=desc(c)) for c in FAT],
  extension=['The [ACE plan](planner-ace.html) weaves the Level 8 above-level decks into this unit for the above-level class.',
             'The above-level decks (AL1–AL5) and the [above-level workbook](%s) for individual students working beyond Year 7; Spicy textbook questions.' % F_AB],
  notes=['This is the **standard plan**, following the Fractions section of George’s Units 1–5 planner (Lessons 1–16), with one deck per lesson.', F_NOTES_DATES,
         'If camp week loses both lessons, teach 3I and 3J together in the first Week 7 lesson and drop the separate CAT review (set it as homework).'],
  lessons=F_STD)
f_ace = dict(FCOMMON, slug='fractions-ace', unit='Fractions and Percentages — ACE (above level)',
  length='2027 · Term 2, Weeks 3–7 · 17 lessons, the same as the standard plan · CAT 3 in Week 7',
  description='The ACE class learns every at-level idea of Fractions and Percentages at a faster pace (several pairs of at-level decks are taken together), with five Level 8 lessons woven in straight after the idea they extend: efficient strategies after ordering fractions, multi-step problems after dividing fractions, and percentage increase and decrease, profit and loss, and reverse percentages after percentages of amounts. Students sit the same CAT 3 as every Year 7 class.',
  descriptors=[dict(code=c, text=desc(c)) for c in FAT] + [dict(code=c, text='(Level %s) %s' % (c[4], desc(c)), above=True) for c in FABOVE],
  descColumns=True,
  extension=['Reasoning questions 13–15 in every above-level booklet lesson; the Spicy textbook columns.', 'Negative fractions and decimals wait until after Directed Numbers (Term 3).'],
  notes=['This is the **ACE plan**. Lessons tagged *Above level* use the above-level decks (AL1–AL5) and the [above-level workbook](%s); untagged lessons are the at-level decks and the student workbook, the same as the [standard plan](planner.html).' % F_AB,
         'Combined lessons (1, 2, 5 and 7) take two decks in one lesson: teach the worked examples of both, and set the We Do and textbook questions at Medium/Spicy. The 3E word problems are set from the workbook in Lesson 5.',
         F_NOTES_DATES + ' If camp week loses both lessons, set AL5 as booklet work.'],
  print=FCOMMON['print'] + [dict(text='Above-level workbook — Fractions and Percentages (A4, 41 pp.)', href=F_AB)],
  lessons=F_ACE)

# ====================================================================== DECIMALS
D_WB = '../booklet/Decimals_and_Percentages_Workbook_Yr7.pdf'
D_AB = '../booklet/Decimals_and_Percentages_Above_Level_Yr7.pdf'
dwb, dab = pages(D_WB, 'Workbook'), pages(D_AB, 'Above-level workbook')
DAT = ['VC2M7N03', 'VC2M7N04', 'VC2M7N05', 'VC2M7N06', 'VC2M7N07', 'VC2M7N09']
DABOVE = ['VC2M8N03', 'VC2M8N05', 'VC2M8N06', 'VC2M8M05', 'VC2M8M07', 'VC2M9N01', 'VC2M9M04', 'VC2M9A06']

DL = {
 '5A': lesson(['VC2M7N03'], 'Place value & decimals',
   ['Name the **place value** of each digit after the decimal point.', 'Convert tenths and hundredths to decimals; **compare and order** decimals.'],
   ['I can say the value of the 6 in 3.468 and order 0.4, 0.38 and 0.405.'],
   [deck('5A_Place_Value_and_Decimals_Slides.html', '5A · Place value & decimals')], [dwb(4, 8), tbk('5A', 287)]),
 '5B': lesson(['VC2M7N04'], 'Rounding decimals',
   ['**Round** decimals to a given number of decimal places.', 'Round in context: money and measurements.'],
   ['I can round 3.468 to 2 dp (3.47) and $12.345 to the nearest cent.'],
   [deck('5B_Rounding_Decimals_Slides.html', '5B · Rounding decimals')], [dwb(9, 13), tbk('5B', 291)]),
 '5C': lesson(['VC2M7N06', 'VC2M7N04'], 'Adding & subtracting decimals',
   ['Add and subtract decimals by **lining up the decimal points**, using zeros as place holders.', '**Estimate** to check the answer.'],
   ['I can work out 3.45 + 2.7 = 6.15 and 5 − 1.36 = 3.64, and check with an estimate.'],
   [deck('5C_Adding_and_Subtracting_Decimals_Slides.html', '5C · Adding & subtracting decimals')], [dwb(14, 18), tbk('5C', 296)]),
 '5D': lesson(['VC2M7N05'], 'Multiplying & dividing by powers of 10',
   ['Multiply and divide decimals by **10, 100 and 1000**.', 'Explain the shift using **place value**.'],
   ['I can work out 2.7 × 100 = 270 and 45 ÷ 1000 = 0.045.'],
   [deck('5D_Multiplying_and_Dividing_by_Powers_of_10_Slides.html', '5D · Multiplying & dividing by powers of 10')],
   [dwb(19, 24), tbk('5D', 302), 'Place value: dividing by powers of ten; Cambridge extension questions on multiplying and dividing by powers of 10']),
 '5E': lesson(['VC2M7N05'], 'Multiplying decimals',
   ['Multiply decimals by whole numbers and by decimals; place the point by **counting places**.', '**Estimate** to check the answer is sensible.'],
   ['I can work out 2.3 × 4 = 9.2 and 0.3 × 0.4 = 0.12.'],
   [deck('5E_Multiplying_Decimals_Slides.html', '5E · Multiplying decimals')], [dwb(25, 30), tbk('5E', 308)]),
 '5F': lesson(['VC2M7N05'], 'Dividing decimals',
   ['Divide decimals by **whole numbers**.', 'Divide by a decimal by first making the divisor a **whole number**; check by multiplying.'],
   ['I can work out 6.4 ÷ 2 = 3.2 and 1.5 ÷ 0.3 = 5.'],
   [deck('5F_Dividing_Decimals_Slides.html', '5F · Dividing decimals')], [dwb(31, 36), tbk('5F', 314) + ' — questions 1–6']),
 '5F2': lesson(['VC2M7N05', 'VC2M7N06'], 'Dividing by decimals & problem solving',
   ['Divide by a decimal divisor with confidence.', 'Choose the operation in **decimal word problems** and check with an estimate.'],
   ['I can work out 7.2 ÷ 0.08 = 90 and solve a money problem with decimals.'],
   ['The dividing-by-a-decimal examples of the [5F slides](5F_Dividing_Decimals_Slides.html), then a mini-lesson on choosing operations'],
   [tbk('5F', 314) + ' — Problem-solving and Reasoning rows', 'Decimal problem-solving questions (money, measurement)'], ['Mini-whiteboards: estimate first', 'Exit ticket']),
 '5G': lesson(['VC2M7N03'], 'Decimals & fractions',
   ['Convert between **decimals and fractions**; simplify with the HCF.', 'Order fractions and decimals on a number line; meet **recurring** decimals.'],
   ['I can write 3/4 = 0.75 and 0.6 = 3/5, and order 0.3, 1/4 and 0.28.'],
   [deck('5G_Decimals_and_Fractions_Slides.html', '5G · Decimals & fractions')], [dwb(37, 41), tbk('5G', 319)]),
 '5H': lesson(['VC2M7N03', 'VC2M7N07'], 'Decimals & percentages',
   ['Convert between **decimals and percentages**.', 'Find a percentage of an amount.'],
   ['I can write 0.35 as 35% and work out 20% of 40 = 8.'],
   [deck('5H_Decimals_and_Percentages_Slides.html', '5H · Decimals & percentages')], [dwb(42, 47), tbk('5H', 326)]),
 '5I': lesson(['VC2M7N07', 'VC2M7N09'], 'Proportions',
   ['Write a part as a **fraction, decimal or percentage** of the whole.', 'Share a quantity in a given **ratio**; scale a recipe.'],
   ['I can write 3 parts of 5 as 60% and share 35 in the ratio 2 : 5.'],
   [deck('5I_Proportions_Slides.html', '5I · Proportions')], [dwb(48, 52), tbk('5I', 332)]),
 'REV': lesson(DAT, 'Decimals review',
   ['Review every Decimals lesson: place value, rounding, the four operations, and fractions, decimals and percentages.'],
   ['I can answer the Decimals review and CAT review questions and fix my own errors.'],
   ['Short reteach of the most-missed hinge questions'],
   ['[Decimals review](%s#page=53), workbook pp. 53–54' % D_WB, '[CAT review](%s#page=55), workbook pp. 55–60' % D_WB], ['Self-check against the teacher copy']),
 'TEST': lesson(DAT, 'Decimals topic test', ['Show what I know about decimals and percentages.'], ['I can show my working and check with estimates.'],
   [], ['A Cambridge Chapter 5 chapter test (staff maths faculty folder), as in the faculty planner'], ['Decimals topic test'], cat=True),
 'SREV': lesson(['VC2M7N03', 'VC2M7N05', 'VC2M7N06', 'VC2M7N07'], 'Semester 1 revision',
   ['Revise the Semester 1 units: whole numbers, number patterns, statistics, fractions and decimals.'], ['I can identify my weakest topics and practise them.'],
   ['Reteach chosen from CAT 1–3 results'],
   ['Mixed revision from the unit reviews in each workbook', 'Students choose: Whole Numbers, Number Patterns, Statistics or Fractions CAT review pages'], ['Self-check; revision checklist']),
 'SEM': lesson(['VC2M7N03', 'VC2M7N05', 'VC2M7N06', 'VC2M7N07'], 'Semester 1 Topic Test', ['Show what I know across Semester 1.'], ['I can show my working and check my answers.'],
   [], ['Test paper is staff-only and not on this site'], ['Semester 1 Topic Test (Week 11)'], cat=True),
}
DA = {
 'AL1': al('AL1', 'AL1_Terminating_and_Recurring_Decimals_Slides.html', 'Terminating & recurring decimals', ['VC2M8N03'],
           ['Convert fractions to decimals by division and write **recurring decimals** with dot notation.', 'Predict whether a fraction **terminates** from its denominator.'],
           ['I can show 5/6 is recurring and explain why 7/20 terminates.'], (4, 11), dab),
 'AL2': al('AL2', 'AL2_Recurring_Decimals_to_Fractions_Slides.html', 'Recurring decimals to fractions', ['VC2M8N03', 'VC2M9N01'],
           ['Convert terminating and **recurring** decimals to fractions (×10ⁿ and subtract).', 'Explain why recurring decimals are **rational**.'],
           ['I can show 0.4545… = 5/11 and 0.1666… = 1/6.'], (12, 19), dab),
 'AL3': al('AL3', 'AL3_Percentage_Error_and_Accuracy_Slides.html', 'Percentage error & accuracy', ['VC2M8N05', 'VC2M9M04'],
           ['Find **absolute** and **percentage error**, and compare accuracy.', 'Find the **limits** of a measurement from the instrument’s smallest unit.'],
           ['I can find the 4% error in estimating 48 for 50, and say 12.4 cm lies between 12.35 and 12.45 cm.'], (20, 27), dab),
 'AL4': al('AL4', 'AL4_Rates_and_Best_Buys_Slides.html', 'Rates & best buys', ['VC2M8M05', 'VC2M8M07'],
           ['Write **unit rates** and find the **best buy**.', 'Use **speed = distance ÷ time** and rearrange it.'],
           ['I can say 2 kg for $12 beats 500 g for $3.40, and find the time for 225 km at 90 km/h.'], (28, 34), dab),
 'AL5': al('AL5', 'AL5_Simple_Interest_Slides.html', 'Simple interest', ['VC2M9A06', 'VC2M8N06'],
           ['Calculate **simple interest** with I = Prt, and loan repayments.', 'Rearrange to find the rate, time or principal.'],
           ['I can find $300 interest on $2 000 at 5% p.a. for 3 years, and the rate when $5 000 earns $600 in 4 years.'], (35, 42), dab),
}
# 2027: Term 2 Weeks 8-11; Week 8 PPD (Tue) and Week 10 GAT day (Tue, no Year 7 classes assumed): 3 lessons;
# Semester 1 Topic Test in Week 11.
DWEEKS = {8: '8 (T2) · from 31 May', 9: '9 (T2) · from 7 Jun', 10: '10 (T2) · from 14 Jun', 11: '11 (T2) · from 21 Jun'}
DWL = [8] * 3 + [9] * 4 + [10] * 3 + [11] * 4
D_STD = number([DL[k] for k in ['5A', '5B', '5C', '5D', '5E', '5F', '5F2', '5G', '5H', '5I', 'REV', 'TEST', 'SREV', 'SEM']], DWEEKS, DWL)
D_ACE = number([
 merge('Place value, ordering & rounding decimals', [DL['5A'], DL['5B']],
       ['Name place values, and **compare and order** decimals.', '**Round** to a given number of decimal places, including money.'], ['I can order 0.4, 0.38 and 0.405 and round 3.468 to 3.47.']),
 merge('Adding, subtracting & powers of 10', [DL['5C'], DL['5D']],
       ['Add and subtract decimals with the points lined up.', 'Multiply and divide by **10, 100 and 1000**.'], ['I can work out 5 − 1.36 = 3.64 and 45 ÷ 1000 = 0.045.']),
 merge('Multiplying & dividing decimals', [DL['5E'], DL['5F']],
       ['Multiply decimals, placing the point by **counting places**.', 'Divide by whole numbers and by decimals; **estimate** to check.'], ['I can work out 0.3 × 0.4 = 0.12 and 1.5 ÷ 0.3 = 5.']),
 DL['5G'],
 DA['AL1'],
 DA['AL2'],
 merge('Decimals, percentages & proportions', [DL['5H'], DL['5I']],
       ['Convert between **decimals and percentages**; find percentages of amounts.', 'Write a part as a fraction, decimal or percentage; share in a **ratio**.'], ['I can write 0.35 = 35% and share 35 in the ratio 2 : 5.']),
 DA['AL4'],
 DA['AL3'],
 DA['AL5'],
 dict(DL['REV'], guided=DL['REV']['guided'] + ['Above-level booklet: any unfinished Reasoning questions (13–15) from AL1–AL5']),
 DL['TEST'], DL['SREV'], DL['SEM'],
], DWEEKS, DWL)

DCOMMON = dict(theme='theme-maths', accent='24576F', back='./', backLabel='Back to Decimals and Percentages', curricDots=True,
  achievement=[dict(strand='Number', text=ACH)],
  prepare=['Place-value charts and a decimal number line on the wall; a quick place-value diagnostic in Lesson 1.', 'Every deck opens with a five-question warm-up on the lesson before.'],
  review=['Hinge question in every deck before independent work; exit ticket at the end of every lesson.',
          '[Decimals review](%s#page=53) and [CAT review](%s#page=55) in the workbook; the Decimals topic test before the Semester 1 Topic Test.' % (D_WB, D_WB)],
  diff=DIFF[:2] + ['Place-value charts and grid paper for lining up the decimal points; estimate before every calculation.'],
  print=[dict(text='Student workbook — Decimals and Percentages (A4, 60 pp.)', href=D_WB), dict(text='Workbook page with every lesson’s pages', href='workbook.html')])
D_NOTES_DATES = ('Dated to the **2027 course outline**: Term 2 Weeks 8–11, at most 4 lessons a week. Week 8 has a PPD (Tue) and Week 10 has GAT day (Tue), '
                 'planned as 3-lesson weeks on the assumption that Year 7 has no classes on GAT day; the Semester 1 Topic Test is the last lesson of Week 11.')
d_std = dict(DCOMMON, slug='decimals', unit='Decimals and Percentages',
  length='2027 · Term 2, Weeks 8–11 · 14 lessons, at most 4 a week · Decimals topic test and Semester 1 Topic Test in Week 11',
  description='Students extend place value to decimals — comparing, ordering and rounding — then add, subtract, multiply and divide decimals, including by powers of 10, and connect decimals to fractions, percentages and proportions. The plan follows the faculty’s Units 1–5 planner (Decimals); every lesson has a slide deck and workbook pages, and the term ends with the Semester 1 Topic Test.',
  descriptors=[dict(code=c, text=desc(c)) for c in DAT],
  extension=['The [ACE plan](planner-ace.html) weaves the Level 8–9 above-level decks into this unit for the above-level class.',
             'The above-level decks (AL1–AL5) and the [above-level workbook](%s) for individual students working beyond Year 7; Spicy textbook questions.' % D_AB],
  notes=['This is the **standard plan**, following the Decimals section of George’s Units 1–5 planner (Lessons 1–10), with dividing decimals taught over two lessons.', D_NOTES_DATES,
         'If GAT day is a normal day for Year 7, use the extra lesson for decimal problem solving before the review.'],
  lessons=D_STD)
d_ace = dict(DCOMMON, slug='decimals-ace', unit='Decimals and Percentages — ACE (above level)',
  length='2027 · Term 2, Weeks 8–11 · 14 lessons, the same as the standard plan · Semester 1 Topic Test in Week 11',
  description='The ACE class learns every at-level idea of Decimals and Percentages at a faster pace (pairs of at-level decks are taken together), with five Level 8–9 lessons woven in straight after the idea they extend: terminating and recurring decimals, and recurring decimals to fractions, after decimals and fractions; then rates, percentage error and simple interest after decimals, percentages and proportions. Students sit the same topic tests as every Year 7 class.',
  descriptors=[dict(code=c, text=desc(c)) for c in DAT] + [dict(code=c, text='(Level %s) %s' % (c[4], desc(c)), above=True) for c in DABOVE],
  descColumns=True,
  extension=['Reasoning questions 13–15 in every above-level booklet lesson; the Spicy textbook columns.', 'Compound interest (Level 10) as an extension of AL5 for students who finish early.'],
  notes=['This is the **ACE plan**. Lessons tagged *Above level* use the above-level decks (AL1–AL5) and the [above-level workbook](%s); untagged lessons are the at-level decks and the student workbook, the same as the [standard plan](planner.html).' % D_AB,
         'Combined lessons (1, 2, 3 and 7) take two decks in one lesson: teach the worked examples of both, and set the We Do and textbook questions at Medium/Spicy.',
         D_NOTES_DATES + ' If a lesson is lost, set AL3 (percentage error) as booklet work.'],
  print=DCOMMON['print'] + [dict(text='Above-level workbook — Decimals and Percentages (A4, 42 pp.)', href=D_AB)],
  lessons=D_ACE)

if __name__ == '__main__':
    write('fractions', f_std, f_ace)
    write('decimals', d_std, d_ace)
