"""CAT review questions for the Year 7 Whole Numbers & Number Patterns workbook.

These are NEW problem-solving questions, three per lesson, deliberately
different from each lesson's own You Do questions (which the workbook already
prints in that lesson's Problem solving part). Text is LaTeX. Each answer's
key value is computed in CHECKS and asserted when the workbook is built, so a
typo in an answer stops the build instead of reaching a student.
"""
from math import gcd, isqrt

def lcm(a, b): return a * b // gcd(a, b)

def is_prime(n): return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

# code: [(question, answer), ...]
QUESTIONS = {
 '1C': [
  (r'A canteen sold 167 pies on Monday and 158 on Tuesday. How many pies altogether?',
   r'167 + 158 = \textbf{325 pies} (e.g. 167 + 160 $-$ 2).'),
  (r'A water tank holds 800\,L. After 365\,L is used, how much water is left?',
   r'800 $-$ 365 = \textbf{435\,L}.'),
  (r'Use compensating to work out \textbf{498 + 275}. Show each step.',
   r'498 + 275 = 500 + 275 $-$ 2 = 775 $-$ 2 = \textbf{773}.'),
 ],
 '1D': [
  (r'A library has 2\,486 fiction books and 1\,937 non-fiction books. How many books is that in total?',
   r'2\,486 + 1\,937 = \textbf{4\,423 books}.'),
  (r'A car\textquotesingle s odometer read 23\,405\,km at the start of a trip and 24\,162\,km at the end. How long was the trip?',
   r'24\,162 $-$ 23\,405 = \textbf{757\,km}.'),
  (r'Find the missing digit: \;4\,$\square$\,7 + 285 = 762.',
   r'762 $-$ 285 = 477, so the missing digit is \textbf{7}.'),
 ],
 '1E': [
  (r'A theatre has 9 rows of 47 seats. How many seats are there?',
   r'9 $\times$ 47 = \textbf{423 seats}.'),
  (r'Tickets cost \$6 each. How much do 138 tickets cost?',
   r'6 $\times$ 138 = \textbf{\$828}.'),
  (r'Use the distributive law to work out \textbf{8 $\times$ 39}.',
   r'8 $\times$ 40 $-$ 8 $\times$ 1 = 320 $-$ 8 = \textbf{312}.'),
 ],
 '1F': [
  (r'A school orders 36 boxes of 144 pencils. How many pencils is that?',
   r'144 $\times$ 36 = \textbf{5\,184 pencils}.'),
  (r'A bus travels 285\,km each day. How far does it travel in 23 days?',
   r'285 $\times$ 23 = \textbf{6\,555\,km}.'),
  (r'Estimate \textbf{412 $\times$ 31} first, then calculate it exactly.',
   r'Estimate 400 $\times$ 30 = 12\,000. Exact: 412 $\times$ 31 = \textbf{12\,772}.'),
 ],
 '1G': [
  (r'460 students are going on camp in buses that hold 8 students each. How many buses are needed?',
   r'460 $\div$ 8 = 57 r 4, so \textbf{58 buses} (the 4 left over still need a bus).'),
  (r'\$1\,734 is shared equally among 6 people. How much does each person get?',
   r'1\,734 $\div$ 6 = \textbf{\$289}.'),
  (r'250 eggs are packed into cartons of 6. How many cartons are filled, and how many eggs are left over?',
   r'250 $\div$ 6 = 41 r 4: \textbf{41 full cartons, 4 eggs left over}.'),
 ],
 '1H': [
  (r'Round 7\,482 to the nearest hundred, and to the nearest thousand.',
   r'Nearest hundred: \textbf{7\,500}. Nearest thousand: \textbf{7\,000}.'),
  (r'Use leading-digit approximation to estimate \textbf{589 $\times$ 21}.',
   r'600 $\times$ 20 = \textbf{12\,000} (exact 12\,369).'),
  (r'A shopping bill has items costing \$38, \$72, \$19 and \$45. Estimate the total by rounding each to the nearest ten, then find the exact total.',
   r'Estimate 40 + 70 + 20 + 50 = \textbf{\$180}. Exact: \textbf{\$174}.'),
 ],
 '1I': [
  (r'Evaluate \textbf{36 $\div$ (4 + 5) $\times$ 3}.',
   r'36 $\div$ 9 $\times$ 3 = 4 $\times$ 3 = \textbf{12}.'),
  (r'Insert one pair of brackets to make this true: \;4 + 6 $\times$ 5 $-$ 2 = 48.',
   r'\textbf{(4 + 6)} $\times$ 5 $-$ 2 = 50 $-$ 2 = 48.'),
  (r'Tom buys 3 drinks at \$4 each and 2 pies at \$5 each, and pays with \$50. Write one expression for his change, then evaluate it.',
   r'50 $-$ (3 $\times$ 4 + 2 $\times$ 5) = 50 $-$ 22 = \textbf{\$28}.'),
 ],
 '2A': [
  (r'List all the factors of 42. How many factors does 42 have?',
   r'1, 2, 3, 6, 7, 14, 21, 42: \textbf{8 factors}.'),
  (r'Is 91 a multiple of 7? Explain.',
   r'\textbf{Yes}: 7 $\times$ 13 = 91.'),
  (r'48 chairs are set out in equal rows. List every way to do this with at least 4 rows and at least 4 chairs in each row.',
   r'\textbf{4 rows of 12, 6 rows of 8, 8 rows of 6, 12 rows of 4}.'),
 ],
 '2B': [
  (r'Find the highest common factor of 36 and 60.',
   r'HCF = \textbf{12}.'),
  (r'One light flashes every 8 seconds and another every 12 seconds. They flash together now. How long until they next flash together?',
   r'LCM of 8 and 12 = \textbf{24 seconds}.'),
  (r'42 apples and 70 oranges are packed into identical bags with nothing left over. What is the greatest number of bags, and what goes in each bag?',
   r'HCF of 42 and 70 = \textbf{14 bags}, each with \textbf{3 apples and 5 oranges}.'),
 ],
 '2C': [
  (r'Is 7\,452 divisible by 3? By 9? Use the digit-sum test.',
   r'Digit sum 7 + 4 + 5 + 2 = 18: divisible by \textbf{both 3 and 9}.'),
  (r'What is the smallest digit that makes 74\,$\square$ divisible by 6?',
   r'It must be even and have a digit sum divisible by 3: \textbf{4} (744).'),
  (r'Is 1\,236 divisible by 4? Explain using the test.',
   r'Last two digits 36 $\div$ 4 = 9, so \textbf{yes}.'),
 ],
 '2D': [
  (r'List all the prime numbers between 30 and 50.',
   r'\textbf{31, 37, 41, 43, 47}.'),
  (r'Is 87 prime or composite? Explain.',
   r'\textbf{Composite}: 87 = 3 $\times$ 29.'),
  (r'Write 36 as the sum of two prime numbers in as many different ways as you can.',
   r'\textbf{5 + 31, \;7 + 29, \;13 + 23, \;17 + 19}.'),
 ],
 '2E': [
  (r'Write 7 $\times$ 7 $\times$ 7 in index form, then evaluate it.',
   r'7\textsuperscript{3} = \textbf{343}.'),
  (r'Evaluate 2\textsuperscript{5} $-$ 3\textsuperscript{3}.',
   r'32 $-$ 27 = \textbf{5}.'),
  (r'Which is larger, 2\textsuperscript{6} or 6\textsuperscript{2}? By how much?',
   r'2\textsuperscript{6} = 64, 6\textsuperscript{2} = 36: \textbf{2\textsuperscript{6} is larger by 28}.'),
 ],
 '2F': [
  (r'Express 126 in prime factor form using a factor tree.',
   r'126 = 2 $\times$ 63 = 2 $\times$ 7 $\times$ 9 = \textbf{2 $\times$ 3\textsuperscript{2} $\times$ 7}.'),
  (r'Use prime factors to find the HCF and LCM of 18 and 30.',
   r'18 = 2 $\times$ 3\textsuperscript{2}, 30 = 2 $\times$ 3 $\times$ 5. HCF = \textbf{6}, LCM = \textbf{90}.'),
  (r'A number\textquotesingle s prime factor form is 2\textsuperscript{2} $\times$ 3 $\times$ 5. What is the number? Is it divisible by 10?',
   r'\textbf{60}; \textbf{yes} (it has the factors 2 and 5).'),
 ],
 '2G': [
  (r'Evaluate 13\textsuperscript{2} and \(\sqrt{196}\).',
   r'13\textsuperscript{2} = \textbf{169}; \(\sqrt{196}\) = \textbf{14}.'),
  (r'A square garden has an area of 256\,m\textsuperscript{2}. How long is each side, and what is its perimeter?',
   r'Side \(\sqrt{256}\) = \textbf{16\,m}; perimeter \textbf{64\,m}.'),
  (r'Between which two whole numbers does \(\sqrt{70}\) lie?',
   r'8\textsuperscript{2} = 64 and 9\textsuperscript{2} = 81, so between \textbf{8 and 9}.'),
 ],
 '2H': [
  (r'Find the next three terms: \;7, 13, 19, 25, \ldots',
   r'\textbf{31, 37, 43} (add 6).'),
  (r'Find the next two terms and describe the rule: \;5, 15, 45, 135, \ldots',
   r'\textbf{405, 1\,215}; multiply by 3 each time.'),
  (r'Find the 10th term of \;4, 9, 14, 19, \ldots',
   r'4 + 9 $\times$ 5 = \textbf{49}.'),
 ],
 '2I': [
  (r'Triangles are made in a row from sticks and share sides: 1 triangle uses 3 sticks, 2 use 5, 3 use 7. How many sticks are needed for 8 triangles?',
   r'Add 2 each time: \textbf{17 sticks}.'),
  (r'Write a rule for the number of sticks ($s$) needed for $t$ triangles.',
   r'\textbf{$s$ = 2 $\times$ $t$ + 1}.'),
  (r'Using your rule, how many triangles can be made with 41 sticks?',
   r'2 $\times$ $t$ + 1 = 41, so \textbf{20 triangles}.'),
 ],
 '2J': [
  (r'For the rule output = 3 $\times$ input + 2, find the outputs for inputs 1, 2, 3 and 4.',
   r'\textbf{5, 8, 11, 14}.'),
  (r'Find the rule: inputs 2, 3, 4, 5 give outputs 9, 13, 17, 21.',
   r'\textbf{output = 4 $\times$ input + 1}.'),
  (r'The rule is output = 5 $\times$ input $-$ 3. What input gives an output of 47?',
   r'5 $\times$ input = 50, so input = \textbf{10}.'),
 ],
}

