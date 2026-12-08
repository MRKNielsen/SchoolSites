/* ============================================================
   foodweb.js — FOOD WEB KNOCK-OUT (optional module)
   Pairs with assets/css/foodweb.css. No dependencies, no build.

     <div class="foodweb"></div>

   Optional attributes:
     data-web="woodland"      woodland | invaders
     data-controls="full"     full | simple (no mode buttons)

   Ecosystems, Lessons 6 and 9. A food web is drawn as the booklet draws
   it (arrows point the way the energy flows, from the eaten to the
   eater) with a population bar under every species: 100% is its normal
   level. Click a species to knock it out, or, in Disease mode, to hold
   it at 20% of normal (We do 6.2's grasshopper disease, or myxoma for
   rabbits); the rest of the web then settles season by season.
   "invaders" is a Victorian grassland with two introduced species
   waiting at the side, the European rabbit and the red fox: click one
   to bring it in (Lesson 9: competition, predation on prey with no
   defences, and rabbits keeping fox numbers up).

   THE MODEL (keep it honest in any text about it): each species settles
   towards a target set by its food and by what eats it, relative to the
   normal web. Food = the share of its diet still on offer (each prey's
   population × that prey's share of the diet). Being eaten = the
   predators present × how hard each hits it; "naive" prey (bandicoots,
   ground-nesting birds against the fox) are hit 2.5 times as hard.
   Plants are held down by whatever grazes them. It shows directions and
   rough sizes of change, not real counts. Projector first; no keyboard
   shortcuts; runs only while on screen.
   ============================================================ */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var H = 0.6;            // how strongly predation and grazing hold a population down
  var CAP = 220;          // highest population shown, % of normal

  var WEBS = {
    woodland: {
      name: 'Victorian woodland', w: 660, h: 330,
      sp: {
        grass:  { label: 'Wallaby grass', x: 190, y: 296, producer: true },
        euc:    { label: 'Eucalyptus tree', x: 450, y: 296, producer: true },
        roo:    { label: 'Kangaroo', x: 74, y: 192 },
        hopper: { label: 'Grasshopper', x: 228, y: 192 },
        ros:    { label: 'Crimson rosella', x: 384, y: 192 },
        poss:   { label: 'Ringtail possum', x: 560, y: 192 },
        falcon: { label: 'Brown falcon', x: 300, y: 98 },
        owl:    { label: 'Powerful owl', x: 520, y: 98 },
        eagle:  { label: 'Wedge-tailed eagle', x: 172, y: 28 }
      },
      // [prey, predator, share of the predator's diet, strength]
      eats: [['grass', 'roo', 1], ['grass', 'hopper', 1], ['hopper', 'ros', 0.4], ['euc', 'ros', 0.6, 0.5], ['euc', 'poss', 1],
             ['hopper', 'falcon', 0.5], ['ros', 'falcon', 0.5], ['ros', 'owl', 0.4], ['poss', 'owl', 0.6],
             ['roo', 'eagle', 0.6], ['falcon', 'eagle', 0.4]]
    },
    invaders: {
      name: 'Grassland with invaders', w: 660, h: 330,
      sp: {
        grass:  { label: 'Native grasses', x: 250, y: 296, producer: true },
        bug:    { label: 'Beetles and larvae', x: 470, y: 192 },
        roo:    { label: 'Kangaroo', x: 74, y: 192 },
        rabbit: { label: 'European rabbit', x: 240, y: 192, introduced: true, boost: 1.5 },
        band:   { label: 'Bandicoot', x: 400, y: 98 },
        curlew: { label: 'Bush stone-curlew', x: 566, y: 98 },
        eagle:  { label: 'Wedge-tailed eagle', x: 120, y: 28 },
        fox:    { label: 'Red fox', x: 430, y: 28, introduced: true }
      },
      eats: [['grass', 'roo', 1], ['grass', 'bug', 1], ['grass', 'rabbit', 1, 1.5],
             ['bug', 'band', 1], ['bug', 'curlew', 1],
             ['roo', 'eagle', 0.6], ['band', 'eagle', 0.2], ['rabbit', 'eagle', 0.2],
             ['rabbit', 'fox', 0.5], ['band', 'fox', 0.25, 2.5], ['curlew', 'fox', 0.25, 2.5]]
    }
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

  function build(host) {
    var d = host.dataset;
    var W = WEBS[d.web] ? WEBS[d.web] : WEBS.woodland;
    var simple = d.controls === 'simple';
    var ids = Object.keys(W.sp);
    var P = {}, state = {}, mode = 'remove', season = 0, settled = true, F0 = {}, L0 = {};

    // ---- the model ------------------------------------------------------
    function present(i) { return state[i] !== 'absent' && state[i] !== 'removed'; }
    function food(i, pop) {
      var f = 0, any = false;
      W.eats.forEach(function (e) { if (e[1] === i) { any = true; if (present(e[0])) f += e[2] * Math.min(1.5, pop[e[0]] / 100); } });
      return any ? f : 1;
    }
    function load(i, pop, all) {
      var l = 0;
      W.eats.forEach(function (e) {
        if (e[0] !== i) return;
        var on = all ? (all === 'all' || !W.sp[e[1]].introduced) : present(e[1]);
        if (on) l += (e[3] || 1) * (all ? 1 : pop[e[1]] / 100);
      });
      return l;
    }
    function baseline() {
      var full = {};
      ids.forEach(function (i) { full[i] = 100; });
      ids.forEach(function (i) {
        var natural = !W.sp[i].introduced;
        // food on offer in the normal web (introduced species: in the full web)
        var f = 0, any = false;
        W.eats.forEach(function (e) { if (e[1] === i) { any = true; if (natural ? !W.sp[e[0]].introduced : true) f += e[2]; } });
        F0[i] = any ? Math.max(f, 0.05) : 1;
        L0[i] = load(i, full, natural ? 'native' : 'all');
      });
    }
    function target(i, pop) {
      if (!present(i)) return 0;
      if (state[i] === 'disease') return 20;
      var sp = W.sp[i];
      var g = (1 + H * L0[i]) / (1 + H * load(i, pop));
      var t = sp.producer ? 100 * g : 100 * (food(i, pop) / F0[i]) * g;
      return Math.max(0, Math.min(CAP, t));
    }
    function step() {
      var nxt = {}, change = 0;
      ids.forEach(function (i) {
        var t = target(i, P);
        var v = P[i] + 0.22 * (t - P[i]);
        if (v < 1.5 && t < 3) v = 0;
        change = Math.max(change, Math.abs(v - P[i]));
        nxt[i] = v;
      });
      P = nxt;
      season++;
      return change;
    }

    // ---- drawing --------------------------------------------------------
    var readout = h('div', 'fw-readout'), stage = h('div', 'fw-stage'), controls = h('div', 'fw-controls');
    host.append(readout, stage, controls);
    var pill = h('span', 'fw-state'), sEl = h('span', 'fw-stat');
    readout.append(pill, sEl);
    var svg = sv('svg', { viewBox: '0 0 ' + W.w + ' ' + (W.h + 34), class: 'fw-svg', role: 'img' });
    stage.appendChild(svg);
    sv('defs', {}, svg).innerHTML = '<marker id="fw-ah-' + (d.web || 'w') + '" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="fw-ahead"/></marker>';
    var gE = sv('g', {}, svg), gN = sv('g', {}, svg);
    var BW = 140, BH = 30;
    var edges = W.eats.map(function (e) {
      var a = W.sp[e[0]], b = W.sp[e[1]];
      var ang = Math.atan2(b.y - a.y, b.x - a.x);
      function edge(p, out) {   // where the line leaves the eaten box, or arrives under the eater's bar
        var dx = Math.cos(ang) * (out ? 1 : -1), dy = Math.sin(ang) * (out ? 1 : -1);
        var half = dy > 0 ? BH / 2 + 20 : BH / 2 + 4;   // the bar hangs under each box
        var tx = Math.abs(dx) > 1e-6 ? (BW / 2 + 4) / Math.abs(dx) : 1e9, ty = Math.abs(dy) > 1e-6 ? half / Math.abs(dy) : 1e9;
        var t = Math.min(tx, ty);
        return [p.x + dx * t, p.y + dy * t];
      }
      var s = edge(a, true), t = edge(b, false);
      return { e: e, el: sv('line', { x1: s[0], y1: s[1], x2: t[0], y2: t[1], class: 'fw-edge', 'marker-end': 'url(#fw-ah-' + (d.web || 'w') + ')' }, gE) };
    });
    var nodes = {};
    ids.forEach(function (i) {
      var s = W.sp[i];
      var g = sv('g', { class: 'fw-node' + (s.producer ? ' is-producer' : '') + (s.introduced ? ' is-introduced' : ''), tabindex: '0', role: 'button' }, gN);
      sv('rect', { x: s.x - BW / 2, y: s.y - BH / 2, width: BW, height: BH, rx: 8, class: 'fw-box' }, g);
      var t = sv('text', { x: s.x, y: s.y + 5, class: 'fw-label' }, g); t.textContent = s.label;
      sv('rect', { x: s.x - 50, y: s.y + BH / 2 + 4, width: 100, height: 8, rx: 4, class: 'fw-track' }, g);
      var bar = sv('rect', { x: s.x - 50, y: s.y + BH / 2 + 4, width: 50, height: 8, rx: 4, class: 'fw-bar' }, g);
      var nx = s.x - 50 + 100 * 100 / CAP;   // the 100% tick
      sv('line', { x1: nx, y1: s.y + BH / 2 + 2, x2: nx, y2: s.y + BH / 2 + 14, class: 'fw-norm' }, g);
      var pc = sv('text', { x: s.x + 56, y: s.y + BH / 2 + 12, class: 'fw-pc' }, g);
      var mark = sv('text', { x: s.x, y: s.y + 5, class: 'fw-mark' }, g);
      function act() { click(i); }
      g.addEventListener('click', act);
      g.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); act(); } });
      nodes[i] = { g: g, bar: bar, pc: pc, mark: mark, t: t };
    });
    var key = sv('text', { x: 8, y: W.h + 26, class: 'fw-key' }, svg);
    key.textContent = 'Arrows point from the eaten to the eater. Bars: population, % of normal (the tick is 100%).';

    function draw() {
      ids.forEach(function (i) {
        var n = nodes[i], v = P[i], st = state[i];
        var w = Math.min(100, v / CAP * 100);   // 0–220% across the 100 px track
        n.bar.setAttribute('width', w.toFixed(1));
        var cls = 'fw-bar' + (v > 108 ? ' is-up' : v < 92 ? ' is-down' : '');
        n.bar.setAttribute('class', cls);
        n.pc.textContent = st === 'absent' ? '' : Math.round(v) + '%';
        n.g.classList.toggle('is-gone', st === 'removed' || (st !== 'absent' && v < 0.5 && st !== 'disease'));
        n.g.classList.toggle('is-absent', st === 'absent');
        n.g.classList.toggle('is-disease', st === 'disease');
        n.mark.textContent = st === 'removed' ? '✕' : '';
        n.g.setAttribute('aria-label', W.sp[i].label + ': ' + (st === 'absent' ? 'not here; press to introduce' : Math.round(v) + '% of normal' + (st === 'removed' ? ', removed' : st === 'disease' ? ', held at 20% by disease' : '')));
      });
      edges.forEach(function (o) {
        var off = !present(o.e[0]) || !present(o.e[1]) || P[o.e[0]] < 0.5 || P[o.e[1]] < 0.5;
        o.el.setAttribute('class', 'fw-edge' + (off ? ' is-off' : '') + (W.sp[o.e[1]].introduced || W.sp[o.e[0]].introduced ? ' is-intro' : ''));
      });
      // readout: the three biggest changes among the species we didn't touch
      var ch = ids.filter(function (i) { return state[i] === 'normal' && present(i) && !W.sp[i].introduced; })
        .map(function (i) { return [i, P[i] - 100]; })
        .filter(function (x) { return Math.abs(x[1]) >= 5; })
        .sort(function (a, b) { return Math.abs(b[1]) - Math.abs(a[1]); }).slice(0, 3);
      var touched = ids.filter(function (i) { return state[i] === 'removed' || state[i] === 'disease' || (state[i] === 'normal' && W.sp[i].introduced); });
      pill.textContent = !touched.length ? 'The normal web' : settled ? 'Settled after ' + season + ' seasons' : 'Season ' + season + ': the web is changing';
      pill.className = 'fw-state' + (touched.length && !settled ? ' is-run' : '');
      sEl.innerHTML = !touched.length ? 'Click a species to ' + (mode === 'remove' ? 'remove it' : 'hit it with disease (−80%)') + (W.sp[ids.filter(function (i) { return W.sp[i].introduced; })[0]] ? ', or click a grey species to introduce it.' : '.')
        : ch.length ? ch.map(function (x) { return W.sp[x[0]].label + ' <b>' + (x[1] > 0 ? '↑ ' : '↓ ') + Math.abs(Math.round(x[1])) + '%</b>'; }).join(' · ')
        : 'Little change so far';
      svg.setAttribute('aria-label', W.name + ' food web. ' + ids.map(function (i) { return W.sp[i].label + ' ' + (state[i] === 'absent' ? 'not present' : Math.round(P[i]) + '%'); }).join(', ') + '.');
    }

    function click(i) {
      var s = state[i];
      if (W.sp[i].introduced && s === 'absent') state[i] = 'normal';
      else if (s === 'normal') state[i] = mode === 'remove' ? 'removed' : 'disease';
      else state[i] = W.sp[i].introduced && s !== 'disease' ? 'absent' : 'normal';
      if (state[i] === 'normal' && P[i] < 1) P[i] = W.sp[i].introduced ? 5 : 10;
      if (state[i] === 'removed' || state[i] === 'absent') P[i] = 0;
      settled = false; start(); draw(); refresh();
    }
    function reset() {
      ids.forEach(function (i) { state[i] = W.sp[i].introduced ? 'absent' : 'normal'; P[i] = W.sp[i].introduced ? 0 : 100; });
      season = 0; settled = true; draw(); refresh();
    }

    function btn(label, cls, onClick) {
      var b = h('button', 'fw-btn' + (cls ? ' ' + cls : ''), label);
      b.type = 'button';
      b.addEventListener('click', function () { onClick(); refresh(); draw(); });
      return b;
    }
    var remBtn = btn('Remove', 'is-toggle', function () { mode = 'remove'; });
    var disBtn = btn('Disease (−80%)', 'is-toggle', function () { mode = 'disease'; });
    var resetBtn = btn('↺ Reset', '', reset);
    var row = h('div', 'fw-row');
    var g1 = h('div', 'fw-group'); g1.appendChild(h('span', 'fw-lab', 'Click a species to:'));
    g1.append(remBtn, disBtn);
    if (!simple) row.appendChild(g1);
    row.appendChild(resetBtn);
    controls.appendChild(row);
    function refresh() {
      remBtn.setAttribute('aria-pressed', mode === 'remove' ? 'true' : 'false');
      disBtn.setAttribute('aria-pressed', mode === 'disease' ? 'true' : 'false');
    }

    // ---- animation: one season every 0.12 s while it changes --------------
    var raf = 0, visible = false, acc = 0, last = 0;
    function frame(now) {
      raf = 0;
      if (!visible || settled) return;
      var dt = last ? Math.min(0.1, (now - last) / 1000) : 0;
      last = now; acc += dt;
      var moved = false;
      while (acc >= 0.12) {
        acc -= 0.12;
        var c = step(); moved = true;
        if (c < 0.05 || season > 400) { settled = true; break; }
      }
      if (moved) draw();
      if (!settled) raf = requestAnimationFrame(frame);
    }
    function start() { if (!raf && visible && !settled) { last = 0; acc = 0; raf = requestAnimationFrame(frame); } }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) start(); }).observe(host);
    } else { visible = true; }

    ids.forEach(function (i) { state[i] = W.sp[i].introduced ? 'absent' : 'normal'; });
    baseline();
    reset();
    // when a run starts, the season count restarts
    var _click = click;
    click = function (i) { if (settled) season = 0; _click(i); };
  }

  function init() {
    var hosts = document.querySelectorAll('.foodweb');
    for (var i = 0; i < hosts.length; i++) {
      if (!hosts[i].dataset.fwReady) { hosts[i].dataset.fwReady = '1'; build(hosts[i]); }
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
