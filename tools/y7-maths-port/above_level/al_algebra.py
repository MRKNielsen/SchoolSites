"""Booklet questions for the Year 7 Algebra above-level decks AL1-AL11 (AL1-AL5 from the faculty
Algebra planner's Year 8-9 lessons; AL6-AL11 from the Year 9 text, Chapter 8). The decks already
exist; make_al.py adds a Booklet practice slide to each. Curriculum: VC2M8A01, VC2M9A02, VC2M10A01, VC2M10A04."""
UNIT = dict(slug='algebra', name='Algebra')
LESSONS = []
S = '<sup>2</sup>'
def B(x): return '<b>%s</b>.' % x

def P(label, fl, ps, rs):
    return dict(label=label, fluency=fl, ps=ps, reasoning=rs)

EXTRA_PRACTICE = {
 'AL1': P('simplifying algebraic expressions',
  [('Simplify 3a + 4 × 2a.', B('11a')), ('Simplify 10m − 6m ÷ 3.', B('8m')), ('Simplify 5x × 2 + 3x.', B('13x')), ('Simplify (4p + 2p) × 3.', B('18p')),
   ('Simplify 7y − 2 × 3y.', B('y')), ('Simplify (−3n) × 4 + 5n.', B('−7n')), ('Simplify \\(\\dfrac{12k + 6k}{3 \\times 2}\\).', B('3k')), ('Simplify \\(\\dfrac{20a - 5a}{5a}\\).', B('3'))],
  [('A rectangle has length 3x + 2x and width 4. Write and simplify its area.', '4 × 5x = <b>20x</b>.'), ('Simplify \\(\\dfrac{8x \\times 3}{4 \\times 2}\\).', B('3x')),
   ('Simplify 2a + 3 × 4a, then evaluate it when a = 5.', '14a = <b>70</b>.'), ('Simplify 6m ÷ 2 + 4m × 3 − m.', '3m + 12m − m = <b>14m</b>.')],
  [('Sam simplifies 2 + 3 × 4x to 20x. Explain his error.', 'Multiply first: 2 + 12x, and 2 and 12x are <b>not like terms</b>.'), ('Why can 3x + 4 not be simplified?', 'They are <b>not like terms</b>.'),
   ('Is \\(\\dfrac{6x}{2x}\\) the same for every x ≠ 0?', '<b>Yes</b>: it always equals 3.')]),
 'AL2': P('factorising with numeric factors',
  [('Factorise 6x + 12.', B('6(x + 2)')), ('Factorise 15a − 10.', B('5(3a − 2)')), ('Factorise 8m + 20.', B('4(2m + 5)')), ('Factorise −3y − 12.', B('−3(y + 4)')),
   ('Factorise 14p − 21q.', B('7(2p − 3q)')), ('Factorise 9a + 12b + 6.', B('3(3a + 4b + 2)')), ('Factorise −4k + 10 with a negative factor.', B('−2(2k − 5)')), ('Factorise 24t + 36.', B('12(2t + 3)'))],
  [('A rectangle has area 6x + 18 and width 6. Find its length.', B('x + 3')), ('Factorise 40n − 64 fully.', B('8(5n − 8)')),
   ('Write three factorisations of 12x + 24 and say which one is complete.', '2(6x + 12), 3(4x + 8), <b>12(x + 2)</b>.'),
   ('Factorise 5a + 5b + 5c, and use it to work out 5 × 17 + 5 × 23 + 5 × 60.', '5(a + b + c): 5 × 100 = <b>500</b>.')],
  [('How can you check a factorisation?', '<b>Expand</b> it and compare with the original.'), ('Why is 2(6x + 9) not fully factorised?', '3 is still common: <b>6(2x + 3)</b>.'),
   ('Explain why −2s − 10 = −2(s + 5).', 'Taking out a <b>negative</b> factor changes the signs inside; expanding gives −2s − 10.')]),
 'AL3': P('the distributive law',
  [('Expand 3a(2b + 5).', B('6ab + 15a')), ('Expand x(x + 7).', B('x' + S + ' + 7x')), ('Expand −4(2m − 3).', B('−8m + 12')), ('Expand 2p(3p − 4).', B('6p' + S + ' − 8p')),
   ('Expand x' + S + '(x + 2).', B('x<sup>3</sup> + 2x' + S)), ('Expand and simplify 3(x + 2) + 4(x − 1).', B('7x + 2')),
   ('Expand and simplify x(x − 6) − 8(x + 7).', B('x' + S + ' − 14x − 56')), ('Expand and simplify 5(2a + 1) − 3(a − 2).', B('7a + 11'))],
  [('A rectangle measures 2x by (x + 5). Write its area expanded.', B('2x' + S + ' + 10x')), ('Expand and simplify 4(3y − 2) − 2(5y − 7).', B('2y + 6')),
   ('Find k if 3(x + k) − x = 2x + 12.', B('k = 4')), ('Expand and simplify a(b + c) − b(a − c).', B('ac + bc'))],
  [('Why does −2(x − 3) give +6?', '(−2) × (−3) = <b>+6</b>.'), ('Is 2(x + 3) the same as 2x + 3?', '<b>No</b>: 2(x + 3) = 2x + 6.'),
   ('Show that 3(x + 2) − 2(x + 3) = x for every x.', '3x + 6 − 2x − 6 = <b>x</b>.')]),
 'AL4': P('binomial expansion',
  [('Expand (x + 2)(x + 5).', B('x' + S + ' + 7x + 10')), ('Expand (x + 4)(x − 3).', B('x' + S + ' + x − 12')), ('Expand (x − 6)(x − 2).', B('x' + S + ' − 8x + 12')),
   ('Expand (x + 3)' + S + '.', B('x' + S + ' + 6x + 9')), ('Expand (x − 5)' + S + '.', B('x' + S + ' − 10x + 25')), ('Expand (2x + 1)(x + 3).', B('2x' + S + ' + 7x + 3')),
   ('Expand (3x − 2)(x + 4).', B('3x' + S + ' + 10x − 8')), ('Expand (2x + 3)' + S + '.', B('4x' + S + ' + 12x + 9'))],
  [('A square has side x + 4. Write its area expanded.', B('x' + S + ' + 8x + 16')), ('A rectangle is (x + 5) by (x − 2). Write its area expanded.', B('x' + S + ' + 3x − 10')),
   ('Find a and b if (x + a)(x + b) = x' + S + ' + 9x + 20.', B('4 and 5')), ('Show that (x + 1)' + S + ' − (x − 1)' + S + ' = 4x.', '(x' + S + ' + 2x + 1) − (x' + S + ' − 2x + 1) = <b>4x</b>.')],
  [('Why is (x + 3)' + S + ' not x' + S + ' + 9?', 'It is (x + 3)(x + 3): the <b>middle term 6x</b> is missing.'), ('How many products do you find when expanding (a + b)(c + d)?', '<b>Four</b>: every term times every term.'),
   ('Use (100 + 1)' + S + ' to work out 101' + S + '.', '10 000 + 200 + 1 = <b>10 201</b>.')]),
 'AL5': P('algebraic factors',
  [('Find the HCF of 8x and 12x.', B('4x')), ('Find the HCF of 6a' + S + 'b and 9ab' + S + '.', B('3ab')), ('Factorise x' + S + ' + 5x.', B('x(x + 5)')), ('Factorise 7m' + S + ' − 14m.', B('7m(m − 2)')),
   ('Factorise 12ab + 18a.', B('6a(2b + 3)')), ('Factorise 42x − x' + S + '.', B('x(42 − x)')), ('Factorise 2ab' + S + ' + 16ab.', B('2ab(b + 8)')), ('Factorise −5p' + S + ' − 15p.', B('−5p(p + 3)'))],
  [('A rectangle has area 3x' + S + ' + 12x and width 3x. Find its length.', B('x + 4')), ('Factorise 4x<sup>3</sup> + 8x' + S + '.', B('4x' + S + '(x + 2)')),
   ('Factorise 6a' + S + 'b − 9ab' + S + ' + 3ab.', B('3ab(2a − 3b + 1)')), ('Work out 17' + S + ' + 17 × 83 by factorising.', '17(17 + 83) = <b>1 700</b>.')],
  [('Why is x(6x + 9) not fully factorised?', '3 is still common: <b>3x(2x + 3)</b>.'), ('How can you check a factorisation?', '<b>Expand</b> it again.'),
   ('Check that x' + S + ' + x = x(x + 1) when x = 4.', '16 + 4 = 20 and 4 × 5 = <b>20</b>.')]),
 'AL6': P('expanding binomial products',
  [('Expand (x + 3)(x + 6).', B('x' + S + ' + 9x + 18')), ('Expand (x − 4)(x + 7).', B('x' + S + ' + 3x − 28')), ('Expand (x − 5)(x − 3).', B('x' + S + ' − 8x + 15')),
   ('Expand (2x − 1)(x − 6).', B('2x' + S + ' − 13x + 6')), ('Expand (5x − 2)(3x + 7).', B('15x' + S + ' + 29x − 14')), ('Expand (x + 2y)(x + 3y).', B('x' + S + ' + 5xy + 6y' + S)),
   ('Expand (3x + 1)(2x − 5).', B('6x' + S + ' − 13x − 5')), ('Expand (4 − x)(x + 2).', B('−x' + S + ' + 2x + 8'))],
  [('Expand and simplify (x + 2)(x + 3) − x(x + 1).', B('4x + 6')), ('A (2x + 3) by (x + 4) rectangle has an x by x square cut out. Find the area left.', B('x' + S + ' + 11x + 12')),
   ('Find m if (x + m)(x − 2) = x' + S + ' + 3x − 10.', B('m = 5')), ('Expand (x + 1)(x + 2)(x + 3).', B('x<sup>3</sup> + 6x' + S + ' + 11x + 6'))],
  [('Why does (x + a)(x + b) always have the middle term (a + b)x?', 'The two inner products are <b>ax and bx</b>, which add to (a + b)x.'),
   ('How many terms are there in (a + b)(c + d) before collecting like terms?', B('Four')), ('Use (20 + 1)(20 − 1) to work out 21 × 19.', '400 − 1 = <b>399</b>.')]),
 'AL7': P('perfect squares & difference of two squares',
  [('Expand (x + 5)' + S + '.', B('x' + S + ' + 10x + 25')), ('Expand (x − 6)' + S + '.', B('x' + S + ' − 12x + 36')), ('Expand (2x + 3)' + S + '.', B('4x' + S + ' + 12x + 9')),
   ('Expand (3x − 1)' + S + '.', B('9x' + S + ' − 6x + 1')), ('Expand (x + 7)(x − 7).', B('x' + S + ' − 49')), ('Expand (2x − 3)(2x + 3).', B('4x' + S + ' − 9')),
   ('Expand (5 − x)(5 + x).', B('25 − x' + S)), ('Expand (3x − 2y)(3x + 2y).', B('9x' + S + ' − 4y' + S))],
  [('Use the difference of two squares to work out 52 × 48.', '50' + S + ' − 2' + S + ' = <b>2 496</b>.'), ('Use (100 − 1)' + S + ' to work out 99' + S + '.', B('9 801')),
   ('Simplify (x + 3)' + S + ' − (x − 3)' + S + '.', B('12x')), ('A square of side x is cut from a square of side x + 4. Find the area left.', B('8x + 16'))],
  [('Why does (a + b)(a − b) have no middle term?', 'The +ab and −ab <b>cancel</b>.'), ('Is (a + b)' + S + ' = a' + S + ' + b' + S + '?', '<b>No</b>: it misses 2ab (e.g. 3' + S + ' = 9, but 1 + 4 = 5).'),
   ('Explain why (x − 4)' + S + ' = (4 − x)' + S + '.', '4 − x = −(x − 4), and squaring removes the <b>sign</b>.')]),
 'AL8': P('factorising with common factors',
  [('Factorise 12x + 18.', B('6(2x + 3)')), ('Factorise x' + S + ' + 7x.', B('x(x + 7)')), ('Factorise 6x' + S + ' + 9x.', B('3x(2x + 3)')), ('Factorise −8x' + S + ' − 12x.', B('−4x(2x + 3)')),
   ('Factorise 2x' + S + ' + 6x + 10xy.', B('2x(x + 3 + 5y)')), ('Factorise 3(x + y) + x(x + y).', B('(x + y)(3 + x)')), ('Factorise 5(2x − 1) − x(2x − 1).', B('(2x − 1)(5 − x)')),
   ('Factorise 10a' + S + 'b − 15ab' + S + '.', B('5ab(2a − 3b)'))],
  [('Factorise 4(x + 2) + x(x + 2).', B('(x + 2)(4 + x)')), ('Factorise 7x(x − 3) − 2(x − 3).', B('(x − 3)(7x − 2)')),
   ('A rectangle has area x' + S + ' + 9x and one side x. Find its perimeter.', 'Other side x + 9: <b>4x + 18</b>.'), ('Factorise a(b − c) + d(c − b).', B('(b − c)(a − d)'))],
  [('What does “fully factorised” mean?', 'No common factor (number or pronumeral) is left <b>inside</b> the brackets.'), ('Why can a bracket such as (x + y) be a common factor?', 'It acts like a <b>single term</b> appearing in each part.'),
   ('Why does taking out −4x change the signs inside the bracket?', 'Each term is <b>divided by a negative</b>.')]),
 'AL9': P('factorising the difference of two squares',
  [('Factorise x' + S + ' − 4.', B('(x + 2)(x − 2)')), ('Factorise x' + S + ' − 81.', B('(x + 9)(x − 9)')), ('Factorise 9a' + S + ' − 25.', B('(3a + 5)(3a − 5)')), ('Factorise 81x' + S + ' − y' + S + '.', B('(9x + y)(9x − y)')),
   ('Factorise 2x' + S + ' − 18 fully.', B('2(x + 3)(x − 3)')), ('Factorise 3x' + S + ' − 12 fully.', B('3(x + 2)(x − 2)')), ('Factorise 25x' + S + ' − 1.', B('(5x + 1)(5x − 1)')), ('Factorise 1 − 16m' + S + '.', B('(1 + 4m)(1 − 4m)'))],
  [('Use the difference of two squares to work out 37' + S + ' − 33' + S + '.', '70 × 4 = <b>280</b>.'), ('Factorise x<sup>4</sup> − 16 fully.', B('(x' + S + ' + 4)(x + 2)(x − 2)')),
   ('Factorise (x + 1)' + S + ' − 9.', B('(x + 4)(x − 2)')), ('A square of side b is cut from the corner of a square of side a. Write the area left in factorised form.', B('(a + b)(a − b)'))],
  [('Why can x' + S + ' + 4 not be factorised as a difference of two squares?', 'It is a <b>sum</b>, not a difference.'), ('Why take out the common factor first in 2x' + S + ' − 18?', '2(x' + S + ' − 9) shows the <b>perfect squares</b>.'),
   ('Check that 7' + S + ' − 3' + S + ' = (7 − 3)(7 + 3).', '49 − 9 = 40 = 4 × 10 ✓')]),
 'AL10': P('factorising by grouping',
  [('Factorise x' + S + ' + 3x − 2x − 6.', B('(x + 3)(x − 2)')), ('Factorise x' + S + ' + 2x + 3x + 6.', B('(x + 2)(x + 3)')), ('Factorise x' + S + ' + 4x − 5x − 20.', B('(x + 4)(x − 5)')),
   ('Factorise x' + S + ' + 5x + 2x + 10.', B('(x + 5)(x + 2)')), ('Factorise x' + S + ' − 3x + 4x − 12.', B('(x − 3)(x + 4)')), ('Factorise 3x' + S + ' + 6x + x + 2.', B('(x + 2)(3x + 1)')),
   ('Factorise xy + 3x + 2y + 6.', B('(y + 3)(x + 2)')), ('Factorise ab − 4a + 3b − 12.', B('(b − 4)(a + 3)'))],
  [('Factorise 2x' + S + ' + 6x + 5x + 15.', B('(x + 3)(2x + 5)')), ('Factorise ax + ay − bx − by.', B('(x + y)(a − b)')),
   ('Factorise x' + S + ' − 6x + 2x − 12 and check by expanding.', '<b>(x − 6)(x + 2)</b> = x' + S + ' − 4x − 12 ✓'), ('Factorise 6pq + 9p − 4q − 6.', B('(2q + 3)(3p − 2)'))],
  [('Why might you need to reorder the terms before grouping?', 'So that each pair has a common factor and the <b>brackets match</b>.'), ('What must be true after you factorise each pair?', 'The two <b>brackets must be the same</b>.'),
   ('Split x' + S + ' + 7x + 10 into four terms and factorise.', 'x' + S + ' + 5x + 2x + 10 = <b>(x + 5)(x + 2)</b>.')]),
 'AL11': P('factorising quadratic trinomials',
  [('Factorise x' + S + ' + 7x + 10.', B('(x + 2)(x + 5)')), ('Factorise x' + S + ' + 2x − 8.', B('(x + 4)(x − 2)')), ('Factorise x' + S + ' − 7x + 10.', B('(x − 2)(x − 5)')), ('Factorise x' + S + ' + 8x + 15.', B('(x + 3)(x + 5)')),
   ('Factorise x' + S + ' − 5x − 14.', B('(x − 7)(x + 2)')), ('Factorise x' + S + ' − 9x + 20.', B('(x − 4)(x − 5)')), ('Factorise x' + S + ' + x − 12.', B('(x + 4)(x − 3)')), ('Factorise x' + S + ' − 10x + 25.', B('(x − 5)' + S))],
  [('Factorise 2x' + S + ' − 2x − 12 fully.', B('2(x − 3)(x + 2)')), ('Factorise 3x' + S + ' + 12x + 9 fully.', B('3(x + 1)(x + 3)')),
   ('A rectangle has area x' + S + ' + 9x + 20 and one side x + 4. Find the other side.', B('x + 5')), ('Find every integer b for which x' + S + ' + bx + 12 factorises.', B('b = ±7, ±8 or ±13'))],
  [('Explain the “product and sum” rule for x' + S + ' + bx + c.', 'Find two numbers that <b>multiply to c</b> and <b>add to b</b>.'),
   ('Why does x' + S + ' + x + 1 not factorise with integers?', 'No two integers multiply to 1 and <b>add to 1</b>.'), ('If c is negative, what do you know about the two numbers?', 'They have <b>opposite signs</b>.')]),
}

