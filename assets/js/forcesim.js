/* ============================================================
   forcesim.js — FORCES AND MOTION (optional module)
   Pairs with assets/css/forcesim.css. No dependencies, no build.

     <div class="forcesim"></div>

   Optional attributes:
     data-right="0"        starting push to the right, N (0–200)
     data-left="0"         starting push to the left, N (0–200)
     data-mass="20"        10 | 20 | 40 kg
     data-friction="off"   on | off (friction 20 N against the motion)
     data-controls="full"  full | simple (no mass or friction buttons)

   A cart on a long, flat track, seen from the side. Two people push it,
   one each way; each push is an arrow drawn to scale (1 px per newton
   on the scene). Friction, when it is on, is a third arrow against the
   motion. The net force is drawn under the cart, with its size and
   direction, and the cart does what Newton's laws say: balanced forces
   keep it still or at a steady speed, an unbalanced force speeds it up
   or slows it down with acceleration = net force ÷ mass. The camera
   follows the cart along a track marked every metre, and a small
   speed–time graph draws the last 12 seconds. Lessons 2, 4 and 5.

   Friction is modelled the simple Year 7 way: when the cart is still it
   balances any push up to 20 N; when the cart moves it is a steady 20 N
   against the motion. A slowing cart stops rather than reversing unless
   the pushes beat friction.

   Built for the projector first: big buttons, no keyboard shortcuts of
   its own (the deck owns the keys). Runs only while it is on screen.
   ============================================================ */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var W = 760, H = 250, GROUND = 196, CART_W = 120, CART_H = 62;
  var PX_PER_M = 60, FRICTION = 20, MAXF = 200, STEP = 10, GRAPH_T = 12;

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
  function fmt(x, dp) {
    var s = Math.abs(x) < Math.pow(10, -dp) / 2 ? (0).toFixed(dp) : x.toFixed(dp);
    return s.replace('-', '−');
  }

  function build(host) {
    var simple = host.getAttribute('data-controls') === 'simple';
    var st = {
      right: clampF(+host.getAttribute('data-right') || 0),
      left: clampF(+host.getAttribute('data-left') || 0),
      mass: [10, 20, 40].indexOf(+host.getAttribute('data-mass')) >= 0 ? +host.getAttribute('data-mass') : 20,
      friction: host.getAttribute('data-friction') === 'on',
      x: 0, v: 0, t: 0, running: false, trace: []
    };
    function clampF(f) { return Math.max(0, Math.min(MAXF, Math.round(f / STEP) * STEP)); }

    host.innerHTML = '';
    var readout = h('div', 'fs-readout'); host.appendChild(readout);
    var stage = h('div', 'fs-stage'); host.appendChild(stage);
    var svg = sv('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'fs-scene', role: 'img',
      'aria-label': 'A cart on a track with force arrows' }, stage);
    var gsvg = sv('svg', { viewBox: '0 0 260 180', class: 'fs-graph', role: 'img',
      'aria-label': 'Speed against time for the last 12 seconds' }, stage);

    // scene: sky, track ticks (moved), ground
    var ticks = sv('g', {}, svg);
    sv('line', { x1: 0, y1: GROUND, x2: W, y2: GROUND, class: 'fs-ground' }, svg);
    var cart = sv('g', {}, svg);
    var cx0 = W / 2 - CART_W / 2;
    sv('rect', { x: cx0, y: GROUND - CART_H - 22, width: CART_W, height: CART_H, rx: 8, class: 'fs-cart' }, cart);
    sv('text', { x: W / 2, y: GROUND - 22 - CART_H / 2 + 6, class: 'fs-cartlab' }, cart);
    var wheels = [];
    [cx0 + 26, cx0 + CART_W - 26].forEach(function (wx) {
      var g = sv('g', {}, cart);
      sv('circle', { cx: wx, cy: GROUND - 12, r: 12, class: 'fs-wheel' }, g);
      sv('line', { x1: wx, y1: GROUND - 22, x2: wx, y2: GROUND - 2, class: 'fs-spoke' }, g);
      wheels.push({ g: g, x: wx });
    });
    var massLab = cart.querySelector('text');
    var arrows = sv('g', {}, svg);
    var netG = sv('g', {}, svg);

    // graph
    sv('line', { x1: 34, y1: 150, x2: 250, y2: 150, class: 'fs-axis' }, gsvg);
    sv('line', { x1: 34, y1: 150, x2: 34, y2: 14, class: 'fs-axis' }, gsvg);
    sv('text', { x: 142, y: 172, class: 'fs-axlab' }, gsvg).textContent = 'time (last 12 s)';
    var ylab = sv('text', { x: 14, y: 82, class: 'fs-axlab', transform: 'rotate(-90 14 82)' }, gsvg);
    ylab.textContent = 'speed (m/s)';
    var ymaxLab = sv('text', { x: 30, y: 20, class: 'fs-axlab is-y' }, gsvg);
    sv('text', { x: 30, y: 154, class: 'fs-axlab is-y' }, gsvg).textContent = '0';
    var trace = sv('polyline', { points: '', class: 'fs-trace' }, gsvg);

    // controls
    var ctl = h('div', 'fs-controls'); host.appendChild(ctl);
    function stepper(label, get, set) {
      var g = h('div', 'fs-step');
      g.appendChild(h('span', 'fs-steplab', label));
      var minus = h('button', 'fs-btn fs-small', '−'); minus.type = 'button';
      var val = h('b', 'fs-val');
      var plus = h('button', 'fs-btn fs-small', '+'); plus.type = 'button';
      minus.setAttribute('aria-label', label + ': less'); plus.setAttribute('aria-label', label + ': more');
      minus.addEventListener('click', function () { set(clampF(get() - STEP)); draw(); });
      plus.addEventListener('click', function () { set(clampF(get() + STEP)); draw(); });
      g.appendChild(minus); g.appendChild(val); g.appendChild(plus);
      ctl.appendChild(g);
      return val;
    }
    var leftVal = stepper('Push left', function () { return st.left; }, function (f) { st.left = f; });
    var rightVal = stepper('Push right', function () { return st.right; }, function (f) { st.right = f; });

    var go = h('button', 'fs-btn fs-go', 'Go'); go.type = 'button';
    go.addEventListener('click', function () { st.running = !st.running; draw(); if (st.running) kick(); });
    ctl.appendChild(go);
    var reset = h('button', 'fs-btn', 'Reset'); reset.type = 'button';
    reset.addEventListener('click', function () { st.x = 0; st.v = 0; st.t = 0; st.trace = []; st.running = false; draw(); });
    ctl.appendChild(reset);

    var massBtns = [], fricBtn = null;
    if (!simple) {
      var mg = h('div', 'fs-group'); mg.appendChild(h('span', 'fs-steplab', 'Mass'));
      [10, 20, 40].forEach(function (m) {
        var b = h('button', 'fs-btn fs-small', m + ' kg'); b.type = 'button';
        b.addEventListener('click', function () { st.mass = m; draw(); });
        mg.appendChild(b); massBtns.push([m, b]);
      });
      ctl.appendChild(mg);
      fricBtn = h('button', 'fs-btn', ''); fricBtn.type = 'button';
      fricBtn.addEventListener('click', function () { st.friction = !st.friction; draw(); });
      ctl.appendChild(fricBtn);
    }

    // physics -------------------------------------------------------
    function forces() {
      var applied = st.right - st.left, fr = 0;
      if (st.friction) {
        if (Math.abs(st.v) > 1e-6) fr = -FRICTION * Math.sign(st.v);
        else fr = Math.abs(applied) <= FRICTION ? -applied : -FRICTION * Math.sign(applied);
      }
      return { applied: applied, fr: fr, net: applied + fr };
    }
    function step(dt) {
      var f = forces(), a = f.net / st.mass, v0 = st.v;
      var v1 = v0 + a * dt;
      if (st.friction && v0 !== 0 && Math.sign(v1) !== Math.sign(v0)) {
        // friction stops the cart; it only reverses if the pushes beat friction
        v1 = 0;
      }
      st.v = v1;
      st.x += (v0 + v1) / 2 * dt;
      st.t += dt;
      st.trace.push([st.t, Math.abs(st.v)]);
      while (st.trace.length && st.trace[0][0] < st.t - GRAPH_T) st.trace.shift();
    }

    // drawing ---------------------------------------------------------
    function arrow(g, x1, x2, y, cls, label, above) {
      if (Math.abs(x2 - x1) < 1) return;
      var dir = Math.sign(x2 - x1), hx = x2 - dir * 14;
      sv('line', { x1: x1, y1: y, x2: hx, y2: y, class: 'fs-shaft ' + cls }, g);
      sv('path', { d: 'M' + x2 + ',' + y + ' L' + hx + ',' + (y - 10) + ' L' + hx + ',' + (y + 10) + ' Z', class: 'fs-head ' + cls }, g);
      if (label) sv('text', { x: (x1 + x2) / 2, y: above ? y - 14 : y + 26, class: 'fs-arrowlab ' + cls }, g).textContent = label;
    }
    function draw() {
      var f = forces();
      // ticks every metre, the camera follows the cart
      while (ticks.firstChild) ticks.removeChild(ticks.firstChild);
      var first = Math.floor((st.x * PX_PER_M - W / 2) / PX_PER_M) - 1;
      for (var m = first; m < first + W / PX_PER_M + 3; m++) {
        var tx = W / 2 + (m - st.x) * PX_PER_M;
        sv('line', { x1: tx, y1: GROUND, x2: tx, y2: GROUND + (m % 5 === 0 ? 16 : 9), class: 'fs-tick' }, ticks);
        if (m % 5 === 0) sv('text', { x: tx, y: GROUND + 34, class: 'fs-ticklab' }, ticks).textContent = String(m).replace('-', '−') + ' m';
      }
      var spin = (st.x * PX_PER_M / 12) * 180 / Math.PI;
      wheels.forEach(function (w) { w.g.setAttribute('transform', 'rotate(' + spin.toFixed(1) + ' ' + w.x + ' ' + (GROUND - 12) + ')'); });
      massLab.textContent = st.mass + ' kg';

      // arrows: pushes from the cart's sides, friction at the wheels
      while (arrows.firstChild) arrows.removeChild(arrows.firstChild);
      var yPush = GROUND - 22 - CART_H / 2, L = cx0, R = cx0 + CART_W;
      if (st.right) arrow(arrows, L - st.right * 0.9, L - 4, yPush, 'is-push', st.right + ' N', true);
      if (st.left) arrow(arrows, R + st.left * 0.9, R + 4, yPush, 'is-push', st.left + ' N', true);
      if (f.fr) {
        var fx = W / 2, len = Math.abs(f.fr) * 0.9;
        arrow(arrows, fx, fx + Math.sign(f.fr) * len, GROUND - 4, 'is-fric', 'friction ' + Math.abs(f.fr) + ' N', false);
      }
      while (netG.firstChild) netG.removeChild(netG.firstChild);
      var yNet = 38;
      if (f.net) arrow(netG, W / 2 - f.net * 0.9 / 2, W / 2 + f.net * 0.9 / 2, yNet, 'is-net', 'net force ' + Math.abs(f.net) + ' N ' + (f.net > 0 ? '→' : '←'), false);
      else sv('text', { x: W / 2, y: yNet + 6, class: 'fs-arrowlab is-net' }, netG).textContent = 'net force 0 N — balanced';

      // readout
      var a = f.net / st.mass, mov;
      if (!f.net) mov = Math.abs(st.v) < 1e-6 ? 'Balanced: it stays still' : 'Balanced: it keeps moving at a steady speed';
      else if (Math.abs(st.v) < 1e-6 || Math.sign(f.net) === Math.sign(st.v)) mov = 'Unbalanced: it speeds up ' + (f.net > 0 ? 'to the right' : 'to the left');
      else mov = 'Unbalanced: it slows down';
      readout.innerHTML = '';
      function stat(lab, val) { var s = h('span', 'fs-stat'); s.appendChild(document.createTextNode(lab + ' ')); s.appendChild(h('b', null, val)); readout.appendChild(s); }
      stat('Net force', Math.abs(f.net) + ' N' + (f.net ? (f.net > 0 ? ' →' : ' ←') : ''));
      stat('Acceleration', fmt(Math.abs(a), 1) + ' m/s²');
      stat('Speed', fmt(Math.abs(st.v), 1) + ' m/s');
      readout.appendChild(h('span', 'fs-state' + (f.net ? ' is-unbal' : ''), mov));

      leftVal.textContent = st.left + ' N';
      rightVal.textContent = st.right + ' N';
      go.textContent = st.running ? 'Pause' : 'Go';
      go.setAttribute('aria-pressed', st.running ? 'true' : 'false');
      massBtns.forEach(function (p) { p[1].setAttribute('aria-pressed', p[0] === st.mass ? 'true' : 'false'); });
      if (fricBtn) { fricBtn.textContent = 'Friction: ' + (st.friction ? 'on' : 'off'); fricBtn.setAttribute('aria-pressed', st.friction ? 'true' : 'false'); }

      // speed–time graph, auto-scaled to a round number
      var vmax = 2;
      st.trace.forEach(function (p) { while (p[1] > vmax) vmax *= 2; });
      ymaxLab.textContent = vmax;
      var t0 = st.t - GRAPH_T;
      trace.setAttribute('points', st.trace.map(function (p) {
        return (34 + (p[0] - t0) / GRAPH_T * 216).toFixed(1) + ',' + (150 - p[1] / vmax * 136).toFixed(1);
      }).join(' '));
    }

    // animation, only while on screen and running
    var visible = false, raf = 0, last = 0;
    function frame(ts) {
      raf = 0;
      if (!visible || !st.running) return;
      var dt = last ? Math.min(0.05, (ts - last) / 1000) : 0;
      last = ts;
      for (var i = 0; i < 4; i++) step(dt / 4);
      draw();
      raf = requestAnimationFrame(frame);
    }
    function kick() { if (!raf && visible && st.running) { last = 0; raf = requestAnimationFrame(frame); } }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) {
        visible = en[0].isIntersecting;
        if (visible) kick();
      }).observe(host);
    } else { visible = true; }
    draw();
  }

  function init() {
    var hosts = document.querySelectorAll('.forcesim');
    for (var i = 0; i < hosts.length; i++) if (!hosts[i].dataset.built) { hosts[i].dataset.built = '1'; build(hosts[i]); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
