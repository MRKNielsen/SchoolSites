/* ============================================================
   deck.js — shared slide-deck navigation & interactions
   Load with:  <script src="../../assets/js/deck.js" defer></script>

   Provides:
   - Arrow-key / button / swipe navigation between .slide elements
   - Progress bar (.progress) and counter (.counter) updates
   - #hash deep-linking to slide numbers
   - .reveal-btn → shows .steps li in sequence (data-target="#id")
   - .qcard answer toggles (button.reveal-btn inside .qcard, or data-answer)
   - .ptab / .partpanel part-by-part worked examples
   - Forward nav (→ / space / next) reveals the next hidden step,
     fragment or answer on the slide before advancing
   - "R" key does the same reveal without any chance of advancing
   - A "deck:goto" event ({detail: {slide: index}}) jumps to a slide;
     the nav drawer's in-lesson search uses it
   - Optional on .steps lists: li[data-part] paged steps and
     li[data-reveal-svg] / li[data-fill-svg] diagram-layer reveals, and
     list data-shown (see syncStepExtras)
   ============================================================ */
(function () {
  "use strict";

  const slides = Array.from(document.querySelectorAll(".slide"));
  if (!slides.length) return;
  const progress = document.querySelector(".progress");
  const counter = document.querySelector(".counter");
  let cur = Math.max(0, slides.findIndex(s => s.classList.contains("active")));

  /* Layout state for the active slide:
     - .overflowing → content taller than viewport: 15% top buffer applies
       (measured against the base 5vh padding so the buffer itself
       doesn't flip the result back and forth)
     - body.has-more → bottom fade zone while unscrolled content remains */
  function updateFade() {
    const s = slides[cur];
    const extra = s.classList.contains("overflowing") ? window.innerHeight * 0.10 : 0;
    s.classList.toggle("overflowing", s.scrollHeight - extra > s.clientHeight + 1);
    const more = s.scrollHeight - s.scrollTop - s.clientHeight > 8;
    document.body.classList.toggle("has-more", more);
  }
  slides.forEach(s => s.addEventListener("scroll", updateFade, { passive: true }));
  window.addEventListener("resize", updateFade);
  window.addEventListener("load", updateFade); /* re-check once fonts/images are in */
  /* reveals/tabs change slide height — re-check after any click */
  document.addEventListener("click", () => requestAnimationFrame(updateFade));

  function go(i) {
    if (i < 0 || i >= slides.length) return;
    if (i !== cur) hideReveals(slides[cur]);
    slides[cur].classList.remove("active");
    cur = i;
    slides[cur].classList.add("active");
    if (progress) progress.style.width = ((cur + 1) / slides.length * 100) + "%";
    if (counter) counter.textContent = (cur + 1) + " / " + slides.length;
    history.replaceState(null, "", "#" + (cur + 1));
    updateTag();
    updateFade();
    markMenu();
  }

  /* ---- Reveals ------------------------------------------------------
     Everything still hidden on a slide - .steps items, .frag fragments
     and .qcard answers - is revealed one piece at a time, in document
     order, by the right arrow / space / "next" button, before the deck
     moves on. Buttons and keys share one source of truth (the DOM), so
     a step revealed by the arrow still leaves its button on the right
     label. Backward nav un-reveals fragments only: steps and answers
     stay up, so backing out of a worked example is a single press. */

  const HIDDEN = ".steps > li:not(.shown), .frag:not(.on), [data-answer-for]:not(.shown)";
  const stepBtns = new Map();   /* <ul|ol class="steps">  -> { btn, label } */
  const ansBtns = new Map();    /* answer element         -> { btn, label } */

  function syncFragBtns(s) {
    const left = s.querySelector(".frag:not(.on)");
    s.querySelectorAll(".reveal-btn[data-frag]").forEach(b => b.classList.toggle("done", !left));
  }
  /* Two optional behaviours on a .steps list, both driven by what is
     currently .shown, so buttons, arrow keys and the reset on leaving a
     slide all agree:
       - paged steps: <li data-part="x"> items are grouped by part; once a
         part has started, items of the other parts are hidden, so each
         part of a worked example gets the whole slide to itself.
       - <li data-reveal-svg="id"> toggles .revealed on the SVG element
         with that id while the step is shown (see svg .gated in deck.css). */
  function syncStepExtras(list) {
    const items = Array.from(list.querySelectorAll(":scope > li"));
    // expose how many steps are showing, so a deck script can fade its own
    // figures in with the working (MutationObserver on data-shown)
    const nShown = items.filter(li => li.classList.contains("shown")).length;
    if (list.dataset.shown !== String(nShown)) list.dataset.shown = nShown;
    if (items.some(li => li.dataset.part)) {
      let hi = -1;
      items.forEach((li, i) => { if (li.classList.contains("shown")) hi = i; });
      const part = hi >= 0 ? items[hi].dataset.part : null;
      items.forEach(li => { li.style.display = (part === null || li.dataset.part === part) ? "" : "none"; });
    }
    let top = -1;
    items.forEach((li, i) => { if (li.classList.contains("shown")) top = i; });
    items.forEach((li, i) => {
      if (li.dataset.revealSvg) {
        // a layer belongs to its step: off again once another part takes over
        const t = document.getElementById(li.dataset.revealSvg);
        if (t) t.classList.toggle("revealed", li.classList.contains("shown") && li.style.display !== "none");
      }
      if (li.dataset.fillSvg) {
        // sticky layer: stays on once the working has reached this step,
        // whichever part is showing; clears only when the list resets
        const f = document.getElementById(li.dataset.fillSvg);
        if (f) f.classList.toggle("revealed", i <= top);
      }
    });
  }
  function syncStepBtn(list) {
    if (list) syncStepExtras(list);
    const rec = list && stepBtns.get(list);
    if (!rec) return;
    const done = list.querySelector(":scope > li") && !list.querySelector(":scope > li:not(.shown)");
    rec.btn.textContent = done ? "Reset \u21ba" : rec.label;
  }
  function syncAnsBtn(a) {
    // a question card whose answer is up carries .revealed (multiple-choice
    // cards use it to ring the right option)
    const card = a.closest(".qcard");
    if (card) card.classList.toggle("revealed", a.classList.contains("shown"));
    const rec = ansBtns.get(a);
    if (rec) rec.btn.textContent = a.classList.contains("shown") ? "Hide \u2715" : rec.label;
  }

  /* A reveal sitting in a part-panel that isn't on screen must not eat
     an arrow press - the room would see nothing happen. */
  function onScreen(el) {
    const p = el.closest(".partpanel");
    return !p || p.classList.contains("shown");
  }
  /* Reveal the next hidden thing on this slide; false when none is left. */
  function revealNext(s) {
    const el = Array.from(s.querySelectorAll(HIDDEN)).find(onScreen);
    if (!el) return false;
    if (el.matches(".steps > li")) { el.classList.add("shown"); syncStepBtn(el.parentElement); }
    else if (el.classList.contains("frag")) { el.classList.add("on"); syncFragBtns(s); }
    else { el.classList.add("shown"); syncAnsBtn(el); }
    return true;
  }
  /* Working and answers start hidden every time a slide is shown, so a
     slide revisited (or reached from the menu) never gives the answer away. */
  function hideReveals(s) {
    s.querySelectorAll(".steps > li.shown").forEach(li => li.classList.remove("shown"));
    s.querySelectorAll(".steps").forEach(syncStepBtn);
    s.querySelectorAll("[data-answer-for].shown").forEach(a => { a.classList.remove("shown"); syncAnsBtn(a); });
    s.querySelectorAll(".frag.on").forEach(f => f.classList.remove("on"));
    syncFragBtns(s);
  }
  function revealNextFrag(s) {
    const f = s.querySelector(".frag:not(.on)");
    if (f) { f.classList.add("on"); syncFragBtns(s); return true; }
    return false;
  }
  function unrevealLastFrag(s) {
    const on = s.querySelectorAll(".frag.on");
    if (on.length) { on[on.length - 1].classList.remove("on"); syncFragBtns(s); return true; }
    return false;
  }
  function next() { if (!revealNext(slides[cur])) go(cur + 1); updateFade(); }
  function prev() { if (!unrevealLastFrag(slides[cur])) go(cur - 1); updateFade(); }

  /* Buttons: <button data-nav="prev|next|first|last"> */
  document.querySelectorAll("[data-nav]").forEach(btn => {
    btn.addEventListener("click", () => {
      const d = btn.dataset.nav;
      if (d === "prev") prev();
      else if (d === "next") next();
      else if (d === "first") go(0);
      else if (d === "last") go(slides.length - 1);
    });
  });

  /* Keyboard */
  document.addEventListener("keydown", e => {
    if (e.target.matches("input, textarea, select")) return;
    const m = document.querySelector(".slidemenu");
    if (m && !m.hidden) return;           /* menu open: let it own the keyboard */
    if (/^[1-9]$/.test(e.key)) {          /* jump to <section data-lesson="n"> */
      const t = slides.findIndex(s => s.dataset.lesson === e.key);
      if (t >= 0) { go(t); return; }
    }
    switch (e.key) {
      case "ArrowRight": case "PageDown": case " ": next(); e.preventDefault(); break;
      case "ArrowLeft": case "PageUp": prev(); e.preventDefault(); break;
      case "Home": go(0); break;
      case "End": go(slides.length - 1); break;
      case "r": case "R": revealNext(slides[cur]); break;
      case "f": case "F":
        document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
        break;
    }
  });

  /* Per-slide topic in the lesson tag: <section data-topic="Lesson 2 · …"> */
  const tagEl = document.querySelector(".lessontag");
  const tagDefault = tagEl ? tagEl.textContent : "";
  function updateTag() {
    if (tagEl) tagEl.textContent = slides[cur].dataset.topic || tagDefault;
  }

  /* Touch swipe.
     Dragging a range slider is a horizontal gesture too, so a swipe that
     starts on a control must not also advance the slide — on a touchscreen
     (interactive whiteboard, iPad) that made sliders look broken: the deck
     jumped away mid-drag. Opt anything else out with [data-noswipe]. */
  const NOSWIPE = "input, textarea, select, [data-noswipe]";
  let x0 = null;
  document.addEventListener("touchstart", e => {
    const t = e.target;
    x0 = (t && t.closest && t.closest(NOSWIPE)) ? null : e.touches[0].clientX;
  }, { passive: true });
  document.addEventListener("touchend", e => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 60) (dx < 0 ? next() : prev());
    x0 = null;
  }, { passive: true });

  /* Step reveals: <button class="reveal-btn" data-target="#steps1">Show working</button>
     (data-steps="steps1" is the legacy spelling and is accepted too).
     State lives in the DOM so the arrow keys and the button agree. */
  function wireSteps(btn) {
    const list = btn.dataset.target ? document.querySelector(btn.dataset.target)
      : btn.dataset.steps ? document.getElementById(btn.dataset.steps)
      : btn.closest(".slide") && btn.closest(".slide").querySelector(".steps");
    if (!list) return;
    stepBtns.set(list, { btn: btn, label: btn.textContent });
    btn.addEventListener("click", () => {
      const li = list.querySelector(":scope > li:not(.shown)");
      if (li) li.classList.add("shown");
      else list.querySelectorAll(":scope > li").forEach(x => x.classList.remove("shown"));
      syncStepBtn(list);
    });
  }

  /* Answer toggles: <button class="reveal-btn" data-answer="#a1">Show answer</button>
     or a .reveal-btn inside a .qcard (toggles its .a) */
  function wireAnswer(btn) {
    const a = btn.dataset.answer
      ? document.querySelector(btn.dataset.answer)
      : btn.closest(".qcard") && btn.closest(".qcard").querySelector(".a");
    if (!a) return;
    a.setAttribute("data-answer-for", "");   /* marks it for arrow-key reveal */
    ansBtns.set(a, { btn: btn, label: btn.textContent });
    btn.addEventListener("click", () => { a.classList.toggle("shown"); syncAnsBtn(a); });
  }

  document.querySelectorAll(".reveal-btn").forEach(btn => {
    if (btn.dataset.frag !== undefined)
      btn.addEventListener("click", () => revealNextFrag(btn.closest(".slide")));
    else if (btn.dataset.answer || btn.closest(".qcard")) wireAnswer(btn);
    else wireSteps(btn);
  });

  /* Part tabs: <button class="ptab" data-part="#p1"> + <div class="partpanel" id="p1"> */
  document.querySelectorAll(".ptab").forEach(tab => {
    tab.addEventListener("click", () => {
      const scope = tab.closest(".slide");
      scope.querySelectorAll(".ptab").forEach(t => {
        if (t.classList.contains("active")) t.classList.replace("active", "done");
      });
      tab.classList.add("active");
      tab.classList.remove("done");
      scope.querySelectorAll(".partpanel").forEach(p => p.classList.remove("shown"));
      const panel = document.querySelector(tab.dataset.part);
      if (panel) panel.classList.add("shown");
    });
  });

  /* Slide-jump menu (opt-in): needs a .slidemenu overlay containing
     .menugrid, plus a .menubtn to open it. Entries are built from every
     slide carrying data-menu. Absent markup → nothing happens. */
  const menu = document.querySelector(".slidemenu");
  const menuGrid = menu && menu.querySelector(".menugrid");
  let menuItems = [];
  if (menuGrid) {
    slides.forEach((s, i) => {
      const item = document.createElement("button");
      item.className = "menuitem";
      item.innerHTML = '<span class="mi-num">' + String(i + 1).padStart(2, "0") + "</span>" +
                       '<div class="mi-title"></div>';
      item.querySelector(".mi-title").textContent = s.dataset.menu || "Slide " + (i + 1);
      item.addEventListener("click", () => { go(i); closeMenu(); });
      menuGrid.appendChild(item);
    });
    menuItems = Array.from(menuGrid.children);
  }
  function markMenu() {
    menuItems.forEach((m, i) => m.classList.toggle("active", i === cur));
  }
  function openMenu() { if (!menu) return; markMenu(); menu.hidden = false; }
  function closeMenu() { if (menu) menu.hidden = true; }
  function toggleMenu() { if (menu) (menu.hidden ? openMenu() : closeMenu()); }
  document.querySelectorAll(".menubtn").forEach(b => b.addEventListener("click", toggleMenu));
  document.querySelectorAll(".menuclose").forEach(b => b.addEventListener("click", closeMenu));
  if (menu) {
    document.addEventListener("keydown", e => {
      if (e.key === "Escape") closeMenu();
      else if ((e.key === "m" || e.key === "M") && !e.target.matches("input, textarea, select")) toggleMenu();
    });
  }

  /* Jump requests from outside the deck — sitenav.js's in-lesson search
     dispatches deck:goto with a 0-based slide index. preventDefault()
     tells the sender a deck took it; without that it falls back to the
     legacy decks' own go(). */
  document.addEventListener("deck:goto", e => {
    const i = e.detail && e.detail.slide;
    if (Number.isInteger(i) && i >= 0 && i < slides.length) { go(i); e.preventDefault(); }
  });

  /* Countdown timer: <div class="timer" data-minutes="15"></div>
     Built here so any slide can carry one. − / + change it a minute at a
     time (also while running); Start/Pause and Reset. At zero it flashes
     and gives a short beep. It keeps running if you change slide. */
  document.querySelectorAll(".timer").forEach(el => {
    let total = Math.max(1, parseInt(el.dataset.minutes, 10) || 10) * 60;
    let left = total, tick = null;
    el.innerHTML =
      '<span class="t-lbl">Timer</span>' +
      '<button type="button" class="t-btn" data-t="minus" aria-label="One minute less">−</button>' +
      '<span class="t-time" aria-live="polite"></span>' +
      '<button type="button" class="t-btn" data-t="plus" aria-label="One minute more">+</button>' +
      '<button type="button" class="t-btn t-go" data-t="go">Start</button>' +
      '<button type="button" class="t-btn" data-t="reset">Reset</button>';
    const shown = el.querySelector(".t-time"), goBtn = el.querySelector(".t-go");
    const fmt = n => Math.floor(n / 60) + ":" + String(n % 60).padStart(2, "0");
    const draw = () => { shown.textContent = fmt(left); };
    function beep() {
      try {
        const A = window.AudioContext || window.webkitAudioContext, ctx = new A();
        [0, 0.35, 0.7].forEach(t => {
          const o = ctx.createOscillator(), g = ctx.createGain();
          o.frequency.value = 880; o.connect(g); g.connect(ctx.destination);
          g.gain.setValueAtTime(0.25, ctx.currentTime + t);
          g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + t + 0.3);
          o.start(ctx.currentTime + t); o.stop(ctx.currentTime + t + 0.3);
        });
      } catch (e) { /* no audio — the flash is enough */ }
    }
    function stop() { clearInterval(tick); tick = null; goBtn.textContent = left ? "Start" : "Done"; }
    function start() {
      if (!left) return;
      el.classList.remove("up"); goBtn.textContent = "Pause";
      tick = setInterval(() => {
        left = Math.max(0, left - 1); draw();
        if (!left) { stop(); el.classList.add("up"); beep(); }
      }, 1000);
    }
    el.addEventListener("click", e => {
      const b = e.target.closest("[data-t]");
      if (!b) return;
      e.stopPropagation(); b.blur();   /* keep Space/arrows for the deck */
      const t = b.dataset.t;
      if (t === "go") { tick ? stop() : start(); }
      else if (t === "reset") { stop(); left = total; el.classList.remove("up"); goBtn.textContent = "Start"; }
      else {
        const d = t === "plus" ? 60 : -60;
        total = Math.min(99 * 60, Math.max(60, total + d));
        left = tick ? Math.min(99 * 60, Math.max(1, left + d)) : total;
        el.classList.remove("up"); if (!tick) goBtn.textContent = "Start";
      }
      draw();
    });
    draw();
  });

  /* Init: honour #n in URL, set chrome */
  const fromHash = parseInt(location.hash.slice(1), 10);
  slides.forEach(s => s.classList.remove("active"));
  cur = (!isNaN(fromHash) && fromHash >= 1 && fromHash <= slides.length) ? fromHash - 1 : 0;
  slides[cur].classList.add("active");
  if (progress) progress.style.width = ((cur + 1) / slides.length * 100) + "%";
  if (counter) counter.textContent = (cur + 1) + " / " + slides.length;
  updateTag();
  updateFade();
})();
