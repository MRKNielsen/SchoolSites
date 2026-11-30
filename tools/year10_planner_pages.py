"""Fill the booklet-page placeholders in each unit's planner-data.json from the
built booklet's .aux labels (sec/read/vocab/kq/know/wex/prac:N), so the planner
links straight to the right PDF page. Re-run after every booklet rebuild: it
rewrites the booklet lines from scratch, so stale numbers can't survive.

Usage: python3 tools/year10_planner_pages.py   then   node tools/build-planners.js
Needs each booklet's .aux, so build the booklets first (fill.py leaves it in booklet/)."""
import json, re, sys, os

REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'year10-algorithmics')
UNITS = [('secure-systems', 'Secure_Systems_Booklet_Yr10'), ('thinking-machines', 'Thinking_Machines_Booklet_Yr10'),
         ('first-programs', 'First_Programs_Booklet_Yr10'), ('data-structures', 'Data_Structures_Booklet_Yr10'),
         ('searching-sorting', 'Searching_Sorting_Booklet_Yr10'), ('networks-graphs', 'Networks_Graphs_Booklet_Yr10')]

def link(pdf, a, b=None):
    if b is None or b <= a:
        return f'[p. {a}]({pdf}#page={a})'
    return f'[pp. {a}–{b}]({pdf}#page={a})'

for unum, (slug, job) in enumerate(UNITS, 1):
    aux = open(f'{REPO}/{slug}/booklet/{job}.aux').read()
    lab = {m.group(1): int(m.group(2)) for m in re.finditer(r'\\newlabel\{([a-z]+:[0-9a-z]+)\}\{\{[^}]*\}\{(\d+)\}', aux)}
    tex = open(f'{REPO}/{slug}/booklet/{job}.tex').read()
    body = tex[tex.index(r'\begin{document}'):]
    chunks = re.split(r'\\sectiondiv\{', body)[1:]          # one per lesson
    pdf = f'booklet/{job}.pdf'
    path = f'{REPO}/{slug}/planner-data.json'
    d = json.load(open(path))
    changed = 0
    for L in d['lessons']:
        if not L['n'].isdigit():
            continue
        n = int(L['n'])
        if f'sec:{n}' not in lab:
            continue
        nxt = lab.get(f'sec:{n+1}', lab.get('sec:glossary'))
        prac = chunks[n - 1][chunks[n - 1].index(r'\label{prac:'):]
        t = len(re.findall(r'\\task\b', prac)); x = len(re.findall(r'\\exttask\b', prac))
        tasks = (f'Task {n}.1' if t == 1 else f'Tasks {n}.1–{n}.{t}') + (f' and Stretch {n}.{t+1}' if x else '')
        parts = []
        if f'read:{n}' not in lab:
            parts.append('key vocabulary ' + link(pdf, lab[f'vocab:{n}']))
        parts += ['key knowledge ' + link(pdf, lab[f'know:{n}']),
                  'I do and We do ' + link(pdf, lab[f'wex:{n}']),
                  f'practice {tasks} ' + link(pdf, lab[f'prac:{n}'], nxt - 1)]
        new = []
        for g in L['guided']:
            old = g
            if re.match(rf'Unit {unum} booklet, Lesson {n}\b', g):
                g = f'Unit {unum} booklet, Lesson {n} — ' + ', '.join(parts)
            elif f'read:{n}' in lab and g.startswith('**') and ' — ' in g and ('Pre-reading' in g or 'read in class' in g):
                g = g[:g.rindex(' — ')] + ' — ' + link(pdf, lab[f'read:{n}'], lab[f'know:{n}'] - 1)
            changed += g != old
            new.append(g)
        L['guided'] = new
    open(path, 'w').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')   # same layout as build-planners' source
    left = sum(g.count('{{PH:pages}}') + g.count('{{PH:booklet pages}}') for L in d['lessons'] for g in L['guided'])
    print(f'{slug}: {changed} lines linked, {left} page placeholders left')
