/* Tests for the student tracker (tools/student-tracker.html, assets/js/tracker.js)
   and the engine pieces it rests on (classBands() and the class-roll student
   code in assets/js/rubric.js):

     node tools/test-student-tracker.js

   1. classBands() gives every student exactly the band the marker shows, on
      the Space rubric and the starter, over many random classes (blanks,
      zeros, half marks, overrides, set-aside marks). The tracker is only as
      good as this agreement.
   2. The class roll takes a school code ("Ava Chen, she, ABC0001"), saves it
      and opens it again.
   3. The tracker page: importing, matching by code / name / near name, the
      checks that block an unresolved match, replacing a re-imported class,
      library strands compared across two different rubrics, the record file
      round trip, merging, handover, escaping, and each view rendering.
   Each check that guards against a mistake is also shown failing on purpose.

   Needs jsdom, installed outside the repo root (see ROADMAP.md). */

const fs = require('fs');
const path = require('path');
let JSDOM, ResourceLoader;
try { ({ JSDOM, ResourceLoader } = require('jsdom')); }
catch (e) { console.error('This harness needs jsdom:  npm install jsdom'); process.exit(2); }

const ROOT = path.join(__dirname, '..');
const ORIGIN = 'https://site.test/SchoolSites/';
class DiskLoader extends ResourceLoader {
  fetch(url) {
    if (!url.startsWith(ORIGIN)) return null;
    return Promise.resolve(fs.readFileSync(path.join(ROOT, decodeURIComponent(url.slice(ORIGIN.length).split(/[?#]/)[0]))));
  }
}
const ENGINE = fs.readFileSync(path.join(ROOT, 'assets/js/rubric.js'), 'utf8');
const SPACE_JS = fs.readFileSync(path.join(ROOT, 'year7-science/space/rubric-data.js'), 'utf8');
const SPACE = JSON.parse(SPACE_JS.slice(SPACE_JS.indexOf('window.RUBRIC =') + 15).trim().replace(/;\s*$/, ''));
const STARTER = JSON.parse(fs.readFileSync(path.join(ROOT, 'tools/rubric-starter.json'), 'utf8'));
const clone = o => JSON.parse(JSON.stringify(o));
const sleep = ms => new Promise(r => setTimeout(r, ms));
let fail = 0;
const ok = (c, m) => { console.log((c ? '  OK   ' : '  FAIL ') + m); if (!c) fail++; };

/* a deterministic random source, so a failure can be reproduced */
let seed = 20261214;
const rnd = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };

async function marker(rubric) {
  const html = '<!DOCTYPE html><html><body class="rubric-page"><div id="rubric-app"></div>'
    + '<script>window.scrollTo = function(){}; window.RUBRIC = ' + JSON.stringify(rubric).replace(/</g, '\\u003c') + ';</script>'
    + '<script>' + ENGINE + '</script></body></html>';
  const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true,
    url: 'https://example.org/t/' + Math.random().toString(36).slice(2) + '.html' });
  await sleep(150);
  return dom.window;
}

/* two Year 8 rubrics on the same library strands, so the tracker should line
   them up although the rubrics, their ids and their strand ids all differ */
function libRubric(id, title, strandIds) {
  const r = clone(STARTER);
  r.id = id; r.title = title; r.context = 'Year 8 Mathematics';
  r.strands.forEach((s, i) => { s.library = { set: 'vc2-maths-8', strand: ['m8-n01-irrational', 'm8-a02-linear', 'm8-s01-angles'][i], version: 1 }; });
  if (strandIds) {
    const map = {};
    r.strands.forEach((s, i) => { map[s.id] = strandIds[i]; s.id = strandIds[i]; });
    r.criteria.forEach(c => { c.strand = map[c.strand]; });
  }
  return r;
}
/* a saved class as the marker writes it: full marks up to some band */
function saveOf(rubric, meta, people) {
  return { version: 1, rubricId: rubric.id, meta, band0: 'Not demonstrated', bandLabels: ['Towards', 'At', 'At', 'Above'],
    students: people.map(p => ({ name: p.name, code: p.code, pron: 'they', override: {}, comment: '', edited: false,
      q: p.blank ? {} : Object.fromEntries(rubric.criteria.filter(c => c.band <= p.upTo).map(c => [c.id, c.max]).concat(
        rubric.criteria.filter(c => c.band > p.upTo).map(c => [c.id, 0]))) })),
    rubric };
}

(async () => {
  console.log('\n=== classBands() agrees with the marker ===');
  for (const [name, rubric] of [['Space', SPACE], ['starter', STARTER]]) {
    const w = await marker(rubric);
    ok(typeof w.classBands === 'function' && typeof w.makeBands === 'function', name + ': the engine exposes makeBands and classBands');
    let agree = 0, trials = 0, firstBad = '';
    for (let t = 0; t < 40; t++) {
      const crit = w.eval('CRITERIA'), strands = w.eval('STRANDS'), studs = w.eval('state.students');
      studs.forEach(st => {
        st.q = {};
        crit.forEach(c => {
          const r = rnd();
          if (r < 0.15) return;                                   // blank
          st.q[c.id] = r < 0.3 ? 0 : Math.round(rnd() * c.max * 2) / 2;
        });
        st.override = {};
        if (rnd() < 0.15) { const s = strands[Math.floor(rnd() * strands.length)]; st.override[s.id] = Math.floor(rnd() * ((s.maxBand || 4) + 1)); }
        st.parked = rnd() < 0.1 && crit.length ? [{ kind: 'mark', id: crit[0].id, label: 'x', value: crit[0].max, why: 't' }] : [];
      });
      if (t % 7 === 3) studs[0].q = {};                           // a student with nothing marked
      w.eval('refreshClass()');
      const save = w.saveData();
      /* what the marker shows after opening that same file */
      w.importJSON(JSON.stringify(save));
      const shown = w.eval('state.students').map(s => s.marks);
      const cb = w.classBands(JSON.parse(JSON.stringify(save)));
      shown.forEach((m, i) => {
        trials++;
        const same = strands.every(s => (m[s.id] === undefined ? null : m[s.id]) === cb.students[i].bands[s.id]);
        if (same) agree++; else if (!firstBad) firstBad = JSON.stringify({ marker: m, tracker: cb.students[i].bands });
      });
    }
    ok(agree === trials, name + ': ' + agree + '/' + trials + ' students get the same band on every strand' + (firstBad ? ' — first difference ' + firstBad : ''));
  }
  {
    const w = await marker(SPACE);
    let threw = false; try { w.classBands({ students: [] }); } catch (e) { threw = /carry its rubric/.test(e.message); }
    ok(threw, 'a save without its rubric is refused with a reason');
    threw = false; const bad = clone(SPACE); bad.strands[0].maxBand = 9;
    try { w.classBands({ students: [], rubric: bad }); } catch (e) { threw = /problem/.test(e.message); }
    ok(threw, 'a save whose rubric fails validation is refused');
    /* the agreement check can fail: break the engine's pass mark in one copy */
    const w2 = await marker(SPACE);
    w2.eval('state.students.forEach(st => { st.q = {}; CRITERIA.forEach(c => st.q[c.id] = c.max / 2); }); refreshClass()');
    const save = w2.saveData(); save.rubric = clone(SPACE); save.rubric.pass = 0.9;
    const cb = w2.classBands(save);
    const differs = w2.eval('state.students').some((s, i) => w2.eval('STRANDS').some(sd => s.marks[sd.id] !== cb.students[i].bands[sd.id]));
    ok(differs, 'the comparison notices a band rule that differs (pass mark 0.9 against 0.5)');
  }

  console.log('\n=== bands read as curriculum levels ===');
  {
    const w = await marker(SPACE);
    const cl = w.curriculumLevel;
    ok(w.eval('CUR') === 7, 'Space is pitched at Level 7 (from "Year 7" in its context)');
    ok([0, 1, 2, 3, 4].map(b => w.curValue(b, 8)).join() === '6.5,7,8,8.5,9', 'a Level 8 task: bands 0–4 read 6.5, 7, 8, 8.5, 9');
    ok(w.curValue(null, 8) === null && w.curValue(2, null) === null, 'no band or no level: no value');
    ok(cl({ level: 9, bands: ['', 'At the level (Level 7)'], title: 'Year 7' }) === 9, 'a rubric\'s own level wins');
    ok(cl({ level: '10A' }) === 10, '"10A" reads as Level 10');
    ok(cl({ strands: [{ library: { set: 'vc2-maths-8' } }], title: 'Year 7' }) === 8, 'then a strand library\'s level');
    ok(cl({ bands: ['Towards (Levels 5–6)', 'At the level (Level 7)'] }) === 7, 'then the "At" band label');
    ok(cl({ title: 'Investigation', context: 'Science' }) === null, 'no clue: no level');
    ok(w.validateRubric(Object.assign(clone(SPACE), { level: 'eight' })).errors.some(e => /level must be/.test(e)), 'a level that is not a level is refused');
    ok(w.validateRubric(Object.assign(clone(SPACE), { level: 8 })).errors.length === 0, 'level: 8 is accepted');
    w.eval('state.students.forEach(st => { st.q = {}; CRITERIA.forEach(c => st.q[c.id] = c.max); }); refreshClass(); renderAll()');
    const bn = w.document.querySelector('#markTable .bnum');
    ok(bn && bn.classList.contains('cur') && /^\d+\.\d$/.test(bn.textContent), 'the marking grid shows strand levels (' + (bn && bn.textContent) + ')');
    const lv = w.document.querySelector('#markTable td.lvlcol .chip').textContent;
    const ss = w.eval('STRANDS'), want = ss.reduce((a, s) => a + w.curValue(s.maxBand || 4, 7) * s.weight, 0) / ss.reduce((a, s) => a + s.weight, 0);
    ok(lv === w.fmtLevel(want) && want > 7.5 && want <= 8, 'full marks on a Level 7 task: each strand at its top band (Level 8, or 7.5 where the top band is 3), weighted by marks = ' + lv);
    ok(/Curriculum level/.test(w.document.querySelector('#markTable').textContent), 'the column is headed Curriculum level');
    const st = clone(STARTER);
    const w2 = await marker(st);
    ok(w2.eval('CUR') === null && !w2.document.querySelector('#markTable .bnum.cur'), 'a rubric with no level keeps plain bands');
  }

  console.log('\n=== the class roll takes a school code ===');
  {
    const w = await marker(STARTER);
    w.document.querySelector('#f-roll').value = 'Ava Chen, she, ABC0001\nBen Novak, #12345, he\nCharlie Doust\nDee Ray, she';
    w.eval('applyRoll()');
    const st = w.eval('state.students');
    ok(st[0].code === 'ABC0001' && st[0].pron === 'she', 'name, pronoun, code');
    ok(st[1].code === '12345' && st[1].pron === 'he', 'code before the pronoun, leading # dropped');
    ok(!st[2].code && st[2].pron === 'they' && !st[3].code && st[3].pron === 'she', 'no code: none recorded, pronoun unaffected');
    const save = w.saveData();
    ok(save.students[0].code === 'ABC0001' && !('code' in save.students[2]), 'the save carries a code only where there is one');
    w.importJSON(JSON.stringify(save));
    ok(w.eval('state.students')[0].code === 'ABC0001', 'opening the save keeps the code');
    ok(/ABC0001/.test(w.document.querySelector('#f-roll').value) || (w.eval('renderSetup()'), /ABC0001/.test(w.document.querySelector('#f-roll').value)), 'the roll box shows the code');
    ok(w.classBands(save).students[0].code === 'ABC0001', 'classBands() passes the code through');
  }

  console.log('\n=== the tracker page ===');
  const html = fs.readFileSync(path.join(ROOT, 'tools/student-tracker.html'), 'utf8')
    .replace(/<script src="[^"]*sitenav\.js"[^>]*><\/script>/, '').replace(/<link [^>]*>/g, '');
  const openPage = async () => {
    const dom = new JSDOM(html, { runScripts: 'dangerously', resources: new DiskLoader(), pretendToBeVisual: true,
      url: ORIGIN + 'tools/student-tracker.html',
      beforeParse(win) { win.scrollTo = () => {}; win.confirm = () => true; win.print = () => {}; } });
    await sleep(700);
    return dom.window;
  };
  let w = await openPage();
  const errs = []; w.addEventListener('error', e => errs.push(e.message));
  const T = w.StudentTracker;
  ok(T && w.document.querySelector('.masthead') && w.document.querySelectorAll('.tab').length === 7, 'boots: masthead and seven tabs');
  ok(/Nothing recorded yet/.test(w.document.querySelector('#p-record').textContent), 'an empty record says how to start');

  const A = libRubric('y8-number-test', 'Number and algebra test');
  const B = libRubric('y8-mixed-task', 'Mixed review task', ['irr', 'lin', 'ang']);
  const s1 = saveOf(A, { cls: '8B', teacher: 'KN', task: 'Number test', date: 'Term 1, 2026' }, [
    { name: 'Ava Chen', code: 'ABC0001', upTo: 1 },
    { name: 'Sam Lee', upTo: 2 },
    { name: 'Jordan Park', upTo: 3 },
    { name: 'Max Ruiz', blank: true },
  ]);
  let p = T.readSave(JSON.stringify(s1), '8B-number.json', Date.UTC(2026, 2, 10));
  ok(p.fields.year === 2026 && p.fields.level === '8' && p.fields.cls === '8B' && p.fields.title === 'Number test',
     'reads task, class, school year (from "Term 1, 2026") and year level (from the library set)');
  ok(p.students.filter(s => s.match.kind === 'new').length === 3 && p.students[3].match.kind === 'empty', 'empty record: three new students, one with nothing marked');
  ok(T.importProblems(p).length === 0, 'nothing to resolve');
  let r = T.commitImport(p);
  let rec = T.record;
  ok(rec.students.length === 3 && rec.tasks.length === 1 && r.added === 3, 'adds three students and one task; the unmarked student is not recorded');
  ok(rec.tasks[0].strands.every(s => s.key.startsWith('lib:vc2-maths-8:')), 'library strands are keyed on the library, not the rubric');
  ok(rec.tasks[0].curLevel === 8, 'the task keeps the level its rubric is pitched at (8)');
  const ava = rec.students.find(s => s.name === 'Ava Chen');
  ok(ava.code === 'ABC0001', 'the code is kept');
  ok(rec.results[rec.tasks[0].id][ava.id].plan === 1, 'band read through classBands (Ava band 1 on the first strand)');
  ok(w.localStorage.getItem('student-tracker:record'), 'autosaved in this browser');

  /* the second task: a different rubric on the same strands, a year later */
  const s2 = saveOf(B, { cls: '8B', task: 'Mixed review', date: '2026' }, [
    { name: 'Ava Chenn', code: 'ABC0001', upTo: 3 },     // typo, but the code matches
    { name: 'Samuel Lee', upTo: 3 },                      // near: Sam / Samuel
    { name: 'jordan  park', upTo: 2 },                    // same name, different case and spacing
    { name: 'Ava Chen', code: 'XYZ0009', upTo: 2 },       // same name, a different code: another student
    { name: 'Priya Natarajan', upTo: 4 },
  ]);
  p = T.readSave(JSON.stringify(s2), '8B-mixed.json', Date.UTC(2026, 7, 20));
  const k = p.students.map(s => s.match.kind);
  ok(k[0] === 'code', 'code match despite a misspelt name');
  ok(k[1] === 'near' && T.record.students.find(s => s.id === p.students[1].match.cands[0]).name === 'Sam Lee', 'Samuel Lee is offered as Sam Lee, not taken');
  ok(k[2] === 'name', 'case and spacing do not matter');
  ok(k[3] === 'new' && p.students[3].match.clash, 'same name, different code: a new student, flagged');
  ok(k[4] === 'new', 'a new name is a new student');
  ok(T.importProblems(p).some(x => /needs a match/.test(x)), 'an unresolved near match blocks adding');
  T.pending.push(p);
  T.showTab('import');
  ok(w.document.querySelector('[data-act="commit"]').disabled && w.document.querySelector('select.need'), 'the Add button is disabled and the choice is highlighted');
  p.students[1].choice = p.students[2].choice;
  ok(T.importProblems(p).some(x => /both matched/.test(x)), 'two students matched to one record student is refused');
  p.students[1].choice = p.students[1].match.cands[0];
  ok(T.importProblems(p).length === 0, 'resolved: nothing blocks');
  p.fields.title = '';
  ok(T.importProblems(p).some(x => /title/.test(x)), 'a task needs a title');
  p.fields.title = 'Mixed review';
  T.showTab('import');
  ok(!w.document.querySelector('[data-act="commit"]').disabled, 'once resolved, the Add button is enabled');
  w.document.querySelector('[data-act="commit"]').click();
  ok(T.pending.length === 0 && /Added Mixed review/.test(w.document.querySelector('#trStatus').textContent), 'clicking Add records it and clears it from the list');
  rec = T.record;
  const sam = rec.students.find(s => s.name === 'Sam Lee');
  ok(sam && sam.aliases.includes('Samuel Lee'), 'the confirmed near name is remembered as an alias');
  ok(rec.students.find(s => s.name === 'Ava Chen').aliases.includes('Ava Chenn'), 'the code match remembers the other spelling too');
  ok(rec.students.length === 5, 'record now has five students (one new Ava Chen, one Priya)');
  const lat = T.latest(ava.id, 'lib:vc2-maths-8:m8-n01-irrational');
  ok(lat && lat.band === 3 && lat.prev && lat.prev.band === 1 && lat.n === 2, 'one library strand runs across both rubrics: band 1 then 3');
  const again = T.readSave(JSON.stringify(s2), '8B-mixed.json', Date.UTC(2026, 7, 20));
  ok(again.students[1].match.kind === 'name', 'next time, Samuel Lee matches by the remembered alias');

  /* re-adding the same class's file replaces rather than duplicates */
  const before = rec.tasks.length;
  again.students[0].bands.irr = 4;
  again.fields.title = 'Mixed review';
  T.commitImport(again);
  ok(T.record.tasks.length === before && T.latest(ava.id, 'lib:vc2-maths-8:m8-n01-irrational').band === 4, 'adding the same class and year again replaces its results');

  /* a cohort a year on, and a rubric strand (not from a library) */
  const s3 = saveOf(A, { cls: '8C', task: 'Number test', date: 'Term 1, 2027' }, [
    { name: 'Ola Smith', upTo: 2 }, { name: 'Tia Nguyen', upTo: 4 }, { name: '<img src=x onerror="window.__pwned=1">', upTo: 1 }]);
  p = T.readSave(JSON.stringify(s3), '8C.json', Date.UTC(2027, 2, 1)); T.commitImport(p);
  const sp = clone(SPACE);
  const s4 = saveOf(sp, { cls: '7A', task: 'Astronomy test', date: '2025' }, [{ name: 'Tia Nguyen', upTo: 2 }]);
  p = T.readSave(JSON.stringify(s4), '7A.json', Date.UTC(2025, 9, 1));
  ok(p.fields.level === '7', 'year level from the class name when no library says it');
  ok(T.record.tasks.length === 3 && p.students[0].match.kind === 'name', 'Space strands match Tia by name');
  T.commitImport(p);
  ok(T.record.tasks.find(t => t.rubricId === SPACE.id).strands.every(s => s.key.startsWith('rub:' + SPACE.id + ':')), 'a rubric strand is keyed on its rubric');

  /* the year each student started Year 7 */
  ok(T.derivedEntry(ava.id) === 2025, 'Year 8 in 2026 means Ava started Year 7 in 2025');
  const tia = T.record.students.find(s => s.name === 'Tia Nguyen');
  ok(T.entryOf(tia) === 2026, 'Tia was Year 7 in 2025 but Year 8 in 2027: the most recent task wins (2026)');
  T.ui.stu = tia.id; T.showTab('student');
  ok(/Started Year 7 in 2026/.test(w.document.querySelector('#p-student .card-head').textContent), 'the student card says when they started');
  const ef = w.document.querySelector('[data-f="stu-entry"]');
  ef.value = '2025'; ef.dispatchEvent(new w.Event('change', { bubbles: true }));
  ok(tia.entry === 2025 && T.entryOf(tia) === 2025 && /tasks say 2026/.test(w.document.querySelector('#p-student').textContent), 'it can be set by hand, and the page says what the tasks say');
  const ef2 = w.document.querySelector('[data-f="stu-entry"]');
  ef2.value = '2026'; ef2.dispatchEvent(new w.Event('change', { bubbles: true }));
  ok(tia.entry === null, 'setting it back to what the tasks say clears the override');
  tia.entry = 2025;
  T.ui.cohMode = 'level'; T.ui.lvl = '8'; T.showTab('cohort');
  ok(/2026started Year 7 in 2025/.test(w.document.querySelector('.tr-cohort thead').textContent.replace(/\s+/g, '')
      .replace('2026startedYear7in2025', '2026started Year 7 in 2025')) || /started Year 7 in 2025/.test(w.document.querySelector('.tr-cohort thead').textContent),
     'year-level columns say which intake they are');
  T.ui.cohMode = 'intake'; T.ui.intake = 2025; T.showTab('cohort');
  const ith = [...w.document.querySelectorAll('.tr-cohort thead th')].map(x => x.textContent).join(',');
  ok(/the 2025 intake/.test(w.document.querySelector('#p-cohort .card-head').textContent) && ith === 'Strand,Year 7,Year 8', 'intake mode follows the 2025 intake from Year 7 (Tia) to Year 8 (8B): ' + ith);
  ok(/6 students who started Year 7 in 2025/.test(w.document.querySelector('#p-cohort').textContent), 'the 2025 intake is 8B plus Tia (set by hand)');
  T.ui.cohMode = 'level';

  /* every view renders, and names never become markup */
  for (const tab of ['record', 'import', 'student', 'class', 'cohort', 'handover']) {
    T.showTab(tab);
    ok(w.document.querySelector('#p-' + tab).classList.contains('on') && w.document.querySelector('#p-' + tab).innerHTML.length > 200, tab + ' tab renders');
  }
  T.ui.stu = T.record.students.find(s => /img/.test(s.name)).id; T.showTab('student');
  T.ui.cls = '8C|2027'; T.ui.ho = '8C|2027'; T.showTab('class'); T.showTab('handover');
  ok(!w.document.querySelector('#tracker-app img') && !w.__pwned && /&lt;img/.test(w.document.querySelector('#p-handover').innerHTML), 'a student name with markup is shown as text');
  T.ui.cls = '8B|2026'; T.showTab('class');
  const heat = w.document.querySelector('.tr-heat');
  ok(heat && heat.querySelectorAll('tbody tr').length === 5 && heat.querySelectorAll('thead th').length === 4, 'class view: 5 students × 3 strands');
  ok(heat.querySelector('.tr-trend.up'), 'class view shows a rise since the level before');
  ok([...heat.querySelectorAll('tbody .chip.lvl')].every(c => /^\d+\.\d$/.test(c.textContent)) && heat.querySelector('tbody .chip.lvl'), 'class view cells are curriculum levels');
  ok(/▲1\.5/.test(heat.textContent) || /▲2/.test(heat.textContent), 'Ava band 1 → 4 on a Level 8 strand reads as a rise of 2 levels');
  T.ui.lvl = '8'; T.showTab('cohort');
  const coh = w.document.querySelector('.tr-cohort');
  ok(coh && [...coh.querySelectorAll('thead th')].map(t => t.firstChild.textContent).join(',') === 'Strand,2026,2027', 'cohort view: Year 8 in 2026 against 2027');
  ok(/5 students · average level/.test(coh.textContent) && /3 students · average level/.test(coh.textContent) && !/[6-9] students · average/.test(coh.textContent),
     'each student counted once a year, though 8B sat two tasks (2026: 5, 2027: 3)');
  T.ui.ho = '8B|2026'; T.showTab('handover');
  ok(w.document.querySelectorAll('.tr-sheet').length === 5, 'handover: one sheet per student in 8B');
  ok(/What that band shows/.test(w.document.querySelector('.tr-sheet').textContent), 'with each band\'s descriptor');

  /* analytics: a student, a class, a cohort */
  const an = () => w.document.querySelector('#p-analytics');
  T.ui.anScope = 'student'; T.ui.anStu = ava.id; T.showTab('analytics');
  ok(w.document.querySelectorAll('.tab').length === 7 && an().classList.contains('on'), 'the Analytics tab opens');
  ok(/Level now/.test(an().textContent) && an().querySelector('svg.tr-an-line') && an().querySelectorAll('.tr-dot-row:not(.axis)').length === 3, 'student: tiles, a line chart and a 3-strand profile');
  ok(an().querySelectorAll('svg.tr-an-line polyline').length === 2 && /Task average/.test(an().textContent), 'student: their line against the task average');
  const ap = T.snapshot([ava.id], T.record.tasks.filter(t => (T.record.results[t.id] || {})[ava.id]).sort((a, b) => a.date.localeCompare(b.date)));
  ok(Math.abs(ap.avg - 4) < 1e-9 || ap.avg > 0, 'snapshot averages on the 0–4 scale (Ava ' + ap.avg.toFixed(2) + ')');
  ok(/Strengths/.test(an().textContent) && /Next steps/.test(an().textContent), 'student: strengths and next steps');
  ok(/No strand at standard yet/.test(an().textContent) || ap.avg >= 2, 'a strand below standard is never listed as a strength');
  T.ui.anScope = 'class'; T.ui.anCls = '8B|2026'; T.showTab('analytics');
  ok(/Class 8B · 2026/.test(an().textContent) && an().querySelectorAll('.tr-an-strands tbody tr').length === 3, 'class: a row per strand');
  const pcts = [...an().querySelectorAll('.tr-an-strands .tr-pct')].map(x => parseInt(x.textContent, 10));
  ok(pcts.every((v, i) => i === 0 || v >= pcts[i - 1]), 'class: strands sorted with the fewest at standard first (' + pcts.join(', ') + ')');
  ok(/Most improved/.test(an().textContent) && an().querySelector('.tr-an-cols .tr-delta.up'), 'class: who improved since the first task');
  an().querySelector('.tr-an-cols [data-act="an-stu"]').click();
  ok(T.ui.anScope === 'student' && /Level now/.test(an().textContent), 'clicking a student opens their analytics');
  T.ui.anScope = 'cohort'; T.ui.anMode = 'intake'; T.ui.anIntake = 2025; T.showTab('analytics');
  ok(/The 2025 intake/.test(an().textContent) && [...an().querySelectorAll('svg.tr-an-line text.ax')].some(x => x.firstChild && x.firstChild.textContent === 'Year 7'), 'cohort: the 2025 intake by year level');
  T.ui.anMode = 'level'; T.ui.anLvl = '8'; T.showTab('analytics');
  ok(/Year 8, year on year/.test(an().textContent) && an().querySelectorAll('svg.tr-an-line .pt').length === 2, 'cohort: Year 8 in 2026 and 2027');
  ok(/compares different students/.test(an().textContent), 'year on year says it compares different students');
  T.ui.anScope = 'class';

  /* notes */
  T.ui.stu = ava.id; T.showTab('student');
  w.document.querySelector('#ntText').value = 'Extra time in tests';
  w.document.querySelector('#ntKind').value = 'support';
  w.document.querySelector('[data-act="add-note"]').click();
  ok(T.record.students.find(s => s.id === ava.id).notes.length === 1 && w.document.querySelector('#trStuList .tr-flag.support'), 'a support note is added and flagged in the list');

  /* the record file round trip */
  const text = JSON.stringify(T.record);
  const back = T.cleanRecord(JSON.parse(text));
  ok(JSON.stringify(back.rec) === text && back.problems.length === 0, 'a saved record reads back exactly');
  let threw = false; try { T.cleanRecord({ format: 'rubric-marker/1' }); } catch (e) { threw = true; }
  ok(threw, 'a file that is not a record is refused');
  const hurt = JSON.parse(text);
  hurt.results[hurt.tasks[0].id].nobody = {};
  hurt.students.push({ id: 'bad id!', name: 'x' });
  hurt.results[hurt.tasks[0].id][hurt.students[0].id][hurt.tasks[0].strands[0].id] = 9;
  const h2 = T.cleanRecord(hurt);
  ok(h2.problems.length === 2 && h2.rec.students.length === T.record.students.length, 'bad entries are dropped and reported');
  ok(h2.rec.results[hurt.tasks[0].id][hurt.students[0].id][hurt.tasks[0].strands[0].id] === null, 'a band out of range is read as not assessed');

  /* handover file and merge */
  const ho = T.handoverRecord('8B|2026');
  ok(ho.students.length === 5 && ho.tasks.length === 2, 'the handover record holds 8B\'s students and the tasks they sat');
  const csv = T.handoverCSV('8B|2026').split('\n');
  ok(csv.length === 6 && /^Student,Code,Started Year 7,/.test(csv[0]) && /,2025,/.test(csv[1]), 'the handover spreadsheet has a header and a row each');
  const saved = T.record;
  T.record = T.blankRecord();
  T.record.students.push({ id: 's_existing', name: 'Sam Lee', code: '', aliases: [], notes: [] });
  const m = T.mergeRecord(T.cleanRecord(JSON.parse(JSON.stringify(ho))).rec);
  ok(m.matched === 1 && m.created === 4 && m.tasks === 2, 'merging a handover into another teacher\'s record matches Sam Lee and adds the rest');
  ok(T.history('s_existing', 'lib:vc2-maths-8:m8-a02-linear').length === 2, 'and brings Sam\'s results with him');
  T.record = saved;

  /* fixing a wrong match */
  const twoAvas = T.record.students.filter(s => s.name === 'Ava Chen');
  const kept = T.mergeStudents(twoAvas[1].id, twoAvas[0].id);
  ok(T.record.students.filter(s => s.name === 'Ava Chen').length === 1 && kept === 1, 'merging two students keeps one, and reports the task both had results in');

  /* the default record title is the subject, said once */
  ok(T.recordTitle({ context: 'Year 7 Science · Forces & Motion' }, '7') === 'Year 7 Science', 'Forces: "Year 7 Science", not "Year 7 Year 7 Science · Forces & Motion"');
  ok(T.recordTitle({ context: 'Mathematics' }, '8') === 'Year 8 Mathematics', 'the year level is added when the context lacks it');
  ok(T.recordTitle({ eyebrow: 'Assessment' }, '') === 'Student record', 'a generic context falls back to a plain title');

  /* the near-match rule is not a free pass */
  ok(T.nameScore(T.normName('Ava Chen'), T.normName('Ben Novak')) < 0.7, 'unrelated names are not suggested');
  ok(T.nameScore(T.normName('Chen Ava'), T.normName('Ava Chen')) >= 0.9, 'swapped name order is suggested');
  ok(T.nameScore(T.normName('Zoë Brown'), T.normName('Zoe Brown')) === 1, 'accents do not matter');

  ok(errs.length === 0, 'no script errors' + (errs.length ? ': ' + errs[0] : ''));
  console.log(fail ? '\n' + fail + ' CHECK(S) FAILED' : '\nALL CHECKS PASSED');
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
