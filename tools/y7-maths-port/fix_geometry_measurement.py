"""one-off fixes to the ported Geometry and Measurement decks (run after every re-port)"""
import glob, sys
root = sys.argv[1] + '/year7-mathematics/'
FIX = {
    'measurement/10IJ_': [('<span class="pill">Lesson 9 of 10</span>', '<span class="pill">Lessons 9 &amp; 10 of 10</span>')],
}
for pre, reps in FIX.items():
    for f in glob.glob(root + pre + '*_Slides.html'):
        s = open(f, encoding='utf-8').read(); o = s
        for a, b in reps: s = s.replace(a, b)
        if s != o: open(f, 'w', encoding='utf-8', newline='\n').write(s); print('fixed', f.split('/')[-1])
