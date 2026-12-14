# Year 7 Maths unit planners

Each script writes a standard and an ACE (above-level) `planner-*-data.json` into a unit folder; then
`node tools/build-planners.js <slug>` writes the HTML. Both are dated to the 2027 course outline (max 4
lessons a week); ACE plans set `descColumns` (at-level and above-level descriptors in two columns).

- `make_wnnp_planners.py` → `whole-numbers/` (Whole Numbers + Number Patterns, 20 lessons each)
- `make_statistics_planners.py` → `statistics/` (17 lessons each; T1 Weeks 7–9 as 3-lesson weeks, T2 Weeks 1–2, CAT 2 in T2 Week 2)
