"""Review questions for the Year 7 Directed Numbers workbook (6A-6D, 6EF, 6E).

EXIT (three per lesson) and HINGE (one per lesson) fill the unit review;
QUESTIONS (three per lesson) fill the CAT review. All are NEW: none of the
slides' mini-tests, We Do, hinge, problem-solving, exercise or exit
questions is repeated. Every answer is worked again in CHECKS, asserted
when the workbook is built.
"""
from fractions import Fraction as Fr
from math import isqrt

def B(s): return r'\textbf{' + s + '}'
def M(s): return r'\(' + s + r'\)'      # a pronumeral in italic

EXIT = {
 '6A': [('Write the integer that is 5 less than 0.', '−5.'),
        ('Which is smaller: −11 or −4?', '−11.'),
        ('Order from smallest to largest: 2, −8, 0, −3.', '−8, −3, 0, 2.')],
 '6B': [('Calculate −9 + 5.', '−4.'),
        ('Calculate 1 − 7.', '−6.'),
        ('Calculate −3 − 6.', '−9.')],
 '6C': [('Calculate 8 + (−11).', '−3.'),
        ('Calculate −2 − (−9).', '7.'),
        ('Rewrite without double signs, then calculate: −4 + (−6).', '−4 − 6 = −10.')],
 '6D': [('Calculate −8 × (−4).', '32.'),
        ('Calculate 35 ÷ (−7).', '−5.'),
        ('Calculate −2 × 5 × (−3).', '30.')],
 '6EF': [('Evaluate 7 + 2 × (−3).', '1.'),
         ('Evaluate (−7 + 2) × (−2).', '10.'),
         ('If ' + M('m') + ' = −3, evaluate 4' + M('m') + ' + 10.', '−2.')],
 '6E': [('Evaluate −8 + 3 × (−2).', '−14.'),
        ('Evaluate 20 ÷ (−5) × 3.', '−12.'),
        ('Evaluate (−4)\\textsuperscript{2} − 7.', '9.')],
}

HINGE = {
 '6A': ('Which integer is the greatest?',
        [('−10', 0), ('−1', 1), ('−4', 0), ('−7', 0)],
        B('−1') + ' is closest to zero, so it is furthest right on the number line. −10 has the biggest digits but is furthest left (the “bigger digit” trap).'),
 '6B': ('What is −4 + 9?',
        [('5', 1), ('−13', 0), ('13', 0), ('−5', 0)],
        'Start at −4 and move 9 right, crossing zero: ' + B('5') + '. −13 moved left; 13 ignored the sign; −5 took the sign of the −4.'),
 '6C': ('What is 5 − (−2)?',
        [('3', 0), ('7', 1), ('−7', 0), ('−3', 0)],
        'Subtracting a negative is adding a positive: 5 + 2 = ' + B('7') + '. 3 subtracted 2 instead; −7 and −3 have the wrong sign.'),
 '6D': ('What is −32 ÷ (−8)?',
        [('4', 1), ('−4', 0), ('−40', 0), ('−24', 0)],
        'Same signs give a positive; 32 ÷ 8 = 4, so ' + B('4') + '. −4 has the wrong sign; −40 and −24 added or subtracted instead of dividing.'),
 '6EF': ('If ' + M('x') + ' = −3, what is 5 − 2' + M('x') + '?',
         [('−1', 0), ('11', 1), ('−9', 0), ('−11', 0)],
         '2' + M('x') + ' = −6, and 5 − (−6) = 5 + 6 = ' + B('11') + '. −1 used 2' + M('x') + ' = 6; −9 worked left to right, (5 − 2) × (−3); −11 lost the sign of the 5.'),
 '6E': ('Evaluate (−2)\\textsuperscript{2} × 3 − 5.',
        [('7', 1), ('−17', 0), ('−8', 0), ('−7', 0)],
        '(−2)\\textsuperscript{2} = 4 (the sign is inside the brackets), 4 × 3 = 12, 12 − 5 = ' + B('7') + '. −17 squared to −4; −8 did 3 − 5 first; −7 subtracted the wrong way round.'),
}

