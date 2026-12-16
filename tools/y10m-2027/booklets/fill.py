"""Page filling for the 10 Methods 2027 lesson booklets (after the Year 7 fill.py).

Every writing box logs its page to <job>.abp. This measures the empty space at
the foot of each page of the built PDF, shares it among that page's boxes and
writes <job>.abx (\\abset{id}{extra}); a round that moves any box to another
page is undone and that page grows less next time.

    python3 fill.py <job> [--budget SECONDS]     (run in the booklet folder)

It is resumable: state is kept in <job>.fillstate.json, and each call works
for at most --budget seconds (default 140) so it fits a short shell session.
Call it again until it prints DONE. Needs xelatex, pdftoppm and Pillow.
"""
import subprocess, os, re, sys, json, time, tempfile, shutil
from PIL import Image

BASE = sys.argv[1]
BUDGET = float(sys.argv[sys.argv.index('--budget') + 1]) if '--budget' in sys.argv else 140
STATE = BASE + '.fillstate.json'
DPI = 100
TEXT_BOTTOM_MM = 279.0   # A4 297 mm minus the 18 mm bottom margin
TOP_SKIP_MM = 20.0
KEEP_MM = 7.0
ROUNDS = 6
T0 = time.time()

def build(passes=1):
    for _ in range(passes):
        r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', BASE + '.tex'],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode:
            sys.exit('xelatex failed, see ' + BASE + '.log')

def read_abp():
    boxes = {}
    for line in open(BASE + '.abp'):
        f = line.split()
        if len(f) >= 3:
            boxes[f[0]] = int(f[2])
    return boxes

def free_space():
    # page images go to a scratch folder outside the repo (and are deleted there)
    tmpd = tempfile.mkdtemp(prefix='fill_')
    subprocess.run(['pdftoppm', '-r', str(DPI), '-gray', BASE + '.pdf', os.path.join(tmpd, 'p')], check=True)
    out = {}
    for fn in sorted(os.listdir(tmpd)):
        m = re.match(r'p-(\d+)\.pgm$', fn)
        if not m:
            continue
        fn = os.path.join(tmpd, fn)
        im = Image.open(fn); w, h = im.size; px = im.load()
        mm = 297.0 / h
        lo, hi = int(TOP_SKIP_MM / mm), int(TEXT_BOTTOM_MM / mm)
        bottom = lo
        for y in range(hi, lo, -1):
            if any(px[x, y] < 245 for x in range(int(w * 0.08), int(w * 0.92), 2)):
                bottom = y; break
        out[str(int(m.group(1)))] = TEXT_BOTTOM_MM - bottom * mm
    shutil.rmtree(tmpd, ignore_errors=True)
    return out

def write_abx(extra):
    with open(BASE + '.abx', 'w') as f:
        for i in sorted(extra, key=int):
            if extra[i] > 0.005:
                f.write('\\abset{%s}{%.2fcm}\n' % (i, extra[i]))

def save(st): json.dump(st, open(STATE, 'w'))

def main():
    st = json.load(open(STATE)) if os.path.exists(STATE) else {}
    if st.get('ref'):
        pass
    else:
        open(BASE + '.abx', 'w').close()
        build(2)
        st = {'ref': read_abp(), 'npages': len(free_space()), 'extra': {}, 'good': {}, 'damp': {}, 'round': 0, 'done': False}
        save(st)
    while not st['done'] and st['round'] < ROUNDS:
        if time.time() - T0 > BUDGET:
            print('paused after round %d: run again' % st['round']); return
        ref, extra, damp = st['ref'], st['extra'], st['damp']
        free = free_space()
        grew = False
        for p, fr in free.items():
            ids = [i for i, pg in ref.items() if str(pg) == p]
            if not ids or fr - KEEP_MM < 3.0:
                continue
            share = (fr - KEEP_MM) / 10.0 * damp.get(p, 0.92) / len(ids)
            for i in ids:
                extra[i] = extra.get(i, 0) + share
            grew = True
        if not grew:
            st['done'] = True; break
        # build; any page whose boxes moved goes back to its last good sizes
        # (and grows less next time) while every other page keeps its growth
        for attempt in range(5):
            write_abx(extra); build(1)
            now = read_abp(); n = len(free_space())
            moved = {str(ref[i]) for i in ref if now.get(i) != ref[i]}
            if not moved and n == st['npages']:
                break
            print('  pages %s moved a box: holding them back' % sorted(moved, key=int)[:8])
            first = min(int(p) for p in moved) if moved else 0
            for i in ref:
                if moved and int(ref[i]) == first or not moved:
                    extra[i] = st['good'].get(i, 0)
            for p in (moved and [str(first)] or free):
                damp[p] = damp.get(p, 0.92) * 0.5
        else:
            extra = dict(st['good'])
            write_abx(extra); build(1)
        st['extra'] = extra
        st['good'] = dict(extra)
        st['round'] += 1
        save(st)
        print('round', st['round'], 'free after:', {p: round(v) for p, v in free_space().items() if v > 12})
    write_abx(st['good']); build(2)
    final = read_abp()
    bad = [i for i in st['ref'] if final.get(i) != st['ref'][i]]
    if bad:
        sys.exit('boxes moved page: %s' % bad[:10])
    st['done'] = True; save(st)
    print('DONE: %d pages, boxes on the same pages as before' % st['npages'])

main()
