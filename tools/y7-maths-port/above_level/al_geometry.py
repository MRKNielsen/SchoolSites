"""Above-level lessons for Year 7 Geometry (AL1-AL4). Format: see al_whole_numbers.py.
Curriculum: VC2M8SP01, VC2M8SP02 (Level 8; the faculty Geometry planner's above-level codes) and
VC2M9SP02 (Level 9). Figures are SVG with site classes only."""
import math

def B(x): return '<b>%s</b>.' % x

def svg(w, h, body, label):
    return '<svg class="svgc" viewBox="0 0 %d %d" width="%d" role="img" aria-label="%s">%s</svg>' % (w, h, w, label, ''.join(body))
def poly(pts, cls='f-tint2 s-accent'):
    return '<polygon class="%s" stroke-width="2" points="%s"/>' % (cls, ' '.join('%.1f,%.1f' % p for p in pts))
def line(a, b, cls='s-ink', dash=False):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"%s/>' % (cls, a[0], a[1], b[0], b[1], ' stroke-dasharray="5 4"' if dash else '')
def text(p, s, size=14, cls='f-ink', anchor='middle'):
    return '<text class="%s" x="%.1f" y="%.1f" font-size="%d" text-anchor="%s">%s</text>' % (cls, p[0], p[1], size, anchor, s)

