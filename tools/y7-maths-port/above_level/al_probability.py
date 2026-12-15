"""Booklet questions for the Year 7 Probability above-level decks AL1-AL3 (the decks already exist;
make_al.py adds a Booklet practice slide to each). Curriculum: VC2M8P01-02, VC2M9P01-02."""
from fractions import Fraction as Fr
UNIT = dict(slug='probability', name='Probability')
LESSONS = []
def F(a, b): return r'\(\dfrac{%s}{%s}\)' % (a, b)
def B(x): return '<b>%s</b>.' % x
def P(label, fl, ps, rs): return dict(label=label, fluency=fl, ps=ps, reasoning=rs)

EXTRA_PRACTICE = {
 'AL1': P('complementary events',
  [('Find P(not rolling a 6) on a die.', B(F(5, 6))), ('P(rain) = 0.3. Find P(no rain).', B('0.7')), ('A spinner has P(win) = 35%. Find P(lose).', B('65%')),
   ('A card is drawn from a standard deck. Find P(not a heart).', B(F(3, 4))), ('A letter is chosen from MATHS. Find P(not a vowel).', B(F(4, 5))), ('Two coins are tossed. Find P(at least one head).', B(F(3, 4))),
   ('A spinner has P(red) = ' + F(2, 7) + '. Find P(not red).', B(F(5, 7))), ('P(A) = 0.42. Find P(not A).', B('0.58'))],
  [('Two dice are rolled. Find P(at least one six).', '1 − ' + F(25, 36) + ' = <b>' + F(11, 36) + '</b>.'), ('Three coins are tossed. Find P(at least one head).', '1 − ' + F(1, 8) + ' = <b>' + F(7, 8) + '</b>.'),
   ('A bag holds 20 marbles and P(not blue) = 0.65. How many marbles are blue?', B('7')), ('P(the bus is late) = 0.08 each day. How many on-time days would you expect in 50 days?', B('46'))],
  [('Why do P(A) and P(not A) always add to 1?', 'Every outcome is <b>either</b> in A or not in A, never both.'), ('Why is “at least one” easier with the complement?', 'Its complement, “<b>none</b>”, is a single outcome to count.'),
   ('Can P(A) = 0.6 and P(not A) = 0.5?', '<b>No</b>: they must add to 1.')]),
 'AL2': P('trees, tables & Venn diagrams',
  [('A bag has 3 red and 2 blue balls. Find P(red then red) with replacement.', B(F(9, 25))), ('Find P(red then red) without replacement.', B(F(3, 10))),
   ('Find P(blue then blue) with replacement.', B(F(4, 25))), ('Find P(blue then blue) without replacement.', B(F(1, 10))), ('List the sample space for tossing two coins.', B('HH, HT, TH, TT')),
   ('How many outcomes are there when two dice are rolled?', B('36')), ('Two dice are rolled. Find P(sum of 7).', B(F(1, 6))),
   ('Of 30 students, 12 do Maths club, 10 do Art club and 4 do both. How many do neither?', B('12'))],
  [('From the bag of 3 red and 2 blue, two balls are taken without replacement. Find P(one of each colour).', B(F(3, 5))),
   ('Of 40 students, 25 like soccer, 18 like basketball and 10 like both. Find P(likes neither).', B(F(7, 40))),
   ('A spinner numbered 1–3 is spun and a coin is tossed. Find P(even number and head).', B(F(1, 6))), ('Two dice are rolled. Find P(sum of at least 10).', B(F(1, 6)))],
  [('Why do the probabilities change without replacement?', 'There are <b>fewer items</b> left, and one kind has fewer.'), ('When is a tree diagram better than a table?', 'For <b>three or more steps</b>, or when the probabilities change.'),
   ('Why is the overlap subtracted when counting from a Venn diagram?', 'Those students are <b>counted twice</b> otherwise.')]),
 'AL3': P('compound events',
  [('A coin is tossed and a die rolled. Find P(head and six).', B(F(1, 12))), ('Two coins are tossed. Find P(two heads).', B(F(1, 4))),
   ('Of 30 students, 14 play sport, 11 play music and 5 do both. Find P(sport or music).', B(F(2, 3))), ('Find P(sport or music, but not both).', B(F(1, 2))),
   ('A game is won 46 times in 200 plays. Estimate P(win).', B('0.23')), ('How many wins would you expect in 50 plays?', B('11.5')), ('A die is rolled. Find P(even or greater than 4).', B(F(2, 3))),
   ('A die is rolled. Find P(even and greater than 4).', B(F(1, 6)))],
  [('80 of 250 cars passing a school are red. Estimate P(red), and the number of red cars in 1 000.', '<b>0.32</b>; <b>320</b>.'),
   ('Describe a simulation to estimate P(at least 2 girls) in a family of 3 children.', 'Toss <b>3 coins</b> (head = girl) many times and record the fraction with 2 or more heads.'),
   ('Two dice are rolled. Find P(a double or a sum of 10).', '6 doubles + (4, 6) and (6, 4): <b>' + F(2, 9) + '</b>.'), ('P(A) = 0.5, P(B) = 0.4 and P(A and B) = 0.2. Find P(A or B).', B('0.7'))],
  [('Explain the difference between inclusive and exclusive “or”.', 'Inclusive includes <b>both</b>; exclusive means one or the other <b>only</b>.'), ('Why do more trials give a better estimate?', 'Relative frequencies <b>settle down</b> closer to the true probability.'),
   ('Why do we subtract P(A and B) when adding P(A) + P(B)?', 'The outcomes in both are <b>counted twice</b>.')]),
}

def checks():
    f = Fr
    C = [f(3, 5) ** 2 == f(9, 25), f(3, 5) * f(2, 4) == f(3, 10), f(2, 5) ** 2 == f(4, 25), f(2, 5) * f(1, 4) == f(1, 10), f(6, 36) == f(1, 6), 30 - (12 + 10 - 4) == 12,
         2 * f(3, 5) * f(2, 4) == f(3, 5), f(40 - (25 + 18 - 10), 40) == f(7, 40), f(1, 3) * f(1, 2) == f(1, 6), f(6, 36) == f(1, 6), 1 - f(25, 36) == f(11, 36), 1 - f(1, 8) == f(7, 8),
         20 * (1 - 0.65) == 7 or round(20 * 0.35) == 7, round(50 * 0.92) == 46, f(1, 2) * f(1, 6) == f(1, 12), f(14 + 11 - 5, 30) == f(2, 3), f(14 + 11 - 10, 30) == f(1, 2),
         46 / 200 == 0.23, 0.23 * 50 == 11.5, f(4, 6) == f(2, 3), 80 / 250 == 0.32, f(8, 36) == f(2, 9), round(0.5 + 0.4 - 0.2, 6) == 0.7]
    assert all(C), [i for i, c in enumerate(C) if not c]
checks()
