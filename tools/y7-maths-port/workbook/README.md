# Year 7 Maths student workbook

`year7-mathematics/booklet/Whole_Numbers_Number_Patterns_Workbook_Yr7.tex` is
**generated** from the lesson decks on the site, so the book says exactly what
the slides say: every question, number, worked example and answer. Never edit
the `.tex`; change the deck (or `workbook_preamble.tex`) and rebuild.

Per lesson, in order: 1 Numeracy practice (slide 2) · 2 Warm-up (slide 4) ·
3 Lesson intentions (slide 3) · 4 Key idea (slide 12, the summary) · 5 each
I Do pair (slides 5–8: the worked example in full, then the We Do questions
with working space) · 6 Problem solving (slide 10, the You Do questions, with
working space) · 7 You Do (slide 11: the textbook exercise, its start page and the Mild/Medium/Spicy table). After each unit a two-page
review (three exit-ticket questions and one hinge question per lesson); at the
end a CAT review of both units.

**The reviews are the parts not taken from the slides.** Students have already
done the slides' exit tickets, hinge questions and You Do questions in class,
so the reviews use new questions on the same skills:

- unit reviews — `review_questions.py` (`EXIT`, `HINGE`)
- CAT review — `cat_review.py` (three problem-solving questions per lesson)

Each file works out every answer's key value again in its `CHECKS`; importing
it asserts them, so a wrong answer stops the build. Edit questions there, and
add a check for any new answer. Then run
`python3 tools/y7-maths-port/workbook/check_repeats.py` from the repo root: it
lists slide text that holds the same numbers as a review question. Most hits
are coincidences; change a question only when a slide really asks the same
thing (Dec 2026: every review question was checked this way).

## Rebuild

```bash
# 1. figures: the decks' own drawings, fully built (needs Python Playwright)
python3 tools/y7-maths-port/workbook/export_figs.py . year7-mathematics/booklet/figs <decks…>
# 2. the .tex (decks in lesson order; one "Unit|Chapter n|deck,deck,…" per unit)
cd year7-mathematics/booklet
python3 ../../tools/y7-maths-port/workbook/build_workbook.py Whole_Numbers_Number_Patterns_Workbook_Yr7.tex figs --wedo-space 0.5 --ps-space 0.5 \
  "Whole Numbers|Chapter 1|../whole-numbers/1C_…html,…" "Number Patterns|Chapter 2|../number-patterns/2A_…html,…"
# 3. xelatex three times for each copy, from a scratch copy of booklet/
xelatex Whole_Numbers_Number_Patterns_Workbook_Yr7.tex          # ×3
xelatex Whole_Numbers_Number_Patterns_Workbook_Yr7_Teacher.tex  # ×3 (gitignored)
# 4. check every number on the slides is in the book
python3 ../../tools/y7-maths-port/workbook/verify_numbers.py Whole_Numbers_Number_Patterns_Workbook_Yr7_Teacher.pdf <decks…>
# 5. refresh the page numbers on year7-mathematics/workbook.html
cd .. && python3 ../tools/y7-maths-port/workbook/build_workbook_page.py
```

`--wedo-space 0.5` halves the We Do working space in this book only (George, 10 Dec
2026: 3.1 → 1.55 cm, 5.6 → 2.8 cm where the answer is a column algorithm; the
teacher copy shrinks those answer figures to fit). 127 → 108 pages. `--ps-space 0.5` does the
same for the problem-solving boxes (3.6 → 1.8 cm); each lesson starts on a new
page, so the page count stays at 108.

