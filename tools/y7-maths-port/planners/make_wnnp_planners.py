#!/usr/bin/env python3
"""Write the two Whole Numbers + Number Patterns unit plans (Dec 2026):

  year7-mathematics/whole-numbers/planner-data.json      the standard plan (George's
        Units 1-5 planner, HTML Lessons/Claude pre-amble documents), 22 lessons
  year7-mathematics/whole-numbers/planner-ace-data.json  the ACE (above-level) class:
        every at-level idea, faster, with the Level 8-9 decks woven in, 23 lessons

Then `node tools/build-planners.js whole-numbers` writes planner.html and
planner-ace.html. One script writes both so a shared lesson reads the same in each.
Run from the repo root: python3 tools/y7-maths-port/planners/make_wnnp_planners.py
"""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
OUT = os.path.join(ROOT, 'year7-mathematics', 'whole-numbers')

WB = '../booklet/Whole_Numbers_Number_Patterns_Workbook_Yr7.pdf'
AB = '../booklet/Whole_Numbers_Number_Patterns_Above_Level_Yr7.pdf'
NP = '../number-patterns/'

DESC = {
 'VC2M7N08': 'compare, order and solve problems involving addition and subtraction of integers',
 'VC2M7N04': 'round decimals to a given accuracy appropriate to the context and use appropriate rounding and estimation to check the reasonableness of computations',
 'VC2M7A02': 'apply the associative, commutative and distributive laws to aid mental and written computation, and formulate algebraic expressions using constants, variables, operations and brackets',
 'VC2M7N02': 'represent natural numbers in expanded notation using powers of 10, and as products of powers of prime numbers using exponent notation',
 'VC2M7N01': 'describe the relationship between perfect square numbers and square roots, and use squares of numbers and square roots of perfect square numbers to solve problems',
 'VC2M7A01': 'recognise and use variables to represent everyday formulas algebraically and substitute values into formulas to determine an unknown',
 'VC2M7A05': 'generate tables of values from visually changing patterns or the rule of a function; describe and plot these relationships on the Cartesian plane',
 # above level (Levels 8-9)
 'VC2M8N01': 'recognise irrational numbers in applied contexts, including π and numbers that develop from the square root of positive real numbers that are not perfect squares, and recognise that irrational numbers cannot develop from the division of integer values by natural numbers',
 'VC2M8N02': 'establish and apply the exponent laws with integer exponents and the zero exponent, using exponent notation with numbers',
 'VC2M8N04': 'use the 4 operations with integers and with rational numbers, choosing and using efficient mental and written strategies, and digital tools where appropriate, and making estimates for these computations',
 'VC2M8A01': 'create, expand, factorise, rearrange and simplify linear expressions, applying the associative, commutative, identity, distributive and inverse properties',
 'VC2M8A02': 'graph linear relations on the Cartesian plane using digital tools where appropriate; solve linear equations and one-variable inequalities using graphical and algebraic techniques; verify solutions by substitution',
 'VC2M8A04': 'use algorithms and related testing procedures to identify and correct errors',
 'VC2M8A05': 'experiment with linear functions and relations using digital tools, making and testing conjectures and generalising emerging patterns',
 'VC2M9N01': 'recognise that the real number system includes the rational numbers and the irrational numbers, and solve problems involving real numbers with and without using digital tools',
 'VC2M9A01': 'apply the exponent laws to numerical expressions with integer exponents and the zero exponent, and extend to variables',
 'VC2M9M02': 'solve problems involving very small and very large measurements, timescales and intervals expressed in scientific notation',
 'VC2M9M04': 'calculate and interpret absolute, relative and percentage errors in measurements',
}
AT = ['VC2M7N08', 'VC2M7N04', 'VC2M7A02', 'VC2M7N02', 'VC2M7N01', 'VC2M7A01', 'VC2M7A05']
ABOVE = ['VC2M8N01', 'VC2M8N02', 'VC2M8N04', 'VC2M8A01', 'VC2M8A02', 'VC2M8A04', 'VC2M8A05', 'VC2M9N01', 'VC2M9A01', 'VC2M9M02', 'VC2M9M04']

def wb(a, b): return '[Workbook pp. %d–%d](%s#page=%d)' % (a, b, WB, a) if a != b else '[Workbook p. %d](%s#page=%d)' % (a, WB, a)
def ab(a, b): return '[Above-level workbook pp. %d–%d](%s#page=%d)' % (a, b, AB, a)
def tb(ex, pg): return 'Cambridge Essential Mathematics 7, **Exercise %s** from p. %d (Mild / Medium / Spicy on the deck’s You Do slide)' % (ex, pg)
STD_REVIEW = 'Warm-up on mini-whiteboards; hinge question before the We Do; exit ticket'
def deck(href, label): return '[%s](%s) slides' % (label, href)

