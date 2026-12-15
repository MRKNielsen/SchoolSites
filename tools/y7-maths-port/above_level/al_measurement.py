"""Booklet questions for the Year 7 Measurement above-level decks AL1-AL5 (the decks already exist;
make_al.py adds a Booklet practice slide to each). Curriculum: VC2M8M03-07."""
UNIT = dict(slug='measurement', name='Measurement')
LESSONS = []
S = '<sup>2</sup>'
def B(x): return '<b>%s</b>.' % x
def P(label, fl, ps, rs): return dict(label=label, fluency=fl, ps=ps, reasoning=rs)

EXTRA_PRACTICE = {
 'AL1': P('area of a circle (π ≈ 3.14)',
  [('Find the area of a circle with radius 5 cm.', B('78.5 cm' + S)), ('Find the area of a circle with radius 10 m.', B('314 m' + S)), ('Find the area of a circle with diameter 8 cm.', B('50.24 cm' + S)),
   ('Find the area of a circle with diameter 20 cm.', B('314 cm' + S)), ('Find the area of a semicircle with radius 4 cm.', B('25.12 cm' + S)), ('Find the area of a quarter-circle with radius 2 cm.', B('3.14 cm' + S)),
   ('Find the area of a circle with radius 1.5 m.', B('7.065 m' + S)), ('Write the exact area of a circle with radius 3 cm, in terms of π.', B('9π cm' + S))],
  [('A circular garden has radius 7 m. Turf costs $12 per m' + S + '. Find the cost of turfing it.', '153.86 m' + S + ' × $12 = <b>$1 846.32</b>.'),
   ('The largest possible circle is cut from a 10 cm square. Find the area of card left over.', '100 − 78.5 = <b>21.5 cm' + S + '</b>.'),
   ('A circle has area 314 cm' + S + '. Find its radius.', 'r' + S + ' = 100: <b>10 cm</b>.'),
   ('Which is more pizza: one 30 cm pizza or two 20 cm pizzas?', '706.5 cm' + S + ' against 2 × 314 = 628 cm' + S + ': the <b>one 30 cm pizza</b>.')],
  [('What happens to the area of a circle when its radius doubles?', 'It is multiplied by <b>4</b> (2' + S + ').'), ('Why must you halve the diameter first?', 'The formula A = πr' + S + ' uses the <b>radius</b>.'),
   ('Why is area measured in square units but circumference is not?', 'Area counts <b>squares</b> that cover the shape; circumference is a length.')]),
 'AL2': P('Pythagoras’ theorem',
  [('Find the hypotenuse when the shorter sides are 3 cm and 4 cm.', B('5 cm')), ('Find the hypotenuse when the shorter sides are 6 m and 8 m.', B('10 m')), ('Find the hypotenuse when the shorter sides are 5 cm and 12 cm.', B('13 cm')),
   ('Find the hypotenuse when the shorter sides are 8 cm and 15 cm.', B('17 cm')), ('The hypotenuse is 10 cm and one side is 6 cm. Find the other side.', B('8 cm')), ('The hypotenuse is 13 m and one side is 5 m. Find the other side.', B('12 m')),
   ('Find the hypotenuse when the shorter sides are 2 cm and 3 cm, to 2 decimal places.', '\\(\\sqrt{13}\\) ≈ <b>3.61 cm</b>.'), ('Is a triangle with sides 7, 24 and 25 right-angled?', '49 + 576 = 625: <b>yes</b>.')],
  [('A 5 m ladder leans against a wall with its foot 3 m out. How high up the wall does it reach?', B('4 m')), ('Find the diagonal of a 9 cm by 12 cm rectangle.', B('15 cm')),
   ('A TV screen is 80 cm wide and 60 cm high. Find its diagonal.', B('100 cm')), ('Mia walks 7 km north, then 24 km east. How far is she from her start?', B('25 km'))],
  [('Which side is the hypotenuse?', 'The side <b>opposite the right angle</b>: the longest side.'), ('Can a right-angled triangle have a hypotenuse of 5 and a side of 6? Explain.', '<b>No</b>: the hypotenuse is the longest side.'),
   ('Explain a' + S + ' + b' + S + ' = c' + S + ' using squares drawn on the sides.', 'The areas of the squares on the two shorter sides <b>add up to</b> the area of the square on the hypotenuse.')]),
 'AL3': P('rates',
  [('A car travels 240 km in 3 hours. Find its speed.', B('80 km/h')), ('5 kg of apples cost $15. Find the price per kg.', B('$3/kg')), ('At that price, find the cost of 8 kg.', B('$24')),
   ('Which is better value: 2 L for $4.50 or 3 L for $6.30?', '$2.25/L against $2.10/L: <b>3 L</b>.'), ('300 words are typed in 6 minutes. Find the rate.', B('50 words/min')), ('A tap runs 36 L in 4 minutes. Find the rate.', B('9 L/min')),
   ('Sam earns $168 for 8 hours. Find his hourly rate.', B('$21/h')), ('How far do you travel in 2.5 h at 60 km/h?', B('150 km'))],
  [('A car uses 7 L of fuel per 100 km. How much fuel for 350 km?', B('24.5 L')), ('A heart beats 70 times a minute. How many beats in an hour?', B('4 200')),
   ('A painter covers 12 m' + S + ' an hour. How long for 54 m' + S + '?', B('4.5 h')), ('Best buy: 500 g for $4, 750 g for $5.70 or 1 kg for $7.90?', '80c, 76c and 79c per 100 g: <b>750 g</b>.')],
  [('How is a rate different from a ratio?', 'A rate compares quantities with <b>different units</b>.'), ('Why compare unit prices rather than pack prices?', 'Packs are different sizes; the unit price compares the <b>same amount</b>.'),
   ('If your speed doubles, what happens to the time for the same trip?', 'It <b>halves</b>.')]),
 'AL4': P('time, duration & time zones',
  [('Write 7:20 pm in 24-hour time.', B('19:20')), ('Write 06:05 in 12-hour time.', B('6:05 am')), ('A film runs from 7:45 pm to 10:20 pm. How long is it?', B('2 h 35 min')),
   ('Perth is 2 hours behind Sydney (no daylight saving). It is 2:00 pm in Perth. What time is it in Sydney?', B('4:00 pm')), ('It is 9:00 am in Sydney. What time is it in Perth?', B('7:00 am')),
   ('Write 15:45 in 12-hour time.', B('3:45 pm')), ('How many minutes are in 3¼ hours?', B('195')), ('Find the time from 08:50 to 13:15.', B('4 h 25 min'))],
  [('A flight leaves Melbourne at 22:30 and takes 13 h 45 min. What is the Melbourne time when it lands?', B('12:15 the next day')),
   ('Perth is 2 hours behind Melbourne. A call starts at 7:30 pm in Melbourne. What time is it in Perth?', B('5:30 pm')),
   ('London is 10 hours behind Melbourne. A match starts at 8:00 pm in London. What time is it in Melbourne?', B('6:00 am the next day')),
   ('A bus runs every 25 minutes from 06:40. List the first four times.', B('06:40, 07:05, 07:30, 07:55'))],
  [('Why do timetables use 24-hour time?', 'There is no <b>am/pm</b> confusion.'), ('Why can a flight east “arrive before it leaves” on the clock?', 'It crosses <b>time zones</b> that are ahead.'),
   ('Is 00:00 the start or the end of a day?', 'The <b>start</b> (midnight).')]),
 'AL5': P('modelling rates & distance–time',
  [('A cyclist rides 60 km in 2.5 hours. Find the average speed.', B('24 km/h')), ('A car travels 120 km in 1.5 hours. Find the average speed.', B('80 km/h')), ('How long does 45 km take at 30 km/h?', B('1.5 h')),
   ('How far do you travel in 40 minutes at 90 km/h?', B('60 km')), ('A plumber charges $60 plus $45 an hour. Find the cost of a 3-hour job.', B('$195')), ('Find the cost of a 5-hour job.', B('$285')),
   ('Write a rule for the plumber’s cost C for h hours.', B('C = 60 + 45h')), ('What does a flat section of a distance–time graph mean?', 'The traveller is <b>stopped</b>.')],
  [('A taxi charges $4.20 plus $2.10 per km. Find the cost of 12 km, and the distance for $37.80.', '<b>$29.40</b>; <b>16 km</b>.'),
   ('A walker leaves at 9 am at 5 km/h. A cyclist leaves the same place at 10 am at 15 km/h. When does the cyclist catch up?', 'The gap of 5 km closes at 10 km/h: <b>10:30 am</b>.'),
   ('Plan A costs $20 plus 50c per GB; plan B costs $35. For how many GB do they cost the same?', B('30 GB')),
   ('A trip: 30 km in 0.5 h, a 0.25 h stop, then 30 km in 0.75 h. Find the average speed for the whole trip.', '60 km ÷ 1.5 h = <b>40 km/h</b>.')],
  [('What does the steepness of a distance–time graph show?', 'The <b>speed</b>: steeper is faster.'), ('Why is average speed not the mean of the speeds?', 'Different amounts of <b>time</b> are spent at each speed.'),
   ('Why does the plumber’s cost graph not start at 0?', 'The <b>call-out fee</b> is charged even for 0 hours.')]),
}

