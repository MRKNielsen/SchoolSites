# Year 7 Maths unit planners

Each script writes a standard and an ACE (above-level) `planner-*-data.json` into a unit folder; then
`node tools/build-planners.js <slug>` writes the HTML. Both are dated to the 2027 course outline (max 4
lessons a week); ACE plans set `descColumns` (at-level and above-level descriptors in two columns).

- `make_wnnp_planners.py` → `whole-numbers/` (Whole Numbers + Number Patterns, 20 lessons each)
- `make_statistics_planners.py` → `statistics/` (17 lessons each; T1 Weeks 7–9 as 3-lesson weeks, T2 Weeks 1–2, CAT 2 in T2 Week 2: four lessons in the standard plan, three in the ACE plan to fit AL7 box plots)
- `make_fracdec_planners.py` → `fractions/` (17 lessons each; T2 Weeks 3–7, camp week 2 lessons, CAT 3 in Week 7) and `decimals/` (14 lessons each; T2 Weeks 8–11, Semester 1 Topic Test in Week 11)
- `make_directed_planners.py` → `directed-numbers/` (8 lessons each; T3 Weeks 1–2, CAT 4 in Week 2; reuses helpers from `make_fracdec_planners.py`)
- `make_term34_planners.py` → `algebra/` (Algebra and Equations, 29 lessons, CAT 5), `geometry/` (Geometry and Measurement, 26 lessons, CAT 6), `probability/` (8 lessons, Semester 2 Topic Test); the Equations and Measurement pages link to the shared plans

## OneNote export

`tools/onenote-planner.html` (with `assets/js/onenote-planner.js`, `assets/css/onenote.css`) turns any
Year 7 plan's `planner[-ace]-data.json` into the faculty OneNote layout (lesson table under the colour key;
Level / content descriptions table) and copies each table as HTML with inline Office colours, which
OneNote keeps. Columns come from the plan data: deck links, workbook pages and activities → Learning
Activities; "Cambridge Essential Mathematics 7, **Exercise …** from p. …" → Cambridge; "Mathspace …" →
Mathspace Lessons; "Math Antics …"/videos → Videos. Towards-level codes (not in the plan data) are listed per
unit in the script's TOWARDS map and are editable on the page. Each unit page's Unit plans section links to
the tool with `?unit=<slug>`; add new units to UNITS and TOWARDS.
