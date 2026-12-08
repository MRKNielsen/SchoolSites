"""Unit-review questions for the Year 7 Whole Numbers & Number Patterns workbook.

The two-page review after each unit has an exit-ticket section (three short
questions per lesson) and a hinge-question section (one multiple-choice
question per lesson). These are NEW questions on the same skills: the slides'
own exit tickets and hinge questions are already used in class, so the review
does not repeat them. tools/y7-maths-port/workbook/README.md explains how to
check new questions against the decks for repeats.

Text is LaTeX in the same style as the rest of the workbook (Unicode × − ÷).
Every answer is worked out again in CHECKS and asserted when the workbook is
built, so a typo in an answer stops the build instead of reaching a student.
"""
from math import gcd, isqrt

def lcm(a, b): return a * b // gcd(a, b)
def is_prime(n): return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
def factors(n): return [d for d in range(1, n + 1) if n % d == 0]

# code: [(question, answer), ...] three per lesson
EXIT = {
 '1C': [('Work out 57 + 36 mentally.', '93.'),
        ('Work out 92 − 47 mentally.', '45 (92 − 50 + 3).'),
        ('Which strategy suits 426 + 298?', 'Compensating: 426 + 300 − 2 = 724.')],
 '1D': [('Work out 485 + 276.', '761.'),
        ('Work out 700 − 348.', '352.'),
        ('Estimate 604 + 389.', '≈ 1000 (exact 993).')],
 '1E': [('Work out 5 × 34 mentally.', '170 (5×30 + 5×4).'),
        ('Work out 25 × 8.', '200.'),
        ('Write 9 × 16 using the distributive law.', '9×10 + 9×6 = 90 + 54 = 144.')],
 '1F': [('Work out 73 × 1000.', '73 000.'),
        ('Work out 24 × 300.', '7200.'),
        ('Estimate 389 × 21.', '≈ 400×20 = 8000 (exact 8169).')],
 '1G': [('Work out 91 ÷ 7.', '13.'),
        ('Work out 158 ÷ 6 (give the remainder).', '26 r 2.'),
        ('45 muffins, packs of 4. How many full packs?', '11 full packs (1 left over).')],
 '1H': [('Round 837 to the nearest 10.', '840.'),
        ('Estimate 59 × 33.', '≈ 60×30 = 1800.'),
        ('Round 3 962 to the nearest 100.', '4000.')],
 '1I': [('Evaluate 18 − 3 × 5.', '3.'),
        ('Evaluate (18 − 3) × 5.', '75.'),
        ('Write ‘the difference of 9 and 4, times 6’.', '(9 − 4) × 6 = 30.')],
 '2A': [(r'List all the factors of \textbf{28}.', '1, 2, 4, 7, 14, 28.'),
        (r'Write the first four multiples of \textbf{13}.', '13, 26, 39, 52.'),
        ('Is 8 a factor of 52?', 'No (52 = 8×6 + 4).')],
 '2B': [('HCF of 18 and 24?', '6.'),
        ('LCM of 6 and 8?', '24.'),
        ('HCF or LCM: when do two events next coincide?', 'LCM.')],
 '2C': [('Is 732 divisible by 3?', 'Yes (sum 12).'),
        ('Is 1345 divisible by 5?', 'Yes (ends 5).'),
        ('Is 618 divisible by 4?', 'No (18 is not ÷4).')],
 '2D': [('Is 39 prime or composite?', 'Composite (3×13).'),
        ('List the prime factors of 45.', '3 and 5.'),
        ('Is 2 prime?', 'Yes — the only even prime.')],
 '2E': [('Write 4×4×4×4×4 in index form.', r'4\textsuperscript{5}.'),
        (r'Evaluate 5\textsuperscript{3}.', '125.'),
        (r'Evaluate 2\textsuperscript{3} + 4\textsuperscript{2}.', '8 + 16 = 24.')],
 '2F': [('Write 44 in prime factor form.', r'2\textsuperscript{2} × 11.'),
        ('Write 54 in prime factor form.', r'2 × 3\textsuperscript{3}.'),
        (r'Which number is 2 × 3\textsuperscript{2} × 5?', '90.')],
 '2G': [(r'Evaluate 17\textsuperscript{2}.', '289.'),
        (r'Evaluate \(\sqrt{225}\).', '15.'),
        (r'\(\sqrt{40}\) is between which whole numbers?', '6 and 7.')],
 '2H': [('Next two: 11, 17, 23, …', '29, 35 (+6).'),
        ('Next two: 4, 20, 100, …', '500, 2500 (×5).'),
        ('1000, 100, 10: difference or ratio?', 'Ratio (÷10).')],
 '2I': [('Continue 9, 15, 21, … (two terms).', '27, 33.'),
        ('If sticks = 4 × n, how many for 9 shapes?', '36.'),
        ('Step size of 5, 13, 21?', '+8.')],
 '2J': [('output = input − 3; input 12 →?', '9.'),
        ('output = (3 × input) + 2; input 6 →?', '20.'),
        ('Rule for 2→16, 3→24, 4→32?', 'output = input × 8.')],
}

