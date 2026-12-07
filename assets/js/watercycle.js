/* ============================================================
   watercycle.js — THE WATER CYCLE IN A BAG (optional module)
   Pairs with assets/css/watercycle.css. No dependencies, no build.

     <div class="wcbag"></div>

   Optional attributes:
     data-bags="both"        both (a bag on a sunny window AND one in a
                             dark cupboard, as in Experiment 1) | sunny
     data-controls="full"    full | simple (Start, Reset, speed, sunshine)
     data-sun="80"           starting sunshine, 0 (thick cloud) to 100
     data-stop="on"          off: don't pause at 9 am each day
     data-labels="off"       on: start with the water-cycle labels shown

   Water Cycle and Resources, Experiment 1: 100 mL of coloured water in a
   sealed bag taped to a window, and a second bag in a cupboard. The clock
   starts at 9 am on Day 0 and runs through days and nights; by default it
   stops at 9 am each day, the start of the Science lesson, so the class
   can observe and record, then resume.

   The model:
   - The Sun warms the water at the bottom more than the plastic at the
     top, so water evaporates below and the vapour condenses on the cooler
     plastic above. Net flux (mL per hour) = K × (sat(Twater) − sat(Ttop)),
     with sat(T) = e^(0.068 (T − 20)) — air holds about 7% more water
     vapour per degree. Full sun moves about 0.15 mL an hour, so a sunny
     day puts roughly 1 mL on the plastic.
   - Sunshine follows the day: none before 6 am or after 8 pm, highest at
     1 pm, scaled by the Sunshine slider. The cupboard bag gets no sun,
     only a 0.1 °C difference from the room, so it fogs very slowly.
   - Condensed water appears as droplets near the top: some new, most
     growing the ones already there. Touching droplets merge. A droplet
     bigger than about 6.5 px is too heavy to hold on and runs down the
     plastic, sweeping up others, back into the water (precipitation and
     collection). The droplets are clear: the colouring stays behind.
   - So the water at the bottom hardly changes all week: the same water
     goes round and round. Every number shown comes from this model.

   Built for the projector first: big buttons, no keyboard shortcuts of
   its own (the deck owns the keys). Runs only while it is on screen.
   ============================================================ */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var VW = 300, VH = 400;
  var BAG = { l: 46, r: 254, t: 46, b: 372 };
  var ML_PX = 0.9;              // height of 1 mL of water in the bag, px
  var R3 = 32000;               // droplet volume (mL) = r^3 / R3
  var R_SLIDE = 6.5, R_NEW = 1.3, MAX_DROPS = 420;
  var K = 0.095;                // mL per hour per unit of saturation difference
  var SPEEDS = { slow: 1 / 1.5, fast: 4 };   // simulated hours per real second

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
  function sat(T) { return Math.exp(0.068 * (T - 20)); }
  function vol(r) { return r * r * r / R3; }
  function rad(v) { return Math.cbrt(v * R3); }
  function daylight(hours) {
    var hh = ((9 + hours) % 24 + 24) % 24;
    return hh > 6 && hh < 20 ? Math.sin(Math.PI * (hh - 6) / 14) : 0;
  }
  function clockText(hours) {
    var day = Math.floor((9 + hours) / 24);
    var hh = Math.floor(((9 + hours) % 24 + 24) % 24);
    var mm = Math.floor((((9 + hours) % 1) + 1) % 1 * 60 / 10) * 10;
    var ap = hh < 12 ? 'am' : 'pm', h12 = hh % 12 === 0 ? 12 : hh % 12;
    return 'Day ' + day + ' · ' + h12 + ':' + (mm < 10 ? '0' : '') + mm + ' ' + ap;
  }
  function fmt(v) { return v.toFixed(1).replace('-0.0', '0.0'); }

  function build(host) {
    var d = host.dataset;
    var both = (d.bags || 'both') !== 'sunny';
    var simple = d.controls === 'simple';
    var sun0 = isFinite(parseFloat(d.sun)) ? Math.max(0, Math.min(100, parseFloat(d.sun))) : 80;
    var stopDaily = d.stop !== 'off';
    var showLabels = d.labels === 'on';
    var showVapour = false;
    var speedKey = 'slow', running = false, t = 0, sun = sun0 / 100, note = '';

    host.classList.add('wc-' + (both ? 'both' : 'one'));
    var top = h('div', 'wc-readout');
    var clockEl = h('span', 'wc-clock'), weatherEl = h('span', 'wc-weather');
    top.append(clockEl, weatherEl);
    var stage = h('div', 'wc-stage');
    var controls = h('div', 'wc-controls');
    host.append(top, stage, controls);

    /* ---------- one bag ---------- */
    function makeBag(kind) {
      var B = { kind: kind, W: 100, drops: [], vap: [], held: 0 };
      var fig = h('figure', 'wc-bag wc-' + kind);
      var svg = sv('svg', { viewBox: '0 0 ' + VW + ' ' + VH, class: 'wc-svg', role: 'img' });
      // surroundings
      if (kind === 'sunny') {
        B.sky = sv('rect', { x: 0, y: 0, width: VW, height: VH, class: 'wc-sky' }, svg);
        B.sunDisc = sv('g', { class: 'wc-sun' }, svg);
        sv('circle', { cx: 276, cy: 22, r: 12 }, B.sunDisc);
        for (var a = 0; a < 8; a++) {
          var an = a * Math.PI / 4;
          sv('line', { x1: 276 + 16 * Math.cos(an), y1: 22 + 16 * Math.sin(an), x2: 276 + 22 * Math.cos(an), y2: 22 + 22 * Math.sin(an) }, B.sunDisc);
        }
        sv('path', { d: 'M4,4 H296 V396 H4 Z M150,4 V396 M4,206 H296', class: 'wc-frame' }, svg);
      } else {
        sv('rect', { x: 0, y: 0, width: VW, height: VH, class: 'wc-cupboard' }, svg);
        sv('line', { x1: 0, y1: 386, x2: VW, y2: 386, class: 'wc-shelf' }, svg);
      }
      // the bag
      var outline = 'M' + BAG.l + ',' + (BAG.t + 8) + ' Q' + BAG.l + ',' + BAG.t + ' ' + (BAG.l + 8) + ',' + BAG.t +
        ' H' + (BAG.r - 8) + ' Q' + BAG.r + ',' + BAG.t + ' ' + BAG.r + ',' + (BAG.t + 8) +
        ' Q' + (BAG.r + 7) + ',' + ((BAG.t + BAG.b) / 2) + ' ' + (BAG.r - 2) + ',' + (BAG.b - 12) +
        ' Q' + (BAG.r - 4) + ',' + BAG.b + ' ' + (BAG.r - 16) + ',' + BAG.b +
        ' H' + (BAG.l + 16) + ' Q' + (BAG.l + 4) + ',' + BAG.b + ' ' + (BAG.l + 2) + ',' + (BAG.b - 12) +
        ' Q' + (BAG.l - 7) + ',' + ((BAG.t + BAG.b) / 2) + ' ' + BAG.l + ',' + (BAG.t + 8) + ' Z';
      var clipId = 'wcclip' + Math.random().toString(36).slice(2, 8);
      var cp = sv('clipPath', { id: clipId }, sv('defs', {}, svg));
      sv('path', { d: outline }, cp);
      sv('path', { d: outline, class: 'wc-film' }, svg);
      var inner = sv('g', { 'clip-path': 'url(#' + clipId + ')' }, svg);
      B.water = sv('path', { class: 'wc-water' }, inner);
      // marker drawings from the method: a sun and a cloud near the top, waves near the bottom
      var mk = sv('g', { class: 'wc-marker' }, inner);
      sv('circle', { cx: 92, cy: 92, r: 13 }, mk);
      for (var m = 0; m < 8; m++) {
        var mm = m * Math.PI / 4;
        sv('line', { x1: 92 + 18 * Math.cos(mm), y1: 92 + 18 * Math.sin(mm), x2: 92 + 25 * Math.cos(mm), y2: 92 + 25 * Math.sin(mm) }, mk);
      }
      sv('path', { d: 'M170,104 a12,12 0 0 1 10,-18 a16,16 0 0 1 30,-2 a12,12 0 0 1 12,20 Z' }, mk);
      sv('path', { d: 'M72,276 q12,-9 24,0 t24,0 t24,0 t24,0 t24,0 t24,0' }, mk);
      B.vapG = sv('g', { class: 'wc-vapour' }, inner);
      B.dropG = sv('g', { class: 'wc-drops' }, inner);
      sv('path', { d: outline, class: 'wc-edge' }, svg);
      sv('path', { d: 'M' + (BAG.l + 4) + ',' + (BAG.t + 9) + ' H' + (BAG.r - 4), class: 'wc-zip' }, svg);
      if (kind === 'sunny') {
        sv('rect', { x: BAG.l - 16, y: BAG.t - 10, width: 44, height: 20, rx: 2, class: 'wc-tape', transform: 'rotate(-28 ' + (BAG.l + 6) + ' ' + BAG.t + ')' }, svg);
        sv('rect', { x: BAG.r - 28, y: BAG.t - 10, width: 44, height: 20, rx: 2, class: 'wc-tape', transform: 'rotate(28 ' + (BAG.r - 6) + ' ' + BAG.t + ')' }, svg);
      }
      // labels for the water cycle (sunny bag only)
      if (kind === 'sunny') {
        B.labels = sv('g', { class: 'wc-labels' }, svg);
        var L = B.labels;
        [[96, 0], [126, 1], [156, 0]].forEach(function (p) {
          sv('path', { d: 'M' + p[0] + ',262 q-8,-14 0,-28 q8,-14 0,-28 q-8,-14 0,-26', class: 'wc-larrow' }, L);
          sv('path', { d: 'M' + (p[0] - 6) + ',186 L' + p[0] + ',176 L' + (p[0] + 6) + ',186 Z', class: 'wc-lhead' }, L);
        });
        sv('path', { d: 'M232,150 V238', class: 'wc-larrow' }, L);
        sv('path', { d: 'M226,232 L232,244 L238,232 Z', class: 'wc-lhead' }, L);
        [['Condensation', 150, 150], ['Evaporation', 128, 224], ['Precipitation', 214, 272], ['Collection', 150, 330]].forEach(function (q) {
          var tx = sv('text', { x: q[1], y: q[2], class: 'wc-ltext' }, L);
          tx.textContent = q[0];
        });
      }
      fig.appendChild(svg);
      var cap = h('figcaption', 'wc-cap');
      cap.appendChild(h('span', 'wc-where', kind === 'sunny' ? 'On the sunny window' : 'In the cupboard'));
      B.wEl = h('span', 'wc-stat'); B.hEl = h('span', 'wc-stat');
      cap.append(B.wEl, B.hEl);
      fig.appendChild(cap);
      stage.appendChild(fig);
      B.svg = svg;
      return B;
    }
    var bags = [makeBag('sunny')];
    if (both) bags.push(makeBag('cupboard'));

    function surfaceY(B) { return BAG.b - 8 - B.W * ML_PX; }

    /* ---------- condensation into droplets ---------- */
    function condense(B, dm, rate) {
      if (dm <= 0) return;
      var stat = B.drops.filter(function (q) { return !q.slide; });
      // fast condensation starts many new droplets; slow condensation mostly
      // grows the few already there
      var toNew = stat.length < 8 ? dm : dm * 0.28 * Math.min(1, rate / 0.05);
      var toGrow = dm - toNew;
      var v0 = vol(R_NEW);
      B.nucl = (B.nucl || 0) + toNew;
      while (B.nucl >= v0 && B.drops.length < MAX_DROPS) {
        B.nucl -= v0;
        var u = Math.random();
        B.drops.push({ x: BAG.l + 10 + Math.random() * (BAG.r - BAG.l - 20), y: BAG.t + 20 + 150 * u * u, v: v0, slide: false, sp: 0 });
      }
      if (B.drops.length >= MAX_DROPS) { toGrow += B.nucl; B.nucl = 0; }
      if (toGrow > 0 && stat.length) {
        var area = 0;
        stat.forEach(function (q) { q.r = rad(q.v); area += q.r * q.r; });
        stat.forEach(function (q) { q.v += toGrow * q.r * q.r / area; });
      }
    }
    function merges(B) {
      var D = B.drops, cell = {}, S = 14;
      D.forEach(function (q) { q.r = rad(q.v); q.dead = false; });
      for (var i = 0; i < D.length; i++) {
        var q = D[i];
        if (q.dead) continue;
        var cx = Math.floor(q.x / S), cy = Math.floor(q.y / S);
        for (var gx = cx - 1; gx <= cx + 1; gx++) for (var gy = cy - 1; gy <= cy + 1; gy++) {
          var list = cell[gx + ',' + gy];
          if (!list) continue;
          for (var j = 0; j < list.length; j++) {
            var o = list[j];
            if (o.dead || o === q) continue;
            var dx = o.x - q.x, dy = o.y - q.y, rr = o.r + q.r;
            if (dx * dx + dy * dy < rr * rr * 0.81) {
              // the bigger one (or the moving one) takes the other
              var keep = (q.slide || q.v >= o.v) ? q : o, gone = keep === q ? o : q;
              keep.v += gone.v; keep.r = rad(keep.v); gone.dead = true;
              if (gone.slide) { keep.slide = true; keep.sp = Math.max(keep.sp, gone.sp); }
            }
          }
        }
        if (!q.dead) (cell[cx + ',' + cy] = cell[cx + ',' + cy] || []).push(q);
      }
      B.drops = D.filter(function (q) { return !q.dead; });
    }
    function slide(B, dtReal) {
      var sy = surfaceY(B);
      B.drops.forEach(function (q) {
        if (!q.slide && rad(q.v) > R_SLIDE) { q.slide = true; q.sp = 30; }
        if (q.slide) {
          q.sp = Math.min(150, q.sp + 260 * dtReal);
          q.y += q.sp * dtReal;
          q.x += Math.sin(q.y * 0.07) * 0.25;
          if (q.y + rad(q.v) >= sy) { B.W += q.v; q.dead = true; }
        }
      });
      B.drops = B.drops.filter(function (q) { return !q.dead; });
    }

    /* ---------- the model, per simulated hour ---------- */
    function temps(B, hours) {
      if (B.kind === 'cupboard') return { w: 20.1, top: 20 };
      var s = sun * daylight(hours);
      return { w: 20 + 16 * s, top: 20 + 5 * s, s: s };
    }
    function advance(dh) {
      var steps = Math.max(1, Math.ceil(dh / 0.05));
      for (var k = 0; k < steps; k++) {
        var hh = t + dh * k / steps;
        bags.forEach(function (B) {
          var T = temps(B, hh);
          var dm = K * Math.max(0, sat(T.w) - sat(T.top)) * dh / steps;
          B.W -= dm;
          B.flux = dm / (dh / steps);
          condense(B, dm, B.flux);
        });
      }
      var before = Math.floor(t / 24 + 1e-9);   // t = 0 is 9 am on Day 0
      t += dh;
      if (stopDaily && Math.floor(t / 24 + 1e-9) > before) {
        t = Math.floor(t / 24 + 1e-9) * 24;       // 9:00 am exactly
        running = false; note = 'Paused at 9 am: time to observe and record';
      }
    }

    /* ---------- vapour (only when shown): particles you can't really see ---------- */
    function vapour(B, dtReal) {
      var sy = surfaceY(B), want = showVapour ? 10 + Math.min(40, (B.flux || 0) * 260) : 0;
      while (B.vap.length < want) {
        B.vap.push({ x: BAG.l + 14 + Math.random() * (BAG.r - BAG.l - 28), y: BAG.t + 20 + Math.random() * (sy - BAG.t - 24), node: sv('circle', { r: 2.4, class: 'wc-vp' }, B.vapG) });
      }
      while (B.vap.length > want) { var g = B.vap.pop(); g.node.remove(); }
      var lift = Math.min(70, (B.flux || 0) * 500);
      B.vap.forEach(function (p) {
        p.x += (Math.random() - 0.5) * 120 * dtReal;
        p.y += ((Math.random() - 0.5) * 120 - lift) * dtReal;
        if (p.x < BAG.l + 8) p.x = BAG.l + 8; if (p.x > BAG.r - 8) p.x = BAG.r - 8;
        if (p.y < BAG.t + 16) { p.y = sy - 4; p.x = BAG.l + 14 + Math.random() * (BAG.r - BAG.l - 28); }
        if (p.y > sy - 3) p.y = sy - 3;
        p.node.setAttribute('cx', p.x.toFixed(1)); p.node.setAttribute('cy', p.y.toFixed(1));
      });
    }

    /* ---------- drawing ---------- */
    function draw() {
      var dl = daylight(t), s = sun * dl;
      clockEl.innerHTML = '<b>' + clockText(t) + '</b>';
      var w = dl === 0 ? 'Night' : sun < 0.2 ? 'Cloudy' : sun < 0.6 ? 'Partly sunny' : 'Sunny';
      weatherEl.textContent = note || w;
      weatherEl.className = 'wc-weather' + (note ? ' is-note' : '');
      bags.forEach(function (B) {
        if (B.sky) {
          B.sky.style.opacity = '1';
          B.sky.setAttribute('class', 'wc-sky' + (dl === 0 ? ' is-night' : ''));
          B.sky.style.fillOpacity = (0.35 + 0.65 * Math.max(dl, 0.15)).toFixed(2);
          B.sunDisc.style.opacity = s.toFixed(2);
        }
        var sy = surfaceY(B);
        B.water.setAttribute('d', 'M' + (BAG.l - 10) + ',' + sy.toFixed(1) + ' H' + (BAG.r + 10) + ' V' + (BAG.b + 4) + ' H' + (BAG.l - 10) + ' Z');
        while (B.dropG.childNodes.length < B.drops.length) sv('circle', { class: 'wc-drop' }, B.dropG);
        while (B.dropG.childNodes.length > B.drops.length) B.dropG.removeChild(B.dropG.lastChild);
        for (var i = 0; i < B.drops.length; i++) {
          var q = B.drops[i], n = B.dropG.childNodes[i];
          n.setAttribute('cx', q.x.toFixed(1)); n.setAttribute('cy', q.y.toFixed(1));
          n.setAttribute('r', Math.max(0.9, rad(q.v)).toFixed(2));
        }
        var held = B.drops.reduce(function (a, q) { return a + q.v; }, 0);
        B.wEl.innerHTML = 'Water at the bottom <b>' + fmt(B.W) + ' mL</b>';
        B.hEl.innerHTML = 'On the plastic <b>' + fmt(held) + ' mL</b>';
        if (B.labels) B.labels.style.display = showLabels ? '' : 'none';
        var many = B.drops.length > 150 ? 'many droplets' : B.drops.length > 20 ? 'some droplets' : B.drops.length ? 'a few tiny droplets' : 'no droplets';
        B.svg.setAttribute('aria-label', 'A sealed bag of blue water ' + (B.kind === 'sunny' ? 'taped to a window' : 'in a dark cupboard') +
          '. ' + fmt(B.W) + ' mL of water at the bottom and ' + many + ' on the plastic.');
      });
    }

    /* ---------- controls ---------- */
    function btn(label, cls, onClick) {
      var b = h('button', 'wc-btn' + (cls ? ' ' + cls : ''), label);
      b.type = 'button';
      b.addEventListener('click', function () { onClick(); refresh(); });
      return b;
    }
    function group(label, kids) {
      var g = h('div', 'wc-group');
      if (label) g.appendChild(h('span', 'wc-lab', label));
      kids.forEach(function (k) { g.appendChild(k); });
      return g;
    }
    var runBtn = btn('▶ Start', 'is-run', function () { note = ''; running = !running; });
    var resetBtn = btn('↺ Reset', '', function () { reset(); });
    var speedBtns = Object.keys(SPEEDS).map(function (k) { return btn(k === 'slow' ? 'Slow' : 'Fast', '', function () { speedKey = k; }); });
    var stopBtn = btn('Stop at 9 am each day', 'is-toggle', function () { stopDaily = !stopDaily; });
    var vapBtn = btn('Show water vapour', 'is-toggle', function () { showVapour = !showVapour; });
    var labBtn = btn('Label the water cycle', 'is-toggle', function () { showLabels = !showLabels; });
    var range = h('input', 'wc-range');
    range.type = 'range'; range.min = 0; range.max = 100; range.step = 5; range.value = sun0;
    range.setAttribute('aria-label', 'Sunshine');
    range.addEventListener('input', function () { sun = range.value / 100; draw(); });
    var sunG = h('div', 'wc-group wc-sungroup');
    sunG.append(h('span', 'wc-lab', 'Sunshine'), h('span', 'wc-end', 'cloudy'), range, h('span', 'wc-end', 'full sun'));

    var row1 = h('div', 'wc-row'), row2 = h('div', 'wc-row');
    row1.append(group('', [runBtn, resetBtn]), group('Speed', speedBtns), sunG);
    controls.appendChild(row1);
    if (!simple) {
      row2.append(group('', [stopBtn, vapBtn, labBtn]));
      controls.appendChild(row2);
    }
    function press(b, on) { b.setAttribute('aria-pressed', on ? 'true' : 'false'); }
    function refresh() {
      runBtn.textContent = running ? '⏸ Pause' : (t > 0.01 ? '▶ Resume' : '▶ Start');
      Object.keys(SPEEDS).forEach(function (k, i) { press(speedBtns[i], k === speedKey); });
      press(stopBtn, stopDaily); press(vapBtn, showVapour); press(labBtn, showLabels);
      draw();
    }
    function reset() {
      t = 0; running = false; note = '';
      bags.forEach(function (B) {
        B.W = 100; B.drops = []; B.nucl = 0; B.flux = 0;
        B.vap.forEach(function (p) { p.node.remove(); }); B.vap = [];
      });
      refresh();
    }

    /* ---------- the loop: runs only while the widget is on screen ---------- */
    var last = 0, raf = 0, visible = false, mergeTick = 0;
    function frame(now) {
      raf = 0;
      if (!visible) return;
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 0.016;
      last = now;
      if (running) {
        advance(dt * SPEEDS[speedKey]);
        if (!running) refresh();
      }
      bags.forEach(function (B) {
        slide(B, dt);
        if (++mergeTick % 3 === 0 || B.drops.some(function (q) { return q.slide; })) merges(B);
        vapour(B, dt);
      });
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
    var hosts = document.querySelectorAll('.wcbag');
    for (var i = 0; i < hosts.length; i++) {
      if (!hosts[i].dataset.wcReady) { hosts[i].dataset.wcReady = '1'; build(hosts[i]); }
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
