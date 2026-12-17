# Per-teacher roadmaps

Several teachers work in this repo, each with their own clone and their
own Claude sessions. Until Dec 2026 everyone logged work at the top of
one `ROADMAP-DETAIL.md`, so two people finishing on the same day edited
the same lines and collided. Now:

| File | Who edits it | Holds |
|---|---|---|
| `ROADMAP.md` | Kodie | Working rules, checklist, guardrails, the who's-who table. Imported into every session. |
| `ROADMAP-DETAIL.md` | Kodie (others: claim pointers only) | **The master.** Site inventory, definition of done, the shared pool of unclaimed work by tier. |
| `roadmap/<name>.md` | That teacher only | What they're doing now, what's queued, and their landing log. |
| `roadmap/landed-2026.md` | Nobody | Frozen archive of the old landing log (Aug–Dec 2026). |

## Which file is mine?

Run `git config user.name` and look it up in the who's-who table in
`ROADMAP.md`. A Claude session should do this at the start of any
build-out work and open that file alongside `ROADMAP-DETAIL.md`.

To pin it permanently in your own clone, create `CLAUDE.local.md` in the
repo root (it is gitignored, so it stays on your machine) containing one
line, e.g. `@roadmap/ramsay.md`.

## Claiming, working, landing

1. **Claim:** cut the item's full text out of `ROADMAP-DETAIL.md` into
   your file's **Now** section, and leave one line in its place:
   `- [ ] **<title>** *(in progress — <Name>; detail in `roadmap/<name>.md`)*`.
   That one-line edit is the only change you make to the master.
2. **Work:** keep notes, decisions and sub-tasks in your file.
3. **Land:** tick the item in your file, add a `### Landed — <what>
   (<date>)` section at the top of your **Landed** list, and change the
   master's pointer line to `- [x] … *(done <date> — <Name>)*`.
4. **Discovered work** that isn't yours goes into the master's tiers;
   work that is yours goes in your **Next**.

## Whole-team view

    node tools/roadmap-status.js

prints every teacher's Now and Next lists and their last few landings —
the master roadmap without anyone maintaining a copy.

## A new teacher

Copy `_template.md` to `roadmap/<surname>.md`, fill in the header, and
add a row to the who's-who table in `ROADMAP.md`.
