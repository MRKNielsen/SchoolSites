# Year 7 Maths port

Converts George's V1 lesson files (OneDrive `Year 7/Maths/HTML Lessons/<unit>/`)
into shared-system decks. One JSON per unit: the unit name, codes to leave out,
the lesson count for the "Lesson N of M" pill, and the output file names.

```bash
python3 tools/y7-maths-port/port_unit.py tools/y7-maths-port/number-patterns.json "<…>/HTML Lessons/Number Patterns" year7-mathematics/number-patterns          # check only
python3 tools/y7-maths-port/port_unit.py tools/y7-maths-port/number-patterns.json "<…>/HTML Lessons/Number Patterns" year7-mathematics/number-patterns --write
```

The check fails a deck on lost visible text, any `style=` or hex left, a class
the shared CSS doesn't define, an unwired reveal button, or a staged figure with
no step list. A new figure kind needs a renderer in `assets/js/numfig.js` first.

**Whole Numbers has been edited by hand since its port** (written-algorithm
diagrams from `tools/algo_figs.py`, the 1F/1G layout, renumbered pills).
Re-running `--write` on it would undo that: don't, and use its JSON only as a
record. Number Patterns had no hand edits as of 8 Dec 2026.

**Fractions** (`fractions.json`, ported 8 Dec 2026, no hand edits yet): 14
lessons and four textbook codes used twice (3B, 3E, 3F, 3G), so it sets
`"key": "lesson"` — decks are named by George's lesson label (1, 2, …, 4i,
4ii, …) — and `"renumber"` maps those labels to the pills' "Lesson N of 14".
Files are `3B1_…`/`3B2_…` etc. so the nav sorts them in teaching order.
The V1 Fractions files brought four new things the converter now handles:
stacked `.frac` spans become MathJax `\(\dfrac{a}{b}\)`; the four figure kinds
`fbar`, `fbars`, `fnl`, `fgrid` (renderers in `numfig.js`, drawn at their V1
width via `data-w`); the "Compare: two models" slide (its loose reveal becomes
a question card); and George's own "Textbook pages: Exercise 3A, pp. 147–149"
line, which becomes the slide-11 start page (checked against the Ch 3 PDF).

**Statistics and Data** (`statistics.json`, ported 9 Dec 2026, no hand edits
yet): 6 lessons 8A–8F + AL1, AL2 → `year7-mathematics/statistics/`. George's
titles say "Statistics & Data", so the JSON sets `"src_unit"`. New here:
figure kinds `dtype`, `dotplot`, `bars`, `linegraph`, `sector` (staged ones
build with their step list) and `divbar` (his hand-built divided bar), and
stem-and-leaf tables → `table.tbl.stemleaf` (deck.css). Textbook start pages
from his "Textbook pages" lines, checked against the Ch 8 PDF.

**Decimals and Percentages** (`decimals.json`, ported 9 Dec 2026, no hand
edits): 9 lessons 5A–5I → `year7-mathematics/decimals/`. Most decks have
three I Do | We Do pairs (12 slides). New here: place-value tables →
`table.tbl.pv` (deck.css), a written sum set straight into a column → a
`.colcalc` plate, `numberline` figures drawn at 520 px. Fixed on the site:
5B's hinge marked B (4.34) correct; 4.349 to 2 dp is A, 4.35. George's V1
file still has the slip.

**Algebra and Equations** (`algebra.json`, `equations.json`, ported 9 Dec
2026): 4A–4G plus the 11 above-level decks AL1–AL11 → `year7-mathematics/algebra/`,
9A–9H → `year7-mathematics/equations/` (Equations is Chapter 9 in the
textbook; the calendar said 10). These decks were the **older template**,
so `old2v1.py SRC OUT UNIT OF [PAGES_JSON]` first rewrites each into the V1
shape port_unit expects: inline styles and SVG hex colours → classes,
reveal groups → `.sol-group`, title pill, You Do fluency in three columns
with the answers on their own slide (`.youdo-ans`), V1 exit and textbook
slides. `build_unit_index.py <unit> "Title" <chap> "blurb"` writes the unit
page with an *Above level* section. Fixed on the site after the port:
glued words in titles, 9G's question labels, MathJax fractions with tags
inside (4E), and 9D's "then × 4" (should be ÷ 4 — George's V1 still has it).
Those fixes are `fix_algebra_equations.py .` (run after every re-port). Re-ported
the same day from George's new V1s: the You Do practice and answers slides
are gone; every deck now ends with the textbook table, as in the other units.
Re-ported again: each deck gained a "You Do · Problem solving" slide before
the textbook slide (old2v1 turns its two notes into `.box.try` / `.box.answer`).

**Directed Numbers** (`directed-numbers.json`, ported 10 Dec 2026): 6A–6D, 6EF,
6E and AL1–AL2 → `year7-mathematics/directed-numbers/`. Older template, so
`old2v1.py` first. George has two order-of-operations decks: Lesson 5 covers
6E and 6F (its `<title>` says "6E/6F"; copy the source and change it to "6EF"
before old2v1), Lesson 6 is 6E alone — both are ported, in his order. Start
pages from the Ch 6 PDF: 6A 358 · 6B 363 · 6C 368 · 6D 373 · 6E 379 · 6F 384
(a PAGES value may be the whole sentence, for 6EF). The AL decks are already
V1 and go straight to port_unit. New here (old2v1 `directed_numbers()`):
George's JS number lines (`.nl[data-nl]`) and counters (`.ct[data-ct]`) →
numfig kinds `intline` and `counters` (staged with their step lists); his
`.chips`, `.cmp`, `.rule` → `.intchips`, `.cmpgrid`, `.rulebox` (the site
already has `.chip`, `table.cmp`, `svg .rule`); sign colours → `.sgn-pos` /
`.sgn-neg`. Then `fix_directed_numbers.py .` (6EF's h1, the AL eyebrows).
