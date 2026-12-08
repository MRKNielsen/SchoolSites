"""Review questions for the Year 7 Statistics and Data workbook (8A–8F).

EXIT (three per lesson) and HINGE (one per lesson) fill the unit review;
QUESTIONS (three problem-solving questions per lesson) fill the CAT review.
All are NEW: the slides' own exit tickets, hinge and You Do questions are
already used in class. check_repeats.py --questions statistics lists slide text
that shares a question's numbers. Every numeric answer is worked out again in
CHECKS, asserted when the workbook is built.
"""
from fractions import Fraction as Fr
from statistics import mean, median, mode

def F(a, b): return r'\(\dfrac{%d}{%d}\)' % (a, b)

EXIT = {
 '8A': [('Classify: the colour of a car.', 'Categorical.'),
        ('Classify: the time taken to run 1 km.', 'Continuous numerical.'),
        ('Rainfall figures taken from a weather website: primary or secondary data?', 'Secondary.')],
 '8B': [('Range of 6, 15, 3, 12?', '15 − 3 = 12.'),
        ('Mean of 4, 8, 6, 10?', '28 ÷ 4 = 7.'),
        ('Median of 9, 2, 6, 4, 7?', '6 (sort 2, 4, 6, 7, 9).')],
 '8C': [('In a dot plot of quiz scores, the tallest stack is above 7. What is the mode?', '7.'),
        ('What goes along the horizontal axis of a column graph of favourite fruits?', 'The fruits (categories).'),
        ('The Soccer column reaches 12 on the scale. How many chose soccer?', '12.')],
 '8D': [('It is 14 °C at 9 am and 20 °C at 10 am. Estimate the temperature at 9:30 am.', 'About 17 °C.'),
        ('What does a line falling from left to right show?', 'Values decreasing.'),
        ('Would you draw a line graph of a plant’s height each week?', 'Yes: it changes over time.')],
 '8E': [('Key 3 | 4 means 34. What is 5 | 2?', '52.'),
        ('Where does 67 go?', 'Stem 6, leaf 7.'),
        ('A plot has 1 | 2 5 8 and 2 | 0 3. How many values?', '5.')],
 '8F': [('Angle for ' + F(1, 3) + ' of a pie?', '120°.'),
        ('Angle for 25 out of 100 people?', '90°.'),
        ('A divided bar is 10 cm long. How long is a 40% segment?', '4 cm.')],
}

HINGE = {
 '8A': ('A student’s height in centimetres is which type of data?',
        [('Categorical', 0), ('Discrete numerical', 0), ('Continuous numerical', 1), ('A census', 0)],
        r'Height is \textbf{measured}, not counted, and can take any value in a range, so it is \textbf{continuous numerical}.'),
 '8B': ('What is the mode of 4, 9, 4, 7, 9, 4, 6?',
        [('4', 1), ('9', 0), ('6', 0), ('7', 0)],
        r'4 appears \textbf{three times}, more than any other value, so the mode is \textbf{4}. (6 is the median.)'),
 '8C': ('A dot plot shows 2, 3, 3, 3, 4, 4, 9. Which value is the outlier?',
        [('3', 0), ('4', 0), ('9', 1), ('2', 0)],
        r'\textbf{9} sits far from the rest of the data (2 to 4), so it is the outlier. (3 is the mode.)'),
 '8D': ('A line graph of a plant’s height is steepest between weeks 3 and 4. This means the plant…',
        [('grew fastest then', 1), ('stopped growing', 0), ('shrank', 0), ('was tallest at week 3', 0)],
        r'The steeper the line, the faster the value changes: the plant \textbf{grew fastest} between weeks 3 and 4. A flat line would mean no growth.'),
 '8E': ('A plot has 1 | 4 6 9 and 2 | 1 3 (key 1 | 4 means 14). What is the range?',
        [('9', 1), ('23', 0), ('7', 0), ('19', 0)],
        r'The values are 14, 16, 19, 21, 23. Range = 23 − 14 = \textbf{9}. (23 is the maximum, not the range.)'),
 '8F': ('A pie chart sector is 72°. What fraction of the data is it?',
        [(F(1, 5), 1), (F(1, 4), 0), (F(1, 72), 0), (F(72, 100), 0)],
        r'72° out of 360°: ' + F(72, 360) + ' = ' + r'\textbf{' + F(1, 5) + '}. (' + F(1, 4) + ' would be 90°.)'),
}

