# Build-out roadmap — working rules

**Imported into every Claude session via `CLAUDE.md`. Read it before you
touch anything.** Kept deliberately short for that reason. The roadmap
is split (17 Dec 2026):

- **`ROADMAP-DETAIL.md`** — the master: site inventory, definition of
  done, and the shared pool of unclaimed work by tier.
- **`roadmap/<name>.md`** — one per teacher: their current work, their
  queue and their landing log. Only that teacher edits it.
- `roadmap/landed-2026.md` — frozen archive of the old landing log.

Open the master *and* your own file whenever you're picking up,
finishing or adding work. `roadmap/README.md` explains the mechanics.

## Who's who — find your file

Run `git config user.name` and match it here.

| Git name | Teacher | Roadmap file | Works on |
|---|---|---|---|
| `MRKNielsen`, `Kodie Nielsen` | Kodie | `roadmap/kodie.md` | Specialist, Algorithmics, Methods, Applied Computing, Year 10 Algorithms, Year 7 Science (lead), platform + rebuilds |
| `MrHRamsay` | Mr Ramsay | `roadmap/ramsay.md` | Year 7 Science units, Year 9 Maths |
| `mrghamer` | Mr Hamer | `roadmap/hamer.md` | Year 7 Maths |
| `mrandrewfry` | Mr Fry | `roadmap/fry.md` | Year 10, 11 and 12 Biology, Year 7 Science, Year 8 Maths |
| `rachcarey` | Ms Carey | `roadmap/carey.md` | 12 General, 11 Methods, 8 Maths, Numeracy |

Name not listed? You're new: copy `roadmap/_template.md` to
`roadmap/<surname>.md` and add yourself to this table. A session that
can't match the name should ask which teacher it is working for rather
than guess.

Last full audit: 16 Aug 2026.

## Working rules

1. **Check `ROADMAP-DETAIL.md` and your own `roadmap/<name>.md` before
   starting.** The master's work is ordered by effort, cheapest first.
   Anything in its Tier 0–1 is small enough to sweep up whenever you're
   already in that part of the repo.
2. **Claim before you start** on anything Tier 2 or above — several
   teachers work in this repo. Move the item's text into the **Now**
   section of your file and leave one line in the master:
   `- [ ] **<title>** *(in progress — <name>; detail in `roadmap/<name>.md`)*`.
   Claims older than a month can be taken over.