def checks():
    try:
        import sympy as sp
    except ImportError:          # the answer checks need sympy; skip them without it
        return
    x, y, a, b, c, m, p, q, k, n, s, t, d = sp.symbols('x y a b c m p q k n s t d')
    e = sp.expand
    C = [e(3*a + 4*2*a) == 11*a, e(10*m - 6*m/3) == 8*m, e((-3*n)*4 + 5*n) == -7*n, sp.simplify((20*a - 5*a)/(5*a)) == 3, e(6*m/2 + 4*m*3 - m) == 14*m,
         e(6*(x + 2)) == 6*x + 12, e(-2*(2*k - 5)) == -4*k + 10, e(3*(3*a + 4*b + 2)) == 9*a + 12*b + 6, e(8*(5*n - 8)) == 40*n - 64,
         e(x*(x - 6) - 8*(x + 7)) == x**2 - 14*x - 56, e(5*(2*a + 1) - 3*(a - 2)) == 7*a + 11, e(4*(3*y - 2) - 2*(5*y - 7)) == 2*y + 6, e(a*(b + c) - b*(a - c)) == a*c + b*c,
         e((3*x - 2)*(x + 4)) == 3*x**2 + 10*x - 8, e((x + 5)*(x - 2)) == x**2 + 3*x - 10, e((x + 1)**2 - (x - 1)**2) == 4*x,
         e(6*a*(2*b + 3)) == 12*a*b + 18*a, e(3*a*b*(2*a - 3*b + 1)) == 6*a**2*b - 9*a*b**2 + 3*a*b, e(-5*p*(p + 3)) == -5*p**2 - 15*p,
         e((5*x - 2)*(3*x + 7)) == 15*x**2 + 29*x - 14, e((3*x + 1)*(2*x - 5)) == 6*x**2 - 13*x - 5, e((4 - x)*(x + 2)) == -x**2 + 2*x + 8,
         e((x + 2)*(x + 3) - x*(x + 1)) == 4*x + 6, e((2*x + 3)*(x + 4) - x**2) == x**2 + 11*x + 12, e((x + 1)*(x + 2)*(x + 3)) == x**3 + 6*x**2 + 11*x + 6,
         e((x + 3)**2 - (x - 3)**2) == 12*x, e((x + 4)**2 - x**2) == 8*x + 16, 52*48 == 2496, 99**2 == 9801,
         e((x + y)*(3 + x)) == e(3*(x + y) + x*(x + y)), e((2*x - 1)*(5 - x)) == e(5*(2*x - 1) - x*(2*x - 1)), e((b - c)*(a - d)) == e(a*(b - c) + d*(c - b)),
         e(5*a*b*(2*a - 3*b)) == 10*a**2*b - 15*a*b**2, e(2*x*(x + 3 + 5*y)) == 2*x**2 + 6*x + 10*x*y,
         e((x**2 + 4)*(x + 2)*(x - 2)) == x**4 - 16, e((x + 4)*(x - 2)) == e((x + 1)**2 - 9), 37**2 - 33**2 == 280, e((1 + 4*m)*(1 - 4*m)) == 1 - 16*m**2,
         e((x + 3)*(2*x + 5)) == 2*x**2 + 11*x + 15, e((2*q + 3)*(3*p - 2)) == 6*p*q + 9*p - 4*q - 6, e((b - 4)*(a + 3)) == a*b - 4*a + 3*b - 12, e((x + 2)*(3*x + 1)) == 3*x**2 + 7*x + 2,
         e((x - 7)*(x + 2)) == x**2 - 5*x - 14, e(2*(x - 3)*(x + 2)) == 2*x**2 - 2*x - 12, e(3*(x + 1)*(x + 3)) == 3*x**2 + 12*x + 9, e((x + 4)*(x - 3)) == x**2 + x - 12,
         sorted({i + 12 // i for i in (1, 2, 3, 4, 6, 12)} | {-(i + 12 // i) for i in (1, 2, 3, 4, 6, 12)}) == [-13, -8, -7, 7, 8, 13]]
    assert all(C), [i for i, c in enumerate(C) if not c]
checks()
