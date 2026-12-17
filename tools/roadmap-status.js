#!/usr/bin/env node
/* ============================================================
   roadmap-status.js — the whole-team view of the roadmap.
   Run from the repo root, no dependencies:

       node tools/roadmap-status.js            # everyone
       node tools/roadmap-status.js ramsay     # one teacher

   Reads every roadmap/<name>.md (skipping README, _template and the
   landed-* archives) and prints, per teacher, the open items in their
   "Now" and "Next" sections and the titles of their three most recent
   landings. Then lists the master's claim pointers, so a claim with no
   matching teacher file stands out.

   Nothing is written: the master roadmap is this view, not a copy that
   someone has to keep in step.
   ============================================================ */
"use strict";

const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const DIR = path.join(ROOT, "roadmap");
const only = process.argv[2];

const read = f => fs.readFileSync(f, "utf8").replace(/\r\n/g, "\n");

/* Split a file into its "## " sections, keyed by the heading text. */
function sections(text) {
  const out = {};
  let cur = null;
  for (const line of text.split("\n")) {
    const h = line.match(/^## (.+)/);
    if (h) { cur = h[1].trim(); out[cur] = []; continue; }
    if (cur) out[cur].push(line);
  }
  return out;
}
const find = (secs, word) =>
  Object.keys(secs).find(k => k.toLowerCase().startsWith(word)) || null;

/* Top-level checklist items only (not sub-bullets), first line, bold title. */
function items(lines, open) {
  const re = open ? /^- \[ \] (.*)/ : /^- \[[ x]\] (.*)/;
  return lines.map(l => l.match(re)).filter(Boolean).map(m => {
    const t = m[1].match(/\*\*(.+?)\*\*/);
    /* A bold title that wraps onto the next line has no closing ** here. */
    return (t ? t[1] : m[1].replace(/^\*\*/, "")).replace(/\s+/g, " ").slice(0, 90);
  });
}

const files = fs.readdirSync(DIR)
  .filter(f => f.endsWith(".md"))
  .filter(f => !/^(README|_template|landed-)/i.test(f))
  .filter(f => !only || f.replace(/\.md$/, "") === only)
  .sort();

if (!files.length) {
  console.log(only ? `No roadmap/${only}.md` : "No teacher files in roadmap/");
  process.exit(1);
}

for (const f of files) {
  const text = read(path.join(DIR, f));
  const name = (text.match(/^# Roadmap — (.+)/m) || [, f])[1].trim();
  const secs = sections(text);
  console.log(`\n=== ${name}  (roadmap/${f})`);

  for (const [label, word] of [["Now", "now"], ["Next", "next"]]) {
    const k = find(secs, word);
    const list = k ? items(secs[k], true) : [];
    console.log(`  ${label}: ${list.length ? "" : "—"}`);
    list.forEach(t => console.log(`    · ${t}`));
  }

  const lk = find(secs, "landed");
  const landed = lk ? secs[lk].filter(l => /^### /.test(l)).map(l => l.slice(4).trim()) : [];
  console.log(`  Landed (${landed.length}): ${landed.length ? "" : "—"}`);
  landed.slice(0, 3).forEach(t => console.log(`    · ${t}`));
}

if (!only) {
  const master = read(path.join(ROOT, "ROADMAP-DETAIL.md"));
  const claims = master.split("\n")
    .filter(l => /^- \[ \].*in progress —/.test(l))
    .map(l => {
      const t = (l.match(/\*\*(.+?)\*\*/) || [, l])[1];
      const who = (l.match(/in progress — ([^;,)]+)/) || [, "?"])[1].trim();
      return `    · ${who}: ${t.slice(0, 80)}`;
    });
  console.log(`\n=== Claimed in ROADMAP-DETAIL.md (${claims.length})`);
  claims.forEach(c => console.log(c));
  const open = (master.match(/^- \[ \]/gm) || []).length - claims.length;
  console.log(`\n${open} unclaimed open item(s) in the master's shared pool.`);
}
