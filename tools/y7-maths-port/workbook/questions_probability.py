"""Review questions for the Year 7 Probability workbook (8G, 8H, 8I, L8).

EXIT (three per lesson) and HINGE (one per lesson) fill the unit review;
QUESTIONS (three per lesson) fill the CAT review. All are NEW: none of the
slides' mini-tests, We Do, hinge, problem-solving, exercise or exit
questions is repeated (check with check_repeats.py). Every answer is worked
again in CHECKS, asserted when the workbook is built.
"""
from fractions import Fraction as Fr
from itertools import product

def B(s): return r'\textbf{' + s + '}'
def F(a, b): return r'\(\dfrac{%d}{%d}\)' % (a, b)
def M(s): return r'\(' + s + r'\)'

DIE = range(1, 7)
TWO = list(product(DIE, DIE))

EXIT = {
 '8G': [('Describe the chance of rolling a number less than 7 on a normal die.', 'Certain.'),
        ('List the sample space for a spinner numbered 1 to 5.', '{1, 2, 3, 4, 5}.'),
        ('On a normal die, write the event “a multiple of 3” as a set. What is ' + M('n(S)') + '?', '{3, 6}; ' + M('n(S)') + ' = 6.')],
 '8H': [('A letter is chosen at random from the word APPLE. Find P(P).', F(2, 5) + '.'),
        ('A bag has 3 red and 7 blue marbles. Find P(red) as a decimal.', F(3, 10) + ' = 0.3.'),
        ('Find P(a prime number) on a normal die, as a percentage.', '{2, 3, 5}: ' + F(3, 6) + ' = 50%.')],
 '8I': [('A coin landed tails 33 times in 60 tosses. Find the experimental P(tails) as a decimal.', F(33, 60) + ' = 0.55.'),
        ('A spinner has P(green) = 0.2. How many greens would you expect in 150 spins?', '0.2 × 150 = 30.'),
        ('Which gives a better estimate of a probability: 20 trials or 2000 trials?', '2000 trials.')],
 'L8': [('A coin is tossed and a die is rolled. How many outcomes are there?', '2 × 6 = 12.'),
        ('Two coins are tossed. Find P(two tails).', 'TT is 1 of 4: ' + F(1, 4) + '.'),
        ('Two dice are rolled. In how many ways can the sum be 5?', '4 ways: 1+4, 2+3, 3+2, 4+1.')],
}

HINGE = {
 '8G': ('Which event is best described as “unlikely”?',
        [('Rolling a 6 on a die', 1), ('Tossing heads on a coin', 0), ('Rolling less than 5 on a die', 0), ('Rolling a 0 on a die', 0)],
        B('Rolling a 6') + ' is 1 chance in 6. Heads is an even chance; less than 5 is 4 in 6 (likely); a 0 is impossible.'),
 '8H': ('A spinner has 5 equal sectors: 2 red and 3 yellow. What is P(red)?',
        [(F(2, 5), 1), (F(2, 3), 0), (F(3, 5), 0), (F(1, 2), 0)],
        'Favourable ÷ total = ' + B('2 out of 5') + '. ' + F(2, 3) + ' compared red with yellow, not with the total; ' + F(3, 5) + ' is P(yellow); ' + F(1, 2) + ' treats red and yellow as equally likely.'),
 '8I': ('A die is rolled 50 times and shows a 3 twelve times. What is the experimental P(3)?',
        [(F(12, 50), 1), (F(1, 6), 0), (F(12, 38), 0), (F(3, 50), 0)],
        'Frequency ÷ total trials = ' + B('12 out of 50') + ' (0.24). ' + F(1, 6) + ' is the theoretical value; ' + F(12, 38) + ' divided by the non-3s; ' + F(3, 50) + ' used the face, not its frequency.'),
 'L8': ('Two coins are tossed. What is P(one head and one tail)?',
        [(F(1, 2), 1), (F(1, 3), 0), (F(1, 4), 0), (F(2, 3), 0)],
        'The outcomes are HH, HT, TH, TT; two of the four mix: ' + B('one half') + '. ' + F(1, 3) + ' treats HT and TH as one outcome; ' + F(1, 4) + ' counted only HT.'),
}

