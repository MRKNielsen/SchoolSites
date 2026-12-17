# Class Materials

Static site for Years 7–12 class resources, hosted on GitHub Pages.
Live at: https://mrknielsen.github.io/SchoolSites/

## How it's laid out

The landing page groups everything by **year level**. On disk, each subject has
its own **per-year folder** named `yearNN-subject`:

```
/
├── index.html                    ← landing page (grouped by year 7–12)
├── assets/css/                   ← shared design system (colours live in tokens.css)
├── year7-mathematics/
│   ├── index.html                ← subject page (course page)
│   └── <unit>/                   ← one folder per unit: decks, worksheets, booklet
├── year7-science/
├── year8-mathematics/
├── year9-mathematics/
├── year10-mathematics/
├── year10-algorithmics/
├── year11-methods/
├── year11-specialist/
├── year11-foundation/
├── year11-algorithmics/
├── year12-methods/
├── year12-specialist/
├── year12-foundation/
├── year12-algorithmics/
├── pdfs/                         ← drop compiled PDFs here
├── .gitignore
└── .nojekyll
```

## Adding materials

Every page uses the shared design system in `assets/css/` (tokens, decks,
worksheets, course and hub pages). How to build each page type is in
**`CLAUDE.md`**; the working rules and per-session checklist are in
**`ROADMAP.md`**. Read both before adding anything.

- **A new subject** (no folder yet): use the prompt in
  **[`NEW-SUBJECT-PROMPT.md`](NEW-SUBJECT-PROMPT.md)**. It walks a Claude
  session through surveying your materials, setting up the subject folder,
  theme and home-page card, and porting one unit as a trial before the rest.
- **An existing subject:** open `ROADMAP-DETAIL.md` to see where that
  subject is up to, and claim the item you're picking up into your own
  `roadmap/<name>.md` (see [`roadmap/README.md`](roadmap/README.md)).

After adding, renaming or moving a page, run the checklist in `ROADMAP.md`
(`add-sitenav.js`, `add-favicon.js`, `check-links.js`). The nav tree and
search index (`build-sitemap.js`) are rebuilt on request only — by Kodie,
or with GitHub → Actions → *Rebuild nav & search*.

## Relative paths

All links are relative so the site works under the `/SchoolSites/` project path.
- Subject pages reach the stylesheet with `../assets/...`
- Pages one level deeper use `../../assets/...`

## Going live

Already configured. Each push auto-redeploys. Hard-refresh (Ctrl+F5) to bust cache.