# ---------------------------------------------------------------- at-level lessons (shared)
L = {}
def lesson(key, **kw): L[key] = kw

lesson('1C', title='Adding & subtracting with mental strategies', codes=['VC2M7N08', 'VC2M7A02'],
  li=['Add and subtract using **partitioning**.', 'Use **compensating** (round, then adjust).', 'Use **doubling & halving** and near-doubles, and pick the best strategy.'],
  sc=['I can do 132 + 156 by partitioning, 25 + 19 as 25 + 20 − 1, and 35 + 36 as a near-double.'],
  explicit=[deck('1C_Adding_and_Subtracting_Positive_Integers_Slides.html', '1C · Adding & subtracting positive integers')],
  guided=[wb(4, 7), tb('1C', 17), 'Missing digits and missing operations puzzles', 'Mathspace 1.01 Addition and subtraction'],
  review=[STD_REVIEW])
lesson('1D', title='Algorithms for adding & subtracting', codes=['VC2M7N08'],
  li=['Add with the **vertical algorithm**, carrying correctly.', 'Subtract with the algorithm, **renaming** when needed.', 'Line up place values and check with an **estimate**.'],
  sc=['I can line up digits, carry a ten, rename a ten as ten ones, and get 743 − 472 = 271.'],
  explicit=[deck('1D_Algorithms_for_Adding_and_Subtracting_Slides.html', '1D · Algorithms for adding & subtracting')],
  guided=[wb(8, 12), tb('1D', 22), 'Addition cryptarithms worksheet; Cambridge addition extension question', 'Mathspace 1.01 Addition and subtraction'],
  review=[STD_REVIEW])
lesson('1E', title='Multiplying small positive integers', codes=['VC2M7N08', 'VC2M7A02'],
  li=['Recall **times tables** to 10 × 10.', 'Use the **distributive law**, doubling/halving and factors to multiply mentally.', 'Use the **short multiplication algorithm**.'],
  sc=['I know 7 × 6 = 42 instantly, do 3 × 13 = 30 + 9, and set out 31 × 4 vertically.'],
  explicit=[deck('1E_Multiplying_Small_Positive_Integers_Slides.html', '1E · Multiplying small positive integers')],
  guided=[wb(13, 17), tb('1E', 28), 'Math Antics — Multi-Digit Multiplication Pt 1', 'Mathspace 1.02 Multiplying'],
  review=[STD_REVIEW])
lesson('1F', title='Multiplying large positive integers', codes=['VC2M7N08'],
  li=['Multiply by **10, 100, 1000** and by multiples of ten.', 'Use the **long multiplication** algorithm (with the placeholder zero).', 'Estimate to **check** a large product.'],
  sc=['I can do 37 × 100 = 3 700, 45 × 70 = 45 × 7 × 10, and set out 614 × 14 correctly.'],
  explicit=[deck('1F_Multiplying_Large_Positive_Integers_Slides.html', '1F · Multiplying large positive integers')],
  guided=[wb(18, 22), tb('1F', 33), 'Cambridge multiplication extension questions; Math Antics — Multi-Digit Multiplication Pt 2', 'Mathspace 1.02 Multiplying'],
  review=[STD_REVIEW, 'Progress quiz (1C–1F)'])
lesson('1G', title='Dividing positive integers', codes=['VC2M7N08', 'VC2M7A02'],
  li=['Divide mentally using **tables** and the **distributive law**.', 'Use **short division** to find a quotient.', 'Express a **remainder** and decide what to do with it in context.'],
  sc=['I can do 84 ÷ 7 = 12, 93 ÷ 3 = 31 by splitting, and show 195 ÷ 7 = 27 r 6.'],
  explicit=[deck('1G_Dividing_Positive_Integers_Slides.html', '1G · Dividing positive integers')],
  guided=[wb(23, 27), tb('1G', 38), 'Cambridge division extension questions; Math Antics — Basic Division (extension: Long Division with 2-Digit Divisors)', 'Mathspace 1.03 Division'],
  review=[STD_REVIEW])
lesson('1H', title='Estimating & rounding positive integers', codes=['VC2M7N04'],
  li=['**Round** a number to a given place value.', 'Use the **leading digit** to estimate a calculation.', 'Decide whether an answer is **reasonable**.'],
  sc=['I can round 86 to the nearest 10 (90) and estimate 42 × 7 ≈ 40 × 7 = 280.'],
  explicit=[deck('1H_Estimating_and_Rounding_Positive_Integers_Slides.html', '1H · Estimating & rounding positive integers')],
  guided=[wb(28, 31), tb('1H', 45), 'Rounding code breaker; Cambridge estimating and rounding extension questions', 'Mathspace 1.05 Check reasonableness of calculations'],
  review=[STD_REVIEW])
