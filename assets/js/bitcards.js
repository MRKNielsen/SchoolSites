/* ============================================================
   bitcards.js — BINARY PLACE-VALUE CARDS (optional module)
   Pairs with assets/css/bitcards.css. No dependencies, no build.

     <div class="bitcards" data-bits="8" data-value="0"></div>

   Optional attributes:
     data-bits="8"        how many cards, 1–10 (default 8: 128 … 1)
     data-value="75"      the number to start on (default 0)
     data-target="45"     show a goal: "Make 45" and a tick when it's hit
     data-controls="off"  a static figure: cards can't be flipped

   The CS Unplugged binary cards. Each card shows its place value and
   a row of dots that count it out; a face-up card is a 1, face-down a
   0. Click (or Enter/Space on) a card to flip it; the readout gives
   the bit pattern and the denary sum written out ("64 + 8 + 2 + 1 =
   75"), so students see both directions at once. "Clear" turns every
   card face down.

   The dots are drawn only up to 16 per card — beyond that a card
   just shows its number, because 128 dots can't be counted on a
   projector anyway and the point is made by the small cards.
   Each card is a <button>, so deck.js's keys never fire while one
   has focus (Space flips the card rather than turning the slide).
   ============================================================ */
(function () {
  'use strict';

  function build(host) {
    var n = Math.min(10, Math.max(1, parseInt(host.getAttribute('data-bits'), 10) || 8));
    var max = Math.pow(2, n) - 1;
    var start = Math.min(max, Math.max(0, parseInt(host.getAttribute('data-value'), 10) || 0));
    var target = host.hasAttribute('data-target') ? parseInt(host.getAttribute('data-target'), 10) : null;
    var live = host.getAttribute('data-controls') !== 'off';
    host.setAttribute('data-nosearch', '');

    var goal = null;
    if (target !== null && !isNaN(target)) {
      goal = document.createElement('p');
      goal.className = 'bc-goal';
      host.appendChild(goal);
    }

    var row = document.createElement('div');
    row.className = 'bc-row';
    host.appendChild(row);

    var cards = [];
    for (var i = n - 1; i >= 0; i--) {
      var v = Math.pow(2, i);
      var card = document.createElement(live ? 'button' : 'div');
      if (live) card.type = 'button';
      card.className = 'bc-card';
      card.setAttribute('data-v', v);
      var dots = '';
      if (v <= 16) { for (var d = 0; d < v; d++) dots += '<i></i>'; }
      card.innerHTML = '<span class="bc-dots" data-n="' + v + '">' + dots + '</span>' +
                       '<span class="bc-val">' + v + '</span>' +
                       '<span class="bc-bit"></span>';
      row.appendChild(card);
      cards.push(card);
      if (live) card.addEventListener('click', function () { this.classList.toggle('is-on'); update(); });
    }

    var out = document.createElement('p');
    out.className = 'bc-readout';
    out.setAttribute('aria-live', 'polite');
    host.appendChild(out);

    if (live) {
      var clr = document.createElement('button');
      clr.type = 'button';
      clr.className = 'bc-clear';
      clr.textContent = 'Clear';
      clr.addEventListener('click', function () { set(0); });
      host.appendChild(clr);
    }

    function set(x) {
      cards.forEach(function (c) { c.classList.toggle('is-on', (x & +c.getAttribute('data-v')) !== 0); });
      update();
    }
    function update() {
      var bits = '', parts = [], sum = 0;
      cards.forEach(function (c) {
        var on = c.classList.contains('is-on'), v = +c.getAttribute('data-v');
        bits += on ? '1' : '0';
        c.querySelector('.bc-bit').textContent = on ? '1' : '0';
        if (live) c.setAttribute('aria-pressed', on ? 'true' : 'false');
        c.setAttribute('aria-label', v + ': ' + (on ? 'on, 1' : 'off, 0'));
        if (on) { parts.push(v); sum += v; }
      });
      out.innerHTML = '<code>' + bits + '</code> = ' +
        (parts.length > 1 ? parts.join(' + ') + ' = ' : '') + '<b>' + sum + '</b>';
      if (goal) {
        goal.innerHTML = 'Make <b>' + target + '</b>' + (sum === target ? ' <span class="bc-yes">&#10003; done</span>' : '');
      }
    }
    set(start);
  }

  function init() {
    var hosts = document.querySelectorAll('.bitcards');
    for (var i = 0; i < hosts.length; i++) if (!hosts[i].firstChild) build(hosts[i]);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