# code: (question, [(option text, correct?), ...] lettered A–D, explanation)
HINGE = {
 '1C': ('Using compensating, 73 − 29 = ?',
        [('73 − 30 − 1', 0), ('73 − 30 + 1', 1), ('73 + 30 − 1', 0), ('73 − 30 − 9', 0)],
        r"Round 29 up to 30 (that's 1 too many taken away), so \textbf{subtract 30 then add 1}: 43 + 1 = \textbf{44}."),
 '1D': ('In the subtraction 82 − 37, the ones column is 2 − 7. What happens next?',
        [('Swap it to 7 − 2 = 5', 0), ('Trade 1 ten: 12 − 7 = 5, and the 8 tens become 7', 1),
         ('Write 0 in the ones column', 0), ('Subtract the tens first, then stop', 0)],
        r'You can’t take 7 from 2, so \textbf{trade 1 ten for 10 ones}: 12 − 7 = 5 and 7 tens − 3 tens = 4 tens. 82 − 37 = \textbf{45}.'),
 '1E': ('Which shows the distributive law used correctly for 7 × 48?',
        [('7×50 − 7×2', 1), ('7×50 − 2', 0), ('7×50 + 7×2', 0), ('7×50 × 2', 0)],
        r'48 = 50 − 2, and \textbf{both parts are multiplied by 7}: 350 − 14 = \textbf{336}.'),
 '1F': ('In long multiplication 157 × 34, the second row (157 × 3 tens) should be written as…',
        [('471', 0), ('4710', 1), ('47 100', 0), ('1570', 0)],
        r'157 × 3 tens = 157 × 30 = \textbf{4710} — the placeholder \textbf{0} puts it in the tens column. 157 × 34 = \textbf{5338}.'),
 '1G': ('75 guests sit at tables of 6. How many tables are needed?',
        [('12', 0), ('12 remainder 3', 0), ('13', 1), ('14', 0)],
        r'75 ÷ 6 = 12 remainder 3. Those 3 guests still need a table, so round \textbf{up} to \textbf{13}.'),
 '1H': (r'Rounded to the nearest 10, what is \textbf{2 395}?',
        [('2 390', 0), ('2 400', 1), ('2 300', 0), ('2 000', 0)],
        r'The digit right of the tens place is \textbf{5} (in 2 39\textbf{5}), so round \textbf{up}: \textbf{2 400}.'),
 '1I': (r'What is the value of \textbf{20 − 12 ÷ 4}?',
        [('2', 0), ('17', 1), ('8', 0), ('23', 0)],
        r'Division comes before subtraction: 12 ÷ 4 = 3, then 20 − 3 = \textbf{17}. (2 comes from wrongly subtracting first.)'),
 '2A': (r'Which list gives \textbf{all} the factors of \textbf{45}?',
        [('1, 3, 5, 9, 15, 45', 1), ('3, 5, 9, 15', 0), ('1, 3, 5, 15, 45', 0), ('45, 90, 135, 180', 0)],
        r'Factor pairs of 45: 1×45, 3×15, 5×9 → \textbf{1, 3, 5, 9, 15, 45}. B forgets 1 and 45; C misses 9; D are \textbf{multiples}, not factors.'),
 '2B': (r'What is the \textbf{highest common factor} of 16 and 24?',
        [('4', 0), ('8', 1), ('48', 0), ('2', 0)],
        r'Factors of 16: 1, 2, 4, \textbf{8}, 16. Factors of 24: 1, 2, 3, 4, 6, \textbf{8}, 12, 24. The highest shared is \textbf{8}. (2 and 4 are common factors but not the highest; 48 is the LCM.)'),
 '2C': (r'Which test shows a number is divisible by \textbf{4}?',
        [('It ends in 4', 0), ('Its last two digits divide by 4', 1), ('Its digit sum divides by 4', 0), ('It is an even number', 0)],
        r'A number is divisible by 4 when its \textbf{last two digits} are divisible by 4 (e.g. 316 → 16 ÷ 4 = 4).'),
 '2D': (r'Which of these is a \textbf{prime} number?',
        [('39', 0), ('41', 1), ('49', 0), ('51', 0)],
        r'\textbf{41} has only two factors (1 and 41). 39 = 3×13, 49 = 7×7, 51 = 3×17 are all composite.'),
 '2E': (r'What is the value of \textbf{3\textsuperscript{4}}?',
        [('12', 0), ('81', 1), ('34', 0), ('7', 0)],
        r'3\textsuperscript{4} = 3×3×3×3 = \textbf{81}. (12 comes from 3×4; 34 from reading the digits; 7 from 3+4.)'),
 '2F': (r'What is \textbf{80} written in prime factor form?',
        [('8 × 10', 0), (r'2\textsuperscript{4} × 5', 1), ('2 × 5 × 8', 0), (r'2\textsuperscript{3} × 5', 0)],
        r'Keep splitting until all factors are prime: 80 = 2×2×2×2×5 = \textbf{2\textsuperscript{4} × 5}. A and C still contain composite numbers; D is only 40.'),
 '2G': (r'What is \textbf{\(\sqrt{400}\)}?',
        [('200', 0), ('20', 1), ('40', 0), ('80', 0)],
        r'\(\sqrt{400}\) asks ‘what times itself is 400?’ → 20×20 = 400, so \textbf{20}. (200 halves it; 40 doubles 20.)'),
 '2H': (r'What are the next two terms of \textbf{7, 14, 28, 56, …}?',
        [('63, 70', 0), ('112, 224', 1), ('84, 112', 0), ('60, 64', 0)],
        r'Each term is ×2 (a common ratio): 56×2 = 112, 112×2 = \textbf{224}. (63, 70 would be adding 7; this pattern multiplies.)'),
 '2I': (r'A stick pattern goes 6, 11, 16, 21, … How many sticks in the \textbf{7th} shape?',
        [('31', 0), ('36', 1), ('41', 0), ('42', 0)],
        r'Add 5 each shape: 26 (5th), 31 (6th), \textbf{36} (7th). (42 comes from 6 × 7.)'),
 '2J': (r'For the rule \textbf{output = (2 × input) + 5}, what is the output when the input is \textbf{4}?',
        [('13', 1), ('18', 0), ('11', 0), ('8', 0)],
        r'Multiply first: 2 × 4 = 8, then add 5 → \textbf{13}. (18 comes from adding 5 to the input first.)'),
}

