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
const ui = {tab: "record", stu: null, find: "", cls: "", clsSort: "name", lvl: "", ho: "", hoNotes: true};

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
      when: str(t.when), year: Number(t.year) || null, level: str(t.level), cls: str(t.cls), teacher: str(t.teacher),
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
function chip(b, title){
  return Number.isInteger(b)
    ? '<span class="chip b' + b + '"' + (title ? ' title="' + esc(title) + '"' : '') + '>' + b + '</span>'
    : '<span class="chip bnil" title="Not assessed">–</span>';
}
function trend(l){
  if(!l || !l.prev) return "";
  const d = l.band - l.prev.band;
  const t = "Was " + l.prev.band + " in " + l.prev.task.title + (l.prev.task.date ? " (" + l.prev.task.date + ")" : "");
  return d > 0 ? '<span class="tr-trend up" title="' + esc(t) + '">▲' + d + '</span>'
       : d < 0 ? '<span class="tr-trend down" title="' + esc(t) + '">▼' + (-d) + '</span>'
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
    date: f.date, when: f.when, year: Number(f.year) || null, level: str(f.level), cls: f.cls, teacher: f.teacher,
    source: p.file, band0: p.band0, bandLabels: p.bandLabels,
    strands: R.strands.map(s => ({id: s.id, key: strandKey(R, s), name: s.name, code: str(s.code),
      maxBand: s.maxBand || 4, bands: s.bands.map(b => str(b.d)), next: (s.next || []).map(str), start: str(s.start)}))});
  rec.results[t.id] = {};
  let added = 0, made = 0;
  p.students.forEach(s => {
    if(s.choice === "skip" || !s.any) return;
    let st;
    if(s.choice === "new"){
      st = {id: newId("s"), name: s.name, code: s.code, aliases: [], notes: []};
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
  if(!rec.title) rec.title = (f.level ? "Year " + f.level + " " : "") + (R.context || R.eyebrow || "student record");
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
      [o.name].concat(o.aliases).forEach(a => { if(normName(a) !== normName(st.name) && !st.aliases.some(x => normName(x) === normName(a))) st.aliases.push(a); });
      o.notes.forEach(n => { if(!st.notes.some(x => x.id === n.id)) st.notes.push(Object.assign({}, n)); });
    }else{
      st = {id: rec.students.some(x => x.id === o.id) ? newId("s") : o.id, name: o.name, code: o.code,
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
      + p.rubric.strands.map(sd => chip(s.bands[sd.id], sd.name)).join("") + '</td></tr>').join("");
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
    <div class="stulist" id="trStuList">${list.map(s => '<button data-act="stu" data-id="' + esc(s.id) + '" aria-pressed="' + (s.id === ui.stu) + '">' + esc(s.name) + flagHTML(s) + (s.code ? '<small>' + esc(s.code) + '</small>' : '') + '</button>').join("") || '<p class="hint">No match.</p>'}</div></div>`;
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
                return '<td class="n">' + chip(b, Number.isInteger(b) ? bandLabel(t, b) + " of " + sd.maxBand : "") + '</td>';
              }).join("")
            + '<td class="n tr-latest">' + (l ? chip(l.band, bandLabel(l.task, l.band)) + trend(l) : "") + '</td></tr>';
        }).join("") + '</tbody></table></div>'
      + '<p class="hint">Rows are strands. A library strand is the same skill in the same words whatever the task, so its row runs across every task that used it.</p>';
  }
  const absTasks = tasksSorted();
  const notes = (s.notes || []).slice().sort((a, b) => (b.date || "").localeCompare(a.date || ""));
  const others = rec.students.filter(x => x.id !== s.id).sort((a, b) => a.name.localeCompare(b.name));
  return card(esc(s.name) + flagHTML(s), esc(stuClasses(s.id).join(" → ") || "No classes recorded"),
      `<div class="grid3">
        <label class="field"><span>Name</span><input data-f="stu-name" value="${esc(s.name)}"></label>
        <label class="field"><span>School code</span><input data-f="stu-code" value="${esc(s.code)}" placeholder="ABC0001"></label>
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
            return '<td class="n' + (old ? ' tr-old' : '') + '">' + chip(l.band, bandLabel(l.task, l.band) + " — " + l.task.title + (l.task.cls ? " · " + l.task.cls : "") + (l.task.date ? " · " + l.task.date : "")) + trend(l) + '</td>';
          }).join("") + '</tr>').join("")
    + '</tbody><tfoot><tr><td class="lab">Class spread</td>' + rows.map(r => '<td>' + colStack(r) + '</td>').join("") + '</tr></tfoot></table></div>';
  const t0 = ts[ts.length - 1];
  const key = '<div class="an-legend">' + [0, 1, 2, 3, 4].map(b => '<span>' + chip(b) + esc(bandLabel(t0, b)) + '</span>').join("")
    + '<span><span class="tr-old-key"></span>from an earlier task than this class\'s</span><span><span class="tr-flag support">S</span>support note</span><span><span class="tr-flag extension">E</span>extension note</span></div>';
  $("#p-class").innerHTML = card("Class · latest band on each strand", plural(studs.length, "student") + " · " + plural(ts.length, "task") + ": " + esc(ts.map(t => t.title).join(", ")),
    '<div class="tr-row">' + pick + '</div>' + key + table
    + '<p class="hint">Each cell is the student\'s most recent band on that strand, from any task in the record. Click a strand to sort by it; ▲▼ compare with the band before.</p>');
}

