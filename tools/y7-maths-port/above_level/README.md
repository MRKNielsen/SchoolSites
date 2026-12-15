# Year 7 above-level decks and workbooks (Dec 2026)

Above-level lessons are written here, not ported: one Python module per unit
(`al_<unit>.py`) holds every lesson's content as HTML (warm-up, three I Do /
We Do examples, hinge, problem solving, summary, exit ticket) plus its
booklet PRACTICE (fluency 1–8, problem solving 9–12, reasoning 13–15). Each
module re-works every numeric answer in `checks()` when imported.

Curriculum ideas come from VCAA Levels 8–9 (VC2 codes, wording in `make_al.py`)
and George's Year 8 / Year 9 programs (OneDrive: HTML Lessons/Above Level
Resources). Each deck names its codes on the title slide and, in full, on the
learning-intentions slide; the booklet prints the same box.

```bash
# decks (from the repo root)
python3 tools/y7-maths-port/above_level/make_al.py . al_whole_numbers al_number_patterns
# booklet (in a scratch copy of year7-mathematics/booklet, with fonts/)
python3 ../../tools/y7-maths-port/workbook/build_workbook.py Whole_Numbers_Number_Patterns_Above_Level_Yr7.tex figs \
  --book "Whole Numbers & Number Patterns" --practice al_whole_numbers,al_number_patterns \
  --cover-sub "Above-level workbook" --cover-blurb "…" \
  "Whole Numbers|Above level · Levels 8 and 9|../whole-numbers/AL3_…,…AL6_…" \
  "Number Patterns|Above level · Levels 8 and 9|../number-patterns/AL3_…,…AL7_…"
# xelatex ×3 (student + _Teacher wrapper, gitignored), then
python3 ../../tools/y7-maths-port/workbook/wb_pagemap.py Whole_Numbers_Number_Patterns_Above_Level_Yr7.tex ../..
```

`--practice` turns build_workbook.py into the above-level book: the You Do
slide ("Booklet practice") prints the PRACTICE questions with working space,
there are no unit or CAT reviews, and page labels carry the unit
(`whole-numbers-AL3`) because both units have an AL3. The older AL1–AL2 decks
(Level 7 extension, ported) are in the book too: their questions are each module's
EXTRA_PRACTICE, and `make_al.py` turns their old textbook slide into the same
“Booklet practice” slide. Spec order: AL1, AL2, AL3 … (101 pages).

Lessons — Whole Numbers: AL3 significant figures, estimation & accuracy
(VC2M8N04, VC2M9M04); AL4 scientific notation for large numbers (VC2M9M02,
VC2M9A01); AL5 smart mental strategies (VC2M8N04, VC2M8A01); AL6 algorithms
and checking for errors (VC2M8A04, VC2M8N04). Number Patterns: AL3 index laws
(VC2M8N02); AL4 negative indices & very small numbers (VC2M8N02, VC2M9M02);
AL5 square roots & irrational numbers (VC2M8N01, VC2M9N01); AL6 algorithms
for HCF & LCM (VC2M8A04, VC2M8N02); AL7 linear patterns (VC2M8A02, VC2M8A05).

## Statistics and Data (Dec 2026)

`al_statistics.py`: AL3 Sampling methods (VC2M8ST01/02), AL4 Samples, populations and variation
(VC2M8ST03/04), AL5 Histograms and the shape of data (VC2M9ST03/04), AL6 Misleading graphs and choosing
displays (VC2M9ST01/02/04), AL7 Box plots and the five-number summary (VC2M10ST01, with a `boxplot()` SVG helper), plus `EXTRA_PRACTICE` for the older AL1–AL2 (their textbook slides are now
"Booklet practice"). A worked example may carry an optional `fig` (an SVG histogram from `hist()`, site
classes only); make_al.py puts it in a `.graph-card fit` under the question and export_figs.py captures it.
Book: `Statistics_and_Data_Above_Level_Yr7` (61 pp.), built with `--practice al_statistics`; figures in
`booklet/figs/al-statistics/`.

## Fractions and Percentages, Decimals and Percentages (Dec 2026)

`al_fractions.py`: AL1 Efficient strategies with fractions (VC2M8N04), AL2 Multi-step fraction problems
(VC2M8N04/06), AL3 Percentage increase and decrease (VC2M8N05), AL4 Profit, loss and discounts
(VC2M8N06, VC2M8A03), AL5 Reverse percentages and repeated change (VC2M8N05/06). Book: 41 pp.
`al_decimals.py`: AL1 Terminating and recurring decimals (VC2M8N03), AL2 Recurring decimals to fractions
(VC2M8N03, VC2M9N01), AL3 Percentage error and accuracy (VC2M8N05, VC2M9M04), AL4 Rates and best buys
(VC2M8M05/07), AL5 Simple interest (VC2M9A06). Book: 42 pp. Negative fractions/decimals are left until
after Directed Numbers (Term 3).

`unit_page.py SITE_ROOT unit …` puts the above-level workbook card in the unit page's **Workbooks** section,
above the lesson slides (the old "Above-level workbook" section at the bottom is removed); its helpers build
the Unit plans and Above level sections for new units.

## Directed Numbers (Dec 2026)

`al_directed.py`: AL3 Negative fractions and decimals (VC2M8N04), AL4 Powers, roots and substitution with
negatives (VC2M8N02, VC2M8A01), plus `EXTRA_PRACTICE` for the older AL1 (rational and irrational numbers)
and AL2 (surds and factorials). Those decks had no textbook slide, so `patch_existing` now adds the Booklet
practice slide before their summary slide. Book: `Directed_Numbers_Above_Level_Yr7` (33 pp.), built with
`--practice al_directed`.

## Algebra & Equations, Geometry & Measurement, Probability (Dec 2026)

- `al_algebra.py`: booklet questions (`EXTRA_PRACTICE`) for the existing Algebra AL1–AL11; their own
  exercise slides stay. `al_equations.py`: new AL1 Equations with pronumerals on both sides, AL2 Linear
  inequalities (with a `numline()` SVG), AL3 Rearranging formulas.
- `al_geometry.py`: new AL1 Angle sums of polygons, AL2 Congruent triangles, AL3 Properties of
  quadrilaterals, AL4 Enlargements and similar figures (SVG figures, site classes only).
- `al_measurement.py` (AL1–AL5) and `al_probability.py` (AL1–AL3): booklet questions for the existing decks.
- `patch_existing` now adds the Booklet practice slide before the summary of any older deck without a
  textbook slide (the slide just before the exit ticket).
- Books: `Algebra_and_Equations_Above_Level_Yr7` (94 pp., `--practice al_algebra,al_equations`),
  `Geometry_and_Measurement_Above_Level_Yr7` (70 pp.), `Probability_Above_Level_Yr7` (26 pp.); figures in
  `booklet/figs/al/`. Above-level figures are now named `<unit>-ALn-fk.png` (export_figs.py and
  build_workbook.py), because a two-unit book has two AL1s.
- build_workbook.py also accepts decks with the intentions under a lesson heading and no hinge
  (Algebra AL6–AL11), a one-box summary, and prints ↔ ∠ ∥ in maths.
