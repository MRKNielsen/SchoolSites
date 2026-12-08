# Writes year7-mathematics/workbook.html (page numbers read from the built PDF's contents)
# and, on first run only, the workbook cards. Run from year7-mathematics/ after a rebuild:
#   cd year7-mathematics && python3 ../tools/y7-maths-port/workbook/build_workbook_page.py
# The card insertions assert they are new: once the cards exist, keep only the page write.
import re, glob, os, subprocess
head=open('index.html',encoding='utf-8').read()
head=head[:head.index('<body')].replace('<title>Mathematics · Year 7 · Class Materials</title>','<title>Whole Numbers &amp; Number Patterns workbook · Year 7 Mathematics</title>')
assert 'workbook ·' in head
PDF='booklet/Whole_Numbers_Number_Patterns_Workbook_Yr7.pdf'
wn=[('1C','whole-numbers/1C_Adding_and_Subtracting_Positive_Integers_Slides.html','Adding &amp; subtracting positive integers'),('1D','whole-numbers/1D_Algorithms_for_Adding_and_Subtracting_Slides.html','Algorithms for adding &amp; subtracting'),('1E','whole-numbers/1E_Multiplying_Small_Positive_Integers_Slides.html','Multiplying small positive integers'),('1F','whole-numbers/1F_Multiplying_Large_Positive_Integers_Slides.html','Multiplying large positive integers'),('1G','whole-numbers/1G_Dividing_Positive_Integers_Slides.html','Dividing positive integers'),('1H','whole-numbers/1H_Estimating_and_Rounding_Positive_Integers_Slides.html','Estimating &amp; rounding'),('1I','whole-numbers/1I_Order_of_Operations_with_Positive_Integers_Slides.html','Order of operations')]
np=[]
for f in sorted(glob.glob('number-patterns/2*_Slides.html')):
  t=re.search(r'<h1>(.*?)</h1>',open(f,encoding='utf-8').read()).group(1)
  np.append((os.path.basename(f)[:2],f,t))
PAGES=re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',PDF],capture_output=True,text=True).stdout).group(1)
txt=subprocess.run(['pdftotext','-f','2','-l','2','-layout',PDF,'-'],capture_output=True,text=True).stdout
toc={}
for m in re.finditer(r'Lesson \d+\s*\S\s*(\w\w)\b.*?(\d+)\s*$',txt,re.M): toc[m.group(1)]=m.group(2)
for name in ('Whole Numbers review','Number Patterns review','CAT review'):
  toc[name]=re.search(re.escape(name)+r'[\s.]*(\d+)',txt).group(1)
print(toc)
assert len(toc)==20
def strip(items):
  return '\n'.join(f'  <a class="ws-link" href="{h}"><span class="wl-num">{c}</span><span class="wl-title">{t}</span><span class="wl-marks">p.&nbsp;{toc[c]}</span></a>' for c,h,t in items)
page=head+f'''<body class="course-page theme-maths workbook wb-maths">

<a class="backlink" href="./">&#8592; Year 7 Mathematics</a>

<header>
  <div class="unit-tag">Student workbook</div>
  <h1>Whole Numbers &amp; Number Patterns</h1>
  <p class="sub">One workbook for Chapters 1 and 2, written from the lesson slides &mdash; the same questions, numbers and worked examples the class sees on the board.</p>
  <div class="meta-row">
    <span>17 lessons</span>
    <span>&middot;</span>
    <span>{PAGES} pages, A4</span>
    <span>&middot;</span>
    <span>Two unit reviews + a CAT review</span>
  </div>
</header>

<h2 class="section-head">The workbook</h2>
<p class="section-sub">Every lesson has seven parts: numeracy practice, warm-up, lesson intentions, the key idea, I&nbsp;Do worked examples each followed by We&nbsp;Do questions with working space, problem-solving questions, and the textbook questions. Print double-sided for students to write into.</p>

<div class="pdf-frame">
  <object data="{PDF}" type="application/pdf">
    <div class="pdf-fallback">
      <strong>This browser won&rsquo;t display the PDF inline.</strong>
      <p>Most phones and tablets can&rsquo;t embed a PDF &mdash; open or download it instead.</p>
      <a class="pdf-btn" href="{PDF}">Open the workbook &rarr;</a>
    </div>
  </object>
</div>

<div class="pdf-actions">
  <a class="pdf-btn" href="{PDF}" target="_blank" rel="noopener">Open in a new tab &#8599;</a>
  <a class="pdf-btn" href="{PDF}" download>Download PDF</a>
</div>

<h2 class="section-head">Whole Numbers &middot; Chapter 1</h2>
<p class="section-sub">Each lesson&rsquo;s slides, and the page it starts on in the workbook. The unit review is on page {toc['Whole Numbers review']}.</p>

<div class="ws-strip">
{strip(wn)}
</div>

<h2 class="section-head">Number Patterns &middot; Chapter 2</h2>
<p class="section-sub">The unit review is on page {toc['Number Patterns review']}, and the CAT review of both units on page {toc['CAT review']}.</p>

<div class="ws-strip">
{strip(np)}
</div>

<footer>Year 7 &middot; Mathematics &middot; Northcote High School</footer>

</body>
</html>
'''
open('workbook.html','w',encoding='utf-8',newline='\n').write(page)
s=open('index.html',encoding='utf-8').read()
if 'href="workbook.html"' in s: s = None
o='''<div class="deck-grid">

  <a class="deck-card feature" href="whole-numbers/">'''
if s is not None:
 assert s.count(o)==1
 s=s.replace(o,'''<div class="deck-grid">

  <a class="deck-card feature" href="workbook.html">
    <div class="fi">&#128210;</div>
    <div class="fbody">
      <div class="dc-title">Student workbook &mdash; Whole Numbers &amp; Number Patterns</div>
      <div class="dc-desc">A4 workbook for Chapters 1 and 2, with unit reviews and a CAT review (PDF)</div>
    </div>
    <div class="dc-kind">PDF</div>
  </a>

  <a class="deck-card feature" href="whole-numbers/">''')
 open('index.html','w',encoding='utf-8',newline='\n').write(s)
for u in ('whole-numbers','number-patterns'):
  p=u+'/index.html'; s=open(p,encoding='utf-8').read()
  if '../workbook.html' in s: continue
  o='<h2 class="section-head">Lessons</h2>'
  assert s.count(o)==1
  s=s.replace(o,'''<h2 class="section-head">Workbook</h2>
<p class="section-sub">Every lesson in this unit is in the student workbook, with working space for each question.</p>

<div class="deck-grid">
  <a class="deck-card feature" href="../workbook.html">
    <div class="fi">&#128210;</div>
    <div class="fbody">
      <div class="dc-title">Student workbook (PDF)</div>
      <div class="dc-desc">Whole Numbers &amp; Number Patterns &mdash; lessons, unit reviews and a CAT review</div>
    </div>
    <div class="dc-kind">PDF</div>
  </a>
</div>

'''+o)
  open(p,'w',encoding='utf-8',newline='\n').write(s)
print('done')