CHECKS = [
 57 + 36 == 93, 92 - 47 == 45, 426 + 298 == 724,
 485 + 276 == 761, 700 - 348 == 352, 604 + 389 == 993,
 5 * 34 == 170, 25 * 8 == 200, 9 * 16 == 144,
 73 * 1000 == 73000, 24 * 300 == 7200, 389 * 21 == 8169,
 91 // 7 == 13 and 91 % 7 == 0, divmod(158, 6) == (26, 2), divmod(45, 4) == (11, 1),
 round(837, -1) == 840, 60 * 30 == 1800, round(3962, -2) == 4000,
 18 - 3 * 5 == 3, (18 - 3) * 5 == 75, (9 - 4) * 6 == 30,
 factors(28) == [1, 2, 4, 7, 14, 28], [13 * k for k in (1, 2, 3, 4)] == [13, 26, 39, 52], 52 % 8 == 4,
 gcd(18, 24) == 6, lcm(6, 8) == 24,
 732 % 3 == 0, 1345 % 5 == 0, 618 % 4 != 0,
 not is_prime(39) and 39 == 3 * 13, sorted({p for p in range(2, 46) if 45 % p == 0 and is_prime(p)}) == [3, 5], is_prime(2),
 4 ** 5 == 4 * 4 * 4 * 4 * 4, 5 ** 3 == 125, 2 ** 3 + 4 ** 2 == 24,
 2 ** 2 * 11 == 44, 2 * 3 ** 3 == 54, 2 * 3 ** 2 * 5 == 90,
 17 ** 2 == 289, 15 ** 2 == 225, isqrt(40) == 6,
 [23 + 6, 29 + 6] == [29, 35], [100 * 5, 500 * 5] == [500, 2500] and 4 * 5 == 20, 1000 // 10 == 100,
 [21 + 6, 27 + 6] == [27, 33], 4 * 9 == 36, 13 - 5 == 8 and 21 - 13 == 8,
 12 - 3 == 9, 3 * 6 + 2 == 20, all(i * 8 == o for i, o in ((2, 16), (3, 24), (4, 32))),
 # hinges
 73 - 30 + 1 == 73 - 29 == 44, 82 - 37 == 45, 7 * 50 - 7 * 2 == 7 * 48 == 336,
 157 * 30 == 4710 and 157 * 34 == 5338, divmod(75, 6) == (12, 3), round(2395 + 0.1, -1) == 2400,
 20 - 12 // 4 == 17 and (20 - 12) // 4 == 2, factors(45) == [1, 3, 5, 9, 15, 45],
 gcd(16, 24) == 8 and lcm(16, 24) == 48, 316 % 4 == 0,
 is_prime(41) and not any(map(is_prime, (39, 49, 51))), 3 ** 4 == 81,
 2 ** 4 * 5 == 80 and 2 ** 3 * 5 == 40, 20 * 20 == 400, [56 * 2, 112 * 2] == [112, 224],
 6 + 5 * 6 == 36, 2 * 4 + 5 == 13 and (4 + 5) * 2 == 18,
]
assert all(CHECKS), [i for i, c in enumerate(CHECKS) if not c]
assert all(len(v) == 3 for v in EXIT.values())
assert EXIT.keys() == HINGE.keys()
assert all(sum(ok for _, ok in h[1]) == 1 and len(h[1]) == 4 for h in HINGE.values())
