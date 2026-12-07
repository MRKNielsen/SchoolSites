/* ==========================================================================
   numfig.js — number figures for the Year 7 Mathematics decks
   --------------------------------------------------------------------------
   Optional deck module (link after deck.js, defer). Two jobs:

   1. Draws <div class="numfig" data-kind="…" data-fig='{…}'></div> as SVG.
        numberline  {min, max, step, w?, span?:[a,b],
                     marks?:[{at, label?, c?}]}
        numsys      {sys:"egyptian"|"babylonian"|"roman", n, s?, h?, fs?,
                     showval?:false}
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

  var KINDS = { numsys: numsys, numberline: numberline };
  document.querySelectorAll('.numfig[data-kind]').forEach(function (el) {
    var fn = KINDS[el.dataset.kind];
    if (!fn) return;
    try { el.innerHTML = fn(JSON.parse(el.dataset.fig || '{}')); }
    catch (e) { console.warn('numfig:', el.dataset.kind, e); }
  });

  /* ---- Written working follows its step list ----
     .colcalc[data-steps-for] (HTML) and svg.algo[data-steps-for] (the
     written-algorithm diagrams). A .gstage[data-stage=N] mark shows once N
     steps are showing and is .now while step N is the newest; data-hl=M
     also makes it .now at step M (the whole answer lights up on the last
     step); data-done=M marks it .done from step M (a carry crossed out). */
  document.querySelectorAll('.colcalc[data-steps-for], svg.algo[data-steps-for]').forEach(function (fig) {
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