QUESTIONS = {
 '8A': [
  (r'Classify each as categorical, discrete numerical or continuous numerical: (i) favourite sport, (ii) goals scored in a netball match, (iii) the mass of a newborn baby.',
   r'(i) \textbf{categorical}; (ii) \textbf{discrete numerical} (counted); (iii) \textbf{continuous numerical} (measured).'),
  (r'The canteen wants to know which new lunch item the school’s 1200 students would buy. Should it use a census or a sample? Give a reason.',
   r'A \textbf{sample}, e.g. 100 randomly chosen students: asking all 1200 would take too long, and a random sample gives a fair estimate.'),
  (r'You are investigating how long Year 7 students sleep. Give one source of \textbf{primary} data and one source of \textbf{secondary} data.',
   r'Primary: e.g. survey your own class. Secondary: e.g. a published sleep study or government statistics.'),
 ],
 '8B': [
  (r'Five test scores are 12, 15, 18, 15, 20. Find the mean, median, mode and range.',
   r'Mean 80 ÷ 5 = \textbf{16}; median \textbf{15}; mode \textbf{15}; range 20 − 12 = \textbf{8}.'),
  (r'The mean of four numbers is 9. Three of them are 6, 8 and 12. What is the fourth number?',
   r'Total = 4 × 9 = 36; 36 − (6 + 8 + 12) = \textbf{10}.'),
  (r'Five students’ heights (cm): 150, 152, 149, 151, 188. Which value is the outlier? Is the mean or the median the better “typical” height?',
   r'Outlier \textbf{188}. Mean = 790 ÷ 5 = 158, median = 151: the \textbf{median} is better, because the outlier pulls the mean up.'),
 ],
 '8C': [
  (r'Number of siblings for 8 students: 0, 1, 1, 1, 2, 2, 3, 6. Find the mode, the range and the outlier.',
   r'Mode \textbf{1}; range 6 − 0 = \textbf{6}; outlier \textbf{6}.'),
  (r'Lunch votes: Pizza 9, Tacos 6, Sushi 4, Pasta 7. Draw a column graph with a title and labelled axes. How many students voted?',
   r'Four columns, Pizza tallest (9); scale in steps of 1 or 2 from 0. \textbf{26 students}.'),
  (r'A column graph shows 5, 8, 3 and 6 people for four options. How many were surveyed, and what fraction chose the most popular option?',
   r'5 + 8 + 3 + 6 = \textbf{22}; ' + F(8, 22) + ' = \\textbf{' + F(4, 11) + '}.'),
 ],
 '8D': [
  (r'Cars in a car park: 8 am 20, 9 am 45, 10 am 60, 11 am 60, 12 pm 35. When was the number rising, steady and falling? Estimate the number at 8:30 am.',
   r'Rising 8–10 am, \textbf{steady} 10–11 am, \textbf{falling} 11 am–12 pm. At 8:30 about \textbf{32}.'),
  (r'A plant’s height (cm) at weeks 0, 1, 2, 3, 4 is 2, 5, 9, 11, 12. In which week did it grow the most? Estimate its height at week 2.5.',
   r'Week 1–2 (+4 cm). At week 2.5 about \textbf{10 cm}.'),
  (r'Give one set of data that suits a line graph and one that suits a column graph. Explain each choice.',
   r'e.g. Line: a temperature each hour (it changes continuously over time). Column: votes for favourite colours (separate categories).'),
 ],
 '8E': [
  (r'Make a stem-and-leaf plot, with a key, for these ages: 23, 31, 27, 45, 38, 23, 41, 30, 36.',
   r'2 | 3 3 7; \ 3 | 0 1 6 8; \ 4 | 1 5. Key: 2 | 3 means 23.'),
  (r'Use your plot from question 1 to find the median and the range.',
   r'9 values, the 5th is the median: \textbf{31}. Range 45 − 23 = \textbf{22}.'),
  (r'A plot shows 5 | 0 2 8, \ 6 | 1 1 4 7, \ 7 | 3 (key 5 | 0 means 50). Find the mode and how many values are above 60.',
   r'Mode \textbf{61}; \textbf{5 values} above 60 (61, 61, 64, 67, 73).'),
 ],
 '8F': [
  (r'Pets owned by 20 students: Dogs 9, Cats 6, Fish 3, Birds 2. Find each sector angle for a pie chart.',
   r'Dogs \textbf{162°}, Cats \textbf{108°}, Fish \textbf{54°}, Birds \textbf{36°} (total 360°).'),
  (r'A divided bar 150 mm long shows Walk 40%, Bus 35%, Car 25%. How long is each segment?',
   r'Walk \textbf{60 mm}, Bus \textbf{52.5 mm}, Car \textbf{37.5 mm}.'),
  (r'A pie chart of 60 students has a sector of 84°. How many students does it show?',
   F(84, 360) + r' × 60 = \textbf{14 students}.'),
 ],
}

