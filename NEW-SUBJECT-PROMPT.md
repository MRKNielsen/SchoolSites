# Starting a new subject on the site — prompt for new teachers

Use this when you want to bring your own class materials onto the site for
a subject that **doesn't have a folder yet**. Open a Claude session (Claude
Code, or the Claude desktop app) with **two folders connected**:

1. this repo (`SchoolSites`), and
2. the folder that holds your existing materials (OneDrive, a USB copy, etc.).

Fill in the bracketed parts below, then paste everything from
"PROMPT START" to "PROMPT END" as your first message. Claude will survey
your files and come back with a plan **before** it builds anything.

---

PROMPT START

I'm a teacher joining the SchoolSites repo, and I want to port my class
materials for a subject that doesn't exist on the site yet.

**About me and the subject**

- My name: [your name]
- Subject and year level: [e.g. Year 9 Geography]
- Curriculum / study design it follows: [e.g. Victorian Curriculum 2.0
  Geography Levels 9–10, or VCE Biology Study Design 2022–]
- First year I'll teach from the site: [e.g. 2027]
- My materials are in: [full path to the folder on your computer]
- What's in there, roughly: [e.g. PowerPoints for each lesson, Word
  worksheets, a PDF unit booklet, answer keys, a test and its marking scheme]
- Units / topics in teaching order: [list them, or "work it out from the
  folder names"]
- Which unit to do first as the trial run: [pick a short one]
- Anything staff-only (answers, tests, marking guides): [list, or "you
  decide, and ask me if unsure"]
- Colour I'd like for the subject, if any: [or "pick one that isn't
  already used"]

**How I want you to work**

Read `CLAUDE.md`, `ROADMAP.md` and `ROADMAP-DETAIL.md` in the repo before
doing anything. They are the rules for this site and they override your
defaults. Several teachers share this repo, so follow them exactly.

Work in these stages, and **stop for my approval at the end of stage 1 and
stage 3**.

**Stage 1 — Survey and plan (read only, write nothing).**

1. List what's in my materials folder: each file, its type, which unit it
   belongs to, and which site page type it should become (slide deck,
   printable worksheet, booklet PDF, unit landing page, term/unit hub,
   answer key, rubric, interactive). Use the page types described in
   `CLAUDE.md`; don't invent new ones.
2. Flag anything that **must not be published**: scanned textbook pages
   or other third-party copyright material, anything with student names,
   grades or responses, and staff material (tests, SACs/CATs, marking
   schemes, answer keys), which can only go behind the encrypted staff
   gate. Original material only goes on the public site.
3. Propose the folder name (`yearNN-subject`), the theme class name and
   colour (checked against the colours already in `tokens.css` and the
   nav-drawer dots in `sitenav.css`, so it can be told apart from its
   neighbours), the workbook colour class, and how the units will be laid
   out (unit folders, hub or course page, lessons per unit).
4. Tell me what you can't convert faithfully (e.g. embedded videos,
   animations, fonts, images you can't confirm we're allowed to use) and
   what you'd do instead.
5. Say what you'll add to `ROADMAP-DETAIL.md` to claim the work.

Then stop and wait for me to approve or change the plan.

**Stage 2 — Scaffold the subject.**

- Claim the work in `ROADMAP-DETAIL.md`:
  `*(in progress — [my name], [date])*`.
- Create the subject folder and its index as a course page, starting from
  `year7-science/index.html`, not from `site.css`.
- Add the theme block to `tokens.css` (primitives first, then remap only
  `--accent`, `--accent-dark` and `--accent-warm`), the matching
  `.sn-t-<name>` dot in `sitenav.css`, and a `wb-<name>` workbook class
  from the cover palette.
- Add the subject's card to the root `index.html` year picker, **left
  commented out** (like the other hidden subjects) until a unit is
  actually published, and update the "Hidden:" list at the top of it.
- No placeholder pages or cards for anything that doesn't exist yet.

**Stage 3 — Port one unit as a trial.**

Port only the unit I named above, end to end: its landing page, decks,
worksheets, booklet and answers. Rules:

- Use the shared design system only. No inline `<style>` blocks, no
  `style=` attributes for layout, no raw hex colours outside
  `tokens.css`. Start decks from `styleguide/deck-template.html` and check
  components against `styleguide/deck-demo.html`.
- Maths goes through MathJax (the copy vendored in `assets/vendor/`),
  whole expressions at a time.
- **Don't lose content.** When converting a PowerPoint or Word file,
  compare every piece of visible text in the source against the output,
  and tell me about anything missing. Do it with a script where you can,
  not by eye.
- Give every page a specific `<title>` (it becomes the nav-drawer label)
  and every slide a `data-menu` title.
- Where a page is built from a source (a booklet `.tex`, an answer file),
  generate it with a script rather than hand-copying, so they can't
  drift apart.
- Staff-only material goes through the gated-page process in `CLAUDE.md`
  (a gitignored `*-payload.html` plus `tools/staff-crypt.html`). Never put
  it in as a plain page or PDF link, even in an unlinked folder. If you
  can't encrypt it, leave the shell with its placeholder blob and tell me
  the step to do myself.
- Put images in the unit's own `img/` folder, at sensible sizes.

Then run the per-session checklist from `ROADMAP.md`:

```bash
node tools/build-sitemap.js           # dry run only — Kodie rebuilds on request (--write)
node tools/add-sitenav.js            # dry run, then --write
node tools/add-favicon.js            # dry run, then --write
node tools/check-links.js            # must report nothing, especially CASE
```

Open the pages in a browser and look at them (a deck on a 1366×768
screen, a worksheet's print preview), and fix what you find. Then stop
and show me: list every page made, what you checked, and anything you
weren't sure about. I'll review the trial unit before you go on.

**Stage 4 — The remaining units**, one at a time, the same way, running
the checklist after each.

**Stage 5 — Hand over.**

- Uncomment the subject's card on the root `index.html` (and its year tab
  and panel if that whole year was hidden) once at least one unit is
  live.
- Tick and date the finished items in my own `roadmap/<name>.md`, add a
  "Landed" entry there describing what landed and anything the next
  person needs to know, flip the item's pointer in `ROADMAP-DETAIL.md`, and
  add any new page type, widget or tool to `CLAUDE.md`.
- **Don't run `git commit` or `git push` unless I ask.** Leave the
  working tree clean and give me a short list of what changed. I commit
  and push my own work (see rule 6 in `ROADMAP.md`).
- Never run `npm install` in the repo root. If a test needs a Node
  package, install it outside the repo (see `CLAUDE.md`).

If anything in my materials or this plan conflicts with `CLAUDE.md` or
`ROADMAP.md`, follow those files and tell me about the conflict rather
than working around it.

PROMPT END

---

## Tips

- **Start small.** A short unit as the trial run shows you what the site
  will do with your materials before you commit a whole course to it.
- **Answer the stage 1 questions properly.** Most rework comes from a
  staff-only file that ended up public, or a unit order that was guessed.
- **One session per unit** is easier to review than one long session.
- If your subject already has a folder (check the nav drawer, or the
  `year*` folders in the repo), you don't need this prompt; ask Claude to
  read `ROADMAP-DETAIL.md` and pick up from where that subject is.
