# Build-out roadmap — inventory and task list

**Companion to `ROADMAP.md`**, which carries the working rules, the
per-session checklist and the guardrails, and is imported into every
Claude session. This file holds the detail: where the site is, what
"done" means, and every outstanding job in effort order.

Open this whenever you are picking up, finishing or adding work. Claim
items before starting (Tier 2+), tick and date them on landing, and add
anything you discover.

Last full audit: 16 Aug 2026. Last addition: 30 Nov 2026 (Applied Computing — browser workbooks, second pass after live testing).

Effort key: **S** = under one session · **M** = one to three sessions ·
**L** = several sessions, worth splitting.

---

## Part 1 — Where the site actually is

Fourteen subject folders exist. Five carry content; nine are identical
35-line stub index pages, commented out of the root year picker.

| Subject | State | What's there |
|---|---|---|
| year7-science | **Built** | `bio-ecosystems` (11 decks, 11 worksheets + collated booklet & gated answer copy, quiz, gated solutions + rubric, booklet, research portfolio, bandicoot profile) · `space` (8 decks, quiz, booklet) |
| year12-algorithmics | **Built** | `unit-4` (13 slide decks + 4 additional-topic decks, 9 marimo workbooks, hub, 7 problem sets, 7 revision PDFs, SAT brief, solutions) |
| year12-specialist | **Built** | `term-3` (11 decks, hub, 5 problem sets, SAC revision) |
| year10-mathematics | **Built** | `10methods-primer` (2026 ESL course: 9 decks + hub) · `10methods-2027` (non-ESL 2027 course: 9 decks, hub dated to the 2027 outline, 8 A4 lesson booklets) |
| year11-methods | **Built, on debt** | `chapter-9` (7 decks), `chapter-10` (2), `chapter-11` (3) — all on the shared design system |
| year11-applied-computing | **In build** | Subject landing, Unit 1 + Unit 2 hubs, Unit 1 + Unit 2 outlines, PSM reference, the Unit 1 AOS 1 dataset, and **all 16 AOS 1 decks** (154 slides), **8 marimo workbooks** + check banks, **8 revision worksheets**, and the Unit 1 lesson booklet (topics 1–4 of 16). No assessments yet |
| year7-mathematics | **In build** | `whole-numbers` (9 decks: 1C–1I + 2 above-level; 1A and 1B taken down 8 Dec 2026 at George’s request) · `number-patterns` (12 decks: 2A–2J + 2 above-level; 2K left out) |
| year8-mathematics | Stub | — |
| year9-mathematics | **In build** | `linear-equations` (Chapter 2, 14 decks) |
| year10-algorithmics | **In build** — 6 unit plans, all 6 A5 lesson booklets, Units 1–6 complete (64 decks) | Intro to Algorithms & CS (2027), Kodie |
| year11-algorithmics | Stub | — |
| year11-specialist | Stub | — |
| year11-foundation | Stub | — |
| year12-methods | Stub | — |
| year12-foundation | Stub | — |

Totals: 74 decks, 22 worksheets, 3 hubs, 2 quizzes, 1 profile page,
8 gated pages.

### Interactives 2027 — Year 7 Science first (planned 5 Dec 2026)

Kodie's goal for 2027: more interactives and simulations. His calls:
**Year 7 Science first**; each one lives **both in the decks and on its
own student page** (`simpage.css`); the priorities are **virtual labs
that give data** and **see-the-invisible visualisers**. Students rarely
have their own devices in class, so every one is built **projector
first** — big controls, driven from the deck while the class calls out
readings into the booklet; the student page is for trolley lessons,
absent students and homework. Same rules as the existing widgets: inline
SVG + vanilla JS, no libraries, tokens for colour, controls hidden in
print, no keyboard shortcuts (the deck owns the keys). Build each one
with the unit's 2027 decks where those decks are still to be written.

- [x] **Particle box** — `particlesim.js` (5 Dec 2026). States, changes
      of state, heating and cooling curves with real plateaus; water,
      lauric acid (Experiment 2's cooling curve) and candle wax (a
      mixture). In Particle Model decks 4, 5 and 6 and
      `particle-model/particle-box.html`.
- [ ] **Diffusion** — a drop of dye in hot and in cold water side by
      side, with a timer; data: time to spread against temperature.
      Particle Model Lesson 7. **M**
- [ ] **Density lab** — the Science Skills balance and displacement
      cylinder: weigh an object, drop it in, read the volume, calculate
      the density, test float or sink. Particle Model Lesson 8. **M**
- [x] **Water cycle in a bag** — `watercycle.js` (7 Dec 2026). A bag on
      a sunny window and one in a cupboard, run through days and nights
      with a Sunshine slider; clear droplets form, merge and run back
      down, and it stops at 9 am each day for observations. In Water Cycle
      and Resources decks 1 and 2 and `water-resources/water-bag.html`.
- [x] **Solubility against temperature** — `solubility.js` (8 Dec 2026).
      Add potassium nitrate, salt or potassium chloride to 100 g of water,
      heat and cool it, and record each saturated point to build the
      curve. In Separation decks 10, 12 and 13 and
      `separation/solubility-lab.html`.
- [x] **Chromatography** — `chromatography.js` (8 Dec 2026). Black ink,
      green ink and the forged note run up the paper, with two mistakes to
      switch on and distances/Rf for above level. In Separation deck 16
      and `separation/chromatography-lab.html`.
- [x] **Quadrat sampling** — `quadrat.js` (8 Dec 2026). A mown oval and a
      garden bed (fixed-seed sites, 15 m by 9 m); throw 1 m quadrats at
      random, see each close up, and compare the average species richness
      with the whole site. In Ecosystems Experiment 3 and
      `bio-ecosystems/quadrat-lab.html`.
- [x] **Food web knock-out** — `foodweb.js` (8 Dec 2026). Remove a
      species or hold it at 20% with a disease and watch the web settle;
      a second web brings in rabbits and foxes. In Ecosystems decks 6 and
      9 and `bio-ecosystems/food-web-lab.html`.
- [x] **Forces and motion** — `forcesim.js` (8 Dec 2026). A cart with a
      push from each side, friction and three masses; the net force,
      acceleration and a speed–time graph. In Forces decks 2, 4 and 5
      and `forces/forces-lab.html`.
- [x] **Projectile range** — `projsim.js` (8 Dec 2026). Angle, speed and
      launch height against range, paths to scale, a table of launches,
      and air resistance for the trebuchet's "theory against reality".
      In Forces decks 12 and 14 and `forces/projectile-lab.html`.
- [ ] A Year 7 page listing every interactive once there are three or
      more (not before — no placeholder pages).

### Landed — 10 Methods 2027: non-ESL decks, 2027 hub, lesson booklets (16 Dec 2026)

`year10-mathematics/10methods-2027/` is the 2027 Year 10 Methods course for a
non-ESL cohort. The 2026 ESL primer (`10methods-primer/`) is untouched and still
live; the Year 10 Mathematics page lists both.

- **Decks** are generated from the primer's by `tools/y10m-2027/port_decks.py`
  (never hand-edit them; change the script and re-run). It drops the ESL support
  (pronunciation column, home-language glossary notes, "ask in any language"
  notes, sentence frames, say-it-aloud prompts, bilingual-dictionary lines),
  keeps vocabulary as a word + meaning table ("Key vocabulary") and the command
  words before CATs, re-times the title slides, and drops five lessons the 2027
  calendar has no room for: 1D and 1I consolidation, the Ch 4 measurement
  consolidation, the 7C consolidation, the Ch 8 review (now revision week) and the
  Walk the Plank / Monty Hall enrichment. Every specific rule must match or the
  build stops; it ends by grepping for anything ESL-specific left behind.
- **Hub** (course home, nine topic pages, eight booklet pages) is generated by
  `tools/y10m-2027/build_hub.py` from its SCHEDULE, dated to the faculty's
  "2027 Methods Course Outline" (CAT dates approximate): public holidays and
  PL/PPD days cost a lesson. Week cards carry `data-start`/`data-end`. Units 3
  and 5 have spare periods, used for the booklet's Advanced section; Term 2
  Weeks 9–10 (Semester 1 exam) are listed on the Unit 4 page without slides.
- **Lesson booklets**, one A4 booklet per unit (29–60 pp), built by
  `tools/y10m-2027/booklets/build.py N` then `fill.py` (resumable page filling,
  run until DONE), from unit sources in `tools/y10m-2027/booklets/src/uN.py`,
  which are **gitignored** because they hold every answer. Each lesson: key
  vocabulary table (first row in red), key idea, the deck's worked example as
  I do, the deck's Your turn as We do, 3–4 harder exam-style practice questions,
  the textbook exercise. Each unit ends with a review and three Advanced topics.
  Algebra answers are computed by sympy from the question itself; the rest were
  checked by script. A teacher answers PDF (`*_Answers.pdf`, gitignored) is
  built beside each booklet.
- Still to do: red teacher copies laid out like the booklet (the answers file is
  a plain list); a look at the decks on a projector; revisit the Advanced
  sections once the class list is known.

### Landed — Year 9 Linear Equations (15 Dec 2026)

First Year 9 unit: `year9-mathematics/linear-equations/`, 14 decks (94
slides) ported from Mr Macindoe's 97-page Beamer deck, one deck per lesson
(`\subsection`) in his order. Files are `L01_…` to `L14_…` so the nav keeps
teaching order, because Lessons 4, 7, 10, 11 and 14 have no exercise of
their own. Theme `theme-maths workbook wb-maths`; MathJax throughout;
`answers-blind`, as in Year 7 Maths. Question and answer pages became one
slide with reveals. Year 9 is switched on in the root year picker.

Fixed in the port (**his `.tex` still has these**):
- Lesson 2: smallest coefficient is −2/3 (said −23); the fourth term is
  −x/4 (gave only its coefficient); `2(1)2` is 2(1)²; the sample trinomial
  2x² + 3x − 4 has one variable, now 2x² + 3y − 4.
- Lesson 5: the first line of 4(x + 2y) − (x + 3y) had lost its 4.
- Lesson 11: 7x − 5 = 3(x + 3) gives 7/2 (said 7); the simultaneous pair
  needs 2x + 5y = 19 (said 15) for its answer x = 2, y = 3.

Left out, under the copyright guardrail: the dragon cartoon, the Google
logo picture, and two extension puzzles that look like published
worksheets. The puzzles are replaced with original ones (Lesson 4's
expression web, checked to have exactly one solution; Lesson 6's triangle
challenge). The al-Jabr title page is public domain (Wikimedia Commons).

Answers written for questions his slides leave blank: Lesson 2's
fill-the-gaps and matching, Lesson 3's warm-up, Lesson 12's three
inequalities and the savings problem, Lesson 13's match-up, substitution
and transposing examples.

- [ ] Textbook start pages for Exercises 2A–2H on the practice slides, as
      Year 7 Maths has (needs the Year 9 textbook). **S**
- [ ] Simultaneous equations: his plan teaches them live in Lessons 7 and
      11 and a catch-up lesson after Lesson 12, with no slides. **S**

### Landed — student tracker across tasks and years (14 Dec 2026)

Kodie's call: track students across the whole year and over several years,
with the record on OneDrive (no server), rubric bands by strand plus
teacher notes/flags, matching by school code then confirmed name, and four
views (student over time, class heatmap, cohort year on year, handover).
`tools/student-tracker.html` — see "Student tracker" in CLAUDE.md. Engine:
band logic factored into `makeBands()` / `classBands()` in rubric.js (no
behaviour change; all marker, Space and builder tests pass), optional
student code in the class roll. Tests: `tools/test-student-tracker.js` (72
checks). This also covers "compare a student's band on the same library
strand across tasks" from the strand-library entry below.

Not yet: raw marks / emailed-test results as a source; Year 7 Science
strand library (until then, Science compares only when the same rubric is
reused); trying File System Access save-back on the school's managed Edge.

### Landed — strand libraries in the rubric builder: Year 8 Mathematics (14 Dec 2026)

Kodie's call: rubrics start from a shared, reviewed set of curriculum strands
that teachers tick, rather than each teacher drafting strands per assessment.
`assets/js/strands/vc2-maths-8.js` holds 33 Level 8 strands (Number 7,
Algebra 8, Measurement 7, Space 4, Statistics 4, Probability 3), one per
skill family — VC2M8A01 splits into expanding and factorising, VC2M8A02 into
graphing, equations and inequalities, VC2M8N04 into integers and rationals.
Every band is one skill, banded Level 7 → 8 → 8 → 9, with its descriptor and
both comment phrases written by hand (not the curriculum defaults). In
`tools/rubric-builder.html`: *Choose from a strand library…* on the Strands
tab and the new-rubric notice; ticked strands keep the library id and a
`library` link; band labels become "Towards the level (Level 7)" … "Above the
level (Level 9)" when still the defaults; a card says whether its wording
still matches the library, with *Restore library wording*. Also fixed: the
skill splitter read "Adds and subtracts integers" (any third-person verb
pair) as two skills, so the Check tab flagged hand-written descriptors in
existing rubrics too. Tests: builder 153 (27 new: every library strand's
rules, the panel end to end, edit/restore, round trip), marker 80, Space 65;
panel and cards checked rendered in Chromium; links clean.

Same day: questions can have a third level (i, ii, iii …) — an optional
`subpart` on a criterion, its own column in the builder, read from booklet
pastes like "2b(ii) (1 mark)", labelled "Q2 (b)(ii)" in the marker. Existing
rubrics are untouched (no `subpart`, export identical). Builder tests 164.

Also same day: adding a strand adds a question with one part per band
(untouched parts follow the strand and go with it; a Strands-tab checkbox
turns it off), and the Check tab downloads a **Word question paper**
(`assets/js/rubric-docx.js`, zero-dependency .docx): a placeholder per part
with what it assesses and an italic, faint-yellow example from the library's
new `eg` (132 examples, one per band). Builder tests 188; a paper downloaded
from the page in Chromium passed the OOXML validator and rendered cleanly in
LibreOffice.

Not yet: Year 7 Science library (lift the Space, Forces and Ecosystems
strands), other Mathematics levels, and the Analysis tab comparing a
student's band on the same library strand across tasks (the ids make it
possible; nothing reads them yet).

### Landed — one-sheet revision worksheets for every Year 7 Science lesson (11 Dec 2026)

75 revision worksheets, one per lesson across all seven units, each **one A4
sheet front and back**: key vocabulary (first row scaffolded in red), check
your understanding, then apply it. 54 are new (Particle Model 9, Science
Skills 6, Water 6, Forces 15, Separation 18); the 21 Ecosystems and Space
worksheets were rebuilt to one sheet (they ran 3–4 pages, with marks). Each
unit also has `worksheets-all.html` (prints duplex, 2 pages a sheet) and a
gated `worksheets-all-solutions.html` of red answer copies. Built by
`tools/revision_worksheets.py` from gitignored `<unit>/worksheet-src/sheets.py`
— see "Year 7 Science revision worksheets" in CLAUDE.md.

- [ ] **Encrypt the seven answer booklets** (`worksheets-all-solutions-payload.html`
      in each unit, through `tools/staff-crypt.html`). Until then each answer
      page locks but cannot unlock; `check-gated.js` reports them.
- [ ] **The old worksheet answers in Ecosystems’ and Space’s gated
      `solutions.html`** belong to the replaced 2026 worksheets. Delete those
      sections the next time either payload is decrypted (no payload was on
      this machine, so they couldn’t be removed now).
- [ ] Worksheet questions were written from the 2027 decks’ vocabulary,
      worked examples and recaps; read a unit’s set before it goes to a class.

### Landed — PowerPoint copies of the Year 7 Science decks (11 Dec 2026)

All 76 Year 7 Science decks (every unit, plus the Forces catch-up deck)
have a generated, editable `.pptx` at `year7-science/<unit>/pptx/`,
linked as **PowerPoint** under each lesson on the unit page (the catch-up
deck from the Forces resource tabs). ~26 MB in all. Built by
`tools/deck-to-pptx/` — see its README.

Kodie's call (same day, after a first version that copied the web layout):
**content and examples only, laid out for a projector.** Quizzes,
simulations, timers and reveal buttons are dropped, and so is any slide
built around a simulation; each slide is laid out afresh with body text
as large as fits (28 pt down to 15 pt). Answers and working appear on
click in the deck's order; the booklet page and section sit in each
slide's footer and notes.

- [ ] **They go stale silently.** Rebuild a deck's `.pptx` whenever the
      deck or its booklet page numbers change. A `--check` that compares
      deck and `.pptx` mtimes would be the cheap guard.
- [ ] Not yet checked in desktop PowerPoint itself (built and verified in
      LibreOffice). Open one, step through a worked example, confirm the
      click reveals.

### Landed — Year 7 Science workbook covers (4 Nov 2026)

`year7-science/index.html` now shows each unit as an illustrated workbook
cover (new `.cover-grid` / `.cover-card` in course.css, documented in
CLAUDE.md) instead of a `.feature` row. Covers are Kodie's own generated
art, 1024×1536 plus a 480w copy, in `year7-science/covers/`. Linked:
bio-ecosystems, Space, Forces. Waiting in the folder, not linked:
`particle-model.jpg` (link it with the unit — see the Particle Model item
in Tier 1) and `science-skills.jpg` (linked 5 Dec 2026 with the unit).

- [x] **Separation Technologies and Techniques cover** — in `covers/` as
      `separation.jpg` + `separation-480.jpg`, with `water-resources.jpg`
      beside it; both used on their booklets, not yet linked on the site.
      *(2026-11-24)*
- [ ] **Two cover titles differ from the unit names**: the Space cover
      reads "Earth in our Solar System" and the Forces cover "Forces"
      (the unit is Forces & Motion). Alt text carries the full names;
      regenerate the art if the printed title should match. **S**
      *(2026-11-04)*

### Landed — Year 7 2027 experiment and lesson booklets (23–24 Nov 2026)

From 2027 every Year 7 unit has **one A4 experiment booklet** that puts the
experimental techniques and skills first, plus **A5 lesson booklets**
(copier booklet mode) without the experiments (Kodie's call, 23 Nov 2026).
Skills come from the faculty **Science Skills** continuum
(`science_skills.docx`, Years 7–8 column), coded by sub-strand: QP1–2
(VC2S8I01), PC1–8 (I02–I03), PA1–8 (I04–I05), EV1–5 (I06–I07), CO1–2 (I08).

**Look:** the 2027 workbook style from the Space A5 trial — the unit's cover
art full-bleed, black-and-white inside, Outfit headings, an opener band with
the lesson's ink symbol, boxes told apart by frame and icon (I do ● solid,
We do ●● dashed, You do ●●● heavy, key/technique ◆, Above level ▲ double,
Country ◎ dotted), skill tags as ink tabs. A glossary closes every booklet.

**Lesson numbers = the lesson's slot in its unit** (labs included, CATs not
counted), as in the Scope & Sequence and the Particle Model unit plan. Each
booklet's lesson set matches the plan's theory lessons one for one.

| Unit | Experiment booklet (A4) | Lesson booklets (A5) |
| --- | --- | --- |
| S.S.S | `science-skills/booklet/` — Exps 1–3 (L2, L3, L6), lab safety contract, 41 pp | `science-skills/booklet/a5/` — L1, L4, L5 (new content), 40 pp |
| Particle Model | `particle-model/booklet/Particle_Model_Experiment_Booklet_Yr7` — Mini-lab A (L1), Exps 1–3 (L3, L6, L9), 48 pp | `particle-model/booklet/a5/` — Book 1 L1, 2, 4; Book 2 L5, 7, 8 (56 pp each) |
| Water Cycle + Resources | `water-resources/booklet/` — Exp 1 Model of the Water Cycle (L2), Exp 2 Household Energy Audit (L6), 28 pp | `water-resources/booklet/a5/` — L1, 3, 4, 5, 48 pp |
| Separation | `separation/booklet/` — Exps 1–9 in teaching order, "Separation techniques at a glance", 78 pp | `separation/booklet/a5/` — Book 1 L1, 2, 4, 5, 7 (72 pp); Book 2 L8, 10, 12, 16 (56 pp) |
| Ecosystems | `bio-ecosystems/booklet/Ecosystems_Experiment_Booklet_Yr7` — Exps 1–5: Is Yeast Alive? (L1), Key the Schoolyard (L4), Quadrat Survey (L5), Beaks and Food (L8), Rabbit and Fox Model (L9), 49 pp | `bio-ecosystems/booklet/a5/` — Book 1 L1–4 (44 pp), Book 2 L5–8 (40 pp), Book 3 L9–11 (32 pp); written fresh in the 2027 lesson shape (`eco-lessons-1/2/3.tex`) from the A4 unit booklet's content |
| Space | `space/booklet/Space_Experiment_Booklet_Yr7` — Exp 1 Angle of Sunlight (L2), Exp 2 Impact Craters (L5), 27 pp | `space/booklet/a5/` — Book 1 L1–4 (56 pp), Book 2 L5–7 (44 pp); **Advanced Space** Topics 1–6 (72 pp; Topics 3–5 = Lessons 8–10, Topic 6 Light from Space has no deck); written fresh in the 2027 lesson shape (`space-lessons-1/2.tex`, `adv-space.tex`, 8 Dec 2026) |
| Forces | `forces/booklet/Forces_Experiment_Booklet_Yr7` — Exp 1 Everyday Forces (L3), Exp 2 Friction and Mass (L6), Exp 3 Bounce Efficiency (L8), Exp 4 Mechanical Advantage (L10), Exp 5 Measuring g (L13), 63 pp; every answer slot keeps its A4 key (`forces-diagrams.tex`) | `forces/booklet/a5/` — at level: Book 1 L1, 2, 4, 5 (76 pp), Book 2 L7, 9, 12 (52 pp); **Advanced Forces** Book 1 Topics 1–4 (56 pp), Book 2 Topics 5–7 (56 pp). Pilot of the at-level / Advanced split (25 Nov) |

- The Particle Model and Separation A5 books are **generated** from the A4
  Particle Model master by `a5/make_a5.py` (the master is never edited):
  merged lessons keep the first lesson's reading, both theory sections, 3
  practice tasks from each and 2 extensions. Old Lessons 6 (Limits of the
  Model) and 12 (Gas Pressure) are left out as optional.
