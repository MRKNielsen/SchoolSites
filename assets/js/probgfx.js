/* ============================================================
   probgfx.js — shared SVG drawing helpers for the Year 11 Methods
   probability decks (year11-methods/chapter-9, chapter-11).

   Load with:  <script src="../../assets/js/probgfx.js"></script>
   (a classic script, NOT deferred: each deck's own <script> runs
   straight after it and uses the globals below)

   It used to be copied, byte for byte, into the head of all nine decks.

   Globals defined:
     PI, NS                       Math.PI, the SVG namespace
     el(name, attrs, parent)      create an SVG element (see "Colours")
     fmt(v)                       number -> string, 2 d.p., true minus sign
     Graph                        axes + grid + curves on a given <svg id>
     rightAngle(g, a, y0, m, L)   right-angle marker where two perpendicular
                                  lines cross on a Graph
     BLUE RED AMBER GREY INK PURP palette, as token references
     GRID GRIDMAJ PAPER           grid / background tints
     resetters                    array kept so decks that push a reset
                                  function onto it don't throw; deck.js owns
                                  navigation and reveals now, nothing calls it

   Colours. A presentation attribute can't hold var(), so el() moves any
   fill / stroke / stop-color / font-family whose value is a var() or
   color-mix() into the element's style attribute, where it can. That is
   what lets every figure follow the theme and the dark scheme with no hex
   literals in the deck. Plain colours (#hex, "none", "currentColor") are
   set as ordinary attributes.
   ============================================================ */