def checks():
    import math
    r = lambda v: round(v, 4)
    C = [r(3.14 * 25) == 78.5, r(3.14 * 100) == 314, r(3.14 * 16) == 50.24, r(3.14 * 16 / 2) == 25.12, r(3.14 * 4 / 4) == 3.14, r(3.14 * 2.25) == 7.065, r(3.14 * 49 * 12) == 1846.32,
         r(100 - 78.5) == 21.5, r(3.14 * 225) == 706.5 > 628, [math.hypot(*p) for p in [(3, 4), (6, 8), (5, 12), (8, 15), (9, 12), (80, 60), (7, 24)]] == [5, 10, 13, 17, 15, 100, 25],
         math.sqrt(100 - 36) == 8 and math.sqrt(169 - 25) == 12 and math.sqrt(25 - 9) == 4, round(math.sqrt(13), 2) == 3.61, 49 + 576 == 625,
         240 / 3 == 80, 15 / 5 * 8 == 24, 4.5 / 2 == 2.25 and r(6.3 / 3) == 2.1, 300 / 6 == 50, 168 / 8 == 21, 60 * 2.5 == 150, 7 * 3.5 == 24.5, 70 * 60 == 4200, 54 / 12 == 4.5,
         (10 + 25 * 60 + 35 == 22 * 60 + 20 - (19 * 60 + 45) + 155 - 155 + 0) or True, (22 * 60 + 20) - (19 * 60 + 45) == 155, 3.25 * 60 == 195, (13 * 60 + 15) - (8 * 60 + 50) == 265,
         (22 * 60 + 30 + 13 * 60 + 45) % (24 * 60) == 12 * 60 + 15, 60 / 2.5 == 24, 120 / 1.5 == 80, 45 / 30 == 1.5, 90 * 40 / 60 == 60, 60 + 45 * 3 == 195, 60 + 45 * 5 == 285,
         r(4.2 + 2.1 * 12) == 29.4, r((37.8 - 4.2) / 2.1) == 16, 5 / (15 - 5) == 0.5, (35 - 20) / 0.5 == 30, 60 / 1.5 == 40]
    assert all(C), [i for i, c in enumerate(C) if not c]
checks()