lesson('1I', title='Order of operations', codes=['VC2M7N08', 'VC2M7A02'],
  li=['Apply the **order of operations** (BIDMAS): brackets first, then × ÷, then + − left to right.', 'Turn **worded** problems into expressions.'],
  sc=['I can evaluate 18 − 2 × (4 + 6) ÷ 5 = 14 and write “double the sum of 4 and 3” as 2 × (4 + 3).'],
  explicit=[deck('1I_Order_of_Operations_with_Positive_Integers_Slides.html', '1I · Order of operations with positive integers')],
  guided=[wb(32, 36), tb('1I', 49), 'BIDMAS worksheet', 'Mathspace 1.04 Order of operation with whole numbers; (Y8) Four operations with integers'],
  review=[STD_REVIEW])
lesson('1I2', title='Order of operations: harder expressions & problem solving', codes=['VC2M7N08', 'VC2M7A02'],
  li=['Evaluate expressions with **powers, nested brackets and fraction bars** using BIDMAS.', 'Solve worded **whole-number problems** in steps.'],
  sc=['I can evaluate 3 × [20 − (2 + 3)²] ÷ 5 and explain each step.'],
  explicit=['Revisit the [1I slides](1I_Order_of_Operations_with_Positive_Integers_Slides.html) (Examples 16–17) for a two-minute reteach'],
  guided=['Cambridge BIDMAS extension questions; whole-number problem-solving questions', tb('1I', 49) + ' — Problem-solving and Reasoning rows'],
  review=['Mini-whiteboard “minimum brackets” challenge', 'Exit ticket'])
lesson('1J', title='Laws of arithmetic', codes=['VC2M7A02'],
  li=['Apply the **commutative**, **associative** and **distributive** laws to calculate mentally.', 'Rearrange numbers to make a calculation easier.'],
  sc=['I can reorder a sum to pair friendly numbers and expand 7 × 103 as 7 × 100 + 7 × 3.'],
  explicit=[deck('AL1_Laws_of_Arithmetic_Slides.html', 'The laws of arithmetic') + ' (George’s 1J deck is in the HTML folder but not yet on the site)'],
  guided=['Number talk: one calculation, many strategies', 'Laws-of-arithmetic practice from the deck’s You Do slide', 'Mathspace 2.01 Number operation properties'],
  review=[STD_REVIEW])
lesson('WNR', title='Whole Numbers review', codes=['VC2M7N08', 'VC2M7N04', 'VC2M7A02'],
  li=['Review every Whole Numbers lesson: mental and written strategies, rounding and estimating, order of operations.'],
  sc=['I can answer the Whole Numbers review questions and fix my own errors from the answers.'],
  explicit=['Short reteach of the most-missed hinge questions'],
  guided=['[Whole Numbers review](%s#page=37), workbook pp. 37–39: new exit-ticket and hinge questions on every lesson' % WB],
  review=['Self-check against the teacher copy; note gaps for CAT 1'])
lesson('2A', title='Factors & multiples', codes=['VC2M7N02'],
  li=['Say what **factors** and **multiples** are.', 'Find the complete set of factors of a number and list its multiples.'],
  sc=['I can list all the factors of 40 and write the first six multiples of 11.'],
  explicit=[deck(NP + '2A_Factors_and_Multiples_Slides.html', '2A · Factors & multiples')],
  guided=[wb(40, 45), tb('2A', 66), 'Diagnostic test; Factor Frenzy; Gabriel’s factor problem; multiples inquiry; Connect-4 with multiples', 'Mathspace 2.06 Factors and multiples'],
  review=[STD_REVIEW])
lesson('2B', title='Highest common factor & lowest common multiple', codes=['VC2M7N02'],
  li=['Find the **HCF** and **LCM** of two numbers.', 'Use LCM = product ÷ HCF, and choose HCF or LCM in a problem.'],
  sc=['I can find HCF(36, 48) = 12 and LCM(6, 10) = 30, and know when to use each.'],
  explicit=[deck(NP + '2B_HCF_and_LCM_Slides.html', '2B · HCF & LCM')],
  guided=[wb(46, 50), tb('2B', 72), 'HCF arithmagons (starter or plenary)', 'Mathspace Topic 04 · Factors and Multiples (homework)'],
  review=[STD_REVIEW])
lesson('2C', title='Divisibility tests', codes=['VC2M7N02'],
  li=['Test divisibility by **2, 5, 10** (last digit), **3 and 9** (digit sum), and **4, 6, 8**.', 'Combine tests to check calculations quickly.'],
  sc=['I can tell 54 327 is divisible by 3 (digit sum 21) and combine tests (6 = 2 and 3).'],
  explicit=[deck(NP + '2C_Divisibility_Tests_Slides.html', '2C · Divisibility tests')],
  guided=[wb(51, 55), tb('2C', 76)],
  review=[STD_REVIEW])
