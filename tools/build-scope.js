#!/usr/bin/env node
/* ============================================================
   build-scope.js — a course's Scope & Sequence (Word), built from
   the same planner-data.json files as its unit plans.

     NODE_PATH=~/jsdeps/node_modules node tools/build-scope.js year10-algorithmics --docx <dir>

   Reads <course>/<unit>/planner-data.json for every unit with an
   "order" field, sorts by it, and walks the lessons in order to
   number the semester's periods: a lesson is one period, and a row
   whose n is "CAT …" or "Buffer" is two. A course carries
   periodsPerWeek in its config below. Each lesson's own wk field is
   checked against the walked week, so a unit plan and the Scope &
   Sequence can never disagree about when something happens. The build
   stops if they do.

   Output: <dir>/<file> — A4 landscape, three tables: course overview,
   week-by-week sequence, assessment. Inline markup in titles follows
   build-planners.js ({{PH:…}} prints as a yellow placeholder).

   Needs the `docx` package resolvable from where node runs it. Do NOT
   npm install in the repo root (symlinks in node_modules break git here).
   ============================================================ */
const fs = require('fs');
const path = require('path');
const ROOT = path.join(__dirname, '..');

const COURSES = {
  'year10-algorithmics': {
    title: 'Intro to Algorithms & Computer Science 2027 — Scope & Sequence',
    sub: 'Year 10 elective · one semester · 18 weeks × 4 periods (55 min) · Victorian Curriculum F–10 v2.0 Digital Technologies, Levels 9–10',
    file: 'Scope_and_Sequence_Yr10_Algorithms_2027.docx',
    periodsPerWeek: 4, weeks: 18, accent: '0E7569',
    notes: [
      'Replaces the 2026 Scope & Sequence and the three UbD unit plans. Built from the unit plans’ data, so the two always agree.',
      'Running context: Outpost Kepler, a fictional Mars research base. Each unit is a mission.',
      'Semester not yet fixed: the “Week of” column is a {{PH:placeholder}} until the 2027 timetable is known.',
      'R1–R15 are the weekly flipped readings, one per teaching week, set before the week’s first lesson. CAT weeks have none.',
      'Three CATs of equal weight, marked against the achievement standard through rubrics. All are done in class.',
    ],
  },
};

const course = process.argv[2];
const di = process.argv.indexOf('--docx');
if (!COURSES[course] || di < 0) { console.error('usage: build-scope.js <course> --docx <dir>'); process.exit(1); }
const cfg = COURSES[course];
const outDir = path.resolve(process.argv[di + 1]);
const cdir = path.join(ROOT, course);

const units = fs.readdirSync(cdir)
  .map(d => path.join(cdir, d, 'planner-data.json')).filter(f => fs.existsSync(f))
  .map(f => JSON.parse(fs.readFileSync(f, 'utf8'))).filter(u => u.order != null)
  .sort((a, b) => a.order - b.order);

/* walk the periods */
const slots = [];                       // index = period-1 → {u, l, part}
for (const u of units) for (const l of u.lessons) {
  const span = /^(CAT|Buffer)/.test(l.n) ? 2 : 1;
  for (let k = 0; k < span; k++) slots.push({ u, l, part: span > 1 ? k + 1 : 0 });
}
const total = cfg.periodsPerWeek * cfg.weeks;
if (slots.length !== total) throw new Error(`${slots.length} periods planned, ${total} available`);
const errs = [];
slots.forEach((s, i) => {
  const wk = String(Math.floor(i / cfg.periodsPerWeek) + 1);
  if (s.part <= 1 && s.l.wk !== wk) errs.push(`${s.u.unit} lesson ${s.l.n}: planner says Week ${s.l.wk}, sequence puts it in Week ${wk}`);
});
if (errs.length) { console.error(errs.join('\n')); process.exit(1); }

