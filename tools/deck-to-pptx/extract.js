// Runs inside a deck page. Reads each slide's *content* as a tree
// (title, boxes, lists, steps, tables, figures, answers) for build2.py to
// lay out afresh at projector size. Interactive parts are left out.
(function () {
  const SIMS = ".chromsim, .forcesim, .leversim, .orbitsim, .particlesim, .projsim, .seasonsim, " +
    ".solsim, .foodweb, .wcbag, .quadsim, .cipherwheel, .hashdemo, .bitcards, .adtsim, .markovsim, .sortsim, .graphsim, .binomsim";
  const DROP = ".reveal-btn, .start-hint, .timer, .quiz-container, .quiz-tally, .menubtn, .slidemenu, " +
    "button:not(.bookview), script, style, noscript, template, .bookview, " +
    "[class^='tt-'], [class*=' tt-'], details.teacher, .wbpage, " + SIMS;   // the teaching tools (pen canvas, panels)
  const HIDDEN = ".steps > li:not(.shown), .frag:not(.on), [data-answer-for]:not(.shown)";
  // Year 7 maths: diagrams drawn in HTML (algebra tiles, balances, function machines, area models,
  // written algorithms, number chips) are pictures, like an SVG
  const DRAW = ".colcalc, .tiles, .balance-card, .fmachine, .flow, .rectfig, .area-card, .algo-split, .intchips, .ladder, .hcfbox, .factorbox";
  const MATHS = /year7-mathematics\//.test(decodeURIComponent(location.pathname));
  const FIG = "svg:not(mjx-container svg), img, canvas, .graph-card, figure, .photogrid, " + DRAW;

  const slides = () => Array.from(document.querySelectorAll("main.deck > section.slide"));

  function col(c) {
    if (!c) return null;
    c = c.trim();
    const hx = c.match(/^#([0-9a-f]{6})$/i);
    if (hx) return { hex: hx[1].toLowerCase(), a: 1 };
    let p;
    const m = c.match(/rgba?\(([^)]+)\)/), m2 = c.match(/color\(srgb ([^)]+)\)/);
    if (m) p = m[1].split(/[ ,\/]+/).filter(Boolean).map(parseFloat);
    else if (m2) { p = m2[1].split(/[ ,\/]+/).filter(Boolean).map(parseFloat); p = [p[0] * 255, p[1] * 255, p[2] * 255].concat(p.length > 3 ? [p[3]] : []); }
    else return null;
    const a = p.length > 3 ? p[3] : 1;
    if (a < 0.04) return null;
    const hex = p.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, "0")).join("");
    return { hex, a };
  }
  let PAPER = "f5efe2";
  function flat(c) {
    if (!c) return null;
    if (c.a >= 0.99) return c.hex;
    const f = (h, i) => parseInt(h.substr(i, 2), 16);
    return [0, 2, 4].map(i => Math.round(f(c.hex, i) * c.a + f(PAPER, i) * (1 - c.a)).toString(16).padStart(2, "0")).join("");
  }
  const bgOf = el => flat(col(getComputedStyle(el).backgroundColor));
  const clickOf = el => { const c = el.closest("[data-ppt-click]"); return c ? +c.dataset.pptClick : 0; };
  const shown = el => { const cs = getComputedStyle(el); return cs.display !== "none"; };

  // ---- maths (MathJax) as text runs
  function mathRuns(container, st) {
    const mml = container.querySelector("mjx-assistive-mml math");
    const out = [];
    const tok = (t, va) => out.push(Object.assign({}, st, { text: t, va: va || st.va || "" }));
    function rec(n, va) {
      const tag = n.tagName.toLowerCase(), k = Array.from(n.children);
      if (["mi", "mn", "mo", "mtext", "ms"].includes(tag)) {
        let t = n.textContent;
        if (tag === "mo" && /^[=+−×÷<>≈→]$/.test(t.trim())) t = " " + t.trim() + " ";
        const r = Object.assign({}, st, { text: t, va: va || st.va || "" });
        if (tag === "mi" && t.length === 1) r.italic = true;
        out.push(r);
      } else if (tag === "msup" || tag === "msub") { rec(k[0], va); if (k[1]) rec(k[1], tag === "msup" ? "sup" : "sub"); }
      else if (tag === "msubsup") { rec(k[0], va); rec(k[1], "sub"); rec(k[2], "sup"); }
      else if (tag === "mfrac") {
        const w = x => { const simple = /^m[in]$/i.test(x.tagName) || x.children.length <= 1;
          if (!simple) tok("(", va); rec(x, va); if (!simple) tok(")", va); };
        w(k[0]); tok("/", va); w(k[1]);
      } else if (tag === "msqrt") { tok("√(", va); k.forEach(x => rec(x, va)); tok(")", va); }
      else if (tag === "mspace") tok(" ", va);
      else k.forEach(x => rec(x, va));
    }
    if (mml) rec(mml, "");
    return out;
  }

  function runStyle(el, base) {
    const cs = getComputedStyle(el), c = col(cs.color);
    return {
      rel: Math.round(parseFloat(cs.fontSize) / base * 100) / 100,
      bold: parseInt(cs.fontWeight, 10) >= 600, italic: cs.fontStyle === "italic",
      color: c ? c.hex : "1f2a33", upper: cs.textTransform === "uppercase",
      va: cs.verticalAlign === "sub" ? "sub" : cs.verticalAlign === "super" ? "sup" : ""
    };
  }

  // inline content of el (stops at block children, which the caller handles)
  function runsOf(el, opts) {
    opts = opts || {};
    const base = parseFloat(getComputedStyle(el).fontSize);
    const runs = [];
    let lastSpace = true;
    function walk(n) {
      if (n.nodeType === 3) {
        const p = n.parentElement;
        let t = n.textContent.replace(/\s+/g, " ");
        if (lastSpace) t = t.replace(/^ /, "");
        if (!t) return;
        const st = runStyle(p, base);
        if (st.upper) t = t.toUpperCase();
        runs.push(Object.assign({ text: t }, st));
        lastSpace = / $/.test(t);
        return;
      }
      if (n.nodeType !== 1) return;
      if (n.matches(DROP) || n.matches(".lbl, .lbl-a, .stepno, .phase-tag") && !opts.keepChips) return;
      if (n.tagName === "BR") { runs.push({ br: true }); lastSpace = true; return; }
      if (n.tagName === "MJX-CONTAINER") { const st = runStyle(n.parentElement, base); st.italic = false;
        mathRuns(n, st).forEach(r => runs.push(r)); lastSpace = false; return; }
      if (!shown(n)) return;
      if (opts.inlineOnly && isBlock(n)) return;
      if (n.matches(FIG)) return;
      n.childNodes.forEach(walk);
    }
    el.childNodes.forEach(walk);
    while (runs.length && runs[runs.length - 1].text !== undefined && !runs[runs.length - 1].text.trim()) runs.pop();
    if (runs.length && runs[runs.length - 1].text) runs[runs.length - 1].text = runs[runs.length - 1].text.replace(/ $/, "");
    while (runs.length && runs[0].br) runs.shift();
    return runs.some(r => r.text && r.text.trim()) ? runs : null;
  }
  const textOf = runs => runs ? runs.map(r => r.text || "").join("") : "";

  function isBlock(n) {
    if (n.tagName === "MJX-CONTAINER") return n.getAttribute("display") === "true";
    const d = getComputedStyle(n).display;
    if (/^inline/.test(d) && !n.matches("div.box, .cols, .qcard, .qgrid")) {
      // an inline-block holding blocks (a .box) is a block for our purposes
      return Array.from(n.children).some(c => !/^inline/.test(getComputedStyle(c).display) && !c.matches(DROP));
    }
    return d !== "none";
  }

  let uid = 0;
  function figure(el) {
    const r = el.getBoundingClientRect();
    if (r.width < 8 || r.height < 8) return null;
    el.dataset.pptId = ++uid;
    const svg = el.dataset.pptPre ? el : el.tagName.toLowerCase() === "svg" ? el : el.querySelector("svg, [data-ppt-pre]");
    const clicks = Array.from(el.querySelectorAll("[data-ppt-click]")).map(e => +e.dataset.pptClick);
    // a maths figure that builds with a step list (numfig.js data-steps-for): complete from that list's first step
    const sf = el.matches("[data-steps-for]") ? el : el.querySelector("[data-steps-for]");
    const sl = sf && document.querySelector(sf.getAttribute("data-steps-for"));
    if (sl) sl.querySelectorAll("[data-ppt-click]").forEach(e => clicks.push(+e.dataset.pptClick));
    return { t: "fig", id: uid, w: r.width, h: r.height, click: clickOf(el),
             pre: svg && svg.dataset.pptPre ? svg.dataset.pptPre : null,
             fragClick: clicks.length ? Math.min(...clicks) : 0 };
  }

  function label(el) {
    const l = el.querySelector(":scope > .lbl, :scope > .ch-tag, :scope > .lbl-a");
    if (!l || !shown(l)) return null;
    const cs = getComputedStyle(l);
    return { text: (cs.textTransform === "uppercase" ? l.textContent.toUpperCase() : l.textContent).trim(),
             bg: bgOf(l), color: (col(cs.color) || { hex: "1f2a33" }).hex };
  }

  function table(el) {
    const rows = [];
    el.querySelectorAll("tr").forEach(tr => {
      if (!shown(tr)) return;
      const cells = Array.from(tr.children).filter(shown).map(td => ({
        runs: runsOf(td) || [{ text: "" }], th: td.tagName === "TH",
        bg: bgOf(td) || bgOf(tr), click: clickOf(td), span: td.colSpan || 1,
        w: td.getBoundingClientRect().width }));
      rows.push({ cells, click: clickOf(tr) });
    });
    const head = el.querySelector("thead tr, tr:first-child th") ;
    return rows.length ? { t: "table", rows, headBg: head ? bgOf(head.closest("tr")) || bgOf(head) : null,
                           ruleColor: (col(getComputedStyle(el.querySelector("th, td") || el).borderBottomColor) || {hex:"cdbf9f"}).hex,
                           click: clickOf(el) } : null;
  }

  // children of a container -> list of nodes
  function blocks(container) {
    const out = [];
    let seg = [];
    const flush = () => {
      if (!seg.length) return;
      const runs = runsOfNodes(container, seg);
      while (runs.length && runs[runs.length - 1].text !== undefined && !runs[runs.length - 1].text.trim()) runs.pop();
      if (runs.length && runs[runs.length - 1].text) runs[runs.length - 1].text = runs[runs.length - 1].text.replace(/ +$/, "");
      if (runs.some(r => r.text && r.text.trim())) out.push({ t: "para", runs, click: clickOf(container), cls: "" });
      seg = [];
    };
    container.childNodes.forEach(n => {
      if (n.nodeType === 3) { if (n.textContent.trim() || seg.length) seg.push(n); return; }   // keep a space between two inline pieces
      if (n.nodeType !== 1) return;
      if (n.matches(DROP) || !shown(n)) return;
      if (n.matches(".lbl, .lbl-a, .ch-tag") && n.parentElement === container) return;
      if (n.matches(".phase-tag")) {   // a maths I Do / We Do column label: a chip in the web deck, coloured words here
        flush();
        out.push({ t: "para", runs: [{ text: n.textContent.trim().toUpperCase(), rel: 1, bold: true, italic: false,
                   color: bgOf(n) || "1e4d78", upper: true, va: "" }], click: clickOf(n), cls: "phase" });
        return;
      }
      if (!isBlock(n) && !n.matches(FIG)) { seg.push(n); return; }
      flush();
      const node = convert(n);
      if (Array.isArray(node)) out.push(...node); else if (node) out.push(node);
    });
    flush();
    return out;
  }
  function runsOfNodes(container, nodes) {
    const host = container;
    const base = parseFloat(getComputedStyle(host).fontSize);
    const fake = { childNodes: nodes };
    // reuse runsOf by temporarily treating nodes as children
    const runs = [];
    nodes.forEach(n => {
      if (n.nodeType === 3) {
        const t = n.textContent.replace(/\s+/g, " ");
        if (t.trim() || runs.length) runs.push(Object.assign({ text: t }, runStyle(host, base)));
      } else {
        if (n.tagName === "BR") { runs.push({ br: true }); return; }
        if (n.tagName === "MJX-CONTAINER") { const st = runStyle(host, base); st.italic = false; runs.push(...mathRuns(n, st)); return; }
        const wrapRuns = runsOf(n);
        if (wrapRuns) { const f = parseFloat(getComputedStyle(n).fontSize) / base; wrapRuns.forEach(r => { if (r.rel) r.rel = Math.round(r.rel * f * 100) / 100; }); runs.push(...wrapRuns); }
      }
    });
    if (runs.length && runs[0].text) runs[0].text = runs[0].text.replace(/^ /, "");
    return runs;
  }

  function convert(n) {
    const tag = n.tagName;
    if (n.matches("mjx-container")) { const r = runsOfNodes(n.parentElement, [n]); return r.length ? { t: "para", runs: r, cls: "math", click: clickOf(n) } : null; }
    if (n.matches(FIG)) {
      if (n.matches(".graph-card, figure, .photogrid") && !n.querySelector("svg, img, canvas")) return blocks(n);
      return figure(n);
    }
    if (tag === "TABLE") return table(n);
    if (n.matches(".work")) {   // maths working: a CSS grid, but one line (or one line per .wl/.wr row)
      const runs = [];
      Array.from(n.children).filter(c => shown(c) && !c.matches(DROP)).forEach(c => {
        const r = c.matches(".wl, .wr") ? runsOf(c) : null;
        if (c.matches(".wl")) { if (runs.length) runs.push({ br: true }); if (r) runs.push(...r, Object.assign({}, r[r.length - 1], { text: " " })); }
        else if (c.matches(".wr")) { if (r) runs.push(...r); }
      });
      const all = runs.length ? runs : runsOf(n);
      return all && all.some(r => r.text && r.text.trim()) ? { t: "para", runs: all, cls: "math", click: clickOf(n) } : null;
    }
    if (n.matches("ol.steps")) {
      const items = Array.from(n.children).filter(li => li.tagName === "LI" && shown(li)).map(li => {
        const no = li.querySelector(":scope > .stepno");
        return { no: no ? no.textContent.trim() : "", nobg: no ? bgOf(no) : null,
                 runs: runsOf(li) || [{ text: "" }], ans: li.classList.contains("ans"), click: clickOf(li),
                 kids: Array.from(li.children).filter(c => isBlock(c) && !c.matches(".stepno") && !c.matches(DROP)).flatMap(c => { const x = convert(c); return Array.isArray(x) ? x : x ? [x] : []; }) };
      });
      return { t: "steps", items, click: clickOf(n) };
    }
    if (tag === "UL" || tag === "OL") {
      const items = Array.from(n.children).filter(li => li.tagName === "LI" && shown(li)).map(li => ({
        runs: runsOf(li, { inlineOnly: true }) || [{ text: "" }], click: clickOf(li),
        kids: Array.from(li.children).filter(c => isBlock(c) && !c.matches(DROP)).flatMap(c => { const x = convert(c); return Array.isArray(x) ? x : x ? [x] : []; }) }));
      const lst = getComputedStyle(n).listStyleType;
      return { t: "list", ordered: tag === "OL" && /decimal|alpha|roman/.test(lst) || tag === "OL", bullets: lst !== "none" || tag === "OL", items, click: clickOf(n) };
    }
    if (n.matches(".cols, .c3, .qgrid, .three, .opts, .photogrid, .chooser")) {
      const kids = Array.from(n.children).filter(c => shown(c) && !c.matches(DROP));
      if (kids.length < 2) return blocks(n);
      const r = n.getBoundingClientRect();
      // a grid can wrap into rows: group children by their top
      const rows = [];
      kids.forEach(c => { const t = Math.round(c.getBoundingClientRect().top / 8);
        let row = rows.find(x => Math.abs(x.top - t) <= 2); if (!row) rows.push(row = { top: t, items: [] }); row.items.push(c); });
      const out = rows.map(row => ({ t: "cols", weights: row.items.map(c => Math.max(0.15, c.getBoundingClientRect().width / r.width)),
        cols: row.items.map(c => { const x = convert(c); return Array.isArray(x) ? x : x ? [x] : []; }), click: clickOf(n) }));
      return out.length === 1 ? out[0] : out;
    }
    if (n.matches(".a")) {
      const l = label(n);
      return { t: "answer", label: l, kids: blocks(n), click: clickOf(n) };
    }
    const bg = bgOf(n);
    const cs = getComputedStyle(n);
    if (MATHS && /flex|grid/.test(cs.display) && !n.matches(".box, .qcard, .opt, .defn, .q, .hopt, .hopts, .steps, .exit-wrap")) {
      const kids = Array.from(n.children).filter(c => shown(c) && !c.matches(DROP));
      const INL = /^(SPAN|B|I|EM|STRONG|SUP|SUB|MJX-CONTAINER|A|SMALL|U)$/;
      if (kids.length >= 2 && kids.every(c => INL.test(c.tagName) && !c.querySelector("div, p, ul, ol, table, svg, img"))) {
        // a row (or grid) of inline pieces: one line per visual row
        const rows = [];
        kids.forEach(c => { const t = Math.round(c.getBoundingClientRect().top / 6);
          let r = rows.find(x => Math.abs(x.top - t) <= 2); if (!r) rows.push(r = { top: t, items: [] }); r.items.push(c); });
        const runs = [];
        rows.forEach((r, ri) => { if (ri) runs.push({ br: true });
          r.items.forEach((c, ci) => { const x = runsOf(c); if (x) { if (ci) runs.push(Object.assign({}, x[0], { text: " " })); runs.push(...x); } }); });
        return runs.some(r => r.text && r.text.trim()) ? { t: "para", runs, cls: "math", click: clickOf(n) } : null;
      }
      const tops = kids.map(c => Math.round(c.getBoundingClientRect().top / 8));
      if (!bg && kids.length >= 2 && new Set(tops).size < kids.length) {
        // items side by side: columns, a row at a time (as .cols)
        const r = n.getBoundingClientRect(), rows = [];
        kids.forEach((c, i) => { let row = rows.find(x => Math.abs(x.top - tops[i]) <= 2); if (!row) rows.push(row = { top: tops[i], items: [] }); row.items.push(c); });
        const out = rows.map(row => row.items.length === 1
          ? (() => { const x = convert(row.items[0]); return Array.isArray(x) ? x : x ? [x] : []; })()
          : [{ t: "cols", weights: row.items.map(c => Math.max(0.12, c.getBoundingClientRect().width / r.width)),
               cols: row.items.map(c => { const x = isBlock(c) || c.matches(FIG) ? convert(c) : (runsOf(c) ? { t: "para", runs: runsOf(c), cls: "" } : null); return Array.isArray(x) ? x : x ? [x] : []; }),
               click: clickOf(n) }]).flat();
        return out.length === 1 ? out[0] : out;
      }
    }
    const bw = parseFloat(cs.borderLeftWidth) + parseFloat(cs.borderTopWidth);
    if (tag === "DIV" && (n.matches(".box, .qcard, .opt, .defn") || bg || bw > 1)) {
      const kids = blocks(n);
      if (!kids.length && !label(n)) return null;
      const bc = col(cs.borderTopColor) || col(cs.borderLeftColor);
      return { t: "box", bg: bg, border: bw > 0.5 && bc ? flat(bc) : null, label: label(n), kids, click: clickOf(n),
               kind: Array.from(n.classList).join(" ") };
    }
    if (tag === "P" || /^H[3-6]$/.test(tag) || tag === "BLOCKQUOTE" || tag === "FIGCAPTION") {
      // a paragraph may still hold a figure or display maths
      if (n.querySelector(FIG + ", mjx-container[display=true]")) return blocks(n);
      const runs = runsOf(n);
      return runs ? { t: "para", runs, cls: tag[0] === "H" ? "head" : (n.className || ""), click: clickOf(n),
                      align: /center/.test(cs.textAlign) ? "ctr" : "l" } : null;
    }
    if (tag === "H1" || tag === "H2") { const runs = runsOf(n); return runs ? { t: "para", runs, cls: "head", click: clickOf(n) } : null; }
    // anything else: look inside
    return blocks(n);
  }

  window.__pptx2 = {
    activate(i) {
      const ss = slides();
      ss.forEach((s, j) => s.classList.toggle("active", j === i));
      const s = ss[i];
      let n = 0;
      s.querySelectorAll("svg, " + DRAW).forEach(v => { if (v.querySelector(".frag, .gated, .vanish, .gstage, [data-answer-for]")) v.dataset.pptPre = ++n; });
      return n;
    },
    prepare(i) {
      const s = slides()[i];
      let k = 0;
      const onScreen = el => { const p = el.closest(".partpanel"); return !p || p.classList.contains("shown"); };
      for (let g = 0; g < 300; g++) {
        const el = Array.from(s.querySelectorAll(HIDDEN)).find(onScreen);
        if (!el) break;
        k++;
        el.dataset.pptClick = k;
        if (el.matches(".steps > li")) el.classList.add("shown");
        else if (el.classList.contains("frag")) el.classList.add("on");
        else { el.classList.add("shown"); const c = el.closest(".qcard"); if (c) c.classList.add("revealed"); }
      }
      s.querySelectorAll(".steps > li").forEach(li => { li.style.display = ""; li.style.transform = "none"; });
      // staged maths figures and written working (numfig.js) follow their step list's data-shown
      s.querySelectorAll("[data-steps-for]").forEach(f => {
        const l = document.querySelector(f.getAttribute("data-steps-for"));
        if (l) l.setAttribute("data-shown", String(l.querySelectorAll(":scope > li").length));
      });
      s.querySelectorAll("*").forEach(e => { e.style.animation = "none"; e.style.transition = "none"; });
      return k;
    },
    read(i) {
      const s = slides()[i];
      PAPER = (col(getComputedStyle(document.body).backgroundColor) || { hex: "f5efe2" }).hex;
      const kind = s.classList.contains("title-slide") ? "title" : s.classList.contains("section-slide") ? "section" : "normal";
      const skip = s.classList.contains("quiz-slide") || !!s.querySelector(SIMS);
      const head = { eyebrow: "", title: null, tag: null };
      const eb = s.querySelector(":scope > .eyebrow, :scope > .kicker");
      if (eb) head.eyebrow = eb.textContent.replace(/\s+/g, " ").trim().toUpperCase();
      const h = s.querySelector(":scope > h1, :scope > h2");
      if (h) {
        head.title = runsOf(h);
        const pt = h.querySelector(".phase-tag");
        if (pt) head.tag = { text: pt.textContent.trim().toUpperCase(), bg: bgOf(pt), color: (col(getComputedStyle(pt).color) || { hex: "ffffff" }).hex };
      }
      const book = Array.from(s.querySelectorAll(".bv-cap")).map(c => c.textContent.replace(/\s+/g, " ").trim());
      // Year 7 maths: the workbook page of this slide (assets/js/wbpages.js, the same map as the deck's chip)
      const M = window.WB_PAGES, path = decodeURIComponent(location.pathname), at = path.indexOf("year7-mathematics/");
      const wd = M && at >= 0 && M.decks[path.slice(at)];
      if (wd && wd.p[i]) book.push((/Above_Level/.test(M.books[wd.b].pdf) ? "Above-level workbook" : "Workbook") + " p. " + wd.p[i][0]);
      // teacher notes (collapsed on the web slide) go to the speaker notes
      const teacher = Array.from(s.querySelectorAll("details.teacher")).map(d => {
        const sm = d.querySelector("summary"), head = sm ? sm.textContent.replace(/\s+/g, " ").trim() : "Teacher notes";
        const items = Array.from(d.querySelectorAll("li, p")).filter(x => !x.closest("summary") && !x.querySelector("li, p"))
          .map(x => x.textContent.replace(/\s+/g, " ").trim()).filter(Boolean);
        return [head].concat(items.map(t => "• " + t)).join("\n");
      });
      // content: everything except the heading parts
      const body = [];
      Array.from(s.children).forEach(c => {
        if (c === eb || c === h || c.matches(DROP) || !shown(c)) return;
        if (c.matches(".head-meta")) { body.push({ t: "pills", items: Array.from(c.children).map(p => p.textContent.trim()) }); return; }
        if (c.matches("img.title-cover")) { const f = figure(c); if (f) { f.cover = true; body.push(f); } return; }
        const x = isBlock(c) || c.matches(FIG) ? convert(c) : (runsOf(c) ? { t: "para", runs: runsOf(c), cls: "" } : null);
        if (Array.isArray(x)) body.push(...x); else if (x) body.push(x);
      });
      const sbg = bgOf(s);
      return { kind, skip, head, body, book, teacher, menu: s.dataset.menu || "", slideBg: sbg, paper: PAPER,
               accent: (col(getComputedStyle(s).getPropertyValue("--accent")) || {}).hex || null };
    }
  };
})();