lesson('2D', title='Prime numbers', codes=['VC2M7N02'],
  li=['Say what **prime** and **composite** numbers are, and decide if a number is prime by its factors.', 'Find the prime factors of a number.'],
  sc=['I can say 17 is prime and 9 is composite, list the prime factors of 30, and know 2 is the only even prime.'],
  explicit=[deck(NP + '2D_Prime_Numbers_Slides.html', '2D · Prime numbers')],
  guided=[wb(56, 60), tb('2D', 81), 'Sieve of Eratosthenes: all the primes under 200', 'Mathspace Topic 04 · Primes'],
  review=[STD_REVIEW])
lesson('2E', title='Indices & powers of ten', codes=['VC2M7N02', 'VC2M7N01'],
  li=['Write repeated multiplication in **index form**; name the **base** and **index**.', 'Expand and evaluate a power, including **powers of ten**.', 'Evaluate expressions with powers using BIDMAS.'],
  sc=['I can write 5 × 5 × 5 × 5 × 5 × 5 = 5⁶, evaluate 2⁴ = 16, and write 2 × 10³ = 2 000.'],
  explicit=[deck(NP + '2E_Using_Indices_Slides.html', '2E · Using indices')],
  guided=[wb(61, 64), tb('2E', 85), 'Desmos lesson on indices; Desmos indices card sort; factors, primes and multiples quiz', 'Mathspace 2.04 Powers of whole numbers; 2.05 Powers of 10'],
  review=[STD_REVIEW])
lesson('2F', title='Prime decomposition', codes=['VC2M7N02'],
  li=['Build a **factor tree** and write a number as a **product of primes**.', 'Use index form for repeated prime factors.'],
  sc=['I can write 60 = 2² × 3 × 5, splitting until every branch is prime.'],
  explicit=[deck(NP + '2F_Prime_Decomposition_Slides.html', '2F · Prime decomposition')],
  guided=[wb(65, 69), tb('2F', 90), 'Prime factorisation practice', 'Mathspace 2.07 Prime decomposition'],
  review=[STD_REVIEW])
lesson('2F2', title='HCF & LCM using prime factors', codes=['VC2M7N02'],
  li=['Use prime factorisations to find the **HCF** (shared primes) and **LCM** (all primes).'],
  sc=['I can find HCF and LCM of 72 and 60 from 2³ × 3² and 2² × 3 × 5.'],
  explicit=['The last example of the [2F slides](%s2F_Prime_Decomposition_Slides.html) (prime factors → HCF/LCM)' % NP],
  guided=['Mathspace 2.08 LCM and HCF (the textbook does not cover this explicitly)', tb('2F', 90) + ' — remaining questions'],
  review=['Mini-whiteboards: HCF and LCM from given factorisations', 'Exit ticket'])
lesson('2G', title='Squares & square roots', codes=['VC2M7N01'],
  li=['Square a number and find the **square root** of a perfect square.', 'Recognise perfect squares; estimate roots between whole numbers.', 'Evaluate expressions with powers and roots using BIDMAS.'],
  sc=['I can find 6² = 36 and √64 = 8, and know √43 is between 6 and 7.'],
  explicit=[deck(NP + '2G_Squares_and_Square_Roots_Slides.html', '2G · Squares & square roots')],
  guided=[wb(70, 74), tb('2G', 96), 'Consecutive chains (homework)', 'Mathspace 2.02 Square numbers; 2.03 Square roots'],
  review=[STD_REVIEW])
lesson('2HI', title='Number patterns & spatial patterns', codes=['VC2M7A05'],
  li=['Describe a pattern with a **common difference** or a **common ratio**, and continue it.', 'Turn a growing **spatial pattern** into a number pattern and predict a far term.'],
  sc=['I can continue 6, 18, 30, 42 and 2, 6, 18, 54, and predict the 20th term of a stick pattern.'],
  explicit=[deck(NP + '2H_Number_Patterns_Slides.html', '2H · Number patterns') + ' (intro only)', deck(NP + '2I_Spatial_Patterns_Slides.html', '2I · Spatial patterns') + ' (main lesson)'],
  guided=[wb(75, 84), tb('2H', 102) + '; **Exercise 2I** from p. 111'],
  review=[STD_REVIEW])
lesson('2J', title='Tables & rules', codes=['VC2M7A05', 'VC2M7A01'],
  li=['Use a rule to complete an **input–output table**, including two-step rules.', 'Find a rule of the form output = ? × input + ? from a table.'],
  sc=['I can apply output = 3 × input + 1 and spot output = input × 7 from a table.'],
  explicit=[deck(NP + '2J_Tables_and_Rules_Slides.html', '2J · Tables & rules')],
  guided=[wb(85, 89), tb('2J', 118)],
  review=[STD_REVIEW])
