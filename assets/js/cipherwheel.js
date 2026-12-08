/* ============================================================
   cipherwheel.js — CAESAR CIPHER WHEEL (optional module)
   Pairs with assets/css/cipherwheel.css. No dependencies, no build.

     <div class="cipherwheel" data-key="3"></div>

   Optional attributes:
     data-key="3"          starting key, 0–25 (default 3)
     data-controls="off"   a static figure: no buttons, no readout

   Plaintext alphabet on the outer ring, ciphertext on the inner
   ring. The inner ring turns so that the ciphertext letter for A
   sits under A, which is how a paper wheel is set, so the figure
   matches the wheel students make. The marker over A shows the
   letter pair being read. − and + turn the inner ring one key at a
   time; the readout says "A → D" so the key can be read off the
   wheel as well as from the hub.

   The wheel's letters are generated, so the module carries
   data-nosearch: sitenav's in-lesson search skips it.
   ============================================================ */
(function () {
  'use strict';

  var SVGNS = 'http://www.w3.org/2000/svg';
  var ABC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  var C = 160, STEP = 360 / 26;

  function el(tag, attrs, cls, text) {
    var e = document.createElementNS(SVGNS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (cls) e.setAttribute('class', cls);
    if (text != null) e.textContent = text;
    return e;
  }
  function at(r, i) {
    var a = (i * STEP - 90) * Math.PI / 180;
    return [C + r * Math.cos(a), C + r * Math.sin(a)];
  }
  function ring(parent, r, cls) {
    for (var i = 0; i < 26; i++) {
      var p = at(r, i);
      parent.appendChild(el('text', {
        x: p[0].toFixed(1), y: p[1].toFixed(1),
        transform: 'rotate(' + (i * STEP).toFixed(2) + ' ' + p[0].toFixed(1) + ' ' + p[1].toFixed(1) + ')'
      }, cls, ABC[i]));
    }
  }

  function build(host) {
    var key = parseInt(host.getAttribute('data-key'), 10);
    if (isNaN(key)) key = 3;
    key = ((key % 26) + 26) % 26;
    var controls = host.getAttribute('data-controls') !== 'off';
    host.setAttribute('data-nosearch', '');

    var svg = el('svg', { viewBox: '0 0 320 320', role: 'img' });
    svg.appendChild(el('circle', { cx: C, cy: C, r: 152 }, 'cw-outer'));
    ring(svg, 133, 'cw-plain');
    var inner = el('g', {}, 'cw-inner');
    inner.appendChild(el('circle', { cx: C, cy: C, r: 114 }, 'cw-innerdisc'));
    ring(inner, 96, 'cw-cipher');
    svg.appendChild(inner);
    svg.appendChild(el('circle', { cx: C, cy: C, r: 74 }, 'cw-hub'));
    svg.appendChild(el('text', { x: C, y: 146 }, 'cw-hublab', 'key'));
    var keyval = el('text', { x: C, y: 182 }, 'cw-keyval', '');
    svg.appendChild(keyval);
    svg.appendChild(el('path', { d: 'M151 1 L169 1 L160 12 Z' }, 'cw-mark'));
    svg.appendChild(el('rect', { x: 146, y: 12, width: 28, height: 86, rx: 6 }, 'cw-window'));
    host.appendChild(svg);

    var out = null;
    if (controls) {
      var bar = document.createElement('div');
      bar.className = 'cw-controls';
      var down = document.createElement('button'), up = document.createElement('button');
      down.type = up.type = 'button';
      down.className = up.className = 'cw-btn';
      down.textContent = '−'; up.textContent = '+';
      down.setAttribute('aria-label', 'Key down one');
      up.setAttribute('aria-label', 'Key up one');
      out = document.createElement('span');
      out.className = 'cw-readout';
      out.setAttribute('aria-live', 'polite');
      bar.appendChild(down); bar.appendChild(out); bar.appendChild(up);
      host.appendChild(bar);
      down.addEventListener('click', function () { set(key - 1); });
      up.addEventListener('click', function () { set(key + 1); });
    }

    function set(k) {
      key = ((k % 26) + 26) % 26;
      inner.style.transform = 'rotate(' + (-key * STEP).toFixed(3) + 'deg)';   /* CSS, so it animates */
      keyval.textContent = key;
      svg.setAttribute('aria-label', 'Cipher wheel set to key ' + key + ': plaintext A becomes ' + ABC[key]);
      if (out) out.innerHTML = 'Key <b>' + key + '</b> &middot; A &rarr; <b>' + ABC[key] + '</b>';
    }
    set(key);
  }

  function init() {
    var hosts = document.querySelectorAll('.cipherwheel');
    for (var i = 0; i < hosts.length; i++) if (!hosts[i].firstChild) build(hosts[i]);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
