/* ============================================================
   adtsim.js — STACK AND QUEUE SIMULATOR (optional module)
   Pairs with assets/css/adtsim.css. No dependencies, no build.

     <div class="adtsim" data-kind="stack"></div>
     <div class="adtsim" data-kind="queue" data-items="Ava,Lee,Sam,Jo"></div>

   Optional attributes:
     data-kind="stack|queue"  which ADT (default stack)
     data-items="D1,D2,…"     what Push / Enqueue adds next, in turn;
                              after the list runs out (or with none)
                              it carries on D1, D2 … for a stack and
                              R1, R2 … for a queue, by count
     data-start="A,B"         what is in it to begin with
                              (bottom to top, or front to back)
     data-controls="off"      a static figure: no buttons

   A stack stands upright with its top at the top; a queue lies on
   its side, front on the left, and items join at the back. Every
   operation is written into a log ("push D1 · push D2 · pop → D2")
   so the class can check a trace table against it, and the value an
   operation returns is shown on its own line. Popping or dequeuing
   an empty structure doesn't crash: it says so, because that error is
   itself a teaching point (Lesson 5's bracket matching turns on it).

   Every control is a <button>, so Space works the button, not the
   deck. Generated text, so the host opts out of in-lesson search.
   ============================================================ */
(function () {
  'use strict';

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function list(attr) {
    return attr ? attr.split(',').map(function (s) { return s.trim(); }).filter(Boolean) : [];
  }

  function build(host) {
    var stack = host.getAttribute('data-kind') !== 'queue';
    var supply = list(host.getAttribute('data-items'));
    var start = list(host.getAttribute('data-start'));
    var live = host.getAttribute('data-controls') !== 'off';
    host.setAttribute('data-nosearch', '');
    host.classList.add(stack ? 'is-stack' : 'is-queue');

    var items, next, log;
    var name = stack ? { add: 'push', take: 'pop', look: 'peek', end: 'top', what: 'stack' }
                     : { add: 'enqueue', take: 'dequeue', look: 'front', end: 'front', what: 'queue' };

    var view = el('div', 'as-view');
    var ends = el('div', 'as-ends');
    var box = el('div', 'as-box');
    view.appendChild(box);
    if (!stack) {
      ends.innerHTML = '<span>&larr; leaves from the front</span><span>joins at the back &larr;</span>';
      view.appendChild(ends);
    }
    host.appendChild(view);

    var said = el('p', 'as-said');
    var trail = el('p', 'as-log');
    host.appendChild(said);
    host.appendChild(trail);

    var nextChip, bAdd, bTake, bLook;
    if (live) {
      var bar = el('div', 'as-bar');
      bAdd = el('button', 'as-btn as-add'); bAdd.type = 'button';
      bTake = el('button', 'as-btn', name.take + '()'); bTake.type = 'button';
      bLook = el('button', 'as-btn', name.look + '()'); bLook.type = 'button';
      var bReset = el('button', 'as-btn as-reset', 'Reset'); bReset.type = 'button';
      bar.appendChild(bAdd); bar.appendChild(bTake); bar.appendChild(bLook); bar.appendChild(bReset);
      host.appendChild(bar);
      bAdd.addEventListener('click', add);
      bTake.addEventListener('click', take);
      bLook.addEventListener('click', look);
      bReset.addEventListener('click', reset);
    }

    function nextItem() {
      if (next < supply.length) return supply[next];
      return (stack ? 'D' : 'R') + (next + 1);
    }

    function draw(fresh, gone) {
      box.innerHTML = '';
      if (!items.length) box.appendChild(el('span', 'as-empty', 'empty'));
      var order = stack ? items.slice().reverse() : items;
      order.forEach(function (x, i) {
        var c = el('span', 'as-item', x);
        if (i === 0) c.classList.add('is-end');
        if (fresh && x === fresh && (stack ? i === 0 : i === order.length - 1)) c.classList.add('is-new');
        box.appendChild(c);
      });
      if (stack && items.length) {
        var tag = el('span', 'as-toptag', 'top');
        box.insertBefore(tag, box.firstChild);
      }
      trail.textContent = log.length ? log.join('  ·  ') : 'No operations yet.';
      if (bAdd) bAdd.textContent = name.add + '(' + nextItem() + ')';
    }

    function add() {
      var x = nextItem(); next++;
      items.push(x);
      log.push(name.add + ' ' + x);
      said.innerHTML = '';
      draw(x);
    }
    function take() {
      if (!items.length) {
        said.innerHTML = '<span class="as-err">Error: can\'t ' + name.take + ' an empty ' + name.what + '.</span>';
        log.push(name.take + ' → error');
        draw();
        return;
      }
      var x = stack ? items.pop() : items.shift();
      log.push(name.take + ' → ' + x);
      said.innerHTML = name.take + '() returned <b>' + x + '</b>';
      draw();
    }
    function look() {
      if (!items.length) {
        said.innerHTML = '<span class="as-err">Error: nothing to ' + name.look + ' at &mdash; the ' + name.what + ' is empty.</span>';
        return;
      }
      var x = stack ? items[items.length - 1] : items[0];
      log.push(name.look + ' → ' + x);
      said.innerHTML = name.look + '() returned <b>' + x + '</b>, and left it where it is';
      draw();
    }
    function reset() {
      items = start.slice(); next = 0; log = [];
      said.innerHTML = '';
      draw();
    }
    reset();
  }

  function init() {
    Array.prototype.forEach.call(document.querySelectorAll('.adtsim'), function (h) {
      if (!h.hasAttribute('data-built')) { h.setAttribute('data-built', ''); build(h); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
