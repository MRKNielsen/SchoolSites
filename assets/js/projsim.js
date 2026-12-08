/* ============================================================
   projsim.js — PROJECTILE RANGE (optional module)
   Pairs with assets/css/projsim.css. No dependencies, no build.

     <div class="projsim"></div>

   Optional attributes:
     data-angle="45"          launch angle, degrees (0–90, steps of 5)
     data-speed="10"          launch speed, m/s (0.5–25; steps of 0.5 up to 10, then 1)
     data-height="0"          launch height, m (one of data-heights)
     data-heights="0,0.8,1.8" the height buttons offered
     data-air="off"           on | off (air resistance on a small clay ball)
     data-controls="full"     full | simple (no height or air buttons)

   A ball launched from a ledge (or the ground) at a chosen angle and
   speed, drawn to scale with the same scale across and up, so the
   shape of every path is true. Each launch leaves its path, a landing
   mark and a row in the table: angle, speed, height, range and time of
   flight. With no air the numbers are the booklet's: R = v² sin(2θ) ÷ g
   on flat ground, t = √(2h ÷ g) for a level launch off a ledge, and
   g = 9.8 m/s². Air resistance (a drag force that grows with speed²,
   sized for an 8 g clay ball) shows why a real launch falls short.
   Lesson 12, Advanced Forces Topic 7 and the trebuchet investigation.

   Built for the projector first: big buttons, no keyboard shortcuts of
   its own (the deck owns the keys). Runs only while it is on screen.
   ============================================================ */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var W = 760, H = 300, X0 = 60, Y0 = 262, PW = 670, PH = 228;
  var G = 9.8, K = 0.017, MAXROWS = 6;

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
  function nice(x) {
    var p = Math.pow(10, Math.floor(Math.log10(x))), m = x / p;
    var steps = [1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10];
    for (var i = 0; i < steps.length; i++) if (m <= steps[i] + 1e-9) return steps[i] * p;
    return 10 * p;
  }
  function tickStep(x) {
    var p = Math.pow(10, Math.floor(Math.log10(x))), m = x / p;
    return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 5 ? 5 : 10) * p;
  }
  function m2(x) { return x < 10 ? x.toFixed(2) : x.toFixed(1); }

  // one flight, in metres and seconds; points every 0.01 s
  function fly(v, deg, h0, air) {
    var th = deg * Math.PI / 180, vx = v * Math.cos(th), vy = v * Math.sin(th);
    var x = 0, y = h0, t = 0, dt = 0.001, pts = [[0, h0, 0]], top = h0, next = 0.01;
    for (var n = 0; n < 200000; n++) {
      var ax = 0, ay = -G;
      if (air) { var sp = Math.sqrt(vx * vx + vy * vy); ax -= K * sp * vx; ay -= K * sp * vy; }
      var nx = x + vx * dt, ny = y + vy * dt;
      vx += ax * dt; vy += ay * dt; t += dt;
      if (ny <= 0 && t > 0) {
        var f = y / (y - ny);                    // land exactly on the ground
        x = x + (nx - x) * f; t = t - dt + dt * f; y = 0;
        pts.push([x, 0, t]);
        break;
      }
      x = nx; y = ny; if (y > top) top = y;
      if (t >= next) { pts.push([x, y, t]); next += 0.01; }
    }
    if (!air && h0 === 0) {                       // the booklet's exact values on flat ground
      x = v * v * Math.sin(2 * th) / G; t = 2 * v * Math.sin(th) / G;
      pts[pts.length - 1] = [x, 0, t];
    }
    return { pts: pts, range: x, time: t, top: top };
  }

  function build(host) {
    var simple = host.getAttribute('data-controls') === 'simple';
    var heights = (host.getAttribute('data-heights') || '0,0.8,1.8').split(',').map(Number);
    var st = {
      angle: Math.max(0, Math.min(90, Math.round((+(host.getAttribute('data-angle') || 45)) / 5) * 5)),
      speed: Math.max(0.5, Math.min(25, Math.round(2 * +(host.getAttribute('data-speed') || 10)) / 2)),
      height: +(host.getAttribute('data-height') || 0),
      air: host.getAttribute('data-air') === 'on',
      shots: [], flying: null
    };
    if (heights.indexOf(st.height) < 0) st.height = heights[0];

    host.innerHTML = '';
    var readout = h('div', 'pj-readout'); host.appendChild(readout);
    var stage = h('div', 'pj-stage'); host.appendChild(stage);
    var svg = sv('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'pj-scene', role: 'img',
      'aria-label': 'A ball launched at an angle, with its path and range' }, stage);
    var axisG = sv('g', {}, svg);
    var pathsG = sv('g', {}, svg);
    var aimG = sv('g', {}, svg);
    var ball = sv('circle', { r: 7, class: 'pj-ball', cx: -20, cy: -20 }, svg);
    var tableWrap = h('div', 'pj-tablewrap'); stage.appendChild(tableWrap);

    var ctl = h('div', 'pj-controls'); host.appendChild(ctl);
    function stepper(label, get, set, unit) {
      var g = h('div', 'pj-step');
      g.appendChild(h('span', 'pj-steplab', label));
      var minus = h('button', 'pj-btn pj-small', '−'); minus.type = 'button';
      var val = h('b', 'pj-val');
      var plus = h('button', 'pj-btn pj-small', '+'); plus.type = 'button';
      minus.setAttribute('aria-label', label + ': less'); plus.setAttribute('aria-label', label + ': more');
      minus.addEventListener('click', function () { set(-1); draw(); });
      plus.addEventListener('click', function () { set(1); draw(); });
      g.appendChild(minus); g.appendChild(val); g.appendChild(plus);
      ctl.appendChild(g);
      return val;
    }
    var angVal = stepper('Angle', null, function (d) { st.angle = Math.max(0, Math.min(90, st.angle + 5 * d)); });
    var spdVal = stepper('Speed', null, function (d) {
      var stp = d > 0 ? (st.speed < 10 ? 0.5 : 1) : (st.speed <= 10 ? 0.5 : 1);
      st.speed = Math.max(0.5, Math.min(25, st.speed + d * stp));
    });
    var hBtns = [], airBtn = null;
    if (!simple && heights.length > 1) {
      var hg = h('div', 'pj-group'); hg.appendChild(h('span', 'pj-steplab', 'Height'));
      heights.forEach(function (hv) {
        var b = h('button', 'pj-btn pj-small', String(hv) + ' m'); b.type = 'button';
        b.addEventListener('click', function () { st.height = hv; draw(); });
        hg.appendChild(b); hBtns.push([hv, b]);
      });
      ctl.appendChild(hg);
    }
    var launch = h('button', 'pj-btn pj-go', 'Launch'); launch.type = 'button';
    launch.addEventListener('click', function () {
      var f = fly(st.speed, st.angle, st.height, st.air);
      f.angle = st.angle; f.speed = st.speed; f.height = st.height; f.air = st.air;
      st.shots.push(f);
      if (st.shots.length > 12) st.shots.shift();
      st.flying = { f: f, t0: 0 };
      draw(); kick();
    });
    ctl.appendChild(launch);
    if (!simple) {
      airBtn = h('button', 'pj-btn', ''); airBtn.type = 'button';
      airBtn.addEventListener('click', function () { st.air = !st.air; draw(); });
      ctl.appendChild(airBtn);
    }
    var clear = h('button', 'pj-btn', 'Clear'); clear.type = 'button';
    clear.addEventListener('click', function () { st.shots = []; st.flying = null; draw(); });
    ctl.appendChild(clear);

    var scale = 10;
    function sx(x) { return X0 + x * scale; }
    function sy(y) { return Y0 - y * scale; }
    function rescale() {
      var cur = fly(st.speed, st.angle, st.height, false);
      var xn = Math.max(2, cur.range), yn = Math.max(1, cur.top);
      st.shots.forEach(function (s) { xn = Math.max(xn, s.range); yn = Math.max(yn, s.top); });
      var xmax = nice(xn * 1.08);
      scale = Math.min(PW / xmax, PH / (yn * 1.1));
    }

    function draw() {
      rescale();
      // axes: ground and a metre scale chosen to fit
      while (axisG.firstChild) axisG.removeChild(axisG.firstChild);
      sv('line', { x1: 20, y1: Y0, x2: W - 10, y2: Y0, class: 'pj-ground' }, axisG);
      var span = (W - 10 - X0) / scale, stepM = tickStep(span / 8);
      for (var m = 0; m <= span + 1e-9; m += stepM) {
        sv('line', { x1: sx(m), y1: Y0, x2: sx(m), y2: Y0 + 8, class: 'pj-tick' }, axisG);
        sv('text', { x: sx(m), y: Y0 + 24, class: 'pj-ticklab' }, axisG).textContent = (+m.toFixed(2)) + ' m';
      }
      if (st.height > 0) {
        sv('rect', { x: X0 - 46, y: sy(st.height), width: 46, height: st.height * scale, class: 'pj-ledge' }, axisG);
        sv('text', { x: X0 - 23, y: sy(st.height / 2) + 5, class: 'pj-ledgelab' }, axisG).textContent = st.height + ' m';
      }

      // every path so far; the newest is darkest
      while (pathsG.firstChild) pathsG.removeChild(pathsG.firstChild);
      st.shots.forEach(function (s, i) {
        var last = i === st.shots.length - 1;
        var done = !(st.flying && st.flying.f === s);
        var pts = done ? s.pts : s.pts.filter(function (p) { return p[2] <= st.flying.t; });
        sv('polyline', { points: pts.map(function (p) { return sx(p[0]).toFixed(1) + ',' + sy(p[1]).toFixed(1); }).join(' '),
          class: 'pj-path' + (last ? ' is-last' : '') + (s.air ? ' is-air' : '') }, pathsG);
        if (done) {
          sv('line', { x1: sx(s.range), y1: Y0 - 9, x2: sx(s.range), y2: Y0 + 9, class: 'pj-land' + (last ? ' is-last' : '') }, pathsG);
          if (last) sv('text', { x: sx(s.range), y: Y0 - 30, class: 'pj-landlab' }, pathsG).textContent = m2(s.range) + ' m';
        }
      });

      // the launcher: an arrow at the launch angle
      while (aimG.firstChild) aimG.removeChild(aimG.firstChild);
      var th = st.angle * Math.PI / 180, ax = sx(0), ay = sy(st.height), len = 46;
      var ex = ax + len * Math.cos(th), ey = ay - len * Math.sin(th);
      sv('line', { x1: ax, y1: ay, x2: ex, y2: ey, class: 'pj-aim' }, aimG);
      sv('path', { d: 'M' + ax + ',' + ay + ' L' + (ax + 30) + ',' + ay, class: 'pj-ref' }, aimG);
      if (st.angle > 0 && st.angle < 90) {
        var r = 22, a2 = th;
        sv('path', { d: 'M' + (ax + r) + ',' + ay + ' A' + r + ',' + r + ' 0 0 0 ' + (ax + r * Math.cos(a2)).toFixed(1) + ',' + (ay - r * Math.sin(a2)).toFixed(1), class: 'pj-arc' }, aimG);
      }
      sv('text', { x: ex + 8, y: ey - 6, class: 'pj-aimlab' }, aimG).textContent = st.angle + '°';
      if (!st.flying) { ball.setAttribute('cx', ax); ball.setAttribute('cy', ay); }

      // readout: the last launch
      readout.innerHTML = '';
      var s = st.shots[st.shots.length - 1];
      function stat(lab, val) { var e = h('span', 'pj-stat'); e.appendChild(document.createTextNode(lab + ' ')); e.appendChild(h('b', null, val)); readout.appendChild(e); }
      if (s && !st.flying) {
        stat('Range', m2(s.range) + ' m');
        stat('Time of flight', s.time.toFixed(2) + ' s');
        stat('Highest point', m2(s.top) + ' m');
        if (s.air) readout.appendChild(h('span', 'pj-state', 'with air resistance'));
      } else {
        readout.appendChild(h('span', 'pj-state is-note', st.flying ? 'In the air…' : 'Choose an angle and a speed, then launch'));
      }

      // table of launches, newest first
      tableWrap.innerHTML = '';
      var tb = h('table', 'pj-table');
      var hd = h('tr');
      ['Angle (°)', 'Speed (m/s)', 'Height (m)', 'Range (m)', 'Time (s)'].forEach(function (t) { hd.appendChild(h('th', null, t)); });
      tb.appendChild(hd);
      st.shots.slice(-MAXROWS).reverse().forEach(function (q) {
        var tr = h('tr', q.air ? 'is-air' : null);
        [q.angle, q.speed, q.height, m2(q.range) + (q.air ? '*' : ''), q.time.toFixed(2)].forEach(function (v) { tr.appendChild(h('td', null, String(v))); });
        tb.appendChild(tr);
      });
      if (!st.shots.length) { var tr0 = h('tr'); var td0 = h('td', 'pj-empty', 'No launches yet'); td0.colSpan = 5; tr0.appendChild(td0); tb.appendChild(tr0); }
      tableWrap.appendChild(tb);
      if (st.shots.some(function (q) { return q.air; })) tableWrap.appendChild(h('p', 'pj-foot', '* with air resistance'));

      angVal.textContent = st.angle + '°';
      spdVal.textContent = st.speed + ' m/s';
      hBtns.forEach(function (p) { p[1].setAttribute('aria-pressed', p[0] === st.height ? 'true' : 'false'); });
      if (airBtn) { airBtn.textContent = 'Air resistance: ' + (st.air ? 'on' : 'off'); airBtn.setAttribute('aria-pressed', st.air ? 'true' : 'false'); }
      launch.disabled = !!st.flying;
    }

    // animation of the newest flight, in real time, only while on screen
    var visible = false, raf = 0, last = 0;
    function frame(ts) {
      raf = 0;
      if (!st.flying) return;
      if (!visible) { st.flying = null; draw(); return; }
      var dt = last ? Math.min(0.05, (ts - last) / 1000) : 0;
      last = ts;
      st.flying.t = (st.flying.t || 0) + dt;
      var f = st.flying.f, p = f.pts[f.pts.length - 1];
      for (var i = 0; i < f.pts.length; i++) if (f.pts[i][2] >= st.flying.t) { p = f.pts[i]; break; }
      if (st.flying.t >= f.time) { st.flying = null; draw(); ball.setAttribute('cx', sx(f.range)); ball.setAttribute('cy', sy(0) - 7); return; }
      draw();
      ball.setAttribute('cx', sx(p[0])); ball.setAttribute('cy', sy(p[1]) - (p[1] === 0 ? 7 : 0));
      raf = requestAnimationFrame(frame);
    }
    function kick() { if (!raf && st.flying) { last = 0; st.flying.t = 0; raf = requestAnimationFrame(frame); } }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { visible = en[0].isIntersecting; }).observe(host);
    } else { visible = true; }
    draw();
  }

  function init() {
    var hosts = document.querySelectorAll('.projsim');
    for (var i = 0; i < hosts.length; i++) if (!hosts[i].dataset.built) { hosts[i].dataset.built = '1'; build(hosts[i]); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