`verify_numbers.py` reports 9 numbers as missing: they are drawn inside figures
(1D's column sum, the 2I/2J tables), which are images. Anything else it reports
is real.

The figures are numbered per deck in document order (`1G-f3.png` = the third
figure on 1G's pair slides), and the generator meets them in the same order —
re-export them whenever a deck's I Do / We Do figures change.

**TeX Live versions differ.** The committed PDF was built on TeX Live 2023
(127 pages). An older TeX Live (2022) can set a few pages tighter; the
content is identical. If you rebuild on a different TeX Live, redo step 5.
Worked examples are unbreakable boxes so neither version splits one.

**Teacher copy** (`…_Teacher.tex` / `.pdf`): a two-line wrapper that defines
`\teacheranswers` and `\input`s the student file, so every `\ans{}` prints in
red in the space a student writes in, on the same page. Gitignored — share it
with staff directly; never commit or link it.

## Textbook pages

Slide 11 of every lesson gives the page its exercise starts on (lede and box
label), and the workbook's You Do part copies it. The pages are the printed
page numbers of *Essential Mathematics for the Victorian Curriculum 7*, 3rd
edition (the chapter PDFs in George's `Textbook chapters` folder): 1C 17 ·
1D 22 · 1E 28 · 1F 33 · 1G 38 · 1H 45 · 1I 49 · 2A 66 · 2B 72 · 2C 76 · 2D 81 ·
2E 85 · 2F 90 · 2G 96 · 2H 102 · 2I 111 · 2J 118. New units: find the
"Exercise nX" heading in the chapter PDF and use the page number printed on
that page.

## More books: one unit each (Dec 2026)

`Statistics_and_Data_Workbook_Yr7` (8A–8F, 46 pages),
`Fractions_and_Percentages_Workbook_Yr7` (3A–3J, 109 pages) and
`Decimals_and_Percentages_Workbook_Yr7` (5A–5I, 60 pages) are built by the
same generator with two options:

```bash
cd year7-mathematics/booklet
python3 ../../tools/y7-maths-port/workbook/export_figs.py ../.. figs ../statistics/8*_Slides.html
python3 ../../tools/y7-maths-port/workbook/build_workbook.py Statistics_and_Data_Workbook_Yr7.tex figs \
  --book "Statistics and Data" --questions statistics \
  "Statistics and Data|Chapter 8|../statistics/8A_…html,…"
# xelatex ×3 for the student file and its _Teacher wrapper (gitignored), then:
python3 ../../tools/y7-maths-port/workbook/verify_numbers.py Statistics_and_Data_Workbook_Yr7_Teacher.pdf ../statistics/8*_Slides.html
cd .. && python3 ../tools/y7-maths-port/workbook/build_unit_workbook_page.py statistics \
  booklet/Statistics_and_Data_Workbook_Yr7.pdf "Statistics and Data" 8
```

- `--book` sets the cover and running head; `--questions NAME` takes the
  unit review (EXIT, HINGE) and CAT review (QUESTIONS) from
  `questions_NAME.py`, answers checked at import. Check new questions with
  `check_repeats.py --questions NAME` (Fractions' small numbers make it noisy:
  read the hits).
- Slides are found by place, not number: decks can carry extra teaching
  slides (Fractions' **Compare** and **Build** slides print as a box titled
  with the slide's tag, its question card as a We Do).
- The page is `<unit>/workbook.html` (`build_unit_workbook_page.py`, which
  also adds the workbook card to the unit page once).
- The teacher copy prints each hinge question's explanation, so from the
  unit review on it runs a page longer than the student copy.
- `verify_numbers.py` misses only figure text: 8E's stem-and-leaf tables
  (images), and two "Example 16 3¼"-style joins in 3F2 / 3G2.
- A table set straight into an I Do column (Decimals' place-value tables)
  is typeset, not exported; a figure's caption prints under its image.

## Two units, one book: Algebra & Equations (Dec 2026)

`Algebra_and_Equations_Workbook_Yr7` (4A–4G + 9A–9H, 102 pages) covers both
units because they share one CAT. Two unit specs, one question module:

```bash
cd year7-mathematics/booklet
python3 ../../tools/y7-maths-port/workbook/export_figs.py ../.. figs ../algebra/4*_Slides.html ../equations/9*_Slides.html
python3 ../../tools/y7-maths-port/workbook/build_workbook.py Algebra_and_Equations_Workbook_Yr7.tex figs \
  --book "Algebra & Equations" --questions algebra_equations \
  "Algebra|Chapter 4|../algebra/4A_…html,…" "Equations|Chapter 9|../equations/9A_…html,…"
cd .. && python3 ../tools/y7-maths-port/workbook/build_unit_workbook_page.py algebra \
  booklet/Algebra_and_Equations_Workbook_Yr7.pdf "Algebra & Equations" 4 \
  --title Algebra --also equations:9:Equations
```

Each unit gets its own review (EXIT/HINGE), then one CAT review over both.
The page lives at `algebra/workbook.html`; `--also` adds the card to
`equations/index.html` too, pointing there. The above-level decks (AL…)
are not in the book.

These decks are the older template (normalised by `old2v1.py`), so the
generator now reads each slide's **role** rather than its position:
learning intentions, optional numeracy ("Quick-fire"), warm-up, teaching
slides up to the hinge, You Do (`.box.try`), the answers slide
(`.youdo-ans`, source of the problem-solving answers), optional textbook
table, summary, exit. A lesson with no numeracy slide drops that part, and one with no problem-solving
slide drops that part. Algebra and Equations lessons have six parts: their
own "You Do · Problem solving" slide (`.box.try` + `.box.answer`) is part 5,
then the textbook table. Their CAT review questions were rewritten where a
problem-solving slide asks something close (9 Dec).
Teaching slides are walked in document order (`walk_ido`, mirrored in
`export_figs.py`'s FIND — keep `FIGSEL` the same in both): bespoke drawings
(balance, area, tiles, function machines, value tables…) print as images;
working (`.vwork`, `.solve`), flow diagrams and worked parts (`.wex`,
`.wexq`, `.given`) are typeset. This walk also fixed Fractions 3G1, 3G2 and
3H, where a graph-card nested in another shifted the figure numbers (the
book had three wrong pictures; rebuilt).

## Directed Numbers (Dec 2026)

`Directed_Numbers_Workbook_Yr7` (6A–6D, 6EF, 6E; 42 pages), `--book "Directed
Numbers" --questions directed_numbers`, one unit spec "Directed Numbers|Chapter
6|6A,6B,6C,6D,6EF,6E" (in that order). These decks keep George's "Exercise 6X"
set-work slide: role `ex`, whose start-page line becomes the You Do part (the
set work itself isn't printed). Ladders, right/wrong comparisons and
written working (`TEXTBLOCK` in build_workbook.py) are typeset, not walked —
that also put back two flow diagrams the Algebra & Equations book had
dropped (9D; rebuilt).

## Workbook page on every slide (Dec 2026)

Each Year 7 maths deck shows a **"📒 Workbook p. N"** chip (top centre) for
the slide on screen; it opens the book's PDF at that page. Nothing is written
into the decks — the pages come from the built books, so **after any rebuild**:

```bash
python3 ../../tools/y7-maths-port/workbook/wb_pagemap.py Name_Workbook_Yr7.tex ../..
```

(run where the .aux is, after xelatex). `build_workbook.py` puts a `\wbmark`
(a zref label) at each slide's content — lesson opener, numeracy, warm-up,
intentions, key idea, inside each I Do box (so a heading left at the foot of
a page doesn't count), problem solving, You Do — and writes
`Name_Workbook_Yr7.slides.json` beside the .tex. `wb_pagemap.py` reads the
.aux, writes `booklet/Name_Workbook_Yr7.pages.json` (committed) and
regenerates `assets/js/wbpages.js` from all of them; `deck.js` loads that
and updates the chip on every slide change. A slide with no content of its
own (hinge, answers) shows the page before it; the exit ticket shows none;
a deck in no book (above level) gets no chip. The .slides.json and .aux are
build files — don't commit them.

**Numeracy and warm-up boxes carry no question numbers** (George, 14 Dec 2026):
`qtext()` drops a leading "1. " from each quick-fire question, because
"1. 0.5 × 4" reads like a decimal; the boxes separate the questions. The
slides keep their numbers. Only "n. " with a space is removed, never "0.5".

## Geometry & Measurement, and Probability (Dec 2026)

`Geometry_and_Measurement_Workbook_Yr7` (7A–7J + 10A–10J, 135 pages; one book,
one CAT: CAT 6), `--book "Geometry & Measurement" --questions
geometry_measurement`, unit specs "Geometry|Chapter 7|7A…7J" and
"Measurement|Chapter 10|10A…10J". The alternative decks (10D2 Pizza Party,
10IJ combined volume) and the above-level decks are not in the book; the
workbook page (`geometry/workbook.html`, card also on measurement/) skips
them. `Probability_Workbook_Yr7` (8G, 8H, 8I, L8; 31 pages), `--questions
probability`, page `probability/workbook.html`.

New in the generator for these decks: a "Learning intention" (singular)
heading counts (7D); a stray We Do card after the two columns is read (10I);
George's term/type/quadrilateral grids (`.termgrid`, `.typegrid`,
`.quadgrid`) print as pictures; a table of words wraps (8G's vocabulary
table); and `export_figs.py` hides a figure's caption in the picture because
the book prints it underneath (it printed twice). Fluency-practice slides,
10J's challenge slides and the hinges aren't in the book, as before.