lesson('REV', title='Revision for CAT 1', codes=['VC2M7N08', 'VC2M7N04', 'VC2M7A02', 'VC2M7N02', 'VC2M7N01', 'VC2M7A05'],
  li=['Revise every lesson of both units and practise CAT-style problem solving.'],
  sc=['I can answer the Number Patterns review and the CAT review, and know which lessons to revisit.'],
  explicit=['Reteach the two or three most-missed ideas from the reviews'],
  guided=['[Number Patterns review](%s#page=90), workbook pp. 90–91' % WB, '[CAT review](%s#page=92), workbook pp. 92–102: new problem-solving questions on every lesson in both units' % WB],
  review=['Self-check against the teacher copy; CAT checklist'])
lesson('CAT', title='CAT 1 — Numbers test (Whole Numbers & Number Patterns)', cat=True, codes=['VC2M7N08', 'VC2M7N04', 'VC2M7A02', 'VC2M7N02', 'VC2M7N01', 'VC2M7A05'],
  li=['Show what I know across Whole Numbers and Number Patterns.'], sc=['I can show my working and check answers with an estimate.'],
  explicit=[], guided=['Paper and marking key are staff-only and not on this site'],
  review=['CAT 1 — Numbers test (Week 6)'])

# ---------------------------------------------------------------- above-level lessons (ACE)
def EXT(href, label, a, b):
    return 'Homework / early finishers: [%s](%s) slides, [above-level workbook pp. %d–%d](%s#page=%d) (Level 7 extension)' % (label, href, a, b, AB, a)

def al(code, unit, href, title, codes, li, sc, pages, extra=None):
    base = '' if unit == 'wn' else NP
    return dict(title=title, above=True, codes=codes, li=li, sc=sc,
                explicit=[deck(base + href, '%s · %s' % (code, title))],
                guided=[ab(*pages) + ': worked examples, then Fluency 1–8, Problem solving 9–12, Reasoning 13–15'] + (extra or []),
                review=[STD_REVIEW, 'Booklet practice checked against the teacher copy'])
A = {
 'wAL3': al('AL3', 'wn', 'AL3_Significant_Figures_Estimation_and_Accuracy_Slides.html', 'Significant figures, estimation & accuracy', ['VC2M8N04', 'VC2M9M04'],
            ['Round to **significant figures**; estimate a calculation by rounding to 1 s.f.', 'Find the **limits of accuracy** (lower and upper bounds) of a rounded number.'],
            ['I can round 47 862 to 1, 2 and 3 s.f. and say 38 000 (nearest thousand) lies between 37 500 and 38 500.'], (20, 27)),
 'wAL4': al('AL4', 'wn', 'AL4_Scientific_Notation_for_Large_Numbers_Slides.html', 'Scientific notation for large numbers', ['VC2M9M02', 'VC2M9A01'],
            ['Write large numbers in **scientific notation** and back.', 'Multiply, divide and compare numbers in scientific notation using index laws.'],
            ['I can write 92 000 000 = 9.2 × 10⁷ and work out (4 × 10⁶) × (5 × 10³) = 2 × 10¹⁰.'], (28, 35)),
 'wAL5': al('AL5', 'wn', 'AL5_Smart_Mental_Strategies_Slides.html', 'Smart mental strategies', ['VC2M8N04', 'VC2M8A01', 'VC2M7A02'],
            ['Use the **distributive law** to compensate (× 99, × 101) and split factors.', 'Use (n + k)(n − k) = n² − k² to multiply mentally.'],
            ['I can work out 23 × 99 = 2 277 and 31 × 29 = 899 in my head, and say why.'], (36, 42),
            ['Covers the laws of arithmetic (standard plan Lesson 9) at Level 8 depth', EXT('AL1_Laws_of_Arithmetic_Slides.html', 'AL1 · The laws of arithmetic', 4, 11)]),
 'wAL6': al('AL6', 'wn', 'AL6_Algorithms_and_Checking_for_Errors_Slides.html', 'Algorithms and checking for errors', ['VC2M8A04', 'VC2M8N04'],
            ['**Trace** an algorithm written as steps.', 'Test answers with **inverse operations**, **estimates** and **digit sums**, then find and correct the error.'],
            ['I can find the slip in a worked long multiplication and show 723 × 19 = 13 637 is wrong with digit sums.'], (43, 49)),
 'nAL3': al('AL3', 'np', 'AL3_The_Index_Laws_Slides.html', 'The index laws', ['VC2M8N02'],
            ['Use the **product**, **quotient** and **power of a power** laws and the **zero index**.', 'Rewrite bases as prime powers (4 = 2², 27 = 3³) to simplify.'],
            ['I can simplify 5³ × 5⁶ = 5⁹, (3²)⁵ = 3¹⁰ and show 4³ × 8 = 2⁹.'], (67, 73)),
 'nAL4': al('AL4', 'np', 'AL4_Negative_Indices_and_Very_Small_Numbers_Slides.html', 'Negative indices & very small numbers', ['VC2M8N02', 'VC2M9M02'],
            ['Explain and evaluate a **negative index**; use the index laws with negative indices.', 'Write very **small** numbers in scientific notation and back.'],
            ['I can evaluate 3⁻² = 1/9 and write 0.0071 = 7.1 × 10⁻³.'], (74, 80)),
 'nAL5': al('AL5', 'np', 'AL5_Square_Roots_and_Irrational_Numbers_Slides.html', 'Square roots & irrational numbers', ['VC2M8N01', 'VC2M9N01'],
            ['Estimate square roots of non-perfect squares.', 'Decide whether a number is **rational** or **irrational**; find roots from prime factors.'],
            ['I can say √40 ≈ 6.3, explain why √7 is irrational but √49 is not, and find √(2⁴ × 3²) = 12.'], (81, 87)),
 'nAL6': al('AL6', 'np', 'AL6_Algorithms_for_HCF_and_LCM_Slides.html', 'Algorithms for HCF & LCM', ['VC2M8A04', 'VC2M8N02'],
            ['Use **Euclid’s algorithm** to find the HCF.', 'Find HCF and LCM from prime factors in **index form**; use HCF × LCM = a × b.'],
            ['I can find HCF(60, 42) = 6 by Euclid’s algorithm and LCM(84, 36) = 252.'], (88, 94)),
 'nAL7': al('AL7', 'np', 'AL7_Linear_Patterns_Tables_Rules_and_Graphs_Slides.html', 'Linear patterns: tables, rules & graphs', ['VC2M8A02', 'VC2M8A05', 'VC2M7A05'],
            ['Find the rule **y = mx + c** from a table with a constant difference.', 'Use a rule to find any term or which term has a value; test whether a point lies on the line.'],
            ['I can find y = 3x + 2 from 5, 8, 11, 14 and show (10, 19) lies on y = 2x − 1.'], (95, 101)),
}

