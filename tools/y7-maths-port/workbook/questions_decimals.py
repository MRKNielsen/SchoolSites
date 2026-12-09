"""Review questions for the Year 7 Decimals and Percentages workbook (5A-5I).

EXIT (three per lesson) and HINGE (one per lesson) fill the unit review;
QUESTIONS (three problem-solving questions per lesson) fill the CAT review.
All are NEW: the slides' own exit tickets, hinge and You Do questions are
already used in class. check_repeats.py --questions decimals lists slide text
that shares a question's numbers. Every answer is worked out again in CHECKS
(exact decimals), asserted when the workbook is built.
"""
from decimal import Decimal as D, ROUND_HALF_UP
from fractions import Fraction as Fr

def F(a, b): return r'\(\dfrac{%s}{%s}\)' % (a, b)
def B(s): return r'\textbf{' + s + '}'
def rnd(x, places): return D(x).quantize(D(1).scaleb(-places), rounding=ROUND_HALF_UP)

EXIT = {
 '5A': [('What is the value of the 3 in 7.135?', '0.03 (3 hundredths).'),
        ('Write ' + F(23, 1000) + ' as a decimal.', '0.023.'),
        ('Order 0.7, 0.67 and 0.076 from smallest.', '0.076, 0.67, 0.7.')],
 '5B': [('Round 7.468 to 1 dp.', '7.5.'),
        ('Round 2.0951 to 2 dp.', '2.10.'),
        ('Round 64.5 to the nearest whole number.', '65.')],
 '5C': [('Work out 5.3 + 2.68.', '7.98.'),
        ('Work out 8 − 2.45.', '5.55.'),
        ('Work out 0.7 + 0.45.', '1.15.')],
 '5D': [('Work out 6.7 × 100.', '670.'),
        ('Work out 38.5 ÷ 10.', '3.85.'),
        ('Work out 0.4 ÷ 1000.', '0.0004.')],
 '5E': [('Work out 3.2 × 4.', '12.8.'),
        ('Work out 0.6 × 0.3.', '0.18.'),
        ('Work out 2.5 × 0.4.', '1 (1.00).')],
 '5F': [('Work out 9.3 ÷ 3.', '3.1.'),
        ('Work out 2.8 ÷ 0.4.', '7.'),
        ('Work out 0.72 ÷ 0.08.', '9.')],
 '5G': [('Write ' + F(13, 100) + ' as a decimal.', '0.13.'),
        ('Write 0.65 as a fraction in simplest form.', F(65, 100) + ' = ' + F(13, 20) + '.'),
        ('Write ' + F(1, 5) + ' as a decimal.', '0.2.')],
 '5H': [('Write 0.27 as a percentage.', '27%.'),
        ('Write 4% as a decimal.', '0.04.'),
        ('Find 20% of 65.', '13.')],
 '5I': [('Write 3 out of 4 as a decimal.', '0.75.'),
        ('Share 28 in the ratio 3:4.', '12 and 16.'),
        (r'4 apples cost \$2. What do 10 apples cost?', r'\$5.')],
}

HINGE = {
 '5A': ('Which digit is in the thousandths place of 8.163?',
        [('8', 0), ('1', 0), ('6', 0), ('3', 1)],
        '8 is ones, 1 is tenths, 6 is hundredths and 3 is thousandths: the thousandths digit is ' + B('3') + '.'),
 '5B': ('Round 6.973 to 1 decimal place.',
        [('7.0', 1), ('6.9', 0), ('6.97', 0), ('7', 0)],
        'The next digit is 7, so the 9 tenths round up, which carries into the ones: ' + B('7.0') + '. (7 is right in value but drops the decimal place asked for.)'),
 '5C': ('What is 6 − 1.4?',
        [('5.4', 0), ('4.6', 1), ('5.6', 0), ('4.4', 0)],
        'Write 6 as 6.0: 6.0 − 1.4 = ' + B('4.6') + '. (5.4 comes from taking 0.4 off 6 and ignoring the 1.)'),
 '5D': ('What is 52.6 ÷ 100?',
        [('0.526', 1), ('5.26', 0), ('5260', 0), ('0.0526', 0)],
        'Dividing by 100 moves the digits 2 places right: ' + B('0.526') + '. (5.26 only divides by 10.)'),
 '5E': ('What is 0.7 × 0.6?',
        [('4.2', 0), ('0.42', 1), ('0.042', 0), ('42', 0)],
        '7 × 6 = 42, and there are 2 decimal places in the question, so ' + B('0.42') + '.'),
 '5F': ('What is 4.2 ÷ 0.7?',
        [('0.6', 0), ('6', 1), ('60', 0), ('0.06', 0)],
        'Scale both by 10: 42 ÷ 7 = ' + B('6') + '. Check: 6 × 0.7 = 4.2.'),
 '5G': ('Which decimal equals ' + F(3, 20) + '?',
        [('0.15', 1), ('0.32', 0), ('3.2', 0), ('0.3', 0)],
        F(3, 20) + ' = ' + F(15, 100) + ' = ' + B('0.15') + '. (0.32 just writes the 3 and 2 after the point.)'),
 '5H': ('Which is 1.2 written as a percentage?',
        [('12%', 0), ('120%', 1), ('1.2%', 0), ('0.12%', 0)],
        '1.2 × 100 = ' + B('120%') + ': more than one whole is more than 100%.'),
 '5I': ('24 is shared in the ratio 1:3. What is the larger share?',
        [('6', 0), ('18', 1), ('8', 0), ('16', 0)],
        'Total parts 4, so one part is 6. The larger share is 3 × 6 = ' + B('18') + '. (8 divides by 3 instead of 4.)'),
}

