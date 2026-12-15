/* ============================================================
   particlesim.js — THE PARTICLE BOX (optional module)
   Pairs with assets/css/particlesim.css. No dependencies, no build.

     <div class="particlesim"></div>

   Optional attributes:
     data-substance="water"        water | lauric | coconut | wax (first one shown)
     data-substances="water,lauric,coconut,wax"   the substance buttons offered
     data-start="-20"              starting temperature in °C
     data-mode="heat"              heat | cool (which button starts lit)
     data-layout="lab"             lab (box, thermometer, graph, readings)
                                   | scene (box and thermometer only)
     data-controls="full"          full | simple (Heat, Cool, Start, Reset, speed)
     data-numbers="on"             off hides the digital readout and the
                                   table's temperatures: read the thermometer
     data-graph="on"               off starts with the graph hidden
     data-stop="off"               on pauses the clock at every whole minute

   One container of particles and a thermometer. Heat it or let it cool,
   and the temperature follows an energy model with real plateaus: while a
   pure substance melts, freezes or boils, the energy goes into changing
   state, so the temperature stays put. A reading is taken every whole
   minute into the table and plotted on the graph, exactly as in the
   Particle Model experiments (the cooling curve is Experiment 2).

   The particle picture keeps the rules the booklet's diagrams keep:
   - Every particle is the same size and the same colour in every state.
     Particles never grow, shrink or change colour when they are heated.
   - Solid: a regular pattern, touching, vibrating on the spot.
   - Liquid: touching but jumbled, sliding past each other, taking the
     shape of the bottom of the container.
   - Gas: far apart, fast, filling the whole (sealed) container.
   - Hotter means faster in every state. The particles move even when
     the clock is paused: particles are always moving.
   Phase fractions come from the energy model; the picture only shows
   them. Melting takes the least-surrounded solid particles first (the
   corners and top); freezing fills the pattern from the bottom.

   The model, per substance (energy H in "°C of liquid", so cl = 1):
     pure     solid → plateau of Lf at the melting point → liquid →
              plateau of Lv at the boiling point → gas
     mixture  (candle wax) melts over a range of temperatures, so its
              curve has a gentle slope there instead of a plateau
     dH/dt = (P·[heating] − k·m^(2/3)·(T − T_surroundings)) / m
   Water uses real ratios (ice 0.5, steam 0.5, Lf 80, Lv 540) and the
   heating rate of Experiment 2's Task 2.1 data (18 → 97 °C in 10 min).
   Lauric acid cools on the bench (≈ 65 °C, a plateau at 44 °C of about
   5 minutes, then ≈ 37 °C at 12 minutes); its latent heat is set for that
   classroom timescale. Coconut oil (Experiment 2) is a mixture of fats:
   it cools in an ice-water bath at 0 °C (S.bath) and freezes over a range
   from 25 °C (solid below about 25 °C) to 20 °C, so its plateau slopes
   gently: ≈ 40 °C, flattening at about 24–20 °C from 3 to 8 minutes, then
   ≈ 7 °C at 12 minutes. Its latent heat is set for that timescale.
   Doubling the amount doubles m and multiplies the surface by 2^(2/3):
   the same freezing point, a longer plateau, slower cooling.
   ============================================================ */