def merge(title, keys, li=None, sc=None, extra_guided=None):
    """an ACE lesson that takes two at-level lessons at pace"""
    ls = [L[k] for k in keys]
    codes = []
    for l in ls:
        codes += [c for c in l['codes'] if c not in codes]
    return dict(title=title, codes=codes, li=li or [x for l in ls for x in l['li']][:4], sc=sc or [x for l in ls for x in l['sc']][:2],
                explicit=[x for l in ls for x in l['explicit']],
                guided=[x for l in ls for x in l['guided'][:2]] + (extra_guided or []), review=[STD_REVIEW])

# 2027 course outline: students start Week 2 (Mon 1 Feb); Whole Numbers Weeks 2-3,
# Number Patterns Weeks 4-6, CAT 1 in Week 6; at most 4 lessons a week, so 20 lessons.
WEEKS = {2: '2 · from 1 Feb', 3: '3 · from 8 Feb', 4: '4 · from 15 Feb', 5: '5 · from 22 Feb', 6: '6 · from 1 Mar'}
WEEKLIST = [w for w in (2, 3, 4, 5, 6) for _ in range(4)]

def number(ls):
    assert len(ls) == len(WEEKLIST), (len(ls), 'lessons: the 2027 outline has room for', len(WEEKLIST))
    out = []
    for i, (l, wk) in enumerate(zip(ls, WEEKLIST), 1):
        l = dict(l); l['n'] = str(i); l['wk'] = WEEKS[wk]; out.append(l)
    return out

def combine(title, items, li, sc, above=False, extra_guided=None):
    """one lesson from two decks (at-level or above-level), for the ACE class"""
    codes = []
    for l in items:
        codes += [c for c in l['codes'] if c not in codes]
    d = dict(title=title, codes=codes, li=li, sc=sc, explicit=[x for l in items for x in l['explicit']],
             guided=[x for l in items for x in l['guided'][:2]] + (extra_guided or []),
             review=[STD_REVIEW] + (['Booklet practice checked against the teacher copy'] if above else []))
    if above: d['above'] = True
    return d

STD = number([L[k] for k in ['1C', '1D', '1E', '1F', '1G', '1H']]
             + [dict(L['1I'], guided=L['1I']['guided'] + ['Cambridge BIDMAS extension questions; whole-number problem-solving questions'])]
             + [dict(L['1J'], guided=L['1J']['guided'] + ['Homework: [Whole Numbers review](%s#page=37), workbook pp. 37–39' % WB])]
             + [L[k] for k in ['2A', '2B', '2C', '2D', '2E', '2F', '2F2', '2G', '2HI', '2J']]
             + [dict(L['REV'], guided=['[Whole Numbers review](%s#page=37) (anything left from the homework)' % WB] + L['REV']['guided']), L['CAT']])

