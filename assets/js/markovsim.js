/* ============================================================
   markovsim.js — MARKOV TEXT GENERATOR (optional module)
   Pairs with assets/css/markovsim.css. No dependencies, no build.

     <div class="markovsim" data-corpus="the rover saw the dome and the rover stopped"></div>

   Optional attributes:
     data-corpus="…"     the text it learns from (lower case is easiest)
     data-seed="the"     the word it starts from (default: the first word)
     data-max="12"       most words to generate (default 12)
     data-edit="on"      show a box to type a new corpus — the class's
                         own radio chatter, say
     data-table="off"    hide the next-word table (generation still works)

   It builds the next-word table exactly as the Lesson 8 code does:
   for each word, the list of words that came straight after it, with
   repeats kept, so a common pair is more likely to be chosen. "Step"
   adds one word: the row for the current word lights up and the
   entry chosen from it is marked, so the class sees the random choice
   being made. "Run" goes to the end; "Again" starts over from the
   seed. A word with no row is a dead end, and generation stops there,
   as the booklet's code does with break.

   Typing in the corpus box is safe: deck.js, workbook.js and
   sitenav.js all ignore keys typed into a textarea.
   ============================================================ */
(function () {
  'use strict';

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  function table(words) {
    var nxt = {}, order = [];
    for (var i = 0; i < words.length - 1; i++) {
      var w = words[i];
      if (!Object.prototype.hasOwnProperty.call(nxt, w)) { nxt[w] = []; order.push(w); }
      nxt[w].push(words[i + 1]);
    }
    return { nxt: nxt, order: order };
  }

  function build(host) {
    var corpus = host.getAttribute('data-corpus') || 'the rover saw the dome and the rover stopped';
    var seedAttr = host.getAttribute('data-seed');
    var max = parseInt(host.getAttribute('data-max'), 10) || 12;
    var showTable = host.getAttribute('data-table') !== 'off';
    host.setAttribute('data-nosearch', '');

    var area = null;
    if (host.getAttribute('data-edit') === 'on') {
      area = el('textarea', 'mk-corpus');
      area.rows = 2; area.value = corpus; area.setAttribute('aria-label', 'Corpus: the text the generator learns from');
      host.appendChild(area);
    }

    var cols = el('div', 'mk-cols');
    var tWrap = el('div', 'mk-tablewrap');
    var right = el('div', 'mk-right');
    cols.appendChild(tWrap); cols.appendChild(right);
    if (!showTable) tWrap.hidden = true;
    host.appendChild(cols);

    var out = el('p', 'mk-out');
    var note = el('p', 'mk-note');
    right.appendChild(out); right.appendChild(note);

    var bar = el('div', 'mk-bar');
    var bStep = el('button', 'mk-btn', 'Step'); bStep.type = 'button';
    var bRun = el('button', 'mk-btn', 'Run'); bRun.type = 'button';
    var bAgain = el('button', 'mk-btn', 'Again'); bAgain.type = 'button';
    bar.appendChild(bStep); bar.appendChild(bRun); bar.appendChild(bAgain);
    right.appendChild(bar);

    var T, rows, words, seed, gen, done;

    function learn() {
      words = (area ? area.value : corpus).toLowerCase().replace(/[^a-z0-9' ]+/g, ' ').split(/\s+/).filter(Boolean);
      T = table(words);
      seed = seedAttr && T.nxt[seedAttr] ? seedAttr : words[0] || '';
      tWrap.innerHTML = '';
      rows = {};
      var tb = el('table', 'mk-table');
      tb.innerHTML = '<thead><tr><th>Key</th><th>Value: the words that came next</th></tr></thead>';
      var body = el('tbody');
      T.order.forEach(function (w) {
        var tr = el('tr');
        var k = el('td', 'mk-key', w);
        var v = el('td', 'mk-val');
        T.nxt[w].forEach(function (x, i) {
          var s = el('span', 'mk-opt', x);
          v.appendChild(s);
          if (i < T.nxt[w].length - 1) v.appendChild(document.createTextNode(', '));
        });
        tr.appendChild(k); tr.appendChild(v); body.appendChild(tr);
        rows[w] = tr;
      });
      tb.appendChild(body);
      tWrap.appendChild(tb);
      again();
    }

    function clearMarks() {
      Object.keys(rows).forEach(function (w) {
        rows[w].classList.remove('is-on');
        Array.prototype.forEach.call(rows[w].querySelectorAll('.mk-opt'), function (o) { o.classList.remove('is-pick'); });
      });
    }

    function render() {
      out.innerHTML = '';
      gen.forEach(function (w, i) {
        var s = el('span', i === gen.length - 1 ? 'mk-w is-last' : 'mk-w', w);
        out.appendChild(s);
        if (i < gen.length - 1) out.appendChild(document.createTextNode(' '));
      });
      bStep.disabled = bRun.disabled = done;
    }

    function step() {
      if (done) return;
      var w = gen[gen.length - 1];
      clearMarks();
      if (!Object.prototype.hasOwnProperty.call(T.nxt, w)) {
        done = true;
        note.innerHTML = '<b>' + w + '</b> has no row in the table: a <b>dead end</b>, so it stops.';
        render(); return;
      }
      var opts = T.nxt[w];
      var i = Math.floor(Math.random() * opts.length);
      rows[w].classList.add('is-on');
      rows[w].querySelectorAll('.mk-opt')[i].classList.add('is-pick');
      gen.push(opts[i]);
      var n = opts.filter(function (x) { return x === opts[i]; }).length;
      note.innerHTML = 'After <b>' + w + '</b>: chose <b>' + opts[i] + '</b> (' + n + ' in ' + opts.length + ' chance).';
      if (gen.length >= max) { done = true; note.innerHTML += ' That\'s ' + max + ' words, the most it writes.'; }
      render();
    }

    function run() { var guard = 0; while (!done && guard++ < 500) step(); }

    function again() {
      clearMarks();
      gen = seed ? [seed] : []; done = !seed;
      note.textContent = seed ? 'Seed word: ' + seed + '. Press Step.' : 'Type some text to learn from.';
      render();
    }

    bStep.addEventListener('click', step);
    bRun.addEventListener('click', run);
    bAgain.addEventListener('click', again);
    if (area) area.addEventListener('input', learn);
    learn();
  }

  function init() {
    Array.prototype.forEach.call(document.querySelectorAll('.markovsim'), function (h) {
      if (!h.hasAttribute('data-built')) { h.setAttribute('data-built', ''); build(h); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
