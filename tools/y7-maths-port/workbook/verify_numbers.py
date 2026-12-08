"""Every number the workbook takes from the slides must appear in the teacher PDF.
Per lesson: numbers from every slide but the title, the hinge and the exit
ticket (the reviews have their own new questions), minus figure text, buttons
and teacher notes, searched in that lesson's pages."""
import re, sys, glob, subprocess
from bs4 import BeautifulSoup
pdf = sys.argv[1]; decks = sys.argv[2:]
n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
pages = [subprocess.run(['pdftotext', '-layout', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True).stdout for p in range(1, n + 1)]
squash = lambda t: re.sub(r'[\s   ,]', '', t)
reviews = squash(''.join(p for p in pages if 'review' in p.split('\n')[0]))
bad = 0
for d in decks:
    soup = BeautifulSoup(open(d, encoding='utf-8').read(), 'html.parser')
    code = re.search(r'/(\w+?)_', d).group(1)
    for x in soup.select('svg, button, details, .eyebrow, script, .start-hint, .keyhint, .chrome, .lessontag, .slidemenu, .homebtn'):
        x.decompose()
    S = soup.select('main > section')
    mine = squash(''.join(p for p in pages if (' · %s' % code) in p.split('\n')[0] or ('Lesson' in p.split('\n')[0] and code in p.split('\n')[0])))
    missing = []
    for si in range(1, len(S)):
        if si in (len(S) - 5, len(S) - 1): continue     # hinge, exit ticket
        for sup in S[si].find_all('sup'):
            sup.replace_with(sup.get_text())
        txt = S[si].get_text(' ')
        for num in re.findall(r'\d[\d   ]*\d|\d', txt):
            k = squash(num)
            if k not in mine:
                missing.append((si + 1, num))
    bad += len(missing)
    print(code, 'OK' if not missing else 'MISSING %s' % missing[:8])
print('total missing', bad)
