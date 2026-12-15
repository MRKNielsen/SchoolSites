#!/usr/bin/env python3
"""Write the two Directed Numbers unit plans (Dec 2026), 8 lessons each:

  year7-mathematics/directed-numbers/planner-data.json      standard (George's Directed Numbers unit planner)
  year7-mathematics/directed-numbers/planner-ace-data.json  ACE: at-level decks faster, with AL3-AL4 woven in
                                                            and AL1-AL2 as homework / early-finisher work

Dated to the 2027 course outline: Term 3 Weeks 1-2, CAT 4 in Week 2 (4 lessons a week).
Then: node tools/build-planners.js directed-numbers   (run from the repo root)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_fracdec_planners import desc, deck, tbk, pages, lesson, al, merge, number, write, STD_REVIEW

WB = '../booklet/Directed_Numbers_Workbook_Yr7.pdf'
AB = '../booklet/Directed_Numbers_Above_Level_Yr7.pdf'
wb, ab = pages(WB, 'Workbook'), pages(AB, 'Above-level workbook')
AT = ['VC2M7N08', 'VC2M7N03', 'VC2M7A01']
ABOVE = ['VC2M8N01', 'VC2M8N02', 'VC2M8N04', 'VC2M8A01', 'VC2M9N01']

L = {
 '6A': lesson(['VC2M7N08', 'VC2M7N03'], 'Introduction to integers',
   ['Understand that **integers** can be negative, positive or zero.', 'Represent integers on a **number line**, and compare two integers.'],
   ['I can place any integer on a number line and use < and > correctly.'],
   [deck('6A_Introduction_to_Integers_Slides.html', '6A · Introduction to integers')],
   [wb(4, 7), tbk('6A', 358), 'Mathspace Topic 06 · Directed Numbers formative assessment']),
 '6B': lesson(['VC2M7N08'], 'Adding & subtracting positive integers',
   ['Use the **number-line model** to add and subtract positive integers.', 'Add or subtract a positive integer from any integer, crossing zero.'],
   ['I can decide which way to move for + and −, and solve a gain/loss problem.'],
   [deck('6B_Adding_and_Subtracting_Positive_Integers_Slides.html', '6B · Adding & subtracting positive integers')],
   [wb(8, 11), tbk('6B', 363), 'Adding Negatives Connect Three game (NRICH)', 'Mathspace 4.01; Topic 06 · The number line']),
 '6C': lesson(['VC2M7N08'], 'Adding & subtracting negative integers',
   ['Adding a negative = **subtracting** its opposite; subtracting a negative = **adding** its opposite.', 'Add and subtract negative integers.'],
   ['I can rewrite + (−b) as − b and − (−b) as + b, and explain it with counters or a number line.'],
   [deck('6C_Adding_and_Subtracting_Negative_Integers_Slides.html', '6C · Adding & subtracting negative integers')],
   [wb(12, 17), tbk('6C', 368), 'Mathspace 4.02, 4.03; Topic 06 · Adding and subtracting directed numbers']),
 '6D': lesson(['VC2M7N08'], 'Multiplying & dividing integers',
   ['Know the product or quotient is **positive** when the signs are the same and **negative** when they differ.', 'Multiply and divide two or more integers.'],
   ['I can find the size, then decide the sign, and work left to right through a chain of × and ÷.'],
   [deck('6D_Multiplying_and_Dividing_Integers_Slides.html', '6D · Multiplying & dividing integers')],
   [wb(18, 22), tbk('6D', 373), 'Mathspace 1.02 (Year 8); Topic 06 · Multiplying and dividing with negatives', 'Extension: Topic 06 · Negative fractions']),
 '6EF': lesson(['VC2M7N08', 'VC2M7A01'], 'Order of operations & substitution',
   ['Use the **order of operations** with negative numbers.', '**Substitute** integers for pronumerals to evaluate expressions.'],
   ['I can do brackets, then × ÷, then + −, and replace a letter with a number in brackets.'],
   [deck('6EF_Order_of_Operations_and_Substitution_Slides.html', '6E · Order of operations & substitution')],
   [wb(23, 27), tbk('6E', 379), 'Mathspace 1.03 (Year 8); Topic 06 · Order of operations with negatives']),
 '6E': lesson(['VC2M7N08'], 'Order of operations with integers: powers & roots',
   ['Apply BIDMAS to expressions with negatives, **brackets, powers and square roots**.', 'Work left to right when operations share a level.'],
   ['I can evaluate expressions with negatives, indices and brackets, one step per line.'],
   [deck('6E_Order_of_Operations_with_Integers_Slides.html', '6E · Order of operations with integers')],
   [wb(28, 36), tbk('6E', 379) + ' — Problem-solving and Reasoning rows', 'Topic 06 · Directed numbers worded problems']),
 'REV': lesson(AT, 'Directed Numbers revision',
   ['Revise every Directed Numbers lesson and practise worded problems.'], ['I can answer the review and CAT review questions and fix my own errors.'],
   ['Short reteach of the most-missed hinge questions'],
   ['[Directed Numbers review](%s#page=37), workbook pp. 37–38' % WB, '[CAT review](%s#page=39), workbook pp. 39–42' % WB, 'Mathspace Topic 06 · Revision task'],
   ['Self-check against the teacher copy; CAT checklist']),
 'CAT': lesson(AT, 'CAT 4 — Directed Numbers', ['Show what I know about directed numbers.'], ['I can show my working and check the sign of every answer.'],
   [], ['Task and marking guide are staff-only and not on this site'], ['CAT 4 — Directed Numbers (Week 2)'], cat=True),
}
A = {
 'AL1': al('AL1', 'AL1_Rational_and_Irrational_Numbers_Slides.html', 'Rational & irrational numbers', ['VC2M8N01'],
           ['Classify numbers as **rational** or **irrational**.', 'Estimate where an irrational number sits on a number line.'],
           ['I can say √16 is rational but √2 is not, and place √10 between 3 and 4.'], (4, 10), ab),
 'AL2': al('AL2', 'AL2_Surds_and_Factorials_Slides.html', 'Surds & factorials', ['VC2M9N01'],
           ['Simplify a **surd** by finding a square factor.', 'Evaluate **factorials** and simplify fractions of factorials.'],
           ['I can write √12 as 2√3 and work out 6!/4! = 30.'], (11, 17), ab),
 'AL3': al('AL3', 'AL3_Negative_Fractions_and_Decimals_Slides.html', 'Negative fractions & decimals', ['VC2M8N04'],
           ['Order negative fractions and decimals on a number line.', 'Add, subtract, multiply and divide them with the **sign rules**.'],
           ['I can work out −2/3 + 1/4 = −5/12 and (−3/4) ÷ (−1/2) = 1 1/2.'], (18, 25), ab),
 'AL4': al('AL4', 'AL4_Powers_Roots_and_Substitution_with_Negatives_Slides.html', 'Powers, roots & substitution with negatives', ['VC2M8N02', 'VC2M8A01'],
           ['Evaluate **powers** of negatives and tell (−3)² from −3²; find cube roots of negatives.', '**Substitute** negative values into expressions and formulas.'],
           ['I can show (−2)⁵ = −32 and find 3x² − x = 14 when x = −2.'], (26, 33), ab),
}
def EXT(k, pages_):
    a = A[k]
    return 'Homework / early finishers: %s, %s' % (a['explicit'][0], ab(*pages_))

WEEKS = {1: '1 (T3) · from 12 Jul', 2: '2 (T3) · from 19 Jul'}
WL = [1] * 4 + [2] * 4
STD = number([L[k] for k in ['6A', '6B', '6C', '6D', '6EF', '6E', 'REV', 'CAT']], WEEKS, WL)
ACE = number([
 merge('Integers on the number line; adding & subtracting positive integers', [L['6A'], L['6B']],
       ['Represent and compare integers on a **number line**.', 'Add and subtract positive integers, crossing zero.'], ['I can order −7, 3, −2, 0 and work out −3 − 5 = −8.']),
 dict(L['6C'], guided=L['6C']['guided'] + [EXT('AL1', (4, 10))]),
 L['6D'],
 A['AL3'],
 merge('Order of operations & substitution with integers', [L['6EF'], L['6E']],
       ['Use the **order of operations** with negatives, brackets, powers and roots.', '**Substitute** integers into expressions.'], ['I can evaluate −3 + 4 × (−2)² and find 2a − b when a = −3, b = 4.'],
       extra_guided=[EXT('AL2', (11, 17))]),
 A['AL4'],
 dict(L['REV'], guided=L['REV']['guided'] + ['Above-level booklet: any unfinished Reasoning questions (13–15) from AL1–AL4']),
 L['CAT'],
], WEEKS, WL)

COMMON = dict(theme='theme-maths', accent='24576F', back='./', backLabel='Back to Directed Numbers', curricDots=True,
  achievement=[dict(strand='Number', text='Students solve problems involving addition and subtraction of integers. Students choose between equivalent representations of rational numbers and percentages to assist in calculations and make simple estimates to judge the reasonableness of results.'),
               dict(strand='Algebra', text='Students use algebraic expressions to represent situations, describe the relationships between variables from authentic data and substitute values into formulas to determine unknown values.')],
  prepare=['Number lines (−20 to 20) on desks and two-colour counters for zero pairs.', 'A quick formative check in Lesson 1 (Mathspace Topic 06 formative assessment).'],
  review=['Hinge question in every deck before independent work; exit ticket at the end of every lesson.',
          '[Directed Numbers review](%s#page=37) and [CAT review](%s#page=39) in the workbook.' % (WB, WB)],
  diff=['Every worked example is revealed one step at a time; the workbook repeats each I Do with We Do working space.',
        'Textbook levels Mild / Medium / Spicy on each You Do slide: start at Mild and push up.',
        'Number lines and counters (zero pairs) for students who need a model; temperature and bank-balance contexts.'],
  print=[dict(text='Student workbook — Directed Numbers (A4, 42 pp.)', href=WB), dict(text='Workbook page with every lesson’s pages', href='workbook.html')])
DATES = ('Dated to the **2027 course outline**: Term 3 Weeks 1–2, 4 lessons a week, with CAT 4 last. The faculty planner has 10 lessons; the outline allows 8, '
         'so the second multiplying-and-dividing lesson and one worked-problems lesson are folded into Lessons 4–7.')
std = dict(COMMON, slug='directed-numbers', unit='Directed Numbers',
  length='2027 · Term 3, Weeks 1–2 · 8 lessons, 4 a week · CAT 4 (Directed Numbers) in Week 2',
  description='Students meet negative numbers on the number line, add and subtract positive and negative integers, multiply and divide integers using the sign rules, and use the order of operations and substitution with integers. The plan follows the faculty’s Directed Numbers unit planner; every lesson has a slide deck and workbook pages, and the unit ends with CAT 4.',
  descriptors=[dict(code=c, text=desc(c)) for c in AT],
  extension=['The [ACE plan](planner-ace.html) weaves the Level 8 above-level decks into this unit for the above-level class.',
             'The above-level decks (AL1–AL4) and the [above-level workbook](%s) for individual students working beyond Year 7; Spicy textbook questions.' % AB],
  notes=['This is the **standard plan**, following George’s Directed Numbers unit planner.', DATES,
         'Multiplying and dividing integers is Level 8 in the Victorian Curriculum 2.0 (VC2M8N04); the faculty teaches it to every Year 7 class.'],
  lessons=STD)
ace = dict(COMMON, slug='directed-numbers-ace', unit='Directed Numbers — ACE (above level)',
  length='2027 · Term 3, Weeks 1–2 · 8 lessons, the same as the standard plan · CAT 4 in Week 2',
  description='The ACE class learns every at-level idea of Directed Numbers faster (two pairs of at-level decks are taken together), with two Level 8 lessons woven in: negative fractions and decimals after multiplying and dividing integers, and powers, roots and substitution with negatives after the order of operations. The faculty planner’s above-level lessons (rational and irrational numbers, surds and factorials: AL1–AL2) are set as homework and early-finisher work. Students sit the same CAT 4 as every Year 7 class.',
  descriptors=[dict(code=c, text=desc(c)) for c in AT] + [dict(code=c, text='(Level %s) %s' % (c[4], desc(c)), above=True) for c in ABOVE],
  descColumns=True,
  extension=['AL1 (rational and irrational numbers) and AL2 (surds and factorials) in the above-level workbook, set beside Lessons 2 and 5.', 'Reasoning questions 13–15 in every above-level booklet lesson; the Spicy textbook columns.'],
  notes=['This is the **ACE plan**. Lessons tagged *Above level* use the above-level decks and the [above-level workbook](%s); untagged lessons are the at-level decks and the student workbook, the same as the [standard plan](planner.html).' % AB,
         'Combined lessons (1 and 5) take two decks in one lesson: teach the worked examples of both, and set the We Do and textbook questions at Medium/Spicy.',
         DATES + ' If there is time for a ninth lesson, teach AL1 and AL2 in class (as the faculty planner’s above-level sequence does).'],
  print=COMMON['print'] + [dict(text='Above-level workbook — Directed Numbers (A4, 33 pp.)', href=AB)],
  lessons=ACE)
write('directed-numbers', std, ace)