ACE_LIST = [
 merge('Adding & subtracting: mental strategies and algorithms', ['1C', '1D'],
       li=['Choose between **partitioning**, **compensating** and the **vertical algorithm** for + and −.', 'Carry and rename correctly; check with an estimate.'],
       sc=['I can do 25 + 19 mentally and 743 − 472 = 271 with the algorithm, and say which is more efficient.']),
 merge('Multiplying: mental strategies to long multiplication', ['1E', '1F'],
       li=['Multiply mentally with the **distributive law** and by powers and multiples of ten.', 'Use **long multiplication** with the placeholder zero, and check with an estimate.'],
       sc=['I can do 3 × 13 = 39 mentally and set out 614 × 14 correctly.']),
 L['1G'],
 A['wAL5'],
 L['1H'],
 A['wAL3'],
 dict(L['1I'], guided=L['1I']['guided'] + [EXT('AL2_Problem_Solving_and_Modelling_Slides.html', 'AL2 · Problem solving & modelling', 12, 19)]),
 A['wAL6'],
 merge('Factors, multiples & divisibility tests', ['2A', '2C'],
       li=['Find all the **factors** and list **multiples** of a number.', 'Use **divisibility tests** for 2–10 to find factors quickly.'],
       sc=['I can list all the factors of 40 and tell 54 327 is divisible by 3.']),
 merge('HCF & LCM, and prime numbers', ['2B', '2D'],
       li=['Find the **HCF** and **LCM** of two numbers and choose which a problem needs.', 'Decide whether a number is **prime** or **composite** from its factors.'],
       sc=['I can find HCF(36, 48) = 12 and LCM(6, 10) = 30, and say 17 is prime and 9 is composite.']),
 dict(L['2E'], guided=L['2E']['guided'] + [EXT(NP + 'AL1_Index_Laws_Slides.html', 'AL1 · Index laws', 51, 58)]),
 A['nAL3'],
 combine('Scientific notation: very large and very small numbers', [A['wAL4'], A['nAL4']],
       li=['Write very **large** and very **small** numbers in scientific notation, and back.', 'Evaluate **negative indices**, and multiply and divide in scientific notation with the index laws.'],
       sc=['I can write 92 000 000 = 9.2 × 10⁷ and 0.0071 = 7.1 × 10⁻³, and evaluate 3⁻² = 1/9.'], above=True),
 merge('Prime decomposition, with HCF & LCM from prime factors', ['2F', '2F2'],
       li=['Write a number as a **product of primes** in index form.', 'Use prime factorisations to find the **HCF** and **LCM**.'],
       sc=['I can write 60 = 2² × 3 × 5 and find HCF and LCM of 72 and 60 from their prime factors.']),
 A['nAL6'],
 combine('Squares, square roots & irrational numbers', [L['2G'], A['nAL5']],
       li=['Square numbers and find the **square roots** of perfect squares (at level).', 'Estimate roots of non-perfect squares and sort numbers into **rational** and **irrational**.'],
       sc=['I can find √64 = 8, say √40 ≈ 6.3, and explain why √7 is irrational but √49 is not.'], above=True),
 merge('Number patterns, spatial patterns, tables & rules', ['2HI', '2J'],
       li=['Describe patterns with a **common difference** or **ratio**; turn a **spatial pattern** into a number pattern.', 'Complete tables from a rule and find a rule from a table.'],
       sc=['I can predict the 20th term of a stick pattern and spot output = 3 × input + 1 from a table.'],
       extra_guided=[EXT(NP + 'AL2_Special_Number_Patterns_Slides.html', 'AL2 · Special number patterns', 59, 66)]),
 A['nAL7'],
 dict(L['REV'], guided=L['REV']['guided'] + ['Above-level booklet: any unfinished Reasoning questions (13–15) from AL3–AL7']),
 dict(L['CAT'], guided=['Same CAT 1 as the other Year 7 classes: paper and marking key are staff-only and not on this site']),
]
ACE = number(ACE_LIST)

COMMON = dict(theme='theme-maths', accent='24576F', back='./', backLabel='Back to Whole Numbers', curricDots=True,
  achievement=[
    dict(strand='Number', text='Students represent natural numbers in expanded form and as products of prime factors, using exponent notation. They solve problems involving squares of numbers and square roots of perfect square numbers. They use efficient mental and written calculation strategies, and make simple estimates to judge the reasonableness of results.'),
    dict(strand='Algebra', text='Students use algebraic expressions to represent situations and create tables of values relating to algebraic expressions and formulas, describing how the values change.')],
  prepare=['A diagnostic test opens Number Patterns (the factors & multiples lesson), as in George’s planner.',
           'Every deck opens with a five-question warm-up on the lesson before; daily numeracy quick-fire on the 1C–1I decks.'],
  review=['Hinge question in every deck before independent work; exit ticket at the end of every lesson.',
          '[Whole Numbers review](%s#page=37), [Number Patterns review](%s#page=90) and the [CAT review](%s#page=92) in the workbook.' % (WB, WB, WB)],
  diff=['Every worked example is revealed one step at a time; the workbook repeats each I Do with We Do working space.',
        'Textbook levels Mild / Medium / Spicy on each You Do slide: start at Mild and push up.',
        'Mental-strategy lessons accept any correct strategy; the written algorithm is always available as the fallback.'],
  print=[dict(text='Student workbook — Whole Numbers & Number Patterns (A4, 102 pp., black and white)', href=WB),
         dict(text='Workbook page with every lesson’s pages', href='../workbook.html')],
)

