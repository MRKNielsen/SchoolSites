# Roadmap — Kodie

**Git name:** `MRKNielsen` (also `Kodie Nielsen`) · **Owns:** Year 12
Specialist, Year 12 Algorithmics, Year 10 Methods, Year 10 Intro to
Algorithms & CS, Year 11 Methods, Year 11 Applied Computing, Year 7
Science (lead), the shared platform (`assets/`, `tools/`, the rules
files) and the site-wide rebuilds (nav + search index).

Rules are in `ROADMAP.md`; the shared pool of unclaimed work and the
site inventory are in `ROADMAP-DETAIL.md`. This file is only Kodie's.

---

## Now — claimed and in progress

Moved here from the master on 17 Dec 2026; each still has a one-line
pointer in `ROADMAP-DETAIL.md` so the team can see it's taken.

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

---

## Next — queued, not started

*(Add items here as you decide on them. Move one to "Now" when you start.)*

---

## Landed — newest first

*(One `### Landed — <what> (<date>)` section per piece of work, newest at
the top. Everything before 17 Dec 2026 is in `roadmap/landed-2026.md`.)*
