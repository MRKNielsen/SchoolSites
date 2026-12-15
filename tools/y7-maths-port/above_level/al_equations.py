"""Above-level lessons for Year 7 Equations (AL1-AL3). Format: see al_whole_numbers.py.
Curriculum: VC2M8A01, VC2M8A02 (Level 8) and VC2M10A05, VC2M10A08 (Level 10)."""
from fractions import Fraction as Fr

def F(a, b): return r'\(\dfrac{%s}{%s}\)' % (a, b)
def B(x): return '<b>%s</b>.' % x

def numline(lo, hi, at, closed, right, label):
    """number line for an inequality: circle at `at` (closed or open), arrow right or left; site classes only"""
    w, h, l, r, y = 380, 70, 22, 358, 30
    X = lambda v: l + (r - l) * (v - lo) / (hi - lo)
    o = ['<svg class="svgc" viewBox="0 0 %d %d" width="%d" role="img" aria-label="Number line showing %s">' % (w, h, w, label),
         '<line class="s-ink" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (l - 12, y, r + 12, y)]
    for v in range(lo, hi + 1):
        o.append('<line class="s-ink" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (X(v), y - 5, X(v), y + 5))
        o.append('<text class="f-ink" x="%.1f" y="%d" font-size="13" text-anchor="middle">%s</text>' % (X(v), y + 22, ('−%d' % -v) if v < 0 else v))
    end = r + 10 if right else l - 10
    o.append('<line class="s-accent" x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke-width="4"/>' % (X(at), y, end, y))
    tip = (end, end - 9) if right else (end, end + 9)
    o.append('<polygon class="f-accent" points="%.1f,%d %.1f,%d %.1f,%d"/>' % (tip[0], y, tip[1], y - 6, tip[1], y + 6))
    o.append('<circle class="%s s-accent" cx="%.1f" cy="%d" r="6" stroke-width="2.5"/>' % ('f-accent' if closed else 'f-card', X(at), y))
    o.append('</svg>')
    return ''.join(o)

UNIT = dict(slug='equations', name='Equations')

LESSONS = [
# ------------------------------------------------------------------ AL1
dict(code='AL1', title='Equations with Pronumerals on Both Sides',
 sub='Solve equations with the pronumeral on <b>both sides</b>: gather the pronumeral terms on one side first, then solve as usual and check.',
 key='5x + 3 = 2x + 15 → 3x + 3 = 15 → 3x = 12 → x = 4',
 focus='Linear equations', codes=['VC2M8A02'],
 li=['Gather the pronumeral terms on one side by subtracting the <b>smaller</b> pronumeral term.', 'Solve equations with pronumerals on both sides, including <b>brackets</b>.', '<b>Check</b> a solution by substituting into both sides.'],
 sc=['I can solve 5x + 3 = 2x + 15 (x = 4).', 'I can solve 3(x + 2) = x + 14 (x = 4).', 'I can check that both sides give the same value.'],
 notes=['Level 8: VC2M8A02 (solve linear equations using algebraic techniques; verify solutions by substitution).', 'Builds on 9D (two-step equations) and 9F (equations with brackets).',
        '#1 error: “moving” a term across without doing the <b>same thing to both sides</b>.'],
 warm_title='equations recall',
 warm=[('Solve 3x = 12.', B('x = 4')), ('Solve 2x + 5 = 17.', B('x = 6')), ('Expand 3(x + 2).', B('3x + 6')), ('Simplify 5x − 2x.', B('3x')), ('Is x = 3 a solution of 4x − 1 = 11?', B('Yes'))],
 ex=[dict(eb='01 · Balance first', h='Pronumerals on one side only',
          key=('Subtract the smaller term', 'Subtract the <b>smaller pronumeral term</b> from both sides, so the pronumeral is on one side only. Then solve as a two-step equation.'),
          q='Solve 5x + 3 = 2x + 15.',
          steps=['Subtract 2x from both sides: 3x + 3 = 15.', 'Subtract 3, then divide by 3: 3x = 12.'],
          ans='<b>x = 4</b> (check: 23 = 23).',
          wedo=[('Solve 7x − 4 = 3x + 8.', B('x = 3')), ('Solve 6a + 1 = 2a + 21.', B('a = 5')), ('Solve 9m − 5 = 4m + 20.', B('m = 5'))]),
     dict(eb='02 · The pronumeral on the right', h='Keep the pronumeral positive',
          key=('It can end up on the right', 'Still subtract the smaller pronumeral term, even if the pronumeral ends up on the <b>right</b>. Then read the equation the other way round.'),
          q='Solve 2x + 18 = 5x − 3.',
          steps=['Subtract 2x: 18 = 3x − 3.', 'Add 3, then divide by 3: 21 = 3x.'],
          ans='<b>x = 7</b> (check: 32 = 32).',
          wedo=[('Solve y + 20 = 5y.', B('y = 5')), ('Solve 4p + 9 = 7p − 6.', B('p = 5')), ('Solve 10 − x = x + 4.', B('x = 3'))]),
     dict(eb='03 · Brackets', h='Expand, then gather',
          key=('Expand first', 'Expand any brackets and collect like terms on each side, then gather the pronumeral on one side.'),
          q='Solve 3(x + 2) = x + 14.',
          steps=['Expand: 3x + 6 = x + 14.', 'Subtract x: 2x + 6 = 14, so 2x = 8.'],
          ans='<b>x = 4</b>.',
          wedo=[('Solve 2(x + 5) = x + 13.', B('x = 3')), ('Solve 4(a − 1) = 2(a + 3).', B('a = 5')), ('Solve 5(m − 2) = 3m + 4.', B('m = 7'))],
          flag=('Same to both sides', '“Moving 2x across” really means <b>subtracting 2x from both sides</b>.'))],
 hinge=dict(q='Solve 6x − 5 = 4x + 9.', opts=['x = 7', 'x = 2', 'x = 1.4', 'x = 14'], ok=0,
            a='2x − 5 = 9, so 2x = 14 and <b>x = 7</b>. x = 2 subtracts the 5 instead of adding it; 1.4 adds the x-terms; 14 forgets to divide by 2.'),
 ps=[('Ali has $50 and saves $8 a week. Ben has $86 and saves $5 a week. After how many weeks do they have the same amount?', '50 + 8w = 86 + 5w: <b>12 weeks</b>.'),
     ('Three times a number plus 7 equals five times the number minus 9. Find the number.', '3n + 7 = 5n − 9: <b>n = 8</b>.'),
     ('Rectangle A is 2x by 6 and rectangle B is (x + 9) by 5. Their perimeters are equal. Find x.', '4x + 12 = 2x + 28: <b>x = 8</b>.')],
 practice_label='equations with pronumerals on both sides',
 summary=[('Both sides', ['Subtract the smaller pronumeral term.', 'Then solve as a two-step equation.', 'Check: both sides are equal.']),
          ('Brackets', ['Expand first.', 'Collect like terms on each side.', 'Keep the pronumeral positive.'])],
 trap='“Moving” a term without doing the same to both sides.',
 exit=[('Solve 4x + 5 = x + 17.', 'x = 4'), ('Solve 2(x + 3) = x + 10.', 'x = 4'), ('Solve 3a − 2 = a + 8.', 'a = 5')],
 next='AL2 — inequalities',
 practice=dict(
  fluency=[('Solve 5x + 2 = 3x + 10.', B('x = 4')), ('Solve 8a − 3 = 5a + 9.', B('a = 4')), ('Solve 6m = 2m + 20.', B('m = 5')), ('Solve 3y + 11 = 7y − 1.', B('y = 3')),
           ('Solve 2(x + 4) = x + 11.', B('x = 3')), ('Solve 3(p − 2) = p + 8.', B('p = 7')), ('Solve 12 − x = 2x.', B('x = 4')), ('Solve 5(k + 1) = 3(k + 3).', B('k = 2'))],
  ps=[('Phone plan A costs $20 plus $3 per GB; plan B costs $32 plus $1 per GB. For how many GB do they cost the same?', '20 + 3g = 32 + g: <b>6 GB</b>.'),
      ('Jo is three times as old as her brother. In 10 years she will be twice as old as him. How old is her brother now?', '3b + 10 = 2(b + 10): <b>10</b> (Jo is 30).'),
      ('Vertically opposite angles measure (3x + 10)° and (5x − 30)°. Find x and the angle.', '<b>x = 20</b>; <b>70°</b>.'),
      ('A number doubled plus 15 equals the number tripled minus 4. Find the number.', '2n + 15 = 3n − 4: <b>19</b>.')],
  reasoning=[('Why subtract the smaller pronumeral term?', 'It keeps the <b>coefficient positive</b>, so there are fewer negative numbers to handle.'),
             ('What happens when you try to solve 2x + 3 = 2x + 5?', 'You get 3 = 5, which is false: there is <b>no solution</b>.'),
             ('How do you check a solution?', 'Substitute it into <b>both sides</b>; they must be equal.')]),
),
# ------------------------------------------------------------------ AL2
dict(code='AL2', title='Linear Inequalities',
 sub='Read and write <b>inequalities</b>, show them on a number line, and solve them like equations — <b>reversing the sign</b> when multiplying or dividing by a negative.',
 key='2x + 3 &gt; 11 → 2x &gt; 8 → x &gt; 4 &nbsp;·&nbsp; −3x ≤ 12 → x ≥ −4',
 focus='Inequalities', codes=['VC2M8A02', 'VC2M10A08'],
 li=['Read and write inequalities with &lt;, &gt;, ≤ and ≥, and show them on a <b>number line</b>.', '<b>Solve</b> linear inequalities.', '<b>Reverse</b> the sign when multiplying or dividing by a negative number.'],
 sc=['I can show x ≥ −2 with a closed circle.', 'I can solve 2x + 3 &gt; 11 (x &gt; 4).', 'I can solve −3x ≤ 12 (x ≥ −4).'],
 notes=['Level 8: VC2M8A02 (solve one-variable inequalities); Level 10: VC2M10A08 (solve linear inequalities and graph them on a number line).',
        'Uses directed numbers from Term 3. Test the sign rule with numbers: 2 &lt; 3, but −2 &gt; −3.', '#1 error: forgetting to <b>reverse the sign</b> after dividing by a negative.'],
 warm_title='number line recall',
 warm=[('Is 5 &gt; 3?', B('Yes')), ('Is −4 &gt; −1?', B('No')), ('Solve 2x + 3 = 11.', B('x = 4')), ('Work out −12 ÷ (−3).', B('4')), ('List the whole numbers less than 4.', B('0, 1, 2, 3'))],
 ex=[dict(eb='01 · Inequalities', h='Symbols and number lines',
          key=('Four symbols', '&lt; less than, &gt; greater than, ≤ less than or equal to, ≥ greater than or equal to. On a number line: <b>open</b> circle for &lt; or &gt;, <b>closed</b> circle for ≤ or ≥.'),
          q='Write “x is at least −2” as an inequality and show it on a number line. Then list the integers with −1 &lt; x ≤ 3.',
          fig=numline(-4, 4, -2, True, True, 'x greater than or equal to minus 2'),
          steps=['“At least −2” includes −2: x ≥ −2, a closed circle with the arrow to the right.', '−1 is not included; 3 is.'],
          ans='<b>x ≥ −2</b>; the integers <b>0, 1, 2, 3</b>.',
          wedo=[('Write “x is less than 5”.', B('x &lt; 5')), ('Is 3 a solution of 2x + 1 ≤ 7?', '7 ≤ 7: <b>yes</b>.'), ('List the integers with −3 ≤ x &lt; 1.', B('−3, −2, −1, 0'))]),
     dict(eb='02 · Solving', h='Just like an equation',
          key=('Same steps', 'Add, subtract, or multiply or divide by a <b>positive</b> number on both sides: the sign stays the same.'),
          q='Solve 2x + 3 &gt; 11 and ' + F('x', 3) + ' − 1 ≤ 4.',
          steps=['2x + 3 &gt; 11 → 2x &gt; 8 → x &gt; 4.', F('x', 3) + ' − 1 ≤ 4 → ' + F('x', 3) + ' ≤ 5 → x ≤ 15.'],
          ans='<b>x &gt; 4</b> and <b>x ≤ 15</b>.',
          wedo=[('Solve 3x − 5 ≥ 10.', B('x ≥ 5')), ('Solve 4 + ' + F('x', 2) + ' &lt; 9.', B('x &lt; 10')), ('Solve 5(x − 2) ≤ 20.', B('x ≤ 6'))]),
     dict(eb='03 · Negatives', h='Flip the sign',
          key=('Reverse the sign', 'When you multiply or divide both sides by a <b>negative</b> number, reverse the inequality sign.'),
          q='Solve −3x ≤ 12 and 7 − 2x &gt; 1.',
          fig=numline(-6, 2, -4, True, True, 'x greater than or equal to minus 4'),
          steps=['Divide by −3 and flip: x ≥ −4.', '7 − 2x &gt; 1 → −2x &gt; −6 → divide by −2 and flip: x &lt; 3.'],
          ans='<b>x ≥ −4</b> and <b>x &lt; 3</b>.',
          wedo=[('Solve −x &gt; 5.', B('x &lt; −5')), ('Solve −4x &lt; −20.', B('x &gt; 5')), ('Solve 10 − 3x ≥ 1.', B('x ≤ 3'))],
          flag=('Why flip?', '2 &lt; 3, but multiplying both by −1 gives −2 &gt; −3: a negative <b>reverses the order</b>.'))],
 hinge=dict(q='Solve −2x &lt; 8.', opts=['x &gt; −4', 'x &lt; −4', 'x &gt; 4', 'x &lt; 4'], ok=0,
            a='Divide by −2 and reverse the sign: <b>x &gt; −4</b>. x &lt; −4 forgets to flip; ±4 has the wrong sign on the number.'),
 ps=[('A phone plan costs $15 plus $2 per GB. Sam wants to spend at most $35. How many GB can he use?', '15 + 2g ≤ 35: <b>at most 10 GB</b>.'),
     ('Find the smallest whole number n with 3n − 7 &gt; 20.', 'n &gt; 9: <b>10</b>.'),
     ('A rectangle is 5 cm wide and its perimeter is less than 40 cm. What lengths are possible?', '2(l + 5) &lt; 40: <b>0 &lt; l &lt; 15 cm</b>.')],
 practice_label='inequalities',
 summary=[('Writing', ['&lt;, &gt;: open circle.', '≤, ≥: closed circle.', '“At least” is ≥; “at most” is ≤.']),
          ('Solving', ['Same steps as an equation.', '× or ÷ by a negative: reverse the sign.', 'Test a value to check.'])],
 trap='Forgetting to reverse the sign when dividing by a negative.',
 exit=[('Solve x + 4 ≥ 9.', 'x ≥ 5'), ('Solve 3x − 2 &lt; 10.', 'x &lt; 4'), ('Solve −5x &gt; 15.', 'x &lt; −3')],
 next='AL3 — rearranging formulas',
 practice=dict(
  fluency=[('Write “x is greater than 7”.', B('x &gt; 7')), ('Write “x is at most 10”.', B('x ≤ 10')), ('List the integers with −2 &lt; x ≤ 2.', B('−1, 0, 1, 2')), ('Solve x − 3 &gt; 5.', B('x &gt; 8')),
           ('Solve 4x ≤ 28.', B('x ≤ 7')), ('Solve 2x + 7 ≥ 1.', B('x ≥ −3')), ('Solve −x ≤ 4.', B('x ≥ −4')), ('Solve 6 − 2x &lt; 0.', B('x &gt; 3'))],
  ps=[('Tickets cost $12 each plus a $5 booking fee. With $80, how many tickets can you buy?', '12t + 5 ≤ 80, t ≤ 6.25: <b>6 tickets</b>.'),
      ('Solve 1 &lt; 2x − 3 ≤ 7.', '4 &lt; 2x ≤ 10: <b>2 &lt; x ≤ 5</b>.'),
      ('Mia needs a mean of at least 75 over three tests. She scored 68 and 79. What does she need on the third?', '(68 + 79 + t) ÷ 3 ≥ 75: <b>at least 78</b>.'),
      ('Find all whole numbers n with 5 − 2n &gt; −4.', 'n &lt; 4.5: <b>0, 1, 2, 3, 4</b>.')],
  reasoning=[('Use numbers to explain why dividing by a negative reverses the sign.', '6 &gt; 4, but 6 ÷ (−2) = −3 is <b>less than</b> 4 ÷ (−2) = −2.'),
             ('How do x &lt; 3 and x ≤ 3 look different on a number line?', 'An <b>open</b> circle at 3 for x &lt; 3, a <b>closed</b> circle for x ≤ 3.'),
             ('How many solutions does x &gt; 2 have?', '<b>Infinitely many</b>: every number greater than 2.')]),
),
# ------------------------------------------------------------------ AL3
dict(code='AL3', title='Rearranging Formulas',
 sub='Change the <b>subject</b> of a formula with inverse operations, then use the rearranged formula to find an unknown.',
 key='v = u + at → v − u = at → t = ' + F('v - u', 'a'),
 focus='Formulas', codes=['VC2M8A01', 'VC2M10A05'],
 li=['Identify the <b>subject</b> of a formula.', '<b>Rearrange</b> a formula, undoing operations in reverse order.', 'Use a rearranged formula to <b>calculate</b> a value.'],
 sc=['I can make w the subject of A = lw.', 'I can make t the subject of v = u + at.', 'I can find the radius from C = 2πr.'],
 notes=['Level 8: VC2M8A01 (rearrange linear expressions); Level 10: VC2M10A05 (rearrange formulas to solve for a particular term).', 'Builds on 9G (using formulas). Solve a numerical version side by side first.',
        '#1 error: dividing only <b>part</b> of the other side.'],
 warm_title='inverse operations recall',
 warm=[('Solve 3x = 15.', B('x = 5')), ('Solve x + 7 = 12.', B('x = 5')), ('Solve 2x − 4 = 10.', B('x = 7')), ('If A = lw, l = 5 and w = 3, find A.', B('15')), ('What is the inverse of × 4?', B('÷ 4'))],
 ex=[dict(eb='01 · One step', h='Undo one operation',
          key=('The subject', 'The subject is the variable on its own on one side. To change it, <b>undo</b> what is done to the new subject, on both sides.'),
          q='Make w the subject of A = lw. Make b the subject of P = a + b + c.',
          steps=['w is multiplied by l: divide both sides by l.', 'Subtract a and c from both sides.'],
          ans='<b>w = ' + F('A', 'l') + '</b> and <b>b = P − a − c</b>.',
          wedo=[('Make y the subject of x = y − 9.', B('y = x + 9')), ('Make d the subject of C = πd.', B('d = ' + F('C', 'π'))), ('Make m the subject of F = ma.', B('m = ' + F('F', 'a')))]),
     dict(eb='02 · Two steps', h='Last done, first undone',
          key=('Reverse order', 'List what happens to the new subject in order, then undo it in <b>reverse</b>.'),
          q='Make t the subject of v = u + at.',
          steps=['Subtract u: v − u = at.', 'Divide by a.'],
          ans='<b>t = ' + F('v - u', 'a') + '</b>.',
          wedo=[('Make x the subject of y = 3x + 2.', B('x = ' + F('y - 2', 3))), ('Make w the subject of P = 2l + 2w.', B('w = ' + F('P - 2l', 2))),
                ('Make C the subject of F = 1.8C + 32.', B('C = ' + F('F - 32', '1.8')))]),
     dict(eb='03 · Use it', h='Rearrange, then substitute',
          key=('Rearrange first', 'When the unknown is not the subject, rearrange the formula (or substitute and solve). Rearranging first is quicker when you need it many times.'),
          q='C = 2πr. Make r the subject, then find r when C = 31.4 cm (π ≈ 3.14).',
          steps=['Divide both sides by 2π: r = ' + F('C', '2π') + '.', '31.4 ÷ 6.28.'],
          ans='<b>r = 5 cm</b>.',
          wedo=[('Use t = ' + F('v - u', 'a') + ' with v = 30, u = 10 and a = 4.', B('t = 5')), ('Use C = ' + F('F - 32', '1.8') + ' with F = 212.', B('C = 100')),
                ('Make h the subject of A = ' + F(1, 2) + 'bh, then find h when A = 24 and b = 8.', 'h = ' + F('2A', 'b') + ' = <b>6</b>.')],
          flag=('Divide the whole side', 't = ' + F('v - u', 'a') + ', not v − ' + F('u', 'a') + ': the <b>whole</b> of v − u is divided by a.'))],
 hinge=dict(q='Make x the subject of y = 5x − 4.', opts=['x = ' + F('y + 4', 5), 'x = ' + F('y', 5) + ' + 4', 'x = ' + F('y - 4', 5), 'x = 5y + 4'], ok=0,
            a='Add 4, then divide by 5: <b>x = ' + F('y + 4', 5) + '</b>. The others undo in the wrong order or with the wrong operation.'),
 ps=[('Simple interest is I = Prt. Make r the subject, and find the rate when $2 000 earns $300 in 3 years.', 'r = ' + F('I', 'Pt') + ' = 0.05: <b>5% p.a.</b>'),
     ('A taxi fare is C = 4 + 2.5d dollars for d km. Rearrange to find how far you can travel for $39.', 'd = ' + F('C - 4', '2.5') + ' = <b>14 km</b>.'),
     ('Make r the subject of A = πr².', '<b>r = \\(\\sqrt{\\dfrac{A}{\\pi}}\\)</b>.')],
 practice_label='rearranging formulas',
 summary=[('Change the subject', ['List the operations on the new subject.', 'Undo them in reverse order.', 'Do the same to both sides.']),
          ('Use it', ['Rearrange, then substitute.', 'Divide the whole of the other side.', 'Check with numbers.'])],
 trap='Dividing only part of the other side.',
 exit=[('Make h the subject of A = bh.', 'h = ' + F('A', 'b')), ('Make x the subject of y = ' + F('x', 2) + ' + 3.', 'x = 2(y − 3)'), ('Make a the subject of v = u + at.', 'a = ' + F('v - u', 't'))],
 next='your teacher’s next unit',
 practice=dict(
  fluency=[('Make a the subject of P = a + 7.', B('a = P − 7')), ('Make l the subject of A = lw.', B('l = ' + F('A', 'w'))), ('Make r the subject of d = 2r.', B('r = ' + F('d', 2))),
           ('Make x the subject of y = x − 5.', B('x = y + 5')), ('Make x the subject of y = 4x + 1.', B('x = ' + F('y - 1', 4))), ('Make u the subject of v = u + at.', B('u = v − at')),
           ('Make b the subject of P = 2a + 2b.', B('b = ' + F('P - 2a', 2))), ('Make h the subject of V = lwh.', B('h = ' + F('V', 'lw')))],
  ps=[('Use F = 1.8C + 32 to find C when F = 77.', B('C = 25')), ('A box has volume 240 cm³ and a 10 cm by 6 cm base. Find its height.', B('4 cm')),
      ('Hiring a hall costs C = 150 + 40h dollars for h hours. Make h the subject, and find the hours for $430.', 'h = ' + F('C - 150', 40) + ' = <b>7 hours</b>.'),
      ('The angle sum of a polygon is S = 180(n − 2). Make n the subject, and find n when S = 1 080.', 'n = ' + F('S', 180) + ' + 2 = <b>8</b>.')],
  reasoning=[('Why are operations undone in reverse order?', 'The <b>last</b> operation done to the subject is the outermost, so it must be undone <b>first</b>.'),
             ('Explain why y = 3x + 2 and x = ' + F('y - 2', 3) + ' describe the same relationship.', 'Each is a <b>rearrangement</b> of the other: any pair (x, y) that fits one fits the other.'),
             ('How is rearranging a formula like solving an equation?', 'The <b>same steps</b> (inverse operations on both sides), but with letters instead of numbers.')]),
),
]

EXTRA_PRACTICE = {}

def checks():
    f = Fr
    def sol(a, b, c, d): return f(d - b, a - c)          # ax + b = cx + d
    C = [sol(5, 3, 2, 15) == 4, sol(7, -4, 3, 8) == 3, sol(6, 1, 2, 21) == 5, sol(9, -5, 4, 20) == 5, sol(2, 18, 5, -3) == 7, sol(1, 20, 5, 0) == 5, sol(4, 9, 7, -6) == 5, sol(-1, 10, 1, 4) == 3,
         sol(3, 6, 1, 14) == 4, sol(2, 10, 1, 13) == 3, sol(4, -4, 2, 6) == 5, sol(5, -10, 3, 4) == 7, sol(6, -5, 4, 9) == 7, sol(8, 50, 5, 86) == 12, sol(3, 7, 5, -9) == 8,
         sol(4, 12, 2, 28) == 8, sol(4, 5, 1, 17) == 4, sol(2, 6, 1, 10) == 4, sol(3, -2, 1, 8) == 5, sol(5, 2, 3, 10) == 4, sol(8, -3, 5, 9) == 4, sol(6, 0, 2, 20) == 5, sol(3, 11, 7, -1) == 3,
         sol(2, 8, 1, 11) == 3, sol(3, -6, 1, 8) == 7, sol(-1, 12, 2, 0) == 4, sol(5, 5, 3, 9) == 2, sol(3, 20, 1, 32) == 6, sol(3, 10, 2, 20) == 10, sol(3, 10, 5, -30) == 20, 3 * 20 + 10 == 70,
         sol(2, 15, 3, -4) == 19,
         f(11 - 3, 2) == 4, (5 + 1) * 3 == 18, f(10 + 5, 3) == 5, (9 - 4) * 2 == 10, f(20, 5) + 2 == 6, f(-6, -2) == 3, f(-20, -4) == 5, f(1 - 10, -3) == 3, f(35 - 15, 2) == 10, f(20 + 7, 3) == 9,
         f(80 - 5, 12) == f(25, 4), f(1 + 3, 2) == 2 and f(7 + 3, 2) == 5, 3 * 75 - 68 - 79 == 78, f(5 + 4, 2) == f(9, 2), f(12, -3) == -4, f(8, -2) == -4, f(15, -5) == -3,
         f(30 - 10, 4) == 5, round((212 - 32) / 1.8, 6) == 100, f(2 * 24, 8) == 6, f(300, 2000 * 3) == f(5, 100), f(39 - 4, f(5, 2)) == 14, round(31.4 / 6.28, 6) == 5,
         round((77 - 32) / 1.8, 6) == 25, f(240, 60) == 4, f(430 - 150, 40) == 7, f(1080, 180) + 2 == 8]
    assert all(C), [i for i, c in enumerate(C) if not c]
checks()
