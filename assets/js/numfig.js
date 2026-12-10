/* ==========================================================================
   numfig.js — number figures for the Year 7 Mathematics decks
   --------------------------------------------------------------------------
   Optional deck module (link after deck.js, defer). Two jobs:

   1. Draws <div class="numfig" data-kind="…" data-fig='{…}'></div> as SVG.
        numberline  {min, max, step, w?, span?:[a,b],
                     marks?:[{at, label?, c?}]}
        numsys      {sys:"egyptian"|"babylonian"|"roman", n, s?, h?, fs?,
                     showval?:false}
        frainbow    {factors:[…], cap?}   factor pairs as nested arcs
        hops        {step, count, cap?}   multiples as hops on a line
        farray      {rows, cols}          dot array
        frect       {rows, cols}          rectangle: sides, then area
        frel        {n}                   factors <= n <= multiples
        seq         {terms:[…], label}    terms joined by +d / ×r arrows
        ftree       {tree:{v, children}}  factor tree, primes ringed
        fbar        {n, k, label?}        bar in n equal parts, k shaded
        fbars       {bars:[{name,n,k}]}   bars of equal length, one per row
        fnl         {max, den, marks:[[a,b]]}  fraction number line
        fgrid       {cols, rows, a, c, top?, left?}  area model for a product
        dtype       {}                    data types: categorical / numerical …
        dotplot     {min, max, data:[…], cap?}
        bars        {labels, values, cap?}     column graph
        linegraph   {labels, values, cap?}
        sector      {parts:[{label, frac}]}    pie with a legend
        divbar      {parts:[{label, pct}]}     divided bar graph
        intline     integer number line with jumps (Directed Numbers; see below)
        counters    +/− counters and zero pairs (Directed Numbers)
      (the statistics kinds take "stages":[…] to group marks into steps)
      Add "staged": true and data-steps-for="#steps" to build the figure
      part by part with its steps.
      data-w="220" draws the figure 220px wide (in a .graph-card.fit, the
      plate shrinks to it); without it the figure fills its plate.
      A mark's c is a token name — "accent", "warm" (accent-warm), "neg",
      "pos", "ink" — never a hex, so figures follow the theme and the dark
      scheme. Colours go in style="", because a presentation attribute
      can't hold var().

   2. Written working that builds with its step list: a .colcalc, or an
      svg.algo (drawn by the Whole Numbers build), carrying
      data-steps-for="#ex1", with marks in .gstage[data-stage=N]. Stage N
      shows once N steps of that list are showing. Reads the data-shown count deck.js
      keeps on every .steps list, so the button, the arrow keys and the
      reset on leaving a slide all agree.

   No keyboard shortcuts — the deck owns the keys.
   ========================================================================== */