const D = require('docx');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  BorderStyle, PageOrientation, AlignmentType, Footer, PageNumber } = D;
const FONT = 'Calibri', ACC = cfg.accent;
const TOKEN = /(\*\*[^*]+\*\*|\*[^*]+\*|\[([^\]]+)\]\([^)]+\)|\{\{PH:[^}]+\}\})/g;
const runs = (str, o = {}) => String(str).split(TOKEN).filter((p, i, a) => p && !(i % 3 === 2)).map(p => {
  let m;
  const base = { font: FONT, size: o.size || 17, bold: o.bold, color: o.color, italics: o.italics };
  if ((m = p.match(/^\*\*([^*]+)\*\*$/))) return new TextRun({ ...base, text: m[1], bold: true });
  if ((m = p.match(/^\*([^*]+)\*$/))) return new TextRun({ ...base, text: m[1], italics: true });
  if ((m = p.match(/^\[([^\]]+)\]\(([^)]+)\)$/))) return new TextRun({ ...base, text: m[1] });
  if ((m = p.match(/^\{\{PH:([^}]+)\}\}$/))) return new TextRun({ ...base, text: `[${m[1]}]`, bold: true, shading: { type: ShadingType.CLEAR, fill: 'FFF200', color: 'auto' } });
  return new TextRun({ ...base, text: p });
});
const P = (s, o = {}) => new Paragraph({ children: runs(s, o), spacing: { after: o.after ?? 30 }, alignment: o.align });
const border = { style: BorderStyle.SINGLE, size: 4, color: '8A8A8A' };
const borders = { top: border, bottom: border, left: border, right: border };
const W = 15398;
const cell = (children, width, o = {}) => new TableCell({ children: children.length ? children : [new Paragraph('')],
  width: { size: width, type: WidthType.DXA }, borders, margins: { top: 60, bottom: 60, left: 90, right: 90 },
  shading: o.fill ? { fill: o.fill, type: ShadingType.CLEAR, color: 'auto' } : undefined, columnSpan: o.span });
const head = (labels, widths) => new TableRow({ tableHeader: true, cantSplit: true,
  children: labels.map((t, i) => cell([P(t, { bold: true, color: 'FFFFFF' })], widths[i], { fill: ACC })) });
const table = (widths, rows) => new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: widths, rows });
const H = s => new Paragraph({ children: runs(s, { bold: true, size: 24, color: ACC }), spacing: { before: 200, after: 80 }, keepNext: true });
const isCat = l => /^CAT/.test(l.n);
const short = u => u.short || u.unit;
const lessonsOf = u => u.lessons.filter(l => !/^(CAT|Buffer)/.test(l.n)).length;

