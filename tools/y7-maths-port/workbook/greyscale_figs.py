"""Greyscale copies of the figures a black-and-white (--bw) workbook uses.

    cd year7-mathematics/booklet
    python3 ../../tools/y7-maths-port/workbook/greyscale_figs.py Whole_Numbers_Number_Patterns_Workbook_Yr7.tex

Every figs/bw/NAME.png the .tex asks for is made from figs/NAME.png (the
colour export from export_figs.py), so rerun this after re-exporting figures.
Transparency is kept.
"""
import sys, os, re
from PIL import Image

tex = sys.argv[1]
here = os.path.dirname(os.path.abspath(tex))
names = sorted(set(re.findall(r'figs/bw/([^}/]+\.png)', open(tex, encoding='utf-8').read())))
os.makedirs(os.path.join(here, 'figs', 'bw'), exist_ok=True)
for n in names:
    im = Image.open(os.path.join(here, 'figs', n)).convert('RGBA')
    Image.merge('LA', (im.convert('L'), im.getchannel('A'))).save(os.path.join(here, 'figs', 'bw', n))
print('greyscale:', len(names), 'figures -> figs/bw/')