def fig_hexagon():
    c, r = (180, 105), 85
    P = [(c[0] + r * math.cos(math.radians(90 + 60 * k)), c[1] - r * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    body = [poly(P)] + [line(P[0], P[k], 's-accent', True) for k in (2, 3, 4)]
    cent = [((P[0][0] + P[k][0] + P[k + 1][0]) / 3, (P[0][1] + P[k][1] + P[k + 1][1]) / 3 + 5) for k in range(1, 5)]
    body += [text(q, str(i + 1), 15, 'f-accent') for i, q in enumerate(cent)]
    return svg(360, 210, body, 'Hexagon split into 4 triangles from one vertex')

def fig_triangles():
    A, Bp, Cp = (40, 160), (150, 160), (70, 60)
    D, E, F = (320, 160), (210, 160), (290, 60)
    body = [poly([A, Bp, Cp]), poly([D, E, F])]
    for p, s, dx, dy in [(A, 'A', -12, 6), (Bp, 'B', 12, 6), (Cp, 'C', -4, -8), (D, 'D', 12, 6), (E, 'E', -12, 6), (F, 'F', 4, -8)]:
        body.append(text((p[0] + dx, p[1] + dy), s, 15))
    for tri, sides in (((A, Bp, Cp), [((A, Bp), '5 cm'), ((Bp, Cp), '7 cm'), ((A, Cp), '6 cm')]),
                       ((D, E, F), [((D, E), '5 cm'), ((E, F), '7 cm'), ((D, F), '6 cm')])):
        g = (sum(v[0] for v in tri) / 3, sum(v[1] for v in tri) / 3)
        for (p, q), s in sides:
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            vx, vy = mx - g[0], my - g[1]
            d = math.hypot(vx, vy)
            body.append(text((mx + 22 * vx / d, my + 22 * vy / d + 4), s, 12, 'f-muted'))
    return svg(360, 190, body, 'Two triangles with matching sides 5, 7 and 6 cm')

def fig_parallelogram():
    A, Bp, Cp, D = (40, 150), (250, 150), (320, 50), (110, 50)
    body = [poly([A, Bp, Cp, D])]
    for p, s, dx, dy in [(A, 'A', -12, 8), (Bp, 'B', 10, 10), (Cp, 'C', 12, -4), (D, 'D', -10, -6)]:
        body.append(text((p[0] + dx, p[1] + dy), s, 15))
    body.append(text((A[0] + 38, A[1] - 10), '65°', 14, 'f-accent'))
    body += ['<path class="s-accent" fill="none" stroke-width="2" d="M %.1f %.1f A 26 26 0 0 0 %.1f %.1f"/>' % (A[0] + 26, A[1], A[0] + 26 * math.cos(math.radians(55)), A[1] - 26 * math.sin(math.radians(55)))]
    return svg(360, 180, body, 'Parallelogram ABCD with angle A of 65 degrees')

def fig_enlarge():
    s, o, n = 30, (30, 210), 10
    G = lambda x, y: (o[0] + s * x, o[1] - s * y)
    body = [line(G(i, 0), G(i, 6.5), 's-rule') for i in range(n + 1)] + [line(G(0, j), G(n, j), 's-rule') for j in range(7)]
    body += [line(G(0, 0), G(n, 0)), line(G(0, 0), G(0, 6.5))]
    body += [poly([G(3, 3), G(9, 3), G(3, 6)], 'f-tint s-accent'), poly([G(1, 1), G(3, 1), G(1, 2)], 'f-tint2 s-accent')]
    body += [line(G(0, 0), G(9, 3), 's-muted', True), line(G(0, 0), G(3, 6), 's-muted', True)]
    body += [text((G(0, 0)[0] - 10, G(0, 0)[1] + 14), 'O', 13), text(G(1.6, 1.2), 'P', 13), text(G(4.6, 3.9), 'image', 13)]
    return svg(360, 230, body, 'Triangle P enlarged by scale factor 3 from the origin')

UNIT = dict(slug='geometry', name='Geometry')

LESSONS = [
# ------------------------------------------------------------------ AL1
dict(code='AL1', title='Angle Sums of Polygons',
 sub='Find the <b>interior angle sum</b> of any polygon by splitting it into triangles, each angle of a <b>regular</b> polygon, and use the fact that <b>exterior angles add to 360°</b>.',
 key='Angle sum = (n − 2) × 180° &nbsp;·&nbsp; hexagon: 4 × 180° = 720°',
 focus='Polygons', codes=['VC2M8SP02'],
 li=['Find the interior angle sum of a polygon: <b>(n − 2) × 180°</b>.', 'Find each interior angle of a <b>regular</b> polygon.', 'Use the <b>exterior angle sum</b> of 360°.'],
 sc=['I can show the angles of a hexagon add to 720°.', 'I can find each angle of a regular octagon (135°).', 'I can find the number of sides of a regular polygon with exterior angle 30° (12).'],
 notes=['Level 8: VC2M8SP02 (angle properties to solve problems, explaining reasoning). Extends 7G, which splits polygons into triangles.',
        'Tiling activity: which regular polygons fit together around a point? (triangles, squares, hexagons).', '#1 error: using n × 180° instead of (n − 2) × 180°.'],
 warm_title='angle facts recall',
 warm=[('What do the angles of a triangle add to?', B('180°')), ('What do the angles of a quadrilateral add to?', B('360°')), ('What do angles on a straight line add to?', B('180°')),
       ('Work out 180 − 135.', B('45')), ('Work out 360 ÷ 8.', B('45'))],
 ex=[dict(eb='01 · Split into triangles', h='The interior angle sum',
          key=('(n − 2) × 180°', 'From one vertex, draw every diagonal: a polygon with n sides splits into <b>n − 2 triangles</b>, so its interior angles add to (n − 2) × 180°.'),
          q='Find the angle sum of a hexagon.',
          fig=fig_hexagon(),
          steps=['From one vertex the hexagon splits into 4 triangles.', '4 × 180°.'],
          ans='<b>720°</b>.',
          wedo=[('Find the angle sum of a pentagon.', B('540°')), ('Find the angle sum of a decagon (10 sides).', B('1 440°')),
                ('A pentagon has angles 100°, 110°, 120°, 95° and x°. Find x.', '540 − 425 = <b>115</b>.')]),
     dict(eb='02 · Regular polygons', h='All angles equal',
          key=('Regular polygon', 'All sides and all angles are equal, so each interior angle = angle sum ÷ n.'),
          q='Find each interior angle of a regular octagon.',
          steps=['Angle sum = 6 × 180° = 1 080°.', 'There are 8 equal angles: 1 080 ÷ 8.'],
          ans='<b>135°</b>.',
          wedo=[('Each angle of a regular hexagon?', B('120°')), ('Each angle of a regular pentagon?', B('108°')), ('Each angle of a regular decagon?', B('144°'))]),
     dict(eb='03 · Exterior angles', h='One full turn',
          key=('Exterior angles add to 360°', 'Walk around a convex polygon and you turn through one full turn: the exterior angles add to <b>360°</b>. At each vertex, interior + exterior = 180°.'),
          q='A regular polygon has exterior angles of 30°. How many sides does it have, and what is each interior angle?',
          steps=['360 ÷ 30 = 12 sides.', 'Interior = 180° − 30°.'],
          ans='<b>12 sides</b>; <b>150°</b>.',
          wedo=[('Each exterior angle of a regular pentagon?', B('72°')), ('A regular polygon has exterior angle 40°. How many sides?', B('9')),
                ('Can a regular polygon have interior angles of 130°?', 'Exterior 50°, 360 ÷ 50 = 7.2: <b>no</b>.')],
          flag=('Check', 'Interior + exterior = 180° at every vertex.'))],
 hinge=dict(q='What is the angle sum of a heptagon (7 sides)?', opts=['900°', '1 260°', '720°', '1 080°'], ok=0,
            a='(7 − 2) × 180° = <b>900°</b>. 1 260° uses 7 × 180°; 720° is a hexagon; 1 080° an octagon.'),
 ps=[('Explain why regular hexagons tile a floor but regular pentagons do not.', '3 × 120° = 360° fits around a point; 360 ÷ 108 is <b>not a whole number</b>.'),
     ('A polygon has angle sum 1 800°. How many sides does it have?', '1 800 ÷ 180 + 2 = <b>12</b>.'),
     ('Show that two regular octagons and a square fit together around a point.', '135° + 135° + 90° = <b>360°</b>.')],
 practice_label='angle sums of polygons',
 summary=[('Interior angles', ['Sum = (n − 2) × 180°.', 'Regular: each = sum ÷ n.', 'Split into triangles from one vertex.']),
          ('Exterior angles', ['Always add to 360°.', 'Regular: each = 360° ÷ n.', 'Interior + exterior = 180°.'])],
 trap='Using n × 180° instead of (n − 2) × 180°.',
 exit=[('Angle sum of an octagon?', '1 080°'), ('Each angle of a regular hexagon?', '120°'), ('Regular polygon with exterior angle 45°: sides?', '8')],
 next='AL2 — congruent triangles',
 practice=dict(
  fluency=[('Find the angle sum of a quadrilateral.', B('360°')), ('Find the angle sum of an octagon.', B('1 080°')), ('Find the angle sum of a 12-sided polygon.', B('1 800°')),
           ('Find each angle of a regular hexagon.', B('120°')), ('Find each angle of a regular 12-sided polygon.', B('150°')), ('Find each exterior angle of a regular octagon.', B('45°')),
           ('A quadrilateral has angles 85°, 95° and 110°. Find the fourth.', B('70°')), ('A regular polygon has exterior angles of 20°. How many sides?', B('18'))],
  ps=[('A polygon has angle sum 2 340°. How many sides?', B('15')), ('A hexagon has five angles of 115°. Find the sixth.', '720 − 575 = <b>145°</b>.'),
      ('A regular polygon has interior angles of 160°. How many sides?', 'Exterior 20°: <b>18</b>.'),
      ('A pentagon has angles x°, (x + 10)°, (x + 20)°, (x + 30)° and (x + 40)°. Find the angles.', '5x + 100 = 540, x = 88: <b>88°, 98°, 108°, 118°, 128°</b>.')],
  reasoning=[('Why does the formula use n − 2?', 'Diagonals from one vertex make <b>n − 2 triangles</b> (the two neighbouring sides do not make new triangles).'),
             ('Why do the exterior angles of a convex polygon add to 360°?', 'Walking around it you turn through exactly <b>one full turn</b>.'),
             ('Can a regular polygon have interior angles of 100°?', 'Exterior 80°, 360 ÷ 80 = 4.5: <b>no</b>.')]),
),
# ------------------------------------------------------------------ AL2
dict(code='AL2', title='Congruent Triangles',
 sub='Decide whether two triangles are <b>congruent</b> with the tests SSS, SAS, AAS and RHS, and use congruence to find unknown sides and angles.',
 key='Two sides and the angle between them equal (SAS) → the triangles are congruent',
 focus='Congruence', codes=['VC2M8SP01'],
 li=['Explain what <b>congruent</b> means and match corresponding sides and angles.', 'Use the tests <b>SSS, SAS, AAS and RHS</b>.', 'Use congruence to find unknown sides and angles.'],
 sc=['I can write ΔABC ≡ ΔDEF and match A with D.', 'I can choose the correct congruence test.', 'I can find a missing angle in a kite using congruent triangles.'],
 notes=['Level 8: VC2M8SP01 (conditions for congruence of triangles).', 'Builds on 7E (triangles) and 7I–7J (transformations keep size and shape).',
        '#1 error: treating AAA or SSA as tests. AAA gives the same shape but maybe a different size.'],
 warm_title='triangles recall',
 warm=[('What do the angles of a triangle add to?', B('180°')), ('Which side of a right-angled triangle is the hypotenuse?', 'The side <b>opposite the right angle</b>.'),
       ('Does a reflection change a shape’s size?', B('No')), ('A triangle has angles 50° and 60°. Find the third.', B('70°')),
       ('Two triangles have the same three angles. Must they be the same size?', B('No'))],
 ex=[dict(eb='01 · Congruent', h='Same shape, same size',
          key=('Congruent figures', 'Congruent figures fit exactly on top of each other. Write corresponding vertices <b>in the same order</b>: ΔABC ≡ ΔDEF means A \\(\\leftrightarrow\\) D, B \\(\\leftrightarrow\\) E, C \\(\\leftrightarrow\\) F.'),
          q='ΔABC and ΔDEF have AB = DE = 5 cm, BC = EF = 7 cm and AC = DF = 6 cm. Are they congruent? Which angles match?',
          fig=fig_triangles(),
          steps=['All three pairs of sides are equal: SSS.', 'Match vertices in order: A \\(\\leftrightarrow\\) D, B \\(\\leftrightarrow\\) E, C \\(\\leftrightarrow\\) F.'],
          ans='<b>Yes: ΔABC ≡ ΔDEF (SSS)</b>; \\(\\angle\\)A = \\(\\angle\\)D, \\(\\angle\\)B = \\(\\angle\\)E, \\(\\angle\\)C = \\(\\angle\\)F.',
          wedo=[('If ΔPQR ≡ ΔXYZ, which side matches QR?', B('YZ')), ('Which angle matches \\(\\angle\\)R?', B('\\(\\angle\\)Z')), ('Are two equilateral triangles with 4 cm sides congruent?', '<b>Yes</b> (SSS).')]),
     dict(eb='02 · The four tests', h='SSS, SAS, AAS, RHS',
          key=('Congruence tests', '<b>SSS</b>: three sides. <b>SAS</b>: two sides and the angle <b>between</b> them. <b>AAS</b>: two angles and a matching side. <b>RHS</b>: right angle, hypotenuse and one side.'),
          q='Name the test: (a) sides 6 cm and 8 cm with a 40° angle between them; (b) angles 50° and 70° and the side opposite the 50°; (c) a right angle, hypotenuse 10 cm and one side 6 cm.',
          steps=['(a) The angle is between the two sides: SAS.', '(b) Two angles and a side: AAS. (c) Right angle, hypotenuse, side: RHS.'],
          ans='<b>SAS</b>, <b>AAS</b>, <b>RHS</b>.',
          wedo=[('Sides 3, 4, 5 and 3, 4, 5?', B('SSS')), ('Angles 40°, 60°, 80° in both?', '<b>Not enough</b>: same shape, size unknown.'),
                ('Sides 5 and 7 and a 30° angle that is not between them?', '<b>Not a test</b>: two different triangles are possible.')]),
     dict(eb='03 · Using congruence', h='Read off equal parts',
          key=('Prove, then use', 'Show two triangles are congruent, then their <b>corresponding</b> sides and angles are equal.'),
          q='In kite ABCD, AB = AD and CB = CD. Explain why ΔABC ≡ ΔADC, and find \\(\\angle\\)ADC if \\(\\angle\\)ABC = 110°.',
          steps=['AB = AD, CB = CD and AC is shared: SSS.', '\\(\\angle\\)ADC corresponds to \\(\\angle\\)ABC.'],
          ans='<b>ΔABC ≡ ΔADC (SSS)</b>, so <b>\\(\\angle\\)ADC = 110°</b>.',
          wedo=[('ΔLMN ≡ ΔRST and LM = 9 cm. Find RS.', B('9 cm')), ('In isosceles ΔABC with AB = AC, M is the midpoint of BC. Which test shows ΔABM ≡ ΔACM?', '<b>SSS</b> (AM is shared).'),
                ('What does that tell you about \\(\\angle\\)B and \\(\\angle\\)C?', 'They are <b>equal</b>.')],
          flag=('Not AAA or SSA', 'Equal angles alone give the same <b>shape</b>, not the same size. Two sides and a non-included angle can make two different triangles.'))],
 hinge=dict(q='Which of these is <b>not</b> a congruence test?', opts=['AAA', 'SSS', 'SAS', 'RHS'], ok=0,
            a='<b>AAA</b> fixes the shape but not the size: a small and a large equilateral triangle have the same angles.'),
 ps=[('ABCD is a parallelogram. Explain why diagonal AC makes two congruent triangles.', 'Alternate angles are equal (two pairs, parallel sides) and AC is shared: <b>AAS</b>.'),
     ('Two triangles have sides 6, 8, 10 and 10, 6, 8. Are they congruent?', '<b>Yes</b> (SSS): the same three lengths, matched in the right order.'),
     ('Explain why every right-angled triangle with shorter sides 5 cm and 12 cm is congruent to every other one.', 'Two sides with the <b>right angle between them</b>: SAS.')],
 practice_label='congruent triangles',
 summary=[('Congruent', ['Same shape and same size.', 'Write matching vertices in order.', 'Corresponding parts are equal.']),
          ('Tests', ['SSS, SAS (included angle).', 'AAS, RHS.', 'Not AAA, not SSA.'])],
 trap='Using AAA or SSA as a congruence test.',
 exit=[('ΔABC ≡ ΔPQR: which side matches AC?', 'PR'), ('Right angle, hypotenuse and a side: which test?', 'RHS'), ('Is AAA a congruence test?', 'No')],
 next='AL3 — properties of quadrilaterals',
 practice=dict(
  fluency=[('What does congruent mean?', 'The <b>same shape and size</b>.'), ('ΔABC ≡ ΔPQR. Which side matches AC?', B('PR')), ('Which angle matches \\(\\angle\\)B?', B('\\(\\angle\\)Q')),
           ('Which test uses three pairs of equal sides?', B('SSS')), ('Which test uses two sides and the angle between them?', B('SAS')), ('Which test uses a right angle, the hypotenuse and a side?', B('RHS')),
           ('Which test uses two angles and a matching side?', B('AAS')), ('Is AAA a congruence test?', B('No'))],
  ps=[('ΔDEF ≡ ΔKLM, with DE = 4 cm, EF = 6 cm and \\(\\angle\\)E = 50°. Find KL, LM and \\(\\angle\\)L.', B('4 cm, 6 cm and 50°')), ('A diagonal splits a square into two triangles. Which test shows they are congruent?', '<b>SSS</b> (or SAS).'),
      ('Are triangles with sides 7, 9, 11 and 11, 7, 9 congruent?', '<b>Yes</b> (SSS).'),
      ('In ΔABC, AB = AC, and AD bisects \\(\\angle\\)A, meeting BC at D. Show that ΔABD ≡ ΔACD.', 'AB = AC, \\(\\angle\\)BAD = \\(\\angle\\)CAD and AD is shared: <b>SAS</b>.')],
  reasoning=[('Why is SSA not a congruence test?', 'The third side can swing to <b>two</b> positions, giving two different triangles.'),
             ('Why must the angle be between the sides in SAS?', 'Only the <b>included</b> angle fixes the third side.'), ('Are two circles with the same radius congruent?', '<b>Yes</b>: one fits exactly on the other.')]),
),
# ------------------------------------------------------------------ AL3
dict(code='AL3', title='Properties of Quadrilaterals',
 sub='Use <b>parallel-line angles</b> and <b>congruent triangles</b> to establish the properties of parallelograms, rectangles, rhombuses, squares and kites, and use them to find unknowns.',
 key='Parallelogram: opposite sides equal, opposite angles equal, diagonals bisect each other',
 focus='Quadrilaterals', codes=['VC2M8SP02', 'VC2M8SP01'],
 li=['State the side, angle and <b>diagonal</b> properties of the special quadrilaterals.', 'Explain a property using <b>parallel lines</b> or <b>congruent triangles</b>.', 'Use the properties to find unknown sides and angles.'],
 sc=['I can say a rhombus has perpendicular diagonals.', 'I can explain why opposite angles of a parallelogram are equal.', 'I can find every angle of a parallelogram from one angle.'],
 notes=['Level 8: VC2M8SP02 (establish properties of quadrilaterals using congruent triangles and angle properties), the faculty Geometry planner’s above-level code.',
        'Follows AL2 (congruence) and 7F (classifying quadrilaterals). Paper-folding of each shape helps with the diagonal properties.', '#1 error: thinking a square is not a rectangle.'],
 warm_title='angle facts recall',
 warm=[('What do co-interior angles add to?', B('180°')), ('What can you say about alternate angles on parallel lines?', 'They are <b>equal</b>.'), ('What do the angles of a quadrilateral add to?', B('360°')),
       ('Name a quadrilateral with four equal sides.', 'A <b>rhombus</b> (or square).'), ('What does SAS stand for?', '<b>Side, angle, side</b>.')],
 ex=[dict(eb='01 · Parallelogram angles', h='Neighbours add to 180°',
          key=('Parallelogram', 'Two pairs of parallel sides. Co-interior angles add to 180°, so <b>neighbouring</b> angles add to 180° and <b>opposite</b> angles are equal.'),
          q='ABCD is a parallelogram with \\(\\angle\\)A = 65°. Find the other angles.',
          fig=fig_parallelogram(),
          steps=['\\(\\angle\\)B = 180° − 65° (co-interior, AD \\(\\parallel\\) BC).', '\\(\\angle\\)C = \\(\\angle\\)A and \\(\\angle\\)D = \\(\\angle\\)B (opposite angles).'],
          ans='<b>\\(\\angle\\)B = 115°, \\(\\angle\\)C = 65°, \\(\\angle\\)D = 115°</b>.',
          wedo=[('A parallelogram has an angle of 110°. Find the others.', B('70°, 110°, 70°')), ('A rhombus has an angle of 48°. Find the others.', B('132°, 48°, 132°')),
                ('Neighbouring angles of a parallelogram are (2x)° and (x + 30)°. Find them.', '3x + 30 = 180, x = 50: <b>100° and 80°</b>.')]),
     dict(eb='02 · Why it is true', h='A diagonal makes congruent triangles',
          key=('Proving a property', 'Draw a diagonal, show the two triangles are <b>congruent</b>, then read off the equal sides or angles.'),
          q='Use congruent triangles to show that the opposite sides of a parallelogram ABCD are equal.',
          steps=['Draw AC. \\(\\angle\\)BAC = \\(\\angle\\)DCA and \\(\\angle\\)BCA = \\(\\angle\\)DAC (alternate angles); AC is shared.', 'So ΔABC ≡ ΔCDA (AAS).'],
          ans='Corresponding sides: <b>AB = CD and BC = DA</b>.',
          wedo=[('Which test was used?', B('AAS')), ('Which kite property comes from the SSS triangles in AL2?', 'One pair of <b>opposite angles</b> is equal.'),
                ('Why do the diagonals of a rhombus cross at 90°?', 'They make 4 <b>congruent</b> triangles whose angles at the centre are equal and add to 360°.')]),
     dict(eb='03 · Diagonals', h='How the diagonals behave',
          key=('Diagonal properties', 'Parallelogram: bisect each other. Rectangle: also <b>equal</b>. Rhombus: also <b>perpendicular</b>. Square: all three. Kite: perpendicular, and one is bisected.'),
          q='The diagonals of rectangle PQRS meet at M, and PR = 14 cm. Find MQ. What angle do the diagonals of a rhombus make?',
          steps=['Rectangle diagonals are equal and bisect each other: QS = 14, so MQ = 7.', 'Rhombus diagonals are perpendicular.'],
          ans='<b>MQ = 7 cm</b>; <b>90°</b>.',
          wedo=[('A square has diagonals of 10 cm. How far is the centre from each vertex?', B('5 cm')), ('A rhombus has diagonals 6 cm and 8 cm. Find its side length.', 'Halves 3 and 4: <b>5 cm</b>.'),
                ('Which special quadrilaterals have equal diagonals?', 'The <b>rectangle and square</b> (and the isosceles trapezium).')],
          flag=('Every square is a rectangle', 'A square has <b>every</b> property of a rectangle and of a rhombus.'))],
 hinge=dict(q='Which quadrilateral always has perpendicular diagonals, but not always equal diagonals?', opts=['Rhombus', 'Rectangle', 'Square', 'Parallelogram'], ok=0,
            a='A <b>rhombus</b>. A square has both; a rectangle has equal but not perpendicular diagonals; a parallelogram has neither in general.'),
 ps=[('A parallelogram has perimeter 50 cm and one side of 15 cm. Find the other sides.', B('15 cm, 10 cm and 10 cm')),
     ('Kite ABCD has AB = AD, \\(\\angle\\)A = 80° and \\(\\angle\\)C = 40°. Find \\(\\angle\\)B and \\(\\angle\\)D.', 'They are equal: (360 − 120) ÷ 2 = <b>120°</b> each.'),
     ('True or false: every rhombus is a square.', '<b>False</b>: a rhombus is a square only if its angles are 90°.')],
 practice_label='properties of quadrilaterals',
 summary=[('Angles and sides', ['Parallelogram: opposite sides and angles equal.', 'Neighbouring angles add to 180°.', 'Rhombus: four equal sides.']),
          ('Diagonals', ['Parallelogram: bisect each other.', 'Rectangle: equal. Rhombus: perpendicular.', 'Square: all of these.'])],
 trap='Thinking a square is not a rectangle.',
 exit=[('A parallelogram has an angle of 72°. Its neighbour?', '108°'), ('Rectangle diagonal 18 cm: centre to vertex?', '9 cm'), ('Do a rhombus’s diagonals meet at 90°?', 'Yes')],
 next='AL4 — enlargements and similar figures',
 practice=dict(
  fluency=[('What can you say about the opposite angles of a parallelogram?', 'They are <b>equal</b>.'), ('A parallelogram has an angle of 72°. Find the other three.', B('108°, 72°, 108°')),
           ('A rhombus has an angle of 120°. Find the other three.', B('60°, 120°, 60°')), ('A rectangle has diagonals of 18 cm. How far is the centre from each vertex?', B('9 cm')),
           ('Which special quadrilaterals have four equal sides?', B('Rhombus and square')), ('Which have diagonals that bisect each other?', B('Parallelogram, rectangle, rhombus, square')),
           ('A kite has angles 100°, 70° and 100°. Find the fourth.', B('90°')), ('What is each angle of a rectangle?', B('90°'))],
  ps=[('Opposite angles of a parallelogram are (3x + 10)° and (2x + 20)°. Find all four angles.', 'x = 10: <b>40°, 140°, 40°, 140°</b>.'),
      ('A rhombus has diagonals 10 cm and 24 cm. Find its side length.', 'Halves 5 and 12: <b>13 cm</b>.'),
      ('In parallelogram ABCD the diagonals meet at M, with AM = (4x − 3) cm and MC = (2x + 5) cm. Find AC.', 'x = 4: <b>26 cm</b>.'),
      ('A rhombus has perimeter 52 cm and one diagonal of 10 cm. Find the other diagonal.', 'Side 13, half-diagonals 5 and 12: <b>24 cm</b>.')],
  reasoning=[('Why is every square a rhombus?', 'It has <b>four equal sides</b>, which is all a rhombus needs.'),
             ('Explain why neighbouring angles of a parallelogram add to 180°.', 'They are <b>co-interior</b> angles between parallel sides.'), ('Is every rectangle a parallelogram?', '<b>Yes</b>: both pairs of opposite sides are parallel.')]),
),
# ------------------------------------------------------------------ AL4
dict(code='AL4', title='Enlargements and Similar Figures',
 sub='<b>Enlarge</b> shapes by a scale factor, recognise <b>similar</b> figures, and use the scale factor to find unknown lengths.',
 key='Scale factor k = image length ÷ original length &nbsp;·&nbsp; 4 cm → 10 cm: k = 2.5',
 focus='Similarity', codes=['VC2M9SP02', 'VC2M8SP01'],
 li=['<b>Enlarge</b> a shape by a scale factor about a centre.', 'Explain what stays the <b>same</b> and what <b>changes</b> in an enlargement.', 'Use the scale factor of <b>similar</b> figures to find unknown sides.'],
 sc=['I can enlarge a triangle by scale factor 3 from the origin.', 'I can say angles stay the same and lengths are multiplied by k.', 'I can find a missing side of similar triangles.'],
 notes=['Level 9: VC2M9SP02 (the enlargement transformation; similarity, ratio and scale); Level 8: VC2M8SP01 (conditions for similarity).',
        'Extends 7I–7J (transformations) to a transformation that changes size. Shadow measurements outside make a good task.', '#1 error: adding instead of multiplying (6 → 9 is × 1.5, not + 3).'],
 warm_title='multiplying and ratio recall',
 warm=[('Work out 3 × 2.5.', B('7.5')), ('Work out 10 ÷ 4.', B('2.5')), ('Simplify the ratio 6 : 9.', B('2 : 3')), ('What do the angles of a triangle add to?', B('180°')),
       ('Does a translation change a shape’s size?', B('No'))],
 ex=[dict(eb='01 · Enlargement', h='Every length multiplied by k',
          key=('Enlargement', 'Every length is multiplied by the <b>scale factor k</b>; the angles stay the same. From the origin, multiply each coordinate by k. k &gt; 1 enlarges; 0 &lt; k &lt; 1 reduces.'),
          q='Triangle P has vertices (1, 1), (3, 1) and (1, 2). Enlarge it by scale factor 3 from the origin.',
          fig=fig_enlarge(),
          steps=['Multiply each coordinate by 3: (3, 3), (9, 3), (3, 6).', 'The base 2 becomes 6 and the height 1 becomes 3; the angles are unchanged.'],
          ans='<b>(3, 3), (9, 3), (3, 6)</b>: every length × 3.',
          wedo=[('Enlarge the point (2, 4) by scale factor 2 from the origin.', B('(4, 8)')), ('A 5 cm side is enlarged by scale factor 0.5. New length?', B('2.5 cm')),
                ('A square of side 3 cm is enlarged by scale factor 4. New side?', B('12 cm'))]),
     dict(eb='02 · Similar figures', h='Same shape, different size',
          key=('Similar', 'Similar figures have <b>equal matching angles</b> and matching sides in the <b>same ratio</b>. Scale factor = image length ÷ original length.'),
          q='Is a 4 cm by 6 cm rectangle similar to a 10 cm by 15 cm rectangle? What is the scale factor?',
          steps=['10 ÷ 4 = 2.5 and 15 ÷ 6 = 2.5.', 'The same ratio, and all angles are 90°.'],
          ans='<b>Similar</b>, scale factor <b>2.5</b>.',
          wedo=[('Is a 3 by 5 rectangle similar to a 6 by 9 rectangle?', '2 ≠ 1.8: <b>no</b>.'), ('Are all squares similar?', B('Yes')), ('Are all rectangles similar?', B('No'))]),
     dict(eb='03 · Missing sides', h='Find k, then multiply',
          key=('Use the scale factor', 'Find k from one pair of matching sides, then multiply (or divide) to find the others.'),
          q='ΔABC is similar to ΔPQR, with AB = 4, BC = 6 and PQ = 10. Find QR.',
          steps=['k = PQ ÷ AB = 10 ÷ 4 = 2.5.', 'QR = BC × k = 6 × 2.5.'],
          ans='<b>QR = 15</b>.',
          wedo=[('Similar triangles have matching sides 5 and 15, and 7 and x. Find x.', B('21')),
                ('A 1.8 m person casts a 2.4 m shadow; at the same time a tree casts a 16 m shadow. How tall is the tree?', B('12 m')),
                ('A map has scale 1 : 50 000. What real distance is 3 cm on the map?', B('1.5 km'))],
          flag=('Areas grow faster', 'Scale factor 3 multiplies lengths by 3 but <b>areas by 9</b>.'))],
 hinge=dict(q='A 6 cm side is enlarged to 15 cm. What is the scale factor?', opts=['2.5', '9', '0.4', '2'], ok=0,
            a='15 ÷ 6 = <b>2.5</b>. 9 is the difference; 0.4 divides the wrong way; 2 is a guess from 6 × 2 = 12.'),
 ps=[('A photo 10 cm by 15 cm is enlarged so the short side is 25 cm. How long is the long side?', B('37.5 cm')),
     ('A 3-4-5 triangle is enlarged by scale factor 2. Compare the areas.', '6 cm² → 24 cm²: <b>4 times</b> as big.'),
     ('A model car is built to a scale of 1 : 24. The real car is 4.32 m long. How long is the model?', B('18 cm'))],
 practice_label='enlargements & similar figures',
 summary=[('Enlargement', ['Lengths × k; angles unchanged.', 'From the origin: coordinates × k.', 'k &lt; 1 makes it smaller.']),
          ('Similar figures', ['Equal angles, sides in the same ratio.', 'k = image ÷ original.', 'Areas × k².'])],
 trap='Adding instead of multiplying to scale a length.',
 exit=[('Scale factor from 8 cm to 20 cm?', '2.5'), ('Enlarge (3, −2) by factor 2 from the origin.', '(6, −4)'), ('Are 2 × 3 and 8 × 12 rectangles similar?', 'Yes, k = 4')],
 next='your teacher’s next unit',
 practice=dict(
  fluency=[('Enlarge a 4 cm side by scale factor 3.', B('12 cm')), ('Enlarge a 4 cm side by scale factor 0.25.', B('1 cm')), ('Find the scale factor from 8 cm to 20 cm.', B('2.5')),
           ('Enlarge (3, −2) by scale factor 2 from the origin.', B('(6, −4)')), ('Are 2 × 3 and 8 × 12 rectangles similar?', '<b>Yes</b>, k = 4.'), ('Are 4 × 5 and 8 × 9 rectangles similar?', B('No')),
           ('Similar triangles: 6 matches 9, and 8 matches x. Find x.', B('12')), ('What happens to the angles in an enlargement?', 'They stay the <b>same</b>.')],
  ps=[('A 2 m stick casts a 3 m shadow; a building casts a 36 m shadow. How tall is the building?', B('24 m')), ('A map has scale 1 : 25 000. Two towns are 8 cm apart on it. How far apart are they?', B('2 km')),
      ('A 5 by 8 rectangle is enlarged by scale factor 3. Compare the perimeters and the areas.', 'Perimeter 26 → 78 (× 3); area 40 → 360 (<b>× 9</b>).'),
      ('ΔABC is similar to ΔDEF, with AB = 9, DE = 6 and EF = 8. Find BC.', 'k = 1.5: <b>12</b>.')],
  reasoning=[('Are all equilateral triangles similar?', '<b>Yes</b>: all their angles are 60°.'), ('Is a congruent shape also similar?', '<b>Yes</b>, with scale factor 1.'),
             ('Why are areas multiplied by k²?', 'Both the <b>length and the width</b> are multiplied by k.')]),
),
]

EXTRA_PRACTICE = {}

def checks():
    C = [(6 - 2) * 180 == 720, 3 * 180 == 540, 8 * 180 == 1440, 540 - (100 + 110 + 120 + 95) == 115, 6 * 180 / 8 == 135, 720 / 6 == 120, 540 / 5 == 108, 1440 / 10 == 144,
         360 / 30 == 12 and 180 - 30 == 150, 360 / 5 == 72, 360 / 40 == 9, 360 / 50 == 7.2, 5 * 180 == 900, 3 * 120 == 360 and 360 % 108 != 0, 1800 / 180 + 2 == 12, 135 * 2 + 90 == 360,
         10 * 180 == 1800, 360 - 290 == 70, 360 / 20 == 18, 2340 / 180 + 2 == 15, 720 - 5 * 115 == 145, (540 - 100) / 5 == 88, 1080 / 8 == 135, 360 / 8 == 45,
         180 - 65 == 115, 180 - 110 == 70, 180 - 48 == 132, (180 - 30) / 3 == 50 and 100 + 80 == 180, (360 - 120) / 2 == 120, 14 / 2 == 7, math.hypot(3, 4) == 5,
         (50 - 30) / 2 == 10, 180 - 72 == 108, 180 - 120 == 60, 360 - 270 == 90, (20 - 10) == 10 and 3 * 10 + 10 == 40, math.hypot(5, 12) == 13, 2 * (4 * 4 - 3) == 26, math.hypot(5, 12) * 4 == 52,
         [(3 * x, 3 * y) for x, y in [(1, 1), (3, 1), (1, 2)]] == [(3, 3), (9, 3), (3, 6)], 10 / 4 == 15 / 6 == 2.5, 6 / 3 != 9 / 5, 6 * 2.5 == 15, 7 * 3 == 21, 16 / 2.4 * 1.8 == 12,
         3 * 50000 / 100000 == 1.5, 15 / 6 == 2.5, 25 / 10 * 15 == 37.5, 432 / 24 == 18, 4 * 3 == 12 and 4 * 0.25 == 1, 20 / 8 == 2.5, 8 / 2 == 12 / 3, 9 / 6 * 8 == 12,
         36 / 3 * 2 == 24, 8 * 25000 / 100000 == 2, 2 * (5 + 8) * 3 == 78 and 40 * 9 == 360, 6 * 1.5 == 9, 8 * 1.5 == 12]
    assert all(C), [i for i, c in enumerate(C) if not c]
checks()
