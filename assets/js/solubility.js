/* ============================================================
   solubility.js — SOLUBILITY AGAINST TEMPERATURE (optional module)
   Pairs with assets/css/solubility.css. No dependencies, no build.

     <div class="solsim"></div>

   Optional attributes:
     data-substance="kno3"          kno3 | nacl | kcl | nahco3 (first one shown)
     data-substances="kno3,nacl,kcl" the substance buttons offered
     data-temp="20"                 starting temperature, °C (0–100)
     data-controls="full"           full | simple (no substance or graph buttons)
     data-graph="on"                off starts with the graph hidden
     data-curve="off"               on starts with the true curve showing

   Separation: a beaker of 100 g of water on a hotplate. Add solid a
   spoonful at a time; it dissolves until the solution is saturated, then
   the rest stays at the bottom. Warm it and more dissolves; cool it and
   crystals come back out. "Record" plots the saturated amount on a
   solubility graph, so the class builds the solubility curve (Lessons
   10 and 12, Experiment 5, and the rock-salt EPI).

   The data are the booklet's, per 100 g of water:
     potassium nitrate 13, 32, 64, 110, 169 g at 0, 20, 40, 60, 80 °C
                       (246 g at 100 °C)
     salt              36, 36, 37, 37, 38 (39 at 100 °C)
     potassium chloride 28, 34, 40, 46, 51 (56 at 100 °C)
     sodium bicarbonate 6.9, 9.6, 12.7, 16.5, 19.5 (23.6 at 100 °C;
                       Experiment 5, Dec 2026; it starts to break down
                       above about 50 °C)
   Between the points the solubility follows a smooth (Catmull-Rom)
   curve, the same one drawn on the slides, so potassium nitrate reads
   about 85 g at 50 °C as in Worked Example 12.1.

   Built for the projector first: big buttons, no keyboard shortcuts of
   its own (the deck owns the keys). Runs only while it is on screen.
   ============================================================ */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var SUBST = {
    kno3: { name: 'Potassium nitrate', short: 'KNO₃', pts: [[0, 13], [20, 32], [40, 64], [60, 110], [80, 169], [100, 246]], ymax: 260, ystep: 20, grain: 'needle' },
    nacl: { name: 'Salt', short: 'salt', pts: [[0, 36], [20, 36], [40, 37], [60, 37], [80, 38], [100, 39]], ymax: 60, ystep: 10, grain: 'cube' },
    kcl: { name: 'Potassium chloride', short: 'KCl', pts: [[0, 28], [20, 34], [40, 40], [60, 46], [80, 51], [100, 56]], ymax: 60, ystep: 10, grain: 'cube' },
    nahco3: { name: 'Sodium bicarbonate', short: 'NaHCO₃', pts: [[0, 6.9], [20, 9.6], [40, 12.7], [60, 16.5], [80, 19.5], [100, 23.6]], ymax: 30, ystep: 5, grain: 'cube' }
  };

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
  // Catmull-Rom through the data points (x every 20 °C)
  function solAt(S, T) {
    var p = S.pts, n = p.length;
    T = Math.max(0, Math.min(100, T));
    var i = Math.min(n - 2, Math.floor(T / 20));
    var t = (T - p[i][0]) / (p[i + 1][0] - p[i][0]);
    var y0 = (p[i - 1] || p[i])[1], y1 = p[i][1], y2 = p[i + 1][1], y3 = (p[i + 2] || p[i + 1])[1];
    return 0.5 * ((2 * y1) + (-y0 + y2) * t + (2 * y0 - 5 * y1 + 4 * y2 - y3) * t * t + (-y0 + 3 * y1 - 3 * y2 + y3) * t * t * t);
  }
  function fmt(v) { return (Math.round(v * 10) / 10).toFixed(Math.abs(v - Math.round(v)) < 0.05 ? 0 : 1); }

  function build(host) {
    var d = host.dataset;
    var offered = (d.substances || 'kno3,nacl,kcl').split(',').map(function (x) { return x.trim(); }).filter(function (k) { return SUBST[k]; });
    if (!offered.length) offered = ['kno3'];
    var subKey = SUBST[d.substance] ? d.substance : offered[0];
    var simple = d.controls === 'simple';
    var T0 = isFinite(parseFloat(d.temp)) ? Math.max(0, Math.min(100, parseFloat(d.temp))) : 20;
    var showGraph = d.graph !== 'off', showCurve = d.curve === 'on';
    var S, T, Tshown, added, dissolvedShown, recs, note;

    var readout = h('div', 'sol-readout');
    var stage = h('div', 'sol-stage');
    var controls = h('div', 'sol-controls');
    host.append(readout, stage, controls);
    var pill = h('span', 'sol-state'), tEl = h('span', 'sol-stat'), aEl = h('span', 'sol-stat'), dEl = h('span', 'sol-stat'), uEl = h('span', 'sol-stat');
    readout.append(pill, tEl, aEl, dEl, uEl);

    /* ---------- the beaker ---------- */
    var scene = sv('svg', { viewBox: '0 0 300 330', class: 'sol-scene', role: 'img' });
    stage.appendChild(scene);
    var bath = sv('rect', { x: 34, y: 120, width: 192, height: 172, rx: 14, class: 'sol-bath' }, scene);
    var plate = sv('rect', { x: 40, y: 292, width: 180, height: 20, rx: 4, class: 'sol-plate' }, scene);
    var glow = sv('rect', { x: 52, y: 288, width: 156, height: 6, rx: 3, class: 'sol-glow' }, scene);
    var water = sv('rect', { x: 62, y: 150, width: 136, height: 136, class: 'sol-water' }, scene);
    var grains = sv('g', { class: 'sol-grains' }, scene);
    var parts = sv('g', { class: 'sol-parts' }, scene);
    sv('path', { d: 'M52,90 Q60,90 60,98 V286 H200 V90', class: 'sol-glass' }, scene);
    sv('line', { x1: 66, y1: 150, x2: 194, y2: 150, class: 'sol-surface' }, scene);
    var lab = sv('text', { x: 130, y: 118, class: 'sol-small' }, scene); lab.textContent = '100 g of water';
    // thermometer
    sv('rect', { x: 242, y: 40, width: 18, height: 236, rx: 9, class: 'sol-tube' }, scene);
    var merc = sv('rect', { x: 247, y: 200, width: 8, height: 80, class: 'sol-merc' }, scene);
    sv('circle', { cx: 251, cy: 284, r: 14, class: 'sol-bulb' }, scene);
    var TY = function (t) { return 266 - 2.1 * t; };
    for (var k = 0; k <= 100; k += 10) {
      sv('line', { x1: 230, y1: TY(k), x2: k % 50 === 0 ? 242 : 237, y2: TY(k), class: 'sol-tick' }, scene);
      if (k % 50 === 0) { var tl = sv('text', { x: 226, y: TY(k) + 5, class: 'sol-ticklab' }, scene); tl.textContent = k; }
    }

    /* ---------- the graph ---------- */
    var gWrap = h('div', 'sol-graph');
    var graph = sv('svg', { viewBox: '0 0 440 330', class: 'sol-graphsvg', role: 'img' });
    gWrap.appendChild(graph);
    stage.appendChild(gWrap);
    var GL = 56, GR = 424, GT = 16, GB = 284;
    var axes = sv('g', {}, graph), curveG = sv('g', {}, graph), recG = sv('g', {}, graph), nowG = sv('g', {}, graph);
    var GX = function (t) { return GL + (GR - GL) * t / 100; };
    var GY = function (y) { return GB - (GB - GT) * y / S.ymax; };
    function drawAxes() {
      while (axes.firstChild) axes.removeChild(axes.firstChild);
      for (var x = 0; x <= 100; x += 10) {
        sv('line', { x1: GX(x), y1: GT, x2: GX(x), y2: GB, class: 'sol-grid' }, axes);
        var t = sv('text', { x: GX(x), y: GB + 18, class: 'sol-axlab' }, axes); t.textContent = x;
      }
      for (var y = 0; y <= S.ymax; y += S.ystep) {
        sv('line', { x1: GL, y1: GY(y), x2: GR, y2: GY(y), class: 'sol-grid' }, axes);
        var u = sv('text', { x: GL - 6, y: GY(y) + 5, class: 'sol-axlab is-y' }, axes); u.textContent = y;
      }
      sv('path', { d: 'M' + GL + ',' + GT + ' V' + GB + ' H' + GR, class: 'sol-axis' }, axes);
      var xt = sv('text', { x: (GL + GR) / 2, y: 322, class: 'sol-axtitle' }, axes); xt.textContent = 'temperature (°C)';
      var yt = sv('text', { x: 0, y: 0, class: 'sol-axtitle', transform: 'translate(14,' + ((GT + GB) / 2) + ') rotate(-90)' }, axes);
      yt.textContent = 'solubility (g per 100 g water)';
    }
    function drawCurve() {
      while (curveG.firstChild) curveG.removeChild(curveG.firstChild);
      if (!showCurve) return;
      var dd = '';
      for (var t = 0; t <= 100; t += 2) {
        var y = Math.min(S.ymax, solAt(S, t));
        dd += (t ? ' L' : 'M') + GX(t).toFixed(1) + ',' + GY(y).toFixed(1);
      }
      sv('path', { d: dd, class: 'sol-curve' }, curveG);
    }
    function drawRecs() {
      while (recG.firstChild) recG.removeChild(recG.firstChild);
      recs.forEach(function (r) {
        var x = GX(r[0]), y = GY(Math.min(S.ymax, r[1]));
        sv('path', { d: 'M' + (x - 6) + ',' + (y - 6) + ' l12,12 m0,-12 l-12,12', class: 'sol-cross' }, recG);
      });
    }

    /* ---------- controls ---------- */
    function btn(label, cls, onClick) {
      var b = h('button', 'sol-btn' + (cls ? ' ' + cls : ''), label);
      b.type = 'button';
      b.addEventListener('click', function () { onClick(); refresh(); });
      return b;
    }
    function group(label, kids) {
      var g = h('div', 'sol-group');
      if (label) g.appendChild(h('span', 'sol-lab', label));
      kids.forEach(function (k) { g.appendChild(k); });
      return g;
    }
    var addBtns = [1, 5, 20].map(function (g) { return btn('+ ' + g + ' g', '', function () { added += g; note = ''; }); });
    var coolBtn = btn('Cool −10 °C', 'is-cool', function () { T = Math.max(0, T - 10); note = ''; });
    var heatBtn = btn('Heat +10 °C', 'is-heat', function () { T = Math.min(100, T + 10); note = ''; });
    var recBtn = btn('Record a point', '', function () {
      if (added - solAt(S, T) <= 0.05) { note = 'Not saturated yet: keep adding until some solid stays at the bottom.'; return; }
      if (Math.abs(Tshown - T) > 0.5 || Math.abs(dissolvedShown - Math.min(added, solAt(S, T))) > 0.5) { note = 'Wait for it to settle, then record.'; return; }
      recs = recs.filter(function (r) { return r[0] !== T; });
      recs.push([T, solAt(S, T)]); note = 'Recorded: ' + fmt(solAt(S, T)) + ' g at ' + T + ' °C.';
      drawRecs();
    });
    var resetBtn = btn('↺ Reset', '', function () { reset(); });
    var subBtns = offered.map(function (k) { return btn(SUBST[k].name, '', function () { subKey = k; reset(); }); });
    var graphBtn = btn('Graph', 'is-toggle', function () { showGraph = !showGraph; });
    var curveBtn = btn('Show the curve', 'is-toggle', function () { showCurve = !showCurve; drawCurve(); });
    var clearBtn = btn('Clear points', '', function () { recs = []; drawRecs(); });

    var r1 = h('div', 'sol-row'), r2 = h('div', 'sol-row');
    r1.append(group('Add', addBtns), group('', [coolBtn, heatBtn]), group('', [recBtn, resetBtn]));
    controls.appendChild(r1);
    if (!simple) {
      if (offered.length > 1) r2.appendChild(group('Substance', subBtns));
      r2.appendChild(group('', [graphBtn, curveBtn, clearBtn]));
      controls.appendChild(r2);
    }
    function press(b, on) { b.setAttribute('aria-pressed', on ? 'true' : 'false'); }

    function refresh() {
      offered.forEach(function (k, i) { press(subBtns[i], k === subKey); });
      press(graphBtn, showGraph); press(curveBtn, showCurve);
      gWrap.hidden = !showGraph;
      recBtn.hidden = !showGraph;
      host.classList.toggle('sol-nograph', !showGraph);
      draw();
    }

    /* ---------- drawing ---------- */
    var grainList = [];
    function grainShape(i) {
      var x = 70 + ((i * 37) % 120) + ((i * 13) % 7);
      var row = Math.floor(i / 16);
      var y = 280 - row * 5 - ((i * 7) % 4);
      if (S.grain === 'needle') return 'M' + x + ',' + y + ' l9,-2.5 l0.8,2.6 l-9,2.5 Z';
      return 'M' + x + ',' + (y - 4) + ' h5 v5 h-5 Z';
    }
    function draw() {
      var undis = Math.max(0, added - dissolvedShown);
      var sat = added - solAt(S, T) > 0.05;
      pill.textContent = note || (added === 0 ? 'Pure water' : sat ? 'Saturated' : 'Unsaturated');
      pill.className = 'sol-state' + (note ? ' is-note' : sat ? ' is-sat' : '');
      tEl.innerHTML = 'Temperature <b>' + Math.round(Tshown) + ' °C</b>';
      aEl.innerHTML = 'Added <b>' + fmt(added) + ' g</b>';
      dEl.innerHTML = 'Dissolved <b>' + fmt(dissolvedShown) + ' g</b>';
      uEl.innerHTML = 'At the bottom <b>' + fmt(undis) + ' g</b>';
      // grains: one shape per 1.5 g undissolved, up to a pile
      var want = Math.min(240, Math.round(undis / (S.ymax > 100 ? 1.5 : 0.4)));
      while (grainList.length < want) grainList.push(sv('path', { d: grainShape(grainList.length), class: 'sol-grain' }, grains));
      while (grainList.length > want) grains.removeChild(grainList.pop());
      // dissolved particles, sprinkled through the water (see the invisible)
      var pw = Math.round(60 * Math.min(1, dissolvedShown / S.ymax));
      while (parts.childNodes.length < pw) {
        var n = parts.childNodes.length;
        sv('circle', { cx: 70 + ((n * 53) % 122), cy: 160 + ((n * 29) % 110), r: 2.2, class: 'sol-p' }, parts);
      }
      while (parts.childNodes.length > pw) parts.removeChild(parts.lastChild);
      // thermometer, hotplate, ice bath
      merc.setAttribute('y', TY(Tshown).toFixed(1));
      merc.setAttribute('height', (284 - TY(Tshown)).toFixed(1));
      glow.style.opacity = Math.max(0, (Tshown - 25) / 75).toFixed(2);
      bath.style.opacity = Tshown < 15 ? '1' : '0';
      // graph: where we are now
      while (nowG.firstChild) nowG.removeChild(nowG.firstChild);
      sv('line', { x1: GX(Tshown), y1: GT, x2: GX(Tshown), y2: GB, class: 'sol-now' }, nowG);
      if (added > 0) sv('circle', { cx: GX(Tshown), cy: GY(Math.min(S.ymax, dissolvedShown)), r: 5, class: 'sol-dot' }, nowG);
      scene.setAttribute('aria-label', 'A beaker of 100 g of water at ' + Math.round(Tshown) + ' degrees Celsius with ' + fmt(dissolvedShown) +
        ' g of ' + S.name.toLowerCase() + ' dissolved and ' + fmt(undis) + ' g undissolved at the bottom.');
      graph.setAttribute('aria-label', 'Solubility graph for ' + S.name.toLowerCase() + ', with ' + recs.length + ' points recorded.');
    }

    function reset() {
      S = SUBST[subKey]; T = T0; Tshown = T0; added = 0; dissolvedShown = 0; recs = []; note = '';
      while (grainList.length) grains.removeChild(grainList.pop());
      while (parts.firstChild) parts.removeChild(parts.firstChild);
      drawAxes(); drawCurve(); drawRecs();
      refresh();
    }

    /* ---------- the loop: settles toward the target, only while on screen ---------- */
    var last = 0, raf = 0, visible = false;
    function frame(now) {
      raf = 0;
      if (!visible) return;
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 0.016;
      last = now;
      var moved = false;
      if (Math.abs(Tshown - T) > 0.01) {
        var stepT = 18 * dt;
        Tshown += Math.max(-stepT, Math.min(stepT, T - Tshown)); moved = true;
      }
      var target = Math.min(added, solAt(S, Tshown));
      if (Math.abs(dissolvedShown - target) > 0.01) {
        var rate = Math.max(6, Math.abs(target - dissolvedShown) * 2.2) * dt;
        dissolvedShown += Math.max(-rate, Math.min(rate, target - dissolvedShown)); moved = true;
      }
      if (moved) draw();
      raf = requestAnimationFrame(frame);
    }
    function start() { if (!raf && visible) { last = 0; raf = requestAnimationFrame(frame); } }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) {
        visible = en[0].isIntersecting;
        if (visible) start();
      }).observe(host);
    } else { visible = true; start(); }

    reset();
  }

  function init() {
    var hosts = document.querySelectorAll('.solsim');
    for (var i = 0; i < hosts.length; i++) {
      if (!hosts[i].dataset.solReady) { hosts[i].dataset.solReady = '1'; build(hosts[i]); }
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
