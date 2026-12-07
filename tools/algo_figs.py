"""Written-algorithm diagrams (SVG) + matching step text for the Year 7 Maths decks.
Used for 1E (short multiplication), 1F (long multiplication) and 1G (short
division) in year7-mathematics/whole-numbers. Paste the svg into a
.graph-card.calc-card with data-steps-for="#<steps id>" added, and the
steps (run each through glue()) into that <ul class="steps tight">, one
<li> per step; numfig.js reveals the marks with the steps. Styling is
svg.algo in deck.css. Self-test: python3 tools/algo_figs.py
mul(a, b) / div(D, v) -> (svg, steps, result). One step = one stage; the diagram's
marks carry data-stage so numfig.js shows them as the steps are revealed.
staged=False: finished working, no reveal (answers, title slides).
whole=N: every mark appears together at stage N."""
CW, RH, CH = 30, 38, 18
PLACE = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands']

class Pic:
    def __init__(self, staged, whole):
        self.el = []; self.staged = staged; self.whole = whole
    def _a(self, stage, hl=None, done=None):
        if not self.staged or stage is None: return ''
        if self.whole: return ' data-stage="%d"' % self.whole
        a = ' data-stage="%d"' % stage
        if hl: a += ' data-hl="%d"' % hl
        if done: a += ' data-done="%d"' % done
        return a
    def _c(self, base, stage):
        return base + (' gstage' if self.staged and stage is not None else '')
    def text(self, x, y, s, kind, stage=None, hl=None, done=None, anchor=None):
        anc = ' text-anchor="start"' if anchor == 'start' else ''
        if done and self.staged and not self.whole:
            self.el.append('<g class="%s"%s><text class="%s" x="%.1f" y="%.1f">%s</text>'
                           '<line class="strike" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/></g>' % (
                self._c('cyg', stage), self._a(stage, done=done), kind, x, y, s, x - 6, y - 1, x + 6, y - 10))
        else:
            self.el.append('<text class="%s"%s%s x="%.1f" y="%.1f">%s</text>' % (
                self._c(kind, stage), self._a(stage, hl), anc, x, y, s))
    def line(self, x1, y1, x2, y2):
        self.el.append('<line class="rule" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x1, y1, x2, y2))
    def path(self, d):
        self.el.append('<path class="rule" d="%s"/>' % d)
    def svg(self, w, h, label, small):
        sc = 0.75 if small else 1
        return ('<svg class="algo%s" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">%s</svg>'
                % (' sm' if small else '', w, h, round(w * sc), round(h * sc), label, ''.join(self.el)))

def mul(a, b, staged=True, whole=None, small=False):
    A, B = str(a), str(b); nb = len(B); total = a * b
    partials = [a * int(B[-1 - k]) * 10 ** k for k in range(nb)]
    W = max(len(A) + 1, len(B) + 1, len(str(total)))
    P = Pic(staged, whole)
    x0 = 8 + CW
    def cx(col): return x0 + (W - col - 0.5) * CW
    y = 4; carry_y = {}
    for k in reversed(range(nb)):
        y += CH; carry_y[k] = y - 3
    y += RH - 10; ya = y
    for i, d in enumerate(reversed(A)): P.text(cx(i), ya, d, 'dg')
    y += RH - 4; yb = y
    P.text(x0 - CW * 0.5, yb, '&times;', 'op')
    for i, d in enumerate(reversed(B)): P.text(cx(i), yb, d, 'dg')
    y += 12; P.line(x0 - CW * 0.9, y, x0 + W * CW, y)
    sum_cy = None
    if nb > 1:
        y += CH; sum_cy = y - 3
    rows_y = []
    for k in range(nb):
        y += RH - 6; rows_y.append(y)
    s = 0; steps = []; carries = {}; res_marks = []
    for k in range(nb):
        bk = int(B[-1 - k]); yr = rows_y[k]; carries[k] = []
        lead = ('<b>%s row</b> (&times; %d): ' % (PLACE[k].capitalize(), bk * 10 ** k)) if nb > 1 else ''
        if k > 0:
            s += 1
            for z in range(k): P.text(cx(z), yr, '0', 'dg', s)
            for c in carries[k - 1]: c['done'] = s
            say = lead + 'we are multiplying by %d, so first write a placeholder <b>0</b> in the ones column' % (bk * 10 ** k)
            say += (', and cross out the old carries.' if carries[k - 1] else '.')
            say += ' Then multiply by %d.' % bk
            steps.append(say)
            lead = ''
        carry = 0
        for i, d in enumerate(reversed(A)):
            ai = int(d); p = bk * ai + carry; s += 1; last = i == len(A) - 1
            say = '%d &times; %d = %d' % (bk, ai, bk * ai)
            if carry: say += ', plus the carried %d makes %d' % (carry, p)
            if last:
                for j, ch in enumerate(reversed(str(p))):
                    res_marks.append(len(P.el)); P.text(cx(k + i + j), yr, ch, 'dg', s)
                say += '. Write <b>%d</b>.' % p; carry = 0
            else:
                res_marks.append(len(P.el)); P.text(cx(k + i), yr, str(p % 10), 'dg', s)
                carry = p // 10
                if carry:
                    carries[k].append(dict(x=cx(k + i + 1), y=carry_y[k], v=carry, stage=s, done=None))
                    say += '. Write <b>%d</b>, carry <b>%d</b> into the %s column.' % (p % 10, carry, PLACE[k + i + 1])
                else:
                    say += '. Write <b>%d</b>.' % (p % 10)
            steps.append(lead + say); lead = ''
    for k in range(nb):
        for c in carries[k]: P.text(c['x'], c['y'], str(c['v']), 'cy', c['stage'], done=c['done'])
    yend = rows_y[-1] + 10
    P.line(x0 - CW * 0.9, yend, x0 + W * CW, yend)
    H = yend + 6
    if nb > 1:
        yt = yend + RH - 8; s += 1
        c = 0; adds = []
        for col in range(len(str(total))):
            colsum = sum((p // 10 ** col) % 10 for p in partials) + c
            c = colsum // 10
            if c and col + 1 < len(str(total)): adds.append((col + 1, c))
        for j, ch in enumerate(reversed(str(total))): P.text(cx(j), yt, ch, 'dg', s)
        for col, v in adds: P.text(cx(col), sum_cy, str(v), 'cy', s)
        rows = ' + '.join(map(str, partials))
        if adds:
            steps.append('Add the rows column by column from the right, carrying %s: %s = <b>%d</b>.' % (
                ' and '.join('<b>%d</b> into the %s' % (v, PLACE[col]) for col, v in adds), rows, total))
        else:
            steps.append('Add the rows column by column from the right: %s = <b>%d</b>.' % (rows, total))
        H = yt + 10
    else:
        s += 1
        steps.append('So %d &times; %d = <b>%d</b>.' % (a, b, total))
        if staged and not whole:
            for i in res_marks:
                P.el[i] = P.el[i].replace('" x=', '" data-hl="%d" x=' % s, 1)
    return P.svg(int(x0 + W * CW + 8), int(H), '%d times %d equals %d' % (a, b, total), small), steps, total

def div(D, v, staged=True, whole=None, small=False):
    Ds, Vs = str(D), str(v); P = Pic(staged, whole)
    xb = 8 + len(Vs) * CW + 10
    def cx(j): return xb + 8 + (j + 0.5) * CW
    yq = RH - 8; ybar = yq + 9; yd = ybar + RH - 8
    for i, ch in enumerate(Vs): P.text(8 + (i + 0.5) * CW, yd, ch, 'dg')
    for j, ch in enumerate(Ds): P.text(cx(j), yd, ch, 'dg')
    xend = cx(len(Ds) - 1) + CW * 0.5 + 4
    # the short-division bracket: ) curving down from the bar
    P.path('M%.1f %.1f Q%.1f %.1f %.1f %.1f' % (xb - 5, ybar, xb + 7, (ybar + yd + 9) / 2, xb - 5, yd + 9))
    P.line(xb - 5, ybar, xend, ybar)
    r = 0; started = False; s = 0; steps = []; qmarks = []
    for j, ch in enumerate(Ds):
        cur = r * 10 + int(ch); q, r2 = divmod(cur, v); s += 1; last = j == len(Ds) - 1
        pre = 'With the carried %d, the number is <b>%d</b>. ' % (r, cur) if r else ''
        if q == 0 and not started and not last:
            say = (pre + '%d &divide; %d: %d doesn&rsquo;t go into %d, so leave the space above empty '
                   'and carry the <b>%d</b> to the next digit.' % (cur, v, v, cur, cur))
        else:
            started = True
            qmarks.append(len(P.el)); P.text(cx(j), yq, str(q), 'dg', s)
            say = pre + '%d &divide; %d = <b>%d</b>' % (cur, v, q)
            if r2: say += ' remainder <b>%d</b>' % r2
            if q: say += ' (%d &times; %d = %d). Write <b>%d</b> above' % (q, v, q * v, q)
            else: say += ' &mdash; %d doesn&rsquo;t go into %d, so write <b>0</b> above' % (v, cur)
            if r2 and not last: say += ' and carry the <b>%d</b> to the next digit' % r2
            say += '.'
        if r2 and not last: P.text(cx(j + 1) - CW * 0.4, yd - 15, str(r2), 'cy', s)
        steps.append(say); r = r2
    s += 1; quo = D // v
    if r:
        P.text(cx(len(Ds) - 1) + CW * 0.75, yq, 'r %d' % r, 'rm', s, anchor='start')
        steps.append('No digits left, so <b>%d</b> is the remainder: %d &divide; %d = <b>%d remainder %d</b>.' % (r, D, v, quo, r))
    else:
        steps.append('Nothing left over: %d &divide; %d = <b>%d</b>.' % (D, v, quo))
    if staged and not whole:
        for i in qmarks: P.el[i] = P.el[i].replace('" x=', '" data-hl="%d" x=' % s, 1)
    w = int(xend + (2.6 * CW if r else 6))
    lab = '%d divided by %d equals %d%s' % (D, v, quo, ' remainder %d' % r if r else '')
    return P.svg(w, int(yd + 14), lab, small), steps, (quo, r)

import re as _re
def glue(t):
    """keep each 'a × b = c' on one line"""
    return _re.sub(r'(\d|</b>) (&divide;|&times;|=|\+) (?=\d|<b>)', r'\1&nbsp;\2&nbsp;', t)

if __name__ == '__main__':
    for a, b in [(247, 6), (614, 14), (318, 24), (45, 7)]:
        svg, st, t = mul(a, b); assert t == a * b
        print(a, '×', b); [print('   ', x) for x in st]
    for D, v in [(37, 3), (195, 7), (642, 6), (2345, 6)]:
        svg, st, (q, r) = div(D, v); assert q * v + r == D
        print(D, '÷', v); [print('   ', x) for x in st]