(function (g) {
  "use strict";

  var NS = "http://www.w3.org/2000/svg";
  g.PI = Math.PI;
  g.NS = NS;

  /* ---- Palette: token references, resolved by the browser per theme ---- */
  g.BLUE   = "var(--accent)";
  g.RED    = "var(--neg)";
  g.AMBER  = "var(--accent-warm)";
  g.GREY   = "var(--c-slate-300)";
  g.INK    = "var(--ink)";
  g.PURP   = "var(--cas)";
  g.PAPER  = "var(--card)";
  g.GRID    = "var(--line)";
  g.GRIDMAJ = "color-mix(in srgb, var(--ink) 20%, var(--card))";

  var STYLE_PROPS = { "fill": 1, "stroke": 1, "stop-color": 1, "font-family": 1 };
  function themed(v) {
    return typeof v === "string" && (v.indexOf("var(") === 0 || v.indexOf("color-mix(") === 0);
  }

  g.el = function (n, a, p) {
    var e = document.createElementNS(NS, n), style = "";
    for (var k in a) {
      if (STYLE_PROPS[k] && themed(a[k])) style += k + ":" + a[k] + ";";
      else e.setAttribute(k, a[k]);
    }
    if (style) e.setAttribute("style", (e.getAttribute("style") || "") + style);
    if (p) p.appendChild(e);
    return e;
  };

  g.fmt = function (v) {
    var r = Math.round(v * 100) / 100, s = String(r);
    if (s === "-0") s = "0";
    return s.replace("-", "−");
  };

  var uid = 0, el = g.el;

  g.Graph = class Graph {
    constructor(svgId, opts) {
      opts = opts || {};
      this.svg = document.getElementById(svgId);
      var vb = this.svg.getAttribute("viewBox").split(" ").map(Number);
      this.W = vb[2]; this.H = vb[3];
      this.xMin = opts.xMin != null ? opts.xMin : -3;
      this.xMax = opts.xMax != null ? opts.xMax : 3;
      this.yMin = opts.yMin != null ? opts.yMin : -3;
      this.yMax = opts.yMax != null ? opts.yMax : 3;
      this.padL = 34; this.padR = 14; this.padT = 12; this.padB = 26;
      this.xTicks = opts.xTicks || null;
      this.id = "clip" + (++uid);
      var defs = el("defs", {}, this.svg);
      var clip = el("clipPath", { id: this.id }, defs);
      el("rect", { x: this.padL, y: this.padT, width: this.W - this.padL - this.padR, height: this.H - this.padT - this.padB }, clip);
      this.gGrid = el("g", {}, this.svg);
      this.gCurves = el("g", { "clip-path": "url(#" + this.id + ")" }, this.svg);
      this.gMarks = el("g", {}, this.svg);
      this.drawGrid(opts);
    }
    X(x) { return this.padL + (x - this.xMin) / (this.xMax - this.xMin) * (this.W - this.padL - this.padR); }
    Y(y) { return this.H - this.padB - (y - this.yMin) / (this.yMax - this.yMin) * (this.H - this.padT - this.padB); }
    drawGrid(opts) {
      opts = opts || {};
      var self = this, cGrid = g.GRID, cMajor = g.GRIDMAJ, cInk = g.INK, cMuted = "var(--muted)";
      if (this.xTicks) {
        this.xTicks.forEach(function (t) {
          var x = t[0], lab = t[1];
          el("line", { x1: self.X(x), y1: self.padT, x2: self.X(x), y2: self.H - self.padB, stroke: lab ? cMajor : cGrid, "stroke-width": 1 }, self.gGrid);
          if (lab) el("text", { x: self.X(x), y: self.H - self.padB + 16, "text-anchor": "middle", "font-size": 12.5, fill: cMuted }, self.gGrid).textContent = lab;
        });
      } else {
        var xStep = opts.xStep || 1;
        for (var x = Math.ceil(this.xMin / xStep) * xStep; x <= this.xMax + 1e-9; x += xStep) {
          el("line", { x1: this.X(x), y1: this.padT, x2: this.X(x), y2: this.H - this.padB, stroke: cGrid, "stroke-width": 1 }, this.gGrid);
          if (Math.abs(x) > 1e-9 && !opts.noXLabels) el("text", { x: this.X(x), y: this.H - this.padB + 16, "text-anchor": "middle", "font-size": 12.5, fill: cMuted }, this.gGrid).textContent = String(Math.round(x * 100) / 100).replace("-", "−");
        }
      }
      var yStep = opts.yStep || (this.yMax - this.yMin > 14 ? 4 : (this.yMax - this.yMin > 7 ? 2 : 1));
      for (var y = Math.ceil(this.yMin / yStep) * yStep; y <= this.yMax + 1e-9; y += yStep) {
        el("line", { x1: this.padL, y1: this.Y(y), x2: this.W - this.padR, y2: this.Y(y), stroke: cGrid, "stroke-width": 1 }, this.gGrid);
        if (Math.abs(y) > 1e-9 && !opts.noYLabels) el("text", { x: this.padL - 7, y: this.Y(y) + 4, "text-anchor": "end", "font-size": 12.5, fill: cMuted }, this.gGrid).textContent = String(Math.round(y * 100) / 100).replace("-", "−");
      }
      if (this.yMin <= 0 && this.yMax >= 0) el("line", { x1: this.padL, y1: this.Y(0), x2: this.W - this.padR, y2: this.Y(0), stroke: cInk, "stroke-width": 1.6 }, this.gGrid);
      if (this.xMin <= 0 && this.xMax >= 0) el("line", { x1: this.X(0), y1: this.padT, x2: this.X(0), y2: this.H - this.padB, stroke: cInk, "stroke-width": 1.6 }, this.gGrid);
    }
    pathFor(fn) {
      var N = 480, d = "";
      for (var i = 0; i <= N; i++) {
        var x = this.xMin + (this.xMax - this.xMin) * i / N;
        d += (i ? "L" : "M") + this.X(x).toFixed(1) + "," + this.Y(fn(x)).toFixed(1);
      }
      return d;
    }
    curve(fn, attrs) {
      attrs = attrs || {};
      return el("path", Object.assign({ d: this.pathFor(fn), fill: "none", stroke: attrs.stroke || g.INK, "stroke-width": attrs.width || 3, "stroke-dasharray": attrs.dash || "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, attrs.extra || {}), this.gCurves);
    }
    line(fn, attrs) {
      attrs = attrs || {};
      return el("path", { d: this.pathFor(fn), fill: "none", stroke: attrs.stroke || g.INK, "stroke-width": attrs.width || 2.4, "stroke-dasharray": attrs.dash || "none", "stroke-linecap": "round" }, this.gCurves);
    }
    hline(y, attrs) {
      attrs = attrs || {};
      return el("line", { x1: this.padL, y1: this.Y(y), x2: this.W - this.padR, y2: this.Y(y), stroke: attrs.stroke || g.AMBER, "stroke-width": attrs.width || 1.6, "stroke-dasharray": attrs.dash || "6 5" }, this.gCurves);
    }
    point(x, y, color, r) {
      return el("circle", { cx: this.X(x), cy: this.Y(y), r: r || 5, fill: color, stroke: g.PAPER, "stroke-width": 1.6 }, this.gMarks);
    }
    label(x, y, txt, color) {
      var t = el("text", { x: this.X(x), y: this.Y(y), "font-size": 13, fill: color || g.INK, "font-weight": 600 }, this.gMarks);
      t.textContent = txt;
      return t;
    }
  };

  /* Small right-angle marker where two (perpendicular, on square axes)
     lines cross at (a, y0); m is the slope of the first line. */
  g.rightAngle = function (gr, a, y0, m, L) {
    if (!isFinite(m) || Math.abs(m) < 0.06) return;
    L = L || 13;
    var px = gr.X(a), py = gr.Y(y0);
    var tx = gr.X(a + 1) - px, ty = gr.Y(y0 + m) - py, tl = Math.hypot(tx, ty); tx /= tl; ty /= tl;
    var nx = gr.X(a + 1) - px, ny = gr.Y(y0 - 1 / m) - py, nl = Math.hypot(nx, ny); nx /= nl; ny /= nl;
    var Ax = px + tx * L, Ay = py + ty * L, Bx = px + nx * L, By = py + ny * L, Cx = px + (tx + nx) * L, Cy = py + (ty + ny) * L;
    el("path", { d: "M" + Ax.toFixed(1) + "," + Ay.toFixed(1) + " L" + Cx.toFixed(1) + "," + Cy.toFixed(1) + " L" + Bx.toFixed(1) + "," + By.toFixed(1), fill: "none", stroke: g.INK, "stroke-width": 1.6 }, gr.gMarks);
  };

  g.resetters = [];
})(window);
