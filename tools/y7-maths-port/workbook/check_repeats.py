#!/usr/bin/env python3
"""Flag review questions that may repeat something on the slides.

  python3 tools/y7-maths-port/workbook/check_repeats.py [--questions NAME]   (from the repo root)

For every question in review_questions.py (unit reviews) and cat_review.py
(CAT review) it lists slide text blocks, in any Year 7 maths deck, that contain
all of the question's numbers (10 and over; all numbers if it has none that
big). Single-number matches are only reported from the question's own lesson.
Most hits are coincidences (a 12 is a 12); read each one and change the
question only when the slide really asks the same thing.
"""
import re, sys, glob, importlib.util
from bs4 import BeautifulSoup
import os
ROOT=sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('--') else '.'
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
def norm(t):
    t=re.sub(r'\\textsuperscript\{(\d+)\}',r'^\1',t)
    t=t.replace('\\,','').replace('\\;',' ').replace('$','')
    t=re.sub(r'\\[a-zA-Z]+',' ',t)
    t=re.sub(r'(?<=\d)[ \u2009\u202f\u00a0,](?=\d{3}\b)','',t)
    return t
def nums(t): return re.findall(r'\d+',norm(t))
blocks={}
for f in sorted(glob.glob(ROOT+'/year7-mathematics/*/*_Slides.html')):
    code=f.split('/')[-1].split('_')[0]
    s=BeautifulSoup(open(f,encoding='utf-8'),'html.parser')
    for sc in s(['script','style']): sc.decompose()
    bl=[]
    for el in s.select('li, p, td, .q, .a, h2, h3, figcaption, .hopt, [data-terms], [data-n]'):
        txt=el.get_text(' ')+' '+' '.join(str(v) for k,v in el.attrs.items() if k.startswith('data-'))
        bl.append((el.name, ' '.join(txt.split())))
    blocks[code]=bl
if '--questions' in sys.argv:          # a later book: questions_NAME.py holds all three
    _q = __import__('questions_' + sys.argv[sys.argv.index('--questions') + 1])
    EXIT, HINGE, QUESTIONS = _q.EXIT, _q.HINGE, _q.QUESTIONS
else:
    from review_questions import EXIT, HINGE
    from cat_review import QUESTIONS
Q={}
for k,v in EXIT.items(): Q['review '+k]=list(v)+[(HINGE[k][0],'')]
for k,v in QUESTIONS.items(): Q['CAT '+k]=list(v)
for code,qs in Q.items():
    for i,item in enumerate(qs,1):
        q=item[0]
        ns=[n for n in nums(q)]
        big=[n for n in ns if int(n)>=10] or ns
        if not big: continue
        hits=[]
        for c,bl in blocks.items():
            for nm,t in bl:
                tn=nums(t)
                if all(tn.count(n)>=big.count(n) for n in set(big)):
                    if len(big)>=2 or c==code.split()[-1]: hits.append((c,t[:110]))
        if hits:
            print(f'{code}.{i}: {norm(q)[:90]}  nums={big}')
            seen=set()
            for h in hits:
                if h in seen: continue
                seen.add(h); print('     ',h[0],'|',h[1])
                if len(seen)>=3: break