QUESTIONS = {
 '5A': [('Write 4 + 0.3 + 0.008 as a decimal.', B('4.308') + '.'),
        ('Three runners’ times are 12.5 s, 12.05 s and 12.45 s. Order them from fastest to slowest.', B('12.05 s, 12.45 s, 12.5 s') + ' (smallest time is fastest).'),
        ('Use the digits 2, 5 and 7 once each to make the largest number less than 1 with three decimal places.', B('0.752') + '.')],
 '5B': [(r'A bill comes to \$47.865. Round it to the nearest cent.', B(r'\$47.87') + ' (the next digit is 5, so round up).'),
        ('A runner’s time is 13.452 s. Round it to 1 dp and to 2 dp.', B('13.5 s') + ' and ' + B('13.45 s') + '.'),
        ('A number with 2 decimal places rounds to 3.8 (1 dp). What are the smallest and largest it could be?', B('3.75') + ' and ' + B('3.84') + '.')],
 '5C': [(r'Mia buys a book for \$12.95 and a pen for \$3.60. How much change does she get from \$20?', r'12.95 + 3.60 = 16.55; 20 − 16.55 = ' + B(r'\$3.45') + '.'),
        ('Three parcels weigh 2.4 kg, 1.75 kg and 0.6 kg. What is the total weight?', B('4.75 kg') + '.'),
        ('A 5 m rope has 1.35 m and 2.2 m cut off. How much is left?', '5 − 3.55 = ' + B('1.45 m') + '.')],
 '5D': [('A box of 1000 nails weighs 2.35 kg. How much does one nail weigh, in kg?', '2.35 ÷ 1000 = ' + B('0.00235 kg') + ' (2.35 g).'),
        (r'Tickets cost \$12.50 each. What do 100 tickets cost?', B(r'\$1250') + '.'),
        ('What number multiplied by 100 gives 47?', '47 ÷ 100 = ' + B('0.47') + '.')],
 '5E': [(r'Petrol costs \$1.95 per litre. What do 8 litres cost?', B(r'\$15.60') + '.'),
        ('A rectangle measures 4.5 m by 2.4 m. What is its area?', B('10.8') + ' m².'),
        ('Estimate 5.9 × 2.1, then work it out exactly.', 'Estimate 6 × 2 = 12. Exact: ' + B('12.39') + '.')],
 '5F': [(r'\$15.60 is shared equally between 4 friends. How much does each get?', B(r'\$3.90') + '.'),
        ('How many 0.25 L glasses can be filled from 3 L of juice?', '3 ÷ 0.25 = ' + B('12 glasses') + '.'),
        ('A car travels 172.8 km on 9.6 L of fuel. How far does it travel per litre?', '1728 ÷ 96 = ' + B('18 km') + '.')],
 '5G': [('Order 0.6, ' + F(5, 8) + ' and 0.58 from smallest.', F(5, 8) + ' = 0.625, so ' + B('0.58, 0.6, ' + F(5, 8)) + '.'),
        ('Write 0.125 as a fraction in simplest form.', F(125, 1000) + ' = ' + B(F(1, 8)) + '.'),
        ('Jo ran ' + F(3, 4) + ' km and Sam ran 0.8 km. Who ran further, and by how much?', F(3, 4) + ' = 0.75: ' + B('Sam, by 0.05 km') + '.')],
 '5H': [('Ali scored 0.85 of the marks on a test out of 40. What is that as a percentage, and how many marks?', B('85%') + ', ' + B('34 marks') + '.'),
        (r'An \$80 jacket is reduced by 15%. What is the sale price?', r'15% of 80 = 12, so ' + B(r'\$68') + '.'),
        ('Order 0.4, 45% and 0.38 from largest.', B('45%, 0.4, 0.38') + ' (0.45, 0.40, 0.38).')],
 '5I': [('Cordial is mixed with water in the ratio 1:4. How much cordial is in 2 L of drink?', '2 ÷ 5 = ' + B('0.4 L') + '.'),
        (r'5 notebooks cost \$8.50. What do 3 notebooks cost?', r'One costs \$1.70; 3 cost ' + B(r'\$5.10') + '.'),
        ('In a class of 25, 15 are girls. Write the proportion of girls as a decimal and a percentage.', F(15, 25) + ' = ' + B('0.6') + ' = ' + B('60%') + '.')],
}

