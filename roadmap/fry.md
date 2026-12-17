# Roadmap — Mr Fry

**Git name:** `mrandrewfry` · **Works on:** Year 12 Biology (`year12-biology/`), Year 11 Biology and Year 10 Biology (new subjects, no folders on the site yet), Year 7 Science (`year7-science/` — shared with Kodie, who leads it, and Mr Ramsay) and Year 8 Mathematics (`year8-mathematics/`).

Rules are in `ROADMAP.md`; the shared pool of unclaimed work and the
site inventory are in `ROADMAP-DETAIL.md`. This file is only Mr Fry's —
nobody else edits it, so it never conflicts.

**Shared with Kodie and Mr Ramsay:** Year 7 Science. Before starting a
Year 7 Science item, check "Now" in `roadmap/kodie.md` and
`roadmap/ramsay.md` so two people don't take the same unit.

**Starting Biology:** each Biology year level is a new subject, so begin
with `NEW-SUBJECT-PROMPT.md`.

---

## Now — claimed and in progress

*(Nothing yet. To pick up an item from `ROADMAP-DETAIL.md`, move its
full text here and leave a one-line pointer in its place:
`- [ ] **<title>** *(in progress — Mr Fry; detail in `roadmap/fry.md`)*`.)*

---

## Next — queued, not started

*(Units, fixes or ideas you plan to do. Move one to "Now" when you start.)*

- [ ] **Year 12 Biology — fill in the section resources.** Links go in
      `year12-biology/links.js`; an empty one shows as "coming soon".

---

## Landed — newest first

*(One `### Landed — <what> (<date>)` section per piece of work, newest at
the top.)*

### Landed — Year 12 Biology card buttons (17 Dec 2026)

Each section card now has Summary sheet, Practice questions, Lesson slides and
Exit ticket, with a small tick button for the solutions beside Practice
questions and Exit ticket. Solutions are open to students (Mr Fry's call). The marking guide button is gone. In `links.js`, `marking` is replaced
by `questionsSolutions`, `exit` and `exitSolutions`.

### Landed — Year 12 Biology Chapter 2 summary sheets (17 Dec 2026)

`year12-biology/summary-sheets/2a-summary-sheet.pdf` to `2f-summary-sheet.pdf`,
linked from the 2A to 2F cards in `links.js`. First resources on the page.

### Landed — Year 12 Biology landing page (17 Dec 2026)

`year12-biology/` — one card per textbook section, 1A to 11D, with an icon
row, chapter colours and a search box. No resources linked yet.

- New page type, **section map**: `assets/css/sectionmap.css` +
  `assets/js/sectionmap.js`. The page supplies `sections.js` (chapters,
  names, icons) and `links.js` (the one file to edit to add a resource).
- Colours are the `--c-sm-*` primitives in `tokens.css`.
- Biology card added to the Year 12 panel of the root `index.html`.
- Nav drawer and search index not rebuilt.
