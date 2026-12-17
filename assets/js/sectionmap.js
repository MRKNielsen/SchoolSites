/* ============================================================
   sectionmap.js — SECTION MAP LANDING PAGES (see sectionmap.css)
   Draws the icon row, chapter key and section cards, and runs the
   search box. The page supplies, before this script:
     window.SECTION_MAP   { chapters, sections, icons }  (sections.js)
     window.SECTION_LINKS { '2A': {summary, slides, questions,
                            questionsSolutions, exit, exitSolutions} }
   Chapter number n is coloured by --cn / --cnt in sectionmap.css.
   ============================================================ */
(function () {
"use strict";
const { chapters, sections, icons } = window.SECTION_MAP;
const links = window.SECTION_LINKS || {};
/* [key, label, solutions key]: a third value adds a small tick button beside it for the solutions */
const labels = [['summary','Summary sheet'],['questions','Practice questions','questionsSolutions'],['slides','Lesson slides'],['exit','Exit ticket','exitSolutions']];
/* soft hyphens, so long words can break under a narrow icon */
const soft = s => ['electro|phoresis','Recombi|nation','transfor|mation','Immuno|therapy','Environ|mental','fermen|tation','engineer|ing','Phylo|genetic','related|ness','Agri|cultural','appli|cations','respir|ation','migra|tion','Intro|ducing'].reduce((x, w) => x.replace(w.replace('|', ''), w.replace('|', '\u00ad')), s);
const esc = s => s.replace(/[&<>"]/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
const svg = c => `<svg class="ico" viewBox="0 0 48 48" aria-hidden="true">${icons[c]}</svg>`;
const col = ch => `--k:var(--c${ch});--t:var(--c${ch}t)`;
const tick = '<svg class="tick" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
const button = (c, key, name, cls = '') => {
  const url = (links[c]?.[key] || '').trim();
  return url ? `<a class="btn${cls}"${cls && ' title="Solutions"'} href="${esc(url)}" target="_blank" rel="noopener">${name}</a>` : `<span class="btn${cls}"${cls && ' title="Solutions (coming soon)"'}>${name}<span class="sr"> (coming soon)</span></span>`;
};
const item = (c, [key, name, sol]) => sol
  ? `<div class="pair">${button(c, key, name)}${button(c, sol, `${tick}<span class="sr">${name} solutions</span>`, ' sol')}</div>`
  : button(c, key, name);

document.getElementById('beads').innerHTML = sections.map(s =>
  `<a class="bead" href="#k-${s.c}" style="${col(s.ch)}"><span class="ball">${svg(s.c)}</span><span class="bcode">${s.c}</span><span class="bname">${esc(soft(s.t))}</span></a>`).join('');

document.querySelectorAll('[data-tick]').forEach(e => { e.innerHTML = tick; });

document.getElementById('legend').innerHTML = Object.keys(chapters).map(ch =>
  `<span style="${col(ch)}">${esc(chapters[ch])}</span>`).join('');

const qEl = document.getElementById('q');
function render() {
  const q = qEl.value.trim().toLowerCase();
  const hit = s => !q || `${s.c} ${s.t} ${chapters[s.ch]}`.replace(/\u00ad/g, '').toLowerCase().includes(q);
  const html = Object.keys(chapters).map(ch => {
    const cards = sections.filter(s => s.ch == ch && hit(s)).map(s => `<article class="card" id="k-${s.c}" style="${col(s.ch)}">
      <div class="top"><span class="code">${svg(s.c)}</span><h3><span class="hc">${s.c}</span>${esc(s.t)}</h3></div>
      <div class="links">${labels.map(l => item(s.c, l)).join('')}</div></article>`).join('');
    return cards && `<h2>${chapters[ch]}</h2><div class="grid">${cards}</div>`;
  }).join('');
  document.getElementById('list').innerHTML = html;
  document.getElementById('empty').hidden = !!html;
  document.getElementById('note').hidden = !html.includes('(coming soon)');
}
document.getElementById('beads').addEventListener('click', () => { if (qEl.value) { qEl.value = ''; render(); } });
qEl.addEventListener('input', render);
render();

/* The cards are drawn by script, so a link straight to #k-4C has to be
   followed again once they exist. */
if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
})();
