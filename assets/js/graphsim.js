/* ============================================================
   graphsim.js — GRAPH SEARCH STEP-THROUGH (optional module)
   Pairs with assets/css/graphsim.css. No dependencies, no build.

     <div class="graphsim" data-graph="outpost" data-algo="bfs" data-start="H"></div>

   Attributes:
     data-graph   outpost (the Unit 6 tunnel map, G F P H L M) | review
                  (Lesson 10's A–F graph) | rover (Lesson 11's A–E tracks)
                  | custom, with data-v and data-e:
                    data-v="A:0,0 B:18,8 …"   vertex:x,y in millimetres, y up
                    data-e="A-B:4 A-C:2 …"    edge:weight
     data-algo    bfs | dfs | dijkstra | none (just the graph, for cutting)
     data-start   the start vertex (default the first)
     data-weights on | off   show tunnel lengths (always on for dijkstra)
     data-cut     on: click a tunnel to collapse it (and again to repair)
     data-pick    off: clicking a vertex does not change the start

   Step / Back / Run / Reset move through the search one move at a time.
   Every move matches a row of the booklet's trace tables: BFS visits the
   front of the queue and enqueues its unvisited neighbours; DFS looks at
   the top of the stack and either visits its first unvisited neighbour
   or pops (backtracks); Dijkstra settles the nearest unsettled vertex
   and updates its neighbours. Neighbours are taken in alphabetical
   order, as the booklet asks, so the board and the students' traces
   agree. The queue or stack, the visited set and the visit order are
   written out under the graph; the edges each vertex was first reached
   by are drawn heavy, so the search tree appears as it runs.

   Clicking a vertex makes it the start; with data-cut="on", clicking a
   tunnel collapses it and the search is recomputed — the Lesson 9
   rescue. Colours: waiting in the queue/stack mustard, visited teal,
   the vertex being worked on rust. Generated text, so the host opts out
   of in-lesson search.
   ============================================================ */
