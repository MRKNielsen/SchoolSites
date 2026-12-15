/* ============================================================
   onenote-planner.js — tools/onenote-planner.html
   Converts a Year 7 Maths unit plan (year7-mathematics/<unit>/planner[-ace]-data.json,
   written by tools/y7-maths-port/planners/*.py) into the faculty's OneNote unit-planner layout,
   and copies each table to the clipboard as HTML.

   The copied tables carry INLINE styles and Office colours on purpose: OneNote keeps inline
   styles when pasting and ignores stylesheets, and the faculty's colour key is the Office one
   (orange = towards, blue = at, purple = above the expected level). These colours exist only
   in the clipboard output, never in the site's own pages.

   Columns, from each lesson of the plan data:
     Topic and Lesson      n (and, if ticked, the title and week)
     Learning intentions   li (and, if ticked, sc), blue at level / purple for above-level lessons
     Learning Activities   explicit (slide decks) + guided items that are not Cambridge or Mathspace
     Cambridge             guided items "Cambridge Essential Mathematics 7, Exercise 4A from p. 235"
                           -> "4A – <section name> (p. 235)", and "Cambridge Chapter …" items
     Mathspace Lessons     guided items starting "Mathspace"
     Videos                guided items naming Math Antics / a video (otherwise empty for the teacher)
   Curriculum table: towards codes (TOWARDS below, editable on the page), the plan's at-level
   descriptors, and the ACE plan's above-level descriptors (the faculty pages show all three rows).
   ============================================================ */