3. **Land in your own file, not the master.** Tick and date the item
   there, add a `### Landed — <what> (<date>)` section at the top of
   your Landed list, and flip the master's pointer to `- [x] … *(done
   <date> — <name>)*`. Never write landing notes into
   `ROADMAP-DETAIL.md` or into another teacher's file.
4. **Work you discover gets written down, not done silently.** Yours →
   your file's **Next**; anyone's → the right tier in
   `ROADMAP-DETAIL.md`. The inventory is only useful while it's true.
5. **Finishing a half-built year level beats starting a new subject.**
   Year 7 Science, Year 12 Specialist and Year 12 Algorithmics are each
   one unit from complete.
6. **Each teacher commits and pushes their own work** (Kodie, Mr Ramsay,
   Mr Hamer and Mr Fry all have push access, since 17 Dec 2026). The
   commit is the teacher's, not Claude's: leave the working tree clean,
   say what changed, and run `git commit` / `git push` only when the
   teacher asks in that message. Before a push: `git pull` first, and
   check `git status` shows no `sitemap.js` / `searchindex.js` change
   unless a rebuild was asked for. A teacher not in the who's-who table
   doesn't have push access yet — check with Kodie.

## Standing per-session checklist

The checklist form of what `CLAUDE.md` explains in prose. Most breakage
this repo has seen came from skipping one of these.

- [ ] **Added, renamed, moved or deleted a page?**
      ```bash
      node tools/add-sitenav.js --write     # dry-run first without --write
      node tools/add-favicon.js --write     # dry-run first without --write
      node tools/check-links.js             # exits 1 on any finding
      ```
- [ ] **Nav tree and search index: rebuilt on request only.** Don't run
      `node tools/build-sitemap.js --write`, and don't commit
      `assets/js/sitemap.js` or `searchindex.js`, unless Kodie asked for a
      rebuild. A plain run is a harmless dry run. If either file shows as
      modified and nobody asked, `git checkout --` it. Kodie rebuilds
      with `--write` or GitHub → Actions → *Rebuild nav & search*.
- [ ] **Link checker clean?** `node tools/check-links.js`. The class to
      care about is **CASE** — a wrong-case link works on Windows and
      404s on GitHub Pages, so it will not show up in local testing.
- [ ] **New page `<title>`s specific enough to stand alone as nav labels?**
      Fix the title, not `sitemap.js`.
- [ ] **New theme?** The `tokens.css` block *and* the matching
      `.sn-t-<name>` dot in `sitenav.css`. A theme with no dot rule
      silently falls back to the generic accent.
- [ ] **Touched a booklet?** `xelatex` three times from a scratch copy of
      `booklet/`, then check the key hasn't drifted — question numbers
      are auto-generated but the answer key hardcodes them:
      ```bash
      pdftotext -layout booklet/*.pdf - | grep -o 'Q[0-9]*\.[0-9]* ([0-9]* marks\?)'
      ```
- [ ] **Touched a booklet with a workbook contents page?**
      `python3 tools/booklet_pages.py <unit>/index.html` — the "Turn
      to page N" numbers are read from the booklet build, and go stale
      silently otherwise (`--check` exits 1). Do the same for every
      workbook deck with booklet views, and re-render the page images:
      `python3 tools/booklet_images.py <unit>/booklet/<booklet>.pdf`.
- [ ] **Touched a worksheet?** Marks totals agree across `.namebar
      .marks-total`, the toolbar hint, and the index `.wl-marks`.
- [ ] **Touched a gated page?** Round-trip through
      `tools/staff-crypt.html`. Never commit the `*-payload.html`.
- [ ] **New global keyboard shortcut?** Check against both `deck.js`
      (`M`, arrows, space) and `sitenav.js` (`N`, Escape).
- [ ] **Changed the icon?** Test the mark at 16px before shipping.

## Guardrails

**Copyright — never publish or commit.** Two source folders hold
third-party material: `ClaudeSPM/Specialist Maths Calc/Textbook
Chapters/` (scanned Specialist 3&4 textbook chapters) and
`Algorithmics/Authored/` (CLRS, Levitin, Shaffer, Guichard and others).
Derive from them for teaching; publish original material only. When
porting a unit that sits beside these, copy files deliberately rather
than sweeping a directory.

**Student data.** `.gitignore` blocks `*students*.csv` and
`*rooming*.csv`. The Algorithmics source folder also holds
`Assessment/Student Grades/` and `responses*.json` — keep those out. The
rubric tool autosaves to `localStorage`, so marks and names sit in the
browser profile: *Save file* then *Clear all marks* on a shared machine.

**Staff material.** SACs, marking schemes, teacher companions and answer
keys go behind the encrypted gate — never as a plain PDF link, even in
an unlinked folder.

## Deliberately not doing

Recorded so these don't get re-proposed by every session that reads the
repo fresh.

- **A build step or static site generator.** Hand-written HTML on GitHub
  Pages is a feature — any educator can open a file and read it. The
  generated artefacts (`sitemap.js` + `searchindex.js`, the icon set)
  have explicit tools and are committed. The one GitHub workflow,
  *Rebuild nav & search*, only runs when someone presses its button.
- **Node dependencies in the repo root.** `node_modules/`,
  `package.json` and `package-lock.json` are gitignored — symlinks in
  `.bin` break git on this filesystem. The tools are dependency-free
  Node scripts by design.
- **KaTeX, Three.js, GSAP or similar.** MathJax is the only maths engine.
  Interactive widgets are inline SVG + vanilla JS as optional modules
  (`orbit.js` is the pattern).
- **Placeholder pages for unbuilt tools.** Twelve were deleted in
  Aug 2026. A card promising something that doesn't exist is worse than
  no card.
- **Per-page inline `<style>` blocks.** The only sanctioned exception is
  a `<style>` inside an inline SVG chart that references tokens.

---

**→ Full inventory, definition of done, and the tiered task list:
`ROADMAP-DETAIL.md`. Your own work: `roadmap/<name>.md`. Everyone's at
once: `node tools/roadmap-status.js`.**