(function () {
  "use strict";
  var TOK = { accent: "var(--accent)", warm: "var(--accent-warm)", neg: "var(--neg)",
              pos: "var(--pos)", ink: "var(--ink)", muted: "var(--muted)" };
  var INK = TOK.ink, MUT = TOK.muted, ACC = "var(--accent-dark)";
  var FILL = "color-mix(in srgb, var(--accent) 14%, var(--card))";
  var GRID = "var(--line)";
  function col(c) { return TOK[c] || TOK.accent; }

  function svg(W, H, inner) {
    return '<svg viewBox="0 0 ' + W + ' ' + H + '" xmlns="http://www.w3.org/2000/svg" role="img">' + inner + '</svg>';
  }
  function t(x, y, s, o) {
    o = o || {};
    return '<text x="' + x + '" y="' + y + '" font-size="' + (o.fs || 15) + '" text-anchor="' + (o.a || "middle") + '"' +
      (o.w ? ' font-weight="700"' : '') +
      ' style="fill:' + (o.c || INK) + (o.m ? ';font-family:var(--font-math)' : '') + '">' + s + '</text>';
  }
  function line(x1, y1, x2, y2, w, c, extra) {
    return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke-width="' + w + '" style="stroke:' + (c || INK) + '"' + (extra || '') + '/>';
  }
  function path(d, w) {
    return '<path d="' + d + '" stroke-width="' + w + '" stroke-linejoin="round" style="fill:none;stroke:' + INK + '"/>';
  }

  /* ---- Egyptian: stroke 1, heel bone 10, coil 100, lotus 1000 ---- */
  function egStroke(x, y) { return line(x, y - 13, x, y + 13, 2.6); }
  function egArch(x, y) {
    return path('M' + (x - 11) + ' ' + (y + 12) + ' Q' + (x - 11) + ' ' + (y - 13) + ' ' + x + ' ' + (y - 13) +
      ' Q' + (x + 11) + ' ' + (y - 13) + ' ' + (x + 11) + ' ' + (y + 12), 2.6);
  }
  function egCoil(x, y) {
    return path('M' + (x + 10) + ' ' + (y + 11) + ' C' + (x - 16) + ' ' + (y + 13) + ' ' + (x - 15) + ' ' + (y - 14) + ' ' + (x + 2) + ' ' + (y - 13) +
      ' C' + (x + 15) + ' ' + (y - 12) + ' ' + (x + 13) + ' ' + (y + 3) + ' ' + (x - 3) + ' ' + (y + 2) +
      ' C' + (x - 9) + ' ' + (y + 1) + ' ' + (x - 8) + ' ' + (y - 5) + ' ' + (x - 2) + ' ' + (y - 5), 2.3);
  }
  function egLotus(x, y) {
    return path('M' + x + ' ' + (y + 13) + ' L' + x + ' ' + (y - 4), 2.6) +
      path('M' + x + ' ' + (y - 3) + ' C' + (x - 13) + ' ' + (y - 6) + ' ' + (x - 11) + ' ' + (y - 16) + ' ' + x + ' ' + (y - 14) +
        ' C' + (x + 11) + ' ' + (y - 16) + ' ' + (x + 13) + ' ' + (y - 6) + ' ' + x + ' ' + (y - 3), 2.3) +
      line(x - 7, y - 9, x + 7, y - 9, 1.6);
  }
  function egCluster(x0, yc, count, fn) {
    var per = 28, rowH = 30, P = [], cols = Math.min(count, 3), rows = Math.ceil(count / 3), startY = yc - (rows - 1) * rowH / 2;
    for (var i = 0; i < count; i++) {
      var r = Math.floor(i / 3), inRow = (r < rows - 1) ? 3 : (count - r * 3), c = i % 3,
          rowW = inRow * per, rx = x0 + (cols * per - rowW) / 2;
      P.push(fn(rx + c * per + per / 2, startY + r * rowH));
    }
    return { svg: P.join(''), w: cols * per };
  }
  function egyptian(n, yc) {
    var places = [[1000, egLotus], [100, egCoil], [10, egArch], [1, egStroke]], P = [], x = 10, gap = 16;
    places.forEach(function (p) {
      var d = Math.floor(n / p[0]) % 10;
      if (d > 0) { var cl = egCluster(x, yc, d, p[1]); P.push(cl.svg); x += cl.w + gap; }
    });
    return { svg: P.join(''), w: x };
  }

  /* ---- Babylonian: base 60, upright wedge 1, corner wedge 10 ---- */
  function babOne(x, y) {
    return '<path d="M' + (x - 5) + ' ' + (y - 11) + ' L' + (x + 5) + ' ' + (y - 11) + ' L' + x + ' ' + (y + 1) + ' Z" style="fill:' + INK + '"/>' +
      line(x, y - 2, x, y + 12, 2.4);
  }
  function babTen(x, y) {
    return path('M' + (x + 7) + ' ' + (y - 10) + ' L' + (x - 7) + ' ' + y + ' L' + (x + 7) + ' ' + (y + 10), 2.6);
  }
  function babCluster(x0, yc, val) {
    var tens = Math.floor(val / 10), ones = val % 10, P = [], x = x0, tCols = Math.ceil(tens / 3);
    for (var i = 0; i < tens; i++) { var c = Math.floor(i / 3), r = i % 3; P.push(babTen(x + c * 18 + 9, yc - 18 + r * 18)); }
    if (tens > 0) x += tCols * 18 + 6;
    var oCols = Math.ceil(ones / 3);
    for (var j = 0; j < ones; j++) { var cc = Math.floor(j / 3), rr = j % 3; P.push(babOne(x + cc * 16 + 8, yc - 16 + rr * 16)); }
    if (ones > 0) x += oCols * 16 + 6;
    return { svg: P.join(''), w: x - x0 };
  }
  function babylonian(n, yc) {
    var P = [], x = 12, gap = 26, p60 = Math.floor(n / 60), p1 = n % 60;
    if (p60 > 0) {
      var c = babCluster(x, yc, p60); P.push(c.svg); x += c.w + gap;
      P.push(line(x - gap / 2, yc - 20, x - gap / 2, yc + 20, 1, GRID, ' stroke-dasharray="3 3"'));
    }
    var c2 = babCluster(x, yc, p1); P.push(c2.svg); x += c2.w + 8;
    return { svg: P.join(''), w: x };
  }

  function toRoman(num) {
    var m = [[1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'], [100, 'C'], [90, 'XC'], [50, 'L'], [40, 'XL'], [10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']], r = '';
    m.forEach(function (p) { while (num >= p[0]) { r += p[1]; num -= p[0]; } });
    return r;
  }

  function numsys(c) {
    var S = c.s || 170, W = S, H = c.h || 118, yc = H / 2, P = [];
    if (c.sys === 'roman') {
      P.push(t(W / 2, yc + 12, toRoman(c.n), { m: 1, fs: (c.fs || 40), w: 1, c: ACC }));
    } else {
      var r = (c.sys === 'egyptian') ? egyptian(c.n, yc) : babylonian(c.n, yc);
      var bw = Math.max(60, r.w); W = Math.max(S, bw + 16);
      P.push('<g transform="translate(' + ((W - bw) / 2).toFixed(1) + ',0)">' + r.svg + '</g>');
    }
    if (c.n !== undefined && c.showval !== false) P.push(t(W / 2, H - 6, '= ' + c.n, { fs: 14, c: MUT }));
    return svg(W, H, P.join(''));
  }

  function numberline(c) {
    var W = c.w || 520, H = 78, x0 = 30, x1 = W - 30, y = 40, P = [],
        min = c.min || 0, max = (c.max !== undefined ? c.max : 10), step = c.step || 1;
    function mx(v) { return x0 + (v - min) / (max - min) * (x1 - x0); }
    if (c.span) P.push('<rect x="' + mx(c.span[0]) + '" y="' + (y - 10) + '" width="' + (mx(c.span[1]) - mx(c.span[0])) + '" height="20" style="fill:' + FILL + '"/>');
    P.push(line(x0, y, x1, y, 2.2));
    for (var v = min; v <= max + 1e-9; v += step) {
      var x = mx(v);
      P.push(line(x, y - 6, x, y + 6, 1.6));
      P.push(t(x, y + 22, '' + (Math.round(v * 100) / 100), { fs: 13, c: MUT }));
    }
    /* a label within 30px of the previous one is lifted a row so the two
       never overprint (25 + 19: the −1 and +20 marks sit one unit apart) */
    var lastX = -1e9, lift = 0, top = 0;
    (c.marks || []).slice().sort(function (a, b) { return a.at - b.at; }).forEach(function (m) {
      var x = mx(m.at), k = col(m.c);
      P.push('<polygon points="' + x + ',' + (y - 9) + ' ' + (x - 6) + ',' + (y - 22) + ' ' + (x + 6) + ',' + (y - 22) + '" style="fill:' + k + '"/>');
      if (m.label) {
        lift = (x - lastX < 30) ? lift + 17 : 0; lastX = x; top = Math.max(top, lift);
        P.push(t(x, y - 27 - lift, m.label, { w: 1, c: k, fs: 14 }));
      }
    });
    if (top) return svg(W, H + top, '<g transform="translate(0,' + top + ')">' + P.join('') + '</g>');
    return svg(W, H, P.join(''));
  }


  /* ---- Number Patterns figures (Year 7 Ch 2) ----
     "staged": true puts each part in a .gstage group (data-stage = its
     step), revealed with the step list named by data-steps-for. */
  var POS = 'var(--pos)';
  var ACC_TINT = 'color-mix(in srgb, var(--accent) 13%, var(--card))';
  var POS_TINT = 'color-mix(in srgb, var(--pos) 13%, var(--card))';
  function stg(c, n, inner) { return c.staged ? '<g class="gstage" data-stage="' + n + '">' + inner + '</g>' : inner; }
  function circ(x, y, r, fill, stroke, w) {
    return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '"' + (w ? ' stroke-width="' + w + '"' : '') +
      ' style="fill:' + fill + (stroke ? ';stroke:' + stroke : '') + '"/>';
  }
  function arcp(d, stroke, w) { return '<path d="' + d + '" stroke-width="' + w + '" style="fill:none;stroke:' + stroke + '"/>'; }

  /* factor rainbow: factors in order, each factor pair joined by an arc */
  function frainbow(c) {
    var f = c.factors, x0 = 28, gap = (f.length > 1) ? Math.min(60, 360 / (f.length - 1)) : 60;
    var W = x0 * 2 + (f.length - 1) * gap, H = 134, y = 90, P = [];
    var xs = f.map(function (_, i) { return x0 + i * gap; });
    var pairs = Math.floor(f.length / 2), maxH = 78, stepH = pairs > 1 ? (54 / (pairs - 1)) : 0;
    function dot(k) { return circ(xs[k], y, 3.5, INK) + t(xs[k], y + 19, f[k], { w: 1, fs: 15 }); }
    function arc(p) {
      var xi = xs[p], xj = xs[f.length - 1 - p], rx = (xj - xi) / 2, ry = maxH - p * stepH;
      return arcp('M' + xi + ' ' + y + ' A' + rx.toFixed(1) + ' ' + ry.toFixed(1) + ' 0 0 1 ' + xj + ' ' + y, TOK.accent, 2);
    }
    for (var p = 0; p < pairs; p++) P.push(stg(c, p + 1, arc(p) + dot(p) + dot(f.length - 1 - p)));
    if (f.length % 2 === 1) P.push(stg(c, pairs + 1, circ(xs[pairs], y - 13, 8, 'none', TOK.accent, 2) + dot(pairs)));
    if (c.cap) P.push(t(W / 2, H - 5, c.cap, { fs: 12, c: MUT }));
    return svg(W, H, P.join(''));
  }
  /* multiples as equal hops along a number line */
  function hops(c) {
    var step = c.step, count = c.count, max = c.max || step * count, W = c.w || 440, H = 90, x0 = 30, x1 = W - 30, y = 58, P = [];
    function mx(v) { return x0 + v / max * (x1 - x0); }
    P.push(line(x0, y, x1, y, 2));
    P.push(line(x0, y - 5, x0, y + 5, 1.5) + t(x0, y + 20, 0, { fs: 13, c: MUT }));
    for (var k = 1; k <= count; k++) {
      var a = mx((k - 1) * step), b = mx(k * step), rx = (b - a) / 2;
      P.push(stg(c, k, arcp('M' + a + ' ' + y + ' A' + rx.toFixed(1) + ' 20 0 0 1 ' + b + ' ' + y, TOK.accent, 2) +
        line(b, y - 5, b, y + 5, 1.5) + t(b, y + 20, k * step, { fs: 13, c: TOK.accent, w: 1 })));
    }
    if (c.cap) P.push(t(W / 2, 14, c.cap, { fs: 12, c: MUT }));
    return svg(W, H, P.join(''));
  }
  /* rows × cols dot array */
  function farray(c) {
    var r = c.rows, cc = c.cols, gap = c.gap || 18, rad = c.rad || 5, ox = 22, oy = 20;
    var W = ox * 2 + (cc - 1) * gap, H = oy + (r - 1) * gap + 30, P = [];
    for (var i = 0; i < r; i++) {
      var row = '';
      for (var j = 0; j < cc; j++) row += circ(ox + j * gap, oy + i * gap, rad, TOK.accent);
      P.push(stg(c, i + 1, row));
    }
    P.push(t(W / 2, H - 8, r + ' &times; ' + cc + ' = ' + (r * cc), { w: 1, fs: 14 }));
    return svg(W, H, P.join(''));
  }
  /* a rectangle as a product: sides, then the area */
  function frect(c) {
    var a = c.rows, b = c.cols, W = 260, H = 170, x = 74, y = 28, w = 150, h = 100, P = [];
    P.push('<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" stroke-width="2" style="fill:' + ACC_TINT + ';stroke:' + TOK.accent + '"/>');
    var dims = t(x + w / 2, y - 8, c.cols, { w: 1, fs: 15 }) + t(x - 16, y + h / 2 + 5, c.rows, { w: 1, fs: 15 });
    var area = t(x + w / 2, y + h / 2 + 7, (a * b), { w: 1, fs: 22, c: TOK.accent }) + t(W / 2, H - 10, a + ' &times; ' + b + ' = ' + (a * b), { fs: 14, c: MUT });
    if (c.staged) { P.push(stg(c, 1, dims)); P.push(stg(c, 2, area)); } else P.push(dims + area);
    return svg(W, H, P.join(''));
  }
  /* factors sit at or below n, multiples at or above it */
  function frel(c) {
    var N = c.n, W = 440, H = 96, y = 46, cx = W / 2, P = [];
    var arrow = function (d) { return '<path d="' + d + '" stroke-width="1.6" style="fill:none;stroke:' + INK + '"/>'; };
    P.push(line(30, y, W - 30, y, 2));
    P.push(circ(cx, y, 6, TOK.accent) + t(cx, y - 13, N, { w: 1, fs: 17 }));
    var left = arrow('M30 ' + y + ' l11 -5 M30 ' + y + ' l11 5') + t((30 + cx) / 2, y + 23, 'factors &le; ' + N, { fs: 13, c: MUT });
    var right = arrow('M' + (W - 30) + ' ' + y + ' l-11 -5 M' + (W - 30) + ' ' + y + ' l-11 5') + t((cx + W - 30) / 2, y + 23, 'multiples &ge; ' + N, { fs: 13, c: MUT });
    if (c.staged) { P.push(stg(c, 1, left)); P.push(stg(c, 2, right)); } else P.push(left + right);
    return svg(W, H, P.join(''));
  }
  /* a sequence: boxed terms joined by labelled arrows */
  var seqN = 0;
  function seq(c) {
    var tm = c.terms, bw = 48, gap = 34, x0 = 10, y = 42, P = [], W = x0 * 2 + tm.length * bw + (tm.length - 1) * gap, H = 94;
    var id = 'nf-ar' + (seqN++);
    var defs = '<defs><marker id="' + id + '" markerWidth="9" markerHeight="9" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6 z" style="fill:' + MUT + '"/></marker></defs>';
    var xs = []; for (var i = 0; i < tm.length; i++) xs.push(x0 + i * (bw + gap));
    for (i = 0; i < tm.length; i++) {
      var g = '<rect x="' + xs[i] + '" y="' + (y - 18) + '" width="' + bw + '" height="36" rx="7" stroke-width="1.6" style="fill:' + ACC_TINT + ';stroke:' + TOK.accent + '"/>' + t(xs[i] + bw / 2, y + 6, tm[i], { w: 1, fs: 16 });
      if (i > 0) {
        var ax = xs[i - 1] + bw, bx = xs[i];
        g = '<path d="M' + ax + ' ' + y + ' L' + (bx - 7) + ' ' + y + '" stroke-width="1.6" marker-end="url(#' + id + ')" style="stroke:' + MUT + '"/>' + t((ax + bx) / 2, y - 13, (c.label || ''), { fs: 12, c: MUT }) + g;
      }
      P.push(stg(c, i + 1, g));
    }
    if (c.cap) P.push(t(W / 2, H - 6, c.cap, { fs: 12, c: MUT }));
    return svg(W, H, defs + P.join(''));
  }
  /* factor tree: primes ringed in green; staged by depth */
  function ftree(c) {
    var root = c.tree, levelH = 66, slotW = 46, padX = 24, padY = 22, slot = 0;
    function setx(n) { if (n.children && n.children.length) { n.children.forEach(setx); n._x = (n.children[0]._x + n.children[n.children.length - 1]._x) / 2; } else n._x = slot++; }
    function setd(n, d) { n._d = d; var m = d; (n.children || []).forEach(function (ch) { m = Math.max(m, setd(ch, d + 1)); }); return m; }
    setx(root); var maxd = setd(root, 0), maxslot = Math.max(1, slot);
    var W = padX * 2 + 40 + (maxslot - 1) * slotW, H = padY * 2 + maxd * levelH + 24;
    function px(n) { return padX + 20 + n._x * slotW; }
    function py(n) { return padY + 18 + n._d * levelH; }
    function node(n) {
      if (!(n.children && n.children.length)) return circ(px(n), py(n), 16, POS_TINT, POS, 2.4) + t(px(n), py(n) + 6, n.v, { w: 1, fs: 16 });
      return t(px(n), py(n) + 6, n.v, { w: 1, fs: 19 });
    }
    var P = [node(root)];
    (function walk(n) {
      (n.children || []).forEach(function (ch) {
        P.push(stg(c, ch._d, '<line x1="' + px(n) + '" y1="' + (py(n) + 13) + '" x2="' + px(ch) + '" y2="' + (py(ch) - 13) + '" stroke-width="3" stroke-linecap="round" style="stroke:' + POS + '"/>' + node(ch)));
        walk(ch);
      });
    })(root);
    if (c.cap) P.push(t(W / 2, H - 4, c.cap, { fs: 12, c: MUT }));
    return svg(W, H, P.join(''));
  }

  /* ---- Fractions unit ---- */
  /* a stacked fraction (or mixed numeral "1 3/4") centred on x, bar at ly */
  function fr(x, ly, txt) {
    var m = /^(\d+)\/(\d+)$/.exec(txt), mm = /^(\d+) (\d+)\/(\d+)$/.exec(txt);
    if (mm) return t(x - 16, ly + 8, mm[1], { m: 1, fs: 22, w: 1, c: ACC }) + fr(x + 14, ly, mm[2] + '/' + mm[3]);
    if (!m) return t(x, ly + 7, txt, { m: 1, fs: 19, w: 1, c: ACC });
    var w = Math.max(m[1].length, m[2].length) * 11 + 8;
    return t(x, ly - 5, m[1], { m: 1, fs: 19, w: 1, c: ACC }) + line(x - w / 2, ly, x + w / 2, ly, 2.2, ACC) +
           t(x, ly + 19, m[2], { m: 1, fs: 19, w: 1, c: ACC });
  }
  function cell(x, y, w, h, on, sw) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) +
      '" stroke-width="' + (sw || 2) + '" style="fill:' + (on || 'var(--card)') + ';stroke:' + INK + '"/>';
  }
  /* fbar {n, k, label?, w?, h?}: a bar in n equal parts, k shaded */
  function fbar(c) {
    var W = c.w || 440, H = c.h || 64, pad = 10, bw = (W - 2 * pad) / c.n, P = [];
    for (var i = 0; i < c.n; i++) P.push(cell(pad + i * bw, 8, bw, H - 8, i < (c.k || 0) ? TOK.accent : 0));
    if (c.label) P.push(fr(W / 2, H + 26, c.label));
    return svg(W, H + (c.label ? 54 : 14), P.join(''));
  }
  /* fbars {bars:[{name, n, k}], w?}: bars of the same length, one per row */
  function fbars(c) {
    var W = c.w || 460, x0 = 110, W2 = W - x0 - 12, y = 6, P = [];
    c.bars.forEach(function (b) {
      var bw = W2 / b.n;
      if (b.name) P.push(fr(56, y + 15, b.name));
      for (var i = 0; i < b.n; i++) P.push(cell(x0 + i * bw, y, bw, 32, i < b.k ? TOK.accent : 0));
      y += 46;
    });
    return svg(W, y + 4, P.join(''));
  }
  /* fnl {max, den, marks:[[num, den]], w?}: number line from 0 to max in steps of 1/den */
  function fnl(c) {
    var W = c.w || 520, x0 = 34, x1 = W - 34, den = c.den, n = c.max * den, P = [];
    function mx(k) { return x0 + k / n * (x1 - x0); }
    /* marks closer than a label's width stack their labels in rows */
    var marks = (c.marks || []).map(function (m) { return { m: m, x: mx(m[0] / m[1] * den), lv: 0 }; })
      .sort(function (a, b) { return a.x - b.x; });
    var top = 0;
    marks.forEach(function (k, i) {
      var used = {};
      for (var j = 0; j < i; j++) if (k.x - marks[j].x < 34) used[marks[j].lv] = 1;
      while (used[k.lv]) k.lv++;
      top = Math.max(top, k.lv);
    });
    var y = 72 + top * 46;
    P.push(line(x0, y, x1, y, 2.2));
    for (var k = 0; k <= n; k++) {
      var x = mx(k), whole = (k % den === 0);
      P.push(line(x, y - (whole ? 10 : 6), x, y + (whole ? 10 : 6), whole ? 2 : 1.2));
      if (whole) P.push(t(x, y + 34, '' + (k / den), { fs: 17, c: MUT }));
      else if (den <= 6) P.push(fr(x, y + 26, k + '/' + den));
    }
    marks.forEach(function (k) {
      var x = k.x, m = k.m;
      P.push('<polygon points="' + x + ',' + (y - 6) + ' ' + (x - 6) + ',' + (y - 18) + ' ' + (x + 6) + ',' + (y - 18) + '" style="fill:' + TOK.accent + '"/>');
      if (k.lv) P.push(line(x, y - 22, x, y - 22 - k.lv * 46 + 14, 1, MUT));
      P.push(fr(x, y - 44 - k.lv * 46, m[0] + '/' + m[1]));
    });
    return svg(W, y + 54, P.join(''));
  }
  /* fgrid {cols, rows, a, c, top?, left?}: area model for a × b — first a
     columns one way, first c rows the other, the overlap is the product */
  function fgrid(c) {
    var S = 200, cw = S / c.cols, ch = S / c.rows, ox = 60, oy = 50, P = [];
    var BOTH = ACC, A = 'color-mix(in srgb, var(--accent) 40%, var(--card))',
        C = 'color-mix(in srgb, var(--accent-warm) 45%, var(--card))';
    for (var i = 0; i < c.cols; i++) for (var j = 0; j < c.rows; j++) {
      var inA = i < c.a, inC = j < c.c;
      P.push(cell(ox + i * cw, oy + j * ch, cw, ch, inA && inC ? BOTH : inA ? A : inC ? C : 0, 1));
    }
    if (c.top) P.push(fr(ox + S / 2, oy - 22, c.top));
    if (c.left) P.push(fr(30, oy + S / 2, c.left));
    return svg(280, oy + S + 12, P.join(''));
  }

  /* ---- Statistics and Data unit ---- */
  function stgN(c, i, inner) { return stg(c, c.stages ? c.stages[i] : i + 1, inner); }
  function axes(ox, oy, W, maxv, P) {
    var step = Math.max(1, Math.ceil(maxv / 5));
    P.push(line(ox, oy, W - 8, oy, 2), line(ox, oy, ox, 22, 2));
    for (var g = 0; g <= maxv; g += step) {
      var y = oy - g / maxv * (oy - 34);
      P.push(line(ox - 4, y, ox, y, 1), t(ox - 8, y + 4, g, { a: 'end', fs: 11, c: MUT }));
    }
  }
  /* dtype {staged?}: data → categorical / numerical → discrete / continuous */
  function dtype(c) {
    var P = [], data = [226, 30], cat = [100, 100], num = [344, 100], disc = [270, 170], cont = [394, 170];
    function box(p, txt, fill) {
      return '<rect x="' + (p[0] - 52) + '" y="' + (p[1] - 16) + '" width="104" height="32" rx="8" stroke-width="1.8" style="fill:' +
        (fill || 'var(--card)') + ';stroke:' + TOK.accent + '"/>' + t(p[0], p[1] + 5, txt, { w: 1, fs: 13 });
    }
    function ln(a, b) { return line(a[0], a[1] + 16, b[0], b[1] - 16, 1.6, MUT); }
    P.push(box(data, 'Data', FILL));
    P.push(stg(c, 1, ln(data, cat) + box(cat, 'Categorical')), stg(c, 1, ln(data, num) + box(num, 'Numerical')),
           stg(c, 2, ln(num, disc) + box(disc, 'Discrete')), stg(c, 2, ln(num, cont) + box(cont, 'Continuous')));
    return svg(452, 196, P.join(''));
  }
  /* dotplot {min, max, data:[…], cap?, w?, staged?, stages?} */
  function dotplot(c) {
    var W = c.w || 360, H = 150, x0 = 28, x1 = W - 18, baseY = 116, counts = {}, P = [];
    function mx(v) { return x0 + (v - c.min) / (c.max - c.min) * (x1 - x0); }
    P.push(line(x0, baseY, x1, baseY, 2));
    for (var v = c.min; v <= c.max; v++) P.push(line(mx(v), baseY - 4, mx(v), baseY + 4, 1.4), t(mx(v), baseY + 18, v, { fs: 12, c: MUT }));
    c.data.forEach(function (v, i) {
      counts[v] = (counts[v] || 0) + 1;
      P.push(stgN(c, i, circ(mx(v), baseY - 11 - (counts[v] - 1) * 15, 7, TOK.accent, 'var(--card)', 1)));
    });
    if (c.cap) P.push(t(W / 2, H - 4, c.cap, { fs: 12, c: MUT }));
    return svg(W, H, P.join(''));
  }
  /* bars {labels, values, cap?, w?, staged?, stages?}: column graph */
  function bars(c) {
    var v = c.values, n = v.length, maxv = Math.max.apply(null, v), W = c.w || 360, H = 196, ox = 36, oy = 152,
        gap = (W - ox - 14) / n, bw = gap * 0.6, P = [];
    axes(ox, oy, W, maxv, P);
    v.forEach(function (val, i) {
      var h = val / maxv * (oy - 34), x = ox + gap * i + (gap - bw) / 2, y = oy - h;
      P.push(stgN(c, i, '<rect x="' + x + '" y="' + y + '" width="' + bw + '" height="' + h + '" style="fill:' + TOK.accent + '"/>' +
        t(x + bw / 2, oy + 16, c.labels[i], { fs: 11, c: MUT }) + t(x + bw / 2, y - 5, val, { fs: 11, c: ACC, w: 1 })));
    });
    if (c.cap) P.push(t(W / 2, H - 3, c.cap, { fs: 12, c: MUT }));
    return svg(W, H, P.join(''));
  }
  /* linegraph {labels, values, cap?, w?, staged?, stages?} */
  function linegraph(c) {
    var v = c.values, n = v.length, maxv = Math.max.apply(null, v), W = c.w || 380, H = 196, ox = 40, oy = 152,
        gx = (W - ox - 16) / (n - 1), P = [];
    function px(i) { return ox + gx * i; }
    function py(val) { return oy - val / maxv * (oy - 34); }
    axes(ox, oy, W, maxv, P);
    v.forEach(function (_, i) { P.push(t(px(i), oy + 16, c.labels[i], { fs: 11, c: MUT })); });
    for (var i = 0; i < n; i++) {
      P.push(stgN(c, i, (i ? line(px(i - 1), py(v[i - 1]), px(i), py(v[i]), 2.4, TOK.accent) : '') +
        circ(px(i), py(v[i]), 4.5, TOK.accent, TOK.accent, 0)));
    }
    if (c.cap) P.push(t(W / 2, H - 3, c.cap, { fs: 12, c: MUT }));
    return svg(W, H, P.join(''));
  }
  /* sector {parts:[{label, frac}], staged?, stages?}: pie with a legend */
  function sector(c) {
    var R = 68, cx = 82, cy = 92, W = 270, H = 184, a0 = -90, P = [],
        cols = [TOK.accent, TOK.warm, 'color-mix(in srgb, var(--accent) 50%, var(--card))',
                'color-mix(in srgb, var(--accent-warm) 50%, var(--card))', ACC, 'color-mix(in srgb, var(--accent-warm) 60%, var(--ink))'];
    (c.parts || []).forEach(function (p, i) {
      var ang = p.frac * 360, a1 = a0 + ang, t0 = a0 * Math.PI / 180, t1 = a1 * Math.PI / 180, col = cols[i % cols.length];
      var slice = '<path d="M' + cx + ' ' + cy + ' L' + (cx + R * Math.cos(t0)).toFixed(1) + ' ' + (cy + R * Math.sin(t0)).toFixed(1) +
        ' A' + R + ' ' + R + ' 0 ' + (ang > 180 ? 1 : 0) + ' 1 ' + (cx + R * Math.cos(t1)).toFixed(1) + ' ' + (cy + R * Math.sin(t1)).toFixed(1) +
        ' Z" stroke-width="2" style="fill:' + col + ';stroke:var(--card)"/>';
      var ly = 34 + i * 25, leg = '<rect x="' + (W - 120) + '" y="' + (ly - 11) + '" width="14" height="14" rx="3" style="fill:' + col + '"/>' +
        t(W - 100, ly + 1, p.label + (p.frac ? ' (' + Math.round(p.frac * 100) + '%)' : ''), { a: 'start', fs: 12 });
      P.push(stgN(c, i, slice + leg)); a0 = a1;
    });
    P.push(circ(cx, cy, R, 'none', INK, 1.6));
    return svg(W, H, P.join(''));
  }

  /* divbar {parts:[{label, pct}], w?}: one bar split into parts; a part too
     thin for its label has it underneath */
  function divbar(c) {
    var W = c.w || 360, x = 4, bw = W - 8, P = [], low = 0,
        cols = [TOK.accent, TOK.warm, 'color-mix(in srgb, var(--accent) 50%, var(--card))',
                'color-mix(in srgb, var(--accent-warm) 50%, var(--card))', ACC];
    c.parts.forEach(function (p, i) {
      var w = bw * p.pct / 100, cx = x + w / 2, inside = w >= 60;
      P.push('<rect x="' + x.toFixed(1) + '" y="4" width="' + w.toFixed(1) + '" height="46" stroke-width="1.5" style="fill:' + cols[i % cols.length] + ';stroke:var(--card)"/>');
      var ink = (i % cols.length === 2 || i % cols.length === 3) ? INK : 'var(--card)';   /* dark text on the pale parts */
      if (inside) P.push(t(cx, 24, p.label, { fs: 12, w: 1, c: ink }), t(cx, 41, p.pct + '%', { fs: 12, w: 1, c: ink }));
      else { low = 1; P.push(line(cx, 50, cx, 60, 1, MUT), t(cx, 74, p.label + ' ' + p.pct + '%', { fs: 12, w: 1, a: x + w > W - 50 ? 'end' : 'middle' })); }
      x += w;
    });
    P.push('<rect x="4" y="4" width="' + bw + '" height="46" rx="4" stroke-width="1.5" style="fill:none;stroke:' + INK + '"/>');
    return svg(W, low ? 82 : 56, P.join(''));
  }

  /* ---- Directed Numbers figures (Year 7 Ch 6) ----
     intline   {min, max, width?, ends?:[left, right], highlights?:[{v, c, label?, stage?}],
                link?:[a, b], start?, startStage?, jumps?:[{from, to, label, dir?:"r"|"l", c?, stage?, dotStage?}],
                staged?}   integer number line: negatives red, positives blue
     counters  {plus, minus, cancel?, result?}   +/− counters, zero pairs crossed out */
  function sgnCol(v) { return v < 0 ? TOK.neg : (v > 0 ? TOK.accent : INK); }
  function intCol(c) { return { pos: TOK.accent, neg: TOK.neg, ink: INK, green: TOK.pos }[c] || col(c); }
  function arrowHead(x, y, dx, dy, k, sz) {
    var L = Math.sqrt(dx * dx + dy * dy) || 1, ux = dx / L, uy = dy / L, s = sz || 9;
    var bx = x - ux * s, by = y - uy * s, px = -uy * s * 0.55, py = ux * s * 0.55;
    return '<polygon points="' + x + ',' + y + ' ' + (bx + px) + ',' + (by + py) + ' ' + (bx - px) + ',' + (by - py) + '" style="fill:' + k + '"/>';
  }
  function intline(c) {
    var min = c.min, max = c.max, W = c.width || 820, H = 118;
    if (c.jumps) H = 156; if (c.ends) H = 150; if (c.highlights) H = 142; if (c.link) H = 152;
    var padL = 40, padR = 40, y = H - 58, st = (W - padL - padR) / (max - min), P = [];
    function xf(v) { return padL + (v - min) * st; }
    var AX = 'var(--ink)';
    P.push(line(padL - 18, y, W - padR + 18, y, 2.5, AX));
    P.push(arrowHead(W - padR + 22, y, 1, 0, AX, 10) + arrowHead(padL - 22, y, -1, 0, AX, 10));
    for (var v = min; v <= max; v++) {
      var x = xf(v), z = (v === 0);
      P.push(line(x, y - 7, x, y + 7, z ? 3 : 1.6, z ? INK : AX));
      P.push('<text x="' + x + '" y="' + (y + 26) + '" font-size="15" text-anchor="middle" font-weight="' + (z ? 800 : 600) + '" style="fill:' + sgnCol(v) + '">' + (v < 0 ? '−' + (-v) : v) + '</text>');
    }
    if (c.ends) {
      P.push(t(xf(min), y + 46, c.ends[0], { fs: 12, c: MUT, a: 'start' }).replace('<text', '<text font-style="italic"'));
      P.push(t(xf(max), y + 46, c.ends[1], { fs: 12, c: MUT, a: 'end' }).replace('<text', '<text font-style="italic"'));
    }
    if (c.start !== undefined) {
      var xs = xf(c.start);
      P.push(stg(c, c.startStage || 1, circ(xs, y, 6.5, INK) + t(xs, y + 44, 'start', { fs: 12, c: MUT })));
    }
    (c.jumps || []).forEach(function (j, i) {
      var a = xf(j.from), b = xf(j.to), k = intCol(j.c || (j.dir === 'r' ? 'pos' : (j.dir === 'l' ? 'neg' : 'green'))),
          cy = y - (34 + i * 4) - 18, mx = (a + b) / 2;
      P.push(stg(c, j.stage || 1, arcp('M' + a + ',' + (y - 9) + ' Q' + mx + ',' + cy + ' ' + b + ',' + (y - 9), k, 2.6) +
        arrowHead(b, y - 9, b - mx, (y - 9) - cy, k, 9) + t(mx, cy + 6, j.label, { fs: 15, c: k, w: 1 })));
      P.push(stg(c, j.dotStage || j.stage || 1, circ(b, y, 6.5, k)));
    });
    (c.highlights || []).forEach(function (h) {
      var x = xf(h.v), k = intCol(h.c);
      P.push(stg(c, h.stage || 1, circ(x, y, 8, k) + (h.label ? t(x, y - 15, h.label, { fs: 15, c: k, w: 1 }) : '')));
    });
    if (c.link) {
      var a3 = xf(c.link[0]), b3 = xf(c.link[1]), yl = y - 34, W2 = TOK.warm;
      P.push(stg(c, c.linkStage || 1, '<path d="M' + a3 + ',' + (y - 10) + ' Q' + ((a3 + b3) / 2) + ',' + (yl - 16) + ' ' + b3 + ',' + (y - 10) +
        '" stroke-width="1.8" stroke-dasharray="4 3" style="fill:none;stroke:' + W2 + '"/>' + t((a3 + b3) / 2, yl - 12, 'opposites', { fs: 12, c: W2, w: 1 })));
    }
    return svg(W, H, P.join(''));
  }
  function counters(c) {
    var plus = c.plus || 0, minus = c.minus || 0, cancel = c.cancel || 0, cols = Math.max(plus, minus, 1),
        r = 17, cw = 2 * r + 12, W = Math.max(cols * cw + 120, 240), H = 150, x0 = 24, yT = 42, yB = 104, P = [];
    function ctr(cx, cy, type, faded) {
      var k = type > 0 ? TOK.accent : TOK.neg, op = faded ? ' opacity="0.28"' : '';
      return '<g' + op + '>' + circ(cx, cy, r, k) + '<text x="' + cx + '" y="' + (cy + 6) + '" font-size="19" font-weight="800" text-anchor="middle" style="fill:var(--card)">' + (type > 0 ? '+' : '−') + '</text></g>';
    }
    for (var i = 0; i < plus; i++) P.push(ctr(x0 + r + i * cw, yT, 1, i < cancel));
    for (var j = 0; j < minus; j++) P.push(ctr(x0 + r + j * cw, yB, -1, j < cancel));
    for (var k = 0; k < cancel; k++) { var lx = x0 + r + k * cw; P.push(line(lx, yT + r, lx, yB - r, 2, MUT, ' stroke-dasharray="4 3"')); }
    if (cancel > 0) P.push(t(x0, 20, cancel + ' zero pair' + (cancel > 1 ? 's' : '') + ' cancel', { fs: 12, c: MUT, a: 'start' }));
    if (c.result) P.push(t(W - 10, (yT + yB) / 2 + 7, c.result, { fs: 22, w: 1, a: 'end' }));
    return svg(W, H, P.join(''));
  }

  var KINDS = { numsys: numsys, numberline: numberline, frainbow: frainbow, hops: hops,
                farray: farray, frect: frect, frel: frel, seq: seq, ftree: ftree,
                fbar: fbar, fbars: fbars, fnl: fnl, fgrid: fgrid,
                dtype: dtype, dotplot: dotplot, bars: bars, linegraph: linegraph, sector: sector, divbar: divbar,
                intline: intline, counters: counters };
  document.querySelectorAll('.numfig[data-kind]').forEach(function (el) {
    var fn = KINDS[el.dataset.kind];
    if (!fn) return;
    try {
      el.innerHTML = fn(JSON.parse(el.dataset.fig || '{}'));
      /* data-w: draw at this width (px) instead of filling the plate */
      if (el.dataset.w) { var sv = el.firstElementChild; sv.style.width = el.dataset.w + 'px'; sv.style.maxWidth = '100%'; }
    }
    catch (e) { console.warn('numfig:', el.dataset.kind, e); }
  });

  /* ---- Written working follows its step list ----
     Any element with data-steps-for: .colcalc, svg.algo (the written
     algorithms), a staged .numfig, or a table whose cells fill in. A .gstage[data-stage=N] mark shows once N
     steps are showing and is .now while step N is the newest; data-hl=M
     also makes it .now at step M (the whole answer lights up on the last
     step); data-done=M marks it .done from step M (a carry crossed out). */
  document.querySelectorAll('[data-steps-for]').forEach(function (fig) {
    var list = document.querySelector(fig.getAttribute('data-steps-for'));
    if (!list) return;
    var stages = fig.querySelectorAll('.gstage');
    function num(el, a) { return parseInt(el.getAttribute(a), 10); }
    function sync() {
      var n = parseInt(list.getAttribute('data-shown') || '0', 10) || 0;
      stages.forEach(function (g) {
        var st = num(g, 'data-stage');
        g.classList.toggle('on', st <= n);
        g.classList.toggle('now', n > 0 && (st === n || num(g, 'data-hl') === n));
        g.classList.toggle('done', g.hasAttribute('data-done') && n >= num(g, 'data-done'));
      });
    }
    new MutationObserver(sync).observe(list, { attributes: true, attributeFilter: ['data-shown'] });
    sync();
  });
})();
