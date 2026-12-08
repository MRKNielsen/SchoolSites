/* ============================================================
   quadrat.js — QUADRAT SAMPLING (optional module)
   Pairs with assets/css/quadrat.css. No dependencies, no build.

     <div class="quadsim"></div>

   Optional attributes:
     data-site="oval"         oval | garden (the site shown first)
     data-controls="full"     full | simple (no "throw 10" or whole-site buttons)

   Ecosystems, Lesson 5 and Experiment 3 (Quadrat Survey). Two sites the
   class can't see the whole of: a mown oval and a garden bed, each
   15 m by 9 m, with its plants and minibeasts drawn as small symbols.
   "Throw a quadrat" drops a 1 m frame at random; the close-up shows
   what is inside, named, and its species richness is added to the
   table with the running average. "Show the whole site" reveals the
   true richness, so students can see how far three quadrats fall short
   (Task 3.9) and how ten do better.

   Each site is generated from a fixed seed, so it is the same site
   every time the page loads; only the throws are random. Clumped
   species sit in patches (clover, tussocks, ferns in the shade), others
   are scattered. It is a model of a survey, not a real one. Projector
   first; no keyboard shortcuts.
   ============================================================ */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var FW = 600, FH = 360, Q = 40;      // field 15 m × 9 m at 40 px per metre; quadrat 1 m

  // glyph: shape key; n: count; clumps: number of patches (0 = scattered); spread: patch radius (px)
  var SITES = {
    oval: {
      name: 'Mown oval', ground: '#a8c98a',
      sp: [
        { id: 'grass', name: 'Kikuyu grass', glyph: 'blade', col: '#3f7d3a', n: 900, clumps: 0 },
        { id: 'clover', name: 'White clover', glyph: 'clover', col: '#2f6a45', n: 170, clumps: 6, spread: 46 },
        { id: 'flat', name: 'Flatweed (yellow flower)', glyph: 'flower', col: '#e2b53b', n: 90, clumps: 0 },
        { id: 'ant', name: 'Small black ant', glyph: 'ant', col: '#222', n: 60, clumps: 0 },
        { id: 'worm', name: 'Earthworm casts', glyph: 'cast', col: '#7a5a3a', n: 40, clumps: 0 }
      ]
    },
    garden: {
      name: 'Garden bed', ground: '#b99a72',
      sp: [
        { id: 'tussock', name: 'Tussock grass', glyph: 'tuft', col: '#6b8f3a', n: 210, clumps: 9, spread: 70 },
        { id: 'lomandra', name: 'Lomandra', glyph: 'blade', col: '#2f6a45', n: 270, clumps: 7, spread: 56 },
        { id: 'daisy', name: 'Native daisy', glyph: 'flower', col: '#f3e9c8', n: 170, clumps: 6, spread: 70 },
        { id: 'clover', name: 'White clover', glyph: 'clover', col: '#3f7d3a', n: 120, clumps: 4, spread: 50 },
        { id: 'fern', name: 'Fern (in the shade)', glyph: 'fern', col: '#1f6e4c', n: 90, clumps: 2, spread: 56 },
        { id: 'moss', name: 'Moss', glyph: 'moss', col: '#7fae5b', n: 120, clumps: 5, spread: 46 },
        { id: 'ant', name: 'Small black ant', glyph: 'ant', col: '#222', n: 380, clumps: 0 },
        { id: 'slater', name: 'Slater (under leaves)', glyph: 'slater', col: '#6d6d72', n: 110, clumps: 6, spread: 40 },
        { id: 'beetle', name: 'Ladybird beetle', glyph: 'beetle', col: '#c8502a', n: 150, clumps: 0 },
        { id: 'spider', name: 'Wolf spider', glyph: 'spider', col: '#4a3a2a', n: 120, clumps: 0 },
        { id: 'snail', name: 'Garden snail', glyph: 'snail', col: '#a0784a', n: 120, clumps: 0 },
        { id: 'fungus', name: 'Toadstool', glyph: 'fungus', col: '#d0443a', n: 30, clumps: 3, spread: 30 }
      ]
    }
  };

  function rng(seed) { return function () { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; }; }
  function sv(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function h(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  // place every individual once per site (fixed seed)
  function populate(site, seed) {
    var r = rng(seed), pts = [];
    site.sp.forEach(function (s) {
      var centres = [];
      for (var c = 0; c < s.clumps; c++) centres.push([30 + r() * (FW - 60), 30 + r() * (FH - 60)]);
      for (var i = 0; i < s.n; i++) {
        var x, y;
        if (s.clumps) {
          var cc = centres[i % centres.length], a = r() * 6.283, d = Math.sqrt(r()) * s.spread;
          x = cc[0] + d * Math.cos(a); y = cc[1] + d * Math.sin(a);
        } else { x = 6 + r() * (FW - 12); y = 6 + r() * (FH - 12); }
        if (x > 2 && x < FW - 2 && y > 2 && y < FH - 2) pts.push({ s: s, x: x, y: y, rot: r() * 360 });
      }
    });
    return pts;
  }

  // one symbol, centred on (x, y), size k (1 in the field, ~4 in the close-up)
  function glyph(g, p, x, y, k) {
    var c = p.s.col, t = 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + p.rot.toFixed(0) + ') scale(' + k + ')';
    var G = sv('g', { transform: t }, g);
    switch (p.s.glyph) {
      case 'blade': sv('path', { d: 'M0,4 Q1,-1 0,-5 M-2,4 Q-3,0 -4,-3 M2,4 Q3,0 4,-2', stroke: c, 'stroke-width': 1.1, fill: 'none', 'stroke-linecap': 'round' }, G); break;
      case 'tuft': sv('path', { d: 'M0,5 L0,-6 M0,5 L-4,-4 M0,5 L4,-4 M0,5 L-6,0 M0,5 L6,0', stroke: c, 'stroke-width': 1.3, fill: 'none', 'stroke-linecap': 'round' }, G); break;
      case 'clover': [[0, -2.2], [-2, 1.2], [2, 1.2]].forEach(function (q) { sv('circle', { cx: q[0], cy: q[1], r: 1.9, fill: c }, G); }); break;
      case 'flower': for (var i = 0; i < 6; i++) sv('ellipse', { cx: 0, cy: -2.4, rx: 1.1, ry: 2.2, fill: c, stroke: '#555', 'stroke-width': .2, transform: 'rotate(' + i * 60 + ')' }, G);
        sv('circle', { cx: 0, cy: 0, r: 1.2, fill: '#d9a12b' }, G); break;
      case 'ant': sv('circle', { cx: -2, cy: 0, r: .9, fill: c }, G); sv('circle', { cx: 0, cy: 0, r: .7, fill: c }, G); sv('ellipse', { cx: 2.2, cy: 0, rx: 1.4, ry: 1, fill: c }, G);
        sv('path', { d: 'M-0.5,-0.3 L-1.5,-2 M0,-0.3 L0.5,-2 M0.5,-0.3 L2,-1.8 M-0.5,0.3 L-1.5,2 M0,0.3 L0.5,2 M0.5,0.3 L2,1.8', stroke: c, 'stroke-width': .35 }, G); break;
      case 'cast': sv('path', { d: 'M-3,1 q1,-3 2,0 q1,-3 2,0 q1,-3 2,0', stroke: c, 'stroke-width': 1.2, fill: 'none' }, G); break;
      case 'fern': sv('path', { d: 'M0,5 L0,-5 M0,3 L-3,1 M0,3 L3,1 M0,0 L-3,-2 M0,0 L3,-2 M0,-3 L-2,-4.5 M0,-3 L2,-4.5', stroke: c, 'stroke-width': .9, fill: 'none', 'stroke-linecap': 'round' }, G); break;
      case 'moss': [[-1.5, 0], [1.5, 0.5], [0, -1.5], [0.5, 1.6]].forEach(function (q) { sv('circle', { cx: q[0], cy: q[1], r: 1.3, fill: c }, G); }); break;
      case 'slater': sv('ellipse', { cx: 0, cy: 0, rx: 2.8, ry: 1.7, fill: c }, G);
        sv('path', { d: 'M-1.5,-1.6 V1.6 M0,-1.7 V1.7 M1.5,-1.6 V1.6', stroke: '#444', 'stroke-width': .3 }, G); break;
      case 'beetle': sv('circle', { cx: 0, cy: 0, r: 2.2, fill: c }, G); sv('circle', { cx: -.8, cy: -.6, r: .45, fill: '#111' }, G); sv('circle', { cx: .9, cy: .5, r: .45, fill: '#111' }, G); sv('circle', { cx: 2.4, cy: 0, r: .8, fill: '#111' }, G); break;
      case 'spider': sv('circle', { cx: 0, cy: 0, r: 1.4, fill: c }, G);
        sv('path', { d: 'M-1,-1 L-3.5,-3 M1,-1 L3.5,-3 M-1.3,0 L-4,0 M1.3,0 L4,0 M-1,1 L-3.5,3 M1,1 L3.5,3', stroke: c, 'stroke-width': .45 }, G); break;
      case 'snail': sv('circle', { cx: .5, cy: -.5, r: 2.2, fill: c, stroke: '#5a4020', 'stroke-width': .4 }, G); sv('path', { d: 'M-3,2 H3', stroke: '#8d7a62', 'stroke-width': 1.1, 'stroke-linecap': 'round' }, G); break;
      case 'fungus': sv('path', { d: 'M-3,0 Q0,-4 3,0 Z', fill: c }, G); sv('rect', { x: -.6, y: 0, width: 1.2, height: 2.6, fill: '#f3ead4' }, G); break;
    }
  }

  function build(host) {
    var d = host.dataset;
    var simple = d.controls === 'simple';
    var siteKey = SITES[d.site] ? d.site : 'oval';
    var POP = { oval: populate(SITES.oval, 7), garden: populate(SITES.garden, 11) };
    var throws = { oval: [], garden: [] }, showAll = false;

    var readout = h('div', 'qs-readout'), stage = h('div', 'qs-stage'), controls = h('div', 'qs-controls');
    host.append(readout, stage, controls);
    var pill = h('span', 'qs-state'), avgEl = h('span', 'qs-stat');
    readout.append(pill, avgEl);
    var field = sv('svg', { viewBox: '0 0 ' + FW + ' ' + FH, class: 'qs-field', role: 'img' });
    var side = h('div', 'qs-side');
    var zoom = sv('svg', { viewBox: '0 0 200 200', class: 'qs-zoom', role: 'img' });
    var zcap = h('div', 'qs-zcap'), table = h('table', 'qs-table');
    side.append(zoom, zcap, table);
    stage.append(field, side);

    function inside(p, t) { return p.x >= t[0] && p.x <= t[0] + Q && p.y >= t[1] && p.y <= t[1] + Q; }
    function kinds(t) {
      var seen = {}, out = [];
      POP[siteKey].forEach(function (p) { if (inside(p, t) && !seen[p.s.id]) { seen[p.s.id] = 1; out.push(p.s); } });
      return out;
    }

    function drawField() {
      while (field.firstChild) field.removeChild(field.firstChild);
      var S = SITES[siteKey];
      sv('rect', { x: 0, y: 0, width: FW, height: FH, fill: S.ground }, field);
      if (siteKey === 'garden') {   // leaf litter and a shady corner, for the eye only
        sv('ellipse', { cx: 120, cy: 90, rx: 120, ry: 80, fill: '#000', opacity: .08 }, field);
      }
      var g = sv('g', { class: 'qs-plants' + (showAll ? ' is-all' : '') }, field);
      POP[siteKey].forEach(function (p) { glyph(g, p, p.x, p.y, 1); });
      throws[siteKey].forEach(function (t, i) {
        var last = i === throws[siteKey].length - 1;
        sv('rect', { x: t[0], y: t[1], width: Q, height: Q, class: 'qs-quad' + (last ? ' is-last' : '') }, field);
        var lab = sv('text', { x: t[0] + 3, y: t[1] - 3, class: 'qs-qlab' }, field); lab.textContent = i + 1;
      });
      sv('rect', { x: 0.5, y: 0.5, width: FW - 1, height: FH - 1, class: 'qs-edge' }, field);
      var sc = sv('g', { class: 'qs-scale' }, field);
      sv('rect', { x: FW - 70, y: FH - 22, width: 40, height: 6, fill: '#fff', stroke: '#333', 'stroke-width': 1 }, sc);
      var st = sv('text', { x: FW - 26, y: FH - 15, class: 'qs-sclab' }, sc); st.textContent = '1 m';
      field.setAttribute('aria-label', S.name + ', 15 metres by 9 metres, seen from above, with ' + throws[siteKey].length + ' quadrats thrown.');
    }

    function drawZoom() {
      while (zoom.firstChild) zoom.removeChild(zoom.firstChild);
      var T = throws[siteKey], t = T[T.length - 1];
      sv('rect', { x: 0, y: 0, width: 200, height: 200, fill: SITES[siteKey].ground }, zoom);
      if (!t) {
        var m = sv('text', { x: 100, y: 104, class: 'qs-zempty' }, zoom); m.textContent = 'Throw a quadrat';
        zcap.textContent = 'The close-up shows what is inside the last quadrat.';
        return;
      }
      var k = 200 / Q, g = sv('g', {}, zoom);
      POP[siteKey].forEach(function (p) { if (p.x > t[0] - 6 && p.x < t[0] + Q + 6 && p.y > t[1] - 6 && p.y < t[1] + Q + 6) glyph(g, p, (p.x - t[0]) * k, (p.y - t[1]) * k, k * 0.9); });
      sv('rect', { x: 2, y: 2, width: 196, height: 196, class: 'qs-zframe' }, zoom);
      var ks = kinds(t);
      zcap.innerHTML = '<b>Quadrat ' + T.length + ': richness ' + ks.length + '</b> — ' + (ks.length ? ks.map(function (s) { return s.name.toLowerCase(); }).join(', ') : 'nothing found');
      zoom.setAttribute('aria-label', 'Close-up of quadrat ' + T.length + ': ' + ks.length + ' kinds of living thing.');
    }

    function drawTable() {
      var T = throws[siteKey];
      var rows = T.map(function (t, i) { return [i + 1, kinds(t).length]; });
      var html = '<thead><tr><th>Quadrat</th><th>Species</th></tr></thead><tbody>';
      var shown = rows.slice(-6);
      if (rows.length > 6) html += '<tr class="qs-more"><td colspan="2">… ' + (rows.length - 6) + ' more</td></tr>';
      shown.forEach(function (r) { html += '<tr><td>' + r[0] + '</td><td>' + r[1] + '</td></tr>'; });
      html += '</tbody>';
      table.innerHTML = html;
      var avg = rows.length ? rows.reduce(function (a, r) { return a + r[1]; }, 0) / rows.length : 0;
      pill.textContent = SITES[siteKey].name;
      var all = SITES[siteKey].sp.length;
      avgEl.innerHTML = rows.length
        ? rows.length + ' quadrat' + (rows.length > 1 ? 's' : '') + ' · average richness <b>' + (Math.round(avg * 10) / 10) + ' species</b>' + (showAll ? ' · whole site: <b>' + all + ' species</b>' : '')
        : 'Stand still, back to the site, and throw a quadrat over your shoulder.' + (showAll ? ' Whole site: <b>' + all + ' species</b>.' : '');
    }
    function drawAll() { drawField(); drawZoom(); drawTable(); refresh(); }

    function throwOne() {
      var t = [Math.random() * (FW - Q), Math.random() * (FH - Q)];
      throws[siteKey].push(t);
    }

    function btn(label, cls, onClick) {
      var b = h('button', 'qs-btn' + (cls ? ' ' + cls : ''), label);
      b.type = 'button';
      b.addEventListener('click', function () { onClick(); drawAll(); });
      return b;
    }
    var siteBtns = ['oval', 'garden'].map(function (k) { return btn(SITES[k].name, 'is-toggle', function () { siteKey = k; }); });
    var t1 = btn('Throw a quadrat', 'is-go', throwOne);
    var t10 = btn('Throw 10', '', function () { for (var i = 0; i < 10; i++) throwOne(); });
    var clr = btn('↺ Clear', '', function () { throws[siteKey] = []; });
    var allBtn = btn('Show the whole site', 'is-toggle', function () { showAll = !showAll; });
    var row = h('div', 'qs-row'), g1 = h('div', 'qs-group'), g2 = h('div', 'qs-group');
    g1.appendChild(h('span', 'qs-lab', 'Site:')); siteBtns.forEach(function (b) { g1.appendChild(b); });
    g2.append(t1); if (!simple) g2.append(t10); g2.append(clr); if (!simple) g2.append(allBtn);
    row.append(g1, g2); controls.appendChild(row);
    function refresh() {
      siteBtns.forEach(function (b, i) { b.setAttribute('aria-pressed', ['oval', 'garden'][i] === siteKey ? 'true' : 'false'); });
      allBtn.setAttribute('aria-pressed', showAll ? 'true' : 'false');
    }
    drawAll();
  }

  function init() {
    var hosts = document.querySelectorAll('.quadsim');
    for (var i = 0; i < hosts.length; i++) {
      if (!hosts[i].dataset.qsReady) { hosts[i].dataset.qsReady = '1'; build(hosts[i]); }
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