(function () {
  'use strict';

  var PRESETS = {
    outpost: { v: 'G:-26,-4 F:-20,18 P:22,18 H:-8,2 L:6,6 M:4,-14',
               e: 'G-F:6 G-H:3 H-L:2 H-M:4 L-M:1 L-F:5 F-P:2 M-P:3' },
    review:  { v: 'A:0,0 B:18,8 C:18,-10 D:36,0 E:54,8 F:54,-10',
               e: 'A-B:4 A-C:2 B-C:1 B-D:5 D-E:3 D-F:6 E-F:2' },
    rover:   { v: 'A:0,0 B:18,10 C:18,-10 D:36,0 E:54,0',
               e: 'A-B:1 A-C:1 B-D:1 C-D:1 D-E:1' }
  };
  var NS = 'http://www.w3.org/2000/svg';

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function sv(tag, attrs) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    return e;
  }
  function parse(vs, es) {
    var V = {}, order = [], E = [];
    vs.trim().split(/\s+/).forEach(function (t) {
      var m = t.split(':'), xy = m[1].split(',');
      V[m[0]] = { x: parseFloat(xy[0]), y: parseFloat(xy[1]) }; order.push(m[0]);
    });
    es.trim().split(/\s+/).forEach(function (t) {
      var m = t.split(':'), ab = m[0].split('-');
      E.push({ a: ab[0], b: ab[1], w: m[1] != null ? parseFloat(m[1]) : 1, key: ab.slice().sort().join('-') });
    });
    return { V: V, order: order, E: E };
  }
  function adjacency(G, cut) {
    var A = {};
    G.order.forEach(function (v) { A[v] = {}; });
    G.E.forEach(function (e) { if (!cut[e.key]) { A[e.a][e.b] = e.w; A[e.b][e.a] = e.w; } });
    Object.keys(A).forEach(function (v) { A[v].__n = Object.keys(A[v]).filter(function (k) { return k !== '__n'; }).sort(); });
    return A;
  }
  function ek(a, b) { return [a, b].sort().join('-'); }

  /* A frame: {cur, wait:[…], visited:{}, order:[], tree:{edgeKey:true}, dist:{}, done:{}, msg} */
  function frames(algo, A, start) {
    var F = [], visited = {}, order = [], tree = {}, dist = {}, done = {};
    function push(o) {
      F.push({ cur: o.cur || null, wait: (o.wait || []).slice(), visited: Object.assign({}, visited),
               order: order.slice(), tree: Object.assign({}, tree), dist: Object.assign({}, dist),
               done: Object.assign({}, done), msg: o.msg });
    }
    var v, n, i;
    if (algo === 'bfs') {
      var q = [start]; visited[start] = true;
      push({ wait: q, msg: 'Start at <b>' + start + '</b>: mark it visited and put it in the queue.' });
      while (q.length) {
        v = q.shift(); order.push(v);
        var added = [];
        A[v].__n.forEach(function (n) {
          if (!visited[n]) { visited[n] = true; q.push(n); tree[ek(v, n)] = true; added.push(n); }
        });
        push({ cur: v, wait: q, msg: 'Dequeue and visit <b>' + v + '</b>. ' +
          (added.length ? 'New neighbours: <b>' + added.join(', ') + '</b> join the back of the queue.' : 'No new neighbours.') });
      }
      push({ wait: [], msg: 'The queue is empty: done. Order: <b>' + order.join(', ') + '</b>.' });
      return F;
    }
    if (algo === 'dfs') {
      var st = [start]; visited[start] = true; order.push(start);
      push({ cur: start, wait: st, msg: 'Start at <b>' + start + '</b>: visit it and push it on the stack.' });
      while (st.length) {
        v = st[st.length - 1];
        n = null;
        for (i = 0; i < A[v].__n.length; i++) if (!visited[A[v].__n[i]]) { n = A[v].__n[i]; break; }
        if (n) {
          visited[n] = true; order.push(n); st.push(n); tree[ek(v, n)] = true;
          push({ cur: n, wait: st, msg: 'At <b>' + v + '</b>: first unvisited neighbour is <b>' + n + '</b>. Visit it and push it.' });
        } else {
          st.pop();
          push({ cur: st.length ? st[st.length - 1] : null, wait: st, msg: 'At <b>' + v + '</b>: no unvisited neighbours, a <b>dead end</b>. Pop it: backtrack.' });
        }
      }
      push({ wait: [], msg: 'The stack is empty: done. Order: <b>' + order.join(', ') + '</b>.' });
      return F;
    }
    if (algo === 'dijkstra') {
      dist[start] = 0;
      var parent = {};
      push({ msg: 'Start <b>' + start + '</b> at distance 0; every other dome is unknown.' });
      while (true) {
        var best = null;
        Object.keys(dist).sort().forEach(function (k) { if (!done[k] && (best === null || dist[k] < dist[best])) best = k; });
        if (best === null) break;
        done[best] = true; order.push(best);
        if (parent[best]) tree[ek(parent[best], best)] = true;
        var ups = [];
        A[best].__n.forEach(function (n) {
          if (done[n]) return;
          var d = dist[best] + A[best][n];
          if (dist[n] === undefined || d < dist[n]) { dist[n] = d; parent[n] = best; ups.push(n + ' &rarr; ' + d); }
        });
        push({ cur: best, msg: 'Settle <b>' + best + '</b> at <b>' + dist[best] + '</b>. ' +
          (ups.length ? 'Update: ' + ups.join(', ') + '.' : 'Nothing shorter through it.') });
      }
      push({ msg: 'Every reachable dome is settled. Settled in the order <b>' + order.join(', ') + '</b>.' });
      return F;
    }
    push({ msg: '' });
    return F;
  }

  function build(host) {
    var preset = PRESETS[host.getAttribute('data-graph') || 'outpost'];
    var G = parse(host.getAttribute('data-v') || (preset && preset.v) || PRESETS.outpost.v,
                  host.getAttribute('data-e') || (preset && preset.e) || PRESETS.outpost.e);
    var algo = host.getAttribute('data-algo') || 'bfs';
    var start = host.getAttribute('data-start') || G.order[0];
    var showW = algo === 'dijkstra' || host.getAttribute('data-weights') === 'on';
    var canCut = host.getAttribute('data-cut') === 'on';
    var canPick = host.getAttribute('data-pick') !== 'off';
    host.setAttribute('data-nosearch', '');
    var cut = {}, F, at = 0, timer = null;

    /* geometry: fit the millimetre coordinates into the viewBox */
    var xs = G.order.map(function (k) { return G.V[k].x; }), ys = G.order.map(function (k) { return G.V[k].y; });
    var minx = Math.min.apply(null, xs), maxx = Math.max.apply(null, xs), miny = Math.min.apply(null, ys), maxy = Math.max.apply(null, ys);
    var s = Math.min(560 / Math.max(maxx - minx, 1), 260 / Math.max(maxy - miny, 1)), pad = 45;
    var W = (maxx - minx) * s + 2 * pad, H = (maxy - miny) * s + 2 * pad;
    function px(k) { return { x: pad + (G.V[k].x - minx) * s, y: pad + (maxy - G.V[k].y) * s }; }

    var svg = sv('svg', { viewBox: '0 0 ' + W.toFixed(0) + ' ' + H.toFixed(0), role: 'img', 'class': 'gs-svg',
      'aria-label': 'Graph with vertices ' + G.order.join(', ') });
    var gE = sv('g', {}), gV = sv('g', {});
    svg.appendChild(gE); svg.appendChild(gV);
    var edgeEls = {}, vertEls = {}, distEls = {};
    G.E.forEach(function (e) {
      var p = px(e.a), q = px(e.b), g = sv('g', { 'class': 'gs-e' });
      var line = sv('line', { x1: p.x, y1: p.y, x2: q.x, y2: q.y, 'class': 'gs-line' });
      var hit = sv('line', { x1: p.x, y1: p.y, x2: q.x, y2: q.y, 'class': 'gs-hit' });
      g.appendChild(line); g.appendChild(hit);
      if (showW) {
        var mx = (p.x + q.x) / 2, my = (p.y + q.y) / 2, dx = q.y - p.y, dy = p.x - q.x, L = Math.hypot(dx, dy) || 1;
        var t = sv('text', { x: mx + dx / L * 14, y: my + dy / L * 14 + 6, 'class': 'gs-w', 'text-anchor': 'middle' });
        t.textContent = e.w; g.appendChild(t);
      }
      var x = sv('text', { x: (p.x + q.x) / 2, y: (p.y + q.y) / 2 + 8, 'class': 'gs-x', 'text-anchor': 'middle' });
      x.textContent = '✕'; g.appendChild(x);
      if (canCut) {
        g.classList.add('is-cuttable');
        g.addEventListener('click', function () { cut[e.key] = !cut[e.key]; recompute(); });
      }
      gE.appendChild(g); edgeEls[e.key] = g;
    });
    G.order.forEach(function (k) {
      var p = px(k), g = sv('g', { 'class': 'gs-v' });
      g.appendChild(sv('circle', { cx: p.x, cy: p.y, r: 22 }));
      var t = sv('text', { x: p.x, y: p.y + 7, 'text-anchor': 'middle' }); t.textContent = k; g.appendChild(t);
      if (algo === 'dijkstra') {
        var d = sv('text', { x: p.x, y: p.y - 30, 'text-anchor': 'middle', 'class': 'gs-d' }); g.appendChild(d); distEls[k] = d;
      }
      if (canPick && algo !== 'none') {
        g.classList.add('is-pickable');
        g.addEventListener('click', function () { start = k; recompute(); });
      }
      gV.appendChild(g); vertEls[k] = g;
    });
    host.appendChild(svg);

    var info = el('div', 'gs-info'), msg = el('p', 'gs-msg'), bar = el('div', 'gs-bar');
    if (algo !== 'none') {
      ['Back', 'Step', 'Run', 'Reset'].forEach(function (t) {
        var b = el('button', 'gs-btn', t); b.type = 'button'; b.setAttribute('data-act', t.toLowerCase()); bar.appendChild(b);
      });
    }
    host.appendChild(info); host.appendChild(msg); host.appendChild(bar);
    var hint = [];
    if (canPick && algo !== 'none') hint.push('click a dome to start there');
    if (canCut) hint.push('click a tunnel to collapse it');
    if (hint.length) host.appendChild(el('p', 'gs-hint', hint.join(' &middot; ').replace(/^./, function (c) { return c.toUpperCase(); }) + '.'));

    function reachable() {
      var A = adjacency(G, cut), seen = {}, q = [start]; seen[start] = true;
      while (q.length) { var v = q.shift(); A[v].__n.forEach(function (n) { if (!seen[n]) { seen[n] = true; q.push(n); } }); }
      return seen;
    }

    function draw() {
      var f = F[at];
      G.E.forEach(function (e) {
        var g = edgeEls[e.key];
        g.classList.toggle('is-cut', !!cut[e.key]);
        g.classList.toggle('is-tree', !!f.tree[e.key]);
      });
      var waiting = {}; f.wait.forEach(function (k) { waiting[k] = true; });
      G.order.forEach(function (k) {
        var g = vertEls[k];
        g.classList.toggle('is-start', k === start);
        g.classList.toggle('is-cur', k === f.cur);
        g.classList.toggle('is-wait', !!waiting[k] && k !== f.cur);
        var vis = algo === 'dijkstra' ? !!f.done[k] : f.order.indexOf(k) >= 0;
        g.classList.toggle('is-done', vis && k !== f.cur);
        if (distEls[k]) distEls[k].textContent = f.dist[k] === undefined ? '?' : f.dist[k];
      });
      var rows = [];
      if (algo === 'bfs') rows.push('<span>Queue <i>(front &rarr; back)</i></span><b>' + (f.wait.join(', ') || 'empty') + '</b>');
      if (algo === 'dfs') rows.push('<span>Stack <i>(bottom &rarr; top)</i></span><b>' + (f.wait.join(', ') || 'empty') + '</b>');
      if (algo === 'bfs' || algo === 'dfs') rows.push('<span>Visited</span><b>' + Object.keys(f.visited).join(', ') + '</b>');
      if (algo !== 'none') rows.push('<span>' + (algo === 'dijkstra' ? 'Settled' : 'Order') + '</span><b>' + (f.order.join(', ') || '&mdash;') + '</b>');
      info.innerHTML = rows.map(function (r) { return '<p>' + r + '</p>'; }).join('');
      var extra = '';
      if (canCut && Object.keys(cut).some(function (k) { return cut[k]; })) {
        var seen = reachable(), lost = G.order.filter(function (k) { return !seen[k]; });
        extra = lost.length ? ' <span class="gs-lost">Cut off from ' + start + ': ' + lost.join(', ') + '.</span>' : ' <span class="gs-ok">Every dome can still be reached from ' + start + '.</span>';
      }
      msg.innerHTML = (f.msg || '') + extra;
      var b = function (a) { return bar.querySelector('[data-act="' + a + '"]'); };
      if (b('back')) { b('back').disabled = at === 0; b('step').disabled = b('run').disabled = at === F.length - 1; }
    }
    function stop() { if (timer) { clearInterval(timer); timer = null; var r = bar.querySelector('[data-act="run"]'); if (r) r.textContent = 'Run'; } }
    function recompute() { stop(); F = frames(algo, adjacency(G, cut), start); at = 0; draw(); }
    bar.addEventListener('click', function (e) {
      var act = e.target.getAttribute && e.target.getAttribute('data-act');
      if (!act) return;
      if (act === 'step') { stop(); if (at < F.length - 1) at++; }
      else if (act === 'back') { stop(); if (at > 0) at--; }
      else if (act === 'reset') { stop(); at = 0; }
      else if (act === 'run') {
        if (timer) { stop(); return; }
        if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) at = F.length - 1;
        else {
          e.target.textContent = 'Pause';
          timer = setInterval(function () { if (at < F.length - 1) at++; if (at >= F.length - 1) stop(); draw(); }, 900);
        }
      }
      draw();
    });
    recompute();
  }

  function init() {
    Array.prototype.forEach.call(document.querySelectorAll('.graphsim'), function (h) {
      if (!h.hasAttribute('data-built')) { h.setAttribute('data-built', ''); build(h); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
