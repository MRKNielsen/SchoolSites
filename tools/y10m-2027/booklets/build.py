"""Build one or more 10 Methods 2027 lesson booklets.

    python3 tools/y10m-2027/booklets/build.py 1 [2 ...]      # tex, answers, unfilled pdf, json
    (cd year10-mathematics/10methods-2027/booklet && python3 ../../../tools/y10m-2027/booklets/fill.py <stem>)
                                                             # grow the boxes; repeat until it prints DONE
    python3 tools/y10m-2027/booklets/build.py 1 --meta       # refresh the json page numbers only
Unit sources live in tools/y10m-2027/booklets/src/uN.py (gitignored: they hold the answers).
"""
import sys, os, re, json, subprocess, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
OUT = os.path.join(ROOT, 'year10-mathematics', '10methods-2027', 'booklet')
LESSONS = json.load(open(os.path.join(HERE, '..', 'lessons.json'), encoding='utf8'))
sys.path.insert(0, HERE)
import engine

def load(n):
    spec = importlib.util.spec_from_file_location('u%d' % n, os.path.join(HERE, 'src', 'u%d.py' % n))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.U

def xelatex(job, passes=2):
    for _ in range(passes):
        r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', job + '.tex'], cwd=OUT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode:
            log = open(os.path.join(OUT, job + '.log'), encoding='latin-1').read()
            i = log.find('\n!')
            sys.exit('xelatex failed for %s:\n%s' % (job, log[i:i+1500]))

def main():
    fast = '--fast' in sys.argv
    for n in [int(a) for a in sys.argv[1:] if a.isdigit()]:
        u = load(n)
        miss = engine.check(u)
        if miss: sys.exit('Unit %d: parts with no answer: %s' % (n, ', '.join(miss)))
        if '--meta' not in sys.argv:
            open(os.path.join(OUT, u.stem + '.tex'), 'w', encoding='utf8').write(engine.booklet_tex(u))
            open(os.path.join(OUT, u.stem + '_Answers.tex'), 'w', encoding='utf8').write(engine.answers_tex(u))
        state = os.path.join(OUT, u.stem + '.fillstate.json')
        if '--meta' not in sys.argv:
            open(state, 'w').write('{}')                              # reset page filling
            open(os.path.join(OUT, u.stem + '.abx'), 'w').close()
            xelatex(u.stem)
            xelatex(u.stem + '_Answers', 1)
        aux = open(os.path.join(OUT, u.stem + '.aux'), encoding='utf8').read()
        pages = dict((int(a), int(b)) for a, b in re.findall(r'\\newlabel\{les:(\d+)\}\{\{[^}]*\}\{(\d+)\}', aux))
        meta = {'lessons': []}
        for i, l in enumerate(u.lessons):
            slide = LESSONS[u.deck][l.n - 1]['slide'] if (l.kind == 'lesson' and isinstance(l.n, int)) else None
            meta['lessons'].append({'code': l.code if l.kind != 'adv' else 'Adv %s' % l.n, 'title': l.title, 'page': pages.get(i), 'slide': slide})
        json.dump(meta, open(os.path.join(OUT, u.stem + '.json'), 'w', encoding='utf8'), indent=1, ensure_ascii=False)
        for ext in ('aux', 'log', 'abp', 'out'):
            for j in (u.stem, u.stem + '_Answers'):
                if ext != 'abp' or j == u.stem:
                    pass
        print('Unit %d built: %s' % (n, u.stem))

main()
