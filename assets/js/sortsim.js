/* ============================================================
   sortsim.js — SEARCH AND SORT STEP-THROUGH (optional module)
   Pairs with assets/css/sortsim.css. No dependencies, no build.

     <div class="sortsim" data-algo="selection" data-list="29,10,14,37,13"></div>
     <div class="sortsim" data-algo="binary" data-list="3,8,15,21,30,42,57" data-target="42"></div>

   Attributes:
     data-algo    linear | binary | selection | insertion | bubble
     data-list    the numbers, comma-separated (default a small list)
     data-target  what a search looks for
     data-early="off"  bubble sort without the early stop

   The list is drawn as bars with their values and indexes. Step
   moves one comparison, swap or shift forward; Back moves one back;
   Run plays to the end; Reset starts again. Every frame is worked out
   in advance by running the algorithm exactly as the booklet's Python
   and pseudocode do, so a step on the board is a step in the trace
   table: the counters (comparisons, and swaps or shifts) match what a
   student counts by hand.

   Colours: the two items being compared are mustard; the sorted part
   is teal; the item just placed or found is rust; items a search has
   ruled out are greyed. Binary search shows low, mid and high under
   the bars. Generated text, so the host opts out of in-lesson search.
   ============================================================ */
(function () {
  'use strict';

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }

  /* Each frame: {a: [...], cmp: [i,j], sorted: {i:true}, hot: i, out: {i:true},
     ptr: {name: i}, msg: '…', c: comparisons, s: swaps/shifts, key: value or null} */
  function frames(algo, L, target, early) {
    var F = [], a = L.slice(), c = 0, s = 0, sorted = {}, out = {};
    function push(o) {
      F.push({
        a: (o.a || a).slice(), cmp: o.cmp || [], sorted: Object.assign({}, o.sorted || sorted),
        hot: o.hot == null ? -1 : o.hot, out: Object.assign({}, o.out || out),
        ptr: o.ptr || {}, msg: o.msg, c: c, s: s, key: o.key == null ? null : o.key, keyAt: o.keyAt == null ? -1 : o.keyAt
      });
    }
    var n = a.length, i, j;
    if (algo === 'linear') {
      push({msg: 'Look for <b>' + target + '</b>, starting at index 0.'});
      for (i = 0; i < n; i++) {
        c++;
        if (a[i] === target) { push({cmp: [i], hot: i, msg: 'L[' + i + '] = ' + a[i] + ': <b>found</b>. Return ' + i + '.'}); return F; }
        out[i] = true;
        push({cmp: [i], msg: 'L[' + i + '] = ' + a[i] + '. Is it ' + target + '? No.'});
      }
      push({msg: 'Reached the end: <b>not found</b>. Return &minus;1.'});
      return F;
    }
    if (algo === 'binary') {
      var low = 0, high = n - 1;
      push({ptr: {low: low, high: high}, msg: 'Look for <b>' + target + '</b>. low = 0, high = ' + high + '.'});
      while (low <= high) {
        var mid = Math.floor((low + high) / 2);
        c++;
        if (a[mid] === target) { push({cmp: [mid], hot: mid, ptr: {low: low, mid: mid, high: high}, msg: 'mid = (' + low + ' + ' + high + ') div 2 = ' + mid + '. L[' + mid + '] = ' + a[mid] + ': <b>found</b>. Return ' + mid + '.'}); return F; }
        if (a[mid] < target) {
          push({cmp: [mid], ptr: {low: low, mid: mid, high: high}, msg: 'mid = ' + mid + '. L[' + mid + '] = ' + a[mid] + ' &lt; ' + target + ', so the target is to the right.'});
          for (j = low; j <= mid; j++) out[j] = true;
          low = mid + 1;
          push({ptr: {low: low, high: high}, msg: 'low &larr; mid + 1 = ' + low + '. Half the list is ruled out.'});
        } else {
          push({cmp: [mid], ptr: {low: low, mid: mid, high: high}, msg: 'mid = ' + mid + '. L[' + mid + '] = ' + a[mid] + ' &gt; ' + target + ', so the target is to the left.'});
          for (j = mid; j <= high; j++) out[j] = true;
          high = mid - 1;
          push({ptr: {low: low, high: high}, msg: 'high &larr; mid &minus; 1 = ' + high + '. Half the list is ruled out.'});
        }
      }
      push({ptr: {low: low, high: high}, msg: 'low (' + low + ') is past high (' + high + '): nothing left to check. <b>Not found</b>; return &minus;1.'});
      return F;
    }
    if (algo === 'selection') {
      push({msg: 'Each pass finds the smallest unsorted item and swaps it to the front of the unsorted part.'});
      for (i = 0; i < n - 1; i++) {
        var m = i;
        push({cmp: [m], ptr: {i: i, min: m}, msg: 'Pass ' + (i + 1) + ': smallest so far is L[' + m + '] = ' + a[m] + '.'});
        for (j = i + 1; j < n; j++) {
          c++;
          var was = m;
          if (a[j] < a[m]) m = j;
          push({cmp: [j, was], ptr: {i: i, min: m}, msg: 'Is ' + a[j] + ' &lt; ' + a[was] + '? ' + (m === j ? '<b>Yes</b>: smallest is now ' + a[j] + '.' : 'No.')});
        }
        if (m !== i) {
          var t = a[i]; a[i] = a[m]; a[m] = t; s++;
          sorted[i] = true;
          push({hot: i, msg: 'Swap ' + a[m] + ' and ' + a[i] + '. ' + a[i] + ' is in its final place.'});
        } else {
          sorted[i] = true;
          push({hot: i, msg: a[i] + ' is already in place: no swap needed.'});
        }
      }
      sorted[n - 1] = true;
      push({msg: 'Done in ' + (n - 1) + ' passes: the last item is in place automatically.'});
      return F;
    }
    if (algo === 'insertion') {
      if (n) sorted[0] = true;
      push({msg: 'The first item on its own is sorted. Each pass takes the next item as the <b>key</b>.'});
      for (i = 1; i < n; i++) {
        var key = a[i];
        j = i - 1;
        sorted[i] = true;   /* the key's slot joins the region it moves within */
        push({key: key, keyAt: i, msg: 'Key ' + key + ': take it out, and compare it with the sorted items to its left.'});
        while (j >= 0) {
          c++;
          if (a[j] > key) {
            a[j + 1] = a[j]; s++;
            push({key: key, keyAt: j, cmp: [j + 1], msg: a[j] + ' &gt; ' + key + ': shift ' + a[j] + ' one place right.'});
            j--;
          } else {
            push({key: key, keyAt: j + 1, cmp: [j], msg: a[j] + ' &le; ' + key + ': stop. The gap is at index ' + (j + 1) + '.'});
            break;
          }
        }
        a[j + 1] = key;
        sorted[i] = true;
        push({hot: j + 1, msg: 'Drop ' + key + ' into index ' + (j + 1) + '.'});
      }
      push({msg: 'Done: every key has been placed.'});
      return F;
    }
    /* bubble */
    push({msg: 'Each pass compares neighbours and swaps any pair in the wrong order.'});
    for (var end = n - 1; end > 0; end--) {
      var swapped = false;
      for (i = 0; i < end; i++) {
        c++;
        if (a[i] > a[i + 1]) {
          var u = a[i]; a[i] = a[i + 1]; a[i + 1] = u; s++; swapped = true;
          push({cmp: [i, i + 1], msg: a[i + 1] + ' &gt; ' + a[i] + ': <b>swap</b>.'});
        } else {
          push({cmp: [i, i + 1], msg: a[i] + ' &le; ' + a[i + 1] + ': no swap.'});
        }
      }
      sorted[end] = true;
      if (!swapped && early) {
        for (j = 0; j <= end; j++) sorted[j] = true;
        push({msg: 'No swaps this pass, so the list is sorted: <b>stop early</b>.'});
        return F;
      }
      push({hot: end, msg: 'End of pass ' + (n - end) + ': ' + a[end] + ' has bubbled to its final place.'});
    }
    sorted[0] = true;
    push({msg: 'Done.'});
    return F;
  }

  function build(host) {
    var algo = host.getAttribute('data-algo') || 'selection';
    var list = (host.getAttribute('data-list') || '29,10,14,37,13').split(',').map(function (x) { return parseFloat(x); });
    var target = parseFloat(host.getAttribute('data-target'));
    var early = host.getAttribute('data-early') !== 'off';
    var search = algo === 'linear' || algo === 'binary';
    host.setAttribute('data-nosearch', '');
    var F = frames(algo, list, target, early), at = 0, timer = null;
    var max = Math.max.apply(null, list.map(Math.abs).concat([1]));

    var keyBox = el('div', 'ss-keybox');
    var bars = el('div', 'ss-bars');
    var ptrs = el('div', 'ss-ptrs');
    var msg = el('p', 'ss-msg');
    var counts = el('p', 'ss-counts');
    var bar = el('div', 'ss-bar');
    ['Back', 'Step', 'Run', 'Reset'].forEach(function (t) {
      var b = el('button', 'ss-btn', t); b.type = 'button'; b.setAttribute('data-act', t.toLowerCase()); bar.appendChild(b);
    });
    if (algo === 'insertion') host.appendChild(keyBox);
    host.appendChild(bars);
    host.appendChild(ptrs);
    host.appendChild(msg);
    host.appendChild(counts);
    host.appendChild(bar);

    function draw() {
      var f = F[at];
      bars.innerHTML = ''; ptrs.innerHTML = '';
      f.a.forEach(function (v, i) {
        var col = el('div', 'ss-col');
        var b = el('div', 'ss-b');
        if (algo === 'insertion' && f.key !== null && i === f.keyAt) b.classList.add('is-gap');
        b.style.height = (18 + 82 * Math.abs(v) / max) + '%';
        if (f.sorted[i]) b.classList.add('is-sorted');
        if (f.out[i]) b.classList.add('is-out');
        if (f.cmp.indexOf(i) >= 0) b.classList.add('is-cmp');
        if (f.hot === i) b.classList.add('is-hot');
        b.appendChild(el('span', 'ss-v', String(v)));
        col.appendChild(b);
        col.appendChild(el('span', 'ss-i', String(i)));
        bars.appendChild(col);
        var p = el('span', 'ss-p');
        var names = Object.keys(f.ptr).filter(function (k) { return f.ptr[k] === i; });
        p.textContent = names.join(' ');
        ptrs.appendChild(p);
      });
      if (algo === 'insertion') keyBox.innerHTML = f.key !== null ? 'key <b>' + f.key + '</b>' : '&nbsp;';
      msg.innerHTML = f.msg;
      var extra = search ? '' : ' &middot; ' + (algo === 'insertion' ? 'shifts' : 'swaps') + ': <b>' + f.s + '</b>';
      counts.innerHTML = 'Step ' + at + ' of ' + (F.length - 1) + ' &middot; comparisons: <b>' + f.c + '</b>' + extra;
      bar.querySelector('[data-act="back"]').disabled = at === 0;
      bar.querySelector('[data-act="step"]').disabled = at === F.length - 1;
      bar.querySelector('[data-act="run"]').disabled = at === F.length - 1;
    }
    function stop() { if (timer) { clearInterval(timer); timer = null; bar.querySelector('[data-act="run"]').textContent = 'Run'; } }
    bar.addEventListener('click', function (e) {
      var act = e.target.getAttribute && e.target.getAttribute('data-act');
      if (!act) return;
      if (act === 'step') { stop(); if (at < F.length - 1) at++; }
      else if (act === 'back') { stop(); if (at > 0) at--; }
      else if (act === 'reset') { stop(); at = 0; }
      else if (act === 'run') {
        if (timer) { stop(); return; }
        var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        if (reduce) { at = F.length - 1; }
        else {
          e.target.textContent = 'Pause';
          timer = setInterval(function () { if (at < F.length - 1) { at++; draw(); } else stop(); }, 700);
        }
      }
      draw();
    });
    draw();
  }

  function init() {
    Array.prototype.forEach.call(document.querySelectorAll('.sortsim'), function (h) {
      if (!h.hasAttribute('data-built')) { h.setAttribute('data-built', ''); build(h); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
