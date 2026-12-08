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
python3 ../../tools/y7-maths-port/workbook/build_workbook.py Whole_Numbers_Number_Patterns_Workbook_Yr7.tex figs \
  "Whole Numbers|Chapter 1|../whole-numbers/1C_…html,…" "Number Patterns|Chapter 2|../number-patterns/2A_…html,…"
# 3. xelatex three times for each copy, from a scratch copy of booklet/
xelatex Whole_Numbers_Number_Patterns_Workbook_Yr7.tex          # ×3
xelatex Whole_Numbers_Number_Patterns_Workbook_Yr7_Teacher.tex  # ×3 (gitignored)
# 4. check every number on the slides is in the book
python3 ../../tools/y7-maths-port/workbook/verify_numbers.py Whole_Numbers_Number_Patterns_Workbook_Yr7_Teacher.pdf <decks…>
# 5. refresh the page numbers on year7-mathematics/workbook.html
cd .. && python3 ../tools/y7-maths-port/workbook/build_workbook_page.py
```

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