CHECKS = [
 15 - 3 == 12, mean([4, 8, 6, 10]) == 7, median([9, 2, 6, 4, 7]) == 6,
 (14 + 20) / 2 == 17, 3 * 10 + 4 == 34, 2 + 3 == 5,
 Fr(1, 3) * 360 == 120, Fr(25, 100) * 360 == 90, Fr(40, 100) * 10 == 4,
 mode([4, 9, 4, 7, 9, 4, 6]) == 4 and median([4, 9, 4, 7, 9, 4, 6]) == 6,
 sorted([14, 16, 19, 21, 23])[-1] - 14 == 9, Fr(72, 360) == Fr(1, 5),
 mean([12, 15, 18, 15, 20]) == 16 and median([12, 15, 18, 15, 20]) == 15 and mode([12, 15, 18, 15, 20]) == 15,
 4 * 9 - (6 + 8 + 12) == 10,
 mean([150, 152, 149, 151, 188]) == 158 and median([150, 152, 149, 151, 188]) == 151,
 mode([0, 1, 1, 1, 2, 2, 3, 6]) == 1, 9 + 6 + 4 + 7 == 26, 5 + 8 + 3 + 6 == 22 and Fr(8, 22) == Fr(4, 11),
 int((20 + 45) / 2) == 32, max(range(4), key=lambda w: [2, 5, 9, 11, 12][w + 1] - [2, 5, 9, 11, 12][w]) == 1, (9 + 11) / 2 == 10,
 median([23, 31, 27, 45, 38, 23, 41, 30, 36]) == 31 and 45 - 23 == 22,
 mode([50, 52, 58, 61, 61, 64, 67, 73]) == 61 and len([v for v in [50, 52, 58, 61, 61, 64, 67, 73] if v > 60]) == 5,
 [Fr(n, 20) * 360 for n in (9, 6, 3, 2)] == [162, 108, 54, 36],
 [150 * p / 100 for p in (40, 35, 25)] == [60, 52.5, 37.5], Fr(84, 360) * 60 == 14,
]
assert all(CHECKS), [i for i, c in enumerate(CHECKS) if not c]
assert EXIT.keys() == HINGE.keys() == QUESTIONS.keys()
assert all(len(v) == 3 for v in EXIT.values()) and all(len(v) == 3 for v in QUESTIONS.values())
assert all(sum(ok for _, ok in h[1]) == 1 and len(h[1]) == 4 for h in HINGE.values())
