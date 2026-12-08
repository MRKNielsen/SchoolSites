/* ============================================================
   hashdemo.js — HASH MACHINE (optional module)
   Pairs with assets/css/hashdemo.css. No dependencies, no build.

     <div class="hashdemo" data-word="MARS"></div>

   Optional attributes:
     data-word="MARS"     the starting input
     data-real="off"      hide the SHA-256 row (toy hash only)

   A text box, then two hashes of whatever is typed:
   - the booklet's toy "Kepler hash": letters A = 1 … Z = 26 added up,
     last two digits kept, with the working shown, so the class can
     check the booklet's method;
   - a real SHA-256 from the browser's own crypto (crypto.subtle),
     64 hex digits. Every digit that differs from the previous hash
     is highlighted, so changing one letter shows the avalanche:
     about 60 of 64 digits change.
   The contrast is the lesson: the toy hash barely moves (MARS 51,
   MART 52) and is easy to collide (DOME = MODE = 37); the real one
   is unrecognisable after one letter.

   crypto.subtle needs a secure context. GitHub Pages is https, and
   Chromium treats file:// as secure too; where it is missing the
   SHA-256 row says so instead of failing.

   deck.js, sitenav.js and workbook.js all ignore keystrokes in an
   <input>, so typing here never turns the slide.
   ============================================================ */
(function () {
  'use strict';

  function keplerHash(text) {
    var vals = [];
    var up = text.toUpperCase();
    for (var i = 0; i < up.length; i++) {
      var c = up.charCodeAt(i);
      if (c >= 65 && c <= 90) vals.push(c - 64);
    }
    var sum = vals.reduce(function (a, b) { return a + b; }, 0);
    return { vals: vals, sum: sum, hash: sum % 100 };
  }

  function hex(buf) {
    var b = new Uint8Array(buf), s = '';
    for (var i = 0; i < b.length; i++) s += ('0' + b[i].toString(16)).slice(-2);
    return s;
  }

  function build(host) {
    var real = host.getAttribute('data-real') !== 'off' && window.crypto && window.crypto.subtle;
    host.setAttribute('data-nosearch', '');

    var lab = document.createElement('label');
    lab.className = 'hd-inlab';
    lab.textContent = 'Type a password';
    var input = document.createElement('input');
    input.type = 'text';
    input.className = 'hd-input';
    input.spellcheck = false;
    input.autocomplete = 'off';
    input.value = host.getAttribute('data-word') || 'MARS';
    lab.appendChild(input);
    host.appendChild(lab);

    var rowK = document.createElement('div');
    rowK.className = 'hd-row';
    rowK.innerHTML = '<span class="hd-name">Kepler hash <small>(toy)</small></span><span class="hd-work"></span><span class="hd-out hd-kepler"></span>';
    host.appendChild(rowK);

    var rowS = document.createElement('div');
    rowS.className = 'hd-row hd-real';
    rowS.innerHTML = '<span class="hd-name">SHA-256 <small>(real)</small></span><span class="hd-out hd-sha"></span><span class="hd-changed"></span>';
    host.appendChild(rowS);
    if (host.getAttribute('data-real') === 'off') rowS.hidden = true;
    else if (!real) rowS.querySelector('.hd-sha').textContent = 'Not available in this browser.';

    var work = rowK.querySelector('.hd-work'), outK = rowK.querySelector('.hd-kepler');
    var outS = rowS.querySelector('.hd-sha'), changed = rowS.querySelector('.hd-changed');
    var prev = null, ticket = 0;

    function update() {
      var k = keplerHash(input.value);
      work.textContent = k.vals.length ? k.vals.join(' + ') + ' = ' + k.sum : 'no letters';
      outK.textContent = k.vals.length ? String(k.hash) : '—';
      if (!real) return;
      var mine = ++ticket;
      window.crypto.subtle.digest('SHA-256', new TextEncoder().encode(input.value)).then(function (buf) {
        if (mine !== ticket) return;                 /* a later keystroke won */
        var h = hex(buf), html = '', n = 0;
        for (var i = 0; i < h.length; i++) {
          var diff = prev !== null && prev[i] !== h[i];
          if (diff) n++;
          html += (diff ? '<b>' + h[i] + '</b>' : h[i]) + ((i % 8 === 7 && i < 63) ? ' ' : '');
        }
        outS.innerHTML = html;
        changed.textContent = prev === null ? '' : n + ' of 64 digits changed';
        prev = h;
      });
    }
    input.addEventListener('input', update);
    update();
  }

  function init() {
    var hosts = document.querySelectorAll('.hashdemo');
    for (var i = 0; i < hosts.length; i++) if (!hosts[i].firstChild) build(hosts[i]);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
