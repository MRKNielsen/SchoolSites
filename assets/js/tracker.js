/* =========================================================================
   tracker.js — the student tracker (tools/student-tracker.html)

   Follows students from task to task and year to year. It reads the class
   files the rubric marker saves ("Save file"), works out every student's
   band on every strand with the marker's own engine (classBands() in
   assets/js/rubric.js, loaded with RUBRIC_NO_BOOT), and keeps them in one
   RECORD FILE (format "student-record/1") that the teacher keeps on school
   OneDrive. Nothing is sent anywhere and nothing about a student is ever in
   the site or the repo: the record lives in that file and, between saves,
   in this browser's localStorage under STORE_KEY.

   Strands compare across tasks by key:
     lib:<library set>:<library strand>   a strand-library strand — the same
                                          skill in the same words in every
                                          rubric, whatever the task
     rub:<rubric id>:<strand id>          any other strand — compares when
                                          the same rubric is used again
                                          (Space's test, year after year)

   Students are matched on their school code first (the marker's class roll
   takes one: "Ava Chen, she, ABC0001"), then on name or a remembered alias.
   A near match (Sam / Samuel, a typo, swapped name order) is never taken on
   its own: the teacher picks, and the name is remembered as an alias.

   Tests: node tools/test-student-tracker.js
   ========================================================================= */