- **A5 questions are full page width (26 Nov 2026, Kodie).** Side by side was too narrow to write in at A5. Each unit's `booklet/a5/a5_fullwidth.py` (called by `make_a5.py`) redefines `\taskpair`, `\ptpair` and `\pqpair` to stack, puts a We do figure above its box rather than beside it, and stacks the Advanced Forces skydiver drawing row; it fails the build if anything is left side by side. `fill_a5.py` now keeps the growth on pages before the first overflow rather than reverting the whole round, so the long books fill. All 13 books rebuilt (Forces at level Book 1 is now 80 pp); Space had no side-by-side questions.
- **At level and Advanced rolled out to every unit (26 Nov 2026).** Shared helper `booklet/a5/a5_levels.py` (same file in Ecosystems, Particle Model, Separation, Science Skills, Water Resources): `split_levels()` takes each lesson's Part D out of the built at-level book and `build_advanced()` builds the unit's Advanced book from `adv-<unit>.tex` (written topics: reading, I do / We do, the old Part D questions as practice via `%%PARTD:N%%`, a Challenge). Advanced Ecosystems (2 books, 7 topics), Advanced Particle Model (2 books, 6 topics; Topics 2 and 5 are master Lessons 6 and 12 whole, and merged lessons bring both master Part Ds), Advanced Separation (5 topics), Advanced Science Skills (3), Advanced Water and Resources (4), Advanced Space (5 topics: 1-2 written around the Year 8 boxes of Lessons 1, 3, 4, 6; 3-5 are Lessons 8-10; Lesson 7's box closes Topic 5). Space is now one at-level book (`Space_Lesson_Booklet_Yr7_A5`, L1-7); the old Book1/Book2 are in `space/booklet/a5/_to_delete/`. New Advanced questions have no answers yet.
- **At level and Advanced (faculty decision, 25 Nov 2026).** Lesson books
  split by curriculum level: every student completes the at-level books;
  students who excel move on to an **Advanced <Unit>** book (e.g. "Advanced
  Forces") — deeper elaborations, never labelled optional. Experiment
  booklets are not split (they keep their Going further boxes). Advanced
  books are organised by their own topics, not lesson by lesson, and start
  from the old above-level material. **Forces is the pilot**:
  `forces/booklet/a5/make_a5.py` now strips every Part D and the
  "(above level)" codes from the at-level books and moves old optional
  Lessons 11 and 14 into Advanced Forces. `adv-forces.tex` holds Topics 1–5
  (new readings, I do / We do and a Challenge each, with the old Part D
  questions of Lessons 1, 2, 4, 5, 7 as practice) and pulls in Lessons 11
  and 14 whole as Topics 6–7 (plus the Part D questions of Lessons 9, 12).
  Two Advanced books because one would be 108 pp. Old Book 3 moved to
  `a5/_to_delete/`. The other six units wait for Kodie's check of the pilot.
- Ecosystems, Forces and Space A5 books (24 Nov): `a5/make_a5.py` in each
  unit. Ecosystems' lessons are written in `eco-lessons-*.tex` (its A4 booklet
  predates the Parts A–D shape) and built on the Particle Model preamble.
  Forces slices its own master (keys intact, `\abbase` per book, so a red
  teacher A5 can be made the A4 way). Space grows the Section 1 trial to all
  ten sections as Kodie's two books (core / above level); `a5-test/` is left
  as it was.
- Forces Experiment Booklet (24 Nov): the five experiments of the A4
  Forces Lesson Booklet in the 2027 experiment shape (reading, technique,
  faculty aim and hypothesis frames, variables and risk tables, results,
  analysis with a numbers-backed conclusion, skill check). Slots keep their
  A4 keys (`\abox{6.t2}{h}` …; `forces-diagrams.tex` maps them to plain
  boxes for now), so a red teacher copy can reuse `teacher-answers/L03…L13`;
  new slots (`N.concl`, `N.sc`, `N.t1-rK`, `3.wd1`, `8.v6`, `13.v6`) need
  answers added. The A4 lesson booklet still carries the experiments too.
  The unit plan's five practicals now link to the new pages.
- **Lab sheets (15 Dec 2026, Kodie).** One A4 page per experiment (all 30,
  non-bench activities included) for lab write-ups: title, apparatus, safety
  notes, set-up diagram, method. Generated from each unit's `exp*.tex` by
  `python3 tools/lab-sheets/build.py` (per-lab choices in `config.py`, new
  drawings in `diagrams.tex`) into `<unit>/booklet/<Stem>_Lab_Sheets_Yr7.tex`;
  the PDFs are in `year7-science/lab-sheets/`, one per unit
  (`N_<Stem>_Lab_Sheets_Yr7.pdf`, N = teaching order) plus all 30 in
  `Year7_Science_Lab_Sheets.pdf`.
  Rebuild after editing an experiment booklet. Safety notes come from the
  booklet's Safety box, else its risk table with prevention from
  `solutions-exp.py`. Separation Exp 4 shows the factor choices and the
  method checklist, not steps. Not linked from the site yet.
- **Prac changes, 15 Dec 2026 (Kodie), now in the booklets and the sheets.**
  S.S.S: no safety shower (Exp 1); the thermometer is held by a retort stand
  and clamp (Exp 3). Particle Model: the viscosity race uses PVA glue on a
  Perspex sheet or glazed tile (its diagram redrawn so the tile clears the
  books); Exp 1 is now **Properties of Matter** (balloon, 50 g mass, syringe,
  beaker of water, after the Stile "Properties of states of matter" activity;
  dry ice demo kept); the cooling curve uses a test tube with the beaker on
  the stand's foot; density objects are about the same size and the rock
  hangs on its thread. Water: the energy audit is a classroom lesson (own
  devices, hours, ratings looked up online). Separation Exp 5: water baths
  at fixed temperatures, no thermometer. Booklets and Solutions rebuilt;
  Particle Model `exp-pages/` re-rendered (49 pp). Website pass done the
  same day: Particle decks 1, 3 (rewritten as Properties of Matter), 6 and 9,
  S.S.S decks 2 and 6, Separation deck 13 and Water deck 6, with their
  PowerPoints, Particle worksheet 3, both quizzes' questions, both unit pages
  and planners; booklet-view page numbers re-checked against the PDFs
  (Particle deck 6 moved one page, Water deck 6 re-pointed).
- Builds: experiment booklet `python3 assemble.py`, xelatex ×3, then
  `python3 fill.py <job>`; A5 `python3 make_a5.py`, then
  `python3 fill_a5.py <job>` per book. The committed `.abx` files came from
  the cloud TeX; re-run the fill locally before printing.
- Ecosystems and Space had no labs in the plan; Kodie added these on 24 Nov.
  Each shares its theory lesson (Scope & Sequence cells read "… + Lab: …"),
  and both unit plans now carry the practicals with booklet page links.
- **Faculty quality criteria** (24 Nov), from the Science Faculty OneNote
  "Science Inquiry skills". The unit plans link each practical's science
  skill to its OneNote page: links in `tools/science-quality-criteria.json`,
  chosen per practical by `prac.qc`, rendered by `tools/build-planners.js`
  (staff sign-in, so planners only, never student booklets). The booklets
  follow the Years 7–8 criteria: hypothesis *If the [IV] is …, the [DV]
  will …* (reason optional); aim *To investigate the effect of changing
  [IV] on [DV]*; at least two controlled variables; risk tables
  Risk / Prevention / Responding; THUD tables; the faculty method
  checklist. Two deliberate departures (Kodie's call): graphs teach both
  joining the points and a line of best fit, moving students to a line of
  best fit quickly, and conclusions quote numbers to back the trend.
- Scope & Sequence changed with this (23 Nov): T1 W9 L1 is the energy
  audit; Sep Tech W3–W7 reordered so every lab follows its theory lesson
  and Filtration (W6) comes before the EPI. The Separation unit plan
  (`tools/planner-data/separation-techniques.json`) follows the new order,
  numbered 1–18 with the CATs unnumbered, and links each row to its page in
  the A5 lesson books or the experiment booklet (24 Nov).

Still to do *(Kodie, 2026-11-24)*:

- [ ] **Great Green Mix Up** (Separation Exp 9) was written without the
      faculty sheet; check the mixture against it. **S**
- [ ] Teacher (red answer) copies of every experiment and lesson booklet. **L**
- [ ] Assessments, kept out of the public repo: Particle Model CAT, Water
      Cycle + Resources topic test, Separation CAT (Test), rock-salt EPI
      booklet. **L**
- [x] **Website pass** (one pass, deferred by Kodie): Particle Model,
      Water Cycle + Resources and Separation, and the sitemap. **L**
  - [x] **Separation done (8 Dec 2026).** `year7-science/separation/`:
        unit page on the shelf (cover linked, `wb-sep` = green; the empty
        Coming soon row is gone), 18 decks, one per lesson (3, 6, 9, 11,
        13, 14, 15, 17 and 18 are Experiments 1–9 from the experiment
        booklet; 14 is the stretch lab), `questions.js` (deck 0 is Lesson
        1's warm-up on particles and states from the Particle Model), lesson
        symbols from `tools/separation_symbols.py` (the nine theory lessons
        follow `booklet/art/sym.tex`), booklet views from
        `booklet/a5/book1-pages/`, `book2-pages/` and `booklet/pages/`, and
        each lesson deck's Going further names its Advanced topic. Page
        numbers on the unit page are plain text (two A5 books). The unit
        plan moved from `tools/planner-data/separation-techniques.json` to
        `separation/planner-data.json` (slug `separation`, no `linkBase`),
        with deck links and its A5 page ranges fixed; it now builds
        `planner.html`. `tools/planner-data/` is empty. Still placeholders
        in the plan: the RiskAssess links, the test paper and the rock-salt
        EPI booklet. Two new interactives with student pages: the
        solubility lab and the chromatography lab.
  - [x] **Water Cycle + Resources done (7 Dec 2026).**
        `year7-science/water-resources/`: unit page on the shelf (cover
        linked, `wb-water` = navy), decks 1–6 (one per lesson; 2 and 6 are
        the experiment-booklet practicals), `questions.js` (deck 0 is
        Lesson 1's warm-up on changes of state from the Particle Model),
        lesson symbols from `tools/water_symbols.py`, booklet views from
        `booklet/a5/pages/` and `booklet/pages/`, and each lesson deck's
        Going further names its Advanced topic. The unit plan moved from
        `tools/planner-data/water-cycle-resources.json` to
        `water-resources/planner-data.json` (slug `water-resources`, no
        `linkBase`), with deck links and its A5 page ranges fixed; it now
        builds `planner.html`. Still placeholders in the plan: the two
        RiskAssess links and the topic test paper. `wb-sep` (green) is in
        tokens.css ready for Separation.
  - [x] **Particle Model done (5 Dec 2026).** Nine 2027 decks, one per
        lesson (3, 6 and 9 are the experiment-booklet practicals; Lesson 4
        merges the old decks 4 and 5; the old deck 6, Limits of the Model,
        is Advanced Topic 2 now and its deck is gone). Booklet views read
        `booklet/a5/book1-pages/`, `book2-pages/` and `booklet/exp-pages/`
        (`tools/booklet_images.py --out`); each deck's Going further names
        its Advanced topic. Unit page rebuilt for 9 lessons over 3 weeks,
        tabs for Lesson Books 1–2 and the Experiment booklet; its page
        numbers are plain text (two A5 books, so no `data-label`).
        `questions.js` re-keyed to the 2027 lessons (old 5 merged into 4,
        old 6 dropped except three questions, new banks for 5–9). Planner:
        deck links and A5 page ranges fixed; the optional extras now point
        at Advanced Topics 2 and 5. Not touched: the A4 master
        `Particle_Model_Lesson_Booklet_Yr7.pdf` and `booklet/pages/` are no
        longer linked from anything; symbols l5, l6, l8, l11, l12 and l14
        are unused (the 2027 lessons reuse l1–l4, l7, l9, l10, l13, l15).
  - [x] **S.S.S done (5 Dec 2026).** `year7-science/science-skills/`: unit
        page on the shelf (first cover, `wb-skills` = navy), decks 1–6 (one
        per lesson; 2, 3 and 6 are the experiment-booklet practicals),
        `questions.js` (deck 0 is Lesson 1's warm-up; deck 5's bank is also
        the 10-question safety quiz at the end of Lesson 5), lesson symbols
        from `tools/skills_symbols.py` (site only — the booklet keeps
        `booklet/art/sym.tex`), and the unit plan moved from
        `tools/planner-data/` to `science-skills/planner-data.json` so it
        gets `planner.html`. Booklet views: lesson decks use
        `booklet/a5/pages/`, practical decks `booklet/pages/` (experiment
        booklet); page numbers are plain text, checked against the committed
        PDFs (the `.aux` files are older and put a few boxes a page early).
        No Part D / Year 8 slides: each lesson deck ends by pointing at its
        Advanced Science Skills topic instead. Still open for S.S.S: lesson
        worksheets for L1, L4, L5, and a recorded (not in-deck) safety quiz
        if the faculty wants marks kept.
- [x] **2027 decks for Ecosystems, Forces and Space**, in teaching order,
      on the A5 lesson books and the experiment booklets. **L**
  - [x] **Ecosystems done (8 Dec 2026).** `year7-science/bio-ecosystems/`:
        decks 1–11 rebuilt on Lesson Books 1–3 (`booklet/a5/book1-pages/`,
        `book2-pages/`, `book3-pages/`) and five experiment decks
        `exp1.html`–`exp5.html` on the experiment booklet
        (`booklet/exp-pages/`), each shown beside its lesson on the unit
        page (E1 with Lesson 1, E2 with 4, E3 with 5, E4 with 8, E5 with 9).
        Experiment symbols `e1`–`e5.svg` from `tools/ecosystems_symbols.py`
        (`write_all()` in `unit_symbols_common.py` takes a `prefix` now).
        Each lesson deck's Going further names its Advanced Ecosystems topic.
        Unit page rebuilt in 2027 weeks (T2 W9 – T3 W4) with tabs for the
        three books and the experiment booklet; the old worksheets, quiz,
        portfolio, profile, 2026 booklet and staff pages are all still
        linked. Planner: A5 page ranges, deck titles, experiment deck links
        and notes fixed. `questions.js` unchanged (decks 1–11; the
        experiment decks quiz their lesson). Two new interactives with
        student pages: the food web lab and the quadrat lab. Not touched:
        the A4 `booklet/pages/` images are no longer used by any deck.
  - [x] **Forces done (8 Dec 2026).** `year7-science/forces/`: lesson
        decks 1, 2, 4, 5 now on Lesson Book 1 (`booklet/a5/book1-pages/`)
        and 7, 9, 12 on Book 2 (`book2-pages/`); each "Above level" Part D
        slide became one Going further slide naming its Advanced Forces
        topic and page. Decks 11 and 14 are Advanced Forces 2 Topics 6
        and 7 (`booklet/a5/adv2-pages/`), labels renumbered 11.x → 6.x and
        14.x → 7.x (old Extensions 11.14–11.19 = Tasks 6.21–6.26; Extension
        14.11 = Task 7.18). Lab decks 3, 6, 8, 10, 13 rebuilt on the experiment
        booklet (`booklet/exp-pages/`, Experiments 1–5, Tasks n.1…), keeping
        the old figures, the lever sim and the worked examples. Deck 15
        (trebuchet planning) only had its week changed. Two new
        interactives with student pages: forces and motion, and
        projectile range. Unit page in 2027 weeks; planner page ranges,
        book split and deck links fixed. Not used any more by a deck: the
        A4 `booklet/pages/` images. Not touched: the `-1.pdf` copies of the
        A5 books (they add Notes pages).
  - [x] **Space done (8 Dec 2026).** `year7-science/space/`: decks 1–7
        now on the at-level Lesson Book (`booklet/a5/book-pages/`), and
        the above-level decks 8–10 on Advanced Space Topics 3–5
        (`booklet/a5/adv-pages/`, old sections 8.x–10.x = 3.x–5.x). The
        Year 8 slides became one Going further slide naming its Advanced
        Space topic in decks 1, 3, 4, 5 and 6 (retitled "Going further" in
        the rest), and "Your turn" slides are We do. Two experiment decks
        on the experiment booklet (`booklet/exp-pages/`): `exp1.html` The
        Angle of Sunlight with Lesson 2, `exp2.html` Impact Craters with
        Lesson 5, symbols `e1`, `e2` from `tools/space_symbols.py`. Unit
        page in 2027 weeks (T4 W6–8; Lesson 4 under Optional, the 2026
        booklet and worksheets under "From the 2026 unit"); planner now
        names the real books (it pointed at a Book 1 and Book 2 that were
        replaced), with their page ranges, Going further rows and the
        experiment decks.
  - [x] **Space rewritten in the 2027 shape (8 Dec 2026, Kodie: "Rewrite
        please").** Two at-level books on the shared A5 pipeline
        (`make_a5.py`, `a5-style.tex`, `a5_levels.py`, `fill_a5.py`,
        `a5_finish.py`): Book 1 Lessons 1–4 (56 pp), Book 2 Lessons 5–7
        (44 pp), each lesson vocabulary · A reading · B worked examples
        each with a We do · C practice · D above level. Lessons 6 and 10
        trimmed to one period (Kodie's call): Lesson 6's mission history
        stays in its reading, collision energy and mission evaluation are
        Advanced Space Topic 2; Lesson 10 is stars and galaxies, and its
        telescopes/spectrum half is Advanced Space Topic 6 (no deck).
        Advanced Space now 6 topics, 72 pp. Decks 1–10 regenerated from
        `gen/sp_deck*.py` on the new books (page images `book1-pages`,
        `book2-pages`, `adv-pages`), checked at 1280 × 720 and 1366 × 768
        with nothing over. Unit page, planner and print list on the two
        books. The single `Space_Lesson_Booklet_Yr7_A5.*` is superseded.
        Facts corrected on the way: Kulin calendar has seven seasons;
        Parkes relayed most (not the first) of the Moon-walk pictures;
        Barak did not assist Stanbridge; Wajarri Yamaji. The Emu in the
        Sky screenshot (unknown source) was dropped. The 2026 answer key
        and worksheets are unchanged; the new books' answers are on the
        decks' answer slides only.

### Landed — Forces catch-up summary: deck + workbook (22 Nov 2026)

For a Year 7 class that is well behind: the whole Forces unit in **three
lessons**, aimed at the CAT. `year7-science/forces/summary-deck.html` (42
slides, one deck with three lesson dividers) and
`forces/booklet/Forces_Summary_Workbook_Yr7.tex` + `.pdf` (29 pages, page
images in `booklet/summary-pages/`). Linked from the Forces index under
*Student resources*.

- **Lesson 1** Forces and Newton's laws (old Lessons 1–6) · **Lesson 2**
  Energy, levers and projectiles (7–14) · **Lesson 3** the investigation
  skills (15–18), ending in a practice test. Each lesson: Key vocabulary →
  the big ideas (every Worked Example followed by a We do) → Practice → CAT
  check (tick-box + short answer, written like the test paper). Formula sheet
  and "I can" checklist on the last page.
- **The practice test uses a new data set** (Jordan: long-arm length
  0.30–0.50 m, counterweight 800 g, one odd result at 0.40 m) so it gives away
  neither the real test's Section A (counterweight mass) nor Section B
  (beanbag mass). Modelled numbers, same shape as the investigation's.
- **Preamble copied** from the Lesson Booklet (same macros, keys `s1.*`–`s3.*`,
  dotted-thirds ruling, `fill.py`). Additions at the top of the body: `\mcq`,
  `\sumpart`, `\catq`, `\chip`, an unbreakable `workedex`, and `\needspace`
  guards on `\task` / `\pt` so a question never strands its box. Build:
  `python3 fill.py Forces_Summary_Workbook_Yr7`.
- The deck's booklet views carry `data-label`s, so
  `python3 tools/booklet_pages.py year7-science/forces/summary-deck.html`
  maintains them (36 numbers, all matching). Re-run it and
  `booklet_images.py … --out …/summary-pages` after any workbook change.
- Diagrams reused from decks 1, 2, 7, 9 and 12 and the booklet's TikZ macros;
  one new SVG (model line graph, Lesson 3).
- **No teacher copy.** Every We do, Practice and CAT-check answer is on a
  reveal in the deck instead. A `_Teacher.tex` wrapper with `\defans` for the
  `s*` keys would be the next step if one is wanted.
- The container's TeX Live stops at `\end{document}` on an undefined
  `\Hy@PageAnchorSlide` (the full Lesson Booklet does too); the workbook
  defines it empty when missing, which is harmless elsewhere.

### Landed — Forces Trebuchet Investigation Test rubric (11 Nov 2026)

`year7-science/forces/rubric.html` (a copy of the Space shell, theme
science) + `rubric-data.js` mark the Lesson 18 open-booklet test. Built from
the staff-only paper and key in Kodie's `7 Science/Forces/Trebuchet_Test/`
(still kept out of the repo): 14 questions, 37 criteria, 41 marks
(A 12 · B 20 · C 9). Five strands, one skill per band: launch physics
(VC2S8U15), variables (VC2S8I02, top band 3), processing data (VC2S8I04),
graphs and patterns (VC2S8I05, top band 3), evaluating (VC2S8I06).
Section C questions sit only in band 4; descriptors name skills, never
answers. Linked from the Forces index Planning section ("Not
password-protected", like Space) and listed in the marker's and builder's
`data-examples`. `validateRubric()`: no errors, no warnings. Rendered in
Chromium with the demo class on every tab. The rubric follows the 2026
paper (counterweight mass as the variable); if the 2027 EPI CAT replaces
the test, it needs its own rubric file.

### Landed — empty bands allowed, greyed out (2 Nov 2026)

A test rarely has a question for every band of every strand, and forcing a
full ladder made teachers invent questions. Now:

- **Engine** (`assets/js/rubric.js`): a band with no question is a
  *warning* ("bands 1, 3 have no question, so they are greyed out and can't
  be awarded"); only a strand with no questions at all is an error. An
  empty top band adds "Nobody can reach band N — lower the strand's highest
  band instead". `strandResult()` builds the ladder from bands that have
  evidence, so each missed question below the top drops one *real* band and
  skips empty ones. Overrides list only bands with evidence. Print,
  reference and group sheets already greyed these cells (`td.na`).
- **Builder**: empty band panels are hatched (`.bband.bempty` — not
  `.empty`, which is the marker's centred empty-state class) with "no
  question — greyed out on the rubric, can't be awarded"; the coverage grid
  says "empty — greyed out"; default next-step phrases skip empty bands to
  the next band that has a `can` phrase.
- Tests: marker suite has an "empty bands are allowed" section (penalty
  skip, print cells, override options, top-band advice); builder suite
  checks the warning and three hatched panels. Space is unchanged — it has
  no empty bands.

### Landed — one skill per descriptor in the builder (2 Nov 2026)

Kodie spotted default descriptors carrying six or more skills — e.g. the
whole Level 6 Number standard joined with semicolons. Two causes: the
defaults joined every sentence for the sub-strand, and VCAA's sentences (and
content descriptions) bundle skills themselves. Now `splitSkills()` breaks
text into discrete skills (his Level 6 example gives exactly nine; the rules
were checked against every one of the 195 standard sentences), the columns
show skills, each default band takes the single closest skill (blank where a
level has nothing relevant), a code's own skills can be chosen as the
strand's focus or split into a strand each, and the Check tab flags a
descriptor with more skills than questions behind it. Builder tests 125.

### Landed — rubrics in use are protected (2 Nov 2026)

Until now, editing a rubric after a class was part-marked could lose marks
silently: on load the marker skipped any mark whose question was gone or that
exceeded a lowered maximum, and any override for a removed strand. Now the
marker sets those aside (`parked` on the student, kept in saves, shown with
the reason, restored automatically when the question returns) and says what
changed between the version the class was marked on and this one. The
builder spots a class marked on the rubric in this browser and lists, on the
Check tab, every change that would touch its marks, with counts; removing a
question with marks asks first; such changes bump the rubric's `version`.
`rubricDiff()` lives in rubric.js so both tools agree. Tests: marker 72
checks (a v1 class opened on a v2 rubric loses nothing and round-trips back),
builder 108 (the builder's warning counts match what the marker then sets
aside).

Still open from the same request: the **Particle Model rubrics** need their
investigation booklets, still to be written. (The Forces rubric landed on
11 Nov 2026 — see below.)

### Landed — default statements + statement bank in the builder (2 Nov 2026)

Kodie asked for default statements; he chose band descriptors, comment
phrases, the band 0 first step and a reusable bank. A strand linked to a code
can be filled from its Towards / At / Above sentences (automatically when
started from the picker); only empty boxes are filled. Wording stays VCAA's,
reframed as "Can …" / "… can now …". Untouched defaults, and two bands with
the same descriptor, are listed as warnings on the Check tab. The bank keeps
a teacher's own statements in the browser and moves between people as a
`.json` file. `test-rubric-builder.js` now 97 checks.

### Landed — Towards / At / Above standards in the builder (2 Nov 2026)

Kodie asked whether the achievement standards could be grouped into Towards,
At and Above. A VCAA standard describes only the expected standard at the
end of a level, so splitting one three ways would be invented. Instead the
builder reads the continuum: Towards is the level below's standard, At the
code's own level, Above the level above, each narrowed to the linked code's
sub-strand (Science) or strand (Mathematics), and each click lands in the
matching band. Added the Foundation–6 charts (Levels 5 and up kept) so Level
7 and Levels 7–8 have a Towards — now 263 content descriptions. Science
sentences are tagged to sub-strands by shared words with an in-order rule; all
74 were read by hand and one correction lives in `SUB_OVERRIDES`. Level 10A
has no standard, so its content descriptions stand in, labelled.
`test-rubric-builder.js` now 74 checks, including nine hand-checked tag
anchors and the columns for VC2S8U14, VC2M10A04 and VC2M7N01.

### Landed — rubric builder (1 Nov 2026)

`tools/rubric-builder.html` (+ `assets/js/rubric-builder.js`) writes rubric
files for the marker: Task → Strands → Questions → Check & export, with live
validation (the marker's own `validateRubric()`, loaded via
`RUBRIC_NO_BOOT`), a booklet paste for question lists, an evidence-by-band
grid, and *Open in marker* / *Edit in builder* hand-offs both ways. Opening
the Space rubric and exporting it gives back the identical file.

Curriculum: `assets/js/vc2-curriculum.js` — 198 content descriptions and the
achievement standards for Science 7–10 and Mathematics 7–10A — generated by
`tools/build-curriculum.py` from VCAA's scope-and-sequence charts (Kodie
downloaded them; VCAA's site is blocked from the tooling). CC BY-NC 3.0 AU;
the attribution line travels into any rubric using a VC2 code. Checked
against an independent pandoc reading of the same charts: all 198 codes, all
198 descriptions and all 30 achievement-standard paragraphs match word for
word (one differs only in equation spacing). The charts hold three traps the
script handles: π stored as an Office Math object (a plain text dump gives
"between  and the circumference"), `y = cos x` whose brackets are an equation
delimiter, and Mathematics splitting each level's standard across its strand
tables. The `.docx` inputs live in `tools/vcaa/`, gitignored.

`tools/test-rubric-builder.js` (59 checks): round trips, a rubric built from
scratch through the form then booted in the marker, booklet paste formats,
escaping, the picker, and the curriculum data. All three rubric suites pass;
checked in Chromium.

### Landed — shared rubric engine + generic marker (1 Nov 2026)

`year7-science/space/rubric.html` is now a shell. The engine is
`assets/js/rubric.js` + `assets/css/rubric.css`, the Astronomy Test rubric is
plain JSON in `space/rubric-data.js`, and `tools/rubric-marker.html` (with
`assets/js/rubric-open.js`) opens **any** rubric file or saved class. A
starter rubric to adapt is `tools/rubric-starter.json`. Tier 1 of
Kodie's "teachers build their own rubrics" idea; tier 2 is the builder
in Tier 5.

- The engine was moved out by an exact-replacement script (every splice
  asserted once), not retyped. The old and new pages rendered from the same
  demo class: comments (all three lengths), comment pane and teaching
  groups are **byte-identical**. Everything else differs only where a
  hardcoded hex became a token class, or "question"/"test" now comes from
  the rubric's `noun`.
- **`validateRubric()`** now does what `check_marks()` and the builder's
  asserts did, for any rubric: complete band ladders, weights equal to
  marks, total, ids and references, comment phrases for every band. A
  failing rubric shows its problems instead of a marker.
- Saves carry their rubric; a page with a different rubric refuses them.
  Space keeps `astronomy-rubric:v1` and save v2, so part-marked classes and
  old save files still open.
- Retired: `tools/build_space_rubric.py`, `space_rubric_data.py`,
  `space_rubric_analysis.py` (re-running them would have rebuilt the old
  page over the new one), plus a committed `.pyc` of the data module.
- `test-space-rubric.js` (65 checks) now inlines the page's local scripts;
  new `test-rubric-marker.js` (57 checks) breaks each of 19 validation
  rules on purpose, injects markup into every rubric field, marks the
  starter end to end and drives the generic page's open / save / switch
  flow. Both pass; rendered and checked in Chromium.
### Landed — Algorithmics U4 AOS 2 additional topics (4 Nov 2026)

Four new topic decks in `year12-algorithmics/unit-4/slides/`, linked from the
Week 9 card of the Unit 4 hub under an **Additional topics — AOS 2** legend
(Kodie's call to put them there rather than in a section of their own):

- `U4P01-astar.html` — \(f = g + h\), pseudocode, a traced 8-node instance
  (A* expands 4 nodes, Dijkstra all 8), admissibility, an overestimating-h
  counterexample; VCAA 2023 A Q8 (maze)
- `U4P02-knapsack.html` — brute force, the subset search tree and
  backtracking, three greedy rules that all miss the optimum, the DP table
  with traceback, pseudo-polynomial; VCAA 2022 B Q7a–b (Rosa's instance)
- `U4P03-tsp.html` — decision vs optimisation, \((n-1)!/2\) growth,
  nearest neighbour on six towns (30 km) and one 2-opt move to the optimum
  (27 km); VCAA 2022 A Q9, 2021 B Q8a, 2020 B Q12b
- `U4P04-graph-colouring.html` — chromatic number, 2-colouring in P vs
  \(k \ge 3\) NP-complete, the gym timetable model, greedy colouring and its
  order dependence (3 vs 4 blocks on one graph), backtracking, annealing;
  VCAA 2023 A Q20, B Q10b–d

Named `U4P0n` ("additional topic n of 4") rather than U4T18+, so the T1–T17
teaching sequence and its "Topic n of 17" title slides stay true. Every
worked example (traces, DP table, tours, colourings) was generated from and
asserted against code before the figures were drawn. No inline `style=` or
hex outside SVG. Rendered in Chromium at 1600×900 and 1280×720 with every
reveal open: no slide overflows.

### Landed — Space rubric Analysis tab (22 Oct 2026)

A new **Analysis** tab in `year7-science/space/rubric.html`, built from the
marks already in the grid (nothing new is stored):

- tiles: students marked, class mean, median, range, % of parts not attempted
- spread of totals in five-mark bins, with the class mean marked; hover a bar
  for who is in it
- bands by strand (and overall level) as 100% stacked bars, with a table view
- question by question in paper order or lowest-facility first: mean,
  facility (blank counts 0), % demonstrated (≥ half), % not attempted, and
  flags for under 50% facility (*Reteach*) and 25%+ skipped (*Often skipped*)
- *Print analysis* (3 A4 pages for a full class) and a question-analysis CSV

Content in `tools/space_rubric_analysis.py`; `add_analysis()` in the builder
splices it, every splice asserted. Chart colours are new tokens
`--c-chart-band-0..4` (see tokens.css for why the cell tints can't be reused).
Eight new checks in `test-space-rubric.js`; rendered and checked in Chromium
at desktop and phone width, and in print.

### Landed — Space rubric takes marks, not ticks (21 Oct 2026)

`year7-science/space/rubric.html` — each grid cell is now a number box for
that part's mark, out of the figure under its column heading. Blank = not
attempted, 0 = attempted and wrong, half marks allowed (`1.5`, `1½`). Enter
moves down the column. A new **Mark** column shows each student's total out
of 50, and the printed sheet's overall line gives the score.

Bands still come from the evidence: a part counts towards its rubric cell at
half its marks or more (Kodie's call). Allocations are read off
`CAT_5_Astronomy_Test_2026_FINAL.pdf` and recorded, with the reasoning for
each split, above `CRITERIA` in `tools/space_rubric_data.py`.

- **The paper's Q7 header says "(11 marks)"** but its parts sum to
  4+1+1+1+1+1+1+2 = 12, and 12 is what makes the paper total 50. The tool
  uses 12. Fix the header on the paper.
- **Q11's diagram/explanation split isn't on the paper**; 2 + 2 is assumed.
  Change `max` on Q11a/Q11b if the marking key says otherwise.

Save format v2; v1 tick files and autosaves convert on open. CSV columns
hold the mark (headings now read e.g. `Q7 (a) /4`); a `y` reads as full
marks. 58 checks in `tools/test-space-rubric.js`, all passing, and the grid
and print view checked rendered in Chromium. bio's rubric is unchanged.

**Fixed 22 Oct — pronouns.** Both ways in dropped every pronoun to "they":
the class-list roll still read bio's third column, and the CSV import still
passed bio's species argument into Space's `newStudent(name, pron)`. Both now
go through `pronOf()` (whole-word: "her" no longer reads as "he"). The CSV
template and export lose the Species column; an old file that has one still
imports. Four new checks in `test-space-rubric.js`, confirmed to fail against
the old code. bio's own roll has the same "her" → "he" quirk (bio unchanged).

### Landed — red answer copy for Revision Worksheet 1 (21 Oct 2026)

`year7-science/space/worksheet-revision1-solutions.html` — the Revision 1
sheet with answers written into its own furniture, in the same red overlay
as the other Space answer copies. 51 written-in answers, 19 written-on line
blocks, 42 marking notes carrying the mark split and the common errors.
Linked from **Staff only** on the unit index.

**Both copies come out of one file now.** `tools/revision1_worksheet.py`
grew an `ANSWERS` flag and `--student` / `--answers` / `--both`; the
question wording exists once, so the key cannot drift from the sheet the
way a hand-copied one does. The student copy rebuilds byte-identical,
which the build asserts, along with the overlay never leaking into it.

Answers are the deck's own — every one lifted from the matching answer
slide (4, 7, 9, 11, 14, 16, 19, 21, 23, 25) and the source slide named in a
comment — so the key marks what the class was actually shown rather than a
second derivation of it.

Two checks, because one of them is the one that failed last time:

- `verify()` **strips the overlay back off and requires the student
  sheet's markup exactly.** Counting filled slots would not catch an
  answer that ate a question, a question missing from one copy, or a
  `data-lines` changed under an answer. It also names the deliberate
  blanks: the exit self-rating column is the student's own judgement.
- `tools/test-revision1-worksheet.py` breaks each defect class in turn and
  **requires `verify()` to raise** — 7 of 7 caught. A check nobody has
  seen fail is not evidence; that is exactly how the rubric shipped with
  12,600 characters missing and a green build.

**Fixed while building it: `revision1.html` slide 25 drew the orbit as a
3:1 ellipse with the Sun at its centre** — on the model-answer slide whose
fourth mark is *"says explicitly that it is not caused by distance"*. It is
now a circle (r=155) with both Earth positions exactly on it, asserted by
computing each Earth's distance to the Sun. This is the second time this
figure has been drawn that way in this repo (Space deck 2 slide 7 was the
first), so CLAUDE.md's circular-orbit rule now says plainly that it covers
every hand-drawn orbit, not just `seasonsim`. The figure also gained
per-position captions, lost a duplicated loose caption in favour of a
`.figcap`, and took `.graph-card.narrow` so the squarer aspect does not
make the slide taller than it was.

Also fixed: the one `style="color:#C2410C"` the port left behind, now
`var(--cas)` — the system's Year 8 / extension colour, matching `.y8box`.

`check-gated.js` flags the new page as **PLACEHOLDER** until Kodie encrypts
`worksheet-revision1-solutions-payload.html` through `tools/staff-crypt.html`
and pastes the emitted line over the placeholder. The shell keeps any real
`var BLOB` already present, so rebuilding afterwards does not wipe it.

Rebuild with `python tools/revision1_figs.py && python
tools/revision1_worksheet.py --both && python
tools/test-revision1-worksheet.py`.

**Not verified:** parts 1, 3, 7, 8 and 10 of the answer copy have been
looked at rendered. Parts 2, 4, 5, 6, 9 are built by the same helpers and
the round trip proves their wording, but nobody has seen them on paper.

### Landed — CAT revision lesson 1 + its worksheet (20 Oct 2026)

`year7-science/space/revision1.html` (26 slides) and
`worksheet-revision1.html`, the fill-in sheet that goes with them, plus the
original `Space_CAT_Revision_Worksheet.pdf` kept beside it as a download.
Both linked from a new **Revision** section on the unit index, placed so a
second revision lesson drops in beside the first.

**The deck was a port, not a drop-in.** The source was a slide export: 688
inline `style=` attributes, 53 hardcoded hexes, 24 inline SVGs, its own
1920x1080 scaling script, and `.slide` as the only class — everything else
styled by element. `tools/revision1_build.py` maps by the *role* the inline
style encodes rather than renaming classes, because there were no classes to
rename. Result: 0 inline styles, 0 per-page `<style>`, and the only hexes
left are illustrative (Sun gold, lit/unlit Moon, planet hues), which is what
CLAUDE.md asks for.

Three things the port had to get right, each of which broke first:

- **The source bodies already ended with `</section>`.** Adding another
  closed `<main>` early and flattened all 26 slides into one scrolling
  column — every slide's teacher notes stacked on top of each other. Caught
  by counting openers against closers: 26 against 51.
- **Figure labels were absolutely positioned over the SVGs** in canvas
  coordinates. Stripping that positioning — which the rest of the port does
  — dropped them out of the pictures and left them as loose sentences
  underneath. The container is `width:Wpx;height:Hpx` and the figure's
  viewBox is `0 0 W H`, so the coordinates transfer straight into the SVG as
  `<text>`, which also makes them scale with the figure.
- **Labels coloured for a dark slide vanish on paper.** In the worksheet
  every figure label is ink with a white halo (`paint-order="stroke"`), so
  it reads on blank paper and on a dark fill alike.

A text-coverage check fails the build if any visible string from the source
is missing from the output — the lesson from the rubric, where a splice
quietly deleted 12,600 characters and the checks could not see it. The one
deliberate exception is the cover, hand-authored to the house title-slide
pattern (`.eyebrow`, `h1`, `.subtitle`, `.head-meta` pills, `.start-hint`).

The worksheet reuses the deck's figures rather than redrawing them
(`tools/revision1_figs.py` lifts and greyscales them), so sheet and slides
cannot drift apart. It deliberately carries **no sheet total**: the source
marks some tasks and not others, because the unmarked ones are practice, and
a total over a mixed sheet would mean nothing. Every other worksheet in this
unit does carry one.

Checked: the Moon phase figure is **southern hemisphere** — the lit arc
sweep flags put waxing on the left — matching the booklet figure corrected
on 15 Oct and the `orbit.js` default.

New shared component: `.part-title .pt-meta` in worksheet.css, the quiet
note after a task title saying how the task is done ("pairs", "on your own",
"show all working").

Rebuild with:

```bash
python tools/revision1_build.py       # the deck
python tools/revision1_figs.py        # lift + greyscale its figures
python tools/revision1_worksheet.py   # the worksheet
node tools/build-sitemap.js && node tools/check-links.js
```

**Not verified:** I have looked at the title slide, slides 2–5, 12–13 and the
worksheet's first four tasks rendered. The remaining slides are built by the
same mapping and the text check proves nothing was lost, but nobody has seen
them on a projector yet.

### Landed — Space rubric ungated (19 Oct 2026)

`space/rubric.html` is now a plain page: no `var BLOB`, no lockscreen, the
tool inline. `tools/build_space_rubric.py` writes the finished page rather
than a payload for staff-crypt, and deletes the old `rubric-payload.html`.

**Why.** Gated, every content fix cost a decrypt / edit / re-encrypt / paste
round that could not be checked until after it shipped. Four of those in a
day, three for defects a glance at the rendered page would have caught: a
broken build that threw on boot, a back link reading "Biodiversity &
Ecosystems", and a CSV exporting as `-ecosystem-marks.csv`. The marks and
student names live in `localStorage`, never in the page, so the lock only
ever covered the criteria and band descriptors — which a student arguably
benefits from reading. bio's rubric has been ungated since 8 Oct anyway.

Consequences handled:

- `data-nosearch` on `<body>` keeps it out of `searchindex.js`. Its visible
  text is the CAT 5 mark scheme in outline, and the grid is rebuilt by JS so
  the indexer would only capture a static shell — the same reasoning that
  excludes the orbit/season/binomial/lever widgets. Still in the nav tree,
  still reachable by anyone with the link. Drop the attribute and rebuild
  the sitemap to make it searchable.
- The index card moved out of *Staff only* (whose subtitle promises a
  password) into *Planning & marking*, renamed from *Planning*, with the
  note that marks stay in your own browser.
- `check-gated.js` keys off `*-payload.html`, so deleting the payload
  retires the page from its checks with no change to the tool.
- `tools/test-space-rubric.js` now loads `rubric.html` whole instead of
  injecting a decrypted payload — closer to what actually ships.

If it is ever gated again: the shell is at `rubric.html` in `62a193d`, and
**it will not work as-is** — it used the single-layer `{salt, iv, iter, ct}`
unlock and cannot open a v2 blob. Take the v2 implementation from
`worksheet-revision-solutions.html`.

Also fixed in this pass, all found by looking at it rendered rather than
testing it: the masthead back link said "Biodiversity & Ecosystems"; the CSV
downloaded as `<class>-ecosystem-marks-<date>.csv`; and a replacement of
mine had produced "the Year 7/8 Year 7 Space unit". The builder now sweeps
the whole page body for bio wording instead of checking a handful of named
strings.

### Fixed — Space rubric shipped broken, and why the checks missed it (19 Oct 2026)

The first build of `space/rubric-payload.html` was **missing ~12,600
characters** and threw `ReferenceError: restore is not defined` on boot. The
page unlocked, drew its tab bar and panel headings, and then stopped — so it
looked like a rubric with no rubric in it. Kodie found it by opening it.

Cause: a splice in `tools/build_space_rubric.py` anchored on
`const rows = [`, which occurs **three times** in bio's payload. It matched
the first (inside `exportCSV`) and deleted everything from there to the end
of `demo()`, taking `persist`, `restore`, `demo`, `importCSV`, `importJSON`,
`parseCSV` and `handleFile` with it. `span_of()` asserted that its *end*
literal was findable but never that its *start* was unique — unlike
`sub1()`, which did check.

**The checks could not have caught it.** They extracted the script and cut
it at the render functions to get a DOM-free slice to run under node. Every
deleted function lived below that cut. The slice passed, and passed
honestly — it just could not see the half of the file that was gone. A test
that only exercises the part you kept proves nothing about the part you
spliced.

Three things now stand between this and a repeat:

- `span_of()` asserts its start literal is unique, and the demo splice is
  anchored with a new `function_span()` that finds `function demo(` and
  walks braces instead of matching indentation.
- The builder diffs the set of top-level functions against bio's and fails
  if any vanished that it did not mean to remove, then explicitly confirms
  `restore`, `persist`, `demo`, `renderAll` and `boot` all still exist.
- **`node tools/test-space-rubric.js`** boots the payload in jsdom exactly
  as `rubric.html` does after unlocking, then drives it: enters a class,
  cycles ticks through successful / not-attempted / clear, marks a student
  out and checks the bands, comment, teaching groups and printable rubric,
  and round-trips the autosave. Run it after every rebuild. Needs
  `npm install jsdom`.

Found while fixing it: the autosave key was still bio's
`"ecosystem-rubric:v1"`, so a teacher with both rubrics open in one browser
would have had them share a single localStorage slot and silently overwrite
each other's marks. Now `"astronomy-rubric:v1"`.

Two traps the harness itself hit, noted in its header: `boot()` is async, so
it must be settled before the UI is driven or `demo()` lands on top of the
test's class; and `applyRoll()` deliberately keeps the marks of any student
already listed by name, so a test roll must not reuse the demo's names.

**Kodie must re-encrypt**: the blob pasted in on 19 Oct was made from the
broken payload. Re-run `tools/staff-crypt.html` against the rebuilt one.

### Landed — Space CAT 5 rubric & report generator (19 Oct 2026)

`year7-science/space/rubric.html` — the Astronomy Test marking tool, built
on bio's rubric engine. Staff-gated, on the design system
(`tokens.css` + `solutions.css`, `theme-space`, shared `.lockscreen`),
linked from the unit index under *Staff only*.

**The engine is shared; only the data differs**, so
`space/rubric-payload.html` is generated by `tools/build_space_rubric.py`
rather than hand-written. Every splice asserts it matched exactly once, so
a future change to bio's engine surfaces as a build failure instead of a
quietly half-converted file. The builder also strips bio's per-student
species (name + optional pronoun is all a written test needs) and bio's
Part D closer, which keyed on a strand `s7` that Space has no equivalent of
and would otherwise have sat there as dead bio prose.

**Six strands, one per topic taught**, weighted by the test's own marks —
9 + 12 + 11 + 12 + 3 + 3 = 50 — so the overall level is weighted exactly as
the paper is. 34 tickable criteria across the 11 questions. The two
3-mark strands (First Nations astronomy, space sustainability) use
`maxBand: 3` rather than being padded to four levels on three marks.

Three things learned that apply to any future rubric:

- A strand needs a **complete band ladder to its own `maxBand`**.
  `topCell()` walks down from `maxBand` and `missedBelow()` penalises
  gaps, so one empty band in the middle silently caps that strand. There
  is now a test for it.
  *(Superseded 2 Nov 2026: empty bands are now allowed and greyed out — penalties step past them.)*
- bio ranks strengths on `band/maxBand`, which only works when every
  strand shares a `maxBand`. Here band 2 of 3 (0.67) beat band 2 of 4
  (0.50), so a student at band 2 across the board was told their
  strengths were the two 3-mark questions. Strengths now scale by
  `√weight`, and next steps rank on the **gap** rather than the same
  figure — using one figure for both makes a low-`maxBand` strand come
  out as a strength and a next step at once.
- The unlock guard has to test `BLOB.ct`, not `BLOB`. A placeholder blob
  is a truthy object, so bio's `!BLOB` check reports "Incorrect password"
  when the real fault is an unencrypted payload.

Verified by running the engine under node with a DOM shim: band ladders
complete, weights summing to 50, full marks giving top band on every
strand, the developmental penalty still biting (band 4 alone awards 0),
the unassessed case handled, and generated comments free of
`{their}`/undefined. Also checked statically that every id the script
reaches for exists in the markup and no strand or criterion reference
dangles. **Not yet seen rendered in a browser** — the preview panel
would not open it, so give it a look before using it with a class.

**Needs Kodie:** encrypt `rubric-payload.html` through
`tools/staff-crypt.html` and paste the `var BLOB` line in. It ships as a
placeholder, so the page locks but cannot unlock; `check-gated.js` reports
it until then.

### Landed — Space booklet Moon phases flipped to southern (15 Oct 2026)

The eight-phase row in booklet §3.1 was drawn for the **Northern
Hemisphere** — waxing lit on the right. Everything else in the unit was
already southern and explicit about it: deck 3 uses `orbit.js`, which
defaults to `data-hemisphere="south"`; worksheet 3 asks for a waxing
crescent "seen from Melbourne"; the revision worksheet's self-check says
"waxing = lit on the left"; and the key for W3.6 spells out that a waxing
Moon is lit on the left here and calls it worth naming explicitly. So the
one static figure in the unit contradicted the widget, both worksheets and
the answer key — a student shading from the booklet picture would have
been marked wrong by the key.

Cause worth recording: `\\moonphase`'s second argument was documented as
`{mirror: 1=waxing, -1=waning}`. Waxing and lit-side are opposite in the
two hemispheres, so a macro keyed on *waxing* silently bakes in a
hemisphere. It now takes `{lit side: -1 = left, +1 = right}` and the
hemisphere is stated once, in the comment above it. Same trap as the
seasons widget: the parameter that looks like the physics isn't.

Also added a *Which side is lit depends on where you are standing*
infobox beside the existing misconception box, and the subsection heading
now reads "as seen from Melbourne".

Rebuilt ×3: still 48 pages, every `\\newlabel` page unchanged, all 67 deck
`.bookref` chips still correct. `Space_Lesson1_Print.tex` was regenerated
because it carries the preamble verbatim — it never calls `\\moonphase`,
so its committed PDF is byte-identical in rendered text and did not need
rebuilding. **The unit booklet PDF does, and has not been.**

One accessibility fix in passing: the shading question on
`worksheet-revision.html` had an `aria-label` reading "(a) waxing crescent
and (b) waning gibbous" against printed labels of "(a) Waxing gibbous" and
"(b) Waning crescent" — crescent and gibbous swapped, so a screen-reader
user got a different question. Label corrected to match what is printed.

### Landed — Trebuchet Investigation booklet + teacher copy (14 Oct 2026)

`year7-science/forces/booklet/Trebuchet_Investigation_Yr7_8.tex` + `.pdf` —
the culminating investigation (Lessons 15–18) rebuilt as its own 18-page
booklet, embedded on `forces/trebuchet-investigation.html` and linked from
the unit index (*Student resources*, and lesson cards 15–18). Same look and
four-part shape as the Lesson Booklet's experiment lessons, preamble copied
from it: A Reading (*Warwolf*), B Planning, C Results and analysis, D Above
level. Kodie's booklet rules apply (no marks, red first rows, 1.5 cm rows).

- **Why it changed.** The old task measured *g* with g = 2h/t² from the
  release height and the whole flight time. That only holds with zero
  initial vertical velocity; a trebuchet releases upwards (about 40–50°),
  so a typical desktop launch (h 0.81 m, t 1.09 s) gives 1.4 m/s² however
  carefully students work. It also had no real independent variable. Now
  the IV is counterweight mass (5 levels × 3 launches), DV1 is range, and
  DV2 is the arm's peak spin from a **PASCO PS-3223** gyroscope strapped
  to the long arm near the pivot; tip speed v = ω × L ties it to the lever
  lesson. Measuring g survives only as a Part D drop test of the sensor
  (`ext:drop`), where the formula does apply because it starts from rest.
  The old-method critique and a release-pin design task were cut at
  Kodie's request (14 Oct).
- **Assessed by an open-booklet test (15 Oct).** Lesson 17 is now the core
  analysis lesson (no longer an optional launch buffer) and Lesson 18 is
  the *Trebuchet Investigation Test*: Section A on the student's own
  results (towards), Section B a common unseen data set — beanbag mass
  changed, one answer key (at), Section C above level. Level is read off
  Section B, with C for above. **The paper is staff material and is not in
  this repo**: `.tex`, teacher wrapper and PDFs live in OneDrive at
  `7 Science/Forces/Trebuchet_Test/`, building against `../fonts/`. The
  unit is now 18 lessons with 2 optional (11, 14).
- **Teacher copy** — `Trebuchet_Investigation_Yr7_8_Teacher.tex` + PDF,
  **gitignored**, using the Ch3G–3L one-source/two-builds pattern: every
  box, cell, blank and graph filled in red, then three pages of teacher
  notes (why it changed, prep, SPARKvue, lesson timing, expected results,
  an assessment guide by inquiry-skill criterion, misconceptions). There is
  no gated HTML page for it. Build the student copy first — the teacher
  build reads its `.abx`, so both paginate identically.
- **The sample answers are modelled, not measured** — a rigid-arm + sling
  simulation with pivot friction and drag (0.40/0.10 m arm, 25 g beanbag,
  600–1000 g). The shape to expect: range close to linear (about 0.8 m per
  100 g); peak spin up only about 16% and levelling off (the counterweight
  can't beat free fall, about 19 rad/s on that arm); the projectile leaves
  at 1.5–2× the tip speed because of the sling. Swap in a real class set
  once one exists.
- **Page filling** — `booklet/fill.py` (Python + Pillow + pdftoppm) writes
  the `.abx` the booklet reads. It leaves 8 mm at every page foot: TeX Live
  2022 and 2023 set this booklet a few mm apart, and with less slack a box
  changed page on 2022. Re-run it after any content change.
- `labs/Trebuchet_Lab_Tech_Sheet` rewritten for the new kit (slotted masses,
  beanbags, sensors; no cameras or plumb line). `planner.html` weeks 5–6
  follow the booklet; the summative is judged against the teacher copy's
  assessment guide, not the old /137 rubric.

### Landed — Ch8 Probability question booklet (14 Oct 2026)

`10methods-primer/booklet/Ch8_Probability_Question_Booklet.tex` + `.pdf`
(44 pp, sections 8A–8J; 8K is not taught) — the fourth primer booklet,
in the Ch3F–3L format: per section a refbox of textbook example numbers
and question sets with pages, two original worked examples, then five
hurdle questions on a new page. Diagrams are TikZ macros in the preamble
(spinner, Venn with shaded-region variant, two-stage tree with an
outcome/probability column, three-stage coin tree, outcome array with a
crossed-out diagonal for "without replacement", counting boxes). Gaps
are filled rather than left bare: each worked example and hurdle is
measured and placed whole, and leftover space becomes Notes lines or
working lines. All worked and hurdle answers were checked by script.
Linked as `booklet-probability.html` (built like `booklet-exponentials.html`;
8B links to the 8B+ lesson, slide #8), with a "Question booklet" chip on
`unit8-probability.html` and on the Unit 8 topic button. No answer copy
yet.

### Landed — Space revision worksheet + answer copy (13–14 Oct 2026)

`year7-science/space/worksheet-revision.html` — two 50-minute lessons of
revision for the written Astronomy Test (CAT 5), covering Lessons 1–7:
Session 1 is Parts A–E (41 marks), Session 2 Parts F–J (42), 83 in all,
10 printed pages with each session starting on a fresh page. Linked from
the Space index under *Student resources*.

- **It deliberately shares no question or question format with the
  test.** It revises the same content, but in different question types.
  If the test changes, re-check the revision sheet against it rather than
  copying test items in. Keep test details out of this repo — it is
  public, and the answer copy also opens with the student password.
- The answer copy is `worksheet-revision-solutions.html`, a gated shell
  copied from bio's `worksheets-all-solutions.html`, linked under *Staff
  only*. It accepts the staff and the student password.
- Lesson 4 is optional and not assessed, so it appears only in a
  fast-finisher box.
- New shared component: `.ws-fig` in `worksheet.css` (see CLAUDE.md).
- `tools/check-gated.js`, two fixes: the placeholder test now matches the
  unquoted `{v:2, iv:"", ct:"", keys:[]}` form CLAUDE.md documents (it only
  caught `"ct":""`, so `portfolio-solutions.html` was never flagged), and the
  booklet diff is skipped for payloads with no `qref` Q-numbers, so a
  worksheet answer copy is no longer reported as missing every question.

### Landed — primer course home split into topic pages (14 Oct 2026)

`10methods-primer/index.html` was nine stacked chapter sections (34 week
cards, ~4550 px tall). It is now the header and milestone timeline plus a
3×3 grid of topic buttons that fits one 1080p window (and 1366×768).
Each button opens a topic page — `unit1-linear-relations.html` …
`unit8-probability.html`, `wrapup-revision-cat3.html` — carrying that
chapter's week cards verbatim (all 132 lesson links checked against the
old page), its deck / booklet pills, and previous / next topic links.
New components at the end of `hub.css` ("Topic buttons"); see CLAUDE.md,
Course hub pages. A one-screen nine-column "year grid" was tried first
the same day and dropped — too dense to read comfortably.

### Landed — Ch3F–3L question booklet linked (14 Oct 2026)

`booklet/Ch3FL_ExponentialsLogs_Question_Booklet.pdf` (24 pp, 3F–3L) now
has a page, `10methods-primer/booklet-exponentials.html`, built the same
way as `booklet-trigonometry.html`: `.pdf-frame` embed, open/download
buttons, and a section strip linking each section to its deck slide. The
primer hub's 3F–3L chapter carries a "Question booklet" chip beside
"Open deck". The Ch3G–3L example set below is deliberately **not**
linked.

### Landed — Ch3G–3L worked example set, print booklet (14 Oct 2026)

`10methods-primer/booklet/Ch3G-L_Example_Set.tex` + `.pdf` — a 25-page
A4 booklet of original worked examples for 3G–3L (27 examples, 6 key-idea
panels, 6 fix-the-error tasks, 30 practice questions + 6 mixed). Each
section: Key ideas → I do (fully worked) → We do (write-in blanks and
1.5 cm tables, first row in red) → Fix it → You do. Not yet linked from
the site — it was asked for as a print document.

New pattern, reusable for any booklet that needs a teacher copy:

- **One source, two builds.** The student `.tex` holds no answers; every
  blank is `\\blank{width}{key}`, `\\cell{key}` or `\\tans{key}`.
  `Ch3G-L_Example_Set_Teacher.tex` defines every key with `\\defans`
  inside `\\teacheranswers` and `\\input`s the student file, which prints
  them in red. The wrapper and its PDF are **gitignored** by path (staff
  material). A missing key prints `??key??` — grep the teacher PDF.
- **Both copies paginate identically** (teacher answers are `\\smash`ed
  or zero-height), so "page 14" means the same page in both.
- **No bare gaps.** Example boxes are typeset, measured, then placed
  whole; if one won't fit, the rest of the page becomes ruled *Notes*
  lines (`\\placeorfill`). Questions do the same with plain lines, and
  each section ends with lines to the foot of the page. Writing lines are
  8 mm everywhere (`\\rulepitch`), which is what lets `\\tans` sit on them.

### Landed — Year 10 exponential graphs redrawn (9 Oct 2026)

All ten figures in `10methods-primer/Ch3FL_ExponentialsLogs_Slides.html`
plus the compound-interest graph on slide 14 of
`Term4_RevisionExam_Slides.html`. The originals came out of the old JS
deck's graph helper: 310 px wide, no scale, curve labels written on top
of the curve, coordinate labels colliding with each other (`(3, ?)` sat
exactly on `V = 30000(0.88)ⁿ`), the `asymptote y = 0` label clipped off the
right edge, money curves drawn into negative years, and the compound/simple
graph with no x-axis at all.

What replaced them, so the next primer redraw can follow suit:

- Inline SVG in a `.graph-card` (`.narrow` on Key idea slides), 480×360
  viewBox, light grid, numbered axes, tokens only — `--accent` first
  curve, `--accent-warm` second curve or reference line, `--neg` dashed
  asymptote, `--accent-dark` points. Every label carries a
  `paint-order="stroke"` halo in `--card` so a gridline never cuts it.
- **Exponents are `<tspan>`s, not Unicode superscripts.** `⁰ ⁴ ⁵ ⁿ ⁻`
  (U+2070–207F) are in neither of Source Sans 3's latin subsets, so
  `10⁰` and `Aⁿ` were rendering in a fallback font mid-label while `10¹`
  `10²` `10³` (Latin-1) didn't. The same applies to deck prose, which
  still uses the Unicode forms.
- Worked-example and Your-turn slides now put the question and steps in
  the left column and the graph on the right, instead of a thumbnail
  beside the question with the steps full-width underneath. Reveal order
  is unchanged (checked with arrow presses). No slide overflows at
  1600×900, 1366×768 or 1280×720.
- Every label was checked in a browser against every stroke and every
  other label — zero collisions, at least ~5 px clearance throughout.
- Slide 21's formula chip was half MathJax, half text (`)ⁿ` floated
  outside the typeset fraction); now one MathJax expression.

### Landed — seasons visualiser (2 Sep 2026)

`assets/css/seasonsim.css` + `assets/js/seasonsim.js`, a third optional
module in the `orbit.js` / `binomsim.js` mould: one line of markup,
`<div class="seasonsim"></div>`, zero dependencies, colours from tokens,
controls hidden in print. Live on Space deck 2 slide 6 (full width, under
the existing two columns) and in `styleguide/deck-demo.html`.

Two things about it are load-bearing and should not be "tidied":

- **The close-up holds the axis at a fixed screen angle** and swings the
  lit half around it. Rotating Earth instead, so the Sun stays on the
  left, is easier to write and teaches the exact opposite of the
  mechanism — the whole point is that nothing about Earth changes.
- **The orbit is a circle.** Eccentricity is 0.017. A visibly elliptical
  orbit with the Sun in the middle is what produces "it's summer because
  we're closer", and deck 2 slide 7 had to be redrawn for exactly that.

Verified by running the module under a small DOM shim rather than
re-deriving its maths: polar night at the December solstice, midnight sun
in June, terminator through both poles at both equinoxes, sub-solar
latitude 23.4°S/N at the solstices, and the axis attributes byte-identical
at every point in the year.

### Landed — Space answer reveals, planet definition, recap sweep (8 Oct 2026)

Three jobs across all ten Space decks.

**On-click answers, 33 of them.** Every `.box.question` labelled Starter,
Think, Discuss, Check, Reflect or Predict now carries a reveal. Two
registers: a definite answer gets *Show answer* / **Answer**, an open
discussion gets *What to listen for* / **What we're listening for** —
because writing a single "correct" answer under a Discuss question would
quietly close down the discussion it exists to open. The one box left
without a reveal is deck 4's "Checking the rate against the rocks", which
is a You-do and already has its `ol.steps` working behind a button.

This needed a **new shared component**: `.box > .a` in deck.css, the
`.qcard .a` reveal generalised so it works inside a callout box without
wrapping the question in a second card. deck.js needed no change —
`data-answer="#id"` was already wired and had never been used in the repo.
Child selector, not descendant, so a `.qcard` nested in a box keeps its
own rule. `--ink` not `--muted`, because the box is already on a tinted
background. Print rule extended alongside it.

**The IAU definition of a planet** — new deck 5 slide 7, *What counts as a
planet?*: the three criteria, a table testing Pluto against each, and the
Pluto discussion moved onto it (it previously said "using the definition
above" on a slide where no definition existed).

Correcting it meant a four-file sweep, because **"dwarf planets are too
small" was wrong and was baked into an assessed question.** Size is not an
IAU criterion; Pluto passes the roundness test comfortably at 2,377 km and
fails criterion 3 and only criterion 3. Fixed in deck 5's bullet, the
booklet §5.2 bullet, booklet Q5.10 (which asked for "the two reasons", of
which there is one), worksheet 5 Q7, and both answers in
`solutions-payload.html`. The booklet gained a matching
`what counts as a planet` infobox at §5.2. Rebuilt ×3: still 48 pages,
every `\\newlabel` page unchanged, all 67 deck `.bookref` chips still
correct, Q5.10 still Q5.10 at 3 marks.

**Recap slides.** Five of the ten — decks 1, 5, 8, 9 and 10 — claimed
First Nations content their deck does not teach. Left over from the
original 11-lesson shape, where the material was threaded through every
lesson; since the 31 Aug resequence it is all in Lesson 7. A recap that
summarises another lesson is simply wrong, so the bullets came out and
each deck gained one `.note` line pointing at the Lesson 7 slide that
actually covers it. Every pointer was checked against the slide map.
All ten recaps were then brought up to what the deck now contains —
mostly the Year 8 extension slides, which eight of the ten never
mentioned. Deck 8 had no exit question at all and now has one.

Two errors fixed in passing: deck 9 said JWST at L2 is "always in Earth's
shadow" (it is not, and must not be — it needs its solar panels lit; the
point of L2 is that Sun, Earth and Moon stay on one side so a single
shield covers all three), and the ISS gravity figure read 88% in the
recap against "about 90%" on two slides.

Also: deck.css line 561 carried a literal `</style>` inside a comment,
which silently truncated the file for anything inlining it into a `<style>`
block. Escaped. Harmless via `<link>`, which is why it survived this long.

### Landed — Space worksheets (2 Sep 2026)

Ten `worksheet.css` sheets for `year7-science/space`, one per lesson, 337
marks in total, plus `worksheets-all.html` collating them. Each is linked
under its lesson on the unit index via `.deck-item` + `.dc-wslink`, and the
answers went into the existing gated `solutions.html` rather than a second
gated page — a `.subhead` tagged `<span class="tag ws">Worksheet</span>` at
the end of each lesson's section.

Three things worth carrying forward:

- **Worksheet answers are referenced `W<sheet>.<q>`, not `Q<n>.<n>`.** The
  booklet's numbers are auto-generated and the reference sweep greps for
  that exact shape, so a worksheet answer numbered Q1.1 would be read as a
  booklet question and reported as drift.
- **The sheets were generated from a content table, not hand-written.** The
  marks total appears in three places per sheet (`.namebar`, the toolbar
  hint, the per-part `.marks`) and CLAUDE.md asks for them to agree; the
  cheapest way to guarantee that is to never type the number. Verified
  across all ten, and against the index `.wl-marks` and the answer key.
- **Only worksheet 7 carries a Country part.** All the unit's First Nations
  content sits in Lesson 7 by design — it was deliberately gathered there.
  Bio puts a Country question on every sheet because its content is spread
  that way; copying that pattern into Space would have meant inventing
  connections lesson by lesson.

`.drawbox[data-h="md"]` was documented but had no rule, working only by
falling through to the base height — now stated explicitly.

### Landed — pracs stripped from both unit planners (1 Sep 2026)

Kodies call: no practical or equipment-dependent activities in either
`planner.html`, or their Word twins. Removed the leaf-starch practical and its
write-up from Bio week 3, the quadrat survey, the classifying-plants prac,
the adaptation dice game, the sorting cards, the eutrophication demo; and from
Space the globe-and-torch and ball-and-lamp modelling, the shadow-stick
tracking, the solar-system scale model, the diffraction-grating spectroscope,
the night-sky viewing evening, and the specimen-handling framing of Lesson 4
(which now runs from the deck's photographs and the Elatina data table). Both
planners carry a note saying so.

**Scope: the planners only.** The decks, booklets and unit indexes still
describe these activities — Lesson 4's specimens are still in `deck4.html` and
on the Space index, and Bio §6 still carries its practical. If the pracs are
gone for good rather than "for now", those pages need the same pass.

### Landed — Space resequence: Lesson 3 to week 2, Lesson 4 optional (31 Aug 2026)

Kodies call. Week 1 is now Lessons 1–2, week 2 is Lessons 3–5, and **Lesson 4
(Reading the Rocks) is an optional lesson** — badged on the unit index
(`.deck-card.is-ext` + `Optional · Specimens`), pilled on its own title slide,
and marked `optional` on the quiz page's topic chip.

Consequences that had to move with it:

- **The written assessment no longer covers §3.** It is drawn from §1, §2, §4,
  §5 and §6. You cannot assess content a class may not have been taught.
- **`quiz.js` gained `data-quiz-exclude`** — a comma-separated list of deck
  numbers to drop from the spaced-retrieval pool, applied after
  `data-quiz-before`. Decks 5–10 in Space carry `data-quiz-exclude="4"`, so a
  class that skipped Lesson 4 is never cold-called on rhythmites. The
  attribute is optional and absent markup behaves exactly as before.
- Index quiz chips reworded to match ("Quiz: Lessons 1–3, 5–6").

**Not done, deliberately:** the booklet still has §3 in sequence and unlabelled.
Adding an "optional" divider means a `.tex` edit and three `xelatex` passes, and
the answer key hardcodes `QN.M` question numbers — so it belongs in the same
pass as the outstanding booklet rebuild, not bolted on here. §3 keeps its
position, so nothing renumbered.

### Landed — unit planner page type (27 Aug 2026)

`assets/css/planner.css` — a new staff page type for unit planning documents:
one wide table, a week per row, `@page` A4 landscape with the column headings
repeated on every printed page. First use is
`year7-science/bio-ecosystems/planner.html`, a 7-week plan of the 11 lessons
in the faculty's existing column format (focus · learning intentions and
success criteria · core activities · support and extension · optional
activities · assessment), linked from a new *Planning* section on the unit
index. The same content also exists as a Word file for the faculty planning
folder — that copy lives outside the repo, in
`7 Science/Bio/Bio_Ecosystems_Unit_Planner_Yr7.docx`, and is **not** kept in
sync automatically. Whichever copy changes, change the other by hand.

**Second use, 31 Aug 2026** — `year7-science/space/planner.html`, themed
`theme-space`. Four rows matching the week grouping the Space index already
declares (Week 4 is the above-level extension block), so the planner and
the index can never disagree. Word twin at
`7 Science/Space/Space_Unit_Planner_Yr7.docx`.

Other units can reuse the page type as-is: copy a `planner.html`, swap the rows
and the `theme-*` body class.

### Landed — research portfolio answer key (25 Aug 2026)

`year7-science/bio-ecosystems/portfolio-solutions.html` — model answers and
marking criteria for all 11 stages of the Research Portfolio, plus the front
matter and the closing self-check. Linked from the unit index's *Staff only*
group and from a new *Staff only* section on `research-portfolio.html`.

Three things worth knowing before editing it:

- **The portfolio is unmarked and always was.** `\\markscount` is a no-op in
  `Bio_Research_Portfolio_Yr7_8.tex` and the closing page asks students to
  judge themselves against the seven CAT criteria. So the key gives *model
  responses and criteria*, not a mark scheme, and there is no marks tally to
  keep in step — the check that matters is that the eleven stage titles still
  match the built PDF.
- **Every fact in it is traceable to `species-bandicoot.html`.** That is the
  point: the portfolio is a research task answered from the species profile,
  so an answer the profile can't support is a wrong answer even if it's true.
  Each stage's `.sh-meta` line links the profile section the answer lives in.
  If the profile changes, the key has to move with it.
- **It ships with a placeholder blob** — `{v:2, iv:"", ct:"", keys:[]}` — so
  the page locks but cannot yet unlock. Encrypt `portfolio-solutions-payload.html`
  through `tools/staff-crypt.html` and paste the emitted line over it. Staff
  password only unless a student password is deliberately added: unlike the
  worksheet answers, this key is written to the teacher (what to send back,
  which error to expect) and it answers a task students are meant to research
  themselves.

One new shared component: `pre.calc` in `solutions.css` — the existing `.calc`
box with the element's own whitespace kept and `overflow-x: auto`, for a tree
or food-web trace whose meaning is its alignment. It scrolls rather than
wraps, so a diagram wider than a phone can't push the page sideways.

### Landed — collated worksheet booklets (18 Aug 2026)

`year7-science/bio-ecosystems/worksheets-all.html` collates all 11
worksheets into one printout, and `worksheets-all-solutions.html` is the
same booklet with model answers and marking guidance filled in in red,
staff-gated behind the usual encrypted blob. Both are plain
`worksheet.css` pages — a booklet is just many `.sheet` blocks in one
document, and the existing print rule already breaks a page after each
one, so no new pagination markup was needed.

Two things worth knowing before touching worksheet spacing again:

- **The print rhythm in `worksheet.css` is tuned, not arbitrary.** A
  block of print-only margin reductions (part, question, head, footer and
  the gaps around lines/tables/boxes) takes the set from 39 printed pages
  to 35, and the collated booklet from 42 to 36. Writing space itself is
  untouched — the 8 mm rule pitch, `data-lines` counts and box heights are
  all as authored. Loosening those margins puts the pages straight back.
- **`.ws-foot` carries `break-before: avoid`** so a footer can never be
  the only thing on a sheet; three worksheets did exactly that before.
  `.tick` stays `break-inside: avoid` — letting the self-check list split
  just strands one item instead of four.

Worksheets 4 and 9 still run to 4 pages. Both are genuinely long (770 mm
and 735 mm of content against 273 mm a page) and both fragment on a
single unbreakable block — a dichotomous-key table and a four-row
mechanism table. Shortening those questions is the only thing left that
would help, which is a content decision, not a CSS one.

The red overlay is generated, not hand-written: the answers are lifted
from `solutions.html` by matching its `W<n> Q<m>` qrefs onto each
worksheet's `.qn`, including the grouped multiple-choice blocks. If the
answer key changes, the booklet has to be regenerated and re-encrypted —
it does not update itself.

### Landed — Year 11 Applied Computing scaffold (3 Sep 2026)

`year11-applied-computing` is a new VCE subject built against the
**Applied Computing Study Design 2025–**, for first teaching in 2027.
What exists is the frame, not the content:

- Subject landing (`course.css`), Unit 1 and Unit 2 hubs (`hub.css`,
  16-week grids on the 2027 Victorian term calendar), Unit 1 and Unit 2
  outlines and a shared problem-solving methodology reference (all
  `profile.css`).
- New `theme-computing` in tokens.css (deep cyan-blue `--c-cyber-700`
  `#0369a1`) plus its `.sn-t-computing` dot in sitenav.css. It is
  deliberately *not* the Algorithmics teal — the two computing subjects
  sit next to each other in the Year 11/12 tabs and in the nav drawer,
  and a near-identical dot makes them unreadable.
- Uncommented in the root year picker (Year 11 panel).

Two things worth knowing before adding content:

- **The outlines and the PSM page are generated from the study design
  `.docx`, not typed.** The PSM page's Unit 1 / Unit 2 applicability
  columns come from the `·` marks in the study design's own
  specification tables (columns 3 and 4 of a 9-column grid; the activity
  names sit in vertically-merged cells, so a naive `python-docx` read
  mis-groups them). If the study design is amended, regenerate rather
  than hand-patch.
- **The PSM specification and the key knowledge lists disagree by
  design.** Ideation is unticked for both Applied Computing units in the
  specification table but is explicitly listed in Unit 2 AOS 1 key
  knowledge. That is not an extraction error — don't "fix" it.

Course design decisions recorded: Python as the OOP language (so the
marimo workbooks and the assessed language are the same), SQL against a
relational database for Unit 1 AOS 1. Unit 1 = Semester 1, Unit 2 =
Semester 2.

### Gotcha — sharing the marimo runtime moves `notebook_location()`

`mo.notebook_location()` reports the folder **marimo's own runtime was loaded
from**, not the folder holding the page. Normally they are the same, so the
distinction never shows. `tools/build-workbooks-web.py` moves the runtime to
one shared `assets/marimo/`, so on this site it returns
`https://mrknielsen.github.io/SchoolSites/assets/marimo` — nowhere near
`unit-1/`. Every documented pattern built on it (`notebook_location() /
"public" / "data.csv"`) is wrong here for the same reason.

The bootstrap therefore splits the site root off that path
(`_loc.split("/assets/")[0]`) and probes a short list of candidates, keeping
the first that returns 200 for `data/climate.db`. An export that keeps its own
assets beside the page still works, because the relative candidates remain in
the list.

**Cost of not knowing this:** three rebuild-and-push cycles, because nothing
past "Pyodide starts" can be tested in the Claude container — it cannot reach
the CDN. Build one page, push it, open it, and only then do the rest.

### Fixed — The browser workbooks actually run (30 Nov 2026)

The 29 Nov build looked right and did not work. Two faults, both only visible
once Pyodide booted, which needs a network the build container does not have.
Found by opening the live page in the browser pane and measuring, not by
reading the export.

- **The wheel was never fetched — no request was made at all.** Shipping
  `checks/` as a package made the export add a PEP 723 dependency,
  `checks @ ../public/wheels/...whl`. A *relative* path is not a valid PEP 508
  direct reference, so micropip discarded the URL, looked `checks` up on PyPI
  and showed a "Missing packages" dialog. **The wheel is gone entirely:**
  `checks/*.py` is now fetched like the data files, and the import is
  `importlib.import_module("checks.contract")` so the export's tracer no
  longer sees a local package and emits no dependency. `public/` is no longer
  produced, and the eight committed wheels are deleted.
- **`mo.notebook_location()` resolves one level deeper than the served
  folder** — which is exactly why marimo's own generated paths carry that
  extra `../`. Measured on the live page: `../data/climate.db` is 200,
  `./data/climate.db` is 404. The bootstrap now derives its base from
  `js.window.location.href`, which is unambiguous. The 29 Nov guard that
  stripped a trailing `.html` was guessing at the wrong thing.
- `CHECK_FILES`, not `CHECKS`: marimo requires one definition per name across
  cells, and `CHECKS` is already the bank's dict. The export "succeeds" and
  every dependent cell fails at run time, so always run the notebooks after
  touching the bootstrap.
- `build-sitemap.js` now treats `workbooks-web` as an opaque dir like
  `workbooks`, so the exports stay out of the search index, and labels them
  "Workbook N" in the drawer instead of their build slug.

**The lesson for next time:** a marimo WASM export cannot be verified in this
container at all — everything past "the assets load" needs a real browser on
a real network. Build it, then open it and look before calling it done.

### Landed — The Unit 1 workbooks run in a browser (29 Nov 2026)

**Rebuilt 10 Dec 2026 to run on open.** As first exported, nothing ran until
a student pressed Run all: the export embeds the builder's marimo settings,
where `auto_instantiate` is off. `build-workbooks-web.py` now forces it on;
the eight pages were re-exported with it and are otherwise byte-identical.
(The Year 12 Algorithmics workbooks are `--mode run` and already run on
open: checked live.)

All eight at `year11-applied-computing/unit-1/workbooks-web/w01.html` …
`w08.html`, built with `tools/build-workbooks-web.py`, sharing one
`assets/marimo/` runtime. Students open them from the workbooks page with
nothing installed; `--mode edit`, so they type into cells and the check
panels work. Kodie confirmed the school network reaches the two hosts the
runtime needs, which is what the 25 Nov proof was waiting on.

Converted with `tools/`-adjacent `convert_workbooks.py` (staff-side, not in
the repo): bootstrap cell, `from checks import <bank>`, and one shared
six-file dataset list. One list for all eight rather than per-notebook ones —
every bank imports both databases at module level anyway, the CSVs are small,
and a per-notebook list silently rots when the dataset is regenerated.

- **`public/` must be MERGED, not replaced.** Each notebook gets its own
  wheel — its bank module differs, so the version hash does — and each page
  names the wheel it was built with. The first build replaced the folder per
  notebook, leaving W08's wheel and a 404 for the other seven. Caught by
  checking each page's expected hash against the files on disk, not by
  loading a page.
- **The data base URL accepts either shape.** `mo.notebook_location()` is
  documented as the base you join `"public"` to, but nothing in the export
  proves whether it is the folder or the page URL, and this container cannot
  run Pyodide to find out. The bootstrap strips a trailing `.html` segment
  before appending `../data/`, so both resolve. The failure message names the
  URL it tried.
- **W03 is honest about what it cannot do.** Its three exercises check a
  database the student built in DB Browser on their own machine; the browser
  cannot see it. In WASM those panels say so and point at the download
  instead of reporting a missing file. A `mo.ui.file` upload would make them
  work in the page — worth doing if students ask.
- **`add-sitenav.js` / `add-favicon.js` now skip `workbooks-web/` too**
  (`/\/workbooks(-web)?\//`). Both wanted to inject into the exports, which
  the next re-export would silently undo. `check-links.js` deliberately still
  checks them without `--all`: they are clean, and that is worth keeping true.
- Verified: all eight execute headless against the real dataset, all 41
  checks import through the package and resolve their fixtures, and each
  page loads **235 local assets with nothing missing**. Not verified here,
  as before: anything after Pyodide boots.
- Repo grew by 27 MB, once, for all eight — see the repo-weight item below,
  which this answers for new exports but not for the Algorithmics ones.

### Landed — W01 runs in a browser (25 Nov 2026) — the proof, since shipped

The Applied Computing workbooks can be WASM exports like
`year12-algorithmics/unit-4/workbooks`, with students typing into cells. W01
is converted and built; the built pages are **deliberately not committed yet**
(see the decision at the end).

What had to change, none of which Algorithmics needed — those notebooks are
self-contained, these import a package and read a dataset:

- **`checks/` is now a package.** `checks/__init__.py` puts its own directory
  on `sys.path`, so the GENERATED banks keep working unchanged with their
  top-level `from contract import ...`. Rewriting them to relative imports
  would have been undone by the next `build_banks.py` run.
- **`contract.set_data_dir()`** added. Banks resolve fixture paths at import
  time, so the data root has to be settable before the bank is imported.
- **W01 opens with a bootstrap cell.** In the browser it fetches the five
  files it needs from `unit-1/data/` into Pyodide's virtual filesystem and
  points `contract` at them; locally the whole branch is skipped. Everything
  downstream — `open()`, `sqlite3.connect()` — is untouched. The bank cell
  takes `contract` as an argument purely to force it to run after this one.
- **`from checks import contract`, never `import contract`.** The export
  traces imports to decide what to wheel; reached only through the sys.path
  shim, `contract.py` was silently left out of the wheel. Caught by reading
  the wheel's manifest, not at runtime.

`tools/build-workbooks-web.py` does the export. It exists because the raw
export is self-contained: **each notebook would ship its own 26 MB copy of
the marimo runtime.** It moves the runtime to one `assets/marimo/` and
rewrites each page to point at it, so eight workbooks cost 26 MB once instead
of eight times. It also drops marimo's `<link rel="manifest">` — the only
breakage `check-links.js --all` reports today, now fixed at the source rather
than hand-edited. Never hand-edit the generated pages; change the script.

- Verified the rewrite is **neutral**: served from a repo-shaped tree, the
  page pulls **235 local assets, all 200**, and fails at exactly the same
  point as an untouched export.
- Verified the local workflow **still works** after the restructure: W01
  executes headless against the real dataset, and all four checks accept the
  correct answer and reject a wrong one.
- **Not verified here:** anything past Pyodide starting. This container
  cannot reach the CDN, so the data fetch, the wheel install and `sqlite3` in
  the browser are untested. That is what Kodie's test is for.
- The export needs **two external hosts**: `cdn.jsdelivr.net` and
  `wasm.marimo.app` (the Pyodide lockfile). Both must be reachable from the
  school network. The Algorithmics workbooks already live on the site and use
  the same two hosts, so opening one of those at school answers this without
  committing anything.
- **Mode matters.** The Algorithmics export was built `--mode run` — its code
  is read-only. These are built `--mode edit`, since the whole design is
  typing an answer and watching the feedback panel update.
- **Decision: the 27 MB was not committed.** Git keeps it forever even if the
  approach is abandoned, and repo weight is already an open item below. The
  source changes are in; the built pages wait on the firewall answer.

### Landed — Holiday homework opening section (24 Nov 2026)

A **Start here — the class site** section at the top of
`year11-applied-computing/holiday-homework.html`, before Part A: the site
address in an `.infobox`, the click path to **Downloads & data**, a printed
QR code, a `.wtbl` of what that page holds and a `.tick` list of what to do
first. Asked for because the sheet explains the subject but never said
where the site was.

- **Students print this sheet, so a clickable link is useless.** Hence a
  typable address *and* a scannable code. The QR encodes the full
  `https://` URL of the downloads page at error level Q — 45x45 modules,
  padded to a 49-unit viewBox.
- **Capped at 38 mm printed** with an inline `max-height`, overriding
  `.ws-fig[data-h="sm"]`'s 55 mm: neither preset suited a square figure
  (22 mm gives 0.45 mm/module, below what a phone camera wants; 55 mm
  dominated the column). 38 mm is **0.78 mm/module**.
- **The code is verified, not assumed.** Generated with `segno`, decoded
  back with `cv2.QRCodeDetector` from the actual inline SVG as Chromium
  renders it in print media, sharp and under two levels of Gaussian blur,
  all returning the exact URL.
- **No numbered questions in it**, deliberately — the generator is gone and
  adding one would mean hand-renumbering all 30 existing questions.
- Sheet now **21 pages at 74% mean fill** (was 20 at 74%), no horizontal
  overflow.

### Landed — Applied Computing downloads page (23 Nov 2026)

`year11-applied-computing/downloads.html` — every data file, workbook and
printable for the subject in one grid, grouped into **The unit dataset /
Workbooks / Printable / Reference**, course-page in the workbook look to
match the subject index. Linked from the subject page, the Unit 1 hub's
course-reference block, and the holiday homework's toolbar.

Built because **the holiday homework's data file was unreachable.** Part E
named `holiday-extract.csv` in bold prose and said it was "in the Unit 1
data folder", but nothing linked it and GitHub Pages serves no directory
listing, so `unit-1/data/` 404s. The file was live and correct the whole
time — only an exact typed URL reached it. Part E now links it with
`download`, and says what to do if the browser shows text instead.

- **`check-links.js` cannot catch this class of fault.** It resolves links
  that exist; it has nothing to say about prose instructing a student to
  find a file nobody linked. Worth remembering whenever a worksheet tells
  someone to "get the file from the site".
- Sizes and link targets on the downloads page are **read off disk at build
  time** — a missing file fails the build rather than shipping a dead card.
- Data files and workbooks carry `download`; the three markdown reference
  files deliberately do not, since a student wants to read those.

### Landed — Applied Computing summer holiday homework (9 Nov 2026)

`year11-applied-computing/holiday-homework.html`, linked from the subject
page under a **Before you start** heading, plus
`unit-1/data/holiday-extract.csv` (January 2025, all six stations, 186
rows) for its spreadsheet part.

Five to seven hours over the break for the incoming Year 11s, due in the
first lesson of week 1 and unmarked. Seven parts: what the subject is
(a flipped-style reading + four questions), the data you make, reading a
chart honestly, the unit dataset by hand, the same data in a spreadsheet,
thinking in steps, and a first look at Python. Decisions, all Kodie's:
computer-first with a **paper fallback for every computer task** (Part E
carries its own `.fnbox` saying what to do instead), the **course climate
dataset** rather than a throwaway one so week 1 starts further along, and
**due and followed up** rather than optional.

- **No `.ws-runhead`.** This sheet is the measurement CLAUDE.md asks for
  before using one: with a forced break per part it ran **23 pages at 64%
  mean fill**, flowing it runs **20 pages at 74%** — the three extra pages
  each held one orphaned end-of-part question. That contradicts the
  "new part, new page" rule used in the Unit 1 *booklet*, where parts are
  long enough to pay for the break; on a worksheet they are not.
- Writing space follows the 5 cm rule: 36 written questions at
  `data-lines="7"` (5.6 cm) and 4 single-word answers at `data-lines="1"`.
- Part C's three charts are inline SVG in `figure.ws-fig`, greyscale fills
  with `currentColor` ink so they survive a mono photocopier. Charts 1 and
  2 are the **same three real means** with the axis starting at 0 and at
  19 — the point of the part.
- Every printed figure comes from `climate.db`, not typed by hand, so the
  extract and the charts cannot drift from the course dataset.
- The generator is staff-side and deliberately not committed; it reads the
  class list out of `worksheet.css` and fails the build on a mark, a
  short answer box, a fill table with no red scaffold row, an inline
  style outside an SVG, or a class the stylesheet does not define.

### Landed — Year 11 Applied Computing, Unit 1 AOS 1 dataset and first decks (17 Oct 2026)

**The teaching dataset is built** at `year11-applied-computing/unit-1/data/`.
Victorian climate observations, calendar year 2025: 4 regions, 6 stations, 2190
daily observations across three normalised tables.

It is **synthetic**, and deliberately so. Structure mirrors the Bureau of
Meteorology's daily observations and each station's annual mean maximum, mean
minimum and rainfall are calibrated to that station's published climate normals,
so the figures behave realistically — but it is not a Bureau extract and the
data dictionary says so in its first paragraph. Synthetic was chosen because
every fault in the dirty extract is then *engineered and documented*, which gives
the cleaning task a known correct answer and makes it auto-checkable. Real data
has whatever faults it happens to have.

Ships as: the dirty extract (`observations_raw.csv`, 2208 rows, nine fault
classes), the same data as a staging table (`climate-raw.db`), the clean
normalised CSVs, a SQLite database with keys and CHECK constraints
(`climate.db`), an XLSX for the spreadsheet weeks, and a generated data
dictionary.

**Two things are deliberately NOT in this repo**, because it is public: the
cleaning answer key, and the four generator scripts — they reveal every
injected fault. They live with the staff material and should go into the private
autograder repo when it exists.

**Decks T1 and T2 are built** (`unit-1/slides/`), on shared assets, theme-computing,
no inline styles, verified rendering with no slide overflow. A deck template file
was deliberately not created: the first real deck is the reference, which avoids
a placeholder file in a repo whose rules forbid them.

Remaining in Unit 1 AOS 1: decks T3–T16, eight marimo workbooks, eight
worksheets, the booklet and the Outcome 1 task.

### Landed — Unit 1 AOS 1 decks complete (17 Oct 2026)

All sixteen Area of Study 1 decks are built and wired into the hub week
cards, 154 slides in total. Every key-knowledge dot-point in Outcome 1 is
covered by exactly one deck.

Built to Kodie's house style throughout: a key-vocabulary starter slide
opens every lesson, every **I do** worked example is followed by a **We do**
question, and there are no *You do* blocks. Current chrome on all of them
(slide-jump menu, "reveals then advances" keyhint, empty `.counter`).

**The decks are generated, not hand-typed.** A small generator held the
boilerplate so house style is byte-identical across all sixteen; the content
is authored per deck. The generator lives with the staff material, not in
this repo — it is a one-off, not a tool anyone needs to maintain.

Two verification steps worth repeating for any later deck set:

- **Every SQL query in T12–T14 was run against `climate.db` before shipping.**
  Thirteen queries, all returning the rows the slide implies. A deck that
  teaches a query which does not run is worse than no deck.
- **Every quoted statistic was recomputed from the dataset.** This caught one
  error — T15 claimed Mildura had 56 rain days, a figure from before the
  dataset was recalibrated against Bureau normals. It has 76.

One honesty fix: T4's worked example shows a row carrying six faults at once.
No real row in the extract is that bad (checked — none carries even three),
so the slide now says plainly that the row is constructed from six faults
that are genuinely in the file.

Remaining in Unit 1 AOS 1: eight marimo workbooks, eight worksheets, the
booklet and the Outcome 1 task.

### Source material that exists but isn't ported

Everything below already exists on disk in the OneDrive teaching
folders. **Nothing here needs authoring from nothing** — that's what
makes it cheap relative to the stubs.

| Source | Target | Shape of the job |
|---|---|---|
| `7 Science/Forces` — 6 decks, `experiments.html`, index, unit-local deck.css/js, booklet `.tex`/`.pdf`, 8 SVG figures, Ballista + Trebuchet lab tech sheets, 2 trebuchet investigation docx | `year7-science/forces-motion` | Same unit-local shape bio and space had. Mostly a rename job. |
| `ClaudeSPM/Specialist Maths Calc` — beamer `.tex` for Ch8 Differentiation, Ch9 Integration, Ch10 Applications, Ch11 Differential Equations, Ch12 Kinematics, plus SAC materials | `year12-specialist/calculus` (or per-chapter units) | LaTeX → HTML deck conversion. No existing HTML to rename. |
| `Algorithmics` — `AOS1 - AlgoSlides.tex`, `AOS2 - Algorithm Design.tex`, problem sets AOS2PS1–5 + 2 graph extras, `AOS2 Notes W1.tex`, marimo workbooks, SAC1 materials | `year12-algorithmics/unit-3`, `year11-algorithmics` | LaTeX → HTML. Unit 4 is the template to copy. |
| `ClaudeSPM/SPM Term 3` — `TeacherCompanion-T3.tex`, `PracticeSAC3` + marking scheme, SAC 2 Task A/B solutions | `year12-specialist/term-3` (staff-gated additions) | Existing unit, missing its staff layer. |
| `7 Science/Handwriting Tasks` — 20 docx literacy tasks spanning bio, chem, physics, Caring for Country | worksheets across `year7-science` units | docx → `worksheet.css` pages. Repetitive but mechanical. |
| `7 Science/ChemStiles` — 6 Stile PDFs, 1 revision HTML | `year7-science/mixtures` | **Authoring, not porting.** No decks exist. |
| `pdfs/Ch6_Trigonometry`, `pdfs/Quadratics_Ch5_Ch7` | `year10-mathematics` | Booklets already built and committed, just orphaned — nothing links them. |

---

## Part 2 — Definition of done

A subject is **complete** when its index page lists real units and it's
uncommented in the root year picker. A *unit* is complete when it has
the rungs below. Not every unit needs every rung — but decide
deliberately and note the decision, rather than leaving a gap that reads
as unfinished.

**The completeness ladder** (bio-ecosystems is the reference for all of it):

1. **Unit landing page** — `course.css`, themed, grouped into
   `.section-head` sections once past ~4 cards.
2. **Decks** — shared assets only, no inline `<style>`, correct theme
   class, MathJax config block with the `pageReady` hook if there's maths.
3. **Booklet** — `.tex` source + built PDF in the unit's `booklet/`,
   embedded via `.pdf-frame`, `.bookref` chips derived from the built
   `.toc` (never hand-numbered).
4. **Worksheets** — `worksheet.css`, marks totals agreeing across
   `.namebar`, toolbar hint and the index `.wl-marks`.
5. **Retrieval quiz** — unit-local `questions.js` + `quiz.html`, plus
   `.quiz-slide` insertions in later decks.
6. **Solutions** — staff-gated, encrypted through `tools/staff-crypt.html`.
7. **Hub** — `hub.css`, week grid and milestones, for units taught to a
   fixed calendar.
8. **Profile / reference pages** — where a unit has a case study worth
   reading alongside the decks.

**Every page, every time:** links tokens.css, carries the sitenav two-liner
and the favicon block, and has a `<title>` specific enough to be a nav
label on its own.

---

## Part 3 — The work, in effort order

### Tier 0 — Housekeeping (minutes each)

- [x] **Encrypt `year7-science/space/worksheet-revision-solutions.html`.**
      Ships with a placeholder blob until the staff password is applied:
      run `worksheet-revision-solutions-payload.html` through
      `tools/staff-crypt.html`, paste the line over `var BLOB`, then
      `node tools/check-gated.js`. **S** *(confirmed done 2026-10-30 — the
      page carries a full v2 blob; found in the repo sweep)*
- [ ] **The three Applied Computing reference files are raw markdown.**
      `unit-1/data/README.md`, `unit-1/data/data-dictionary.md` and
      `unit-1/workbooks/README.md` are linked from the downloads page and
      the Unit 1 hub, and render as unstyled plain text in a browser. The
      data dictionary in particular is a table-heavy document students are
      pointed at over the holidays. Convert to a page (profile.css suits a
      long-form reference) or render the tables into the downloads page —
      but keep one source of truth, since `docs.py` generates the markdown.
      **S** *(found 2026-11-23, building the downloads page)*
- [ ] **`add-sitenav.js` / `add-favicon.js` want to inject into
      `year7-science/bio-ecosystems/rubric.html`.** Both list it as
      needing the tags, and add-sitenav would also add `tokens.css` — but
      CLAUDE.md records that page as deliberately standalone (its own
      palette and fonts, its own copy of the engine), so applying them
      would change how it renders. Either add it to the tools' skip lists
      beside the marimo exports, or decide it should be a normal page and
      port it. Until then `--write` cannot be run blind. **S** *(found
      2026-11-09, building the Applied Computing holiday homework)*
- [ ] **Space deck 6 understates the debris energy by 100×.** The "We do"
      slide says a 10 g bolt at 7,800 m/s has "20× more kinetic energy than
      a cricket ball", but its own figures are 304,200 J against 152 J,
      which is about 2,000×. Found 13 Oct 2026 while writing the revision
      sheet; not changed, because it is someone else's deck. **S**
- [ ] **`check-gated.js` reports a page with no blob at all as "ok".** Its
      placeholder test fires on a blob with an empty `ct`, so a gated page
      that has lost its `var BLOB` line entirely passes silently —
      `bio-ecosystems/rubric.html` does exactly this today. One extra
      branch: payload exists, page has no `var BLOB` → report it. **S**
      *(found 19 Oct 2026 while building the Space rubric)*
- [ ] **`year7-science/bio-ecosystems/rubric.html` lost its body classes
      — and its lock.** Revisited 19 Oct: as well as the bare `<body>`
      below, the page now has **no `var BLOB` and no lockscreen**, so the
      marking tool and its band descriptors are publicly readable, and it
      no longer links `tokens.css`/`solutions.css` (own palette and
      fonts). Possibly deliberate; flagging rather than reverting, since
      four commits that day were clearly intentional work. If it should be
      gated again, `space/rubric.html` is now the clean example, or
      `git show e8d6086:year7-science/bio-ecosystems/rubric.html`.
      Noticed 8 Oct 2026 while rebuilding the sitemap for unrelated work.
      Commit `db7b36b` ("Update rubric.html", same day) left it with a bare
      `<body>` where every sibling gated page has
      `class="solutions-page theme-science"`. Three consequences: the
      `.lockscreen` loses its `.solutions-page` styling; the nav dot loses
      its colour, because `build-sitemap.js` reads the theme class off
      `<body>` into the tree's `k` field; and the unlock handler's
      documented swap of `body.solutions-page` → `body.rubric-page` has
      nothing to swap. **Not fixed here** — the page was being worked on
      the same day and this is someone else's in-flight edit. Its
      `<title>` also changed without a sitemap rebuild, so
      `node tools/build-sitemap.js` is owed either way; do both in one
      pass. **S**
- [ ] **Rebuild the sitemap — the Particle Model unit is missing from the
      nav drawer.** `node tools/build-sitemap.js --check` fails; the only
      difference is the unit itself, `particle-model/deck1.html` and
      `particle-model/planner.html`, so students can't reach it from the
      drawer or search. Run `node tools/build-sitemap.js`. **S**
      *(found 2026-10-30, repo sweep)*
- [ ] **`bio-ecosystems/portfolio-solutions.html` says "Incorrect password"
      to the right password.** It still ships the empty placeholder blob,
      and its unlock handler doesn't guard on `BLOB.ct`, so a teacher is
      told the password is wrong when the real fault is that nothing has
      been encrypted. Copy the guard and message from
      `space/worksheet-revision1-solutions.html` ("This page has no answers
      in it yet…"), then encrypt the payload through
      `tools/staff-crypt.html`. **S** *(found 2026-10-30, repo sweep)*
- [ ] **Encrypt `year7-science/space/worksheet-revision1-solutions.html`.**
      Placeholder blob (empty `ct`) — locks but can't unlock. Its handler
      already gives the right "not encrypted yet" message. Run
      `worksheet-revision1-solutions-payload.html` through
      `tools/staff-crypt.html`. **S** *(found 2026-10-30, repo sweep)*
- [ ] **Untrack the committed `.pyc` files.** `.gitignore` ignores
      `__pycache__/` but eleven were committed before it did: 2 in
      `tools/__pycache__/`, 9 in
      `year11-applied-computing/unit-1/workbooks/checks/__pycache__/`.
      `git rm -r --cached` both folders. **S** *(found 2026-10-30, repo
      sweep)*
- [ ] **Delete `forces-lesson1.patch` from the repo root.** 2.6 MB, left
      over from the "Forces 1" commit (`2e52d79`); it's a diff of
      `ROADMAP-DETAIL.md` and Forces files, not site content. **S**
      *(found 2026-10-30, repo sweep)*
- [ ] **Untrack the `.abp`/`.abx` LaTeX build leftovers and ignore them.**
      Committed for the Forces lesson booklet, the Trebuchet
      Investigation, the Particle Model booklet and the Applied Computing
      Unit 1 booklet. Add `*.abp` and `*.abx` to the LaTeX block in
      `.gitignore`, then `git rm --cached` the six files. **S** *(found
      2026-10-30, repo sweep)*
- [ ] **A stale `bio-ecosystems/rubric-payload.html` makes `check-gated.js`
      report an ungated page as "ok".** The rubric has been ungated since
      8 Oct, but the old payload is still on disk (gitignored, so local
      only), and the checker pairs it with `rubric.html`. Delete the local
      payload — and see the "no blob at all" item above, which is the
      same blind spot from the other side. **S** *(found 2026-10-30, repo
      sweep)*
- [ ] **`space/deck1.html` types 📝 into six `.bookref` chips.** Use the
      `.bookref.sheet` modifier instead, and replace the five inline
      `style="display:block;margin-top:6px"` with `.bookref.stack`. **S**
      *(found 2026-10-30, repo sweep)*
- [ ] **Rebuild the Trebuchet Build Guide PDF.**
      `forces/labs/Trebuchet_Build_Guide.tex` gained ~157 lines on 16 Oct
      (`91aa537`) but the PDF is from the 15 Oct commit. xelatex ×3 from
      a scratch copy. **S** *(found 2026-10-30, repo sweep)*
- [x] **`.gitignore` has a stray trailing quote.** Stripped; confirmed
      with `git check-ignore -v` that
      `year12-algorithmics/unit-4/sat/Memo03_brief.pdf` now matches.
      **S** *(done 2026-08-16)*
- [x] **Link the two orphaned booklets in `pdfs/`.** Both moved into
      `year10-mathematics/10methods-primer/booklet/` with their `.tex`,
      and given `.pdf-frame` pages — `booklet-trigonometry.html` (39 pp,
      6A–6K) and `booklet-quadratics.html` (56 pp, 5A–5J + 7A–7I). Each
      lists its sections linked to the matching deck slide, and the
      primer hub now shows a "Question booklet" chip beside "Open deck"
      on the Ch5, Ch6 and Ch7 chapters. `pdfs/` is left in place, empty,
      with its README updated to say what it's for.
      **S** *(done 2026-08-16)*
- [x] **Add a `404.html`.** `course.css` page with the drawer, listing
      the six units that have material. It is the one page in the repo
      carrying a root-absolute path: a 404 renders at the *bad* URL, at
      any depth, so relative asset paths would 404 in turn — it uses
      `<base href="/SchoolSites/">` and everything else on the page is
      relative to that. Excluded from the nav tree via `SKIP_FILE` in
      `build-sitemap.js`. **S** *(done 2026-08-16)*

- [x] **`10methods-primer/index.html` still has an inline `<style>`
      block.** Lifted into hub.css as a named **chapter group**
      component — `.chapter`, `.ch-head`, `.ch-meta`, `.ch-links`,
      `.ch-open` — rather than accepted, because the multi-chapter shape
      recurs (year11-methods ch9/11, and Specialist calculus will want it
      if that lands as one unit with chapter sections). Two of the
      lifted rules weren't chapter-specific at all and went into the
      existing `ul.periods` block instead: `ul.periods a` (a period line
      linking straight to its slide, white not UA blue) and
      `ul.periods li b` (the lead-in section code or day, in the hub
      amber). **That second one is a deliberate visual change to
      `year12-algorithmics/unit-4/index.html`** — its `<b>Tue</b>` day
      labels were previously unstyled and now match the primer's. The
      three hub pages now carry no inline `<style>` between them;
      `check-links.js` clean at 132 pages / 1683 refs. **S**
      *(done 2026-08-16)*

### Tier 1 — Small fixes (under a session each)

- [x] **Typeset answers printed blank on `answers-blind` decks.** The
      print rule in deck.css was out-specified by the rules that hide an
      unrevealed answer's SVG, so MathJax and diagram answers stayed hidden
      on about 170 decks (Years 7 and 9 Maths, Year 11 Methods). The print
      rule now repeats those same selectors: **add a selector to one, add it
      to the other**. Checked on 7 decks across the three years: every
      answer prints, and nothing changes on screen. *(found and done 2026-12-15)*

- [ ] **Year 11 Methods 6F, slides 6 and 7: graphs fill the whole slide.**
      The rows of graphs sit in a plain `<div>`, so they stack full width
      (slide 6 is 4261px tall at 1366 wide; the deck prints on 37 pages for
      21 slides). Give the wrappers a grid class, e.g. `.two` or `.three`.
      No other Methods deck has this markup. **S** *(found 2026-12-15)*

- [ ] **`.box.key` text is 14px and the box shrinks to fit.** deck.css's
      keycap rules (`.key`, `.slide .key`) also match `.box.key`, so on
      every deck its text is smaller than in other boxes (16.5px) and,
      outside a flex slide, the box is only as wide as its words. Scope the
      keycap rules to `.key:not(.box)`, then re-check slide heights: about
      500 pages use it. Year 9 uses `.box.defn` instead. **S** *(found 2026-12-15)*

- [ ] **Per-lesson booklet solutions as a button under every lesson. M**
      Each lesson card on a unit landing page should carry a button that
      opens the booklet answers for *that lesson*, beside the existing
      worksheet link. Today the answer key is one gated page per unit, so
      a teacher or student has to unlock it and scroll to find the
      lesson. *(requested by Kodie 2026-10-30)*
      Where things stand: bio-ecosystems and Space already wrap every
      lesson card in `.deck-item` with a `.dc-wslink`, so the button slots
      in beside it. Forces (15 lesson cards) and Particle Model (1 so
      far) have no `.deck-item` wrappers and **no booklet answer key at
      all**. Decide first, then build:
  - [ ] **How the button lands on one lesson.** Two options: (a) give
        each lesson's section an id (`#lesson-3`) inside the existing
        payload, link the button to `solutions.html#lesson-3`, and have
        the unlock handler scroll to `location.hash` after it injects the
        decrypted markup — one blob, one password entry; or (b) one gated
        page per lesson — simplest links, but N blobs to re-encrypt on
        every key correction, the cost that got the rubrics ungated.
        (a) is the likely answer. Also decide whether the button is
        staff-only or also opens with the student password.
  - [ ] A `.dc-solink` (or similar) component in course.css, a sibling
        of `.dc-wslink` inside `.deck-item`, so it doesn't need a new
        wrapper and reads as a different kind of link from a worksheet.
  - [ ] bio-ecosystems — anchors in `solutions-payload` (decrypt →
        edit → re-encrypt), buttons on 11 lessons.
  - [ ] Space — anchors in `solutions-payload.html`, buttons on 10
        lessons. Keep `check-gated.js` passing (107 answers).
  - [ ] Forces — write the booklet answer key first (L on its own;
        derive from the deck answer slides, as the red answer copies
        do), add `.deck-item` wrappers, then the buttons.
  - [ ] Particle Model — same as Forces, lesson by lesson as the decks
        land; build the key alongside the booklet rather than after.
  - [ ] Note it in CLAUDE.md's "Printable worksheets" / course landing
        section once the component exists.
- [ ] **Give every unit-planner activity its own curriculum code. M**
      Every activity in a `planner.css` page should name the Victorian
      Curriculum 2.0 content description it addresses, not just the
      week. Today all four Year 7 Science planners put codes only in the
      **Focus** column, one set per week row; none of the activities in
      *Core activities*, *Optional activities* or *Assessment* has its
      own code — 79 in bio-ecosystems, 48 in Forces, 42 in Space, 42 in
      Particle Model (211 in all). Tag each activity with the codes it
      actually covers, assessments included, using the codes already in
      that row's Focus cell as the pool; flag any activity that fits
      none of them rather than inventing one. Keep the Word copy in step
      (see the planner page type note). *(requested by Kodie
      2026-10-29)*
- [ ] **Link the Particle Model unit from `year7-science/index.html`
      once it's ready to show.** The unit's `index.html` exists but
      nothing links to it — the Year 7 Science page lists only
      bio-ecosystems, Forces and Space. Possibly deliberate while it's
      in progress (claimed 27 Oct); decide when it goes live. **S**
      *(found 2026-10-30, repo sweep)*
- [ ] **`bio-ecosystems/deck11.html` carries a per-deck `<style>`** to
      stop `.bookref` chips stretching to full slide width
      (`align-self: flex-start; width: fit-content`). If that's true for
      every deck, the rule belongs in deck.css; if it's specific to this
      deck, find out why. **S** *(found 2026-10-30, repo sweep)*
- [ ] **`year12-specialist/term-3/slides/T3W00.html` sets a font inside
      a figure `<style>`.** The `.lb` rule uses the `font` shorthand with
      a family, which CLAUDE.md says to leave to deck.css's
      `.deck svg text` rule. Drop the family. **S** *(found 2026-10-30,
      repo sweep)*
- [ ] **Three MathJax pages lack the `startup.pageReady` hook:**
      `forces/planner.html`, `particle-model/planner.html` and
      `styleguide/deck-demo.html`. The rule is written for decks, so
      low impact, but the styleguide is what new decks copy from. **S**
      *(found 2026-10-30, repo sweep)*
- [ ] **`space/worksheet-revision1.html` has no marks total** in its
      `.namebar`, and Part 1 has no marks. Probably deliberate for a
      fill-in-as-we-go sheet — confirm, and if so say so in the source
      comment so the next sweep doesn't flag it. **S** *(found
      2026-10-30, repo sweep)*
- [ ] **`T3W04.html` slide 14 uses `.reveal-btn` for simulation
      controls** (`#cs-one`, `#cs-many`, `#cs-clear`). Its own script
      drives them and deck.js finds nothing to wire, so it works, but
      the class says "reveal". Give them a neutral button class. **S**
      *(found 2026-10-30, repo sweep)*
- [x] **Encrypt `year7-science/space/solutions.html`.** *(confirmed done
      2026-10-30 — full v2 blob, and `check-gated.js` matches all 107
      answers to the built booklet; found in the repo sweep)* It shipped
      `var BLOB = {salt:"", iv:"", iter:0, ct:""}` — the page locks but
      can never unlock, which is worse than not shipping it. The
      plaintext `solutions-payload.html` is right there (and correctly
      gitignored). Run it through `tools/staff-crypt.html`, paste the
      emitted line over the placeholder. **S**
- [x] **Detheme the SVG figures in `year12-specialist/term-3/slides/`.**
      All eleven decks, not just T3W01–05: 576 elements rethemed, 21
      per-figure `<style>` blocks removed, 27 `style="font-size:…"`
      prose hacks replaced. Mapping used — `#d02670`→`--accent`,
      `#9d174d`/`#9d144d`→`--accent-dark`, `#475569`→`--ink-soft`,
      `#e2e8f0`→`--line`, `#1e293b`→`--ink`, `#b45309`→`--accent-warm`
      (exactly `--c-rust-600`), `#c0392b`→`--neg`. Left literal on
      purpose: `#fff`, `#eff2fb` (neutral card wash), and `#90A4AE`
      where it draws a *second plotted curve* — that one is a data
      series, not palette. Where the same hex drew a dashed guide line
      it became `--ink-faint`. Three new deck.css components carry what
      the inline styles were doing: `.deck svg text:not([font-family])`,
      `.figcap`, `.slide-foot`. **S** *(done 2026-08-16)*
- [ ] **Decide the fate of the four bare-name legacy folders.**
      `algorithmics/`, `foundation/`, `methods/`, `specialist/` hold 8
      files between them, still on `site.css`, excluded from the nav
      drawer. Note they are *not* pure duplicates: `complexity-suite`,
      `telling-time`, `tangent-visualiser` and `slope-fields` survive
      here even though the year-prefixed copies of those placeholders
      were deleted in Aug 2026. Check whether any is a real tool worth
      keeping; if not, delete all four folders and retire `site.css`
      down to `tools/staff-crypt.html` only. **S**
- [x] **Audit the nine stub index pages.** All clean — every one carries
      the "No resources published for this subject yet" line with no
      empty `.deck-grid`, the right theme class, and a `<title>` that
      reduces to a sensible nav label ("Mathematics", "Algorithmics",
      "Foundation Mathematics"…) under its Year N section. Also
      confirmed all eight themes in tokens.css have a matching
      `.sn-t-<name>` dot rule in sitenav.css, so none is falling back to
      the generic accent. Nothing to change. **S** *(done 2026-08-16)*
- [x] **Add a link checker to `tools/`.** `tools/check-links.js` —
      dependency-free, walks every `<a href>`, `<link>`, `<script src>`,
      `<img src>`, `<object data>`, `<source>`, `<iframe>`, `<embed>`,
      poster and SVG `<use>`. Reports four classes: **MISSING**,
      **CASE** (exists with different capitalisation — works on Windows,
      404s on GitHub Pages, the one this repo is most exposed to),
      **ABSOLUTE** (root-absolute path under `/SchoolSites/`) and
      **IGNORED** (target is gitignored, so it isn't on the published
      site — catches links to `*-payload.html`). Exits 1 on any finding,
      ready for the CI item in Tier 5. Skips marimo workbook exports
      unless `--all`. It found one real break on first run (the
      styleguide deck template's home button pointed at a
      `styleguide/index.html` that doesn't exist) — now fixed. **S**
      *(done 2026-08-16)*

      Two false-positive traps it already handles, worth knowing before
      extending it: `<script>` and `<style>` *bodies* are blanked before
      matching, because JS that builds a download link reads as
      `a.href = url;` and matched as an `<a href>`; and HTML comments are
      blanked, because the root index.html deliberately keeps the
      unpublished subject cards commented out.

### Tier 2 — Ports with HTML source (one to three sessions each)

These follow a known recipe. Read the "Legacy content" section of
CLAUDE.md before starting one — the class-rename vocabulary and the two
traps (strip inline `style=` *before* renaming classes; don't promote a
Recap slide to `.exit-slide`) are written down there.

- [ ] **Port `7 Science/Forces` → `year7-science/forces-motion`. M**
      The cheapest real content win in the repo, and it completes Year 7
      Science's third unit.
  - [ ] 6 decks off the unit-local `deck.css`/`deck.js` onto shared assets
  - [ ] `experiments.html` — decide its page type (likely `course.css`
        section on the landing page, or a `profile.css` reference page)
  - [ ] Unit landing page, `theme-science`
  - [ ] `booklet/` — `.tex` + PDF + `fonts/`, embedded via `.pdf-frame`
  - [ ] 8 SVG figures — theme colours to tokens, illustrative hues left alone
  - [ ] Ballista + Trebuchet lab tech sheets as linked PDFs
  - [ ] `.bookref` chips derived from the built `.toc`
  - [ ] Trebuchet investigation docx → worksheet pages *(can defer)*
  - [ ] Quiz + gated solutions *(can defer to a second pass)*

- [x] **Port `year11-methods` chapter-9 and chapter-11 off inline
      styles, and add chapter-10. M** *(done 2026-12-02 — George)*
      **Chapter 9 landed 2026-12-02** — 9A–9G ported from the V3/V4 sources
      (not the V1 copies first committed): shared head, MathJax for all
      maths, `data-menu` slide-jump menu, teachtools, no inline styles, no
      per-deck helper code (`assets/js/probgfx.js`). `deck.js` gained paged
      steps (`data-part`) and diagram reveals (`data-reveal-svg`) for it.
      **Chapters 10 and 11 landed the same day.** 11A (V3), 11C Part 1 and
      Part 2 (V3) and the new `chapter-10` (10AB Counting Principles Prep
      with the "WWE" warm-up, 10C V4) are ported the same way; the old V1
      11C file was removed and the chapter-11 index has a card per part.
      `deck.js` gained `data-fill-svg` (sticky layer) and `data-shown`;
      deck.css gained `.pairgrid`/`.pc`. **Not published:** the
      `10AB_…_No_WWE_Warmup` variant (17 slides, same deck minus the WWE
      slide) — swap it in by re-running the port on that file if wanted.
      Nine decks became thirteen; no inline-styled content is left.
      **Methods cover shelf added 2026-12-15**: `year11-methods/index.html` shows the 12
      unit covers (`year11-methods/covers/`, 1024w + 480w) in course-outline order;
      units spanning several chapters (Gallery of Graphs and Transformations,
      Differentiation, Antidifferentiation, Counting Methods and Distributions) open
      a unit page in `year11-methods/` that links the decks in their chapter folders.
      Circular Functions links to Chapter 14 (added 2026-12-15, see below).
      **Chapters 17, 18, 20 and 21 added 2026-12-10** (19 decks; 20A from V3, 18F–G
      not in the source folder). Part-paged steps: `graphlib.js` gained
      `stageSyncPart`, `__shownNow`, `__watchBtn` and a `__partGraphs` registry so
      the decks' per-deck sync code follows deck.js whichever way it advances.
      **Chapter 14 added 2026-12-15** (14 decks: 14A–14N without 14L, plus the 14A–14G
      recap). Two families, two converters, one optional layer `assets/css/circular.css`
      (body class `circ`). 14A–14E are the older single-file layout with bespoke
      unit-circle widgets (radian builder, converter, coordinate tracer, tangent
      builder, ASTC explorer, angle explorer): the widget script is kept, nav/reveal
      code is replaced by deck.js, I do / We do / You do blocks stay as `.phase`
      (circular.css). 14F–14N and the recap each carry their own graph engine, so each
      deck's script is wrapped in an IIFE (its own `Graph`/`el`/palette shadow
      graphlib's; graphlib.js is loaded only for `el`, `__shownNow` and `__watchList`),
      the staged-reveal functions follow `data-shown` instead of owning their button,
      and `display:none` inline styles on SVG layers are kept because the widget
      scripts toggle them. **A Chapter 19 is not ported** (not in `HTML Lessons`).
      **Chapter 13 added 2026-12-10** (8 decks, 13A–13H; the "side by side" variants were not used).
      **Chapter 6 added 2026-12-10** (11 decks, 6A–6K, V2 sources), same converter.
      **Chapters 4, 5 and 7 added 2026-12-10** (17 decks: 4A, 4B, 4D, 4F,
      Gallery of Graphs; 5A–5H, 5G/5H from the V2 sources; 7A–7D), same family
      and same converter as Chapters 2 and 3; each has an `index.html`.
      **Chapters 2 and 3 added 2026-12-02** from `HTML Lessons` (2B, 2H;
      3D–3L and Domain & Range — 12 decks): a different deck family (own
      `Graph`/`G()` helper, hinge multiple choice, `.sk` answer sketches),
      so `assets/js/graphlib.js` and a block of components in deck.css
      (`.hopt`, `.qstate`, `.qgrid`, `.ansrow`, `svg.sk`, `.vocab`…); deck.js
      now puts `.revealed` on a `.qcard` once its answer is up. The classroom
      timer in the sources is dropped (teachtools has one). Each source's
      older V1/V2 copies in the `SS` folders were not used.
      Both chapter indexes were already ported to `course.css`, so it's
      the decks only. Same recipe as Forces, plus: these are maths decks,
      so check every MathJax config block has the `startup.pageReady`
      hook and that no deck carries its own copy of `tex-svg.js` instead
      of the vendored one.
      *Scoped 2026-12-02:* none of the nine load MathJax at all — maths is
      CSS markup (~1,040 `.m`, ~780 `.mu`, 174 numeric `.fr` fractions,
      which become `\dfrac`). Each carries ~12 KB of inline CSS, ~14 KB of
      its own nav JS (`go()`, `data-ans` / `data-step-list` /
      `data-ans-panel` reveals) plus a runtime `Graph` class that draws
      the SVG figures and slider widgets (`.ctrl`), and 22–34 inline
      `style=` attributes. Most classes exist in deck.css; no canonical
      equivalent yet for `.tip`, `.defbox`/`.dlab`, `.qchip`, `.qparts`,
      `.facts`, `.rd`, `.slim`, `.qrefrow`, `.note-key`, `.mbanner`,
      `.title-wave` — map to `.box.hint`, `.box.defn` etc. where the role
      matches rather than adding components. Once ported, remove
      sitenav.js's `go()` fallback (see CLAUDE.md, in-lesson search).

- [ ] **Handwriting Tasks → worksheets. M**
      20 docx literacy tasks. Nine map onto bio-ecosystems topics
      (classification, food webs, ecosystems, adaptations, biodiversity,
      Caring for Country), six onto a future mixtures unit, three onto
      forces. Do them in unit batches as each unit lands, not as one
      20-file push. Note task 20 (Caring for Country) uses `.fnbox`.

- [x] **Port Year 7 Mathematics Whole Numbers (Ch 1) → `year7-mathematics/whole-numbers`. M**
      *(done 2026-12-08 — George)* 11 decks (1A–1I + AL1, AL2, 143
      slides) from the OneDrive `Year 7/Maths/HTML Lessons/Whole Numbers`
      V1 files, onto the shared system with `theme-maths` + `wb-maths`,
      teachtools and the slide menu. Unit index (`.deck-card` + `.dc-num`,
      Lessons / Above level groups), subject index card, root Year 7 card
      un-hidden. New shared pieces: `assets/js/numfig.js` and the Year 7
      Maths block at the end of deck.css (see CLAUDE.md). Repaired the
      V1 per-character Summary lists in 10 of 11 decks. Also fixed
      `.pill-ext` under the workbook layer (white on cream — it was
      unreadable on Space decks 4 and 10 and Forces deck 11 too).
  - [x] **Number Patterns (Ch 2) → `year7-mathematics/number-patterns`**
        *(done 2026-12-08 — George)* 12 decks (2A–2J + AL1, AL2, 156
        slides); 2K (Cartesian plane) left out at George's request. Same
        converter, now generalised and kept in `tools/y7-maths-port/` for the next units, blind
        answers from the start, per-character Summary lists repaired.
        numfig.js gained the unit's seven figure kinds (factor rainbow,
        hops, dot array, rectangle, factor/multiple line, sequence, factor
        tree), and any element with `data-steps-for` now fills in with its
        steps (2J's input/output table). 2G's square roots are MathJax.
  - [x] **Student workbook, Whole Numbers + Number Patterns** *(done
        2026-12-08 — George)* A4 PDF generated from the 17 site
        decks (numeracy, warm-up, intentions, key idea, I Do/We Do, problem
        solving, textbook table per lesson; two 2-page unit reviews; a CAT review of 51 new
        problem-solving questions, answers checked at build), red teacher
        copy gitignored. `year7-mathematics/workbook.html`; tools and rebuild
        steps in `tools/y7-maths-port/workbook/`.
  - [x] **Fractions and Percentages (Ch 3) → `year7-mathematics/fractions`**
        *(done 2026-12-08 — George)* 14 decks (3A–3J; 3B, 3E, 3F, 3G have
        two lessons each, files 3B1/3B2 etc.), 185 slides, blind answers,
        textbook start pages on slide 11. Stacked fractions are MathJax;
        numfig.js gained fbar, fbars, fnl, fgrid. Workbook: see below.
  - [x] **Statistics and Data (Ch 8) → `year7-mathematics/statistics`**
        *(done 2026-12-09 — George)* 8 decks (8A–8F + AL1, AL2), 104
        slides, blind answers, textbook start pages. numfig.js gained dtype,
        dotplot, bars, linegraph, sector, divbar; stem-and-leaf tables are
        `table.tbl.stemleaf`. Workbook: see below.
  - [x] **Workbooks: Statistics and Data, Fractions and Percentages**
        *(done 2026-12-09 — George)* A4, one per unit (46 and 109 pages),
        same seven parts per lesson, a unit review and a CAT review of new
        questions (`questions_statistics.py`, `questions_fractions.py`,
        answers checked at build, checked against the slides for repeats).
        Generator now finds slides by place and takes `--book` /
        `--questions`; pages `statistics/workbook.html`,
        `fractions/workbook.html`. Teacher copies gitignored.
  - [x] **Decimals and Percentages (Ch 5) → `year7-mathematics/decimals`, with its workbook**
        *(done 2026-12-09 — George)* 9 decks (5A–5I), cover art, textbook
        start pages; place-value tables `table.tbl.pv`. 5B hinge answer
        corrected (A, 4.35). Workbook 60 pages, `questions_decimals.py`,
        page `decimals/workbook.html`; teacher copy gitignored.
  - [x] **Algebra (Ch 4) + Equations (Ch 9), with one combined workbook**
        *(done 2026-12-09 — George)* 7 + 8 decks and 11 above-level
        Algebra decks, older template normalised by `old2v1.py`. One book
        for the shared CAT, 102 pages, `questions_algebra_equations.py`,
        page `algebra/workbook.html` (card on both unit pages). Generator
        now reads slide roles; Fractions book rebuilt (3 wrong figures).
  - [x] **Directed Numbers (Ch 6) → `year7-mathematics/directed-numbers`, with its workbook**
        *(done 2026-12-10 — George)* 6 decks (6A–6D, 6EF, 6E) + AL1–AL2;
        number lines and counters as numfig `intline` / `counters`.
        Workbook 42 pages, `questions_directed_numbers.py`, page
        `directed-numbers/workbook.html`; teacher copy gitignored.
  - [x] **Geometry (Ch 7) + Measurement (Ch 10), with the CAT 6 paper and rubric** (14 Dec 2026)
        → `year7-mathematics/geometry` (7A–7J) and `measurement` (10A–10J,
        alternates 10D2 and 10IJ, AL1–AL5). JS figures baked to static SVG
        by `gm_bake.py`; `cat6/rubric.html` (CAT paper kept off the site) (4 strands, 59
        marks, from George's rubric workbook); Volume of Prisms worksheet
        PDF on the measurement page. Workbook (135 pp., one CAT) added 14 Dec.
  - [x] **Probability (Ch 8G–8I + L8 two-step), with its workbook** (14 Dec 2026)
        → `year7-mathematics/probability` (+ AL1–AL3); 31-page workbook,
        `questions_probability.py`. All eleven Year 7 units are now live.
  - [x] **Above-level program: Whole Numbers + Number Patterns** (14 Dec 2026, for George's review)
        → WN AL3–AL6, NP AL3–AL7 (Levels 8–9, written in `tools/y7-maths-port/above_level/`)
        and `booklet/Whole_Numbers_Number_Patterns_Above_Level_Yr7.pdf` (69 pp.).
  - [ ] Above-level decks and workbooks for the other nine units, after George's review. **L**
  - [ ] Add a `.numfig` / `.colcalc` slide to `styleguide/deck-demo.html`. **S**

### Tier 3 — LaTeX → HTML conversions (several sessions each)

No HTML to rename — the beamer source has to be re-authored as decks.
Budget more than the page count suggests: the maths and diagrams are the
slow part, not the structure.

- [ ] **Algorithmics Unit 3 → `year12-algorithmics/unit-3`. L**
      Unit 4 is built and is the template — copy its folder shape
      (`slides/`, `problemsets/`, `revision/`, `workbooks/`, hub
      `index.html`, gated `solutions.html`) exactly.
  - [ ] `AOS1 - AlgoSlides.tex` → decks
  - [ ] `AOS2 - Algorithm Design.tex` → decks
  - [ ] Problem sets AOS2PS1–5 + the two graph extras → `problemsets/`
  - [ ] SAC1 materials → staff-gated
  - [ ] Marimo workbooks — **note** the injector skips marimo exports
        because a re-export overwrites the edit; follow Unit 4's pattern
  - [ ] Hub page with the unit calendar
  - [ ] Then uncomment year12-algorithmics's Unit 3 card

- [ ] **Year 11 Algorithmics → `year11-algorithmics`. L**
      Depends on how much Unit 1/2 material exists — the `Algorithmics`
      folder is mostly Units 3&4. **Audit the source before committing to
      this one**; it may turn out to be a Tier 4 authoring job.

- [ ] **Specialist calculus → `year12-specialist`. L**
      Five beamer chapters: Ch8 Differentiation, Ch9 Integration,
      Ch10 Applications, Ch11 Differential Equations, Ch12 Kinematics.
      Decide the folder shape first — per-chapter units, or one
      `calculus/` unit with chapter sections. `term-3` already covers
      kinematics from the calendar side, so **check for overlap with
      Ch12 before duplicating it**.
      There's a partial `website/ch12.html` in the source folder worth
      looking at as a starting point.
      Heavy maths: every expression whole-typeset in MathJax, `.working`
      for lines of working, `\phantom{}` for `=` alignment.

- [ ] **Term 3 staff layer. M**
      `TeacherCompanion-T3.tex`, `PracticeSAC3` + marking scheme, and the
      SAC 2 Task A/B solutions all exist unported. This is the gated-page
      recipe, and term-3 currently has no `solutions.html` at all.

### Tier 4 — Authoring from scratch (large, open-ended)

Eight of the nine stub subjects have **no source material at all**. Be
honest about that: a stub with a truthful "nothing published yet" line
is better than a card promising a tool that doesn't exist — that
principle already cost twelve placeholder pages in Aug 2026, don't
re-earn it.

- [ ] **Year 7 Chemistry (Mixtures) → `year7-science/particle-model`. L**
      *(in progress — Kodie, 2026-10-27)* Rescoped as **The Particle Model**
      for 2027: 10 weeks × 3 lessons, VC2S8U05 + VC2S8U06, two assessed
      investigations (solubility vs temperature in W8, recovering salt
      from rock salt in W10), each closed by an open-booklet test. Built on
      the Forces pattern. **Booklet complete** for every taught lesson
      (1–21, 25–27; 2026-10-29); deck 1 built, decks 2–27 and the two
      investigation booklets still to do. `planner.html` holds the full
      30-lesson sequence. Six Stile PDFs and one revision page to work from — enough to
      scaffold a unit outline, not enough to port. Would complete Year 7
      Science as a full-year program (Bio · Space · Forces · Mixtures)
      and absorbs six of the Handwriting Tasks.
- [ ] **year7/8/9-mathematics. L each** Nothing exists. Three full
      junior maths programs is the largest single commitment in this
      file — treat each as its own project, and probably don't start one
      until Tiers 0–3 are clear.
  - [x] **Year 9 Mathematics: Linear Equations** (Chapter 2) →
        `year9-mathematics/linear-equations/`, from Mr Macindoe's Beamer
        slides. *(done 2026-12-15 — see "Landed — Year 9 Linear Equations")*
- [ ] **year12-methods, year11-specialist, year11-foundation,
      year12-foundation. L each** Nothing exists.
- [ ] **year10-algorithmics: Intro to Algorithms & Computer Science
      (2027). L** *(in progress — Kodie, 2026-11-30)* Year 10 one-semester
      elective, 18 weeks × 4 periods, six units around the Outpost Kepler
      story (Secure Systems → Thinking Machines → First Programs → Data
      Structures → Searching & Sorting → Networks & Graphs), 3 CATs.
      Python in in-browser marimo workbooks only.
  - [x] Unit plans for all six units *(done 2026-11-30)*:
        `year10-algorithmics/<unit>/planner-data.json` →
        `planner.html` + NHS Word copy via `tools/build-planners.js`
        (now multi-course; Year 7 output unchanged). Scope & Sequence
        (Word) from the same data via `tools/build-scope.js`, which stops
        if a lesson's `wk` disagrees with its position in the sequence.
        Curriculum text verbatim from VC2 Digital Technologies Levels 9–10.
        Placeholders (`{{PH:…}}`) mark every deck, booklet page, workbook,
        CAT paper and rubric still to build.
  - [ ] Unit 1 Secure Systems: decks 1–8, A5 booklet (R1–R2), unit
        landing page. All unplugged, no workbooks. **Lesson 1 landed
        2026-11-30 for format sign-off** — `secure-systems/deck1.html`
        (16 slides, booklet views), `secure-systems/booklet/`
        (A5, 20 pp. with front matter and glossary; shared style
        `year10-algorithmics/booklet-style.tex`, fonts from
        `assets/vendor/fonts/`, Outfit vendored there), `secure-systems/index.html`.
        `tools/booklet_pages.py` now builds in a scratch mirror of the repo
        so booklets that reach outside `booklet/` resolve; Year 7 output
        unchanged. Cover art (Kodie's, 30 Nov) in `year10-algorithmics/covers/` as 1024w + 480w 2:3 JPEGs, on the booklet (Name/Class box and label drawn over it in TeX, so the art carries neither), the unit hero, the deck title slide and the course home's cover shelf; Units 2–6 covers (Kodie's art, 30 Nov) carry a typeset title block added in PIL (Outfit SemiBold, navy) since the art came without lettering; they sit in the course home's Coming soon row until each unit lands. Lessons 2–8 wait on Kodie's sign-off of Lesson 1.
  - [x] A5 lesson booklets for all six units *(done 2026-11-30)*:
        `<unit>/booklet/<Unit>_Booklet_Yr10.{tex,pdf,abx}` + `fill.py` +
        `pages/pNN.jpg` (Units 1–6: 80, 80, 144, 88, 92, 104 pp.). One
        section per lesson, learning intentions verbatim from the planner;
        a reading lesson runs A reading · B vocabulary · C key questions
        (two per page, on facing pages) · D knowledge · E I do + We do ·
        F practice + stretch, any other lesson starts at vocabulary. Each
        lesson has an ink symbol (`\symi`…) in its opener. Coding lessons
        (Units 3–6) are paper practice: predict the output, trace tables,
        fix the bug, pseudocode in VCAA conventions (`pycode` / `pseudo`
        environments, DejaVu Sans Mono vendored). Unit 6 uses one outpost
        tunnel graph throughout; its weights are chosen so fewest-tunnels
        and shortest routes differ (H to P). Answer slots carry literal
        keys (`3.t1-r2c2` …) ready for teacher copies. The `.tex` is the
        source of truth — edit it, then `python3 fill.py` in its folder.
        Planner booklet lines are generated: after a rebuild run
        `python3 tools/year10_planner_pages.py` then
        `node tools/build-planners.js` (needs each booklet's `.aux`).
  - [ ] Teacher answer copies of the six booklets (keys are in place).
  - [x] Unit 1 decks 1–8 *(done 2026-12-09)*: `secure-systems/deck1–8.html`,
        every task slide with a booklet view checked against the PDF, a
        check-and-correct slide per lesson, and the unit page's contents
        (Weeks 1–2) and planner linked. Two new optional modules,
        `cipherwheel` (Lessons 2–3) and `hashdemo` (Lesson 4), are in
        CLAUDE.md. `secure-systems/questions.js` is the Unit 1 retrieval
        bank (40 questions, five per lesson) used by Lesson 8's quiz slide;
        later units' decks can draw on their own bank the same way.
  - [x] Unit 2 decks 1–8 and unit page *(done 2026-12-09)*:
        `thinking-machines/deck1–8.html`, `thinking-machines/index.html`,
        `thinking-machines/questions.js` (40 questions; Lesson 8's quiz).
        New shared module `bitcards` (Lesson 3) is in CLAUDE.md. Unit 2's
        cover moved from Coming soon to the live shelf; planner deck links
        filled.
  - [x] Unit 3 decks 1–16 and unit page *(done 2026-12-09)*:
        `first-programs/deck1–16.html`, `first-programs/index.html`,
        `first-programs/questions.js` (75 questions, five per lesson 1–15;
        quizzes open Lesson 9 and Lesson 16). Python on slides uses the
        new code markup in deck.css (see CLAUDE.md, Deck rules). Every
        output a slide shows was run in Python. Unit 3's cover moved to the
        live shelf; planner deck links filled. Lesson 2 asks for the
        workbook "from the link your teacher gives you": link the marimo
        workbooks from the decks once they exist.
  - [x] Unit 4 decks 1–10 and unit page *(done 2026-12-10)*:
        `data-structures/deck1–10.html`, `data-structures/index.html`,
        `data-structures/questions.js` (45 questions, five per lesson
        1–9; Lesson 10 opens with the quiz). Two new shared modules,
        `adtsim` (live stack/queue, Lessons 4–6) and `markovsim` (Markov
        generator, Lessons 8–9), are in CLAUDE.md. Every printed output on
        the slides was run in Python, so sets and dictionaries print with
        Python's single quotes. Cover moved to the live shelf; planner
        deck links filled.
  - [x] Booklet corrections, Units 3 and 4 *(done 2026-12-10)*. Unit 3:
        Stretch 2.4 now says *older* Python blamed line 4 (3.10+ says
        `'(' was never closed` on line 3); Task 11.2 says it prints 20
        and then `None`; three glossary entries had unclosed quotes. Unit
        4: Lesson 3's set output in Python's single quotes; Task 10.3 says
        `biggest` has two bugs. Rebuilt in the container (TeX Live 2023,
        which reproduces the committed PDFs byte for byte); every `.aux`
        label is unchanged, so no page number moved. Only the 8 page
        images that changed were replaced. Decks 3.2 and 4.10 match.
  - [x] Unit 5 decks 1–11 and unit page *(done 2026-12-10)*:
        `searching-sorting/deck1–11.html`, `searching-sorting/index.html`,
        `searching-sorting/questions.js` (50 questions, five per lesson
        1–10; Lesson 11 opens with the quiz). New shared module `sortsim`
        (step-through of all five algorithms) is in CLAUDE.md. Every trace,
        pass list and count on the slides was checked by running the
        booklet's own code. Cover moved to the live shelf; planner deck
        links filled.
  - [x] Unit 6 decks 1–11 and unit page *(done 2026-12-10)*:
        `networks-graphs/deck1–11.html`, `networks-graphs/index.html`,
        `networks-graphs/questions.js` (45 questions, five per lesson 1–9;
        Lesson 10 opens with the quiz). New shared module `graphsim` (BFS,
        DFS and Dijkstra step-through, collapsible tunnels) is in CLAUDE.md.
        Every trace, route, tree and total on the slides was checked by
        running the booklet's own code. Cover moved to the live shelf and the
        Coming soon row removed from the course home; planner deck links
        filled. No booklet errors found in Unit 6.
  - [x] Unit 3 marimo workbooks *(done 2026-12-10)*: 3.2, 3.3, 3.4, 3.5,
        3.7, 3.8, 3.10, 3.11, 3.12, 3.13, 3.15, 3.16 at
        `first-programs/workbooks-web/`, generated from `workbooks/spec/` by
        the new `tools/build-y10-workbooks.py` (see CLAUDE.md, "Year 10
        Algorithmics workbooks"). 47 tasks; `--test` runs each check against
        a model answer and 102 wrong answers. Linked from each coding deck's
        You do slide, the unit page and the planner. Model answers are in
        the gitignored `spec/solutions.py`: keep a copy somewhere safe.
        **Open one at school** to confirm Pyodide loads there (not testable
        from the build container).
  - [x] Unit 4 marimo workbooks *(done 2026-12-10)*: 4.1–4.3, 4.5–4.9 and
        4.10 (practice for CAT 2, checks on) at `data-structures/workbooks-web/`.
        35 tasks, tested against model answers and 76 wrong answers. Linked
        from the decks, unit page and planner.
  - [x] CAT 2 workbook *(done 2026-12-10, not published)*: "Supply audit",
        seven questions (lists, debugging, dictionaries, a queue class, a
        test table, a stretch) in the gitignored `data-structures/cat2/`.
        **On CAT day:** copy `cat2/ready-to-publish/w11.html` to
        `data-structures/workbooks-web/w11.html`, run `node
        tools/build-sitemap.js`, push, and replace the planner's
        `{{PH:CAT 2 workbook}}` with `workbooks-web/w11.html`. Mark with
        `cat2/teacher/` (checks on). Still needed: its rubric, and a decision
        on how students hand in (the workbook tells them to download it).
  - [x] Unit 5 and 6 marimo workbooks *(done 2026-12-10)*: 5.1, 5.2,
        5.4–5.6, 5.8 and 5.9 (the Lesson 9 stretch: merge, merge sort, a
        first recursive function) at `searching-sorting/workbooks-web/`;
        6.3–6.5, 6.8 and 6.9 at `networks-graphs/workbooks-web/`. 23 and 17
        tasks, tested against model answers and 45 and 31 wrong answers.
        Linked from the decks, unit pages and planners. Units 3–4 and CAT 2
        were re-exported at the same time for the new loop guard.
        **Still to check live after the push:** that the guard stops a
        runaway loop twice in a row in Pyodide (it now uses
        `sys.monitoring`; try 5.8's `sort_c` on `[2, 2, 1]`, twice).
  - [ ] Units 2–6, CAT papers and rubrics (add Digital Technologies to
        `tools/build-curriculum.py` first, so the rubric builder has the codes).
  - [x] Unhide the root-page card once Unit 1 lessons land *(done 2026-12-09)*.
- [ ] **Year 11 Applied Computing content → `year11-applied-computing`.
      L** Scaffold landed 3 Sep 2026 (see Part 1); the frame, outlines
      and PSM reference are done. Outstanding, in teaching order:
      Unit 1 AOS 1 decks (weeks 1–8) and the database/SQL folio;
      Unit 1 AOS 2 Python decks (weeks 9–16) and folio; marimo workbooks
      for both; LaTeX assessment booklets under each unit's `booklet/`;
      Unit 2 AOS 1 project scaffolding and AOS 2 cyber security decks
      plus the teacher-provided case study. Unit 1 is the half to build
      first — it is taught in Semester 1. *(in progress — Kodie, 17 Oct 2026)*
      Dataset and all 16 AOS 1 decks landed 17 Oct 2026; the eight marimo
      workbooks, eight revision worksheets and the Unit 1 lesson booklet
      (topics 1–4 of 16) landed 18 Oct 2026; see Part 1.
      Summer holiday homework landed 9 Nov 2026; see Part 1.

**Ordering note:** don't take a Tier 4 subject purely because it's next
alphabetically. Prefer whichever you're actually teaching, or whichever
completes a year level that's already half-built (Year 7 Science is one
unit from complete; Year 12 Specialist and Algorithmics are each one unit
from complete). Finishing a year level is worth more to a student than
starting a new one.

### Tier 5 — Platform work (ongoing, do between content pushes)

- [ ] **Year 7 Science workbook redesign.** **L** *(in progress — Kodie, 2026-11-05)*
      Year 7 Science moves to a printed-workbook look taken from the unit
      covers (`year7-science/covers/`). Decisions, all Kodie's (4–5 Nov 2026):
      - **Scope:** Year 7 Science only, under its own theme, so no other
        subject changes until it is proven.
      - **Web:** cream paper with grain, plus a charcoal version for dark
        mode. Headings in a geometric sans (Outfit), Year 7 only. One accent
        per unit, taken from its cover: Ecosystems green, Space navy, Forces
        rust, Particle Model teal.
      - **Decks:** content slides go cream too. I do / We do / You do are
        remapped to cover colours, and answer green / error red are nudged
        toward the palette. This is a deliberate Year 7 exception to the
        "pedagogy colours never change" rule — update CLAUDE.md when it
        lands.
      - **Book navigation:** clicking a cover grows it and swings it open
        into the unit page (cross-document View Transitions; Firefox falls
        back to a plain load). The unit page is a contents spread of lesson
        pages, each captioned "Turn to page N", where N is the lesson's real
        start page in the printed booklet, read from the build's `.aux`. A
        short page-flick (~0.6 s) plays on every click before the deck
        opens. Reduced motion skips all of it. Lesson pages are
        typographic (number, title, unit-colour shape) until a unit has
        lesson symbols (Space has them).
      - **Booklets** (lesson, investigation and teacher copies): reworked
        for **A5**. The copier's booklet mode folds plain A5 pages onto A4,
        so use mirrored margins, and the build pads to a multiple of 4
        with a unit glossary (from each lesson's key vocabulary), then
        notes pages. All of Kodie's writing-space rules stay at full size
        (5 cm boxes, 1.5 cm rows, 9 mm dotted thirds), so page counts grow
        about 1.5–2×. Tables too wide for A5 get a landscape page. Colour
        cover, **black-and-white interior**: each lesson opens with a band
        carrying ink-style line art, the lesson number and title. I do / We
        do / You do are told apart by an icon and border style (solid /
        dashed / heavy), not colour. Teacher copies keep red answers
        (mostly read on screen).
      - **Worksheets:** the HTML worksheets stay A4 but take the new look
        and the B&W box system.
      - **Flip-book:** a tool renders each booklet page to an image, and
        the unit page shows the booklet as two-page spreads with the same
        page-turn. A check fails if the images are older than the PDF. The
        PDF download stays.
      - **Booklet view on slides:** a small, always-visible view of the
        whole booklet page, with the task's box outlined in the unit colour.
        A click or key enlarges it. The slide names the answer slot by its
        key (Forces style, e.g. `6.t3b`); the booklet build records each
        box's position, so the outline follows renumbering. The build fails
        on an unknown key. This replaces `.bookref` wherever a slide points
        at a task.
      - **Lesson art** (Kodie sourcing): colour for site and decks, plus an
        ink version for booklets made from the colour image so the
        compositions match.

      Build order:
      - [x] 1. Year 7 theme (paper, charcoal, Outfit, unit accents) and the
            index on it. *(done 2026-11-05: `body.workbook` + `wb-eco|space|
            forces|particle` tokens in tokens.css, light and dark;
            `assets/css/workbook.css` layer, course-page only so far;
            sitenav search box and kbd now mix with `--sn-panel` instead of
            white so the drawer works on charcoal — same result elsewhere)*
      - [x] 2. Space contents page + cover-open and page-flick transitions.
            *(done 2026-11-05: `space/index.html` is now a contents spread —
            10 lesson pages by week with real booklet pages (2, 8, 11, 14,
            20, 23, 28, 33, 38, 42) from `tools/booklet_pages.py`, resource
            tabs, every former card kept under "Also in this unit";
            `assets/js/workbook.js` for the opening and the flick)*
      - [ ] Index covers for Ecosystems and Forces still open straight
            into their old pages (no opener until step 7). That is
            expected, not a bug.
      - [x] Space lesson symbols, all 10, in colour and ink.
            *(done 2026-11-09: `tools/space_symbols.py` → `space/img/symbols/`
            (site) and `space/booklet/art/` (booklet). The Space contents page
            leads each lesson page with its symbol; descriptions moved under
            the page. The A5 trial's headings switched from Poppins to Outfit
            (`booklet/fonts/Outfit-*.ttf` + OFL) to match the site.)*
      - [x] Particle Model contents page, opener and lesson symbols.
            *(done 2026-11-10, Kodie's calls: Lessons 1–15 only — mixtures,
            solutions and separation (16–30) move to the Separation unit for
            2027; lessons without a deck show as `div.lesson-page.is-soon`
            "Deck coming", not links; the cover is live on the shelf.
            `tools/particle_symbols.py` → `particle-model/img/symbols/` +
            `booklet/art/`; booklet pages 3–117 via `booklet_pages.py`. The
            booklet PDF and planner still hold Lessons 16–30 until Separation
            is built.)*
      - [x] Particle Model decks 2–6 (Weeks 1–2). *(done 2026-11-10: same
            structure as deck 1 — review quiz, vocabulary, reading, every
            booklet Worked Example as I do with its We do, practice, above
            level, recap; booklet page refs from the build; 60 retrieval
            questions added to questions.js; "Lesson N of 15". Decks 7–15 to
            come.)*
      - [x] **Landing pages site-wide + Ecosystems and Forces contents pages**
            (Kodie, 2026-11-10). 53 course and hub pages on paper (new hub-page
            rules in workbook.css); Ecosystems and Forces rebuilt as contents
            spreads with cover opening, 29 new lesson symbols (colour + ink),
            booklet page numbers, every old card kept under "Also in this unit".
            Open: the Ecosystems PDF predates its source (see CLAUDE.md).
      - [x] **Workbook deck look site-wide** (Kodie, 2026-11-10 — widened
            from Year 7 only). All 112 decks: workbook body class + subject
            colour (new wb-maths / wb-specialist / wb-algorithmics /
            wb-computing in tokens.css), Outfit, section slides as flat
            divider pages, Year 7 title covers; page-builder writes the same.
            Box padding tightened so slides keep their height: of 2,263
            slides measured before/after, 6 newly need a scroll (all but one
            by under 25 px). Booklet views on all 42 Year 7 decks (415
            views, page images for all five booklets), every page checked
            against its PDF — 38 stale numbers corrected. Not done: inline
            SVG diagrams outside Space Lesson 1 keep their old hard-coded
            colours.
      - [ ] 3. Space booklet rebuilt as A5 with the new look and box
            positions recorded — **test-print on the school copier in
            booklet mode before going further**.
            *Trial done 2026-11-06 (Kodie: "do not overwrite originals yet"):
            `space/booklet/a5-test/` builds **Section 1 only** as A5 from the
            untouched master — `make_a5_test.py` (generator; fails on any lost
            word) + `fill_a5.py` (Particle Model page filler, A5 geometry) →
            `Space_Section1_A5.pdf`, 16 pages, so no padding needed. In it: colour
            cover, opener band with the Lesson 1 ink symbol, Key vocabulary
            write-in table (12 words from the section's own bold terms), I do /
            We do / You do as solid / dashed / heavy frames with 1–3 dot tabs,
            Key idea, Above level (double rule), Country (dotted), no marks,
            dotted thirds for written answers and plain boxes for calculations,
            You do sets each on one page, ink-pattern Earth and Sun diagrams,
            glossary with page refs, pad-to-4 with notes pages. **Next: Kodie
            test-prints it in booklet mode.** Not yet in the trial: recorded box
            positions for the slide highlight (needs answer-slot keys, Forces
            style), headings still Poppins (Outfit not vendored).*
      - [ ] **Two books, not one** (Kodie, 2026-11-06). The full A5 booklet
            would run ~100–110 pages (27 folded sheets), past what a booklet
            stapler takes, so Space prints as a **core book** (Lessons 1–7,
            including optional Lesson 4; est. ~75 pp, ~19 sheets) and an
            **extension book** (above-level Lessons 8–10; est. ~35 pp, ~9
            sheets). Each has its own cover, glossary and pad-to-4. Lesson
            numbers continue (the extension book opens at Lesson 8). Page
            numbers restart in each book, so "Turn to page N" on the contents
            page and the slides' booklet view must also name the book
            (e.g. "Extension book, p. 5"): `booklet_pages.py` reads the labels
            per book, and a lesson's `data-booklet` names its book's `.tex`.
      - [ ] **Master booklet bug:** `~1,200 km`, `~5,400°C`, `~15 million°C`,
            `~5,778 K` in §1.2/§1.4 use `~` for "about", but in LaTeX `~` is an
            invisible non-breaking space, so the printed booklet drops it
            ("radius 1,200 km"). Use `\textasciitilde` or "about". Fixed in the
            A5 trial only. **S** *(found 2026-11-06)*
      - [ ] 4. Page-image tool, then the flip-book and the booklet view on
            slides.
      - [x] 5. One cream Space deck with the booklet view, for testing on a
            Year 7 panel. *(done early 2026-11-05, at Kodie's request, on
            the current A4 booklet: `space/deck1.html` on the workbook look,
            8 booklet views from labels (`sub:1.2–1.4`, new `y8:1.mag` /
            `y8:1.moon`), page images from `tools/booklet_images.py`, B key.
            Still to come with step 3: the outline round the exact box, and
            re-pointing at the A5 pages — both just a re-run of the two tools
            once the booklet records box positions. **Test it on a Year 7
            panel.**)*
      - [ ] 6. Year 7 worksheets restyled (A4).
      - [ ] 7. Roll out: Forces, Particle Model, Ecosystems, investigation
            booklets, teacher copies.
      - [ ] Separation Technologies and Techniques cover (Kodie supplying).

- [x] **Generic rubric marker (tier 1 of the rubric-builder idea).** Split
      `space/rubric.html` into a shared engine (`assets/js/rubric.js` +
      `assets/css/rubric.css`) and a per-assessment rubric file, so one
      engine marks any assessment; add a page that opens any rubric file.
      **M** *(done 2026-11-01 — see "Landed — shared rubric engine")*
- [x] **Rubric builder (tier 2).** A form page that writes a rubric file:
      pick strands from Victorian Curriculum 2.0 content descriptions (with
      `code`) or write your own; enter the task's parts, questions and
      marks; tag each question to a strand and band; draft band descriptors
      and comment phrases from the achievement standard. Live
      `validateRubric()` warnings while editing, and *Open in marker* hands
      the result straight to `tools/rubric-marker.html`. Needs a bundled
      JSON of the curriculum codes for the subjects in use — **check VCAA's
      copyright terms** before offering it beyond this school. Could also
      read a booklet PDF's `QN.M (n marks)` lines to prefill questions. **L**
      *(done 2026-11-01 — see "Landed — rubric builder")*
- [ ] **Strand libraries for the rubric builder — Year 8 Mathematics first.**
      Kodie's call (14 Dec 2026): rubrics start from a shared, reviewed set
      of curriculum strands that teachers tick, instead of each teacher
      drafting strands per assessment. One strand per discrete skill, bands
      as a progression (band 1 Level 7, bands 2–3 Level 8, band 4 Level 9),
      stable ids so results compare across tasks. Then Year 7 Science from
      the Space / Forces / Ecosystems rubrics, and the other levels. **M**
      *(Year 8 Mathematics done 2026-12-14 — see "Landed — strand libraries"; Year 7 Science and other levels still to do)*
- [ ] **More of the curriculum in the builder.** `vc2-curriculum.js` has
      Science 7–10 and Mathematics 7–10A — the areas taught here. Another
      area or F–6 is a download into `tools/vcaa/` and a re-run of
      `tools/build-curriculum.py` (a new learning-area letter needs a line
      in its `SUBJECTS`). Other charts may lay out their tables differently;
      the script stops with a message rather than guessing. **S each**
- [x] **Achievement-standard snippets by strand.** The builder offers the
      whole level standard (30 sentences for Science 7–8). Mathematics'
      chart already splits the standard by strand, so the snippets could be
      narrowed to the linked code's strand; Science's would need sentences
      matched to sub-strands by hand. **S** *(done 2026-11-02 — grouped as
      Towards / At / Above from the continuum; see "Landed — Towards / At / Above")*
- [ ] **Port bio's rubric onto the shared engine.** `bio-ecosystems/rubric.html`
      still carries its own copy of the old engine (ticks, species artefact,
      own palette). As a rubric file it would be all-`max: 1` criteria; the
      per-student species line is the one feature the shared engine dropped
      (it was dormant on Space) and would need restoring as an optional
      rubric field. Keep `ecosystem-rubric:v1` as its `storageKey`. **M**
- [ ] **Inline `style=` sweep outside SVGs.** About 430 attributes
      across 57 pages, mostly spacing (`margin-top:12px` and friends).
      Worst: Specialist T3W01–T3W08 (10–20 each), Algorithmics
      U4W01–U4W04 and U4T16, `space/deck1.html` (17). Inline hex is
      concentrated in `space/revision1.html` (23) and `space/deck1.html`
      / `deck10.html`. Do each deck when next touched, not as one push.
      *(counted 2026-10-30, repo sweep; year11-methods excluded — it has
      its own Tier 2 item)*
- [ ] **Repo weight — half answered.** `year12-algorithmics/unit-4/workbooks`
      is 27 MB because each marimo export ships its own favicon set and
      `assets/` folder. `tools/build-workbooks-web.py` (29 Nov 2026) solves
      this for new exports: it moves the runtime to one `assets/marimo/` and
      rewrites each page to point at it, so the eight Applied Computing
      workbooks cost 27 MB once. **The Algorithmics export has not been
      migrated** — it was built on an older marimo, so its asset hashes
      differ and it cannot share the folder as-is. Re-exporting it on the
      current marimo through the same script would drop ~26 MB, but it was
      built `--mode run` (read-only) and would come back `--mode edit`
      unless the script is told otherwise — check that is wanted first. **M**
- [ ] **Site search.** 68 decks and growing. The nav drawer maps the site
      but doesn't search it. `sitemap.js` is already a generated tree —
      a client-side title/heading index built by the same tool would be a
      small extension. **M**
- [ ] **Hub pages for the remaining built units.** Only 3 of the built
      units have one. Not every unit needs a week grid, but the ones
      taught to a fixed calendar do. **S each**
- [ ] **Accessibility pass.** Never audited. Contrast on themed
      backgrounds, keyboard reachability of the deck chrome and part
      tabs, alt text on the SVG figures, focus visibility in the drawer.
      Do it once properly and write the findings into CLAUDE.md so it
      doesn't have to be rediscovered. **M**
- [ ] **A contributor README.** `CLAUDE.md` is the design contract but
      reads as instructions to Claude. A short human-facing README —
      how to run the tools, what the folder conventions are, how to start
      a new unit — would help another educator start cold. **S**
- [ ] **The Algorithmics exports have eight broken `manifest.json`
      links.** `node tools/check-links.js --all` reports every
      `unit-4/workbooks/u4w0*.html` linking a `./manifest.json` that was
      never exported. Harmless in practice — it's a preload hint. Fixed at
      the source for new exports: `build-workbooks-web.py` strips the tag,
      so the eight Applied Computing pages are clean and are checked
      *without* `--all`. Re-exporting Algorithmics through that script
      clears these too. Still do not hand-edit an export. **S**
      *(found 2026-08-16; narrowed 29 Nov 2026)*
- [ ] **Consider CI.** A GitHub Action running the link checker and
      confirming `sitemap.js` is current on every push would catch the
      two things most likely to silently rot. The checker now exists and
      exits 1 on any finding, so the action is a handful of lines —
      just gate it on `check-links.js` (not `--all`, until the workbook
      manifests above are dealt with). **S**
