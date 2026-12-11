# deck-to-pptx — PowerPoint copies of the Year 7 Science decks

Makes the downloadable `.pptx` beside each Year 7 Science deck
(`year7-science/<unit>/pptx/deckN.pptx`, linked as **PowerPoint** under each
lesson on the unit page). First built 11 Dec 2026; reworked the same day at
Kodie's request into projector slides rather than copies of the web layout.

The copies are **generated, never hand-edited** — edit the HTML deck and
rebuild.

## What you get

- **Content and examples only.** Review quizzes, simulations, timers and
  reveal buttons are left out, and so is any slide built around a
  simulation (its online copy still has it).
- **Laid out for a projector.** Each slide's title, boxes, steps, tables
  and figures are laid out afresh: body text takes the largest size that
  fits, from 28 pt down to 15 pt, and fills the slide. A slide that still
  won't fit is split onto a "(continued)" slide.
- **Booklet alignment kept**: every slide that points at the booklet
  carries its page and section in the footer ("📖 Booklet: Book 1 p. 22 ·
  §2.2 · Worked Example 2.2"), repeated in the speaker notes with a link to
  the online slide.
- **Reveals become clicks**: working steps, answers and diagram layers
  appear on click in the web deck's own order.
- Text is editable PowerPoint text (Calibri). Diagrams are pictures.
  MathJax becomes plain text (superscripts kept; fractions as a/b).
- Section slides are coloured divider slides; title slides keep the cover.

## Rebuilding

Needs Python with `playwright` (+ Chromium), `python-pptx`, `lxml`, Pillow,
and the Carlito font (Calibri's metrics, so the text measured here wraps the
same in PowerPoint). **Install these outside the repo** — never `npm`/`pip`
into the repo root.

```bash
# from the repo root; the capture folder is scratch space outside the repo
python3 tools/deck-to-pptx/capture.py . /tmp/pptx-cap year7-science/space/deck2.html
python3 tools/deck-to-pptx/build.py /tmp/pptx-cap/space/deck2 \
        year7-science/space/pptx/deck2.pptx https://mrknielsen.github.io/SchoolSites
```

`capture.py` takes any number of decks. Rebuild a deck's PowerPoint whenever
the deck changes — nothing checks for staleness.

## Files

- `extract.js` — runs in the page: reveals each slide in the deck's own
  order and reads its content as a tree (title, boxes, lists, steps,
  tables, figures, answers), leaving out the interactive parts.
- `capture.py` — drives headless Chromium, writes `slides.json` + pictures.
- `build.py` — lays the tree out at projector size and writes the `.pptx`
  (shapes, click animations, footer, notes).