(function () {
  'use strict';

  var SVGNS = 'http://www.w3.org/2000/svg';

  var SUBST = {
    water: {
      name: 'Water', states: ['ice', 'liquid water', 'steam'],
      mp: 0, bp: 100, lo: -20, hi: 120, major: 20, minor: 5,
      cs: 0.5, cl: 1, cg: 0.5, Lf: 80, Lv: 540, P: 9.5, k: 0.035,
      start: -20, mode: 'heat', vapour: true, freezer: true
    },
    lauric: {
      name: 'Lauric acid', states: ['solid', 'liquid', 'gas'],
      mp: 44, bp: null, lo: 20, hi: 80, major: 10, minor: 2,
      cs: 0.78, cl: 1, Lf: 22, P: 9.4, k: 0.17,
      start: 65, mode: 'cool'
    },
    coconut: {
      name: 'Coconut oil', states: ['solid', 'liquid', 'gas'],
      mixture: true, ts: 20, tl: 25, lo: 0, hi: 50, major: 10, minor: 2,
      cs: 0.78, cl: 1, Lf: 25, P: 9.4, k: 0.22,
      start: 40, mode: 'cool', bath: 0
    },
    wax: {
      name: 'Candle wax', states: ['solid', 'liquid', 'gas'],
      mixture: true, ts: 46, tl: 64, lo: 20, hi: 80, major: 10, minor: 2,
      cs: 0.78, cl: 1, Lf: 30, P: 9.4, k: 0.17,
      start: 75, mode: 'cool'
    }
  };
  var ROOM = 20, FREEZER = -20;
  var SPEEDS = { slow: 0.25, normal: 1, fast: 8 };   /* simulated minutes per second */

  /* ---------- the energy model ---------- */
  function ceff(s) { return (s.cs + s.cl) / 2 + s.Lf / (s.tl - s.ts); }

  /* temperature, fraction solid and fraction gas for an energy H */
  function state(s, H) {
    if (s.mixture) {
      var span = ceff(s) * (s.tl - s.ts);
      if (H <= 0) return { T: s.ts + H / s.cs, fs: 1, fg: 0 };
      if (H <= span) { var T = s.ts + H / ceff(s); return { T: T, fs: 1 - (T - s.ts) / (s.tl - s.ts), fg: 0 }; }
      return { T: s.tl + (H - span) / s.cl, fs: 0, fg: 0 };
    }
    if (H <= 0) return { T: s.mp + H / s.cs, fs: 1, fg: 0 };
    if (H <= s.Lf) return { T: s.mp, fs: 1 - H / s.Lf, fg: 0 };
    var H2 = H - s.Lf;
    if (s.bp == null || H2 <= s.cl * (s.bp - s.mp)) return { T: s.mp + H2 / s.cl, fs: 0, fg: 0 };
    var H3 = H2 - s.cl * (s.bp - s.mp);
    if (H3 <= s.Lv) return { T: s.bp, fs: 0, fg: H3 / s.Lv };
    return { T: s.bp + (H3 - s.Lv) / s.cg, fs: 0, fg: 1 };
  }

  /* the energy of the substance at temperature T (never on a plateau:
     a start temperature exactly at a transition is taken as below it) */
  function energyAt(s, T) {
    if (s.mixture) {
      if (T <= s.ts) return s.cs * (T - s.ts);
      if (T <= s.tl) return ceff(s) * (T - s.ts);
      return ceff(s) * (s.tl - s.ts) + s.cl * (T - s.tl);
    }
    if (T <= s.mp) return s.cs * (T - s.mp);
    if (s.bp == null || T <= s.bp) return s.Lf + s.cl * (T - s.mp);
    return s.Lf + s.cl * (s.bp - s.mp) + s.Lv + s.cg * (T - s.bp);
  }

  /* how fast the particles move: a visual scale, 0 (coldest) to 1 (hottest) */
  function clamp01(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }

  /* ---------- the particle box ---------- */
  var X0 = 22, X1 = 322, YT = 40, YB = 290;        /* inside of the container */
  var R = 11, D = 2 * R;
  var COLS = 8, ROWS = 6, N = COLS * ROWS;
  var CX = (X0 + X1) / 2;
  var G = 900, K = 2600, GAMMA = 5;                 /* px, px/s², spring, damping */

  var SITES = [];                                    /* the solid's pattern, filled bottom-up, centre-out */
  (function () {
    var cols = [];
    for (var c = 0; c < COLS; c++) cols.push(c);
    cols.sort(function (a, b) { return Math.abs(a - (COLS - 1) / 2) - Math.abs(b - (COLS - 1) / 2) || a - b; });
    for (var r = 0; r < ROWS; r++) {
      cols.forEach(function (c) {
        SITES.push({ c: c, r: r, x: CX - COLS * R + R + c * D, y: YB - R - r * D });
      });
    }
  })();

  function el(tag, attrs, cls, text) {
    var e = document.createElementNS(SVGNS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (cls) e.setAttribute('class', cls);
    if (text != null) e.textContent = text;
    return e;
  }
  function h(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function fmtT(T) { var r = Math.round(T); return (r < 0 ? '−' + (-r) : String(r)); }
  function fmtTime(t) {
    var m = Math.floor(t + 1e-9), s = Math.floor((t - m) * 60 + 1e-6);
    return m + ' min ' + (s < 10 ? '0' : '') + s + ' s';
  }

  /* seeded random, so a reset always looks the same */
  function rng(seed) {
    return function () {
      seed = (seed * 1664525 + 1013904223) >>> 0;
      return seed / 4294967296;
    };
  }
  function gauss(rand) {
    var u = rand() || 1e-9, v = rand();
    return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
  }

  function build(host) {
    var d = host.dataset;
    var offered = (d.substances || 'water,lauric,coconut,wax').split(',').map(function (x) { return x.trim(); })
      .filter(function (x) { return SUBST[x]; });
    if (!offered.length) offered = ['water'];
    var layout = d.layout === 'scene' ? 'scene' : 'lab';
    var simple = d.controls === 'simple';
    var showNumbers = d.numbers !== 'off';
    var showGraph = d.graph !== 'off' && layout === 'lab';
    var stopEach = d.stop === 'on';
    var showMarks = false;
    var speedKey = SPEEDS[d.speed] ? d.speed : 'normal';
    var subKey = SUBST[d.substance] ? d.substance : offered[0];
    var amount = 1, freezer = false;

    var S, H, t, mode, running, recs, samples, fracs;
    var p = [];                                      /* particles */
    var siteOf = {};                                 /* site index -> particle index */
    var rand = rng(7);
    var clock = 0;                                   /* real seconds, for the vibration */

    host.classList.add('ps-layout-' + layout);

    /* ---------- DOM ---------- */
    var top = h('div', 'ps-readout');
    var pill = h('span', 'ps-state');
    var tRead = h('span', 'ps-stat');
    var TRead = h('span', 'ps-stat');
    var live = h('span', 'ps-sr'); live.setAttribute('aria-live', 'polite');
    top.append(pill, tRead, TRead, live);

    var stage = h('div', 'ps-stage');
    var scene = el('svg', { viewBox: '0 0 430 340', role: 'img' }, 'ps-scene');
    var graphWrap = h('div', 'ps-graph');
    var graph = el('svg', { viewBox: '0 0 470 340', role: 'img' }, 'ps-graphsvg');
    graphWrap.appendChild(graph);
    stage.append(scene, graphWrap);

    var tableWrap = h('div', 'ps-table');
    var table = h('table');
    var rowT = h('tr'), rowV = h('tr');
    table.append(rowT, rowV);
    tableWrap.appendChild(table);

    var controls = h('div', 'ps-controls');
    host.append(top, stage);
    if (layout === 'lab') host.appendChild(tableWrap);
    host.appendChild(controls);

    /* scene: container, lid, flame, heat-loss arrows, thermometer */
    var gBox = el('g', {});
    gBox.appendChild(el('rect', { x: X0, y: YT, width: X1 - X0, height: YB - YT }, 'ps-inside'));
    var gParts = el('g', {}, 'ps-parts');
    gBox.appendChild(gParts);
    gBox.appendChild(el('path', { d: 'M' + (X0 - 3) + ',' + (YT - 3) + ' V' + (YB + 3) + ' H' + (X1 + 3) + ' V' + (YT - 3) }, 'ps-wall'));
    gBox.appendChild(el('line', { x1: X0 - 9, y1: YT - 4, x2: X1 + 9, y2: YT - 4 }, 'ps-lid'));
    gBox.appendChild(el('text', { x: CX, y: YT - 14 }, 'ps-small', 'sealed container'));
    var flame = el('g', {}, 'ps-flame');
    flame.appendChild(el('path', { d: 'M172,336 C150,330 156,306 172,292 C188,306 194,330 172,336 Z' }, 'ps-flame-out'));
    flame.appendChild(el('path', { d: 'M172,336 C162,332 165,318 172,310 C179,318 182,332 172,336 Z' }, 'ps-flame-in'));
    var loss = el('g', {}, 'ps-loss');
    [[X0 - 6, 150, -1], [X0 - 6, 220, -1], [X1 + 6, 150, 1], [X1 + 6, 220, 1]].forEach(function (a) {
      var x = a[0], y = a[1], s = a[2];
      loss.appendChild(el('path', { d: 'M' + x + ',' + y + ' q' + (s * 8) + ',-6 ' + (s * 16) + ',0 t' + (s * 16) + ',0' }, 'ps-wave'));
      loss.appendChild(el('path', { d: 'M' + (x + s * 40) + ',' + y + ' l' + (-s * 8) + ',-5 v10 z' }, 'ps-wavehead'));
    });
    scene.append(gBox, flame, loss);

    var gTherm = el('g', {});
    scene.appendChild(gTherm);
    var thermFill = null, thermScale = null;

    /* readings and graph state */
    function drawThermometer() {
      while (gTherm.firstChild) gTherm.removeChild(gTherm.firstChild);
      var tx = 368, ty0 = YT - 8, ty1 = YB - 2;
      thermScale = function (T) { return ty1 - (T - S.lo) / (S.hi - S.lo) * (ty1 - ty0 - 8) - 4; };
      gTherm.appendChild(el('rect', { x: tx - 8, y: ty0 - 10, width: 16, height: ty1 - ty0 + 26, rx: 8 }, 'ps-tube'));
      thermFill = el('rect', { x: tx - 3.5, width: 7, y: ty1, height: 0 }, 'ps-mercury');
      gTherm.appendChild(thermFill);
      gTherm.appendChild(el('circle', { cx: tx, cy: ty1 + 22, r: 14 }, 'ps-bulb'));
      for (var v = S.lo; v <= S.hi + 1e-9; v += S.minor) {
        var y = thermScale(v), major = Math.abs(((v - S.lo) / S.major) - Math.round((v - S.lo) / S.major)) < 1e-6;
        gTherm.appendChild(el('line', { x1: tx + 8, y1: y, x2: tx + (major ? 22 : 15), y2: y }, major ? 'ps-tick is-major' : 'ps-tick'));
        if (major) gTherm.appendChild(el('text', { x: tx + 26, y: y + 6 }, 'ps-ticklab', fmtT(v)));
      }
      gTherm.appendChild(el('text', { x: tx, y: 16 }, 'ps-small', '°C'));
    }

    /* graph */
    var GX0 = 62, GX1 = 452, GY0 = 18, GY1 = 286;
    var gAxes = el('g', {}), gMarks = el('g', {}), gCurve = el('path', {}, 'ps-curve'), gPts = el('g', {});
    graph.append(gAxes, gMarks, gCurve, gPts);
    var tMax = 12;
    function niceMax(tt) {
      var steps = [12, 20, 30, 60, 90, 120, 180, 240, 360, 480];
      for (var i = 0; i < steps.length; i++) if (tt <= steps[i]) return steps[i];
      return Math.ceil(tt / 120) * 120;
    }
    function gx(tt) { return GX0 + tt / tMax * (GX1 - GX0); }
    function gy(T) { return GY1 - (T - S.lo) / (S.hi - S.lo) * (GY1 - GY0); }
    function drawAxes() {
      while (gAxes.firstChild) gAxes.removeChild(gAxes.firstChild);
      var xstep = tMax <= 12 ? 2 : tMax <= 30 ? 5 : tMax <= 60 ? 10 : tMax <= 120 ? 20 : 60;
      for (var v = S.lo; v <= S.hi + 1e-9; v += S.major) {
        gAxes.appendChild(el('line', { x1: GX0, y1: gy(v), x2: GX1, y2: gy(v) }, 'ps-grid'));
        gAxes.appendChild(el('text', { x: GX0 - 8, y: gy(v) + 5 }, 'ps-axlab is-y', fmtT(v)));
      }
      for (var u = 0; u <= tMax + 1e-9; u += xstep) {
        gAxes.appendChild(el('line', { x1: gx(u), y1: GY0, x2: gx(u), y2: GY1 }, 'ps-grid'));
        gAxes.appendChild(el('text', { x: gx(u), y: GY1 + 20 }, 'ps-axlab', String(u)));
      }
      gAxes.appendChild(el('path', { d: 'M' + GX0 + ',' + GY0 + ' V' + GY1 + ' H' + GX1 }, 'ps-axis'));
      gAxes.appendChild(el('text', { x: (GX0 + GX1) / 2, y: 332 }, 'ps-axtitle', 'time (minutes)'));
      gAxes.appendChild(el('text', { x: 16, y: (GY0 + GY1) / 2, transform: 'rotate(-90 16 ' + (GY0 + GY1) / 2 + ')' }, 'ps-axtitle', 'temperature (°C)'));
      drawMarks();
    }
    function drawMarks() {
      while (gMarks.firstChild) gMarks.removeChild(gMarks.firstChild);
      if (!showMarks) return;
      var lines = S.mixture ? [[S.ts, 'solid below ' + S.ts + ' °C'], [S.tl, 'liquid above ' + S.tl + ' °C']]
        : [[S.mp, 'melting point ' + fmtT(S.mp) + ' °C']].concat(S.bp != null ? [[S.bp, 'boiling point ' + S.bp + ' °C']] : []);
      lines.forEach(function (l) {
        if (l[0] < S.lo || l[0] > S.hi) return;
        gMarks.appendChild(el('line', { x1: GX0, y1: gy(l[0]), x2: GX1, y2: gy(l[0]) }, 'ps-mark'));
        gMarks.appendChild(el('text', { x: GX1 - 4, y: gy(l[0]) - 6 }, 'ps-marklab', l[1]));
      });
    }
    function drawData() {
      var dd = '';
      for (var i = 0; i < samples.length; i++) dd += (i ? 'L' : 'M') + gx(samples[i][0]).toFixed(1) + ',' + gy(samples[i][1]).toFixed(1);
      gCurve.setAttribute('d', dd);
      while (gPts.firstChild) gPts.removeChild(gPts.firstChild);
      var a = recs.length > 120 ? Math.ceil(recs.length / 120) : 1;   /* thin the crosses on a long run */
      for (var j = 0; j < recs.length; j += a) {
        var x = gx(recs[j].t), y = gy(recs[j].T);
        gPts.appendChild(el('path', { d: 'M' + (x - 5) + ',' + (y - 5) + ' l10,10 m0,-10 l-10,10' }, 'ps-cross'));
      }
    }

    function addCell(row, txt, cls) { var c = h(row === rowT ? 'th' : 'td', cls, txt); row.appendChild(c); return c; }
    function drawTable() {
      rowT.innerHTML = ''; rowV.innerHTML = '';
      addCell(rowT, 'Time (min)', 'ps-head'); addCell(rowV, 'Temperature (°C)', 'ps-head');
      recs.forEach(function (r) { addTableCol(r); });
    }
    function addTableCol(r) {
      addCell(rowT, String(r.t));
      var c = addCell(rowV, showNumbers ? fmtT(r.T) : '');
      c.dataset.v = fmtT(r.T);
      tableWrap.scrollLeft = tableWrap.scrollWidth;
    }

    /* ---------- particles ---------- */
    function placeParticles(f) {
      p = []; siteOf = {}; rand = rng(7);
      var nS = Math.round(f.fs * N), nG = Math.round(f.fg * N), nL = N - nS - nG;
      var i;
      for (i = 0; i < nS; i++) {
        p.push(mk(0, SITES[i].x, SITES[i].y)); p[i].site = i; siteOf[i] = i;
      }
      /* the liquid in loose rows across the bottom (beside any solid) */
      var placed = 0, row = 0;
      while (placed < nL) {
        var y = YB - R - row * (D - 1);
        for (var x = X0 + R + (row % 2) * R; x <= X1 - R && placed < nL; x += D + 0.5) {
          var blocked = false;
          for (var s = 0; s < nS; s++) if (Math.abs(p[s].x - x) < D && Math.abs(p[s].y - y) < D) blocked = true;
          if (blocked) continue;
          p.push(mk(1, x + (rand() - 0.5) * 3, y + (rand() - 0.5) * 3)); placed++;
        }
        row++;
      }
      for (i = 0; i < nG; i++) {
        var q = mk(2, X0 + R + rand() * (X1 - X0 - D), YT + R + rand() * (YB - YT - D) * 0.6);
        var a = rand() * 2 * Math.PI; q.vx = Math.cos(a) * 220; q.vy = Math.sin(a) * 220;
        p.push(q);
      }
      while (gParts.firstChild) gParts.removeChild(gParts.firstChild);
      p.forEach(function (q) { q.node = el('circle', { r: R, cx: q.x, cy: q.y }, 'ps-p'); gParts.appendChild(q.node); });
      for (var k = 0; k < 360; k++) physics(1 / 240);  /* let the liquid settle before it is seen */
    }
    function mk(phase, x, y) {
      return { ph: phase, x: x, y: y, vx: 0, vy: 0, site: -1, dx: x, dy: y, settle: 0, sx: x, sy: y,
               p1: rand() * 6.28, p2: rand() * 6.28, w1: 0.8 + rand() * 0.4, w2: 0.8 + rand() * 0.4 };
    }

    function heatLevel() {                           /* 0..1, for how fast the particles go */
      var T = state(S, H).T;
      return { s: clamp01((T - S.lo) / ((S.mixture ? S.ts : S.mp) - S.lo)),
               l: clamp01((T - (S.mixture ? S.ts : S.mp)) / ((S.bp != null ? S.bp : S.hi) - (S.mixture ? S.ts : S.mp))),
               g: S.bp != null ? clamp01((T - S.bp) / (S.hi - S.bp)) : 0 };
    }

    function solidPos(q, lev) {
      var A = 0.6 + 1.6 * lev.s, w = 2 * Math.PI * (5 + 4 * lev.s);
      var st = SITES[q.site];
      var vx = st.x + A * Math.sin(w * q.w1 * clock + q.p1), vy = st.y + A * Math.sin(w * q.w2 * clock + q.p2);
      if (q.settle > 0) { var k = q.settle; vx = vx * (1 - k) + q.sx * k; vy = vy * (1 - k) + q.sy * k; }
      q.x = vx; q.y = vy;
    }

    function physics(dt) {
      var lev = heatLevel();
      var sig = 18 + 34 * lev.l, vg = 200 + 90 * lev.g;
      var i, j, q, o;
      for (i = 0; i < p.length; i++) {
        q = p[i];
        if (q.ph === 0) { if (q.settle > 0) q.settle = Math.max(0, q.settle - dt * 2.2); solidPos(q, lev); q.vx = q.vy = 0; }
      }
      for (i = 0; i < p.length; i++) {
        q = p[i]; if (q.ph === 0) continue;
        q.ax = 0; q.ay = q.ph === 1 ? G : 0;
      }
      for (i = 0; i < p.length; i++) {
        for (j = i + 1; j < p.length; j++) {
          q = p[i]; o = p[j];
          if (q.ph === 0 && o.ph === 0) continue;
          var dx = o.x - q.x, dy = o.y - q.y;
          if (dx > D || dx < -D || dy > D || dy < -D) continue;
          var dd = Math.sqrt(dx * dx + dy * dy) || 0.01;
          if (dd >= D) continue;
          var f = K * (D - dd), nx = dx / dd, ny = dy / dd;
          if (q.ph === 0) { o.ax += f * nx; o.ay += f * ny; }
          else if (o.ph === 0) { q.ax -= f * nx; q.ay -= f * ny; }
          else { q.ax -= f * nx; q.ay -= f * ny; o.ax += f * nx; o.ay += f * ny; }
        }
      }
      var kick = Math.sqrt(2 * GAMMA * sig * sig * dt);
      for (i = 0; i < p.length; i++) {
        q = p[i]; if (q.ph === 0) continue;
        if (q.ph === 1) {
          q.vx += (q.ax - GAMMA * q.vx) * dt + kick * gauss(rand);
          q.vy += (q.ay - GAMMA * q.vy) * dt + kick * gauss(rand);
          var ls = Math.sqrt(q.vx * q.vx + q.vy * q.vy);
          if (ls > 140) { q.vx *= 140 / ls; q.vy *= 140 / ls; }   /* a liquid slides; it never flies */
        } else {
          q.vx += q.ax * dt; q.vy += q.ay * dt;
          var sp = Math.sqrt(q.vx * q.vx + q.vy * q.vy) || 1;
          var fix = 1 + 0.03 * (vg / sp - 1);       /* nudge every gas particle towards the gas speed */
          q.vx *= fix; q.vy *= fix;
        }
        q.x += q.vx * dt; q.y += q.vy * dt;
        var e = q.ph === 2 ? 1 : 0.3;
        if (q.x < X0 + R) { q.x = X0 + R; q.vx = Math.abs(q.vx) * e; }
        if (q.x > X1 - R) { q.x = X1 - R; q.vx = -Math.abs(q.vx) * e; }
        if (q.y < YT + R) { q.y = YT + R; q.vy = Math.abs(q.vy) * e; }
        if (q.y > YB - R) { q.y = YB - R; q.vy = -Math.abs(q.vy) * e; }
      }
    }

    function neighbours(si) {
      var st = SITES[si], n = 0;
      for (var k in siteOf) {
        var o = SITES[k];
        if (Math.abs(o.c - st.c) + Math.abs(o.r - st.r) === 1) n++;
      }
      return n;
    }
    function count(ph) { var n = 0; p.forEach(function (q) { if (q.ph === ph) n++; }); return n; }

    /* change a few particles' state, towards the fractions the energy model gives */
    function exchange(f) {
      var vap = 0;
      if (S.vapour && f.fs === 0 && f.fg < 1) {
        var T = state(S, H).T;
        vap = 0.12 * Math.pow(clamp01((T - S.mp) / (S.bp - S.mp)), 3);
      }
      var wantS = Math.round(f.fs * N), wantG = Math.round((vap + (1 - vap) * f.fg) * N);
      for (var step = 0; step < 4; step++) {
        var nS = count(0), nG = count(2), i, best, q;
        if (nS > wantS) {                             /* melt the least-surrounded solid particle */
          best = -1;
          for (i = 0; i < p.length; i++) {
            if (p[i].ph !== 0) continue;
            if (best < 0) { best = i; continue; }
            var a = neighbours(p[i].site), b = neighbours(p[best].site);
            if (a < b || (a === b && SITES[p[i].site].r > SITES[p[best].site].r)) best = i;
          }
          q = p[best]; delete siteOf[q.site]; q.site = -1; q.ph = 1;
          q.vx = (rand() - 0.5) * 30; q.vy = 0;
        } else if (nS < wantS && count(1) > 0) {      /* freeze into the next empty place in the pattern */
          var si = -1;
          for (i = 0; i < SITES.length; i++) if (siteOf[i] == null) { si = i; break; }
          best = -1; var bd = 1e9;
          for (i = 0; i < p.length; i++) {
            if (p[i].ph !== 1) continue;
            var dx = p[i].x - SITES[si].x, dy = p[i].y - SITES[si].y, dist = dx * dx + dy * dy;
            if (dist < bd) { bd = dist; best = i; }
          }
          q = p[best]; q.ph = 0; q.site = si; siteOf[si] = best;
          q.sx = q.x; q.sy = q.y; q.settle = 1;
        } else if (nG < wantG && count(1) > 0) {      /* evaporate from the top of the liquid */
          best = -1;
          for (i = 0; i < p.length; i++) if (p[i].ph === 1 && (best < 0 || p[i].y < p[best].y)) best = i;
          q = p[best]; q.ph = 2; q.vx = (rand() - 0.5) * 160; q.vy = -200;
        } else if (nG > wantG) {                      /* condense the lowest gas particle */
          best = -1;
          for (i = 0; i < p.length; i++) if (p[i].ph === 2 && (best < 0 || p[i].y > p[best].y)) best = i;
          q = p[best]; q.ph = 1; q.vy = 0;
        } else break;
      }
      /* solid site bookkeeping uses particle indices; keep it in step */
      siteOf = {};
      p.forEach(function (q2, k) { if (q2.ph === 0) siteOf[q2.site] = k; });
    }

    /* ---------- simulation ---------- */
    function surroundings() { return S.bath != null ? S.bath : freezer && S.freezer ? FREEZER : ROOM; }
    function rate(T) {
      var m = amount;
      return ((mode === 'heat' ? S.P : 0) - S.k * Math.pow(m, 2 / 3) * (T - surroundings())) / m;
    }
    function advance(dtMin) {                         /* step the energy model by dtMin minutes */
      var remaining = dtMin;
      while (remaining > 1e-9) {
        var next = Math.floor(t + 1e-9) + 1;           /* the next whole minute */
        var stp = Math.min(remaining, 0.02, next - t);
        var st = state(S, H);
        H += rate(st.T) * stp;
        t += stp; remaining -= stp;
        if (samples.length === 0 || t - samples[samples.length - 1][0] >= Math.max(0.05, tMax / 400)) samples.push([t, state(S, H).T]);
        if (Math.abs(t - next) < 1e-7) {
          t = next;
          record();
          if (stopEach) { running = false; remaining = 0; }
        }
        var T2 = state(S, H).T;
        if (mode === 'heat' && T2 >= S.hi - 0.5) { running = false; remaining = 0; note = 'Heater off — top of the thermometer'; }
      }
    }
    var note = '';
    function record() {
      var st = state(S, H);
      var r = { t: Math.round(t), T: st.T };
      recs.push(r);
      if (r.t > tMax) { tMax = niceMax(r.t + 1); drawAxes(); }
      if (layout === 'lab') addTableCol(r);
      drawData();
      live.textContent = r.t + ' minutes: ' + Math.round(st.T) + ' degrees Celsius, ' + stateWords(st);
    }

    function stateWords(st) {
      var n = S.states;
      if (S.mixture) {
        if (st.fs >= 1) return 'solid';
        if (st.fs <= 0) return 'liquid';
        return 'partly solid, ' + Math.round((1 - st.fs) * 100) + '% liquid';
      }
      if (st.fs >= 1) return n[0];
      if (st.fs > 0) return (mode === 'cool' ? 'freezing' : 'melting') + ', ' + Math.round((1 - st.fs) * 100) + '% liquid';
      if (st.fg >= 1) return n[2];
      if (st.fg > 0) return (mode === 'cool' ? 'condensing' : 'boiling') + ', ' + Math.round(st.fg * 100) + '% ' + n[2];
      return n[1];
    }

    function reset(newSub) {
      if (newSub) subKey = newSub;
      S = SUBST[subKey];
      var T0 = (subKey === (d.substance || offered[0]) && d.start != null && d.start !== '') ? parseFloat(d.start) : S.start;
      if (!isFinite(T0)) T0 = S.start;
      H = energyAt(S, T0); t = 0; running = false; note = '';
      mode = (subKey === (d.substance || offered[0]) && d.mode) ? d.mode : S.mode;
      recs = []; samples = [[0, state(S, H).T]]; tMax = 12;
      drawThermometer(); drawAxes();
      placeParticles(state(S, H));
      if (layout === 'lab') drawTable();
      record();
      refresh();
    }

    /* ---------- controls ---------- */
    function btn(label, cls, onClick) {
      var b = h('button', 'ps-btn' + (cls ? ' ' + cls : ''), label);
      b.type = 'button';
      b.addEventListener('click', function () { onClick(); refresh(); });
      return b;
    }
    function group(label, buttons) {
      var g = h('div', 'ps-group');
      if (label) g.appendChild(h('span', 'ps-lab', label));
      buttons.forEach(function (b) { g.appendChild(b); });
      return g;
    }
    var subBtns = offered.map(function (k) { return btn(SUBST[k].name, '', function () { reset(k); }); });
    var heatBtn = btn('Heat it', 'is-heat', function () { mode = 'heat'; note = ''; if (state(S, H).T < S.hi - 0.5) running = true; });
    var coolBtn = btn('Let it cool', 'is-cool', function () { mode = 'cool'; note = ''; running = true; });
    var runBtn = btn('Start', 'is-run', function () {
      if (running) { running = false; return; }
      if (mode === 'heat' && state(S, H).T >= S.hi - 0.5) return;
      note = ''; running = true;
    });
    var resetBtn = btn('↺ Reset', '', function () { reset(); });
    var speedBtns = Object.keys(SPEEDS).map(function (k) {
      return btn(k.charAt(0).toUpperCase() + k.slice(1), '', function () { speedKey = k; });
    });
    var stopBtn = btn('Stop each minute', 'is-toggle', function () { stopEach = !stopEach; });
    var numBtn = btn('Show numbers', 'is-toggle', function () {
      showNumbers = !showNumbers;
      Array.prototype.forEach.call(rowV.querySelectorAll('td:not(.ps-head)'), function (c) { c.textContent = showNumbers ? c.dataset.v : ''; });
    });
    var graphBtn = btn('Graph', 'is-toggle', function () { showGraph = !showGraph; });
    var markBtn = btn('Mark the melting point', 'is-toggle', function () { showMarks = !showMarks; drawMarks(); });
    var amtBtns = [1, 2].map(function (m) {
      return btn(m === 1 ? '×1' : '×2', '', function () { amount = m; });
    });
    var placeBtns = [btn('Room 20 °C', '', function () { freezer = false; }),
                     btn('Freezer −20 °C', '', function () { freezer = true; }),
                     btn('Ice water 0 °C', '', function () {})];

    var row1 = h('div', 'ps-row');
    row1.append(group('', [heatBtn, coolBtn, runBtn, resetBtn]), group('Speed', speedBtns));
    controls.appendChild(row1);
    var row2 = h('div', 'ps-row'), row3 = h('div', 'ps-row'), placeGroup = group('Surroundings', placeBtns);
    if (!simple) {
      if (offered.length > 1) row2.appendChild(group('Substance', subBtns));
      row2.appendChild(placeGroup);
      row2.appendChild(group('Amount', amtBtns));
      if (layout === 'lab') row3.append(group('', [stopBtn, numBtn, graphBtn, markBtn]));
      else row3.append(group('', [numBtn, markBtn]));
      controls.append(row2, row3);
    }

    function press(b, on) { b.setAttribute('aria-pressed', on ? 'true' : 'false'); }
    function refresh() {
      offered.forEach(function (k, i) { press(subBtns[i], k === subKey); });
      press(heatBtn, mode === 'heat'); press(coolBtn, mode === 'cool');
      runBtn.textContent = running ? '⏸ Pause' : (t > 0 ? '▶ Resume' : '▶ Start');
      Object.keys(SPEEDS).forEach(function (k, i) { press(speedBtns[i], k === speedKey); });
      press(stopBtn, stopEach); press(numBtn, showNumbers); press(graphBtn, showGraph); press(markBtn, showMarks);
      markBtn.textContent = S.mixture ? 'Mark the melting range' : S.bp != null ? 'Mark melting & boiling points' : 'Mark the melting point';
      amtBtns.forEach(function (b, i) { press(b, amount === i + 1); });
      var bath = S.bath != null;
      placeGroup.hidden = !S.freezer && !bath;
      placeBtns[0].hidden = placeBtns[1].hidden = bath; placeBtns[2].hidden = !bath;
      press(placeBtns[0], !freezer); press(placeBtns[1], freezer); press(placeBtns[2], bath);
      graphWrap.hidden = !showGraph;
      host.classList.toggle('ps-nograph', !showGraph);
      TRead.hidden = !showNumbers;
      draw();
    }

    function draw() {
      var st = state(S, H);
      if (thermFill) {
        var y = thermScale(Math.max(S.lo, Math.min(S.hi, st.T)));
        thermFill.setAttribute('y', y.toFixed(1));
        thermFill.setAttribute('height', (YB + 14 - y).toFixed(1));
      }
      pill.textContent = note || (S.name + ': ' + stateWords(st));
      pill.className = 'ps-state' + (st.fs > 0 && st.fs < 1 || st.fg > 0 && st.fg < 1 ? ' is-change' : '');
      tRead.innerHTML = 'Time <b>' + fmtTime(t) + '</b>';
      TRead.innerHTML = 'Temperature <b>' + fmtT(st.T) + ' °C</b>';
      flame.classList.toggle('is-on', running && mode === 'heat');
      loss.classList.toggle('is-on', running && mode === 'cool');
      for (var i = 0; i < p.length; i++) {
        p[i].node.setAttribute('cx', p[i].x.toFixed(1));
        p[i].node.setAttribute('cy', p[i].y.toFixed(1));
      }
      scene.setAttribute('aria-label', 'A sealed container of ' + S.name.toLowerCase() + ' particles and a thermometer reading ' +
        Math.round(st.T) + ' degrees Celsius. The substance is ' + stateWords(st) + '.');
      graph.setAttribute('aria-label', 'Graph of temperature against time, with ' + recs.length + ' readings plotted.');
    }

    /* ---------- the loop: runs only while the widget is on screen ---------- */
    var last = 0, raf = 0, visible = false;
    function frame(now) {
      raf = 0;
      if (!visible) return;
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 0.016;
      last = now; clock += dt;
      if (running) {
        var wasRunning = running;
        advance(dt * SPEEDS[speedKey]);
        if (wasRunning && !running) refresh();
      }
      var f = state(S, H);
      exchange(f);
      var n = Math.max(1, Math.round(dt * 240));
      for (var k = 0; k < n; k++) physics(dt / n);
      draw();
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
    var hosts = document.querySelectorAll('.particlesim');
    for (var i = 0; i < hosts.length; i++) {
      if (!hosts[i].dataset.psReady) { hosts[i].dataset.psReady = '1'; build(hosts[i]); }
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