CHECKS = [
 # exit tickets
 D('7.135') - D('7.1') - D('0.005') == D('0.03'), Fr(23, 1000) == Fr(D('0.023')), sorted([D('0.7'), D('0.67'), D('0.076')]) == [D('0.076'), D('0.67'), D('0.7')],
 rnd('7.468', 1) == D('7.5'), rnd('2.0951', 2) == D('2.10'), rnd('64.5', 0) == 65,
 D('5.3') + D('2.68') == D('7.98'), 8 - D('2.45') == D('5.55'), D('0.7') + D('0.45') == D('1.15'),
 D('6.7') * 100 == 670, D('38.5') / 10 == D('3.85'), D('0.4') / 1000 == D('0.0004'),
 D('3.2') * 4 == D('12.8'), D('0.6') * D('0.3') == D('0.18'), D('2.5') * D('0.4') == 1,
 D('9.3') / 3 == D('3.1'), D('2.8') / D('0.4') == 7, D('0.72') / D('0.08') == 9,
 Fr(13, 100) == Fr(D('0.13')), Fr(D('0.65')) == Fr(13, 20), Fr(1, 5) == Fr(D('0.2')),
 D('0.27') * 100 == 27, D(4) / 100 == D('0.04'), D('0.2') * 65 == 13,
 D(3) / 4 == D('0.75'), (28 // 7 * 3, 28 // 7 * 4) == (12, 16), D(2) / 4 * 10 == 5,
 # hinges
 str(D('8.163'))[-1] == '3', rnd('6.973', 1) == D('7.0'), 6 - D('1.4') == D('4.6'), D('52.6') / 100 == D('0.526'),
 D('0.7') * D('0.6') == D('0.42'), D('4.2') / D('0.7') == 6, Fr(3, 20) == Fr(D('0.15')), D('1.2') * 100 == 120, 24 // 4 * 3 == 18,
 # CAT
 4 + D('0.3') + D('0.008') == D('4.308'), sorted([D('12.5'), D('12.05'), D('12.45')]) == [D('12.05'), D('12.45'), D('12.5')],
 max(D('0.' + ''.join(p)) for p in __import__('itertools').permutations('257')) == D('0.752'),
 rnd('47.865', 2) == D('47.87'), (rnd('13.452', 1), rnd('13.452', 2)) == (D('13.5'), D('13.45')),
 rnd('3.75', 1) == D('3.8') and rnd('3.84', 1) == D('3.8') and rnd('3.74', 1) != D('3.8') and rnd('3.85', 1) != D('3.8'),
 20 - (D('12.95') + D('3.60')) == D('3.45'), D('2.4') + D('1.75') + D('0.6') == D('4.75'), 5 - D('1.35') - D('2.2') == D('1.45'),
 D('2.35') / 1000 == D('0.00235'), D('12.50') * 100 == 1250, D(47) / 100 == D('0.47'),
 D('1.95') * 8 == D('15.60'), D('4.5') * D('2.4') == D('10.8'), D('5.9') * D('2.1') == D('12.39'),
 D('15.60') / 4 == D('3.90'), 3 / D('0.25') == 12, D('172.8') / D('9.6') == 18,
 sorted([Fr(D('0.6')), Fr(5, 8), Fr(D('0.58'))]) == [Fr(D('0.58')), Fr(D('0.6')), Fr(5, 8)], Fr(D('0.125')) == Fr(1, 8), D('0.8') - D('0.75') == D('0.05'),
 D('0.85') * 100 == 85 and D('0.85') * 40 == 34, 80 - D('0.15') * 80 == 68, sorted([D('0.4'), D('0.45'), D('0.38')], reverse=True) == [D('0.45'), D('0.4'), D('0.38')],
 D(2) / 5 == D('0.4'), D('8.50') / 5 * 3 == D('5.10'), D(15) / 25 == D('0.6'),
]
assert all(CHECKS), [i for i, c in enumerate(CHECKS) if not c]
assert EXIT.keys() == HINGE.keys() == QUESTIONS.keys()
assert all(len(v) == 3 for v in EXIT.values()) and all(len(v) == 3 for v in QUESTIONS.values())
assert all(sum(ok for _, ok in h[1]) == 1 and len(h[1]) == 4 for h in HINGE.values())