QUESTIONS = {
 '6A': [('Write an integer for each: (a) 300 m below sea level (b) a gain of \\$45 (c) 6 floors below the ground floor.',
         '(a) ' + B('−300') + ' (b) ' + B('45') + ' (c) ' + B('−6') + '.'),
        ('Which integer is halfway between −6 and 4?', 'They are 10 apart, so 5 from each: ' + B('−1') + '.'),
        ('Write in descending order (largest first): −12, 5, −1, 0, −20.', B('5, 0, −1, −12, −20') + '.')],
 '6B': [('A submarine is at −40 m. It rises 25 m, then dives 30 m. Where is it now?', '−40 + 25 = −15; −15 − 30 = ' + B('−45 m') + '.'),
        ('Fill the gaps: (a) −5 + ☐ = 3 (b) ☐ − 6 = −2', '(a) ' + B('8') + ' (b) ' + B('4') + '.'),
        ('A football team’s goal difference is −3. They win their next match 4–1. What is their goal difference now?', 'They gain 4 − 1 = 3: −3 + 3 = ' + B('0') + '.')],
 '6C': [('Use counters to explain why 2 + (−5) = −3.', '2 positive and 5 negative counters: 2 zero pairs cancel, leaving ' + B('3 negatives, −3') + '.'),
        ('Calculate −7 − (−3) + (−4).', '−7 + 3 − 4 = ' + B('−8') + '.'),
        ('Calculate 10 + (−4) − (−7).', '10 − 4 + 7 = ' + B('13') + '.')],
 '6D': [('A share price falls \\$4 a day for 5 days. Write the total change as a product of integers and evaluate it.', '5 × (−4) = ' + B('−20') + ': the share is worth \\$20 less.'),
        ('Evaluate (−1) × (−1) × (−1) × (−1).', 'An even number of negatives gives a positive: ' + B('1') + '.'),
        ('Evaluate −60 ÷ (−5) ÷ (−3).', '−60 ÷ (−5) = 12, 12 ÷ (−3) = ' + B('−4') + '.')],
 '6EF': [('Evaluate −12 ÷ (2 − 6) + 3.', 'Brackets: −4. −12 ÷ (−4) = 3, 3 + 3 = ' + B('6') + '.'),
         ('If ' + M('p') + ' = −2 and ' + M('q') + ' = 5, evaluate (a) ' + M('pq') + ' (b) ' + M('q') + ' − 3' + M('p') + '.', '(a) ' + B('−10') + ' (b) 5 − (−6) = ' + B('11') + '.'),
         ('A stall’s profit in dollars is ' + M('P') + ' = 6' + M('n') + ' − 40, where ' + M('n') + ' is the number of drinks sold. Find ' + M('P') + ' when ' + M('n') + ' = 4. What does the answer mean?',
          '24 − 40 = ' + B('−16') + ': a loss of \\$16.')],
 '6E': [('Evaluate 3 × (−4 + 1)\\textsuperscript{2} − 20.', '(−3)\\textsuperscript{2} = 9, 3 × 9 = 27, 27 − 20 = ' + B('7') + '.'),
        ('Evaluate −5 − (−3)\\textsuperscript{2} ÷ 3.', '(−3)\\textsuperscript{2} = 9, 9 ÷ 3 = 3, −5 − 3 = ' + B('−8') + '.'),
        ('Evaluate \\(\\sqrt{49}\\) − 4 × (−2) + (−10).', '7 + 8 − 10 = ' + B('5') + '.')],
}

CHECKS = [
 # exit tickets
 0 - 5 == -5, min(-11, -4) == -11, sorted([2, -8, 0, -3]) == [-8, -3, 0, 2],
 -9 + 5 == -4, 1 - 7 == -6, -3 - 6 == -9,
 8 + (-11) == -3, -2 - (-9) == 7, -4 + (-6) == -10,
 -8 * (-4) == 32, Fr(35, -7) == -5, -2 * 5 * (-3) == 30,
 7 + 2 * (-3) == 1, (-7 + 2) * (-2) == 10, 4 * (-3) + 10 == -2,
 -8 + 3 * (-2) == -14, Fr(20, -5) * 3 == -12, (-4) ** 2 - 7 == 9,
 # hinges
 max(-10, -1, -4, -7) == -1, -4 + 9 == 5, 5 - (-2) == 7, Fr(-32, -8) == 4,
 5 - 2 * (-3) == 11 and 5 - 6 == -1 and (5 - 2) * (-3) == -9,
 (-2) ** 2 * 3 - 5 == 7 and -4 * 3 - 5 == -17 and (-2) ** 2 * (3 - 5) == -8 and 5 - 12 == -7,
 # CAT
 (-6 + 4) / 2 == -1, sorted([-12, 5, -1, 0, -20], reverse=True) == [5, 0, -1, -12, -20],
 -40 + 25 - 30 == -45, -5 + 8 == 3 and 4 - 6 == -2, -3 + (4 - 1) == 0,
 2 + (-5) == -3, -7 - (-3) + (-4) == -8, 10 + (-4) - (-7) == 13,
 5 * (-4) == -20, (-1) ** 4 == 1, Fr(Fr(-60, -5), -3) == -4,
 Fr(-12, 2 - 6) + 3 == 6, -2 * 5 == -10 and 5 - 3 * (-2) == 11, 6 * 4 - 40 == -16,
 3 * (-4 + 1) ** 2 - 20 == 7, -5 - Fr((-3) ** 2, 3) == -8, isqrt(49) - 4 * (-2) + (-10) == 5,
]
assert all(CHECKS), [i for i, c in enumerate(CHECKS) if not c]
assert EXIT.keys() == HINGE.keys() == QUESTIONS.keys()
assert all(len(v) == 3 for v in EXIT.values()) and all(len(v) == 3 for v in QUESTIONS.values())
assert all(sum(ok for _, ok in h[1]) == 1 and len(h[1]) == 4 for h in HINGE.values())