# every key number above, worked out independently
CHECKS = [
 167 + 158 == 325, 800 - 365 == 435, 498 + 275 == 773,
 2486 + 1937 == 4423, 24162 - 23405 == 757, 477 + 285 == 762,
 9 * 47 == 423, 6 * 138 == 828, 8 * 39 == 312,
 144 * 36 == 5184, 285 * 23 == 6555, 412 * 31 == 12772,
 divmod(460, 8) == (57, 4), 1734 // 6 == 289 and 1734 % 6 == 0, divmod(250, 6) == (41, 4),
 round(7482, -2) == 7500, round(7482, -3) == 7000, 589 * 21 == 12369, 38 + 72 + 19 + 45 == 174,
 36 // (4 + 5) * 3 == 12, (4 + 6) * 5 - 2 == 48, 50 - (3 * 4 + 2 * 5) == 28,
 [d for d in range(1, 43) if 42 % d == 0] == [1, 2, 3, 6, 7, 14, 21, 42], 91 == 7 * 13,
 [(r, 48 // r) for r in range(4, 13) if 48 % r == 0 and 48 // r >= 4] == [(4, 12), (6, 8), (8, 6), (12, 4)],
 gcd(36, 60) == 12, lcm(8, 12) == 24, gcd(42, 70) == 14 and 42 // 14 == 3 and 70 // 14 == 5,
 7452 % 3 == 0 and 7452 % 9 == 0, min(d for d in range(10) if (740 + d) % 6 == 0) == 4, 1236 % 4 == 0,
 [p for p in range(31, 50) if is_prime(p)] == [31, 37, 41, 43, 47], 87 == 3 * 29 and not is_prime(87),
 sorted((p, 36 - p) for p in range(2, 19) if is_prime(p) and is_prime(36 - p)) == [(5, 31), (7, 29), (13, 23), (17, 19)],
 7 ** 3 == 343, 2 ** 5 - 3 ** 3 == 5, 2 ** 6 - 6 ** 2 == 28,
 2 * 3 ** 2 * 7 == 126, gcd(18, 30) == 6 and lcm(18, 30) == 90, 2 ** 2 * 3 * 5 == 60 and 60 % 10 == 0,
 13 ** 2 == 169 and isqrt(196) ** 2 == 196 and isqrt(196) == 14, isqrt(256) == 16 and 16 * 16 == 256 and 4 * 16 == 64, isqrt(70) == 8,
 [25 + 6 * k for k in (1, 2, 3)] == [31, 37, 43], [135 * 3, 405 * 3] == [405, 1215] and 15 == 5 * 3 and 45 == 15 * 3, 4 + 9 * 5 == 49,
 [2 * t + 1 for t in (1, 2, 3)] == [3, 5, 7] and 2 * 8 + 1 == 17, (41 - 1) // 2 == 20,
 [3 * i + 2 for i in (1, 2, 3, 4)] == [5, 8, 11, 14], [4 * i + 1 for i in (2, 3, 4, 5)] == [9, 13, 17, 21],
 (47 + 3) // 5 == 10,
]
assert all(CHECKS), [i for i, c in enumerate(CHECKS) if not c]
assert all(len(v) == 3 for v in QUESTIONS.values())