/* 1. overview */
const ow = [2300, 3900, 1500, 1000, 3400, 3298];
const overview = [head(['Unit', 'Mission (Outpost Kepler)', 'Weeks', 'Lessons', 'Content descriptors', 'Assessment'], ow)];
for (const u of units) {
  const first = slots.findIndex(s => s.u === u), last = slots.length - 1 - [...slots].reverse().findIndex(s => s.u === u);
  const w = i => `${Math.floor(i / cfg.periodsPerWeek) + 1}.${i % cfg.periodsPerWeek + 1}`;
  const cats = u.lessons.filter(isCat).map(l => l.title.replace(/\s*\(.*$/, ''));
  overview.push(new TableRow({ cantSplit: true, children: [
    cell([P(`**${u.unit}**`)], ow[0]), cell([P(u.mission || '')], ow[1]),
    cell([P(`${w(first)} – ${w(last)}`)], ow[2]), cell([P(String(lessonsOf(u)), { align: AlignmentType.CENTER })], ow[3]),
    cell([P(u.descriptors.map(d => d.code).join(' · '), { size: 15 })], ow[4]),
    cell([P(cats.length ? cats.join('; ') : '—')], ow[5], cats.length ? { fill: 'FBEAEA' } : {}),
  ] }));
}

/* 2. week by week */
const pw = cfg.periodsPerWeek;
const sw = [800, 1300, 1900, ...Array(pw).fill(Math.floor((W - 4000) / pw))];
sw[sw.length - 1] += W - sw.reduce((a, b) => a + b, 0);
const seq = [head(['Week', 'Week of', 'Unit', ...Array.from({ length: pw }, (_, i) => `Period ${i + 1}`)], sw)];
for (let w = 0; w < cfg.weeks; w++) {
  const wk = slots.slice(w * pw, w * pw + pw);
  const unitsHere = [...new Set(wk.map(s => short(s.u)))].join(' → ');
  const cells = [];
  for (let i = 0; i < wk.length; i++) {
    const s = wk[i];
    // a two-period row spans both cells when they fall in the same week
    if (s.part === 2 && i > 0) continue;
    const span = s.part === 1 && wk[i + 1] && wk[i + 1].l === s.l ? 2 : 1;
    const reading = s.l.guided && s.l.guided[0] && s.l.guided[0].match(/^\*\*(?:Pre-reading )?(R\d+)/) || (s.l.guided[0] || '').match(/^\*\*(R\d+) read in class/);
    const label = isCat(s.l) ? `**${s.l.n}**` : /^Buffer/.test(s.l.n) ? 'Buffer' : `${s.l.n}. ${s.l.title}`;
    const parts = [P(label, { size: 16 })];
    if (reading) parts.push(P(`*${reading[1]}*`, { size: 14, color: ACC }));
    cells.push(cell(parts, sw[3 + i] * span + (span > 1 ? 0 : 0), { span: span > 1 ? 2 : undefined, fill: isCat(s.l) ? 'FBEAEA' : undefined }));
  }
  seq.push(new TableRow({ cantSplit: true, children: [
    cell([P(`**${w + 1}**`, { align: AlignmentType.CENTER })], sw[0]),
    cell([P('{{PH:date}}', { size: 15 })], sw[1]),
    cell([P(unitsHere, { size: 16 })], sw[2]), ...cells] }));
}

/* 3. assessment */
const aw = [1300, 1100, 4600, 4600, 3798];
const assess = [head(['CAT', 'Week', 'Covers', 'Format and authentication', 'Marking'], aw)];
for (const u of units) for (const l of u.lessons.filter(isCat)) {
  assess.push(new TableRow({ cantSplit: true, children: [
    cell([P(`**${l.n}**`)], aw[0], { fill: 'FBEAEA' }), cell([P(l.wk)], aw[1]),
    cell((l.li || []).map(t => P(t)), aw[2]), cell([P(l.sc[0] || ''), ...(l.guided || []).map(t => P(t))], aw[3]),
    cell((l.review || []).map(t => P(t)), aw[4]) ] }));
}

const doc = new Document({
  creator: cfg.title, title: cfg.title,
  styles: { default: { document: { run: { font: FONT, size: 17 } } } },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838, orientation: PageOrientation.LANDSCAPE }, margin: { top: 720, bottom: 720, left: 720, right: 720 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [
      new TextRun({ text: `${cfg.title} · page `, font: FONT, size: 14, color: '888888' }),
      new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 14, color: '888888' })] })] }) },
    children: [
      new Paragraph({ children: [new TextRun({ text: cfg.title, font: FONT, size: 34, bold: true, color: ACC })], spacing: { after: 60 } }),
      P(cfg.sub, { color: '555555', after: 100 }),
      ...cfg.notes.map(n => P('• ' + n)),
      H('Course overview'), table(ow, overview),
      H('Week by week'), table(sw, seq),
      H('Assessment'), table(aw, assess),
    ],
  }],
});
(async () => {
  let buf = await Packer.toBuffer(doc);
  try {   // drop folder entries: Word has refused such files opened through OneDrive/SharePoint
    const JSZip = require(require.resolve('jszip', { paths: [path.dirname(require.resolve('docx'))] }));
    const z = await JSZip.loadAsync(buf), out = new JSZip();
    for (const [k, f] of Object.entries(z.files)) if (!f.dir) out.file(k, await f.async('nodebuffer'), { createFolders: false });
    buf = await out.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' });
  } catch (e) { /* keep as written */ }
  const file = path.join(outDir, cfg.file);
  fs.writeFileSync(file, buf);
  console.log(`wrote ${file} — ${units.length} units, ${slots.length} periods, weeks checked`);
})().catch(e => { console.error(e); process.exit(1); });
