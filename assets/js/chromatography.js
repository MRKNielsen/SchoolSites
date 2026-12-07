/* ============================================================
   chromatography.js — PAPER CHROMATOGRAPHY (optional module)
   Pairs with assets/css/chromatography.css. No dependencies, no build.

     <div class="chromsim"></div>

   Optional attributes:
     data-set="black"          black | green | forgery (which inks are spotted)
     data-sets="black,green,forgery"  the set buttons offered
     data-controls="full"      full | simple (Start, Reset and the sets only)

   Separation, Lesson 16: a strip of paper hangs in a beaker of water,
   with ink spots on a pencil start line. Press Start and the solvent
   soaks up the paper; each dye moves a fixed fraction (its Rf) of the
   way the solvent front has travelled, so the spots separate. The sets
   are the booklet's examples: a black ink with yellow, red and violet
   dyes (Worked Example 16.2), a green ink with blue high and yellow low
   (We do 16.2), and pens A, B and C beside the ink from a forged note
   (Task 16.5). Two common mistakes can be switched on: a start line
   drawn in pen (it runs) and a spot below the solvent (it dissolves
   into the beaker). "Show distances" adds the distances in mm and the
   Rf values, for Advanced Topic 5.

   Overlapping dyes multiply, so a spot of three dyes looks dark at the
   start, as real ink does. Built for the projector first; no keyboard
   shortcuts of its own; runs only while it is on screen.
   ============================================================ */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var DYE = { yellow: '#e2b53b', red: '#d0443a', violet: '#7a4fb0', blue: '#2f6fd0', black: '#2b2b2b' };
  var SETS = {
    black: { name: 'Black ink', lanes: [{ label: 'black ink', dyes: [['yellow', 0.22], ['red', 0.5], ['violet', 0.82]] }] },
    green: { name: 'Green ink', lanes: [{ label: 'green ink', dyes: [['yellow', 0.3], ['blue', 0.78]] }] },
    forgery: { name: 'Forged note', lanes: [
      { label: 'A', dyes: [['blue', 0.74], ['red', 0.5]] },
      { label: 'B', dyes: [['black', 0.62]] },
      { label: 'C', dyes: [['blue', 0.74], ['red', 0.5], ['yellow', 0.25]] },
      { label: 'note', dyes: [['blue', 0.74], ['red', 0.5], ['yellow', 0.25]] }] }
  };
  var W = 420, H = 360, PAPER_T = 30, BASE = 280, SOLV = 300, TOPMAX = 46;
  var MM = 0.4;   // mm per svg unit, so a full run is about 90 mm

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

  function build(host) {
    var d = host.dataset;
    var offered = (d.sets || 'black,green,forgery').split(',').map(function (x) { return x.trim(); }).filter(function (k) { return SETS[k]; });
    if (!offered.length) offered = ['black'];
    var setKey = SETS[d.set] ? d.set : offered[0];
    var simple = d.controls === 'simple';
    var running = false, front = 0, penLine = false, lowSpot = false, showFront = true, showDist = false;

    var readout = h('div', 'chr-readout'), stage = h('div', 'chr-stage'), controls = h('div', 'chr-controls');
    host.append(readout, stage, controls);
    var pill = h('span', 'chr-state'), fEl = h('span', 'chr-stat');
    readout.append(pill, fEl);
    var svg = sv('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'chr-svg', role: 'img' });
    stage.appendChild(svg);
    var g = sv('g', {}, svg);

    var spots = [], frontLine, frontLab, wet, penPath, solvent, tint, labels = [], distG;
    var paperL = 60, paperR = 360;

    function laneX(i, n) { return paperL + (paperR - paperL) * (i + 0.5) / n; }
    function startY() { return lowSpot ? SOLV + 14 : BASE; }

    function layout() {
      while (g.firstChild) g.removeChild(g.firstChild);
      var S = SETS[setKey], n = S.lanes.length;
      // rod and paper
      sv('line', { x1: 30, y1: 18, x2: 390, y2: 18, class: 'chr-rod' }, g);
      sv('rect', { x: paperL, y: PAPER_T, width: paperR - paperL, height: 322 - PAPER_T, class: 'chr-paper' }, g);
      wet = sv('rect', { x: paperL, y: SOLV, width: paperR - paperL, height: 0, class: 'chr-wet' }, g);
      // beaker and solvent
      solvent = sv('rect', { x: 36, y: SOLV, width: 348, height: 50, class: 'chr-solvent' }, g);
      tint = sv('rect', { x: 36, y: SOLV, width: 348, height: 50, class: 'chr-tint' }, g);
      sv('path', { d: 'M28,240 Q36,240 36,248 V352 H384 V240', class: 'chr-glass' }, g);
      // start line
      if (penLine) penPath = sv('line', { x1: paperL + 6, y1: startY(), x2: paperR - 6, y2: startY(), class: 'chr-pen' }, g);
      else { penPath = null; sv('line', { x1: paperL + 6, y1: startY(), x2: paperR - 6, y2: startY(), class: 'chr-pencil' }, g); }
      // spots: one ellipse per dye, multiplied together
      spots = [];
      var dg = sv('g', { class: 'chr-dyes' }, g);
      S.lanes.forEach(function (lane, i) {
        lane.dyes.forEach(function (dy) {
          var e = sv('ellipse', { cx: laneX(i, n), cy: startY(), rx: 9, ry: 7, fill: DYE[dy[0]], class: 'chr-dye' }, dg);
          spots.push({ el: e, rf: dy[1], lane: i, colour: dy[0] });
        });
        var t = sv('text', { x: laneX(i, n), y: BASE + 15, class: 'chr-lane' }, g); t.textContent = lane.label;
      });
      if (penPath) spots.push({ el: penPath, rf: 0.6, pen: true });
      frontLine = sv('line', { x1: paperL, y1: SOLV, x2: paperR, y2: SOLV, class: 'chr-front' }, g);
      frontLab = sv('text', { x: paperR + 6, y: SOLV, class: 'chr-frontlab' }, g); frontLab.textContent = 'solvent front';
      distG = sv('g', { class: 'chr-dist' }, g);
    }

    function draw() {
      var fy = SOLV - front;                       // y of the solvent front
      var travel = Math.max(0, startY() - fy);     // how far the front is past the start line
      wet.setAttribute('y', fy.toFixed(1)); wet.setAttribute('height', (SOLV - fy).toFixed(1));
      frontLine.setAttribute('y1', fy.toFixed(1)); frontLine.setAttribute('y2', fy.toFixed(1));
      frontLine.style.opacity = showFront && front > 4 ? '1' : '0';
      frontLab.setAttribute('y', (fy + 5).toFixed(1));
      frontLab.style.opacity = showFront && front > 4 ? '1' : '0';
      var dissolve = lowSpot ? Math.min(1, front / 60) : 0;
      tint.style.opacity = (dissolve * 0.5).toFixed(2);
      spots.forEach(function (s) {
        if (s.pen) {
          var py = startY() - s.rf * travel;
          s.el.setAttribute('y1', py.toFixed(1)); s.el.setAttribute('y2', py.toFixed(1));
          s.el.style.strokeWidth = (2 + travel * 0.05).toFixed(1);
          return;
        }
        var y = startY() - (lowSpot ? 0 : s.rf * travel);
        s.el.setAttribute('cy', y.toFixed(1));
        var spread = lowSpot ? 0 : travel * 0.035;
        s.el.setAttribute('rx', (9 + spread * 0.6).toFixed(1));
        s.el.setAttribute('ry', (7 + spread).toFixed(1));
        s.el.style.opacity = (1 - dissolve).toFixed(2);
      });
      // distances
      while (distG.firstChild) distG.removeChild(distG.firstChild);
      if (showDist && front > 4 && !lowSpot) {
        var fmm = travel * MM;
        var t1 = sv('text', { x: paperL - 6, y: (fy + startY()) / 2, class: 'chr-mm is-front' }, distG);
        t1.textContent = 'front ' + fmm.toFixed(0) + ' mm';
        sv('line', { x1: paperL - 4, y1: fy, x2: paperL - 4, y2: startY(), class: 'chr-bar' }, distG);
        spots.forEach(function (s) {
          if (s.pen) return;
          var dmm = s.rf * travel * MM;
          var nl = SETS[setKey].lanes.length;
          var t = sv('text', { x: laneX(s.lane, nl) + 14 + travel * 0.02, y: (startY() - s.rf * travel + 4).toFixed(1), class: 'chr-mm' }, distG);
          t.textContent = dmm.toFixed(0) + ' mm' + (nl <= 2 && fmm > 10 ? ' · Rf ' + s.rf.toFixed(2) : '');
        });
      }
      var done = front >= SOLV - TOPMAX;
      pill.textContent = lowSpot && front > 30 ? 'The spot dissolved into the solvent!' :
        penLine && front > 40 ? 'The pen line is running too' :
        done ? 'Finished: take the paper out' : running ? 'The solvent is rising' : front > 0 ? 'Paused' : 'Ready';
      pill.className = 'chr-state' + ((lowSpot && front > 30) || (penLine && front > 40) ? ' is-warn' : '');
      fEl.innerHTML = 'Solvent front <b>' + (Math.max(0, travel) * MM).toFixed(0) + ' mm</b> above the start line';
      svg.setAttribute('aria-label', 'A strip of chromatography paper in a beaker of water, with ' + SETS[setKey].name.toLowerCase() +
        ' spotted on the start line. The solvent has risen ' + (travel * MM).toFixed(0) + ' millimetres above the line.');
    }

    function btn(label, cls, onClick) {
      var b = h('button', 'chr-btn' + (cls ? ' ' + cls : ''), label);
      b.type = 'button';
      b.addEventListener('click', function () { onClick(); refresh(); });
      return b;
    }
    function group(label, kids) {
      var gr = h('div', 'chr-group');
      if (label) gr.appendChild(h('span', 'chr-lab', label));
      kids.forEach(function (k) { gr.appendChild(k); });
      return gr;
    }
    var runBtn = btn('▶ Start', 'is-run', function () { if (front >= SOLV - TOPMAX) return; running = !running; });
    var resetBtn = btn('↺ Reset', '', function () { reset(); });
    var setBtns = offered.map(function (k) { return btn(SETS[k].name, '', function () { setKey = k; reset(); }); });
    var penBtn = btn('Start line in pen', 'is-toggle', function () { penLine = !penLine; reset(); });
    var lowBtn = btn('Spot below the solvent', 'is-toggle', function () { lowSpot = !lowSpot; reset(); });
    var frontBtn = btn('Mark the solvent front', 'is-toggle', function () { showFront = !showFront; });
    var distBtn = btn('Show distances', 'is-toggle', function () { showDist = !showDist; });

    var r1 = h('div', 'chr-row'), r2 = h('div', 'chr-row');
    r1.append(group('', [runBtn, resetBtn]), group('Inks', setBtns));
    controls.appendChild(r1);
    if (!simple) { r2.append(group('Mistakes', [penBtn, lowBtn]), group('', [frontBtn, distBtn])); controls.appendChild(r2); }
    function press(b, on) { b.setAttribute('aria-pressed', on ? 'true' : 'false'); }
    function refresh() {
      runBtn.textContent = running ? '⏸ Pause' : front > 0 && front < SOLV - TOPMAX ? '▶ Resume' : '▶ Start';
      offered.forEach(function (k, i) { press(setBtns[i], k === setKey); });
      press(penBtn, penLine); press(lowBtn, lowSpot); press(frontBtn, showFront); press(distBtn, showDist);
      draw();
    }
    function reset() { running = false; front = 0; layout(); refresh(); }

    var last = 0, raf = 0, visible = false;
    function frame(now) {
      raf = 0;
      if (!visible) return;
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 0.016;
      last = now;
      if (running) {
        // fast at first, slowing as it climbs, like real paper
        var left = (SOLV - TOPMAX) - front;
        front += Math.max(4, left * 0.12) * dt * 2.2;
        if (front >= SOLV - TOPMAX) { front = SOLV - TOPMAX; running = false; refresh(); }
        draw();
      }
      raf = requestAnimationFrame(frame);
    }
    function start() { if (!raf && visible) { last = 0; raf = requestAnimationFrame(frame); } }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) start(); }).observe(host);
    } else { visible = true; start(); }
    reset();
  }

  function init() {
    var hosts = document.querySelectorAll('.chromsim');
    for (var i = 0; i < hosts.length; i++) {
      if (!hosts[i].dataset.chrReady) { hosts[i].dataset.chrReady = '1'; build(hosts[i]); }
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