/* ------------------------------------------------------------- Cohort */
function renderCohort(){
  const levels = Array.from(new Set(rec.tasks.map(t => t.level).filter(Boolean))).sort((a, b) => (parseFloat(a) || 0) - (parseFloat(b) || 0));
  if(!levels.length){ $("#p-cohort").innerHTML = card("Cohort", "", rec.tasks.length ? empty("No year levels set", "Give each task a year level (Record → Add results) to compare cohorts.") : NO_RECORD()); return; }
  if(!levels.includes(ui.lvl)) ui.lvl = levels[levels.length - 1];
  const ts = tasksSorted().filter(t => t.level === ui.lvl);
  const years = Array.from(new Set(ts.map(t => t.year).filter(Boolean))).sort();
  const rows = strandRows(ts);
  const pick = '<label class="field tr-pick"><span>Year level</span><select data-f="lvl">' + levels.map(l => '<option value="' + esc(l) + '"' + (l === ui.lvl ? " selected" : "") + '>Year ' + esc(l) + '</option>').join("") + '</select></label>';
  let body = '<div class="tr-wrap"><table class="an-t tr-cohort"><thead><tr><th>Strand</th>' + years.map(y => '<th>' + esc(y) + '</th>').join("") + '</tr></thead><tbody>';
  rows.forEach(r => {
    body += '<tr><td class="lab">' + esc(r.name) + (r.code ? '<small>' + esc(r.code) + '</small>' : '') + '</td>';
    years.forEach(y => {
      const yt = ts.filter(t => t.year === y && t.strands.some(s => s.key === r.key));
      const ids = new Set(); yt.forEach(t => Object.keys(rec.results[t.id] || {}).forEach(id => ids.add(id)));
      const n = [0, 0, 0, 0, 0]; let tot = 0, sum = 0;
      ids.forEach(id => { const l = latest(id, r.key, yt); if(l){ n[l.band]++; tot++; sum += l.band; } });
      body += '<td>' + (tot ? '<div class="an-stack">' + n.map((c, b) => c ? '<span class="seg c' + b + '" style="flex:' + c + '" title="' + c + ' of ' + tot + ' at band ' + b + '">' + c + '</span>' : '').join("") + '</div>'
        + '<small class="tr-mean">' + tot + ' students · mean ' + (sum / tot).toFixed(1) + ' / ' + r.maxBand + ' · ' + plural(yt.length, "task") + '</small>' : '<span class="hint">Not assessed</span>') + '</td>';
    });
    body += '</tr>';
  });
  body += '</tbody></table></div>';
  const key = '<div class="an-legend">' + [0, 1, 2, 3, 4].map(b => '<span><i class="c' + b + '"></i>Band ' + b + '</span>').join("") + '</div>';
  $("#p-cohort").innerHTML = card("Cohort · year on year", "Each year's Year " + esc(ui.lvl) + " students on the same strands: each student counted once, at their latest band that year.",
    '<div class="tr-row">' + pick + '</div>' + key + body
    + '<p class="hint">Compare like with like: a library strand describes the same skill in every task, but two different tasks can still pitch it differently. A rubric strand (not from a library) only lines up when the same rubric was used both years.</p>');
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
      + '<div class="who">' + (s.code ? esc(s.code) + '<br>' : '') + esc(stuClasses(s.id).join(" → ")) + '</div></header>'
      + (rows.length ? '<table class="tr-ho"><thead><tr><th>Strand</th><th>Latest band</th><th>What that band shows</th><th>Next step</th><th>From</th></tr></thead><tbody>'
        + rows.map(({r, l}) => {
            const sd = l.strand;
            const d = l.band > 0 ? sd.bands[l.band - 1] : "";
            const nx = l.band === 0 ? sd.start : (l.band <= sd.next.length ? sd.next[l.band - 1] : "");
            return '<tr><td class="lab">' + esc(r.name) + (r.code ? '<small>' + esc(r.code) + '</small>' : '') + '</td>'
              + '<td class="tr-b">' + chip(l.band) + ' <span>' + esc(bandLabel(l.task, l.band)) + '</span>' + trend(l) + '</td>'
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
  const lines = [["Student", "Code"].concat(rows.map(r => (r.code ? r.code + " " : "") + r.name)).concat(["Notes"]).map(cell).join(",")];
  studs.forEach(s => lines.push([s.name, s.code].concat(rows.map(r => { const l = latest(s.id, r.key); return l ? l.band : ""; }))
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
const RENDER = {record: renderRecord, "import": renderImport, student: renderStudent, "class": renderClass, cohort: renderCohort, handover: renderHandover};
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
  blankRecord, rematch, ui
};
if(document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
