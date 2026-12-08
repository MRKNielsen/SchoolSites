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
