"""one-off fixes to the ported Directed Numbers decks (run after every re-port):
6EF's h1 still carried its code; the above-level title slides were copied
from Whole Numbers' and say so."""
import glob, sys
root = sys.argv[1] + '/year7-mathematics/directed-numbers/'
for f in glob.glob(root + '*_Slides.html'):
    s = open(f, encoding='utf-8').read(); o = s
    s = s.replace('<h1>6E / 6F &middot; Order of Operations', '<h1>Order of Operations')
    s = s.replace('class="eyebrow">Year 7 Whole Numbers &middot; <b>Chapter AL', 'class="eyebrow">Year 7 Directed Numbers &middot; <b>Above level AL')
    if s != o: open(f, 'w', encoding='utf-8', newline='\n').write(s); print('fixed', f.split('/')[-1])