(function () {
  'use strict';
  var SITE = 'https://mrknielsen.github.io/SchoolSites/year7-mathematics/';
  var UNITS = [
    { slug: 'whole-numbers', name: 'Whole Numbers and Number Patterns' },
    { slug: 'statistics', name: 'Statistics and Data' },
    { slug: 'fractions', name: 'Fractions and Percentages' },
    { slug: 'decimals', name: 'Decimals and Percentages' },
    { slug: 'directed-numbers', name: 'Directed Numbers' },
    { slug: 'algebra', name: 'Algebra and Equations' },
    { slug: 'geometry', name: 'Geometry and Measurement' },
    { slug: 'probability', name: 'Probability' }
  ];
  // "Towards the expected level" codes, from the faculty unit planners (Units 1-5, Equations, Geometry,
  // Probability). Directed Numbers and Measurement list none there; the Level 6 descriptions closest to
  // the unit are used and can be edited on the page.
  var TOWARDS = {
    'whole-numbers': ['VC2M5N06', 'VC2M5N07', 'VC2M6N01', 'VC2M6N02', 'VC2M6N09', 'VC2M5N02', 'VC2M5N03'],
    'statistics': ['VC2M5ST01', 'VC2M5ST02', 'VC2M5ST03', 'VC2M6ST01', 'VC2M6ST02', 'VC2M6ST03'],
    'fractions': ['VC2M5N03', 'VC2M5N05', 'VC2M5N07', 'VC2M6N03', 'VC2M6N05', 'VC2M6N07'],
    'decimals': ['VC2M6N04', 'VC2M6N06', 'VC2M6N07', 'VC2M6N08'],
    'directed-numbers': ['VC2M6N01'],
    'algebra': ['VC2M6A01', 'VC2M6A02', 'VC2M6A03'],
    'geometry': ['VC2M6SP01', 'VC2M6M04', 'VC2M6M01', 'VC2M6M02'],
    'probability': ['VC2M5P01', 'VC2M5P02', 'VC2M6P01']
  };
  // Office colours for the OneNote output (see the header)
  var C = { towards: '#ED7D31', at: '#0070C0', above: '#7030A0', link: '#0563C1', border: '#A3A3A3', muted: '#767676' };
  var FONT = 'font-family:Calibri,Arial,sans-serif;font-size:9pt;';
  var CELL = 'border:1px solid ' + C.border + ';padding:4px 6px;vertical-align:top;' + FONT;

  var $ = function (id) { return document.getElementById(id); };
  var VCTEXT = {};
  (function walk(o) {   // every {code, text} in the curriculum data
    if (!o || typeof o !== 'object') return;
    if (o.code && o.text) VCTEXT[o.code] = o.text;
    for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) walk(o[k]);
  })(window.VC2);

  var state = { unit: UNITS[0], plan: null, ace: null };

  // ---------- text helpers
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function mathText(m) {   // \( … \) -> plain text OneNote can show
    return m.replace(/\\d?frac\{([^{}]*)\}\{([^{}]*)\}/g, '$1/$2').replace(/\\sqrt\{([^{}]*)\}/g, '√$1')
      .replace(/\\times/g, '×').replace(/\\div/g, '÷').replace(/\\pi/g, 'π').replace(/\\angle/g, '∠').replace(/\\parallel/g, '∥')
      .replace(/\\leftrightarrow/g, '↔').replace(/\\le(q)?\b/g, '≤').replace(/\\ge(q)?\b/g, '≥').replace(/\^\{?2\}?/g, '²').replace(/\^\{?3\}?/g, '³')
      .replace(/\\dot\{(.)\}/g, '$1̇').replace(/\\[a-zA-Z]+/g, '').replace(/[{}]/g, '');
  }
  function abs(href, slug) {
    try { return new URL(href, SITE + slug + '/').href; } catch (e) { return href; }
  }
  // the plan data's light markdown: **bold**, *italic*, [text](href), \( maths \)
  function md(s, slug) {
    s = String(s).replace(/\\\((.*?)\\\)/g, function (_, m) { return mathText(m); });
    s = esc(s);
    s = s.replace(/\[([^\]]+)\]\(([^)]+)\)/g, function (_, t, h) {
      return '<a href="' + esc(abs(h.replace(/&amp;/g, '&'), slug)) + '" style="color:' + C.link + ';">' + t + '</a>';
    });
    s = s.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/(^|[^*])\*(?!\s)([^*]+?)\*/g, '$1<i>$2</i>');
    return s;
  }
  function plain(s) { return String(s).replace(/\\\((.*?)\\\)/g, function (_, m) { return mathText(m); }).replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/\*+/g, ''); }
  function list(items, colour) {
    if (!items.length) return '';
    return '<ul style="margin:0;padding-left:14px;' + (colour ? 'color:' + colour + ';' : '') + '">' +
      items.map(function (x) { return '<li style="margin:0 0 2px;">' + x + '</li>'; }).join('') + '</ul>';
  }
  function td(html, width) { return '<td style="' + CELL + (width ? 'width:' + width + 'px;' : '') + '">' + html + '</td>'; }
  function th(html, width, extra) { return '<td style="' + CELL + 'font-weight:normal;' + (width ? 'width:' + width + 'px;' : '') + (extra || '') + '">' + html + '</td>'; }

  // ---------- the lesson table
  function deckNames(explicit) {   // "[4A · Introduction to algebra](…)" -> {4A: "Introduction to algebra"}
    var out = {};
    (explicit || []).forEach(function (x) {
      var m = /\[([0-9]+[A-Z]+\d?|L\d+)\s*·\s*([^\]]+)\]/.exec(x);
      if (m) out[m[1].replace(/\d$/, '')] = m[2];
    });
    return out;
  }
  function sortGuided(lesson, slug) {
    var act = (lesson.explicit || []).map(function (x) { return md(x, slug); }), cam = [], ms = [], vid = [];
    var names = deckNames(lesson.explicit);
    (lesson.guided || []).forEach(function (g) {
      if (/^Cambridge Essential Mathematics 7/.test(g)) {
        // "…, **Exercise 4A** from p. 235 (Mild / …) — Problem-solving rows", possibly "… and **10J** from p. 718"
        var note = g.split(' — ')[1], re = /\*\*(?:Exercise )?([0-9]+[A-Z]+)\*\* from p\.\s*(\d+)/g, m;
        while ((m = re.exec(g))) {
          var name = names[m[1]] || '';
          cam.push(esc(m[1]) + (name ? ' &ndash; ' + md(name, slug) : '') + ' (p.&nbsp;' + m[2] + ')' + (note ? ' &mdash; ' + md(note, slug) : ''));
        }
      } else if (/^Cambridge (Chapter|Essentials)/.test(g)) {
        cam.push(md(g.replace(/^Cambridge /, ''), slug));
      } else if (/^Mathspace\b/.test(g)) {
        g.replace(/^Mathspace\s*/, '').split(/;\s*/).forEach(function (x) { if (x) ms.push(md(x, slug)); });
      } else {
        // "worksheet A; worksheet B" -> separate bullets; videos (Math Antics, YouTube…) go to the Videos column
        g.split(/;\s+(?![^(]*\))/).forEach(function (x) {
          if (/Math Antics|video|YouTube/i.test(x)) vid.push(md(x, slug)); else act.push(md(x, slug));
        });
      }
    });
    return { act: act, cam: cam, ms: ms, vid: vid };
  }
  function lessonTable(plan, slug, opts) {
    var key = '<p style="margin:0 0 6px;' + FONT + '"><i>Colour coding key: <span style="color:' + C.towards + ';">Towards the expected level</span>, ' +
      '<span style="color:' + C.at + ';">At the expected level</span>, <span style="color:' + C.above + ';">Above the expected level</span></i></p>';
    var head = '<tr>' + th('Topic and Lesson', 80) + th('Learning intentions', 230) +
      th('<b>Learning Activities</b><br><i style="font-size:7.5pt;">(Teachers to select a variety of activities that engage the students at their point of challenge)</i>', 240, 'text-align:center;') +
      th('Cambridge', 110) + th('Mathspace Lessons', 170) + th('Videos', 110) + '</tr>';
    var rows = plan.lessons.map(function (L) {
      var g = sortGuided(L, slug), colour = L.above ? C.above : C.at;
      var first = '<b>' + esc(L.n) + '</b>';
      if (opts.titles) {
        first += '<br>' + md(L.title, slug) + (L.cat ? ' <b>(assessment)</b>' : '') +
          (L.above ? '<br><span style="color:' + C.above + ';">Above level</span>' : '') +
          '<br><span style="color:' + C.muted + ';font-size:7.5pt;">Week ' + esc(L.wk) + '</span>';
      } else if (L.cat) {
        first += '<br><b>' + md(L.title, slug) + '</b>';
      }
      var li = (L.li || []).map(function (x) { return md(x, slug); });
      if (opts.sc) li = li.concat((L.sc || []).map(function (x) { return '<i>' + md(x, slug) + '</i>'; }));
      return '<tr>' + td(first, 80) + td(list(li, colour), 230) + td(list(g.act), 240) + td(g.cam.join('<br>'), 110) + td(list(g.ms), 170) + td(list(g.vid), 110) + '</tr>';
    }).join('');
    return key + '<table style="border-collapse:collapse;' + FONT + '">' + head + rows + '</table>';
  }

  // ---------- the curriculum table
  function levelOf(code) { var m = /^VC2M(\d+)/.exec(code); return m ? +m[1] : 0; }
  function levelLabel(codes, dflt, sep) {   // "(Level 5/6)" for towards, "(Level 8–10)" for above, as on the faculty pages
    var ls = codes.map(levelOf).filter(function (v, i, a) { return v && a.indexOf(v) === i; }).sort(function (a, b) { return a - b; });
    if (!ls.length) return dflt;
    return '(Level ' + (ls.length === 1 ? ls[0] : ls[0] + sep + ls[ls.length - 1]) + ')';
  }
  function curricTable(plan, ace, towards) {
    var tw = towards.filter(function (c) { return VCTEXT[c]; }).map(function (c) { return { code: c, text: VCTEXT[c] }; });
    var at = (plan.descriptors || []).filter(function (d) { return !d.above; });
    var ab = ((ace || plan).descriptors || []).filter(function (d) { return d.above; })
      .map(function (d) { return { code: d.code, text: String(d.text).replace(/^\(Level [^)]*\)\s*/, '') }; });
    function row(label, ds, colour) {
      var items = ds.map(function (d) { return esc(d.text) + ' ' + esc(d.code); });
      return '<tr>' + td('<span style="color:' + colour + ';">' + label + '</span>', 75) + td(list(items, colour), 620) + '</tr>';
    }
    return '<table style="border-collapse:collapse;' + FONT + '">' +
      '<tr>' + th('<b>Level</b>', 75) + th('<b>Victorian Curriculum Content Descriptions</b>', 620) + '</tr>' +
      (tw.length ? row('Towards the expected level<br>' + levelLabel(tw.map(function (d) { return d.code; }), '(Level 5/6)', '/'), tw, C.towards) : '') +
      row('At the expected level<br>(Level 7)', at, C.at) +
      (ab.length ? row('Above the expected level<br>' + levelLabel(ab.map(function (d) { return d.code; }), '(Level 8)', '–'), ab, C.above) : '') +
      '</table>';
  }

  // ---------- rendering
  function render() {
    if (!state.plan) return;
    var u = state.unit, opts = { sc: $('on-sc').checked, titles: $('on-titles').checked };
    var towards = $('on-towards').value.split(/[\s,;]+/).filter(Boolean).map(function (c) { return c.toUpperCase(); });
    var ace = $('on-plan').value.indexOf('ace') >= 0;
    $('on-title').textContent = 'Unit Planner ' + u.name + (ace ? ' ACE' : '') + ' (2027)';
    $('on-lessons').innerHTML = lessonTable(state.plan, u.slug, opts);
    $('on-curric').innerHTML = curricTable(state.plan, state.ace, towards);
  }
  function load() {
    var u = state.unit, file = $('on-plan').value, base = '../year7-mathematics/' + u.slug + '/';
    $('on-status').textContent = 'Loading…';
    var get = function (f) { return fetch(base + f, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(f); return r.json(); }); };
    Promise.all([get(file), get('planner-ace-data.json').catch(function () { return null; })]).then(function (res) {
      state.plan = res[0]; state.ace = res[1];
      $('on-status').textContent = '';
      render();
    }).catch(function () {
      state.plan = null;
      $('on-lessons').textContent = ''; $('on-curric').textContent = '';
      $('on-status').textContent = 'Could not load this plan. Open the tool from the website (not from a file on your computer).';
    });
  }

  // ---------- copying: HTML for OneNote, plain text as a fallback
  function copy(which, btn) {
    var el = which === 'title' ? $('on-title') : which === 'lessons' ? $('on-lessons') : $('on-curric');
    var html = which === 'title' ? esc(el.textContent) : el.innerHTML, text = el.innerText;
    var done = function () {
      btn.classList.add('is-done'); var t = btn.textContent; btn.textContent = 'Copied ✓';
      $('on-status').textContent = 'Copied. In OneNote, click where the table should go and paste (Ctrl+V).';
      setTimeout(function () { btn.classList.remove('is-done'); btn.textContent = t; }, 1800);
    };
    var fallback = function () {   // select the preview and copy it the old way
      var r = document.createRange(); r.selectNodeContents(el);
      var s = window.getSelection(); s.removeAllRanges(); s.addRange(r);
      var ok = false; try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
      s.removeAllRanges();
      if (ok) done(); else $('on-status').textContent = 'Copying was blocked: select the table yourself and press Ctrl+C.';
    };
    if (navigator.clipboard && window.ClipboardItem) {
      var item = new ClipboardItem({ 'text/html': new Blob([html], { type: 'text/html' }), 'text/plain': new Blob([text], { type: 'text/plain' }) });
      navigator.clipboard.write([item]).then(done, fallback);
    } else fallback();
  }

  // ---------- set up
  var sel = $('on-unit');
  UNITS.forEach(function (u, i) { var o = document.createElement('option'); o.value = i; o.textContent = u.name; sel.appendChild(o); });
  var q = new URLSearchParams(location.search);
  var qi = UNITS.findIndex(function (u) { return u.slug === q.get('unit'); });
  if (qi >= 0) sel.value = qi;
  if (q.get('plan') === 'ace') $('on-plan').value = 'planner-ace-data.json';
  function pickUnit() { state.unit = UNITS[+sel.value]; $('on-towards').value = (TOWARDS[state.unit.slug] || []).join(', '); load(); }
  sel.addEventListener('change', pickUnit);
  $('on-plan').addEventListener('change', load);
  ['on-sc', 'on-titles'].forEach(function (id) { $(id).addEventListener('change', render); });
  $('on-towards').addEventListener('input', render);
  Array.prototype.forEach.call(document.querySelectorAll('.on-copy'), function (b) {
    b.addEventListener('click', function () { copy(b.getAttribute('data-copy'), b); });
  });
  pickUnit();
})();