QUESTIONS = {
 '8G': [('Give each a number on the 0–1 chance scale: (a) the day after a Monday being a Tuesday (b) rolling an 8 on a normal die (c) a coin landing heads.',
         '(a) ' + B('1') + ', certain (b) ' + B('0') + ', impossible (c) ' + B('½') + ', even chance.'),
        ('A card is drawn from cards numbered 1 to 12. Write the event “greater than 8” and the event “a multiple of 4” as sets.',
         B('{9, 10, 11, 12}') + ' and ' + B('{4, 8, 12}') + '.'),
        ('Ben says rolling a die has two outcomes: “6” and “not 6”. Is that the sample space? Explain.',
         B('No') + ': the sample space lists every single outcome, {1, 2, 3, 4, 5, 6}. “Not 6” is an event made of five outcomes.')],
 '8H': [('A bag holds 4 red, 5 green and 1 white counter. Find P(not green).', '5 of the 10 are not green: ' + B(F(5, 10) + ' = ½') + '.'),
        ('One letter is picked at random from the word MATHEMATICS. Find P(M) and P(a vowel).', '11 letters: P(M) = ' + B(F(2, 11)) + '; vowels A, E, A, I: P(vowel) = ' + B(F(4, 11)) + '.'),
        ('A spinner has 8 equal sectors. Colour it so that P(blue) = ¼ and P(red) = ½, and the rest yellow. What is P(yellow)?', '2 blue, 4 red, 2 yellow: P(yellow) = ' + B(F(2, 8) + ' = ¼') + '.')],
 '8I': [('A drawing pin landed point up 52 times in 80 drops. Estimate P(point down), and how many point-down landings to expect in 500 drops.',
         F(28, 80) + ' = ' + B('0.35') + '; 0.35 × 500 = ' + B('175') + '.'),
        ('A die is rolled 24 times and shows a 6 only once. Does that prove the die is unfair? Explain.',
         B('No') + ': 24 rolls is a small number of trials. We would expect about 4 sixes, but short runs vary a lot. Roll it many more times.'),
        ('In a survey, 46 of 200 students walk to school. About how many of a school’s 900 students walk?', F(46, 200) + ' = 0.23; 0.23 × 900 = ' + B('207') + '.')],
 'L8': [('Two dice are rolled. Find P(a sum of 4).', '1+3, 2+2, 3+1: ' + B(F(3, 36) + ' = ' + F(1, 12)) + '.'),
        ('A coin is tossed three times. List the sample space and find P(exactly two heads).', 'HHH, HHT, HTH, HTT, THH, THT, TTH, TTT; HHT, HTH, THH: ' + B(F(3, 8)) + '.'),
        ('Two dice are rolled. Find P(both even).', '3 × 3 = 9 of 36: ' + B(F(9, 36) + ' = ¼') + '.')],
}

CHECKS = [
 # exit tickets
 all(x < 7 for x in DIE), [x for x in DIE if x % 3 == 0] == [3, 6],
 Fr('APPLE'.count('P'), 5) == Fr(2, 5), Fr(3, 10) == Fr('0.3'), Fr(sum(x in (2, 3, 5) for x in DIE), 6) == Fr(1, 2),
 33 / 60 == 0.55, 0.2 * 150 == 30, 2 * 6 == 12,
 Fr(1, 4) == Fr(1, len(list(product('HT', 'HT')))), sum(a + b == 5 for a, b in TWO) == 4,
 # hinges
 Fr(1, 6) < Fr(1, 2), Fr(4, 6) > Fr(1, 2), Fr(2, 5) != Fr(2, 3), Fr(12, 50) == Fr('0.24'),
 Fr(sum(a != b for a, b in product('HT', 'HT')), 4) == Fr(1, 2),
 # CAT
 [x for x in range(1, 13) if x > 8] == [9, 10, 11, 12], [x for x in range(1, 13) if x % 4 == 0] == [4, 8, 12],
 Fr(4 + 1, 10) == Fr(1, 2), Fr('MATHEMATICS'.count('M'), 11) == Fr(2, 11),
 sum(c in 'AEIOU' for c in 'MATHEMATICS') == 4, Fr(8 - 2 - 4, 8) == Fr(1, 4),
 Fr(80 - 52, 80) == Fr(35, 100), 0.35 * 500 == 175, 24 / 6 == 4, round(46 / 200 * 900) == 207,
 Fr(sum(a + b == 4 for a, b in TWO), 36) == Fr(1, 12),
 Fr(sum(t.count('H') == 2 for t in product('HT', repeat=3)), 8) == Fr(3, 8),
 Fr(sum(a % 2 == 0 and b % 2 == 0 for a, b in TWO), 36) == Fr(1, 4),
]
assert all(CHECKS), [i for i, c in enumerate(CHECKS) if not c]
assert EXIT.keys() == HINGE.keys() == QUESTIONS.keys()
assert all(len(v) == 3 for v in EXIT.values()) and all(len(v) == 3 for v in QUESTIONS.values())
assert all(sum(ok for _, ok in h[1]) == 1 and len(h[1]) == 4 for h in HINGE.values())