(function(){
"use strict";

const FORMAT = "student-record/1";
const STORE_KEY = "student-tracker:record";
const KINDS = {note:"Note", support:"Support", extension:"Extension", absent:"Absent for a task"};
const ID_RE = /^[A-Za-z0-9_-]{1,40}$/;

/* ---------------------------------------------------------------- helpers */
const $  = s => document.querySelector(s);
const $$ = s => Array.from(document.querySelectorAll(s));
const esc = t => String(t == null ? "" : t).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const pad = n => String(n).padStart(2, "0");
const isoDate = d => d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
const today = () => isoDate(new Date());
const newId = p => p + Date.now().toString(36).slice(-5) + Math.random().toString(36).slice(2, 7);
const plural = (n, w, ws) => n + " " + (n === 1 ? w : (ws || w + "s"));
const str = v => typeof v === "string" ? v : (v == null ? "" : String(v));
function toast(msg){
  const s = $("#trStatus"); if(!s) return;
  s.textContent = msg; s.classList.add("show");
  clearTimeout(s._t); s._t = setTimeout(() => s.classList.remove("show"), 2600);
}
function download(name, text, type){
  const b = new Blob([text], {type: type || "application/json"});
  const u = URL.createObjectURL(b);
  const a = document.createElement("a"); a.href = u; a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(u), 1500);
}
const slug = t => str(t).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "student-record";
const fillTheir = t => str(t).replace(/\{their\}/g, "their");

/* ------------------------------------------------------------------ names */
function normName(n){
  return str(n).normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase()
    .replace(/['’-]/g, "").replace(/[^a-z0-9]+/g, " ").trim();
}
const normCode = c => str(c).trim().replace(/^#/, "").toUpperCase();
function lev(a, b){
  if(a === b) return 0;
  const m = a.length, n = b.length;
  if(!m || !n) return m || n;
  let prev = Array.from({length: n + 1}, (_, j) => j);
  for(let i = 1; i <= m; i++){
    const cur = [i];
    for(let j = 1; j <= n; j++)
      cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    prev = cur;
  }
  return prev[n];
}
/* how alike two normalised names are, 0..1. Only ever a suggestion. */
function nameScore(a, b){
  if(!a || !b) return 0;
  if(a === b) return 1;
  const ta = a.split(" "), tb = b.split(" ");
  if(ta.length > 1 && ta.slice().sort().join(" ") === tb.slice().sort().join(" ")) return 0.95;   // order swapped
  let s = 0;
  if(ta.length > 1 && tb.length > 1){
    const fa = ta[0], fb = tb[0], la = ta[ta.length - 1], lb = tb[tb.length - 1];
    if(la === lb){
      if(fa.startsWith(fb) || fb.startsWith(fa)) s = 0.9;           // Sam / Samuel
      else if(lev(fa, fb) <= 2) s = 0.8;                             // Jon / John
      else if(fa[0] === fb[0]) s = 0.7;                              // Kate / Katherine
    }
    if(fa === fb && lev(la, lb) <= 2) s = Math.max(s, 0.85);         // Nguyen / Ngyuen
  }
  if(Math.min(a.length, b.length) >= 6 && lev(a, b) <= 2) s = Math.max(s, 0.8);
  return s;
}
const NEAR = 0.7;

/* ----------------------------------------------------------------- record */
let rec = blankRecord();
let fileHandle = null;      // File System Access handle, where the browser has one
let unsaved = false;        // changes not yet written to a file
let pending = [];           // saved classes read, waiting to be added
const ui = {tab: "record", stu: null, find: "", cls: "", clsSort: "name", lvl: "", cohMode: "level", intake: null, ho: "", hoNotes: true,
            anScope: "class", anStu: null, anCls: "", anMode: "intake", anLvl: "", anIntake: null};

function blankRecord(){
  return {format: FORMAT, title: "", created: today(), saved: "", students: [], tasks: [], results: {}};
}
const stuById = id => rec.students.find(s => s.id === id);
const taskById = id => rec.tasks.find(t => t.id === id);
const taskOrder = (a, b) => (a.date || "").localeCompare(b.date || "") || str(a.title).localeCompare(str(b.title)) || str(a.cls).localeCompare(str(b.cls));
const tasksSorted = () => rec.tasks.slice().sort(taskOrder);

/* A record file is a document someone emailed: rebuild it field by field,
   keep only what is well formed, and report what was dropped. */
function cleanRecord(d){
  const problems = [];
  if(!d || d.format !== FORMAT) throw new Error("That is not a student record file.");
  const out = blankRecord();
  out.title = str(d.title).slice(0, 200);
  out.created = str(d.created) || today();
  out.saved = str(d.saved);
  const band = (v, max) => Number.isInteger(v) && v >= 0 && v <= (max || 4) ? v : null;
  (Array.isArray(d.students) ? d.students : []).forEach(s => {
    if(!s || !ID_RE.test(str(s.id)) || out.students.some(x => x.id === s.id)){ problems.push("a student entry without a usable id"); return; }
    out.students.push({id: s.id, name: str(s.name).trim() || "(no name)", code: str(s.code).trim(),
      entry: Number.isInteger(s.entry) && s.entry >= 1990 && s.entry <= 2100 ? s.entry : null,
      aliases: (Array.isArray(s.aliases) ? s.aliases : []).map(str).filter(Boolean),
      notes: (Array.isArray(s.notes) ? s.notes : []).filter(n => n && str(n.text).trim() || (n && n.kind === "absent")).map(n => ({
        id: ID_RE.test(str(n.id)) ? n.id : newId("n"), date: str(n.date), kind: KINDS[n.kind] ? n.kind : "note",
        text: str(n.text), task: str(n.task)}))});
  });
  (Array.isArray(d.tasks) ? d.tasks : []).forEach(t => {
    if(!t || !ID_RE.test(str(t.id)) || out.tasks.some(x => x.id === t.id)){ problems.push("a task entry without a usable id"); return; }
    const strands = (Array.isArray(t.strands) ? t.strands : []).filter(s => s && ID_RE.test(str(s.id)) && str(s.key)).map(s => ({
      id: s.id, key: str(s.key), name: str(s.name), code: str(s.code),
      maxBand: [1,2,3,4].includes(s.maxBand) ? s.maxBand : 4,
      bands: (Array.isArray(s.bands) ? s.bands : []).map(str), next: (Array.isArray(s.next) ? s.next : []).map(str),
      start: str(s.start)}));
    out.tasks.push({id: t.id, key: str(t.key), title: str(t.title), rubricId: str(t.rubricId), rubricTitle: str(t.rubricTitle),
      version: Number(t.version) || 1, date: /^\d{4}-\d\d-\d\d$/.test(str(t.date)) ? t.date : "",
      when: str(t.when), year: Number(t.year) || null, level: str(t.level),
      curLevel: Number.isInteger(t.curLevel) && t.curLevel >= 1 && t.curLevel <= 12 ? t.curLevel : null, cls: str(t.cls), teacher: str(t.teacher),
      source: str(t.source), band0: str(t.band0) || "Not demonstrated",
      bandLabels: Array.from({length: 4}, (_, i) => str((t.bandLabels || [])[i])), strands});
  });
  const res = d.results && typeof d.results === "object" ? d.results : {};
  Object.keys(res).forEach(tid => {
    const t = out.tasks.find(x => x.id === tid);
    if(!t){ problems.push("results for a task that is not in the file"); return; }
    out.results[tid] = {};
    Object.keys(res[tid] || {}).forEach(sid => {
      if(!out.students.some(s => s.id === sid)){ problems.push("results for a student who is not in the file"); return; }
      const b = {};
      t.strands.forEach(s => { b[s.id] = band((res[tid][sid] || {})[s.id], s.maxBand); });
      out.results[tid][sid] = b;
    });
  });
  return {rec: out, problems: Array.from(new Set(problems))};
}

/* ---------------------------------------------------------- autosave */
function saveLocal(){
  try{ localStorage.setItem(STORE_KEY, JSON.stringify(rec)); }catch(e){ /* blocked or full: the file is the record */ }
}
function changed(){ unsaved = true; saveLocal(); }
function restoreLocal(){
  try{
    const t = localStorage.getItem(STORE_KEY);
    if(!t) return false;
    rec = cleanRecord(JSON.parse(t)).rec;
    unsaved = !!localStorage.getItem(STORE_KEY + ":unsaved");
    return true;
  }catch(e){ return false; }
}
function markUnsaved(){ try{ unsaved ? localStorage.setItem(STORE_KEY + ":unsaved", "1") : localStorage.removeItem(STORE_KEY + ":unsaved"); }catch(e){} }

/* ------------------------------------------------------------ queries */
function strandRows(tasks){
  /* every strand key in these tasks, in order of first appearance, labelled
     from the most recent task that has it */
  const seen = new Map();
  tasks.slice().sort(taskOrder).forEach(t => t.strands.forEach(s => {
    const prev = seen.get(s.key);
    seen.set(s.key, {key: s.key, name: s.name, code: s.code, maxBand: s.maxBand, order: prev ? prev.order : seen.size});
  }));
  return Array.from(seen.values()).sort((a, b) => a.order - b.order);
}
/* every band a student has on a strand key, oldest first */
function history(sid, key, tasks){
  const out = [];
  (tasks || tasksSorted()).forEach(t => {
    const r = (rec.results[t.id] || {})[sid];
    if(!r) return;
    t.strands.forEach(s => { if(s.key === key && Number.isInteger(r[s.id])) out.push({task: t, strand: s, band: r[s.id]}); });
  });
  return out;
}
function latest(sid, key, tasks){
  const h = history(sid, key, tasks);
  return h.length ? Object.assign({prev: h.length > 1 ? h[h.length - 2] : null, n: h.length}, h[h.length - 1]) : null;
}
const bandLabel = (t, b) => b === 0 ? (t.band0 || "Not demonstrated") : (t.bandLabels[b - 1] || "Band " + b);
/* Bands read as curriculum levels with the marker's own rule (curValue() in
   rubric.js): a Level 8 task's bands 0–4 are 6.5, 7, 8, 8.5, 9. A task's
   level is the one its rubric is pitched at (stored as curLevel when the
   class is added), else its year level. */
const taskLevel = t => t ? (t.curLevel || levelNum(t.level)) : null;
const valOf = l => l ? window.curValue(l.band, taskLevel(l.task)) : null;
const fmtL = v => window.fmtLevel(v);
function chip(b, title, L){
  if(!Number.isInteger(b)) return '<span class="chip bnil" title="Not assessed">–</span>';
  const v = L ? window.curValue(b, L) : null;
  const tip = [title, v != null ? "band " + b + ", Level " + fmtL(v) : ""].filter(Boolean).join(" — ");
  return '<span class="chip b' + b + (v != null ? ' lvl' : '') + '"' + (tip ? ' title="' + esc(tip) + '"' : '') + '>' + (v != null ? fmtL(v) : b) + '</span>';
}
const chipOf = (l, title) => l ? chip(l.band, title, taskLevel(l.task)) : chip(null);
function trend(l){
  if(!l || !l.prev) return "";
  const a = valOf(l), b = valOf(l.prev), lv = a != null && b != null;
  const d = lv ? a - b : l.band - l.prev.band;
  const t = "Was " + (lv ? "Level " + fmtL(b) : "band " + l.prev.band) + " in " + l.prev.task.title + (l.prev.task.date ? " (" + l.prev.task.date + ")" : "");
  const n = lv ? fmtL(Math.abs(d)).replace(/\.0$/, "") : Math.abs(d);
  return d > 0.01 ? '<span class="tr-trend up" title="' + esc(t) + '">▲' + n + '</span>'
       : d < -0.01 ? '<span class="tr-trend down" title="' + esc(t) + '">▼' + n + '</span>'
       : '<span class="tr-trend same" title="' + esc(t) + '">=</span>';
}
function classesOf(){
  const m = new Map();
  rec.tasks.forEach(t => {
    if(!t.cls) return;
    const k = t.cls + "|" + (t.year || "");
    if(!m.has(k)) m.set(k, {key: k, cls: t.cls, year: t.year, level: t.level});
  });
  return Array.from(m.values()).sort((a, b) => (b.year || 0) - (a.year || 0) || a.cls.localeCompare(b.cls));
}
const clsLabel = c => c.cls + (c.year ? " · " + c.year : "");
const clsTasks = key => rec.tasks.filter(t => t.cls + "|" + (t.year || "") === key).sort(taskOrder);
function clsStudents(key){
  const ids = new Set();
  clsTasks(key).forEach(t => Object.keys(rec.results[t.id] || {}).forEach(id => ids.add(id)));
  return Array.from(ids).map(stuById).filter(Boolean).sort((a, b) => a.name.localeCompare(b.name));
}
function stuClasses(sid){
  const out = [];
  tasksSorted().forEach(t => {
    if(!(rec.results[t.id] || {})[sid] || !t.cls) return;
    const l = clsLabel(t);
    if(!out.includes(l)) out.push(l);
  });
  return out;
}
/* The year a student started secondary school (Year 7). Worked out from each
   task: school year − (year level − 7), so Year 8 in 2027 started in 2026.
   The most recent task wins if they disagree (a student who repeated a year);
   s.entry, set by hand on the Student tab, beats both. null when no task has
   a year level of 7–12. */
const levelNum = l => { const n = parseInt(str(l), 10); return n >= 7 && n <= 12 ? n : null; };
const entryFromTask = t => { const n = levelNum(t.level); return n && t.year ? t.year - (n - 7) : null; };
function derivedEntry(sid){
  let e = null;
  tasksSorted().forEach(t => { if((rec.results[t.id] || {})[sid]){ const x = entryFromTask(t); if(x) e = x; } });
  return e;
}
const entryOf = s => s ? (s.entry || derivedEntry(s.id)) : null;
const entryText = s => { const e = entryOf(s); return e ? "Started Year 7 in " + e : ""; };
const flagsOf = s => ["support", "extension"].filter(k => (s.notes || []).some(n => n.kind === k));
const flagHTML = s => flagsOf(s).map(k => '<span class="tr-flag ' + k + '" title="' + esc(KINDS[k]) + ' note">' + (k === "support" ? "S" : "E") + '</span>').join("");

/* --------------------------------------------------------- importing */
const guessYear = (when, date) => { const m = str(when).match(/\b(20\d\d)\b/); return m ? +m[1] : (date ? +date.slice(0, 4) : new Date().getFullYear()); };
function guessLevel(R, cls){
  for(const s of R.strands){
    const m = s.library && str(s.library.set).match(/-(\d{1,2})[a-z]?$/i);
    if(m) return m[1];
  }
  const c = str(cls).match(/^\s*(\d{1,2})/); if(c) return c[1];
  const t = (str(R.title) + " " + str(R.eyebrow) + " " + str(R.context)).match(/\bYear\s*(\d{1,2})\b/i);
  return t ? t[1] : "";
}
function strandKey(R, s){
  return s.library && s.library.set && s.library.strand
    ? "lib:" + s.library.set + ":" + s.library.strand
    : "rub:" + R.id + ":" + s.id;
}
const taskKey = f => [f.rubricId, normName(f.cls), f.year || ""].join("|");

/* where a student in a saved class sits in the record */
function matchOne(inc){
  const n = normName(inc.name), code = normCode(inc.code);
  if(code){
    const byCode = rec.students.find(s => normCode(s.code) === code);
    if(byCode) return {kind: "code", id: byCode.id};
  }
  const names = s => [s.name].concat(s.aliases || []).map(normName);
  const byName = rec.students.filter(s => names(s).includes(n));
  /* the same name with a different code is a different student */
  const same = byName.filter(s => !code || !s.code);
  if(same.length === 1) return {kind: "name", id: same[0].id};
  if(same.length > 1) return {kind: "ambiguous", cands: same.map(s => s.id)};
  const near = rec.students.filter(s => !(code && s.code))
    .map(s => ({s, sc: Math.max.apply(null, names(s).map(x => nameScore(n, x)))}))
    .filter(x => x.sc >= NEAR).sort((a, b) => b.sc - a.sc).slice(0, 4);
  if(near.length) return {kind: "near", cands: near.map(x => x.s.id)};
  return {kind: "new", clash: byName.length > 0};
}
/* A record covers a subject, all years, so its default title is the subject
   ("Year 7 Science"), not the unit: the rubric's context up to " · ", with the
   year level in front only when the context does not already say it. */
function recordTitle(R, level){
  const base = str(R.context || R.eyebrow || "").split(/\s+[·|—–-]\s+/)[0].trim();
  if(!base || /^assessment$/i.test(base)) return level ? "Year " + level + " student record" : "Student record";
  return (level && !/\bYear\s*\d/i.test(base) ? "Year " + level + " " : "") + base;
}
/* one saved class, read and matched, waiting for the teacher */
function readSave(text, fileName, lastModified){
  let d;
  try{ d = JSON.parse(text); }catch(e){ throw new Error(fileName + " is not a saved class (it is not JSON)."); }
  if(d && d.format === FORMAT) return {kind: "record", data: d, file: fileName};
  if(d && d.format === "rubric-marker/1") throw new Error(fileName + " is a rubric, not a marked class. Open it in the rubric marker, mark the class, then Save file.");
  if(!d || !Array.isArray(d.students)) throw new Error(fileName + " is not a class saved by the rubric marker.");
  const cb = window.classBands(d);
  const R = cb.rubric, meta = d.meta || {};
  const fdate = lastModified ? isoDate(new Date(lastModified)) : today();
  const f = {rubricId: R.id, title: str(meta.task).trim() || R.task || R.title, rubricTitle: R.title,
    cls: str(meta.cls).trim(), teacher: str(meta.teacher).trim(), when: str(meta.date).trim(), date: fdate};
  f.year = guessYear(f.when, f.date);
  f.level = guessLevel(R, f.cls);
  const students = cb.students.map(s => ({name: s.name, code: s.code, bands: s.bands,
    any: Object.keys(s.bands).some(k => Number.isInteger(s.bands[k]))}));
  const p = {kind: "class", id: newId("p"), file: fileName, rubric: R, fields: f, students,
    bandLabels: Array.isArray(d.bandLabels) && d.bandLabels.length === 4 ? d.bandLabels.map(str) : R.bands.slice(),
    band0: str(d.band0) || R.band0};
  rematch(p);
  return p;
}
function rematch(p){
  p.students.forEach(s => {
    if(!s.any || !s.name){ s.match = {kind: "empty"}; s.choice = "skip"; return; }
    s.match = matchOne(s);
    s.choice = s.match.kind === "code" || s.match.kind === "name" ? s.match.id
             : s.match.kind === "new" ? "new" : "";
  });
}
function importProblems(p){
  const out = [];
  if(!p.fields.title) out.push("Give the task a title.");
  if(!/^\d{4}-\d\d-\d\d$/.test(p.fields.date)) out.push("Give the task a date.");
  const open = p.students.filter(s => s.choice === "");
  if(open.length) out.push(plural(open.length, "student needs", "students need") + " a match chosen: " + open.slice(0, 4).map(s => s.name).join(", ") + (open.length > 4 ? "…" : "") + ".");
  const seen = new Map();
  p.students.forEach(s => { if(s.choice && s.choice !== "new" && s.choice !== "skip"){ seen.set(s.choice, (seen.get(s.choice) || []).concat(s.name)); } });
  seen.forEach((names, id) => { if(names.length > 1) out.push(names.join(" and ") + " are both matched to " + (stuById(id) || {}).name + "."); });
  return out;
}
function commitImport(p){
  const f = p.fields, R = p.rubric;
  const key = taskKey(f);
  let t = rec.tasks.find(x => x.key === key);
  const replacing = !!t;
  if(!t){ t = {id: newId("t")}; rec.tasks.push(t); }
  Object.assign(t, {key, title: f.title, rubricId: R.id, rubricTitle: R.title, version: Number(R.version) || 1,
    date: f.date, when: f.when, year: Number(f.year) || null, level: str(f.level), curLevel: R.curLevel || levelNum(f.level) || null, cls: f.cls, teacher: f.teacher,
    source: p.file, band0: p.band0, bandLabels: p.bandLabels,
    strands: R.strands.map(s => ({id: s.id, key: strandKey(R, s), name: s.name, code: str(s.code),
      maxBand: s.maxBand || 4, bands: s.bands.map(b => str(b.d)), next: (s.next || []).map(str), start: str(s.start)}))});
  rec.results[t.id] = {};
  let added = 0, made = 0;
  p.students.forEach(s => {
    if(s.choice === "skip" || !s.any) return;
    let st;
    if(s.choice === "new"){
      st = {id: newId("s"), name: s.name, code: s.code, entry: null, aliases: [], notes: []};
      rec.students.push(st); made++;
    }else{
      st = stuById(s.choice);
      if(!st) return;
      if(s.code && !st.code) st.code = s.code;
      if(normName(s.name) !== normName(st.name) && !st.aliases.some(a => normName(a) === normName(s.name))) st.aliases.push(s.name);
    }
    rec.results[t.id][st.id] = Object.assign({}, s.bands);
    added++;
  });
  if(!rec.title) rec.title = recordTitle(R, f.level);
  changed();
  return {task: t, replacing, added, made};
}

/* -------------------------------------------------------- merging */
function mergeRecord(other){
  const map = {}; let matched = 0, created = 0, tasks = 0;
  other.students.forEach(o => {
    const m = matchOne(o);
    let st = (m.kind === "code" || m.kind === "name") ? stuById(m.id) : null;
    if(st){
      matched++;
      if(o.code && !st.code) st.code = o.code;
      if(o.entry && !st.entry) st.entry = o.entry;
      [o.name].concat(o.aliases).forEach(a => { if(normName(a) !== normName(st.name) && !st.aliases.some(x => normName(x) === normName(a))) st.aliases.push(a); });
      o.notes.forEach(n => { if(!st.notes.some(x => x.id === n.id)) st.notes.push(Object.assign({}, n)); });
    }else{
      st = {id: rec.students.some(x => x.id === o.id) ? newId("s") : o.id, name: o.name, code: o.code, entry: o.entry,
            aliases: o.aliases.slice(), notes: o.notes.map(n => Object.assign({}, n))};
      rec.students.push(st); created++;
    }
    map[o.id] = st.id;
  });
  other.tasks.forEach(o => {
    let t = rec.tasks.find(x => x.key && x.key === o.key);
    if(!t){
      t = Object.assign({}, o, {id: rec.tasks.some(x => x.id === o.id) ? newId("t") : o.id});
      rec.tasks.push(t); rec.results[t.id] = {}; tasks++;
    }
    const src = other.results[o.id] || {};
    Object.keys(src).forEach(sid => { if(map[sid]) rec.results[t.id][map[sid]] = Object.assign({}, src[sid]); });
    /* notes that point at the incoming task follow it */
    rec.students.forEach(s => s.notes.forEach(n => { if(n.task === o.id) n.task = t.id; }));
  });
  changed();
  return {matched, created, tasks};
}

/* ----------------------------------------------------------- files */
async function openRecordText(text, name, handle){
  let d;
  try{ d = JSON.parse(text); }catch(e){ toast(name + " is not a record file"); return; }
  let r;
  try{ r = cleanRecord(d); }catch(e){ toast(e.message); return; }
  if(rec.students.length && unsaved && !confirm("Open " + name + "? Changes to the record open now have not been saved to a file.")) return;
  rec = r.rec; fileHandle = handle || null; unsaved = false; pending = [];
  ui.stu = null; ui.cls = ""; ui.ho = ""; ui.lvl = "";
  saveLocal(); markUnsaved();
  showTab("record");
  toast("Opened " + plural(rec.students.length, "student") + ", " + plural(rec.tasks.length, "task") + (r.problems.length ? " — skipped " + r.problems.join("; ") : ""));
}
async function openRecord(){
  if(window.showOpenFilePicker){
    try{
      const [h] = await window.showOpenFilePicker({types: [{description: "Student record", accept: {"application/json": [".json"]}}]});
      const f = await h.getFile();
      return openRecordText(await f.text(), f.name, h);
    }catch(e){ if(e && e.name === "AbortError") return; }
  }
  $("#trOpenIn").click();
}
async function saveRecord(saveAs){
  rec.saved = new Date().toISOString();
  const text = JSON.stringify(rec, null, 1);
  const name = slug(rec.title) + "-student-record.json";
  if(window.showSaveFilePicker && (saveAs || !fileHandle)){
    try{
      fileHandle = await window.showSaveFilePicker({suggestedName: name,
        types: [{description: "Student record", accept: {"application/json": [".json"]}}]});
    }catch(e){ if(e && e.name === "AbortError") return; fileHandle = null; }
  }
  if(fileHandle){
    try{
      const w = await fileHandle.createWritable(); await w.write(text); await w.close();
      unsaved = false; saveLocal(); markUnsaved(); renderAll();
      toast("Saved to " + fileHandle.name); return;
    }catch(e){ fileHandle = null; }
  }
  download(name, text);
  unsaved = false; saveLocal(); markUnsaved(); renderAll();
  toast("Saved to your downloads — move it into your OneDrive folder");
}
function closeRecord(){
  if(unsaved && !confirm("Close the record and clear it from this browser? Changes since the last save to a file will be lost.")) return;
  rec = blankRecord(); fileHandle = null; unsaved = false; pending = [];
  try{ localStorage.removeItem(STORE_KEY); localStorage.removeItem(STORE_KEY + ":unsaved"); }catch(e){}
  ui.stu = null; ui.cls = ""; ui.ho = ""; ui.lvl = "";
  showTab("record"); toast("Record closed and cleared from this browser");
}
function readFiles(files){
  const list = Array.from(files || []);
  let n = 0, errs = [];
  return Promise.all(list.map(f => f.text().then(text => {
    try{
      const p = readSave(text, f.name, f.lastModified);
      if(p.kind === "record"){
        if(!rec.students.length && !rec.tasks.length) return openRecordText(text, f.name);
        let r; try{ r = cleanRecord(p.data); }catch(e){ errs.push(e.message); return; }
        if(confirm("Merge the record " + f.name + " (" + plural(r.rec.students.length, "student") + ") into the record open now?")){
          const m = mergeRecord(r.rec);
          toast("Merged: " + m.matched + " matched, " + m.created + " new, " + plural(m.tasks, "new task"));
        }
        return;
      }
      pending.push(p); n++;
    }catch(e){ errs.push(e.message); }
  }))).then(() => {
    if(errs.length) toast(errs[0]);
    else if(n) toast("Read " + plural(n, "class", "classes") + " — check the matches, then add");
    showTab(pending.length ? "import" : ui.tab);
  });
}

/* ---------------------------------------------------------- shell */
function shellHTML(){
  return `
<header class="masthead">
  <div class="masthead-inner">
    <div>
      <div class="eyebrow">Rubric marker · across tasks and years</div>
      <h1>Student tracker <em>— bands by strand, over time</em></h1>
    </div>
    <div class="masthead-side">
      <a class="unit-back" href="rubric-marker.html">&#8592; Rubric marker</a>
      <div class="masthead-meta" id="trMeta"></div>
    </div>
  </div>
</header>
<nav class="tabbar">
  <div class="tabbar-inner" role="tablist" aria-label="Sections">
    <button class="tab" role="tab" data-panel="record" aria-selected="false">Record</button>
    <button class="tab" role="tab" data-panel="import" aria-selected="false">Add results <span class="tally" id="trPend"></span></button>
    <button class="tab" role="tab" data-panel="student" aria-selected="false">Student</button>
    <button class="tab" role="tab" data-panel="class" aria-selected="false">Class</button>
    <button class="tab" role="tab" data-panel="cohort" aria-selected="false">Cohort</button>
    <button class="tab" role="tab" data-panel="analytics" aria-selected="false">Analytics</button>
    <button class="tab" role="tab" data-panel="handover" aria-selected="false">Handover</button>
    <span class="tabbar-spacer"></span>
    <span class="iobar">
      <button class="btn ghost small" data-act="save">Save record</button>
      <button class="btn ghost small" data-act="open">Open record</button>
      <input type="file" id="trOpenIn" accept=".json" hidden>
      <input type="file" id="trAddIn" accept=".json" multiple hidden>
    </span>
  </div>
</nav>
<main>
  <section class="panel" id="p-record" role="tabpanel"></section>
  <section class="panel" id="p-import" role="tabpanel"></section>
  <section class="panel" id="p-student" role="tabpanel"></section>
  <section class="panel" id="p-class" role="tabpanel"></section>
  <section class="panel" id="p-cohort" role="tabpanel"></section>
  <section class="panel" id="p-analytics" role="tabpanel"></section>
  <section class="panel" id="p-handover" role="tabpanel"></section>
</main>
<div class="status" id="trStatus" role="status" aria-live="polite"></div>`;
}
function card(title, sub, body, tools){
  return '<div class="card"><div class="card-head"><div><h2>' + title + '</h2>' + (sub ? '<p>' + sub + '</p>' : '') + '</div>'
    + (tools ? '<div class="iobar flush">' + tools + '</div>' : '') + '</div><div class="card-body">' + body + '</div></div>';
}
const empty = (t, s) => '<div class="empty"><strong>' + t + '</strong>' + s + '</div>';
const NO_RECORD = () => empty("Nothing recorded yet", 'Add the classes you have marked on the <button class="linkbtn" data-act="tab" data-tab="import">Add results</button> tab, or open a record file.');

/* ------------------------------------------------------- Record tab */
function renderRecord(){
  const years = Array.from(new Set(rec.tasks.map(t => t.year).filter(Boolean))).sort();
  let h = card("This record",
    "One file for a subject, all years. Keep it in your school OneDrive and open it here when you need it.",
    `<div class="grid2">
      <label class="field"><span>Record title</span><input data-f="rec-title" value="${esc(rec.title)}" placeholder="e.g. Mathematics 7–10, Northcote"></label>
      <div class="tr-sum">
        <div class="an-tile"><div class="k">Students</div><div class="v">${rec.students.length}</div></div>
        <div class="an-tile"><div class="k">Tasks</div><div class="v">${rec.tasks.length}</div></div>
        <div class="an-tile"><div class="k">Years</div><div class="v">${years.length ? esc(years[0] + (years.length > 1 ? "–" + years[years.length - 1] : "")) : "–"}</div></div>
      </div>
    </div>
    <div class="note"><strong>Student data.</strong> This record holds names, school codes, bands and notes. It is kept in
    this browser between visits and in the file you save — nothing is sent anywhere. Keep the file in your school OneDrive,
    never in the site folder or the repo. On a shared computer, save the record, then <em>Close record</em>.</div>`,
    `<button class="btn small" data-act="save">Save record</button>
     <button class="btn ghost small" data-act="saveas">Save as…</button>
     <button class="btn ghost small" data-act="open">Open record</button>
     <button class="btn ghost small" data-act="add">Merge a record file</button>
     <button class="btn ghost small danger" data-act="close">Close record</button>`);
  const ts = tasksSorted();
  h += card("Tasks recorded", "Each row is one class's results on one task. Adding the same class's file again replaces its row.",
    ts.length ? `<div class="tr-wrap"><table class="an-t tr-tasks"><thead><tr><th>Date</th><th>Task</th><th>Class</th><th class="n">Year</th><th class="n">Year level</th><th class="n">Students</th><th class="n">Strands</th><th>From file</th><th></th></tr></thead><tbody>`
      + ts.map(t => `<tr><td>${esc(t.date)}</td><td class="lab">${esc(t.title)}${t.when ? '<small>' + esc(t.when) + '</small>' : ''}</td><td>${esc(t.cls || "–")}</td><td class="n">${esc(t.year || "")}</td>
        <td class="n">${esc(t.level || "–")}</td><td class="n">${Object.keys(rec.results[t.id] || {}).length}</td><td class="n">${t.strands.length}</td>
        <td class="tr-src">${esc(t.source)}</td><td><button class="btn ghost small danger" data-act="del-task" data-id="${esc(t.id)}">Remove</button></td></tr>`).join("")
      + `</tbody></table></div>` : NO_RECORD());
  $("#p-record").innerHTML = h;
}

/* --------------------------------------------------------- Add results */
function matchCell(p, s, i){
  const m = s.match, nm = id => esc((stuById(id) || {}).name || "?");
  const codeOf = id => { const c = (stuById(id) || {}).code; return c ? " · " + esc(c) : ""; };
  if(m.kind === "empty") return '<span class="tr-m skip">Nothing marked — not recorded</span>';
  const opts = cands => '<select data-f="choice" data-p="' + esc(p.id) + '" data-i="' + i + '"'
    + (s.choice === "" ? ' class="need"' : '') + '>'
    + '<option value=""' + (s.choice === "" ? " selected" : "") + '>Choose…</option>'
    + cands.map(id => '<option value="' + esc(id) + '"' + (s.choice === id ? " selected" : "") + '>Same student as ' + nm(id) + codeOf(id) + '</option>').join("")
    + '<option value="new"' + (s.choice === "new" ? " selected" : "") + '>A new student</option>'
    + '<option value="skip"' + (s.choice === "skip" ? " selected" : "") + '>Leave out</option></select>';
  if(m.kind === "code") return '<span class="tr-m ok">Code match → ' + nm(m.id) + '</span>';
  if(m.kind === "name") return '<span class="tr-m ok">Same name → ' + nm(m.id) + codeOf(m.id) + '</span>';
  if(m.kind === "ambiguous") return '<span class="tr-m ask">More than one ' + esc(s.name) + ' — which?</span> ' + opts(m.cands);
  if(m.kind === "near") return '<span class="tr-m ask">Close to a name already recorded</span> ' + opts(m.cands);
  return '<span class="tr-m new">New student' + (m.clash ? ' (same name as a student with another code)' : '') + '</span>';
}
function renderImport(){
  let h = card("Add marked classes",
    "Open the files the rubric marker saves (<em>Save file</em> on any marker page). Choose several at once; each becomes one task for one class.",
    `<div class="rb-drop" id="trDrop" tabindex="0" role="button" data-act="add">
       <p><strong>Choose saved class files</strong> or drop them here</p>
       <p class="hint">A record file dropped here is merged into this one instead.</p></div>`);
  if(!pending.length){ $("#p-import").innerHTML = h; return; }
  pending.forEach(p => {
    const f = p.fields, key = taskKey(f);
    const existing = rec.tasks.find(t => t.key === key);
    const probs = importProblems(p);
    const counts = {code: 0, name: 0, near: 0, ambiguous: 0, "new": 0, empty: 0};
    p.students.forEach(s => counts[s.match.kind]++);
    const head = esc(f.title || p.rubric.title) + (f.cls ? " · " + esc(f.cls) : "");
    const fields = `<div class="grid3 tr-fields">
        <label class="field"><span>Task</span><input data-f="pf" data-p="${esc(p.id)}" data-k="title" value="${esc(f.title)}"></label>
        <label class="field"><span>Class</span><input data-f="pf" data-p="${esc(p.id)}" data-k="cls" value="${esc(f.cls)}" placeholder="8B"></label>
        <label class="field"><span>Date</span><input type="date" data-f="pf" data-p="${esc(p.id)}" data-k="date" value="${esc(f.date)}"></label>
        <label class="field"><span>School year</span><input type="number" min="2000" max="2100" data-f="pf" data-p="${esc(p.id)}" data-k="year" value="${esc(f.year)}"></label>
        <label class="field"><span>Year level</span><input data-f="pf" data-p="${esc(p.id)}" data-k="level" value="${esc(f.level)}" placeholder="8"></label>
        <label class="field"><span>Teacher</span><input data-f="pf" data-p="${esc(p.id)}" data-k="teacher" value="${esc(f.teacher)}"></label>
      </div>`;
    const rows = p.students.map((s, i) => '<tr' + (s.choice === "" ? ' class="tr-need"' : '') + '><td class="lab">' + esc(s.name || "(no name)") + '</td><td>' + esc(s.code) + '</td><td>' + matchCell(p, s, i) + '</td><td class="tr-chips">'
      + p.rubric.strands.map(sd => chip(s.bands[sd.id], sd.name, p.rubric.curLevel || levelNum(p.fields.level))).join("") + '</td></tr>').join("");
    const sum = [counts.code && counts.code + " by code", counts.name && counts.name + " by name",
      (counts.near + counts.ambiguous) && (counts.near + counts.ambiguous) + " to check", counts["new"] && counts["new"] + " new",
      counts.empty && counts.empty + " with nothing marked"].filter(Boolean).join(" · ");
    h += card(head, esc(p.file) + " · " + plural(p.students.length, "student") + (sum ? " · " + sum : ""),
      fields
      + (existing ? '<div class="note">This replaces the results already recorded for <strong>' + esc(existing.title) + '</strong> · ' + esc(existing.cls || "no class") + ' · ' + esc(existing.year || "") + '.</div>' : '')
      + '<div class="tr-wrap"><table class="an-t tr-imp"><thead><tr><th>In the file</th><th>Code</th><th>In the record</th><th>Bands (' + esc(p.rubric.strands.map((s, i) => (i + 1)).join(" ")) + ')</th></tr></thead><tbody>' + rows + '</tbody></table></div>'
      + (probs.length ? '<ul class="tr-probs">' + probs.map(x => '<li>' + esc(x) + '</li>').join("") + '</ul>' : ''),
      `<button class="btn small" data-act="commit" data-p="${esc(p.id)}"${probs.length ? " disabled" : ""}>Add to record</button>
       <button class="btn ghost small" data-act="drop" data-p="${esc(p.id)}">Don't add</button>`);
  });
  $("#p-import").innerHTML = h;
}

/* ------------------------------------------------------------ Student */
function renderStudent(){
  if(!rec.students.length){ $("#p-student").innerHTML = card("Students", "", NO_RECORD()); return; }
  if(!stuById(ui.stu)) ui.stu = rec.students.slice().sort((a, b) => a.name.localeCompare(b.name))[0].id;
  const q = normName(ui.find);
  const list = rec.students.filter(s => !q || [s.name, s.code].concat(s.aliases).some(x => normName(x).includes(q)))
    .sort((a, b) => a.name.localeCompare(b.name));
  const side = `<div class="tr-side"><label class="field"><span>Find a student</span><input type="search" data-f="find" value="${esc(ui.find)}" placeholder="Name or code"></label>
    <div class="stulist" id="trStuList">${list.map(s => '<button data-act="stu" data-id="' + esc(s.id) + '" aria-pressed="' + (s.id === ui.stu) + '">' + esc(s.name) + flagHTML(s) + ((s.code || entryOf(s)) ? '<small>' + esc([s.code, entryOf(s) ? "Y7 " + entryOf(s) : ""].filter(Boolean).join(" · ")) + '</small>' : '') + '</button>').join("") || '<p class="hint">No match.</p>'}</div></div>`;
  $("#p-student").innerHTML = '<div class="tr-split">' + side + '<div id="trStuMain">' + studentHTML(stuById(ui.stu)) + '</div></div>';
}
function studentHTML(s){
  const ts = tasksSorted().filter(t => (rec.results[t.id] || {})[s.id]);
  const rows = strandRows(ts).filter(r => history(s.id, r.key, ts).length);
  let grid;
  if(!ts.length) grid = empty("No results yet", "This student has no recorded tasks.");
  else{
    grid = '<div class="tr-wrap"><table class="an-t tr-prog"><thead><tr><th>Strand</th>'
      + ts.map(t => '<th class="n" title="' + esc(t.title + (t.cls ? " · " + t.cls : "")) + '"><span class="tr-th">' + esc(t.title) + '</span><small>' + esc((t.cls ? t.cls + " · " : "") + (t.date || "")) + '</small></th>').join("")
      + '<th class="n">Latest</th></tr></thead><tbody>'
      + rows.map(r => {
          const l = latest(s.id, r.key, ts);
          return '<tr><td class="lab">' + esc(r.name) + (r.code ? '<small>' + esc(r.code) + '</small>' : '') + '</td>'
            + ts.map(t => {
                const sd = t.strands.find(x => x.key === r.key);
                if(!sd) return '<td class="n tr-off"></td>';
                const b = (rec.results[t.id][s.id] || {})[sd.id];
                return '<td class="n">' + chip(b, Number.isInteger(b) ? bandLabel(t, b) : "", taskLevel(t)) + '</td>';
              }).join("")
            + '<td class="n tr-latest">' + (l ? chipOf(l, bandLabel(l.task, l.band)) + trend(l) : "") + '</td></tr>';
        }).join("") + '</tbody></table></div>'
      + '<p class="hint">Rows are strands. A library strand is the same skill in the same words whatever the task, so its row runs across every task that used it.</p>';
  }
  const absTasks = tasksSorted();
  const notes = (s.notes || []).slice().sort((a, b) => (b.date || "").localeCompare(a.date || ""));
  const others = rec.students.filter(x => x.id !== s.id).sort((a, b) => a.name.localeCompare(b.name));
  const der = derivedEntry(s.id);
  return card(esc(s.name) + flagHTML(s), esc([entryText(s), stuClasses(s.id).join(" → ") || "No classes recorded"].filter(Boolean).join(" · ")),
      `<div class="tr-stufields">
        <label class="field"><span>Name</span><input data-f="stu-name" value="${esc(s.name)}"></label>
        <label class="field"><span>School code</span><input data-f="stu-code" value="${esc(s.code)}" placeholder="ABC0001"></label>
        <label class="field"><span>Started Year 7</span><input type="number" min="1990" max="2100" data-f="stu-entry" value="${esc(s.entry || "")}" placeholder="${esc(der || "")}">
          <span class="fieldnote">${s.entry ? (der && der !== s.entry ? "Set by hand (the tasks say " + der + ")." : "Set by hand.") : der ? "From the tasks. Change it if they repeated or skipped a year." : "Give tasks a year level to work this out."}</span></label>
        <div class="field"><span>Also recorded as</span><div class="tr-aliases">${s.aliases.length ? s.aliases.map((a, i) => '<span class="tr-alias">' + esc(a) + ' <button class="linkbtn" data-act="del-alias" data-i="' + i + '" aria-label="Forget ' + esc(a) + '">×</button></span>').join("") : '<span class="hint">—</span>'}</div></div>
      </div>` + grid)
    + card("Notes", "Short, factual notes that help whoever teaches this student next. They print on the handover.",
      `<div class="tr-noteform">
        <label class="field"><span>Date</span><input type="date" id="ntDate" value="${today()}"></label>
        <label class="field"><span>Kind</span><select id="ntKind">${Object.keys(KINDS).map(k => '<option value="' + k + '">' + esc(KINDS[k]) + '</option>').join("")}</select></label>
        <label class="field"><span>Task (if it is about one)</span><select id="ntTask"><option value="">—</option>${absTasks.map(t => '<option value="' + esc(t.id) + '">' + esc(t.title + (t.cls ? " · " + t.cls : "") + (t.year ? " · " + t.year : "")) + '</option>').join("")}</select></label>
        <label class="field tr-wide"><span>Note</span><input id="ntText" maxlength="400" placeholder="e.g. Individual learning plan — extra time in tests"></label>
        <button class="btn small" data-act="add-note">Add note</button>
      </div>`
      + (notes.length ? '<ul class="tr-notes">' + notes.map(n => {
          const t = taskById(n.task);
          return '<li><span class="tr-kind ' + esc(n.kind) + '">' + esc(KINDS[n.kind]) + '</span><span class="tr-date">' + esc(n.date) + '</span>'
            + esc(n.text) + (t ? ' <small>(' + esc(t.title + (t.cls ? " · " + t.cls : "")) + ')</small>' : '')
            + ' <button class="linkbtn" data-act="del-note" data-id="' + esc(n.id) + '">Delete</button></li>';
        }).join("") + '</ul>' : '<p class="hint">No notes.</p>'))
    + card("Fix a wrong match", "If this is the same person as another student in the record, merge them: results, notes and names move across.",
      `<div class="tr-row"><label class="field"><span>Merge into</span><select id="mgTarget"><option value="">Choose a student…</option>${others.map(o => '<option value="' + esc(o.id) + '">' + esc(o.name + (o.code ? " · " + o.code : "")) + '</option>').join("")}</select></label>
       <button class="btn ghost small" data-act="merge-stu">Merge</button>
       <span class="tabbar-spacer"></span>
       <button class="btn ghost small danger" data-act="del-stu">Delete this student</button></div>`);
}
function mergeStudents(fromId, intoId){
  const a = stuById(fromId), b = stuById(intoId);
  if(!a || !b || a === b) return 0;
  let kept = 0;
  Object.keys(rec.results).forEach(tid => {
    const r = rec.results[tid];
    if(r[a.id]){ if(r[b.id]) kept++; else r[b.id] = r[a.id]; delete r[a.id]; }
  });
  [a.name].concat(a.aliases).forEach(n => { if(normName(n) !== normName(b.name) && !b.aliases.some(x => normName(x) === normName(n))) b.aliases.push(n); });
  if(a.code && !b.code) b.code = a.code;
  if(a.entry && !b.entry) b.entry = a.entry;
  b.notes = b.notes.concat(a.notes);
  rec.students = rec.students.filter(s => s !== a);
  return kept;
}

/* -------------------------------------------------------------- Class */
function renderClass(){
  const cs = classesOf();
  if(!cs.length){ $("#p-class").innerHTML = card("Class", "", NO_RECORD()); return; }
  if(!cs.some(c => c.key === ui.cls)) ui.cls = cs[0].key;
  const ts = clsTasks(ui.cls);
  const studs = clsStudents(ui.cls);
  const rows = strandRows(ts);
  const lat = {};
  studs.forEach(s => { lat[s.id] = {}; rows.forEach(r => lat[s.id][r.key] = latest(s.id, r.key)); });
  const sorted = studs.slice();
  if(ui.clsSort !== "name") sorted.sort((a, b) => {
    const x = lat[a.id][ui.clsSort], y = lat[b.id][ui.clsSort];
    return (x ? x.band : -1) - (y ? y.band : -1) || a.name.localeCompare(b.name);
  });
  const pick = '<label class="field tr-pick"><span>Class</span><select data-f="cls">' + cs.map(c => '<option value="' + esc(c.key) + '"' + (c.key === ui.cls ? " selected" : "") + '>' + esc(clsLabel(c)) + '</option>').join("") + '</select></label>';
  const colStack = r => {
    const n = [0, 0, 0, 0, 0]; let t = 0;
    studs.forEach(s => { const l = lat[s.id][r.key]; if(l){ n[l.band]++; t++; } });
    return t ? '<div class="an-stack tr-mini">' + n.map((c, b) => c ? '<span class="seg c' + b + '" style="flex:' + c + '" title="' + c + ' at band ' + b + '">' + c + '</span>' : '').join("") + '</div>' : '';
  };
  const table = '<div class="tr-wrap"><table class="an-t tr-heat"><thead><tr><th><button class="linkbtn" data-act="sort" data-k="name">Student' + (ui.clsSort === "name" ? " ▾" : "") + '</button></th>'
    + rows.map(r => '<th class="n"><button class="linkbtn tr-colh" data-act="sort" data-k="' + esc(r.key) + '" title="' + esc(r.name + (r.code ? " (" + r.code + ")" : "")) + '">' + esc(r.name) + (ui.clsSort === r.key ? " ▾" : "") + (r.code ? '<small>' + esc(r.code) + '</small>' : '') + '</button></th>').join("")
    + '</tr></thead><tbody>'
    + sorted.map(s => '<tr><td class="lab"><button class="linkbtn" data-act="stu-go" data-id="' + esc(s.id) + '">' + esc(s.name) + '</button>' + flagHTML(s) + '</td>'
        + rows.map(r => {
            const l = lat[s.id][r.key];
            if(!l) return '<td class="n tr-off"></td>';
            const old = !ts.includes(l.task);
            return '<td class="n' + (old ? ' tr-old' : '') + '">' + chipOf(l, bandLabel(l.task, l.band) + " — " + l.task.title + (l.task.cls ? " · " + l.task.cls : "") + (l.task.date ? " · " + l.task.date : "")) + trend(l) + '</td>';
          }).join("") + '</tr>').join("")
    + '</tbody><tfoot><tr><td class="lab">Class spread</td>' + rows.map(r => '<td>' + colStack(r) + '</td>').join("") + '</tr></tfoot></table></div>';
  const t0 = ts[ts.length - 1];
  const key = '<div class="an-legend">' + [0, 1, 2, 3, 4].map(b => '<span>' + chip(b, "", taskLevel(t0)) + esc(bandLabel(t0, b)) + '</span>').join("")
    + '<span><span class="tr-old-key"></span>from an earlier task than this class\'s</span><span><span class="tr-flag support">S</span>support note</span><span><span class="tr-flag extension">E</span>extension note</span></div>';
  const ents = Array.from(new Set(studs.map(entryOf).filter(Boolean))).sort();
  $("#p-class").innerHTML = card("Class · latest level on each strand", plural(studs.length, "student") + (ents.length ? " · started Year 7 in " + esc(ents.join(", ")) : "") + " · " + plural(ts.length, "task") + ": " + esc(ts.map(t => t.title).join(", ")),
    '<div class="tr-row">' + pick + '</div>' + key + table
    + '<p class="hint">Each cell is the student\'s most recent band on that strand, from any task in the record, as a curriculum level (a Level 8 task: band 0 → 6.5, 1 → 7, 2 → 8, 3 → 8.5, 4 → 9). Click a strand to sort by it; ▲▼ compare with the level before.</p>');
}

/* ------------------------------------------------------------- Cohort */
function cohortCell(ids, key, tasks, maxBand){
  const n = [0, 0, 0, 0, 0]; let tot = 0, sum = 0;
  let lv = 0, lsum = 0;
  ids.forEach(id => { const l = latest(id, key, tasks); if(l){ n[l.band]++; tot++; sum += l.band; const v = valOf(l); if(v != null){ lv++; lsum += v; } } });
  return '<td>' + (tot ? '<div class="an-stack">' + n.map((c, b) => c ? '<span class="seg c' + b + '" style="flex:' + c + '" title="' + c + ' of ' + tot + ' at band ' + b + '">' + c + '</span>' : '').join("") + '</div>'
    + '<small class="tr-mean">' + tot + ' students · ' + (lv ? 'average level ' + fmtL(lsum / lv) : 'mean band ' + (sum / tot).toFixed(1) + ' / ' + maxBand) + ' · ' + plural(tasks.length, "task") + '</small>' : '<span class="hint">Not assessed</span>') + '</td>';
}
function renderCohort(){
  const levels = Array.from(new Set(rec.tasks.map(t => t.level).filter(Boolean))).sort((a, b) => (parseFloat(a) || 0) - (parseFloat(b) || 0));
  if(!levels.length){ $("#p-cohort").innerHTML = card("Cohort", "", rec.tasks.length ? empty("No year levels set", "Give each task a year level (Record → Add results) to compare cohorts.") : NO_RECORD()); return; }
  const intakes = Array.from(new Set(rec.students.map(entryOf).filter(Boolean))).sort();
  if(!intakes.length) ui.cohMode = "level";
  const mode = '<label class="field tr-pick"><span>Compare</span><select data-f="coh-mode">'
    + '<option value="level"' + (ui.cohMode === "level" ? " selected" : "") + '>One year level, year on year</option>'
    + (intakes.length ? '<option value="intake"' + (ui.cohMode === "intake" ? " selected" : "") + '>One intake, as it moves up</option>' : '') + '</select></label>';
  const key = '<div class="an-legend">' + [0, 1, 2, 3, 4].map(b => '<span><i class="c' + b + '"></i>Band ' + b + '</span>').join("") + '</div>';
  const strandCell = r => '<td class="lab">' + esc(r.name) + (r.code ? '<small>' + esc(r.code) + '</small>' : '') + '</td>';
  let body, title, sub, pick;
  if(ui.cohMode === "intake"){
    if(!intakes.includes(ui.intake)) ui.intake = intakes[intakes.length - 1];
    const ids = rec.students.filter(s => entryOf(s) === ui.intake).map(s => s.id);
    const ts = tasksSorted().filter(t => levelNum(t.level) && Object.keys(rec.results[t.id] || {}).some(id => ids.includes(id)));
    const lv = Array.from(new Set(ts.map(t => levelNum(t.level)))).sort((a, b) => a - b);
    const rows = strandRows(ts);
    pick = '<label class="field tr-pick"><span>Started Year 7 in</span><select data-f="intake">' + intakes.map(y => '<option value="' + y + '"' + (y === ui.intake ? " selected" : "") + '>' + y + '</option>').join("") + '</select></label>';
    body = '<div class="tr-wrap"><table class="an-t tr-cohort"><thead><tr><th>Strand</th>' + lv.map(l => '<th>Year ' + l + '</th>').join("") + '</tr></thead><tbody>'
      + rows.map(r => '<tr>' + strandCell(r) + lv.map(l => cohortCell(ids, r.key, ts.filter(t => levelNum(t.level) === l && t.strands.some(s => s.key === r.key)), r.maxBand)).join("") + '</tr>').join("")
      + '</tbody></table></div>';
    title = "Cohort · the " + ui.intake + " intake";
    sub = plural(ids.length, "student") + " who started Year 7 in " + ui.intake + ", followed from year level to year level: each counted once a year level, at their latest band.";
  }else{
    if(!levels.includes(ui.lvl)) ui.lvl = levels[levels.length - 1];
    const ts = tasksSorted().filter(t => t.level === ui.lvl);
    const years = Array.from(new Set(ts.map(t => t.year).filter(Boolean))).sort();
    const rows = strandRows(ts);
    const n = levelNum(ui.lvl);
    pick = '<label class="field tr-pick"><span>Year level</span><select data-f="lvl">' + levels.map(l => '<option value="' + esc(l) + '"' + (l === ui.lvl ? " selected" : "") + '>Year ' + esc(l) + '</option>').join("") + '</select></label>';
    body = '<div class="tr-wrap"><table class="an-t tr-cohort"><thead><tr><th>Strand</th>' + years.map(y => '<th>' + esc(y) + (n ? '<small>started Year 7 in ' + (y - (n - 7)) + '</small>' : '') + '</th>').join("") + '</tr></thead><tbody>'
      + rows.map(r => '<tr>' + strandCell(r) + years.map(y => {
          const yt = ts.filter(t => t.year === y && t.strands.some(s => s.key === r.key));
          const ids = new Set(); yt.forEach(t => Object.keys(rec.results[t.id] || {}).forEach(id => ids.add(id)));
          return cohortCell(ids, r.key, yt, r.maxBand);
        }).join("") + '</tr>').join("")
      + '</tbody></table></div>';
    title = "Cohort · year on year";
    sub = "Each year's Year " + esc(ui.lvl) + " students on the same strands: each student counted once, at their latest band that year.";
  }
  $("#p-cohort").innerHTML = card(title, sub,
    '<div class="tr-row">' + mode + pick + '</div>' + key + body
    + '<p class="hint">Compare like with like: a library strand describes the same skill in every task, but two different tasks can still pitch it differently. A rubric strand (not from a library) only lines up when the same rubric was used both years.</p>');
}

/* ------------------------------------------------------------ Analytics
   One tab, three scopes: a student, a class, a cohort. Everything is read
   from the record; nothing is stored. Bands are read as curriculum
   levels (curValue() in rubric.js: a Level 8 task's bands 0–4 are 6.5, 7,
   8, 8.5, 9), so tasks at different levels and years line up, and "at standard" is the marker's own
   rule: band at least half the strand's top band.
   Charts: one curriculum-level axis, at most two lines (the subject and a comparison,
   the comparison dashed), a <title> tooltip on every point, direct labels
   at the line ends and a table view under each chart. Band colours are the
   marker's --c-chart-band ramp. */
const on4 = l => valOf(l);   /* curriculum level; null when a task has no level */
const atStd = l => l.band > 0 && l.band / (l.strand.maxBand || 4) >= 0.5;
const mean = a => a.length ? a.reduce((x, y) => x + y, 0) / a.length : null;
const f1 = v => v == null ? "–" : v.toFixed(1);
const pct = v => v == null ? "–" : Math.round(v * 100) + "%";
const signed = v => v == null ? "" : (v > 0.05 ? "+" : v < -0.05 ? "−" : "±") + Math.abs(v).toFixed(1);
const dCls = v => v == null ? "" : v > 0.05 ? " up" : v < -0.05 ? " down" : " same";

/* everyone's latest band on every strand within a set of tasks (oldest first) */
function snapshot(ids, tasks){
  const keys = strandRows(tasks), per = new Map(), strands = new Map();
  keys.forEach(r => strands.set(r.key, {r, ls: []}));
  ids.forEach(id => {
    const ls = [];
    keys.forEach(r => { const l = latest(id, r.key, tasks); if(l){ ls.push(l); strands.get(r.key).ls.push(Object.assign({id}, l)); } });
    if(ls.length) per.set(id, ls);
  });
  const all = [].concat.apply([], Array.from(per.values()));
  return {tasks, keys, per, strands, n: per.size,
    avg: mean(all.map(on4).filter(v => v != null)), std: all.length ? all.filter(atStd).length / all.length : null,
    stuAvg: id => per.has(id) ? mean(per.get(id).map(on4).filter(v => v != null)) : null};
}
const idsIn = tasks => { const s = new Set(); tasks.forEach(t => Object.keys(rec.results[t.id] || {}).forEach(id => s.add(id))); return Array.from(s); };

function tiles(list){
  return '<div class="an-tiles tr-an-tiles">' + list.map(([k, v, s]) => '<div class="an-tile"><div class="k">' + esc(k) + '</div><div class="v">' + v + '</div>' + (s ? '<div class="s">' + s + '</div>' : '') + '</div>').join("") + '</div>';
}
/* whole levels either side of the values, at least two levels tall */
function levelDomain(vals){
  const v = vals.filter(x => x != null);
  if(!v.length) return [6, 9];
  let lo = Math.floor(Math.min.apply(null, v) - 0.25), hi = Math.ceil(Math.max.apply(null, v) + 0.25);
  while(hi - lo < 2){ if(lo > 1) lo--; else hi++; }
  return [lo, hi];
}
/* steps: [{label, sub}], series: [{name, dash, vals:[number|null], tips:[string]}] */
function lineChart(steps, series, caption){
  const W = 720, H = 250, L = 46, R = 130, T = 14, B = 48;
  const n = steps.length, pw = W - L - R, ph = H - T - B;
  const [lo, hi] = levelDomain([].concat.apply([], series.map(s => s.vals)));
  const x = i => L + (n === 1 ? pw / 2 : i * pw / (n - 1)), y = v => T + ph - (v - lo) / (hi - lo) * ph;
  let g = '';
  for(let b = lo; b <= hi; b++) g += '<line class="grid" x1="' + L + '" x2="' + (L + pw) + '" y1="' + y(b) + '" y2="' + y(b) + '"/><text class="ax" x="' + (L - 8) + '" y="' + (y(b) + 4) + '" text-anchor="end">' + b + '</text>';
  g += '<text class="ax" transform="translate(12 ' + (T + ph / 2) + ') rotate(-90)" text-anchor="middle">Curriculum level</text>';
  steps.forEach((s, i) => {
    g += '<text class="ax" x="' + x(i) + '" y="' + (T + ph + 18) + '" text-anchor="middle">' + esc(s.label.length > 18 ? s.label.slice(0, 17) + "…" : s.label) + '<title>' + esc(s.label) + '</title></text>'
      + (s.sub ? '<text class="ax sub" x="' + x(i) + '" y="' + (T + ph + 33) + '" text-anchor="middle">' + esc(s.sub) + '</text>' : '');
  });
  const ends = [];
  series.forEach((sr, si) => {
    const pts = sr.vals.map((v, i) => v == null ? null : [x(i), y(v), v, i]).filter(Boolean);
    if(!pts.length) return;
    const segs = []; let cur = [];
    sr.vals.forEach((v, i) => { if(v == null){ if(cur.length) segs.push(cur); cur = []; } else cur.push([x(i), y(v)]); });
    if(cur.length) segs.push(cur);
    segs.forEach(sg => { if(sg.length > 1) g += '<polyline class="ln s' + si + (sr.dash ? ' dash' : '') + '" points="' + sg.map(p => p.join(",")).join(" ") + '"/>'; });
    pts.forEach(([px, py, v, i]) => {
      g += '<g class="pt"><circle class="hit" cx="' + px + '" cy="' + py + '" r="11"/><circle class="dot s' + si + '" cx="' + px + '" cy="' + py + '" r="4.5"/><title>'
        + esc(sr.name + " — " + steps[i].label + (steps[i].sub ? " (" + steps[i].sub + ")" : "") + ": Level " + fmtL(v) + (sr.tips && sr.tips[i] ? " · " + sr.tips[i] : "")) + '</title></g>';
    });
    const last = pts[pts.length - 1];
    ends.push({y: last[1], txt: sr.name + " " + fmtL(last[2]), x: last[0]});
  });
  /* direct labels at the line ends, pushed apart so they never overprint */
  ends.sort((a, b) => a.y - b.y);
  for(let i = 1; i < ends.length; i++) if(ends[i].y - ends[i - 1].y < 15) ends[i].y = ends[i - 1].y + 15;
  ends.forEach(e => { g += '<text class="end" x="' + (e.x + 10) + '" y="' + (e.y + 4) + '">' + esc(e.txt.length > 22 ? e.txt.slice(0, 21) + "…" : e.txt) + '</text>'; });
  const legend = series.length > 1 ? '<div class="tr-an-legend">' + series.map((s, i) => '<span><i class="s' + i + (s.dash ? ' dash' : '') + '"></i>' + esc(s.name) + '</span>').join("") + '</div>' : '';
  const table = '<details class="an-table"><summary>Show as a table</summary><table class="an-t"><thead><tr><th></th>' + steps.map(s => '<th class="n">' + esc(s.label) + (s.sub ? '<small>' + esc(s.sub) + '</small>' : '') + '</th>').join("") + '</tr></thead><tbody>'
    + series.map(sr => '<tr><td class="lab">' + esc(sr.name) + '</td>' + sr.vals.map(v => '<td class="n">' + fmtL(v) + '</td>').join("") + '</tr>').join("") + '</tbody></table></details>';
  return legend + '<svg class="tr-an-line" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(caption || "Average curriculum level over time") + '">' + g + '</svg>' + table;
}
function distBar(ls){
  const n = [0, 0, 0, 0, 0]; ls.forEach(l => n[l.band]++);
  return '<div class="an-stack">' + n.map((c, b) => c ? '<span class="seg c' + b + '" style="flex:' + c + '" title="' + c + ' at band ' + b + '">' + c + '</span>' : '').join("") + '</div>';
}
/* every strand in a snapshot: spread, average, share at standard, change since
   an earlier snapshot. Sorted so the strands most in need come first. */
function strandTable(now, prev, prevLabel){
  const rows = Array.from(now.strands.values()).filter(x => x.ls.length).map(x => {
    const avg = mean(x.ls.map(on4).filter(v => v != null)), std = x.ls.filter(atStd).length / x.ls.length;
    const p = prev && prev.strands.get(x.r.key);
    const pavg = p && p.ls.length ? mean(p.ls.map(on4).filter(v => v != null)) : null;
    return {x, avg, std, d: pavg == null ? null : avg - pavg};
  }).sort((a, b) => a.std - b.std || a.avg - b.avg);
  if(!rows.length) return '<p class="hint">No strands assessed.</p>';
  return '<div class="tr-wrap"><table class="an-t tr-an-strands"><thead><tr><th>Strand</th><th>Spread of bands</th><th class="n">Average level</th><th class="n">At standard</th>'
    + (prev ? '<th class="n">Change' + (prevLabel ? '<small>since ' + esc(prevLabel) + '</small>' : '') + '</th>' : '') + '</tr></thead><tbody>'
    + rows.map(r => '<tr><td class="lab">' + esc(r.x.r.name) + (r.x.r.code ? '<small>' + esc(r.x.r.code) + '</small>' : '') + '</td><td>' + distBar(r.x.ls) + '<small class="tr-mean">' + plural(r.x.ls.length, "student") + '</small></td>'
      + '<td class="n">' + fmtL(r.avg) + '</td><td class="n"><span class="tr-pct" style="--p:' + Math.round(r.std * 100) + '%">' + pct(r.std) + '</span></td>'
      + (prev ? '<td class="n"><span class="tr-delta' + dCls(r.d) + '">' + (r.d == null ? "–" : signed(r.d)) + '</span></td>' : '') + '</tr>').join("")
    + '</tbody></table></div><p class="hint">Sorted so the strands with the fewest students at standard come first: a list of teaching priorities. Levels read each band against the level its task is pitched at (band 0 → L−1.5, 1 → L−1, 2 → L, 3 → L+0.5, 4 → L+1); at standard means band 2 or better, the marker\'s rule.</p>';
}
function stuLine(id, val, extra){
  const s = stuById(id);
  return '<li><button class="linkbtn" data-act="an-stu" data-id="' + esc(id) + '">' + esc(s ? s.name : "?") + '</button>' + (s ? flagHTML(s) : "")
    + ' <span class="tr-an-v">' + val + '</span>' + (extra ? ' <small>' + extra + '</small>' : '') + '</li>';
}
/* who moved: each student's average in the first snapshot, against now */
function movers(first, now, firstLabel){
  const ch = [];
  if(first !== now) now.per.forEach((ls, id) => { const a = first.stuAvg(id), b = now.stuAvg(id); if(a != null && b != null) ch.push({id, d: b - a, b}); });
  const low = Array.from(now.per.keys()).map(id => ({id, v: now.stuAvg(id), n0: now.per.get(id).filter(l => l.band === 0).length})).sort((a, b) => a.v - b.v).slice(0, 5);
  const up = ch.filter(c => c.d > 0.05).sort((a, b) => b.d - a.d).slice(0, 5), down = ch.filter(c => c.d < -0.05).sort((a, b) => a.d - b.d).slice(0, 5);
  const col = (h, items, none) => '<div class="tr-an-col"><h4>' + h + '</h4>' + (items.length ? '<ul class="tr-an-list">' + items.join("") + '</ul>' : '<p class="hint">' + none + '</p>') + '</div>';
  return '<div class="tr-an-cols">'
    + col("Most improved", up.map(c => stuLine(c.id, '<span class="tr-delta up">' + signed(c.d) + '</span>', "now Level " + fmtL(c.b))), ch.length ? "Nobody's average has risen." : "Only one set of results so far.")
    + col("Gone backwards", down.map(c => stuLine(c.id, '<span class="tr-delta down">' + signed(c.d) + '</span>', "now Level " + fmtL(c.b))), ch.length ? "Nobody's average has fallen." : "Only one set of results so far.")
    + col("Lowest levels now", low.map(c => stuLine(c.id, fmtL(c.v), c.n0 ? plural(c.n0, "strand") + " at band 0" : "")), "No results.")
    + '</div>' + (ch.length && firstLabel ? '<p class="hint">Change is each student\'s average now against their average in ' + esc(firstLabel) + '.</p>' : '');
}

function renderAnalytics(){
  const P = $("#p-analytics");
  if(!rec.tasks.length){ P.innerHTML = card("Analytics", "", NO_RECORD()); return; }
  const scope = '<label class="field tr-pick"><span>Look at</span><select data-f="an-scope">'
    + [["student", "A student"], ["class", "A class"], ["cohort", "A cohort"]].map(([v, l]) => '<option value="' + v + '"' + (ui.anScope === v ? " selected" : "") + '>' + l + '</option>').join("") + '</select></label>';
  let pick = "", body = "", title = "", sub = "";

  if(ui.anScope === "student"){
    const studs = rec.students.slice().sort((a, b) => a.name.localeCompare(b.name));
    if(!stuById(ui.anStu)) ui.anStu = stuById(ui.stu) ? ui.stu : studs[0].id;
    const s = stuById(ui.anStu);
    pick = '<label class="field tr-pick"><span>Student</span><select data-f="an-stu">' + studs.map(x => '<option value="' + esc(x.id) + '"' + (x.id === s.id ? " selected" : "") + '>' + esc(x.name + (x.code ? " · " + x.code : "")) + '</option>').join("") + '</select></label>';
    const ts = tasksSorted().filter(t => (rec.results[t.id] || {})[s.id]);
    title = esc(s.name) + flagHTML(s);
    sub = esc([entryText(s), stuClasses(s.id).join(" → ")].filter(Boolean).join(" · "));
    if(!ts.length) body = empty("No results yet", "This student has no recorded tasks.");
    else{
      const mine = snapshot([s.id], ts), first = snapshot([s.id], [ts[0]]);
      const own = ts.map(t => snapshot([s.id], [t]).avg), avgs = ts.map(t => snapshot(idsIn([t]), [t]).avg);
      const ls = mine.per.get(s.id) || [];
      /* the comparison group: everyone in the student's most recent class */
      const lastCls = ts.slice().reverse().find(t => t.cls);
      const peerTasks = lastCls ? clsTasks(lastCls.cls + "|" + (lastCls.year || "")) : ts;
      const peers = snapshot(idsIn(peerTasks), peerTasks);
      const prof = ls.map(l => {
        const p = peers.strands.get(l.strand.key);
        const pm = p && p.ls.length ? mean(p.ls.map(on4).filter(v => v != null)) : null;
        const hist = history(s.id, l.strand.key, ts);
        const v = on4(l);
        return {l, v, pm, d: pm == null || v == null ? null : v - pm, first: hist.length > 1 ? on4(hist[0]) : null,
                nextTxt: fillTheir(l.band === 0 ? l.strand.start : (l.strand.next[l.band - 1] || ""))};
      });
      const [plo, phi] = levelDomain([].concat.apply([], prof.map(p => [p.v, p.pm])));
      const pos = v => (v - plo) / (phi - plo) * 100;
      const dot = (v, cls) => v == null ? '' : '<span class="' + cls + '" style="left:' + pos(v) + '%"></span>';
      const ticks = []; for(let b = plo; b <= phi; b++) ticks.push(b);
      const profile = '<div class="tr-dots">' + prof.slice().sort((a, b) => (b.d || 0) - (a.d || 0)).map(p =>
          '<div class="tr-dot-row"><div class="lab">' + esc(p.l.strand.name) + (p.l.strand.code ? '<small>' + esc(p.l.strand.code) + '</small>' : '') + '</div>'
          + '<div class="tr-track" title="' + esc(s.name + " Level " + fmtL(p.v) + (p.pm != null ? " · class average " + fmtL(p.pm) : "")) + '">' + ticks.slice(1, -1).map(b => '<i style="left:' + pos(b) + '%"></i>').join("")
          + (p.pm != null ? dot(p.pm, "cm") : "") + dot(p.v, "me") + '</div>'
          + '<div class="tr-an-v">' + chipOf(p.l) + (p.d != null ? ' <span class="tr-delta' + dCls(p.d) + '">' + signed(p.d) + '</span>' : '') + '</div></div>').join("")
        + '<div class="tr-dot-row axis"><div></div><div class="tr-track-ax">' + ticks.map(b => '<span style="left:' + pos(b) + '%">' + b + '</span>').join("") + '</div><div></div></div></div>'
        + '<div class="tr-an-legend"><span><i class="me"></i>' + esc(s.name) + '</span>' + (lastCls ? '<span><i class="cm"></i>' + esc(lastCls.cls) + ' average</span>' : '') + '</div>';
      /* a strength is a strand at standard; a next step is one below the top band */
      const strongest = prof.filter(p => atStd(p.l)).sort((a, b) => b.v - a.v || (b.d || 0) - (a.d || 0)).slice(0, 3);
      const weakest = prof.filter(p => p.l.band < (p.l.strand.maxBand || 4)).sort((a, b) => a.v - b.v || (a.d || 0) - (b.d || 0)).slice(0, 3);
      const li = (p, extra) => '<li>' + chipOf(p.l) + ' <strong>' + esc(p.l.strand.name) + '</strong>' + (extra ? '<br><small>' + esc(extra) + '</small>' : '') + '</li>';
      const gain = ts.length > 1 && mine.avg != null && first.avg != null ? mine.avg - first.avg : null;
      body = tiles([
          ["Level now", fmtL(mine.avg), "average across strands"],
          ["Since first task", gain != null ? '<span class="tr-delta' + dCls(gain) + '">' + signed(gain) + '</span>' : "–", ts.length > 1 ? esc(ts[0].title) : "one task so far"],
          ["At standard", ls.filter(atStd).length + " / " + ls.length, "strands"],
          ["Tasks", ts.length, esc(ts[0].date.slice(0, 4) + (ts.length > 1 && ts[ts.length - 1].date.slice(0, 4) !== ts[0].date.slice(0, 4) ? "–" + ts[ts.length - 1].date.slice(0, 4) : ""))],
          ["Notes", s.notes.length, esc(flagsOf(s).map(k => KINDS[k]).join(", "))]])
        + '<div class="tr-an-sec"><h3>Over time</h3><p class="an-sub">Average curriculum level on each task, against the average of everyone who sat it.</p>'
        + lineChart(ts.map(t => ({label: t.title, sub: (t.cls ? t.cls + " · " : "") + (t.date || "")})), [{name: s.name, vals: own}, {name: "Task average", dash: true, vals: avgs}], "Average band per task") + '</div>'
        + '<div class="tr-an-sec"><h3>Strand profile</h3><p class="an-sub">Latest band on each strand' + (lastCls ? ', against the ' + esc(lastCls.cls) + ' average' : '') + ', strongest relative to the class first.</p>' + profile + '</div>'
        + '<div class="tr-an-sec"><div class="tr-an-cols two"><div class="tr-an-col"><h4>Strengths</h4>' + (strongest.length ? '<ul class="tr-an-list">' + strongest.map(p => li(p, p.first != null && p.v > p.first ? "Up from Level " + fmtL(p.first) : "")).join("") + '</ul>' : '<p class="hint">No strand at standard yet.</p>') + '</div>'
        + '<div class="tr-an-col"><h4>Next steps</h4>' + (weakest.length ? '<ul class="tr-an-list">' + weakest.map(p => li(p, p.nextTxt ? "Next: " + p.nextTxt : "")).join("") + '</ul>' : '<p class="hint">At the top band on every strand.</p>') + '</div></div></div>';
    }
  }

  else if(ui.anScope === "class"){
    const cs = classesOf();
    if(!cs.length){ P.innerHTML = card("Analytics", "", '<div class="tr-row">' + scope + '</div>' + empty("No classes", "Give tasks a class to look at one.")); return; }
    if(!cs.some(c => c.key === ui.anCls)) ui.anCls = cs.some(c => c.key === ui.cls) ? ui.cls : cs[0].key;
    const c = cs.find(x => x.key === ui.anCls);
    pick = '<label class="field tr-pick"><span>Class</span><select data-f="an-cls">' + cs.map(x => '<option value="' + esc(x.key) + '"' + (x.key === ui.anCls ? " selected" : "") + '>' + esc(clsLabel(x)) + '</option>').join("") + '</select></label>';
    const ts = clsTasks(ui.anCls), ids = idsIn(ts);
    const now = snapshot(ids, ts), first = snapshot(ids, [ts[0]]);
    const prev = ts.length > 1 ? snapshot(ids, ts.slice(0, -1)) : null;
    const studs = ids.map(stuById).filter(Boolean);
    const ents = Array.from(new Set(studs.map(entryOf).filter(Boolean))).sort();
    title = "Class " + esc(clsLabel(c));
    sub = plural(studs.length, "student") + (ents.length ? " · started Year 7 in " + esc(ents.join(", ")) : "") + " · " + plural(ts.length, "task");
    const per = ts.map(t => snapshot(idsIn([t]), [t]));
    const sup = studs.filter(s => flagsOf(s).includes("support")).length, ext = studs.filter(s => flagsOf(s).includes("extension")).length;
    const since = ts.length > 1 && now.avg != null && first.avg != null ? now.avg - first.avg : null;
    body = tiles([
        ["Class level", fmtL(now.avg), "average, latest band on each strand"],
        ["At standard", pct(now.std), "of student-strand results"],
        ["Since first task", since != null ? '<span class="tr-delta' + dCls(since) + '">' + signed(since) + '</span>' : "–", ts.length > 1 ? esc(ts[0].title) : "one task so far"],
        ["Students", studs.length, plural(ts.length, "task")],
        ["Flagged", sup + " S · " + ext + " E", "support · extension notes"]])
      + '<div class="tr-an-sec"><h3>Over time</h3><p class="an-sub">The class average on each task; hover a point for the share at standard.</p>'
      + lineChart(ts.map(t => ({label: t.title, sub: t.date || ""})), [{name: c.cls, vals: per.map(p => p.avg), tips: per.map(p => pct(p.std) + " at standard, " + plural(p.n, "student"))}], "Class average band per task") + '</div>'
      + '<div class="tr-an-sec"><h3>Strands</h3><p class="an-sub">Each student\'s latest band on each strand across this class\'s tasks.</p>' + strandTable(now, prev, prev ? ts[ts.length - 2].title : "") + '</div>'
      + '<div class="tr-an-sec"><h3>Students</h3>' + movers(first, now, ts[0].title) + '</div>';
  }

  else{
    const intakes = Array.from(new Set(rec.students.map(entryOf).filter(Boolean))).sort();
    const levels = Array.from(new Set(rec.tasks.map(t => t.level).filter(Boolean))).sort((a, b) => (parseFloat(a) || 0) - (parseFloat(b) || 0));
    if(!intakes.length) ui.anMode = "level";
    if(!levels.length){ P.innerHTML = card("Analytics", "", '<div class="tr-row">' + scope + '</div>' + empty("No year levels set", "Give each task a year level to look at cohorts.")); return; }
    pick = '<label class="field tr-pick"><span>Cohort</span><select data-f="an-mode">'
      + (intakes.length ? '<option value="intake"' + (ui.anMode === "intake" ? " selected" : "") + '>An intake, as it moves up</option>' : '')
      + '<option value="level"' + (ui.anMode === "level" ? " selected" : "") + '>A year level, year on year</option></select></label>';
    const steps = [], snaps = [];
    let comp;
    if(ui.anMode === "intake"){
      if(!intakes.includes(ui.anIntake)) ui.anIntake = intakes[intakes.length - 1];
      pick += '<label class="field tr-pick"><span>Started Year 7 in</span><select data-f="an-intake">' + intakes.map(y => '<option value="' + y + '"' + (y === ui.anIntake ? " selected" : "") + '>' + y + '</option>').join("") + '</select></label>';
      const ids = rec.students.filter(s => entryOf(s) === ui.anIntake).map(s => s.id);
      const ts = tasksSorted().filter(t => levelNum(t.level) && Object.keys(rec.results[t.id] || {}).some(id => ids.includes(id)));
      Array.from(new Set(ts.map(t => levelNum(t.level)))).sort((a, b) => a - b).forEach(l => {
        const lt = ts.filter(t => levelNum(t.level) === l);
        steps.push({label: "Year " + l, sub: Array.from(new Set(lt.map(t => t.year))).join("/")});
        snaps.push(snapshot(ids, lt));
      });
      title = "The " + ui.anIntake + " intake";
      sub = plural(ids.length, "student") + " who started Year 7 in " + ui.anIntake + ", year level by year level";
      comp = "year level";
    }else{
      if(!levels.includes(ui.anLvl)) ui.anLvl = levels[levels.length - 1];
      pick += '<label class="field tr-pick"><span>Year level</span><select data-f="an-lvl">' + levels.map(l => '<option value="' + esc(l) + '"' + (l === ui.anLvl ? " selected" : "") + '>Year ' + esc(l) + '</option>').join("") + '</select></label>';
      const ts = tasksSorted().filter(t => t.level === ui.anLvl), n = levelNum(ui.anLvl);
      Array.from(new Set(ts.map(t => t.year).filter(Boolean))).sort().forEach(y => {
        const yt = ts.filter(t => t.year === y);
        steps.push({label: String(y), sub: n ? "Year 7 in " + (y - (n - 7)) : ""});
        snaps.push(snapshot(idsIn(yt), yt));
      });
      title = "Year " + esc(ui.anLvl) + ", year on year";
      sub = "Each year's Year " + esc(ui.anLvl) + " students";
      comp = "year";
    }
    if(!snaps.length) body = empty("Nothing to show", "No results for this cohort yet.");
    else{
      const now = snaps[snaps.length - 1], prev = snaps.length > 1 ? snaps[snaps.length - 2] : null;
      const ch = prev && now.avg != null && prev.avg != null ? now.avg - prev.avg : null;
      body = tiles([
          ["Students", now.n, "in " + esc(steps[steps.length - 1].label)],
          ["Level", fmtL(now.avg), "average, latest band on each strand"],
          ["At standard", pct(now.std), "of student-strand results"],
          ["Change", ch != null ? '<span class="tr-delta' + dCls(ch) + '">' + signed(ch) + '</span>' : "–", prev ? "since " + esc(steps[steps.length - 2].label) : "only one " + comp + " so far"]])
        + '<div class="tr-an-sec"><h3>' + (ui.anMode === "intake" ? "As they move up" : "Year on year") + '</h3><p class="an-sub">Average curriculum level in each ' + comp + '; hover a point for the share at standard.</p>'
        + lineChart(steps, [{name: ui.anMode === "intake" ? ui.anIntake + " intake" : "Year " + ui.anLvl, vals: snaps.map(x => x.avg), tips: snaps.map(x => pct(x.std) + " at standard, " + plural(x.n, "student"))}], "Average band by " + comp) + '</div>'
        + '<div class="tr-an-sec"><h3>Strands in ' + esc(steps[steps.length - 1].label) + '</h3>' + strandTable(now, prev, prev ? steps[steps.length - 2].label : "") + '</div>'
        + (ui.anMode === "intake" ? '<div class="tr-an-sec"><h3>Students</h3>' + movers(snaps[0], now, steps[0].label) + '</div>'
           : '<p class="hint">Year on year compares different students: a change says how this year\'s group went on these strands, not that anyone improved.</p>');
    }
  }
  P.innerHTML = card(title || "Analytics", sub, '<div class="tr-row">' + scope + pick + '</div>' + body);
}

/* ----------------------------------------------------------- Handover */
function renderHandover(){
  const cs = classesOf();
  if(!cs.length){ $("#p-handover").innerHTML = card("Handover", "", NO_RECORD()); return; }
  if(!cs.some(c => c.key === ui.ho)) ui.ho = cs[0].key;
  const studs = clsStudents(ui.ho);
  const c = cs.find(x => x.key === ui.ho);
  const pick = '<label class="field tr-pick"><span>Class</span><select data-f="ho">' + cs.map(x => '<option value="' + esc(x.key) + '"' + (x.key === ui.ho ? " selected" : "") + '>' + esc(clsLabel(x)) + '</option>').join("") + '</select></label>'
    + '<label class="tr-check"><input type="checkbox" data-f="ho-notes"' + (ui.hoNotes ? " checked" : "") + '> Include notes</label>';
  const sheets = studs.map(s => {
    const ts = tasksSorted().filter(t => (rec.results[t.id] || {})[s.id]);
    const rows = strandRows(ts).map(r => ({r, l: latest(s.id, r.key, ts)})).filter(x => x.l);
    const notes = ui.hoNotes ? s.notes.slice().sort((a, b) => (a.date || "").localeCompare(b.date || "")) : [];
    return '<article class="tr-sheet"><header class="tr-sheet-h"><div><div class="t-eyebrow">Handover · ' + esc(rec.title || "student record") + '</div><h2>' + esc(s.name) + '</h2></div>'
      + '<div class="who">' + (s.code ? esc(s.code) + '<br>' : '') + (entryOf(s) ? esc(entryText(s)) + '<br>' : '') + esc(stuClasses(s.id).join(" → ")) + '</div></header>'
      + (rows.length ? '<table class="tr-ho"><thead><tr><th>Strand</th><th>Latest level</th><th>What that band shows</th><th>Next step</th><th>From</th></tr></thead><tbody>'
        + rows.map(({r, l}) => {
            const sd = l.strand;
            const d = l.band > 0 ? sd.bands[l.band - 1] : "";
            const nx = l.band === 0 ? sd.start : (l.band <= sd.next.length ? sd.next[l.band - 1] : "");
            return '<tr><td class="lab">' + esc(r.name) + (r.code ? '<small>' + esc(r.code) + '</small>' : '') + '</td>'
              + '<td class="tr-b">' + chipOf(l) + ' <span>' + esc(bandLabel(l.task, l.band)) + '</span>' + trend(l) + '</td>'
              + '<td>' + (d ? esc(d) : '<span class="hint">—</span>') + '</td><td>' + esc(fillTheir(nx)) + '</td>'
              + '<td class="tr-from">' + esc(l.task.title) + '<small>' + esc((l.task.cls ? l.task.cls + " · " : "") + (l.task.date || "")) + '</small></td></tr>';
          }).join("") + '</tbody></table>' : '<p class="hint">No results recorded.</p>')
      + (notes.length ? '<div class="tr-ho-notes"><h3>Notes</h3><ul>' + notes.map(n => '<li><span class="tr-kind ' + esc(n.kind) + '">' + esc(KINDS[n.kind]) + '</span> <span class="tr-date">' + esc(n.date) + '</span> ' + esc(n.text) + (taskById(n.task) ? ' <small>(' + esc(taskById(n.task).title) + ')</small>' : '') + '</li>').join("") + '</ul></div>' : '')
      + '</article>';
  }).join("");
  $("#p-handover").innerHTML = card("Handover · " + esc(clsLabel(c)), "For whoever teaches these students next: one page each, with every strand's latest band, what it shows and the next step. Or pass on the record itself.",
    '<div class="tr-row">' + pick + '</div>',
    `<button class="btn small" data-act="print">Print summaries</button>
     <button class="btn ghost small" data-act="ho-file">Record file for these students</button>
     <button class="btn ghost small" data-act="ho-csv">Spreadsheet (CSV)</button>`)
    + '<div class="tr-sheets">' + (sheets || empty("No students", "Nobody in this class has results.")) + '</div>';
}
function handoverRecord(key){
  const ids = new Set(clsStudents(key).map(s => s.id));
  const out = blankRecord();
  const c = classesOf().find(x => x.key === key);
  out.title = (rec.title ? rec.title + " — " : "") + "handover " + clsLabel(c);
  out.students = rec.students.filter(s => ids.has(s.id)).map(s => JSON.parse(JSON.stringify(s)));
  rec.tasks.forEach(t => {
    const r = rec.results[t.id] || {};
    const mine = Object.keys(r).filter(id => ids.has(id));
    if(!mine.length) return;
    out.tasks.push(JSON.parse(JSON.stringify(t)));
    out.results[t.id] = {}; mine.forEach(id => out.results[t.id][id] = Object.assign({}, r[id]));
  });
  return out;
}
function handoverCSV(key){
  const studs = clsStudents(key);
  const rows = strandRows(rec.tasks.filter(t => studs.some(s => (rec.results[t.id] || {})[s.id])));
  const cell = v => { const s = str(v); return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; };
  const lines = [["Student", "Code", "Started Year 7"].concat(rows.map(r => (r.code ? r.code + " " : "") + r.name)).concat(["Notes"]).map(cell).join(",")];
  studs.forEach(s => lines.push([s.name, s.code, entryOf(s) || ""].concat(rows.map(r => { const l = latest(s.id, r.key); return l ? (valOf(l) != null ? fmtL(valOf(l)) : l.band) : ""; }))
    .concat([s.notes.map(n => KINDS[n.kind] + (n.text ? ": " + n.text : "")).join("; ")]).map(cell).join(",")));
  return lines.join("\n");
}

/* --------------------------------------------------------------- wiring */
function renderMeta(){
  const m = $("#trMeta"); if(!m) return;
  m.innerHTML = (rec.title ? '<strong>' + esc(rec.title) + '</strong><br>' : '')
    + plural(rec.students.length, "student") + " · " + plural(rec.tasks.length, "task")
    + (rec.students.length || rec.tasks.length ? '<br>' + (unsaved ? '<span class="tr-unsaved">Changes not yet saved to a file</span>'
      : (fileHandle ? "Saved to " + esc(fileHandle.name) : rec.saved ? "Saved " + esc(rec.saved.slice(0, 10)) : "")) : "");
  const p = $("#trPend"); if(p) p.textContent = pending.length ? String(pending.length) : "";
}
const RENDER = {record: renderRecord, "import": renderImport, student: renderStudent, "class": renderClass, cohort: renderCohort, analytics: renderAnalytics, handover: renderHandover};
function renderAll(){ markUnsaved(); renderMeta(); (RENDER[ui.tab] || renderRecord)(); }
function showTab(t){
  ui.tab = RENDER[t] ? t : "record";
  $$(".tab").forEach(b => b.setAttribute("aria-selected", String(b.dataset.panel === ui.tab)));
  $$(".panel").forEach(p => p.classList.toggle("on", p.id === "p-" + ui.tab));
  renderAll();
}
const pendById = id => pending.find(p => p.id === id);

function onClick(e){
  const tab = e.target.closest(".tab");
  if(tab){ showTab(tab.dataset.panel); return; }
  const b = e.target.closest("[data-act]");
  if(!b || b.disabled) return;
  const a = b.dataset.act, id = b.dataset.id;
  const s = stuById(ui.stu);
  switch(a){
    case "tab": showTab(b.dataset.tab); break;
    case "save": saveRecord(false); break;
    case "saveas": saveRecord(true); break;
    case "open": openRecord(); break;
    case "close": closeRecord(); break;
    case "add": $("#trAddIn").click(); break;
    case "commit": {
      const p = pendById(b.dataset.p); if(!p || importProblems(p).length) return;
      const r = commitImport(p);
      pending = pending.filter(x => x !== p);
      /* the next class may match students just added */
      pending.forEach(rematch);
      toast((r.replacing ? "Replaced " : "Added ") + r.task.title + (r.task.cls ? " · " + r.task.cls : "") + ": " + plural(r.added, "student") + (r.made ? ", " + r.made + " new" : ""));
      renderAll(); break;
    }
    case "drop": pending = pending.filter(x => x.id !== b.dataset.p); renderAll(); break;
    case "del-task": {
      const t = taskById(id); if(!t) return;
      if(!confirm("Remove " + t.title + (t.cls ? " · " + t.cls : "") + " and its results from the record?")) return;
      rec.tasks = rec.tasks.filter(x => x !== t); delete rec.results[t.id];
      rec.students.forEach(st => st.notes.forEach(n => { if(n.task === t.id) n.task = ""; }));
      changed(); renderAll(); break;
    }
    case "stu": case "stu-go": ui.stu = id; if(a === "stu-go") showTab("student"); else renderAll(); break;
    case "del-alias": if(s){ s.aliases.splice(+b.dataset.i, 1); changed(); renderAll(); } break;
    case "add-note": {
      if(!s) return;
      const text = $("#ntText").value.trim(), kind = $("#ntKind").value;
      if(!text && kind !== "absent"){ toast("Write the note first"); return; }
      s.notes.push({id: newId("n"), date: $("#ntDate").value || today(), kind: KINDS[kind] ? kind : "note", text, task: $("#ntTask").value});
      changed(); renderAll(); toast("Note added"); break;
    }
    case "del-note": if(s){ s.notes = s.notes.filter(n => n.id !== id); changed(); renderAll(); } break;
    case "merge-stu": {
      const to = $("#mgTarget").value; if(!s || !to) { toast("Choose who to merge into"); return; }
      const into = stuById(to);
      if(!confirm("Merge " + s.name + " into " + into.name + "? " + s.name + "'s results and notes move to " + into.name + ".")) return;
      const kept = mergeStudents(s.id, to); ui.stu = to; changed(); renderAll();
      toast("Merged" + (kept ? " — " + plural(kept, "task") + " had results for both; " + into.name + "'s were kept" : "")); break;
    }
    case "del-stu": {
      if(!s || !confirm("Delete " + s.name + " and all their results and notes from the record?")) return;
      Object.keys(rec.results).forEach(t => delete rec.results[t][s.id]);
      rec.students = rec.students.filter(x => x !== s); ui.stu = null; changed(); renderAll(); break;
    }
    case "an-stu": ui.anScope = "student"; ui.anStu = id; renderAll(); window.scrollTo(0, 0); break;
    case "sort": ui.clsSort = b.dataset.k; renderAll(); break;
    case "print": window.print(); break;
    case "ho-file": { const r = handoverRecord(ui.ho); download(slug(r.title) + "-student-record.json", JSON.stringify(r, null, 1)); toast("Saved — the next teacher opens it here, or merges it into theirs"); break; }
    case "ho-csv": { const c = classesOf().find(x => x.key === ui.ho); download(slug("handover " + clsLabel(c)) + ".csv", handoverCSV(ui.ho), "text/csv;charset=utf-8"); break; }
  }
}
function onField(e){
  const el = e.target, f = el.dataset && el.dataset.f;
  if(!f) return;
  const live = e.type === "input";
  switch(f){
    case "rec-title": rec.title = el.value; changed(); renderMeta(); break;
    case "find": if(live){ ui.find = el.value; const pos = el.selectionStart; renderStudent(); const n = $('[data-f="find"]'); n.focus(); try{ n.setSelectionRange(pos, pos); }catch(x){} } break;
    case "pf": {
      const p = pendById(el.dataset.p); if(!p) return;
      p.fields[el.dataset.k] = el.dataset.k === "year" ? (parseInt(el.value, 10) || "") : el.value.trim();
      if(!live) renderImport();
      break;
    }
    case "choice": if(!live){ const p = pendById(el.dataset.p); if(p){ p.students[+el.dataset.i].choice = el.value; renderImport(); } } break;
    case "stu-name": if(!live){ const s = stuById(ui.stu); if(s && el.value.trim()){ s.name = el.value.trim(); changed(); renderAll(); } } break;
    case "stu-code": if(!live){ const s = stuById(ui.stu); if(s){
      const c = el.value.trim(), other = c && rec.students.find(x => x !== s && normCode(x.code) === normCode(c));
      if(other){ toast(other.name + " already has that code"); el.value = s.code; return; }
      s.code = c; changed(); renderAll(); } } break;
    case "cls": if(!live){ ui.cls = el.value; ui.clsSort = "name"; renderAll(); } break;
    case "lvl": if(!live){ ui.lvl = el.value; renderAll(); } break;
    case "an-scope": if(!live){ ui.anScope = el.value; renderAll(); } break;
    case "an-stu": if(!live){ ui.anStu = el.value; renderAll(); } break;
    case "an-cls": if(!live){ ui.anCls = el.value; renderAll(); } break;
    case "an-mode": if(!live){ ui.anMode = el.value; renderAll(); } break;
    case "an-lvl": if(!live){ ui.anLvl = el.value; renderAll(); } break;
    case "an-intake": if(!live){ ui.anIntake = parseInt(el.value, 10) || null; renderAll(); } break;
    case "coh-mode": if(!live){ ui.cohMode = el.value; renderAll(); } break;
    case "intake": if(!live){ ui.intake = parseInt(el.value, 10) || null; renderAll(); } break;
    case "stu-entry": if(!live){ const s = stuById(ui.stu); if(s){
      const v = parseInt(el.value, 10);
      s.entry = v >= 1990 && v <= 2100 && v !== derivedEntry(s.id) ? v : null;
      changed(); renderAll(); } } break;
    case "ho": if(!live){ ui.ho = el.value; renderAll(); } break;
    case "ho-notes": if(!live){ ui.hoNotes = el.checked; renderAll(); } break;
  }
}

function boot(){
  const app = document.getElementById("tracker-app");
  if(!app) return;
  if(typeof window.classBands !== "function"){
    app.innerHTML = empty("The rubric engine did not load", "This page needs assets/js/rubric.js.");
    return;
  }
  app.innerHTML = shellHTML();
  document.addEventListener("click", onClick);
  document.addEventListener("input", onField);
  document.addEventListener("change", onField);
  document.addEventListener("keydown", e => {
    if((e.key === "Enter" || e.key === " ") && e.target.id === "trDrop"){ e.preventDefault(); $("#trAddIn").click(); }
  });
  $("#trOpenIn").addEventListener("change", e => {
    const f = e.target.files[0]; e.target.value = "";
    if(f) f.text().then(t => openRecordText(t, f.name, null));
  });
  $("#trAddIn").addEventListener("change", e => { const fs = e.target.files; readFiles(fs).then(() => { e.target.value = ""; }); });
  app.addEventListener("dragover", e => { if(e.target.closest("#trDrop")){ e.preventDefault(); e.target.closest("#trDrop").classList.add("over"); } });
  app.addEventListener("dragleave", e => { const d = e.target.closest("#trDrop"); if(d) d.classList.remove("over"); });
  app.addEventListener("drop", e => { if(e.target.closest("#trDrop")){ e.preventDefault(); readFiles(e.dataTransfer.files); } });
  restoreLocal();
  showTab(rec.tasks.length ? "class" : "record");
  document.dispatchEvent(new CustomEvent("tracker:ready"));
}

/* for tools/test-student-tracker.js */
window.StudentTracker = {
  get record(){ return rec; }, set record(r){ rec = r; },
  get pending(){ return pending; },
  normName, nameScore, matchOne, readSave, commitImport, importProblems, cleanRecord, mergeRecord,
  mergeStudents, latest, history, strandRows, handoverRecord, handoverCSV, readFiles, showTab, renderAll,
  blankRecord, rematch, recordTitle, derivedEntry, entryOf, snapshot, ui
};
if(document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
