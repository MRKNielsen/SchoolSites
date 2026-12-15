#!/usr/bin/env python3
"""Write the Term 3-4 Year 7 unit plans (Dec 2026), standard + ACE for each:

  year7-mathematics/algebra/planner[-ace]-data.json      Algebra and Equations (one CAT 5), 29 lessons each
  year7-mathematics/geometry/planner[-ace]-data.json     Geometry and Measurement (one CAT 6), 26 lessons each
  year7-mathematics/probability/planner[-ace]-data.json  Probability, 8 lessons each

Standard plans follow George's faculty unit planners (Algebra, Equations (non ACE), Geometry, Measurement,
Probability); ACE plans take the at-level decks faster and weave in the above-level decks.
Dated to the 2027 course outline. Then: node tools/build-planners.js algebra|geometry|probability
Run from the repo root.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_fracdec_planners import desc, deck, tbk, pages, lesson, al, merge, number, write, STD_REVIEW

def L_(codes, title, li, sc, dk, label, wbp, ex, pg, extra=()):
    """an at-level lesson: its deck, workbook pages, the textbook exercise and the faculty activities"""
    return lesson(codes, title, li, sc, [deck(dk, label)], [wbp, tbk(ex, pg)] + list(extra))

def more(base, title, li, sc, explicit, guided, review=None):
    """a second lesson on the same deck (the faculty planners often give a section two or three lessons)"""
    return lesson(base['codes'], title, li, sc, explicit, guided, review or ['Mini-whiteboards: three quick questions', 'Exit ticket'])

ACH = {
 'Algebra': 'Students use algebraic expressions to represent situations, describe the relationships between variables from authentic data and substitute values into formulas to determine unknown values. They solve linear equations with natural number solutions and verify their solutions through substitution. Students create tables of values relating to algebraic expressions and formulas, and describe how the values change.',
 'Measurement': 'Students apply knowledge of angle relationships and the sum of angles in a triangle to solve problems, giving reasons. They establish and use formulas for the areas of triangles and parallelograms and the volumes of rectangular and triangular prisms to solve problems. They describe the relationships between the radius, diameter and circumference of a circle.',
 'Space': 'Students classify polygons according to their features and design an algorithm to sort and classify shapes. They represent objects two-dimensionally in different ways, describing the usefulness of these representations. They use coordinates to describe transformations of points in the plane.',
 'Probability': 'Students list sample spaces for single-step experiments, assign probabilities to outcomes of events and predict relative frequencies for related events. They conduct repeated single-step chance experiments and run simulations using digital tools, giving reasons for differences between predicted and observed results.',
}
DIFF = ['Every worked example is revealed one step at a time; the workbook repeats each I Do with We Do working space.',
        'Textbook levels Mild / Medium / Spicy on each You Do slide: start at Mild and push up.']

def ace_notes(ab, combined, dates, extra=()):
    return ['This is the **ACE plan**. Lessons tagged *Above level* use the above-level decks and the [above-level workbook](%s); untagged lessons are the at-level decks and the student workbook, the same as the [standard plan](planner.html).' % ab,
            'Combined lessons (%s) take two decks in one lesson: teach the worked examples of both, and set the We Do and textbook questions at Medium/Spicy.' % combined, dates] + list(extra)

# =================================================================== ALGEBRA AND EQUATIONS
WB = '../booklet/Algebra_and_Equations_Workbook_Yr7.pdf'
AB = '../booklet/Algebra_and_Equations_Above_Level_Yr7.pdf'
wb, ab = pages(WB, 'Workbook'), pages(AB, 'Above-level workbook')
AT = ['VC2M7A01', 'VC2M7A02', 'VC2M7A03', 'VC2M7A06']
ABOVE = ['VC2M8A01', 'VC2M8A02', 'VC2M9A02', 'VC2M10A01', 'VC2M10A04', 'VC2M10A05', 'VC2M10A08']
EQ = '../equations/'

A = {
 '4A': L_(['VC2M7A02'], 'Introduction to algebra', ['Know the basic **terminology** of algebra.', 'Identify **coefficients, terms and constant terms**.', 'Write expressions from **word descriptions**.'],
          ['I can turn “5 more than k” into k + 5 and name the parts of an expression.'], '4A_Introduction_to_Algebra_Slides.html', '4A · Introduction to algebra', wb(4, 9), '4A', 235,
          ['Forming Expressions; Words won’t fail me; Words into Expressions', 'Mathspace Topic 08 · Introduction to variables']),
 '4B': L_(['VC2M7A01'], 'Substituting & evaluating', ['**Substitute** numbers for pronumerals.', '**Evaluate** using the order of operations once all values are known.'],
          ['I can put the × back in (8t = 8 × t) and evaluate with brackets → ×÷ → +−.'], '4B_Substituting_and_Evaluating_Slides.html', '4B · Substituting & evaluating', wb(10, 14), '4B', 241,
          ['Fortnite Mystery task (substitution and vocabulary, then the extension)', 'Mathspace Topic 08 · Substitution']),
 '4C': L_(['VC2M7A02'], 'Equivalent expressions', ['Understand what makes two expressions **equivalent**.', 'Use a **table of values** to test equivalence.'],
          ['I can explain that equivalent means equal for every value, and test it with a table.'], '4C_Equivalent_Expressions_Slides.html', '4C · Equivalent expressions', wb(15, 20), '4C', 245,
          ['Mathspace Topic 08 · Build algebraic expressions']),
 '4D': L_(['VC2M7A02'], 'Like terms', ['Identify **like terms**.', 'Simplify expressions by **collecting like terms**.'], ['I can add the coefficients of like terms and leave unlike terms alone.'],
          '4D_Like_Terms_Slides.html', '4D · Like terms', wb(21, 25), '4D', 251, ['Mathspace Topic 08 · Collect like terms']),
 '4E': L_(['VC2M7A02'], 'Multiplying & dividing expressions', ['Know the different ways **multiplication and division** are written.', 'Simplify products and quotients.'],
          ['I can write 3a × 5b as 15ab, use a × a = a², and cancel in 12x ÷ 4.'], '4E_Multiplying_and_Dividing_Expressions_Slides.html', '4E · Multiplying & dividing expressions', wb(26, 30), '4E', 257,
          ['Mathspace Topic 08 · Multiplying and dividing']),
 '4F': L_(['VC2M7A02'], 'Expanding brackets', ['Understand what it means to **expand** brackets.', 'Expand using the **distributive law**.'], ['I can see 5(x + 3) as an area and expand it to 5x + 15.'],
          '4F_Expanding_Brackets_Slides.html', '4F · Expanding brackets', wb(31, 35), '4F', 265, ['Mathspace Topic 08 · Expanding brackets; Distributive law']),
 '4G': L_(['VC2M7A01'], 'Applying algebra', ['Know that algebra can **model** many situations.', 'Construct an expression from a problem and apply it by substituting.'],
          ['I can define each pronumeral, write the expression and evaluate it.'], '4G_Applying_Algebra_Slides.html', '4G · Applying algebra', wb(36, 40), '4G', 269,
          ['Interpreting Algebraic Expressions card sort']),
 '9A': L_(['VC2M7A03'], 'Introduction to equations', ['Tell an **equation** from an expression.', 'Decide if an equation is **true or false**; write an equation from words.'],
          ['I can test both sides of an equation and turn words into an equation.'], EQ + '9A_Introduction_to_Equations_Slides.html', '9A · Introduction to equations', wb(44, 49), '9A', 597),
 '9B': L_(['VC2M7A03'], 'Solving equations by inspection', ['Understand that a **solution** makes the equation true.', 'Use **inspection** (trial and error) to find it.'],
          ['I can find the solution to a one- or two-step equation by trying values.'], EQ + '9B_Solving_by_Inspection_Slides.html', '9B · Solving by inspection', wb(50, 54), '9B', 602,
          ['One Step Equations 1; Two Step Equations 1']),
 '9C': L_(['VC2M7A03'], 'Equivalent equations', ['Apply an operation to **both sides** to make an equivalent equation.', 'Work out which operation links two equations.'],
          ['I can keep an equation balanced and spot the operation linking two equations.'], EQ + '9C_Equivalent_Equations_Slides.html', '9C · Equivalent equations', wb(55, 59), '9C', 607,
          ['PhET Equations 1 and 2 activities']),
 '9D': L_(['VC2M7A03'], 'Solving equations algebraically', ['Use **inverse operations** to solve one- and two-step equations.', '**Check** a solution by substituting.'],
          ['I can undo operations in reverse order, set out my work vertically and check.'], EQ + '9D_Solving_Equations_Algebraically_Slides.html', '9D · Solving equations algebraically', wb(60, 67), '9D', 613,
          ['One Step Equations 2 and 3']),
 '9E': L_(['VC2M7A03'], 'Equations with fractions', ['Solve equations with a **fraction** by multiplying both sides by the denominator.'],
          ['I can tell x/3 + 2 apart from (x + 2)/3 and solve both.'], EQ + '9E_Equations_with_Fractions_Slides.html', '9E · Equations with fractions', wb(68, 73), '9E', 619),
 '9F': L_(['VC2M7A03', 'VC2M7A02'], 'Equations with brackets', ['**Expand** brackets and collect like terms.', 'Solve equations with **brackets**.'],
          ['I can expand, collect like terms and solve what is left.'], EQ + '9F_Equations_with_Brackets_Slides.html', '9F · Equations with brackets', wb(74, 79), '9F', 624),
 '9G': L_(['VC2M7A01', 'VC2M7A06'], 'Using formulas', ['Understand that **formulas** are equations.', 'Apply a formula by substituting, then evaluating or solving.'],
          ['I can name the subject of a formula and solve for an unknown that is not the subject.'], EQ + '9G_Using_Formulas_Slides.html', '9G · Using formulas', wb(80, 85), '9G', 631,
          ['Rearranging Formulae 1 and 2']),
 '9H': L_(['VC2M7A03'], 'Using equations to solve problems', ['Apply equations to **real-world** situations.', 'Solve problems using equations.'],
          ['I can define a pronumeral, write the equation, solve it and answer the question.'], EQ + '9H_Using_Equations_to_Solve_Problems_Slides.html', '9H · Using equations to solve problems', wb(86, 91), '9H', 636,
          ['Forming Equations starter; Worded Problems 1 and 2']),
}
A['4E2'] = more(A['4E'], 'Dividing expressions & mixed practice', ['Simplify **quotients** by cancelling common factors.', 'Choose ×, ÷ and like-term rules in mixed questions.'],
                ['I can simplify 12ab ÷ 4a and tell when terms can be collected.'], ['The division examples of the [4E slides](4E_Multiplying_and_Dividing_Expressions_Slides.html)'],
                [tbk('4E', 257) + ' — Problem-solving and Reasoning rows'])
A['4F2'] = more(A['4F'], 'Expanding & simplifying', ['Expand two brackets and **collect like terms**.', 'Expand with a negative term outside the bracket.'],
                ['I can expand and simplify 3(x + 2) + 2(x − 1) = 5x + 4.'], ['The last examples of the [4F slides](4F_Expanding_Brackets_Slides.html)'], [tbk('4F', 265) + ' — Problem-solving and Reasoning rows'])
A['4G2'] = more(A['4G'], 'Algebraic modelling problems', ['Construct and apply expressions for **multi-step** problems.'], ['I can model a phone plan or a fence and use it to answer questions.'],
                ['Modelling problems from the [4G slides](4G_Applying_Algebra_Slides.html)'], [tbk('4G', 269) + ' — Problem-solving rows'])
A['9D2'] = more(A['9D'], 'Two-step equations', ['Solve **two-step** equations algebraically, undoing in reverse order.'], ['I can solve 3x + 5 = 20 and check by substituting.'],
                ['The two-step examples of the [9D slides](%s9D_Solving_Equations_Algebraically_Slides.html)' % EQ], [tbk('9D', 613) + ' — Medium column', 'PhET Equations 3 activity'])
A['9D3'] = more(A['9D'], 'Solving equations: practice & checking', ['Solve one- and two-step equations fluently and **check** every answer.'], ['I can solve and check a set of mixed equations.'],
                ['Mini-whiteboard practice'], [tbk('9D', 613) + ' — Spicy column', 'Two Step Equations 2 and 3'])
A['9F2'] = more(A['9F'], 'Equations with brackets: two brackets', ['Solve equations with **two brackets** or a bracket on each side.'], ['I can solve 2(x + 3) + 3(x − 1) = 23.'],
                ['The later examples of the [9F slides](%s9F_Equations_with_Brackets_Slides.html)' % EQ], [tbk('9F', 624) + ' — Medium/Spicy columns'])
A['9F3'] = more(A['9F'], 'Equations with brackets: problems', ['Write and solve equations with brackets from **worded problems**.'], ['I can write 2(l + 4) = 30 for a perimeter and solve it.'],
                ['Worded examples'], [tbk('9F', 624) + ' — Problem-solving rows'])
A['9G2'] = more(A['9G'], 'Formulas: solving for an unknown', ['Substitute into a formula and **solve** for a value that is not the subject.'], ['I can find the width from P = 2l + 2w.'],
                ['The solving examples of the [9G slides](%s9G_Using_Formulas_Slides.html)' % EQ], [tbk('9G', 631) + ' — Problem-solving rows'])
A['9H2'] = more(A['9H'], 'Problem solving with equations', ['Solve **multi-step** problems with equations and check the answer makes sense.'], ['I can solve an age or consecutive-number problem with an equation.'],
                ['Worded problems'], [tbk('9H', 636) + ' — Problem-solving and Reasoning rows', 'Worded Problem 2'])
A['AREV'] = lesson(['VC2M7A01', 'VC2M7A02'], 'Algebra review', ['Review every Algebra lesson.'], ['I can answer the Algebra review and fix my own errors.'],
                   ['Short reteach of the most-missed hinge questions'], ['[Algebra review](%s#page=41), workbook pp. 41–43' % WB], ['Self-check against the teacher copy'])
A['EREV'] = lesson(AT, 'Equations review', ['Review every Equations lesson.'], ['I can answer the Equations review and fix my own errors.'],
                   ['Short reteach'], ['[Equations review](%s#page=92), workbook pp. 92–93' % WB], ['Self-check against the teacher copy'])
A['CREV'] = lesson(AT, 'CAT review', ['Practise CAT-style questions across Algebra and Equations.'], ['I can answer the CAT review questions and know which lessons to revisit.'],
                   ['Reteach the most-missed ideas'], ['[CAT review](%s#page=94), workbook pp. 94–102' % WB], ['Self-check; CAT checklist'])
A['REVN'] = lesson(AT, 'Revision', ['Revise my weakest Algebra and Equations skills before CAT 5.'], ['I can choose and practise the questions I need.'],
                   ['Targeted reteach'], ['Cambridge Chapters 4 and 9 review questions', 'Mathspace revision tasks'], ['Exit ticket'])
A['CAT'] = lesson(AT, 'CAT 5 — Algebra and Equations', ['Show what I know across Algebra and Equations.'], ['I can show my working and check each solution.'],
                  [], ['Task and marking guide are staff-only and not on this site'], ['CAT 5 (Week 10)'], cat=True)

AL = {}
_alg = [('AL1', 'AL1_Simplify_Algebraic_Expressions_Slides.html', 'Simplify algebraic expressions', ['VC2M8A01'], ['Use the **order of operations** with pronumerals and algebraic fractions.'], ['I can simplify 4s + 9 × 5s = 49s.'], (4, 10)),
        ('AL2', 'AL2_Factorising_Numeric_Factors_Slides.html', 'Factorising with numeric factors', ['VC2M8A01'], ['**Factorise** by taking out the highest common numeric factor, including a negative.'], ['I can factorise 42t + 35 = 7(6t + 5).'], (11, 17)),
        ('AL3', 'AL3_The_Distributive_Law_Slides.html', 'The distributive law', ['VC2M8A01', 'VC2M9A02'], ['Expand harder brackets, then **expand and simplify** two brackets.'], ['I can expand and simplify x(x − 6) − 8(x + 7).'], (18, 24)),
        ('AL4', 'AL4_Binomial_Expansion_Slides.html', 'Binomial expansion', ['VC2M9A02'], ['Expand **binomial products** and squares of binomials.'], ['I can expand (x + 9)² = x² + 18x + 81.'], (25, 31)),
        ('AL5', 'AL5_Algebraic_Factors_Slides.html', 'Algebraic factors', ['VC2M8A01', 'VC2M10A01'], ['Find the HCF of algebraic terms and **factorise fully**.'], ['I can factorise 2ab² + 16ab = 2ab(b + 8).'], (32, 37)),
        ('AL6', 'AL6_Expanding_Binomial_Products_Slides.html', 'Expanding binomial products', ['VC2M9A02'], ['Expand (ax + b)(cx + d) and collect like terms.'], ['I can expand (5x − 2)(3x + 7).'], (38, 43)),
        ('AL7', 'AL7_Perfect_Squares_and_Difference_of_Two_Squares_Slides.html', 'Perfect squares & difference of two squares', ['VC2M9A02'], ['Expand **perfect squares** and the **difference of two squares**.'], ['I can expand (2x − 3)(2x + 3) = 4x² − 9.'], (44, 49)),
        ('AL8', 'AL8_Factorising_with_Common_Factors_Slides.html', 'Factorising with common factors', ['VC2M10A01'], ['Factorise with a common factor, including a **common bracket**.'], ['I can factorise 5(2x − 1) − x(2x − 1).'], (50, 55)),
        ('AL9', 'AL9_Factorising_the_Difference_of_Two_Squares_Slides.html', 'Factorising the difference of two squares', ['VC2M10A04'], ['Factorise a² − b², taking out a common factor first.'], ['I can factorise 2x² − 18 = 2(x + 3)(x − 3).'], (56, 60)),
        ('AL10', 'AL10_Factorising_by_Grouping_in_Pairs_Slides.html', 'Factorising by grouping', ['VC2M10A04'], ['Factorise four terms by **grouping in pairs**.'], ['I can factorise xy + 3x + 2y + 6.'], (61, 65)),
        ('AL11', 'AL11_Factorising_Monic_Quadratic_Trinomials_Slides.html', 'Factorising quadratic trinomials', ['VC2M9A02'], ['Factorise x² + bx + c with the **product and sum** rule.'], ['I can factorise x² − 5x − 14 = (x − 7)(x + 2).'], (66, 72))]
for c, h, t, codes, li, sc, pp in _alg:
    AL['a' + c] = al(c, h, t, codes, li, sc, pp, ab)
_eq = [('AL1', 'AL1_Equations_with_Pronumerals_on_Both_Sides_Slides.html', 'Equations with pronumerals on both sides', ['VC2M8A02'], ['Gather the pronumeral terms on one side, then solve; include **brackets**.'], ['I can solve 3(x + 2) = x + 14.'], (73, 80)),
       ('AL2', 'AL2_Linear_Inequalities_Slides.html', 'Linear inequalities', ['VC2M8A02', 'VC2M10A08'], ['Solve **inequalities**, reversing the sign for a negative, and graph them.'], ['I can solve −3x ≤ 12 (x ≥ −4).'], (81, 87)),
       ('AL3', 'AL3_Rearranging_Formulas_Slides.html', 'Rearranging formulas', ['VC2M8A01', 'VC2M10A05'], ['Change the **subject** of a formula, undoing in reverse order.'], ['I can make t the subject of v = u + at.'], (88, 94))]
for c, h, t, codes, li, sc, pp in _eq:
    AL['e' + c] = al(c, EQ + h, t, codes, li, sc, pp, ab)

AWEEKS = {3: '3 (T3) · from 26 Jul', 4: '4 (T3) · from 2 Aug', 5: '5 (T3) · from 9 Aug', 6: '6 (T3) · from 16 Aug', 7: '7 (T3) · from 23 Aug',
          8: '8 (T3) · from 30 Aug', 9: '9 (T3) · from 6 Sep', 10: '10 (T3) · from 13 Sep'}
AWL = [3] * 4 + [4] * 4 + [5] * 3 + [6] * 4 + [7] * 4 + [8] * 3 + [9] * 3 + [10] * 4
A_STD = number([A[k] for k in ['4A', '4B', '4C', '4D', '4E', '4E2', '4F', '4F2', '4G', '4G2', 'AREV',
                               '9A', '9B', '9C', '9D', '9D2', '9D3', '9E', '9F', '9F2', '9F3', '9G', '9G2', '9H', '9H2', 'EREV', 'CREV', 'REVN', 'CAT']], AWEEKS, AWL)
A_ACE = number([
 merge('Introduction to algebra; substituting', [A['4A'], A['4B']], ['Use the **terminology** of algebra and write expressions from words.', '**Substitute** and evaluate.'], ['I can write k + 5 for “5 more than k” and evaluate 3a + 2 when a = 4.']),
 merge('Equivalent expressions & like terms', [A['4C'], A['4D']], ['Test **equivalence** with a table of values.', 'Simplify by **collecting like terms**.'], ['I can show 2x + 3x and 5x are equivalent and simplify 4a + 3b − a.']),
 AL['aAL1'],
 A['4E'],
 AL['aAL2'],
 A['4F'],
 AL['aAL3'],
 AL['aAL4'],
 AL['aAL5'],
 A['4G'],
 dict(A['AREV'], guided=A['AREV']['guided'] + ['Extension: AL6 Expanding binomial products in the above-level workbook']),
 merge('Equations: introduction & inspection', [A['9A'], A['9B']], ['Tell an equation from an expression; decide if it is true.', 'Find a solution by **inspection**.'], ['I can test a value in both sides and solve 2x + 1 = 11 by inspection.']),
 merge('Equivalent equations & solving algebraically', [A['9C'], A['9D']], ['Keep an equation **balanced**.', 'Solve one- and two-step equations with **inverse operations**.'], ['I can solve 3x + 5 = 20 and check it.']),
 A['9D2'],
 A['9E'],
 A['9F'],
 AL['eAL1'],
 AL['aAL6'],
 A['9G'],
 AL['eAL3'],
 A['9H'],
 A['9H2'],
 AL['eAL2'],
 AL['aAL7'],
 AL['aAL8'],
 dict(A['EREV'], guided=A['EREV']['guided'] + ['Extension: AL9–AL11 (factorising) in the above-level workbook']),
 A['CREV'],
 dict(A['REVN'], guided=A['REVN']['guided'] + ['Above-level booklet: unfinished Reasoning questions (13–15)']),
 A['CAT'],
], AWEEKS, AWL)

ADATES = ('Dated to the **2027 course outline**: Algebra in Term 3 Weeks 3–5 and Equations in Weeks 6–10, at most 4 lessons a week. Week 5 has a PL day (Wed) and Weeks 8–9 have PTSC days (Thu, Fri), '
          'so those are 3-lesson weeks; CAT 5 is the last lesson of Week 10.')
A_COMMON = dict(theme='theme-maths', accent='24576F', back='./', backLabel='Back to Algebra', curricDots=True,
  achievement=[dict(strand='Algebra', text=ACH['Algebra'])],
  prepare=['Algebra tiles or cups-and-counters for like terms and equations; mini-whiteboards every lesson.', 'Every deck opens with a five-question warm-up on the lesson before.'],
  review=['Hinge question in every deck before independent work; exit ticket at the end of every lesson.',
          '[Algebra review](%s#page=41), [Equations review](%s#page=92) and [CAT review](%s#page=94) in the workbook.' % (WB, WB, WB)],
  diff=DIFF + ['Balance and flow-diagram models for equations; algebra tiles for expanding and collecting like terms.'],
  print=[dict(text='Student workbook — Algebra and Equations (A4, 102 pp.)', href=WB), dict(text='Workbook page with every lesson’s pages', href='workbook.html')])
a_std = dict(A_COMMON, slug='algebra', unit='Algebra and Equations',
  length='2027 · Term 3, Weeks 3–10 · 29 lessons, at most 4 a week · CAT 5 (Algebra and Equations) in Week 10',
  description='One plan for the two units that share CAT 5. In Algebra, students learn the language of algebra, substitute, find equivalent expressions, collect like terms, multiply and divide terms, expand brackets and model situations with expressions. In Equations, they solve one- and two-step equations by inspection and with inverse operations, including fractions and brackets, use formulas and solve worded problems. The plan follows the faculty’s Algebra and Equations (non ACE) unit planners.',
  descriptors=[dict(code=c, text=desc(c)) for c in AT],
  extension=['The [ACE plan](planner-ace.html) weaves the above-level decks into both units for the above-level class.',
             'The above-level decks (Algebra AL1–AL11, Equations AL1–AL3) and the [above-level workbook](%s) for individual students working beyond Year 7.' % AB],
  notes=['This is the **standard plan**, following the faculty’s Algebra and Equations (non ACE) unit planners. The plan is shared by the Algebra and the Equations pages.', ADATES,
         'The faculty Algebra planner has 12 lessons; here 11 (4D is one lesson, 4E two), so the Algebra review fits before Equations.'],
  lessons=A_STD)
a_ace = dict(A_COMMON, slug='algebra-ace', unit='Algebra and Equations — ACE (above level)',
  length='2027 · Term 3, Weeks 3–10 · 29 lessons, the same as the standard plan · CAT 5 in Week 10',
  description='The ACE class learns every at-level idea of Algebra and Equations faster (pairs of at-level decks are taken together), with eleven above-level lessons woven in: the faculty planner’s Year 8–9 algebra lessons (AL1–AL5) straight after the skills they extend, then expanding binomials, perfect squares and factorising (AL6–AL8), equations with pronumerals on both sides, rearranging formulas and inequalities (Equations AL1–AL3). AL9–AL11 are extension work. Students sit the same CAT 5 as every Year 7 class.',
  descriptors=[dict(code=c, text=desc(c)) for c in AT] + [dict(code=c, text='(Level %s) %s' % (c[4:].split('A')[0], desc(c)), above=True) for c in ABOVE],
  descColumns=True,
  extension=['AL9–AL11 (difference of two squares, grouping, quadratic trinomials) in the above-level workbook for students who finish early.', 'Reasoning questions 13–15 in every above-level booklet lesson.'],
  notes=ace_notes(AB, '1, 2, 12 and 13', ADATES),
  print=A_COMMON['print'] + [dict(text='Above-level workbook — Algebra and Equations (A4, 94 pp.)', href=AB)],
  lessons=A_ACE)

# =================================================================== GEOMETRY AND MEASUREMENT
GWB = '../booklet/Geometry_and_Measurement_Workbook_Yr7.pdf'
GAB = '../booklet/Geometry_and_Measurement_Above_Level_Yr7.pdf'
gwb, gab = pages(GWB, 'Workbook'), pages(GAB, 'Above-level workbook')
GAT = ['VC2M7SP01', 'VC2M7SP02', 'VC2M7SP03', 'VC2M7M04', 'VC2M7M05', 'VC2M7M01', 'VC2M7M02', 'VC2M7M03']
GABOVE = ['VC2M8SP01', 'VC2M8SP02', 'VC2M9SP02', 'VC2M8M03', 'VC2M8M04', 'VC2M8M05', 'VC2M8M06', 'VC2M8M07']
ME = '../measurement/'
G = {
 '7A': L_(['VC2M7SP01'], 'Points, lines, intervals & angles', ['Use the terms point, line, ray, segment, vertex correctly; **name** angles from diagrams.', '**Classify, measure and draw** angles with a protractor.'],
          ['I can name ∠ABC with the vertex in the middle and measure it.'], '7A_Points_Lines_Intervals_and_Angles_Slides.html', '7A · Points, lines, intervals & angles', gwb(4, 10), '7A', 410,
          ['Geometry pre-test; Measuring Angles Interactive', '7 Maths – Geometry – Worksheet – Classifying Angles']),
 '7B': L_(['VC2M7SP02', 'VC2M7M05'], 'Adjacent & vertically opposite angles', ['Use **complementary, supplementary, vertically opposite** and perpendicular.', 'Find angles at a point using 90°, 180° and 360°.'],
          ['I know vertically opposite angles are equal and calculate exactly.'], '7B_Adjacent_and_Vertically_Opposite_Angles_Slides.html', '7B · Adjacent & vertically opposite angles', gwb(11, 16), '7B', 417,
          ['Worksheets: Angles on a Straight Line; Angles in a Revolution (core / extend / strengthen)']),
 '7C': L_(['VC2M7M04'], 'Transversals & parallel lines', ['Use **corresponding, alternate and co-interior** angles.', 'Decide whether two lines are parallel using angles.'],
          ['I recognise the F, Z and C shapes and give reasons.'], '7C_Transversal_and_Parallel_Lines_Slides.html', '7C · Transversals & parallel lines', gwb(17, 23), '7C', 426,
          ['Colouring Angles Formed by Parallel Lines starter; parallel lines worksheet']),
 '7D': L_(['VC2M7M04'], 'Compound problems with parallel lines', ['Combine parallel-line facts with other angle properties, step by step.'], ['I find a helper angle, give its reason, then the target angle.'],
          '7D_Compound_Problems_with_Parallel_Lines_Slides.html', '7D · Compound problems with parallel lines', gwb(24, 27), '7D', 432),
 '7E': L_(['VC2M7SP02'], 'Classifying & constructing triangles', ['**Classify** triangles by sides and angles.', '**Construct** triangles with ruler, protractor and compasses.'],
          ['I give both names for a triangle and construct one from three sides.'], '7E_Classifying_and_Constructing_Triangles_Slides.html', '7E · Classifying & constructing triangles', gwb(28, 34), '7E', 440),
 '7F': L_(['VC2M7SP02'], 'Classifying quadrilaterals & polygons', ['Decide **convex/non-convex** and **regular/irregular**; name polygons.', 'Classify **quadrilaterals** from a diagram or description.'],
          ['I read tick marks and arrows to name a quadrilateral.'], '7F_Classifying_Quadrilaterals_and_Polygons_Slides.html', '7F · Classifying quadrilaterals & polygons', gwb(35, 39), '7F', 447),
 '7G': L_(['VC2M7M05'], 'Angle sum of a triangle', ['Use the **180°** angle sum of a triangle and find exterior angles.', 'Find a polygon’s angle sum by splitting it into triangles.'],
          ['I write a + b + c = 180 and solve for the missing angle.'], '7G_Angle_Sum_of_a_Triangle_Slides.html', '7G · Angle sum of a triangle', gwb(40, 44), '7G', 456),
 '7H': L_(['VC2M7SP02'], 'Symmetry', ['Find **lines of symmetry** and the **order of rotational symmetry**.'], ['I know no rotational symmetry means order 1.'],
          '7H_Symmetry_Slides.html', '7H · Symmetry', gwb(45, 50), '7H', 462),
 '7I': L_(['VC2M7SP03'], 'Reflection & rotation', ['**Reflect** a shape in a mirror line and **rotate** it about a point.', 'Give image coordinates with dash notation.'],
          ['I keep each image point the same distance from the mirror.'], '7I_Reflection_and_Rotation_Slides.html', '7I · Reflection & rotation', gwb(51, 58), '7I', 469),
 '7J': L_(['VC2M7SP03'], 'Translation', ['**Translate** a shape and describe a translation.', 'Work out image coordinates by shifting x and y.'], ['I shift every vertex the same way.'],
          '7J_Translation_Slides.html', '7J · Translation', gwb(59, 63), '7J', 479),
 '10A': L_(['VC2M7M01'], 'Metric units of length', ['Choose sensible units and **convert** between mm, cm, m and km.'], ['I multiply to a smaller unit and divide to a larger one.'],
           ME + '10A_Metric_Units_of_Length_Slides.html', '10A · Metric units of length', gwb(67, 72), '10A', 655,
           ['Significant Digits Riddle; Heights and Lengths group task; Converting Lengths worksheets', 'Mathspace Topic 12 · Unit conversion']),
 '10B': L_(['VC2M7M01'], 'Perimeter', ['Find the **perimeter** of shapes, including missing sides of composite shapes.'], ['I use the same unit for every side and go all the way round.'],
           ME + '10B_Perimeter_Slides.html', '10B · Perimeter', gwb(73, 77), '10B', 661, ['Mathspace Topic 12 · Perimeter']),
 '10C': L_(['VC2M7M03'], 'Circles, π & circumference', ['Name the parts of a circle and explain **π**.', 'Find the circumference with C = πD or C = 2πr.'], ['I choose C = πD or 2πr and round sensibly.'],
           ME + '10C_Circles_Pi_and_Circumference_Slides.html', '10C · Circles, π & circumference', gwb(78, 82), '10C', 668),
 '10D': L_(['VC2M7M03'], 'Arc length & perimeter of sectors', ['Find an **arc length** from the angle at the centre, and a sector’s perimeter.'], ['I use (θ ÷ 360) × πD and add two radii.'],
           ME + '10D_Arc_Length_and_Perimeter_of_Sectors_Slides.html', '10D · Arc length & sectors', gwb(83, 89), '10D', 676, ['Alternative deck: [10D Pizza Party Edition](%s10D2_Arc_Length_Pizza_Party_Edition_Slides.html)' % ME]),
 '10E': L_(['VC2M7M01'], 'Units of area & area of rectangles', ['Find the **area** of rectangles and squares; convert area units.'], ['I use A = l × w and square units.'],
           ME + '10E_Units_of_Area_and_Area_of_Rectangles_Slides.html', '10E · Units of area & rectangles', gwb(90, 94), '10E', 683, ['Area of Rectangle worksheet; extension: area and student estimation']),
 '10F': L_(['VC2M7M01'], 'Area of parallelograms', ['Find the area of a **parallelogram** with A = b × h.'], ['I use the perpendicular height, never the slant.'],
           ME + '10F_Area_of_Parallelograms_Slides.html', '10F · Area of parallelograms', gwb(95, 100), '10F', 689),
 '10G': L_(['VC2M7M01'], 'Area of triangles', ['Find the area of a **triangle** with A = ½bh.'], ['I always include the ½ and use the perpendicular height.'],
           ME + '10G_Area_of_Triangles_Slides.html', '10G · Area of triangles', gwb(101, 105), '10G', 695, ['Area of Triangle worksheet; homework sheets 1 and 2']),
 '10H': L_(['VC2M7M01'], 'Area of composite shapes', ['Split a **composite** shape and add, or subtract a missing piece.'], ['I find missing lengths first and give the total in square units.'],
           ME + '10H_Area_of_Composite_Shapes_Slides.html', '10H · Area of composite shapes', gwb(106, 110), '10H', 703, ['Area Riddle', 'Mathspace Topic 12 · Area of composite shapes']),
 '10I': L_(['VC2M7M02'], 'Volume of rectangular prisms', ['Find the **volume** of a rectangular prism with V = l × w × h.'], ['I see the solid as layers and use cubic units.'],
           ME + '10I_Volume_of_Rectangular_Prisms_Slides.html', '10I · Volume of rectangular prisms', gwb(111, 116), '10I', 710, ['Shape templates; homework sheet 3']),
 '10J': L_(['VC2M7M02'], 'Volume of triangular prisms', ['Find the volume of a **triangular prism**: cross-section area × length.'], ['I keep the ½ and answer in cubic units.'],
           ME + '10J_Volume_of_Triangular_Prisms_Slides.html', '10J · Volume of triangular prisms', gwb(117, 121), '10J', 718,
           ['Alternative: [10I–J combined deck](%s10IJ_Volume_of_Prisms_Combined_Slides.html); [Volume of Prisms worksheet](%sVolume_of_Prisms_Worksheet.pdf)' % (ME, ME)]),
}
G['7C2'] = more(G['7C'], 'Parallel lines: finding angles', ['Find angles where a transversal crosses parallel lines, giving **reasons**.'], ['I name the angle relationship for every step.'],
                ['The later examples of the [7C slides](7C_Transversal_and_Parallel_Lines_Slides.html)'], [tbk('7C', 426) + ' — Medium/Spicy columns'])
G['10C2'] = more(G['10C'], 'Circumference problems', ['Use circumference to solve **problems** (wheels, tracks, finding the radius).'], ['I find the diameter from the circumference.'],
                 ['Problem examples from the [10C slides](%s10C_Circles_Pi_and_Circumference_Slides.html)' % ME], [tbk('10C', 668) + ' — Problem-solving rows'])
G['10H2'] = more(G['10H'], 'Composite area problems', ['Solve **practical** composite-area problems (rooms, gardens, paths).'], ['I choose the addition or subtraction method and justify it.'],
                 ['Worked problems'], [tbk('10H', 703) + ' — Problem-solving rows'])
G['GREV'] = lesson(['VC2M7SP01', 'VC2M7SP02', 'VC2M7SP03', 'VC2M7M04', 'VC2M7M05'], 'Geometry review', ['Review every Geometry lesson.'], ['I can answer the Geometry review and fix my own errors.'],
                   ['Short reteach of the most-missed hinge questions'], ['[Geometry review](%s#page=64), workbook pp. 64–66' % GWB, 'Cambridge Chapter 2 review (progress quiz)'], ['Self-check against the teacher copy'])
G['MREV'] = lesson(GAT, 'Measurement review & CAT review', ['Review Measurement, then CAT-style questions across both units.'], ['I can answer the review questions and know what to revisit.'],
                   ['Reteach the most-missed ideas'], ['[Measurement review](%s#page=122), workbook pp. 122–123' % GWB, '[CAT review](%s#page=124), workbook pp. 124–135' % GWB, 'Measurement Revision worksheets'],
                   ['Self-check; CAT checklist'])
G['CAT'] = lesson(GAT, 'CAT 6 — Geometry and Measurement', ['Show what I know across Geometry and Measurement.'], ['I can show my working, give reasons and use units.'],
                  [], ['Task and [marking rubric](../cat6/rubric.html) (rubric only; the task is staff-only)'], ['CAT 6 (Week 7)'], cat=True)
GL = {}
for c, h, t, codes, li, sc, pp in [
    ('AL1', 'AL1_Angle_Sums_of_Polygons_Slides.html', 'Angle sums of polygons', ['VC2M8SP02'], ['Find interior angle sums with **(n − 2) × 180°**, regular polygon angles and exterior angles.'], ['I can find each angle of a regular octagon (135°).'], (4, 11)),
    ('AL2', 'AL2_Congruent_Triangles_Slides.html', 'Congruent triangles', ['VC2M8SP01'], ['Use the congruence tests **SSS, SAS, AAS, RHS**.'], ['I can choose the test and find a missing angle.'], (12, 19)),
    ('AL3', 'AL3_Properties_of_Quadrilaterals_Slides.html', 'Properties of quadrilaterals', ['VC2M8SP02', 'VC2M8SP01'], ['Establish quadrilateral properties with parallel lines and **congruent triangles**.'], ['I can find every angle of a parallelogram from one angle.'], (20, 26)),
    ('AL4', 'AL4_Enlargements_and_Similar_Figures_Slides.html', 'Enlargements & similar figures', ['VC2M9SP02', 'VC2M8SP01'], ['Enlarge by a **scale factor** and use similarity to find lengths.'], ['I can find a missing side of similar triangles.'], (27, 35))]:
    GL['g' + c] = al(c, h, t, codes, li, sc, pp, gab)
for c, h, t, codes, li, sc, pp in [
    ('AL1', 'AL1_Area_of_a_Circle_Slides.html', 'Area of a circle', ['VC2M8M03'], ['Find the **area of a circle** and of semicircles with A = πr².'], ['I can find the area of a circle with diameter 10 cm.'], (36, 42)),
    ('AL2', 'AL2_Pythagoras_Theorem_Slides.html', 'Pythagoras’ theorem', ['VC2M8M06'], ['Use **Pythagoras’ theorem** to find a hypotenuse or a shorter side.'], ['I can find the height a 5 m ladder reaches.'], (43, 49)),
    ('AL3', 'AL3_Rates_Slides.html', 'Rates', ['VC2M8M05'], ['Use **rates** and unit prices to compare quantities.'], ['I can find the better buy.'], (50, 56)),
    ('AL4', 'AL4_Time_Duration_and_Time_Zones_Slides.html', 'Time, duration & time zones', ['VC2M8M04'], ['Work with **12- and 24-hour time**, durations and time zones.'], ['I can find a flight’s arrival time across time zones.'], (57, 63)),
    ('AL5', 'AL5_Modelling_Rates_and_Distance_Time_Slides.html', 'Modelling: rates & distance–time', ['VC2M8M07'], ['Model with rates and **distance–time graphs**.'], ['I can describe a journey from its graph.'], (64, 70))]:
    GL['m' + c] = al(c, ME + h, t, codes, li, sc, pp, gab)

GWEEKS = {1: '1 (T4) · from 4 Oct', 2: '2 (T4) · from 11 Oct', 3: '3 (T4) · from 18 Oct', 4: '4 (T4) · from 25 Oct', 5: '5 (T4) · from 1 Nov', 6: '6 (T4) · from 8 Nov', 7: '7 (T4) · from 15 Nov'}
GWL = [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4 + [5] * 3 + [6] * 4 + [7] * 3
G_STD = number([G[k] for k in ['7A', '7B', '7C', '7C2', '7D', '7E', '7F', '7G', '7H', '7I', '7J', 'GREV',
                               '10A', '10B', '10C', '10C2', '10D', '10E', '10F', '10G', '10H', '10H2', '10I', '10J', 'MREV', 'CAT']], GWEEKS, GWL)
G_ACE = number([
 merge('Points, lines & angles; adjacent & vertically opposite', [G['7A'], G['7B']], ['Name, classify, measure and draw angles.', 'Use complementary, supplementary and vertically opposite angles.'], ['I can find angles at a point with reasons.']),
 merge('Parallel lines & compound problems', [G['7C'], G['7D']], ['Use **corresponding, alternate and co-interior** angles.', 'Chain angle facts in compound problems.'], ['I can find an angle in two steps, giving each reason.']),
 G['7E'], G['7F'], G['7G'],
 GL['gAL1'], GL['gAL2'], GL['gAL3'],
 merge('Symmetry, reflection & rotation', [G['7H'], G['7I']], ['Find lines and order of **symmetry**.', '**Reflect** and **rotate** shapes, with image coordinates.'], ['I can reflect a shape in a line and give the image coordinates.']),
 G['7J'],
 GL['gAL4'],
 G['GREV'],
 merge('Metric units & perimeter', [G['10A'], G['10B']], ['Convert between metric units of length.', 'Find perimeters, including composite shapes.'], ['I can convert 3.2 km to m and find a composite perimeter.']),
 G['10C'], G['10D'],
 merge('Area of rectangles & parallelograms', [G['10E'], G['10F']], ['Find areas of rectangles and **parallelograms**; convert area units.'], ['I can find a parallelogram’s area with the perpendicular height.']),
 merge('Area of triangles & composite shapes', [G['10G'], G['10H']], ['Find the area of **triangles** and **composite** shapes.'], ['I can split a composite shape and add the parts.']),
 GL['mAL1'], GL['mAL2'],
 lesson(['VC2M7M02'], 'Volume of prisms', ['Find the volume of **rectangular and triangular prisms**: V = cross-section area × length.'], ['I find the cross-section area first, then multiply by the length.'],
        [deck(ME + '10IJ_Volume_of_Prisms_Combined_Slides.html', '10I–J · Volume of prisms (combined)')], [gwb(111, 121), tbk('10I', 710) + ' and **10J** from p. 718', '[Volume of Prisms worksheet](%sVolume_of_Prisms_Worksheet.pdf)' % ME]),
 GL['mAL3'], GL['mAL4'], GL['mAL5'],
 G['MREV'],
 lesson(GAT, 'CAT preparation', ['Practise CAT-style problems across both units.'], ['I can choose the right formula or angle fact and give reasons.'],
        ['Reteach chosen from the CAT review'], ['Above-level booklet: unfinished Reasoning questions (13–15)', 'Cambridge Chapter 10 Problems and challenges'], ['Exit ticket']),
 G['CAT'],
], GWEEKS, GWL)

GDATES = ('Dated to the **2027 course outline**: Geometry in Term 4 Weeks 1–3 and Measurement in Weeks 4–7, at most 4 lessons a week. Week 5 has a PPD (Mon) and Melbourne Cup (Tue), and Week 7 a PPD (Tue), '
          'so those are 3-lesson weeks; CAT 6 is the last lesson of Week 7. Week 8 is the buffer week (not planned).')
G_COMMON = dict(theme='theme-maths', accent='24576F', back='./', backLabel='Back to Geometry', curricDots=True,
  achievement=[dict(strand='Measurement', text=ACH['Measurement']), dict(strand='Space', text=ACH['Space'])],
  prepare=['Protractors, rulers and compasses for Geometry; metre rulers, trundle wheel and centimetre cubes for Measurement.', 'Every deck opens with a five-question warm-up on the lesson before.'],
  review=['Hinge question in every deck before independent work; exit ticket at the end of every lesson.',
          '[Geometry review](%s#page=64), [Measurement review](%s#page=122) and [CAT review](%s#page=124) in the workbook; the [CAT 6 rubric](../cat6/rubric.html).' % (GWB, GWB, GWB)],
  diff=DIFF + ['Dynamic geometry (GeoGebra) for angle and transformation work; physical models for area and volume.'],
  print=[dict(text='Student workbook — Geometry and Measurement (A4, 135 pp.)', href=GWB), dict(text='Workbook page with every lesson’s pages', href='workbook.html')])
g_std = dict(G_COMMON, slug='geometry', unit='Geometry and Measurement',
  length='2027 · Term 4, Weeks 1–7 · 26 lessons, at most 4 a week · CAT 6 (Geometry and Measurement) in Week 7',
  description='One plan for the two units that share CAT 6. In Geometry, students name and measure angles, use angle relationships with parallel lines, classify triangles and quadrilaterals, use the angle sum of a triangle, and work with symmetry and transformations. In Measurement, they convert units, find perimeters and circumferences, arc lengths, areas of rectangles, parallelograms, triangles and composite shapes, and volumes of prisms. The plan follows the faculty’s Geometry and Measurement unit planners.',
  descriptors=[dict(code=c, text=desc(c)) for c in GAT],
  extension=['The [ACE plan](planner-ace.html) weaves the above-level decks into both units for the above-level class.',
             'The above-level decks (Geometry AL1–AL4, Measurement AL1–AL5) and the [above-level workbook](%s) for individual students working beyond Year 7.' % GAB],
  notes=['This is the **standard plan**, following the faculty’s Geometry and Measurement unit planners. The plan is shared by the Geometry and the Measurement pages.', GDATES,
         'The faculty Geometry planner gives 7A and 7B two lessons each and ends with a topic test; here they have one each, and CAT 6 covers both units.'],
  lessons=G_STD)
g_ace = dict(G_COMMON, slug='geometry-ace', unit='Geometry and Measurement — ACE (above level)',
  length='2027 · Term 4, Weeks 1–7 · 26 lessons, the same as the standard plan · CAT 6 in Week 7',
  description='The ACE class learns every at-level idea of Geometry and Measurement faster (several pairs of at-level decks are taken together), with nine above-level lessons woven in: polygon angle sums, congruent triangles and quadrilateral properties after the triangle angle sum, enlargement and similarity after translations; then the area of a circle and Pythagoras’ theorem after area, and rates, time zones and distance–time modelling after volume. Students sit the same CAT 6 as every Year 7 class.',
  descriptors=[dict(code=c, text=desc(c)) for c in GAT] + [dict(code=c, text='(Level %s) %s' % (c[4], desc(c)), above=True) for c in GABOVE],
  descColumns=True,
  extension=['Reasoning questions 13–15 in every above-level booklet lesson; the Spicy textbook columns.', 'Week 8 (buffer week): an above-level lesson that was squeezed, or a geometry construction task.'],
  notes=ace_notes(GAB, '1, 2, 9, 13, 16, 17 and 20', GDATES),
  print=G_COMMON['print'] + [dict(text='Above-level workbook — Geometry and Measurement (A4, 70 pp.)', href=GAB)],
  lessons=G_ACE)

# =================================================================== PROBABILITY
PWB = '../booklet/Probability_Workbook_Yr7.pdf'
PAB = '../booklet/Probability_Above_Level_Yr7.pdf'
pwb, pab = pages(PWB, 'Workbook'), pages(PAB, 'Above-level workbook')
PAT = ['VC2M7P01', 'VC2M7P02']
PABOVE = ['VC2M8P01', 'VC2M8P02', 'VC2M9P01', 'VC2M9P02']
P = {
 '8G': L_(['VC2M7P01'], 'Describing probability', ['Describe likelihood: impossible, unlikely, even chance, likely, certain.', 'Use **experiment, trial, outcome, event, sample space**; list the sample space.'],
          ['I place an event on the 0–1 scale and list every outcome.'], '8G_Describing_Probability_Slides.html', '8G · Describing probability', pwb(4, 10), '8G', 560, ['Mathspace Topic 12 · Describing probability; 8.01']),
 '8H': L_(['VC2M7P01'], 'Theoretical probability', ['Find the **theoretical probability** of a single-step event as a fraction, decimal or percentage.'], ['I use favourable ÷ total and simplify.'],
          '8H_Theoretical_Probability_Slides.html', '8H · Theoretical probability', pwb(11, 16), '8H', 569, ['Mathspace Topic 12 · Theoretical probability; 8.02']),
 '8I': L_(['VC2M7P02'], 'Experimental probability', ['Find **experimental** probability and the **expected number** of times an event happens.', 'Explain why more trials give a better estimate.'],
          ['I use frequency ÷ trials and P × trials.'], '8I_Experimental_Probability_Slides.html', '8I · Experimental probability', pwb(17, 21), '8I', 574,
          ['Games: Dice Difference, Prisoners, Greedy Pig, Beetle', 'Mathspace 8.03']),
 'L8': L_(['VC2M7P01'], 'Two-step experiments', ['List the sample space for a **two-step** experiment with a table or tree.'], ['I know HT and TH are different and use a 6 × 6 grid for two dice.'],
          'L8_Two-Step_Experiments_Slides.html', 'L8 · Two-step experiments', pwb(22, 27), '8I', 574, ['Probability worksheet (multi-stage events)']),
}
P['8I2'] = more(P['8I'], 'Experiments & simulations', ['Run repeated **experiments and simulations** and compare with the theoretical probability.'], ['I can pool class results and explain the difference.'],
                ['Class simulation (coins, dice, spinners or a spreadsheet)'], [tbk('8I', 574) + ' — Problem-solving rows', 'Mathspace 8.03'])
P['REV'] = lesson(PAT, 'Probability review', ['Review every Probability lesson.'], ['I can answer the review and CAT review questions and fix my errors.'],
                  ['Short reteach'], ['[Probability review](%s#page=28), workbook p. 28' % PWB, '[CAT review](%s#page=29), workbook pp. 29–31' % PWB, 'Topic 12 extension: problem solving; Venn diagram investigations'], ['Self-check against the teacher copy'])
P['SREV'] = lesson(PAT, 'Semester 2 revision', ['Revise the Semester 2 units: directed numbers, algebra and equations, geometry and measurement, probability.'], ['I can find and practise my weakest topics.'],
                   ['Reteach chosen from CAT 4–6 results'], ['Mixed revision from each workbook’s review pages'], ['Revision checklist'])
P['SEM'] = lesson(PAT, 'Semester 2 Topic Test', ['Show what I know across Semester 2.'], ['I can show my working and check my answers.'], [], ['Test paper is staff-only and not on this site'], ['Semester 2 Topic Test (Week 10)'], cat=True)
PL = {}
for c, h, t, codes, li, sc, pp in [
    ('AL1', 'AL1_Complementary_Events_Slides.html', 'Complementary events', ['VC2M8P01'], ['Use **P(not A) = 1 − P(A)**, including “at least one”.'], ['I can find P(at least one head) with two coins.'], (4, 10)),
    ('AL2', 'AL2_Trees_Tables_and_Venn_Diagrams_Slides.html', 'Trees, tables & Venn diagrams', ['VC2M8P02', 'VC2M9P01'], ['Use **tree diagrams, two-way tables and Venn diagrams**, with and without replacement.'], ['I can find P(red then red) without replacement.'], (11, 18)),
    ('AL3', 'AL3_Compound_Events_Slides.html', 'Compound events', ['VC2M9P02'], ['Find probabilities with **“and”** and inclusive or exclusive **“or”**; design a simulation.'], ['I can find P(sport or music) from a Venn diagram.'], (19, 26))]:
    PL[c] = al(c, h, t, codes, li, sc, pp, pab)
PWEEKS = {9: '9 (T4) · from 29 Nov', 10: '10 (T4) · from 6 Dec'}
PWL = [9] * 4 + [10] * 4
P_STD = number([P[k] for k in ['8G', '8H', '8I', '8I2', 'L8', 'REV', 'SREV', 'SEM']], PWEEKS, PWL)
P_ACE = number([merge('Describing & theoretical probability', [P['8G'], P['8H']], ['Use the language of chance and list sample spaces.', 'Find **theoretical** probabilities.'], ['I can find P(even) on a die and place it on the 0–1 scale.']),
                P['8I'], P['L8'], PL['AL1'], PL['AL2'], PL['AL3'],
                dict(P['REV'], title='Probability review & Semester 2 revision', guided=P['REV']['guided'][:2] + ['Above-level booklet: unfinished Reasoning questions', 'Mixed Semester 2 revision']),
                P['SEM']], PWEEKS, PWL)
PDATES = 'Dated to the **2027 course outline**: Term 4 Weeks 9–10, 4 lessons a week, with the Semester 2 Topic Test last.'
P_COMMON = dict(theme='theme-maths', accent='24576F', back='./', backLabel='Back to Probability', curricDots=True,
  achievement=[dict(strand='Probability', text=ACH['Probability'])],
  prepare=['Coins, dice, spinners and a spreadsheet or simulation tool for experiments.', 'Every deck opens with a five-question warm-up on the lesson before.'],
  review=['Hinge question in every deck before independent work; exit ticket at the end of every lesson.', '[Probability review](%s#page=28) and [CAT review](%s#page=29) in the workbook.' % (PWB, PWB)],
  diff=DIFF + ['Physical experiments before formulas; pool class data for large-trial results.'],
  print=[dict(text='Student workbook — Probability (A4, 31 pp.)', href=PWB), dict(text='Workbook page with every lesson’s pages', href='workbook.html')])
p_std = dict(P_COMMON, slug='probability', unit='Probability',
  length='2027 · Term 4, Weeks 9–10 · 8 lessons, 4 a week · Semester 2 Topic Test in Week 10',
  description='Students describe chance with the language of probability and sample spaces, find theoretical probabilities for single-step events, run experiments and simulations to find experimental probabilities and expected numbers, and list outcomes of two-step experiments. The plan follows the faculty’s Probability unit planner and ends the year with the Semester 2 Topic Test.',
  descriptors=[dict(code=c, text=desc(c)) for c in PAT],
  extension=['The [ACE plan](planner-ace.html) weaves the above-level decks into this unit for the above-level class.',
             'The above-level decks (AL1–AL3) and the [above-level workbook](%s) for individual students working beyond Year 7.' % PAB],
  notes=['This is the **standard plan**, following the faculty’s Probability unit planner (8G, 8H, 8I and multi-stage events).', PDATES,
         'The faculty planner gives 8G and 8H two lessons each; here they have one each so that revision fits before the Semester 2 Topic Test.'],
  lessons=P_STD)
p_ace = dict(P_COMMON, slug='probability-ace', unit='Probability — ACE (above level)',
  length='2027 · Term 4, Weeks 9–10 · 8 lessons, the same as the standard plan · Semester 2 Topic Test in Week 10',
  description='The ACE class learns every at-level idea of Probability faster, then the three above-level lessons from the faculty planner’s Level 8–9 list: complementary events; trees, tables and Venn diagrams; and compound events with “and” and “or”. Students sit the same Semester 2 Topic Test as every Year 7 class.',
  descriptors=[dict(code=c, text=desc(c)) for c in PAT] + [dict(code=c, text='(Level %s) %s' % (c[4], desc(c)), above=True) for c in PABOVE],
  descColumns=True,
  extension=['Reasoning questions 13–15 in every above-level booklet lesson.', 'Topic 12 extension tasks: problem solving; Venn diagram investigations; simulations.'],
  notes=ace_notes(PAB, '1', PDATES),
  print=P_COMMON['print'] + [dict(text='Above-level workbook — Probability (A4, 26 pp.)', href=PAB)],
  lessons=P_ACE)

if __name__ == '__main__':
    write('algebra', a_std, a_ace)
    write('geometry', g_std, g_ace)
    write('probability', p_std, p_ace)