std = dict(COMMON, slug='whole-numbers', unit='Whole Numbers & Number Patterns',
  length='2027 · Term 1, Weeks 2–6 (students start Mon 1 Feb) · 20 lessons, 4 a week · Whole Numbers Weeks 2–3, Number Patterns Weeks 4–6 · CAT 1 in Week 6',
  description='Students build fluency with whole numbers — mental and written strategies for the four operations, rounding and estimating, and the order of operations — then study the structure of numbers: factors, multiples, divisibility, primes, indices, prime decomposition, squares and square roots, and number patterns with tables and rules. The plan follows the faculty’s Units 1–2 planner; every lesson has a slide deck and workbook pages, and both units finish with a shared CAT (CAT 1 — Numbers test).',
  descriptors=[dict(code=c, text=DESC[c]) for c in AT],
  extension=['The [ACE plan](planner-ace.html) weaves the Level 8–9 above-level decks into this unit for the above-level class.',
             'The above-level decks (AL1 onwards) and the [above-level workbook](%s) for individual students working beyond Year 7; Spicy textbook questions and Enrichment.' % AB],
  notes=['This is the **standard plan**, following George’s Units 1–2 planner. The [ACE plan](planner-ace.html) covers the same at-level content with the above-level material woven in.',
         'Lesson 8 uses the site’s *Laws of arithmetic* deck; George’s 1J deck is in the HTML Lessons folder but not on the site yet.',
         'Dated to the **2027 course outline**: Week 1 is staff only; at most 4 lessons a week. The Whole Numbers review is homework after Lesson 8 and finished in Lesson 19.',
         'Week 4 Thursday (18 Feb) is the swimming carnival. If your class loses that lesson, teach 2C (divisibility tests) inside Lesson 9 and set its textbook questions as homework.'],
  lessons=STD)

ace = dict(COMMON, slug='whole-numbers-ace', unit='Whole Numbers & Number Patterns — ACE (above level)',
  length='2027 · Term 1, Weeks 2–6 (students start Mon 1 Feb) · 20 lessons, 4 a week, the same as the standard plan · CAT 1 in Week 6',
  description='The ACE class learns every at-level idea of Whole Numbers and Number Patterns, at a faster pace (several pairs of at-level lessons are taken together), with nine Level 8–9 lessons woven in straight after the at-level idea they extend: significant figures after rounding, algorithms after the order of operations, the index laws, scientific notation and negative indices after indices, Euclid’s algorithm after prime decomposition, irrational numbers after square roots, and linear rules after tables and rules. Students sit the same CAT 1 as every Year 7 class.',
  descriptors=[dict(code=c, text=DESC[c]) for c in AT] + [dict(code=c, text='(Level %s) %s' % (c[4], DESC[c]), above=True) for c in ABOVE],
  descColumns=True,
  extension=['Reasoning questions 13–15 in every above-level booklet lesson; the Spicy textbook columns.',
             'If time is short, set Lesson 18 (linear patterns) as booklet work — it is previewed again in Algebra.'],
  notes=['This is the **ACE plan**. Lessons tagged *Above level* use the Level 8–9 decks (AL3–AL7) and the [above-level workbook](%s); untagged lessons are the at-level decks and the student workbook, the same as the [standard plan](planner.html).' % AB,
         'Combined lessons (1, 2, 9, 10, 13, 14, 16 and 17) take two decks in one lesson: teach the worked examples of both, and set the We Do and textbook or booklet questions at Medium/Spicy.',
         'Dated to the **2027 course outline**: Week 1 is staff only; at most 4 lessons a week. If the Week 4 Thursday swimming carnival takes a lesson, set Lesson 12 (the index laws) as booklet work.',
         'The older AL1–AL2 decks in each unit (Level 7 extension) are in the above-level workbook too; the plan sets them as homework or early-finisher work beside the lesson they support (Lessons 4, 7, 11 and 17).'],
  print=COMMON['print'] + [dict(text='Above-level workbook — Whole Numbers & Number Patterns (A4, 101 pp.)', href=AB)],
  lessons=ACE)

for name, data in (('planner-data.json', std), ('planner-ace-data.json', ace)):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=1); f.write('\n')
    print(name, len(data['lessons']), 'lessons')
