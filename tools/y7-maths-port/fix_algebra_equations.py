"""one-off fixes to the ported Algebra/Equations decks: glued h1 words, 9G question labels"""
import re, glob, sys
root = sys.argv[1]
H1 = {'4A': 'Introduction to Algebra', '4B': 'Substituting &amp; Evaluating', '4C': 'Equivalent Expressions',
      '4E': 'Multiplying &amp; Dividing Expressions', 'AL1': 'Simplify Algebraic Expressions',
      'AL2': 'Factorising with Numeric Factors', '9B': 'Solving Equations by Inspection',
      '9D': 'Solving Equations Algebraically', '9H': 'Using Equations to Solve Problems'}
pat = re.compile(r'(<span class="lbl">Using <span class="var">\w</span>)<p><b>(=.*?find)</span>')
for f in glob.glob(root + '/year7-mathematics/algebra/*_Slides.html') + glob.glob(root + '/year7-mathematics/equations/*_Slides.html'):
    code = f.replace('\\', '/').split('/')[-1].split('_')[0]
    s = open(f, encoding='utf-8').read(); o = s
    if code in H1: s = re.sub(r'<h1>(?!🎯)[^<]*</h1>', '<h1>%s</h1>' % H1[code], s, count=1)
    s = pat.sub(r'\1 \2</span>', s)
    if s != o: open(f, 'w', encoding='utf-8', newline='').write(s); print('fixed', code)
GLUE = {'Introductionto': 'Introduction to', 'Substituting&amp; ': 'Substituting &amp; ', 'EquivalentExpressions': 'Equivalent Expressions',
        '&amp;Dividing': '&amp; Dividing', 'SimplifyAlgebraic': 'Simplify Algebraic', 'Factorisingwith': 'Factorising with',
        'Equationsby': 'Equations by', 'EquationsAlgebraically': 'Equations Algebraically', 'Equationsto': 'Equations to'}
for u in ('algebra', 'equations'):
    f = root + '/year7-mathematics/%s/index.html' % u
    s = open(f, encoding='utf-8').read(); o = s
    for a, b in GLUE.items(): s = s.replace(a, b)
    if s != o: open(f, 'w', encoding='utf-8', newline='').write(s); print('fixed index', u)
# MathJax cannot typeset across tags: \(\dfrac{8<span class="var">ab</span>}{12<span class="var">b}\)</span> -> plain TeX
MATH = re.compile(r'\\\((.*?)\\\)', re.S)
for f in glob.glob(root + '/year7-mathematics/algebra/*.html') + glob.glob(root + '/year7-mathematics/equations/*.html'):
    s = open(f, encoding='utf-8').read(); out = []; i = 0; changed = 0
    for m in MATH.finditer(s):
        if m.start() < i or '<' not in m.group(1): continue
        inner = m.group(1); extra = inner.count('<span') - inner.count('</span>')
        out.append(s[i:m.start()]); out.append(r'\(' + re.sub(r'<[^>]+>', '', inner) + r'\)'); i = m.end()
        for _ in range(max(0, extra)):
            j = s.index('</span>', i); out.append(s[i:j]); i = j + len('</span>')
        changed += 1
    if changed:
        out.append(s[i:]); open(f, 'w', encoding='utf-8', newline='').write(''.join(out)); print('math', f.split('/')[-1][:12], changed)
# 9D: 7 + 4a = 23 is undone by - 7 then divide by 4 (the source said "then x 4")
f = glob.glob(root + '/year7-mathematics/equations/9D_*_Slides.html')[0]
s = open(f, encoding='utf-8').read()
if 'then &times; 4.' in s: open(f, 'w', encoding='utf-8', newline='').write(s.replace('then &times; 4.', 'then &divide; 4.')); print('fixed 9D step')
