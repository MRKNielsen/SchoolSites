# Build-out roadmap — inventory and task list

**Companion to `ROADMAP.md`**, which carries the working rules, the
per-session checklist and the guardrails, and is imported into every
Claude session. This file holds the detail: where the site is, what
"done" means, and every outstanding job in effort order.

Open this whenever you are picking up, finishing or adding work. Claim
items before starting (Tier 2+), tick and date them on landing, and add
anything you discover.

Last full audit: 16 Aug 2026. Split into per-teacher files: 17 Dec 2026 — this file is now the master: the site inventory, the definition of done and the shared pool of unclaimed work. Each teacher's own work and landing log is in `roadmap/<name>.md`.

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

### Where the detail lives now (Dec 2026)

The running log of what landed (Aug–Dec 2026, ~1,800 lines) is archived,
unchanged, in **`roadmap/landed-2026.md`** — grep it for the gotchas and
decisions it records. New "Landed" notes go in **your own file** under
`roadmap/` (see `roadmap/README.md`), never here, so two teachers
finishing work on the same day no longer edit the same lines.

Each teacher's current and queued work is in their file; Kodie's
Interactives 2027 plan moved to `roadmap/kodie.md`. For the
whole-team view run `node tools/roadmap-status.js`.

Where an item below says *see "Landed — …"*, that section is in the
archive.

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

- [ ] **Year 7 Chemistry (Mixtures) → `year7-science/particle-model`. L** *(in progress — Kodie; detail in `roadmap/kodie.md`)*
- [ ] **year7/8/9-mathematics. L each** Nothing exists. Three full
      junior maths programs is the largest single commitment in this
      file — treat each as its own project, and probably don't start one
      until Tiers 0–3 are clear.
  - [x] **Year 9 Mathematics: Linear Equations** (Chapter 2) →
        `year9-mathematics/linear-equations/`, from Mr Macindoe's Beamer
        slides. *(done 2026-12-15 — see "Landed — Year 9 Linear Equations")*
- [ ] **year12-methods, year11-specialist, year11-foundation,
      year12-foundation. L each** Nothing exists.
- [ ] **year10-algorithmics: Intro to Algorithms & Computer Science (2027). L** *(in progress — Kodie; detail in `roadmap/kodie.md`)*
- [ ] **Year 11 Applied Computing content → `year11-applied-computing`. L** *(in progress — Kodie; detail in `roadmap/kodie.md`)*

**Ordering note:** don't take a Tier 4 subject purely because it's next
alphabetically. Prefer whichever you're actually teaching, or whichever
completes a year level that's already half-built (Year 7 Science is one
unit from complete; Year 12 Specialist and Algorithmics are each one unit
from complete). Finishing a year level is worth more to a student than
starting a new one.

### Tier 5 — Platform work (ongoing, do between content pushes)

- [ ] **Year 7 Science workbook redesign.** *(in progress — Kodie; detail in `roadmap/kodie.md`)*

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
