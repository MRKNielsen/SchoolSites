# KNISchoolSites — instructions for Claude sessions

This repo is a GitHub Pages site of class materials (slide decks, booklets,
landing pages) maintained by several educators, each working with Claude.
**All new and migrated content must use the shared design system. Do not
write per-page inline `<style>` blocks or invent new palettes.**

## Required reading

@ROADMAP.md

The file imported above is mandatory and is loaded into every session. It
carries the working rules (claim before starting, tick and date on
landing), the per-session checklist, the copyright and student-data
guardrails, and the list of decisions already settled. Follow it.

Its companion **`ROADMAP-DETAIL.md`** is the master roadmap: the full
inventory, the definition of done, and the shared pool of outstanding
jobs in effort order. Each teacher also has **`roadmap/<name>.md`** for
their own current work and landing log — find yours with
`git config user.name` and the who's-who table in `ROADMAP.md`. Neither
is auto-imported — **open both with Read before picking up, finishing or
adding any build-out work**. Record what landed in *your* file, never in
the master's body or another teacher's file.

In short: this file says *how* to build, `ROADMAP.md` says *how we work*,
`ROADMAP-DETAIL.md` says *what is left*, and `roadmap/<name>.md` says
*what you're doing*.

## Design system (mandatory)

Every slide deck links exactly these shared assets (adjust relative depth):

```html
<link rel="stylesheet" href="../../assets/css/tokens.css">
<link rel="stylesheet" href="../../assets/css/deck.css">
<link rel="stylesheet" href="../../assets/css/sitenav.css">
<script src="../../assets/js/deck.js" defer></script>
<script src="../../assets/js/sitenav.js" defer></script>
```

The last two lines are the site-wide nav drawer and go on **every** page
type, not just decks — see "Site-wide navigation" below.

Plus the fonts:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bitter:wght@500;700;800&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
```

- `assets/css/tokens.css` — global design tokens (colours, fonts, spacing).
  The only place raw colour values may be defined.
- `assets/css/deck.css` — the canonical slide system: layout, chrome,
  callout boxes, pedagogy tags, reveals, maths markup, tables, print rules.
- `assets/js/deck.js` — shared navigation (keys/buttons/swipe), progress,
  step reveals, answer toggles, part tabs, scroll-fade, slide-jump menu.
  Never copy nav JS into a deck.

Optional modules — link only when a deck uses them:

- `assets/css/teachtools.css` + `assets/js/teachtools.js` — the teacher's
  toolbox (pen, highlighter, eraser, timer, pop-out whiteboard — which can
  also dock as a 70/30 split with the slide on the left, via its bar button
  or the toolbox's "Split view" — ruler, measure, protractor, "Lesson PDF"
  export, delete writing) on a tab at the right edge. Link the CSS after
  deck.css and the script (`defer`) after deck.js; no markup needed. Writing
  is stored per deck in localStorage (`teachtools:<path>`) until deleted.
  The 2027 Specialist decks in
  `year12-specialist/2027/slides/` use it.

- `assets/css/quiz.css` + `assets/js/quiz.js` — multiple-choice retrieval
  quizzes. A unit-local `questions.js` sets
  `window.RETRIEVAL_QUESTIONS = [{deck, q, opts, ans}]`; a slide marked
  `class="slide quiz-slide" data-quiz-before="9" data-quiz-count="5"`
  containing `<div class="quiz-container"></div>` draws that many
  questions at random from earlier lessons and scores them. Add
  `data-quiz-exclude="4"` (comma-separated deck numbers) where a unit has
  an **optional** lesson inside an otherwise sequential run — without it a
  class that skipped that lesson gets cold-called on content it never saw.
  Year 7 Space uses it for Lesson 4. Add `data-quiz-recent="3"` to
  weight the draw: that many questions come from the most recent lesson
  left in the pool, the rest from older lessons. Year 7 Forces uses it
  with `data-quiz-exclude="0"`, because its deck 0 is Lesson 1's
  prior-knowledge warm-up (`data-quiz-before="1"`). quiz.css also
  styles a standalone quiz page (`<body class="quizapp-page theme-X">`).
- `assets/css/orbit.css` + `assets/js/orbit.js` — the orbital phase
  visualiser. Markup is one line, `<div class="orbitsim"></div>`; the JS
  builds the SVG scene (Sun, Earth, orbiting Moon with its lit half
  always facing the Sun) plus a phase disc, slider, play button and
  hemisphere toggle. Attributes: `data-hemisphere="south|north"`
  (default south — a waxing Moon is lit on the **left** in Melbourne),
  `data-start="0..1"`, `data-labels="off"`. ~3.5 KB gzipped, no
  dependencies. Colours come from tokens so it follows the theme;
  controls are hidden in print. Live in `styleguide/deck-demo.html`.
- `assets/css/seasonsim.css` + `assets/js/seasonsim.js` — the seasons
  visualiser. Markup is one line, `<div class="seasonsim"></div>`; the JS
  builds the SVG (Sun, Earth on a circular orbit, and a close-up of Earth
  with its lit half, equator and tropics), a readout naming the season,
  date and sub-solar latitude, plus play/scrub/hemisphere controls.
  Attributes: `data-hemisphere="south|north"` (default south — names the
  Australian season), `data-start="0..1"` measured **from the December
  solstice**, `data-labels="off"`. Colours come from tokens; controls are
  hidden in print. Live in `styleguide/deck-demo.html`.
  **Two things about it are deliberate and should not be "simplified".**
  The close-up holds the axis at a *fixed screen angle* and swings the lit
  half around it — rotating Earth instead so the Sun stays on the left is
  easier to write and teaches the exact opposite of the mechanism. And the
  orbit is a **circle**: eccentricity is 0.017, so a circle is very nearly
  right, and a visibly elliptical orbit with the Sun in the middle is what
  produces "it's summer because we're closer". Space deck 2 slide 7 was
  drawn that way and had to be redrawn for precisely that reason, and
  `revision1.html` slide 25 — the *model answer* for "explain why the
  seasons are opposite" — shipped with a 3:1 ellipse and the Sun at its
  centre until Oct 2026. **This applies to every hand-drawn orbit in the
  repo, not just the widget.** Draw the orbit as a `<circle>` with the
  Sun at its centre and every Earth position exactly on it, and assert
  it: compute each Earth's distance to the Sun and fail the build if
  they differ. `revision1_figs.py`'s model figure is the worked example.
- `assets/css/binomsim.css` + `assets/js/binomsim.js` — the binomial →
  normal visualiser for 15F. Markup is one line,
  `<div class="binomsim"></div>`; the JS builds the SVG (exact
  `Bi(n,p)` bars with the `N(np, np(1-p))` curve over them, mean line,
  auto-thinning axis), two sliders and a readout that states `np`,
  `n(1-p)` and a verdict on the `> 5` guideline. Attributes:
  `data-n`, `data-p`, `data-nmax` (default 200), `data-controls="off"`
  for a static figure. The window is ±4σ round the mean, clipped to
  `[0, n]`, widening to the full support when that would leave fewer
  than six bars. **The pmf is computed in log space via a Lanczos
  log-gamma** — `n!` overflows a double at 171 and the naive recurrence
  from `P(0) = (1-p)^n` underflows to zero for extreme `p`, so either
  shortcut draws an empty chart at exactly the settings the widget
  exists to demonstrate. Colours come from tokens; sliders are hidden
  in print. Live in `styleguide/deck-demo.html`.
- `assets/css/leversim.css` + `assets/js/leversim.js` — the lever
  balance for Year 7 Forces Experiment 4. Markup is one line,
  `<div class="leversim"></div>`; the JS builds a metre stick on a
  fulcrum at its 50 cm mark, a load on the left, slotted effort masses
  on the right (drag them, or use the slider), the two arm dimensions,
  a readout of mass × arm on each side and a verdict, plus effort-mass
  buttons and a *Let go* / *Hold it level* toggle. Attributes:
  `data-load` (g, default 100), `data-loadarm` (cm, default 20),
  `data-effort`, `data-arm`, `data-masses="50,100,150,200"`,
  `data-moveload="on"` for a load-arm slider, `data-hold="off"` to
  start free. **It starts held level on purpose** so students predict
  before they see the answer. Balanced means within half a centimetre
  of the exact point, because positions move in whole centimetres (a
  150 g effort balances at 13 cm, not 13.3); an exact-equality test
  would never call it balanced. The stick's own weight sits on the
  fulcrum and is left out, as in the experiment. Labels and dimensions
  are drawn level at the tipped positions. Colours come from tokens;
  controls are hidden in print. Live in `styleguide/deck-demo.html`.
- `assets/css/particlesim.css` + `assets/js/particlesim.js` — the
  particle box, first of the 2027 Year 7 interactives (see "Interactives
  2027" in ROADMAP-DETAIL.md). Markup is one line,
  `<div class="particlesim"></div>`; the JS builds a sealed container of
  48 particles, a thermometer, a temperature–time graph, a strip of
  minute-by-minute readings and the controls (Heat it / Let it cool /
  Start–Pause / Reset, speed, substance, amount ×1/×2, freezer for
  water, *Stop each minute*, *Show numbers*, graph, melting-point marks).
  Attributes: `data-substance` / `data-substances` (`water`, `lauric`,
  `wax`), `data-start` (°C), `data-mode="heat|cool"`,
  `data-layout="scene"` (box and thermometer only — use it beside a
  column of questions), `data-controls="simple"` (one row — use it in
  decks), `data-numbers="off"`, `data-graph="off"`, `data-stop="on"`.
  **The temperature comes from an energy model, not from the
  particles**: energy H in "°C of liquid", with a plateau of `Lf` at the
  melting point and `Lv` at the boiling point, and
  `dH/dt = (P·heating − k·m^(2/3)·(T − surroundings)) / m`. Water uses
  real ratios (ice and steam 0.5, Lf 80, Lv 540) and heats at the rate
  of Experiment 2's Task 2.1 data; lauric acid's latent heat is set so
  its cooling curve matches the booklet's example class (65 °C, a
  plateau at 44 °C from about 4 to 9 minutes, ≈ 30 °C at 13 minutes);
  candle wax is a mixture that melts over 46–64 °C, so its curve slopes
  gently instead of going flat. The particles only *show* the fractions
  the model gives. **Their rules are the booklet's and must not be
  "improved"**: one size and one colour in every state (a particle never
  changes when it melts or boils), solid = a regular touching pattern
  that vibrates, liquid = touching but jumbled, gas = far apart and fast,
  hotter = faster in every state, and they keep moving while the clock
  is paused. Melting takes the least-surrounded solid particles first;
  freezing fills the pattern from the bottom; a liquid's speed is capped
  so it slides but never flies. The animation runs only while the widget
  is on screen (IntersectionObserver), and it has **no keyboard
  shortcuts of its own** — the deck owns the keys. Its student copy is
  `year7-science/particle-model/particle-box.html`, on the
  `assets/css/simpage.css` page type (one interactive per page, with
  "Things to try" cards that point at the lessons). Live in
  `styleguide/deck-demo.html`; used in Particle Model decks 4, 5 (a
  heating curve for water) and 6 (Experiment 2's cooling curve: lauric
  acid, `data-stop="on"`).
- `assets/css/watercycle.css` + `assets/js/watercycle.js` — the water
  cycle in a bag (2027 Year 7 interactive, Water Cycle and Resources).
  Markup is one line, `<div class="wcbag"></div>`; the JS builds two
  sealed bags of blue water (one taped to a sunny window, one in a dark
  cupboard), a clock and the controls (Start–Pause,
  Reset, Slow/Fast, a Sunshine slider, *Stop at 9 am each day*, *Show
  water vapour*, *Label the water cycle*). Attributes: `data-bags="sunny"`
  (one bag), `data-controls="simple"` (one row — use it in decks),
  `data-sun` (0–100), `data-stop="off"`, `data-labels="on"`. The clock
  starts at 9 am on Day 0 and runs through days and nights; sunshine
  follows the day (none 8 pm–6 am, peak at 1 pm) times the slider. **The
  model:** sunshine warms the water more than the plastic at the top, and
  the mL moved per hour is `K·(sat(Twater) − sat(Ttop))` with
  `sat(T) = e^(0.068(T − 20))` (≈ 7% more vapour per °C), about 0.15 mL/h
  in full sun; the cupboard bag gets a 0.1 °C difference only, so it fogs
  very slowly. Condensed water becomes droplets near the top (fast
  condensation starts new ones, slow condensation grows the few there);
  touching droplets merge; one bigger than 6.5 px runs down, sweeping
  others, back into the water. **Keep these true to a real sealed bag**: the
  droplets are clear (the colouring stays behind) and the water at the
  bottom hardly changes all week. Same loop rules
  as the particle box (on-screen only, no keyboard shortcuts). Student
  copy: `year7-science/water-resources/water-bag.html` (simpage.css).
  Live in `styleguide/deck-demo.html`; used in Water Cycle and Resources
  decks 1 (one bag, labels on) and 2 (both bags).
- `assets/css/solubility.css` + `assets/js/solubility.js` — the
  solubility lab (2027 Year 7 interactive, Separation). Markup is one
  line, `<div class="solsim"></div>`; the JS builds a beaker of 100 g of
  water on a hotplate, a thermometer, a solubility graph and the controls
  (*+1 g / +5 g / +20 g*, *Cool −10 °C*, *Heat +10 °C*, *Record a point*,
  *Reset*; the full set adds the substance buttons, *Graph*, *Show the
  curve*, *Clear points*). Attributes: `data-substance` (`kno3` | `nacl` |
  `kcl`), `data-substances="kno3,nacl"` (the buttons offered),
  `data-temp` (0–100), `data-controls="simple"`, `data-graph="off"`,
  `data-curve="on"`. **The data** are the published solubilities per
  100 g of water that the Separation slides and booklets use (potassium
  nitrate 13, 32, 64, 110, 169, 246 g at 0–100 °C; salt 36–39 g; potassium
  chloride 28–56 g), joined by a Catmull-Rom curve — so it reads 46 g at
  30 °C and 85 g at 50 °C for potassium nitrate, and the potassium nitrate
  and chloride curves cross near 23 °C, as the lessons say. Added solid
  dissolves up to the saturated amount; the rest sits on the bottom, and
  cooling below saturation brings crystals back out. *Record a point*
  only plots once the solution is saturated and has settled. Same loop
  rules as the particle box. Student copy:
  `year7-science/separation/solubility-lab.html`. Live in
  `styleguide/deck-demo.html`; used in Separation decks 10 (simple, salt
  and potassium nitrate, no graph), 12 and 13.
- `assets/css/chromatography.css` + `assets/js/chromatography.js` —
  paper chromatography (2027 Year 7 interactive, Separation). Markup is
  one line, `<div class="chromsim"></div>`; the JS builds a paper strip
  in a beaker of water, ink spots on a pencil start line, a readout and
  the controls (Start–Pause, Reset, the ink sets; the full set adds the
  two mistakes and *Mark the solvent front* / *Show distances*).
  Attributes: `data-set` (`black` | `green` | `forgery`),
  `data-sets="black,green"`, `data-controls="simple"`. **The sets are
  the booklet's**: black ink = yellow, red and violet (Worked Example
  16.2), green ink = yellow low and blue high (We do 16.2), and the forged
  note beside pens A, B and C, where the note matches C (Task 16.5). Each
  dye moves a fixed fraction (its Rf) of the distance the solvent front
  has travelled past the start line, so keep any new set's Rf values
  matching the slides. The mistakes: *Start line in pen* (the line runs)
  and *Spot below the solvent* (the ink dissolves into the beaker).
  *Show distances* adds mm and, for one or two lanes, Rf values
  (Advanced Topic 5). Dyes overlap with `mix-blend-mode: multiply`, so a
  spot looks dark until it separates. Student copy:
  `year7-science/separation/chromatography-lab.html`. Live in
  `styleguide/deck-demo.html`; used in Separation deck 16.
- `assets/css/foodweb.css` + `assets/js/foodweb.js` — food web
  knock-out (2027 Year 7 interactive, Ecosystems). Markup is one line,
  `<div class="foodweb"></div>`; the JS draws the web as the booklet does
  (arrows from the eaten to the eater) with a population bar under every
  species, 100% = normal. Click a species to *Remove* it or, in *Disease*
  mode, hold it at 20%; the rest settle season by season. Attributes:
  `data-web` (`woodland` = Figure 6.2's Victorian woodland, `invaders` =
  a grassland with the European rabbit and red fox waiting at the side,
  clicked to bring them in) and `data-controls="simple"` (no mode
  buttons). **The model**: each species settles towards a target set by
  the share of its diet still on offer and how hard its predators hit it,
  relative to the normal web; bandicoots and stone-curlews are naive prey
  for the fox (hit 2.5 times as hard). It shows directions and rough
  sizes, not counts — keep the lessons' answers true to it (grasshopper
  disease: falcons fall, grass rises; rabbit + fox: curlews and
  bandicoots fall most). Give it a full-width slide. Student copy:
  `year7-science/bio-ecosystems/food-web-lab.html`. Live in
  `styleguide/deck-demo.html`; used in Ecosystems decks 6 and 9.
- `assets/css/quadrat.css` + `assets/js/quadrat.js` — quadrat sampling
  (2027 Year 7 interactive, Ecosystems). Markup is one line,
  `<div class="quadsim"></div>`; the JS draws a 15 m by 9 m site of small
  plant and minibeast symbols, a close-up of the last quadrat, a table of
  recent throws and the running average species richness, with *Throw a
  quadrat*, *Throw 10*, *Clear* and *Show the whole site*. Attributes:
  `data-site` (`oval` | `garden`, the site shown first) and
  `data-controls="simple"` (no Throw 10 or whole-site buttons). **Each
  site is built from a fixed seed**, so it is the same every load; only
  the throws are random. True richness: oval 5, garden 12 (about 2.4 and
  5 per quadrat on average). Student copy:
  `year7-science/bio-ecosystems/quadrat-lab.html`. Live in
  `styleguide/deck-demo.html`; used in Ecosystems Experiment 3.
- `assets/css/forcesim.css` + `assets/js/forcesim.js` — forces and
  motion (2027 Year 7 interactive, Forces). Markup is one line,
  `<div class="forcesim"></div>`; the JS draws a cart on a long track
  (the camera follows it; ticks every metre) with a push from each side
  drawn to scale, a friction arrow, the net force above it, a readout
  (net force, acceleration, speed and "balanced / speeds up / slows
  down") and a speed–time graph of the last 12 s. Attributes:
  `data-right`, `data-left` (N, 0–200 in tens), `data-mass` (10 | 20 |
  40 kg), `data-friction="on"` and `data-controls="simple"` (no mass or
  friction buttons). **Physics**: a = net force ÷ mass exactly; friction
  is the Year 7 kind — up to 20 N holding the cart still, a steady 20 N
  against the motion once it moves, and a slowing cart stops rather
  than reversing unless the pushes beat friction. Student copy:
  `year7-science/forces/forces-lab.html`. Live in
  `styleguide/deck-demo.html`; used in Forces decks 2, 4 and 5.
- `assets/css/projsim.css` + `assets/js/projsim.js` — projectile range
  (2027 Year 7 interactive, Forces). Markup is one line,
  `<div class="projsim"></div>`; the JS draws the launch to scale (the
  same scale across and up, so the shape is true), keeps every path with
  a landing mark, and lists the launches in a table (angle, speed,
  height, range, time). Attributes: `data-angle` (0–90 in fives),
  `data-speed` (0.5–25 m/s), `data-height`, `data-heights` (the height
  buttons, default `0,0.8,1.8`; one value hides them), `data-air="on"`
  and `data-controls="simple"` (no height or air buttons). With air off
  the numbers match the booklet (g = 9.8; flat ground uses R = v²sin2θ÷g
  exactly); air on adds drag ∝ speed² sized for an 8 g clay ball (45°
  at 15 m/s: 23.0 m → 17.8 m). Classes are `pj-` (the particle sim
  already uses `ps-`). Student copy:
  `year7-science/forces/projectile-lab.html`. Live in
  `styleguide/deck-demo.html`; used in Forces decks 12 and 14.
- `assets/js/probgfx.js` — the SVG helpers the Year 11 Methods probability
  decks (`year11-methods/chapter-9`, `chapter-10`, `chapter-11`) share: `el()`, `fmt()`,
  `Graph` (axes, grid, curves), `rightAngle()` and the palette constants
  (`BLUE`, `RED`, `AMBER`, `INK`, …). A **classic script, not deferred** —
  link it straight before the deck's own `<script>`, which draws that
  deck's diagrams into empty `<svg id="…" viewBox="…">` elements. The
  palette values are token references (`var(--accent)`), and `el()` moves
  any `fill`/`stroke`/`stop-color`/`font-family` whose value is `var()` or
  `color-mix()` into the element's `style`, because a presentation
  attribute can't hold one. So diagrams follow the theme and the dark
  scheme with **no hex literals in the deck** — don't add any. These
  helpers were copied byte-for-byte into all nine decks before; fix a bug
  once, here.
- `assets/css/circular.css` — Year 11 Methods Chapter 14 (circular functions).
  Optional layer after workbook.css; put `circ` on `<body>`. It carries the
  I do / We do / You do `.phase` blocks and the unit-circle widgets of 14A–14E
  (radian builder, converter, tracer, tangent builder, ASTC and angle explorers,
  exact-values table) and the controls of 14F–14N (`.ctrl`, `.pcard`, `.rel`,
  `.idbox`, `.parts`/`.workpanel`, function pickers) and `.glayer`. The three
  circular-function hues are `--sin` / `--cos` / `--tan` (token mixes, set on
  `body.circ`). Those chapter 14 decks bring their own graph code inside an IIFE
  rather than using graphlib's `Graph`.
- `assets/js/graphlib.js` — the coordinate-plane helpers for the Year 11
  Methods decks in `year11-methods/chapter-2`, `chapter-3`, `chapter-4`, `chapter-5`, `chapter-6`, `chapter-7`, `chapter-13`, `chapter-17`, `chapter-18`, `chapter-20` and `chapter-21` (the last four page their steps with `li[data-part]`, so they also use `stageSyncPart`, `__shownNow` and `__watchBtn` from the same file): `Graph`
  (axes, grid, `.curve .seg .arrow .point .label .angle .poly .area`), the
  declarative `G(svgId, listId, axesOpts, layers)` builder, `stageSync()`
  (a layer with `s:N` appears once N steps are showing — it follows
  `data-shown`, which deck.js keeps on every `.steps` list) and the palette
  as token references. A classic script linked straight before the deck's
  own `<script>`, which holds only that lesson's graphs. **Don't load it
  with `probgfx.js`** — both define `Graph`; probgfx is the smaller class
  the probability chapters use. Same no-hex rule as probgfx.
- `assets/js/numfig.js` — number figures for the Year 7 Mathematics
  decks (`year7-mathematics/whole-numbers`). Link it after deck.js,
  `defer`. It draws `<div class="numfig" data-kind="numberline|numsys"
  data-fig='{…}'>` as SVG — a number line with labelled marks, or a
  number in Egyptian, Babylonian or Roman numerals — and a mark's `c` is
  a **token name** (`accent`, `warm`, `neg`, `pos`, `ink`), never a hex.
  Close marks have their labels lifted a row so they never overprint. It
  also drives `.colcalc` vertical written calculations: answer digits are
  `.gstage[data-stage=N]` and appear once N steps of the list named by
  `data-steps-for="#id"` are showing (it watches deck.js's `data-shown`,
  so buttons, arrow keys and the reset on leaving a slide agree; hidden
  with `visibility`, so columns never shift). No keyboard shortcuts.
  The Year 7 Maths routine components live at the end of deck.css:
  `.phase-tag.warm` (Numeracy / Warm-up / Check), `.cue` (one-line
  class-routine instruction, e.g. mini-whiteboards), `.cols.split`
  (I do | We do paired, ruled down the middle), `.qgrid.compact` (the
  daily quick-fire 8) and `.graph-card.calc-card` (a `.colcalc` on a
  figure plate). Hinge questions use the existing `.hopts`/`.hopt.ok`.
  **Written algorithms** (short/long multiplication, short division) are
  `svg.algo` diagrams generated with their step text by
  `tools/algo_figs.py` — never hand-typed, so the working and the words
  can't disagree. Carried digits sit small in red above the next column
  (division: beside the next digit); in long multiplication the ones-row
  carries are crossed out when the tens row starts (`data-done`), and
  the placeholder 0 is its own step. Long multiplication pages its steps
  by row with `li[data-part]`. A worked example sits in `.algo-split`
  (diagram beside steps) so both stay on a 768px-high screen; We Do
  answers carry a finished `svg.algo.sm`.
  **Year 7 Maths student workbook** (`year7-mathematics/booklet/`,
  page `year7-mathematics/workbook.html`) is generated from the decks by
  `tools/y7-maths-port/workbook/` — see its README. After changing a Whole
  Numbers or Number Patterns deck, rebuild the workbook too, or the book and
  the slides stop matching (they are meant to say exactly the same thing).
  The teacher copy (red answers) is gitignored, like every teacher booklet.
  **Revealing answers in Year 7 Maths: blind answers** (George's call,
  8 Dec 2026 — the default for every Year 7 Maths deck, existing and new).
  `<main class="deck answers-blind">`: each `.qcard .a` / `.box > .a` is
  laid out from the start as a dashed working-space box with its text in
  the box's own colour, and revealing it only changes the ink. Slides stay
  vertically centred and nothing moves when an answer appears. (Before
  this, a `display:none` answer re-centred the slide on reveal and moved
  the question 20–50px; pinning every slide with `.slide.top` fixed that
  but left short slides sitting high on a projector.) Step lists already
  reserve their space. **Exception:** a slide whose steps page by part
  (`li[data-part]`, 1F long multiplication) changes height when the part
  changes, so it alone stays `.slide.top`. Styling is the "Blind answers"
  block at the end of deck.css; `year7-mathematics/deck.tmpl.html` is
  opted in.
- `deck.js` also supports two optional behaviours on a `.steps` list:
  `<li data-part="a">` groups steps into parts (once a part has started,
  the other parts' steps are hidden, so each part of a worked example gets
  the whole slide), and `<li data-reveal-svg="id">` toggles `.revealed` on
  the SVG element with that id while the step is shown (`svg .gated` in
  deck.css fades it in; it goes off again when another part takes over).
  `<li data-fill-svg="id">` is the sticky version: the layer stays on once
  the working has reached that step, whichever part is showing (the 10AB
  contingency table fills in this way). deck.js also keeps `data-shown` on
  the list as the count of steps showing, so a deck script can fade its own
  figures in with a `MutationObserver` (11A does). All of these read the
  DOM, so the button, the arrow keys and the reset on leaving a slide agree.
- `assets/css/cipherwheel.css` + `assets/js/cipherwheel.js` — the Caesar
  cipher wheel for Year 10 Algorithms Unit 1. Markup is one line,
  `<div class="cipherwheel" data-key="3"></div>`; the JS builds the SVG
  (plaintext ring outside, ciphertext ring inside, key in the hub, a
  marker over A) plus − / + buttons and a readout ("Key 3 · A → D").
  The inner ring turns so the ciphertext letter for A sits under A, the
  way a paper wheel is set. `data-controls="off"` for a static figure.
  Colours are the workbook cover fills with theme fallbacks; buttons are
  hidden in print. Used in `year10-algorithmics/secure-systems/deck2.html`
  (key knowledge) and `deck3.html` (brute-force starter).
- `assets/css/hashdemo.css` + `assets/js/hashdemo.js` — the hash machine
  for Year 10 Algorithms Unit 1 Lesson 4. Markup is one line,
  `<div class="hashdemo" data-word="MARS"></div>`; the JS builds a text
  box and two hashes of whatever is typed: the booklet's toy Kepler hash
  (A = 1 … Z = 26, summed, last two digits) with its working, and a real
  SHA-256 from `crypto.subtle`, with every digit that changed since the
  last keystroke highlighted. MARS → MART moves the toy hash 51 → 52 and
  changes about 60 of the 64 SHA digits; that contrast is the point, so
  keep both rows. `data-real="off"` hides the SHA row. Typing is safe on
  a deck: deck.js, sitenav.js and workbook.js ignore keys in an `<input>`.
- `assets/css/bitcards.css` + `assets/js/bitcards.js` — binary place-value
  cards for Year 10 Algorithmics Unit 2. Markup is one line,
  `<div class="bitcards" data-bits="8"></div>`; the JS builds a row of
  cards (128 … 1, each a button that flips between 0 and 1; cards up to 16 show their
  dots), a readout of the bit pattern and the denary sum, and a Clear
  button. Attributes: `data-bits` (default 8), `data-value` (starting
  number), `data-target` (shows "Make N" and says when it is reached),
  `data-controls="off"` for a static figure. Sets `data-nosearch`, since
  its text changes as cards flip. Colours come from tokens; Clear is
  hidden in print. Used in `year10-algorithmics/thinking-machines/deck3.html`.
- `assets/css/adtsim.css` + `assets/js/adtsim.js` — a live stack or
  queue for Year 10 Algorithmics Unit 4. Markup is one line,
  `<div class="adtsim" data-kind="stack"></div>` (or `queue`); the JS
  builds the structure as flat crates (a stack upright, top at the top;
  a queue on its side, front on the left), push/pop/peek or
  enqueue/dequeue/front buttons, the value each operation returned, and
  a running log of operations to check a trace table against. The crate
  that leaves next is mustard. Attributes: `data-items="A,B,C"` (what
  the add button adds, in order; then D1, D2 … or R1, R2 …),
  `data-start` (contents to begin with), `data-controls="off"`.
  **Popping or dequeuing an empty one shows an error and doesn't
  crash** — keep it that way, because the empty-stack case is what the
  bracket-matching lesson turns on. Used in
  `year10-algorithmics/data-structures/deck4–6.html`.
- `assets/css/markovsim.css` + `assets/js/markovsim.js` — a Markov text
  generator for Unit 4 Lessons 8–9. Markup is one line,
  `<div class="markovsim" data-corpus="the rover saw the dome …"></div>`;
  the JS builds the next-word table exactly as the booklet's code does
  (repeats kept, so common pairs are likelier) and generates from it:
  *Step* lights the current word's row and boxes the entry chosen, with
  its chance ("2 in 3"); *Run* goes to the end; *Again* restarts from
  the seed. A word with no row is a dead end and stops it, as `break`
  does in the booklet. Attributes: `data-seed`, `data-max` (default
  12), `data-edit="on"` for a box to type the class's own text into
  (the table rebuilds as they type), `data-table="off"`. Typing in that
  box is safe: deck.js, workbook.js and sitenav.js all ignore keys in a
  textarea.
- `assets/css/sortsim.css` + `assets/js/sortsim.js` — a step-through
  of the Unit 5 algorithms for Year 10 Algorithmics. Markup is one line,
  `<div class="sortsim" data-algo="selection" data-list="29,10,14,37,13"></div>`,
  with `data-algo` one of `linear`, `binary`, `selection`, `insertion`,
  `bubble`, and `data-target` for a search (`data-early="off"` turns off
  bubble sort's early stop). The list is drawn as numbered bars; *Step*
  and *Back* move one comparison, swap or shift, *Run* plays it, and a
  line says what just happened ("Is 14 &lt; 29? Yes: smallest is now
  14."). Binary search shows low, mid and high under the bars and fades
  the half it rules out; insertion sort lifts the key out and shows the
  gap. **Every frame is computed in advance by running the algorithm
  exactly as the booklet's Python does, and its comparison and
  swap/shift counters were checked against that Python for every list
  in the booklet** — so a step on the board is a row in the trace
  table. Keep that true if you change it. Used in
  `year10-algorithmics/searching-sorting/deck1–6.html` and `deck11.html`.
- `assets/css/graphsim.css` + `assets/js/graphsim.js` — a graph explorer
  for Year 10 Algorithmics Unit 6. Markup is one line,
  `<div class="graphsim" data-graph="outpost" data-algo="bfs" data-start="H"></div>`:
  `data-graph` is a preset (`outpost`, the booklet's six domes; `review`;
  `rover`), `data-algo` one of `bfs`, `dfs`, `dijkstra` or `none`.
  *Step*, *Back*, *Run* and *Reset* walk the search, showing the queue or
  stack, the visited set, the order and the tree edges; Dijkstra shows
  each dome's distance so far. Clicking a dome restarts from it
  (`data-pick="off"` to fix the start); with `data-cut="on"` clicking a
  tunnel collapses it, the search re-runs on what is left and a line names
  any dome cut off. `data-weights="on"` labels tunnel lengths. **Neighbours
  are taken alphabetically, as the booklet's traces do, and every frame was
  checked against the booklet's Python** (BFS/DFS from each start, Dijkstra
  from G, the Task 9.1 collapses), so a step on the board is a row of the
  trace table. Used in `year10-algorithmics/networks-graphs/deck4–6`,
  `deck9–11`.
- Slide-jump menu — add `<button class="navbtn menubtn">` inside
  `.chrome` plus a `.slidemenu` overlay containing `.menugrid`, and give
  each slide a `data-menu="…"` title. deck.js builds the contents grid
  and binds `M`/Escape. Decks without the markup are unaffected.

Other page types: `assets/css/course.css` (unit landing),
`assets/css/hub.css` (term/unit hub), `assets/css/solutions.css`
(answer-key pages), `assets/css/worksheet.css` (printable student
worksheets), `assets/css/profile.css` (species / case-study reference
pages), `assets/css/simpage.css` (one interactive on its own student
page), `assets/css/planner.css` (staff unit-planning documents — one
wide table, prints A4 landscape), `assets/css/rubric.css` (the rubric
marker, with `assets/js/rubric.js` — see "Rubric marker"),
`assets/css/site.css` (plain index pages).

`assets/css/workbook.css` is an optional **layer**, not a page type: the
Year 7 Science workbook look (cream paper with grain, charcoal in dark
mode, Outfit headings, cover-art palette). Link it after the page's own
stylesheet, load Outfit in the fonts link, and add `workbook` plus a unit
accent (`wb-eco`, `wb-space`, `wb-forces`, `wb-particle`, `wb-skills`,
`wb-water`, `wb-sep`) to `<body>`.
Its tokens are the `body.workbook` blocks at the end of tokens.css. It
covers course pages so far; decks, booklets and worksheets follow (see
"Year 7 Science workbook redesign" in ROADMAP-DETAIL.md). Year 7 Science
only until the look is proven.

**Book navigation** (workbook pages only) is `assets/js/workbook.js`,
loaded in `<head>` **without `defer`** so it can mark the page before
first paint. Clicking a shelf cover glides it to the unit page (a
cross-document View Transition, which `workbook.css` opts into) and the
unit page's `.book-opener` swings it open; clicking a `.lesson-page`
plays a ~0.7 s page flick, then follows the link. Reduced motion skips
all of it; a direct visit, reload or Back never plays the opening.
Two things that bite: the opener is **two elements** (`.bo-frame`
carries `view-transition-name` and the perspective, `.bo-leaf` turns)
because a view-transition name, like `opacity` or `filter`, flattens 3D
on its own element and the cover then swings open mirrored; and nothing
on `.wf-book` may carry a filter or opacity, for the same reason.
Both fill the window and are **bound on the left**: a spine in the
unit colour sits on the window's left edge, the cover swings open on it,
and the flick is one page filling the window whose leaves lift off that
hinge. The cover is cropped from the top (`object-fit: cover`) so its
title stays in view. The flick's spine is drawn on `.wb-flip`, outside
the 3D `.wf-book` — inside a 3D scene `z-index` is ignored, and a leaf
lifting towards the viewer would cover it. Both overlays sit at
`z-index: 9500`, above the nav drawer's tab (9000). The swing is **started by script, not by a CSS delay**:
`workbook.js` adds `.wb-swinging` when the view transition's `finished`
promise settles (or straight away where there is no `pagereveal`, i.e.
Firefox). During a transition the cover is only a captured snapshot, so
a swing timed to start then is never seen. Measured in Chromium: cover
fills the window at ~0.97 s, swings open by ~2.1 s, page usable at
~2.2 s. Headless screen recordings drop frames and make the swing look
rushed; time it with `animationstart`/`animationend` events instead.
Reference: `year7-science/space/index.html`.

**Every course and hub page is on paper too** (Nov 2026, site-wide): `workbook` plus the subject's colour class on `<body>` (the same classes as the decks; the site home and 404 take the default teal), Outfit in the font link, and workbook.css before sitenav.css. workbook.css restyles course.css's glass components (cards, worksheet links, year tabs, PDF frames, the acknowledgement) and hub.css's weekly calendar, milestone strip and topic buttons as a printed planner — white cards on cream, the subject colour for emphasis, deep mustard where hub.css used amber. Only Year 7 unit pages also load workbook.js (cover opening and page flick). All four Year 7 units now have contents pages: Space, Particle Model, Ecosystems (11 lessons, worksheets under each page) and Forces (18 — Lessons 15–18 point at the investigation booklet and say so instead of giving a page). Ecosystems' booklet labels each section inside its `\sectiondiv` macro (`\label{sec:#1}`). Its committed PDF is an older build: today's build runs a page longer from Lesson 9, so `booklet_pages.py --check` reports 9–11 as stale. The page keeps the committed PDF's numbers (31, 35, 39) because that is what students print and what the decks' booklet views were checked against; when the PDF is rebuilt, re-run `booklet_pages.py`, `booklet_images.py` and the deck views together.

A unit's contents page (`section.contents`) lists each lesson as an
A5-shaped `.lesson-page` in a `.page-grid`, captioned "Turn to page N".
**N is never typed.** Each number is
`<span class="bk-page" data-label="sec:2">8</span>`, the section's
`data-booklet` names the booklet `.tex`, and

```bash
python3 tools/booklet_pages.py year7-science/water-resources/index.html          # write
python3 tools/booklet_pages.py year7-science/water-resources/index.html --check  # exit 1 if stale
```

builds the booklet in a scratch folder, reads the labels from the
`.aux` and rewrites the numbers (needs xelatex). Re-run it whenever the
booklet changes — the A5 rebuild will move every page.

**The 2027 unit pages type it** (Dec 2026: Ecosystems, Forces, Space).
Their lessons run from built A5 books and the A4 experiment booklet, so
each `.lp-turn` names the book and its page as plain text — "Lesson book
p. 4", "Book 1 p. 23", "Experiment booklet p. 7", "Advanced Space p. 25" —
and their decks' `<main>` carries `data-booklet-pages` only, never
`data-booklet`, so `booklet_pages.py` can't renumber them from an old A4
`.tex`. When a book is rebuilt, check the pages against its PDF by eye.
An experiment that shares its lesson (Ecosystems, Space) gets its own
`.lp-item` beside that lesson: `href="expN.html"`, symbol `eN.svg`,
number `EN`.

**Lesson symbols.** Each lesson page leads with its symbol:
`<img class="lp-art" src="img/symbols/lN.svg" alt="" width="300" height="300">`
first inside `.lesson-page` (decorative, so empty `alt`). With a symbol
the number sits beside the title, and the description and quiz note move
**under** the page as `<p class="lp-desc">` / `<p class="lp-quiz">` after
the link, so nothing is clipped. Space's symbols come from
`tools/space_symbols.py`, which draws each one once and writes the colour
SVG for the site and an ink SVG + PDF for the booklet
(`space/booklet/art/lN-ink.pdf`) from the same geometry — edit the script,
never the SVGs. It asserts the orbit rule above. The two experiments
get `e1.svg`, `e2.svg` from the same script. Particle Model's come from `tools/particle_symbols.py`, Ecosystems' from `tools/ecosystems_symbols.py` and Forces' (Lessons 1–18, the investigation included) from `tools/forces_symbols.py`; all reuse Space's drawing kit through `tools/unit_symbols_common.py`, which also drops duplicate SVG attributes so every ink file is valid XML. A lesson in the booklet without a deck yet is a `<div class="lesson-page is-soon">` with a "Deck coming" `.lp-flag` — never a link to a missing page; swap it for the `<a>` when the deck lands. Lesson 7 deliberately
draws the Milky Way and its dark lane, not the Emu or any other specific
figure; keep it that way unless the unit's Aboriginal and Torres Strait
Islander sources supply an image to use.

**Workbook decks — every deck on the site** (Kodie's call, Nov 2026: it
started as Year 7 only and was rolled out site-wide on 10 Nov). Each deck
has `workbook` plus a colour class on `<body>`, the Outfit font in its
Google Fonts link, and workbook.css + workbook.js straight before the
sitenav stylesheet (so after deck.css, quiz.css and any widget CSS):
`<body class="deck-page theme-space workbook wb-space">`. Colour classes:
Year 7 units `wb-eco` / `wb-space` / `wb-forces` / `wb-particle` /
`wb-skills` (Science Skills, navy) / `wb-water` (Water Cycle and
Resources, navy) / `wb-sep` (Separation, green); Year 10
primer and Methods `wb-maths` (navy), Specialist `wb-specialist` (green),
Algorithmics `wb-algorithmics` (rust), Applied Computing `wb-computing`
(teal). A new subject gets a class in tokens.css from the same cover
palette. The look: cream paper (charcoal in dark mode), Outfit headings,
boxes tinted toward the card colour, and **section slides as flat
printed divider pages** in the subject colour with one mustard circle
(not deck.css's gradient). Year 7 title slides also carry the unit's
cover (`img.title-cover`). **The workbook layer remaps the pedagogy
colours on every deck**: `body.deck-page.workbook` in tokens.css sets I do
/ We do / You do to navy / deep mustard / deep teal and nudges answer
green and error red toward the cover palette — this replaces the old
"pedagogy colours never change" rule for decks. `tools/page-builder.html`
writes new decks this way (theme → colour class in `WB_FOR_THEME`).
Reference: `year7-science/space/deck1.html`.

Inside a workbook slide, workbook.css also restyles the components in the
cover-art manner: **boxes lose the coloured left rail** and get a solid
label tab in the box colour (key/defn/hint navy in both schemes,
try/question mustard with ink text, answer/flag green/red), figures sit
on a flat `.graph-card` plate, `.photo` is a pasted-in print with a paper
border, `table.tbl.filled` has a header band in the unit colour, and
reveal buttons and pills are squared. **Diagrams take flat fills from the
`--wb-fill-*` tokens** (mustard, cream, teal, deep teal, rust, navy,
green) via `style="fill:var(--wb-fill-rust)"`, with labels in
`--wb-cover-ink` or `--wb-cover-paper` — those are the cover's own hues and
do not change in dark mode, because a figure is a printed thing on its
plate. Never use them for text on the page. Illustrative colours that
carry meaning across a unit stay as they are (Space's planet hues match
from lesson to lesson; the Sun's layers match the booklet).

A slide that points at a booklet task ends with a **booklet view** — a
small image of that booklet page, bottom right, which a click or **B**
enlarges (Escape, a click or any other key puts it back):

```html
<button class="bookview" type="button" aria-label="Show booklet page larger"><img alt="Booklet page"><span class="bv-cap">Booklet p.&nbsp;<span class="bk-page" data-label="sub:1.2">3</span> &middot; §1.2</span></button>
```

It replaces the hand-typed `.bookref.book` chip on every Year 7 deck
(worksheet chips stay `.bookref.sheet`; a chip naming several sections,
like a revision overview, stays a chip). Space Lesson 1 numbers its views
from booklet labels as below. **The other Year 7 decks** (rolled out
10 Nov 2026) carry the page as plain text, `<span class="bk-page">35</span>`
with no `data-label`; every one was checked against the booklet PDF when
it was made (by the item it names — Worked Example, We do, Task,
Extension, a § heading, or a Q within its section; Ecosystems' Year 8
boxes by their lavender colour), which corrected 38 stale numbers, most of
them in Ecosystems. After the A5 rebuild they must be re-derived, not
hand-edited. The Forces investigation booklet's views carry
`data-booklet-pages="booklet/trebuchet-pages/"` on the button itself. The deck's `<main>` carries
`data-booklet="booklet/….tex"` (so `booklet_pages.py` writes the page
numbers, exactly as on a contents page) and
`data-booklet-pages="booklet/pages/"`; workbook.js builds the image path
from the number. The page images are build output:

```bash
python3 tools/booklet_images.py year7-science/space/booklet/Space_Unit_Booklet_Yr7_8.pdf          # write pNN.jpg
python3 tools/booklet_images.py year7-science/space/booklet/Space_Unit_Booklet_Yr7_8.pdf --check  # exit 1 if stale
python3 tools/booklet_images.py year7-science/forces/booklet/Trebuchet_Investigation_Yr7_8.pdf --out year7-science/forces/booklet/trebuchet-pages
python3 tools/booklet_images.py year7-science/space/booklet/a5/Space_Lesson_Booklet_Yr7_A5_Book1.pdf --out year7-science/space/booklet/a5/book1-pages
```

Images are named `p01.jpg … p99.jpg, p100.jpg …` — the names workbook.js
asks for — whatever the page count. All five Year 7 booklets have them.

**Solutions copies of the 2027 Year 7 booklets** (Dec 2026, committed beside
the student copies, as Mr Ramsay's S.S.S A5 ones are): every writing box,
drawing space and write-in cell filled in red, same boxes on the same pages.
One engine, one answers file per booklet:

```bash
python3 tools/make_solutions.py year7-science/science-skills/booklet/solutions-exp.py
```

The answers file (`solutions-<book>.py`, beside the student `.tex`) anchors
each answer on the question's own wording, so the build stops if a question
is reworded, an answer is missing or a box moves page; read the docstring of
`tools/make_solutions.py` for the format. Build the student copy (and its
`.abx`) first. The S.S.S A5 books keep their own `make_solutions_a5.py`.

`B` was free in both deck.js (arrows, space, R, M, 1–9) and sitenav.js
(N, Escape). Not yet done: outlining the exact box on the page — that
needs the booklet to record each box's position, which comes with the A5
rebuild. Boxes the slides point at but which have no `\label` get one
(`\label{y8:1.moon}`); a label changes nothing in the printed booklet.

**Living reference: open `styleguide/deck-demo.html` in a browser.** It
exercises every component and has a theme switcher. Start new decks from
`styleguide/deck-template.html`.

## Site-wide navigation

`assets/css/sitenav.css` + `assets/js/sitenav.js` — a drawer that slides
in from the left edge with the whole site in it. Present on every page
type (decks, hubs, course landings, worksheets, quizzes, profiles,
solutions, plain index pages) so a student on any page can reach any
other without going back through the index.

- **Two lines per page**, before `</head>`, at the page's relative depth:
  the `sitenav.css` link and the `sitenav.js` script. tokens.css must be
  linked too (sitenav.css reads its palette and fonts) — the plain
  site.css index pages now link both.
- **Opening**: a slim tab pinned to the left edge, or the `N` key.
  Escape closes. There is no always-visible chrome, which is why decks
  can carry it without cluttering a projected slide.
- **Never edit, rebuild or commit `assets/js/sitemap.js` or
  `assets/js/searchindex.js` during ordinary work.** Both are generated
  by the same command and are **rebuilt on request only** (Dec 2026):
  every clone regenerating them on every edit made them the repo's main
  merge-conflict source. A new page simply won't be in the nav drawer or
  search until the next rebuild — that's expected, not a bug.

  ```bash
  node tools/build-sitemap.js           # dry run: says what would change
  node tools/build-sitemap.js --check   # exits 1 if either is stale
  node tools/build-sitemap.js --write   # ONLY when Kodie asks for a rebuild
  ```

  The other way to rebuild is GitHub → Actions → **Rebuild nav &
  search** → Run workflow, which commits the result itself. If a
  session finds either file modified in the working tree and nobody
  asked for a rebuild, restore it (`git checkout -- assets/js/sitemap.js
  assets/js/searchindex.js`) rather than leaving it to be committed.
  `.gitattributes` marks both `merge=ours`, so a pull keeps the local
  copy instead of conflicting — once per clone, run
  `git config merge.ours.driver true` to switch that on.

  After adding a page, also:

  ```bash
  node tools/add-sitenav.js       # dry run: which pages lack the tag
  node tools/add-sitenav.js --write
  ```

  `add-sitenav.js` is idempotent, so re-running it only touches pages
  that don't already link the drawer. Then check nothing broke:

  ```bash
  node tools/check-links.js       # exits 1 if it finds anything
  ```

  It resolves every `<a href>`, `<link>`, `<script src>`, `<img src>`,
  `<object data>`, `<source>`, `<iframe>`, `<embed>`, poster and SVG
  `<use>` against the filesystem and reports **MISSING**, **CASE**,
  **ABSOLUTE** and **IGNORED**. CASE is the one to care about — the repo
  is developed on Windows and served on Linux, so a wrong-case link
  works locally and 404s live. `--all` includes the marimo workbook
  exports, which have nine known-broken `manifest.json` links.
  `*.tmpl.html` deck templates are skipped (their asset paths are
  written for the unit folder a deck is generated into), and the
  injectors skip `tools/test-check.html`, `tools/test-demo.html` and
  `year7-science/bio-ecosystems/rubric.html`, which are standalone on
  purpose.
- Labels come from each page's `<title>`, with the surrounding context
  stripped ("Lesson 4 · Dichotomous Keys | Biodiversity & Ecosystems"
  becomes "Lesson 4 · Dichotomous Keys", because the tree already says
  which unit you're in). **A page with a vague `<title>` gets a vague nav
  entry** — fix the title rather than hand-editing sitemap.js. Where a
  title genuinely can't carry the label, add an entry to
  `LABEL_OVERRIDES` / `UNIT_OVERRIDES` / `FILE_LABEL_RULES` in
  `tools/build-sitemap.js`.
- Units inside a subject sort alphabetically unless `UNIT_ORDER` in
  `tools/build-sitemap.js` gives them a number (Year 7 Maths uses it for
  textbook chapter order — add each new unit there).
- Files are bucketed into **Lessons / Worksheets / Workbooks /
  Resources** by filename (`deck*.html`, `*_Slides.html` and anything in
  `slides/` are lessons; `worksheet*.html` are worksheets). A new naming
  convention needs a line in `GROUPS`.
- **Paths are relative, never root-absolute.** The site is served from
  `/SchoolSites/`, so `/year7-science/…` would 404. sitenav.js works the
  root prefix out from its own `<script src>`, which is why the two tags
  must carry the correct `../` depth. The single exception is
  `404.html`, which GitHub Pages renders *at the bad URL* — at any
  folder depth — so relative asset paths there would resolve against a
  path that doesn't exist. It carries `<base href="/SchoolSites/">` and
  is otherwise ordinary relative markup. If the site's served path ever
  changes, that one line changes with it. `check-links.js` honours a
  root-absolute `<base>`; `build-sitemap.js` keeps 404.html out of the
  nav tree via `SKIP_FILE`.
- **Keyboard**: the drawer's handler is registered in the *capture*
  phase and stops propagation while open, so arrows and space don't also
  advance the deck underneath. `M` still belongs to deck.js's slide-jump
  menu, and `N` stands down while that menu is up. If you add another
  global key anywhere, check it against both.
- **In-lesson search.** On any page with `.slide` elements the drawer's
  box reads "Search this lesson & the site…" and also searches the text of
  every slide in the deck, listing matching slides under *In this
  lesson* above the filtered page tree (*Pages*). Picking one jumps the
  deck there and highlights the words via the CSS Custom Highlight API —
  no DOM changes, cleared when the deck leaves that slide. A browser's
  Ctrl+F can't do this because only the active slide is displayed.
  - Every word must match the start of a word on the slide, so "moon
    phase" finds "phases of the Moon" and "key" doesn't find "monkey".
    Curly quotes and dashes fold to their keyboard forms.
  - Result labels are the slide's `data-menu` title, else its first
    heading — one more reason to give every slide a `data-menu`.
  - Text in an unrevealed answer, step, `.frag` or part panel still
    matches but is **never quoted in a snippet** (it reads "In working
    or an answer not yet revealed"), so searching on the projector
    can't put the answer on the board. Keep that if you touch it.
  - Not indexed: typeset maths, buttons, `.quiz-container`, and the
    orbit / season / binomial / lever widgets (their text is generated and
    changes as they move). Opt anything else out with `data-nosearch`.
  - The jump is a `deck:goto` event (`detail: {slide: <0-based
    index>}`) that deck.js answers with `preventDefault()`. Every deck
    now has a listener (the year11-methods decks were the last without
    one), so the fallback to a global `go()` in sitenav.js is dead code
    and can be removed.
- **Site-wide search.** The same box searches the text of every page,
  under *Found in page text* below the page tree. It reads
  `assets/js/searchindex.js` (~5 MB as of Dec 2026), fetched the
  first time someone searches and never on page load.
  - The index is built by `tools/search-index.js`, which
    `build-sitemap.js` calls: the nav tree's page set, split into one
    section per slide on a deck and one per h1–h3 / worksheet part
    elsewhere. It is a small dependency-free tokenizer, not a real
    HTML parser — if a new page type indexes badly, extend its
    `SKIP_CLASSES` / `LABELS` lists rather than special-casing pages.
  - Left out: `styleguide/`, `tools/`, PDFs, the marimo workbook
    exports, the collated `worksheets-all` booklets (they duplicate
    every single worksheet), and gated pages — anything carrying
    `var BLOB` contributes nothing, and `*-payload.html` is never read.
  - Unrevealed answers, steps, `.frag`s and part panels go into a
    separate *hidden* field: they match, and are never quoted — the
    same rule as in-lesson search, for the same projector reason.
  - Ranking: pages whose title has every word first, then the most
    matching sections; ties keep nav order. Pages already in the
    filtered tree and the page you're on are left out of the list.
  - A hit links to `page.html?q=words#7` (`#slide-7` on a legacy deck,
    `#id` on an ordinary page when its section has one). On arrival,
    sitenav.js waits for MathJax, highlights the words — on the slide
    the deck opened at, or across the page, scrolled to the first one
    after the anchor — drops `q` from the address bar, and puts the
    words in the search box so the drawer reopens on the same search.
- Excluded from the nav: the four bare-name legacy folders
  (`algorithmics/`, `foundation/`, `methods/`, `specialist/` — pre-year-
  prefix duplicates of their `year12-*` equivalents), `*-payload.html`,
  and the marimo workbook exports, which are also skipped by the
  injector since a re-export would overwrite the edit. Those lists live
  at the top of both tools.
- Every selector in sitenav.css is scoped under `.sn-*` / `#sitenav`, and
  every property it needs is set explicitly rather than inherited —
  necessary because four of the page stylesheets ship a
  `* { margin:0; padding:0 }` reset and course.css sets `color:#fff` on
  `<body>`. Keep it that way.

## Site icon / installed app

One icon for the whole site, in `assets/icons/`, plus
`site.webmanifest` at the repo root. The mark is a treble clef inside an
electron-orbit atom, chalk on a chalk-blue board.

**`assets/icons/mark.svg` is the source of truth**, and it is
maintained by hand in Illustrator, not generated. One `<path>`,
`fill-rule="evenodd"`, `fill="currentColor"`, square viewBox, no
background. Everything else in `assets/icons/` is built from it:

```bash
node tools/build-icons.js --png   # mark.svg -> icons + logo-large*
```

- **Edit the mark in Illustrator, flatten to a single compound path,
  export, and replace mark.svg.** Then re-run build-icons.js. Do not
  hand-edit `favicon.svg`, `icon-*.svg` or `logo-large*` — they are
  generated and a rebuild silently overwrites them.
- Why one path matters: overlapping objects are invisible only while
  every piece is the same fully opaque colour. An assembled mark
  rendered with per-path `fill-opacity` shows the overlaps as visibly
  darker patches, and it breaks under strokes and boolean operations.
- **`mark-source.svg` is the archived assembled original** — the raw
  Illustrator export plus a hand-added connector bridging the clef's
  broken stem. Nothing builds from it; it is kept only as the record of
  where the artwork came from. The shipped mark supersedes it.
- Illustrator's path fitting is dramatically better than an
  auto-trace here: the same shape is ~2 KB of path data against ~24 KB
  from potrace, for a sub-pixel difference. A tracing step existed
  briefly and was removed once the Illustrator route proved better.
- It came from an Illustrator export that had an outer ring, a coloured
  nucleus and pale-yellow linework on white. All three were removed or
  changed: the ring and nucleus were most of what turned to mush in a
  browser tab, and yellow-on-white had too little contrast to survive
  downsampling. What's left is deliberately sparse. **Test any change at
  16px before shipping it** — the mark is right at the edge of what
  reads in a tab, and adding detail back will push it over.
- The clef's stem is broken in the original artwork — the coloured
  nucleus used to sit over the join and hide it. `mark-source.svg`
  therefore ends with a hand-added connector path bridging that gap. It
  sits in its own untransformed `<g>`, so its coordinates are in plain
  viewBox space, unlike the imported paths which carry a `translate()`.
  If the artwork is ever re-exported from Illustrator, that connector
  has to be re-added or the clef will read as two disconnected pieces.
- **Never draw the mark with `<text>`.** An SVG favicon cannot load a
  webfont, so a type-based mark falls back to whatever serif the OS has
  and renders differently per machine. Everything is vector shapes.
- **Colours are hardcoded, not tokens.** An icon file is fetched without
  the stylesheet, so it can't read a CSS variable. Board `#24576f`,
  chalk `#f6f4ef`. If those tokens change, update
  `tools/build-icons.js`, `site.webmanifest` and the `THEME` constant in
  `tools/add-favicon.js` together.
- The rasteriser's density is **computed from the viewBox**, not
  hardcoded: ImageMagick renders an SVG at `units / 72 * density` pixels,
  so a fixed high density against a ~1000-unit viewBox asks for a
  17000px bitmap and dies with "cache resources exhausted".
- **Corner rounding differs by target on purpose.** `favicon.svg` keeps
  its own `rx`; `apple-touch-icon.png` is square because iOS applies its
  own mask (a pre-rounded source shows dark corners inside the
  rounding); `icon-maskable-512.png` bleeds to every edge with the mark
  scaled to the middle 66% so it survives any Android mask shape.
- Regenerate with `node tools/build-icons.js --png` (needs ImageMagick).
  The three SVG sources are written first and committed, so the set is
  reproducible without the rasteriser.

**Large-format versions** come out of the same build, for print,
posters, slide titles or anything above about 256px:

- `logo-large.svg` — mark on a rounded board tile
- `logo-large-chalk.svg` — chalk mark alone, for dark backgrounds
- `logo-large-ink.svg` — board-coloured mark alone, for light and print

plus `logo-large-*-2048.png` rasters of each. Same geometry as the
icons, just without the icon framing.

`favicon.svg` is ~2.2 KB. If a change to the artwork sends that past
about 5 KB, the path wasn't flattened properly — check it's one compound
path and not a stack of overlapping objects.
- Inject the tags into new pages with the same dry-run/`--write` pattern
  as the nav drawer:

  ```bash
  node tools/add-favicon.js            # dry run
  node tools/add-favicon.js --write
  ```

  Idempotent, uses the same skip lists as `add-sitenav.js`, and writes
  paths at each page's relative depth — the site is served from
  `/SchoolSites/`, so root-absolute icon paths would 404. Note browsers
  also probe the *domain* root for `/favicon.ico`, which is outside this
  repo; the explicit `<link>` tags are what actually do the work.

## Deck rules

- `<body class="deck-page theme-X">` where X ∈ `theme-methods`,
  `theme-specialist` (pink), `theme-primer`, `theme-science`,
  `theme-space` (Year 7 Space — night indigo / starlight gold), or omit
  for the default chalk-blue.
- New subject → add a ~4-line theme block in tokens.css remapping only
  `--accent`, `--accent-dark`, `--accent-warm` (define new hexes as
  primitives in the same file first). Theme classes work on any page type
  (decks, hubs, landing pages). Do not override the pedagogy colours
  (`--ido/--wedo/--youdo`), answer-green, or error-red per subject —
  they stay consistent across subjects. (On decks the workbook layer
  sets them once for everyone; see "Workbook decks".)
- Slides are `<section class="slide">` inside `<main class="deck">`;
  variants: `title-slide`, `section-slide`, `exit-slide`.
- Callouts use the box system: `<div class="box key|defn|try|example|hint|answer|question|cas">`
  with a `<span class="lbl">Label</span>` first child.
- Other content components: `.step`/`.n` numbered working cards
  (`.step.substep` + `.n-blank` continues the step above without a new
  number), `.formula` inline chip, `table.tbl.vocab` word/say-it/meaning
  tables, `.say` and `.note` asides, `.bookref` booklet-page chip,
  `.chooser`/`.opts`/`.opt.correct` "pick the one that fits" cards,
  `.textflow`/`.figure-right` for prose wrapping a figure. `.key` on its
  own is a *keyboard cap* — a key-idea callout is `.box.key`.
- A plain link in slide content (`<a>` with no class) inherits the text
  colour, is bold, and is underlined in the accent, so it reads on any box
  tint and in dark mode. Give a link a class only when it is a component
  (`a.chip`, `.homebtn`).
- **`.bookref` icons are opt-in modifiers, not baked into the chip.**
  `.bookref.book` prefixes 📚, `.bookref.sheet` prefixes 📝, and
  `.bookref.stack` drops the chip onto its own line beneath what it
  annotates. Never type the emoji into the markup — bio-ecosystems used
  to, in 108 chips, and Space then had none. The icon has to be a
  modifier rather than a blanket `::before` because year12-algorithmics
  uses a bare `.bookref` for "Adapted from VCAA Algorithmics (HESS)
  Written Examination…" provenance lines, where a book glyph would be
  wrong; those 29 stay bare deliberately.
- `.box.country` is the First Nations / Caring for Country callout. Like
  the pedagogy colours it keeps one earth tone across every subject and
  does not follow the theme accent.
- Bare `<p>` and `<ul>`/`<ol>` directly inside a slide get their spacing
  and indent from the prose defaults in deck.css — don't add per-slide
  margin styles. A centred caption under a figure is `.figcap`; the
  course/assessment line at the foot of a title or section slide is
  `.slide-foot`. Both exist because the Specialist Term 3 decks were
  carrying 27 `style="font-size:21px; text-align:center"` attributes
  between them.
- Gradual release tags: `<span class="phase-tag ido|wedo|youdo|cas">`.
- Maths: **typeset whole expressions with MathJax**, e.g.
  `\(\sin 30^\circ = \dfrac{1}{2}\)` — not half MathJax, half CSS. Mixing
  the two inside one expression is what breaks layout (a MathJax radical
  dropped into a CSS `.fr` collapses the fraction bar), and side-by-side
  CSS and MathJax fractions don't match. MathJax is the only maths engine
  in this repo — don't add KaTeX alongside it.
- **Code on a slide** is `pre.code`, one `<span>` per line (deck.css
  numbers the lines), for Python and pseudocode alike: `<b>` a keyword,
  `<i>` a comment, `<u>` a string literal (restyled, not underlined).
  What a program *prints* is `pre.code.out`: an ink panel tagged
  "Output", no line numbers, so it never reads as more code. Inline code
  in prose is a bare `<code>`. Year 10 Algorithmics Unit 3 writes these
  from Python strings with a small highlighter rather than by hand, and
  every output shown there was produced by running the code — do the same
  for any new code slide, because a hand-predicted output is exactly the
  kind of answer that ends up wrong.
- Lines of working go in `.working`, not a column of `.formula` chips.
  `.formula` is a *boxed* chip for a standalone stated rule; stacking
  several reads as unrelated boxes rather than one calculation. Combine
  with `.steps` (`<ol class="steps working">`) to keep the step reveal.
  `.working` shrink-wraps and centres the block while leaving its lines
  left-aligned; the `=` alignment itself comes from `\phantom{…}` padding
  on continuation lines, because each line is typeset separately and
  MathJax cannot align across them. `.lbl-step` labels a line.
- `.result` is a short stated answer *in prose* — bold accent text, no
  box. Use it where a "formula" chip was really carrying words ("Full
  Moon", "radio telescope"), which is most of them in practice.
- The CSS maths markup (`.m`, `.mu`, `.work`, `.bigeq`, `.eqbox`) is for
  light inline notation in prose. `.fr`/`.nu`/`.de` is now reserved for
  *styled word* fractions (e.g. colour-coded Opposite/Adjacent in
  trigonometry) — numeric fractions use `\dfrac`.
- Square roots are typeset with MathJax: `\(\sqrt{2}\)`. Never build a
  radical from a bare √ plus a CSS overbar — the bar will not meet the
  glyph. **MathJax is vendored once**, at
  `assets/vendor/mathjax/tex-svg.js` — link it at the deck's relative
  depth, do *not* copy the 2 MB file into the unit folder. (It used to
  be duplicated per folder; four identical copies meant a student who
  had already opened a Specialist deck still re-downloaded the whole
  thing for a primer deck.) Add the standard config block beside it —
  every deck must include the `startup.pageReady` hook, which fires a
  `resize` so deck.js re-measures slide overflow after typesetting.
  Twenty decks were missing it and mis-measured maths-heavy slides. Inside SVG, MathJax can't reach the text,
  and an overline `<tspan>` there reads as a detached bar — write a plain
  `√2` in diagram labels. A bare √ is also fine when referring to the
  symbol itself in prose.
- **A hidden answer inside a callout box** is `.box > .a`, revealed by a
  `.reveal-btn` carrying `data-answer="#id"` — the same component as
  `.qcard .a`, for a question that is already a `.box` and shouldn't be
  wrapped in a second card:

  ```html
  <div class="box question"><span class="lbl">Starter</span>
    <p>…the question…</p>
    <button class="reveal-btn" data-answer="#d1a1">Show answer</button>
    <div class="a" id="d1a1"><span class="lbl-a">Answer</span>…</div>
  </div>
  ```

  `data-answer` is required: without it, and without a `.qcard`
  ancestor, deck.js treats the button as a *step* reveal and it silently
  does nothing. The id must be unique in the page. Child selector, so a
  `.qcard` nested inside a box keeps its own styling. Year 7 Space uses
  it on every Starter / Think / Discuss box. Two registers worth keeping
  to: a question with a definite answer gets *Show answer* and a
  `.lbl-a` of **Answer**; an open discussion gets *What to listen for*
  and **What we're listening for** — a single "correct" answer under a
  Discuss question closes down the discussion it exists to open.
- Reveals: `.steps` + `.reveal-btn data-target`, `.qcard` answers,
  `.ptab`/`.partpanel` part tabs — all wired automatically by deck.js.
  **Forward nav (→ / space / next) reveals the next hidden thing on the
  slide before advancing** — a `.steps` line, a `.frag`, or a `.qcard`
  answer, in document order — so a worked example can be walked through
  from the presenter remote without touching a button. Reveals inside a
  `.partpanel` that isn't on screen are skipped, so an arrow press never
  looks like a no-op. Buttons and keys read the same DOM state, so the
  two can be mixed freely; `R` reveals without any chance of advancing.
  Backward nav un-reveals fragments only — steps and answers stay up, so
  `←` backs out of a long worked example in one press.
  `.frag` reveals on forward navigation and works on SVG groups too, so
  a `<g class="frag">` is a diagram layer. `<g class="vanish">` fades out
  once a later `.frag` appears. Where a diagram layer must pair with
  prose in the *other* column (document order can't express that), mark
  it `.keylayer` and mirror `.on` across with a short per-deck script —
  see the dichotomous-key slide in year7-science deck4.
- Vertical centring and overflow (15% top buffer, 15% bottom scroll fade)
  are automatic — do not add per-slide spacing hacks.
- Chrome (nav buttons, counter, hints) is sized in viewport units on
  purpose (constant size under zoom) — don't convert those to px.

**10 Methods 2027** (`year10-mathematics/10methods-2027/`, Dec 2026) is all
generated: decks by `tools/y10m-2027/port_decks.py` (from the 2026 ESL primer,
which stays as it is), the course home, topic and booklet pages by
`tools/y10m-2027/build_hub.py` (`--check` exits 1 if stale), and the eight A4
lesson booklets by `tools/y10m-2027/booklets/build.py N` + `fill.py` (resumable:
run until it prints DONE). Never hand-edit the outputs. The booklet sources
(`booklets/src/`) are gitignored because they hold the answers.

## Landing/index pages

**Every index page is a course-page now** — the root landing page, all
15 subject index pages and the two year11-methods chapter indexes were
ported off site.css in Aug 2026. A new index page starts from
`year7-science/index.html`, not from site.css.

`assets/css/site.css` survives only for the four bare-name legacy
folders and `tools/staff-crypt.html`. It still carries its own `:root`
palette because those pages don't link tokens.css — leave that alone.

The twelve placeholder tool pages it used to serve were **deleted** in
Aug 2026, along with their index cards: seven `sample-resource.html`
stubs plus `tangent-visualiser`, `slope-fields`, `complexity-suite`,
`telling-time` and `number-sense-games`. Despite the specific names,
every one was the same 2 KB shell reading "this is where your tool
goes" — a card promising a tool that doesn't exist is worse than no
card. An index left with nothing gets
`<p class="section-sub">No resources published for this subject yet.</p>`
in place of its `.deck-grid`; nine of the fourteen subject pages are in
that state, which is the honest picture of what's published.

## Course landing pages (subject home, immersive)

Use `assets/css/course.css` with `<body class="course-page theme-X">` —
full-bleed subject-colour gradient, glassy `.deck-card` grid, `.feature`
row cards. Reference implementation: `year12-specialist/index.html`
(pattern generalised from year7-science bio-ecosystems).

Once a unit has more than about four `.feature` cards, split them into
`.section-head` + `.section-sub` groups with one `.deck-grid` each rather
than one long row — see `year7-science/bio-ecosystems/index.html`, which
groups Student resources / Staff only / Lessons.

Three components exist for index pages specifically:

- `.dc-kind` — the resource-type chip on the right of a card ("Unit",
  "Hub", "Chapter", "HTML tool"). It sits where `.go` would, so use one
  or the other, never both. Subject index pages use `.feature` rows +
  `.dc-kind`; a chapter index with many lessons reads better as plain
  `.deck-card`s with `.dc-num` (`year11-methods/chapter-9`).
- `.yeartabs`/`.ytab`/`.ypanel` — the root index year picker. Panels
  toggle with `[hidden]`, and the first visible panel ships un-hidden so
  a no-JS visitor still sees something. The tab script lives inline on
  `index.html`, reads whatever tabs are present, and mirrors the
  selection into a `#year-N` hash.
  **Subjects with nothing published are commented out, not deleted** —
  nine of them as of Aug 2026, which also emptied the Year 8 and Year 9
  tabs, so those tab buttons and panels were commented out too (Year 9
  came back in Dec 2026 with `year9-mathematics/linear-equations`). Uncomment
  a card (and its tab/panel if the whole year is hidden) when the
  subject gets content. A header comment at the top of the tab strip
  lists what's currently hidden; keep it in step. The folders and their
  index pages still exist and are still listed in the nav drawer — the
  root page is curated, the drawer is the full map.
- `.band-label` — eyebrow above a panel's cards ("Junior", "VCE Units
  3 & 4").
- `.cover-grid`/`.cover-card` — a shelf of illustrated workbook covers,
  one per unit, with the card's `.dc-desc` + `.dc-kind` underneath. Used
  on `year7-science/index.html`. The art has the unit title baked in, so
  the `<img alt>` names the unit (it is the link's name). Covers live in
  `year7-science/covers/` as 2:3 JPEGs, a 1024w copy plus a 480w copy
  for `srcset`. **Only link a cover for a unit that exists** — covers for
  unbuilt units wait in the folder, same rule as placeholder cards.
  The one exception (Kodie's call, Nov 2026) is a **"Coming soon"** row:
  `.cover-card.is-soon` is a `<div>`, never a link, with a `Soon`
  `.dc-kind`, so the course's planned units show without a stub page
  behind them. `.cover-blank` stands in for a cover whose art doesn't
  exist yet (title set as type). When a unit goes live, move it up into
  the main grid as an `<a>`.
  **Year 7 Mathematics** (`year7-mathematics/index.html`, Dec 2026) has the
  same shelf: all eleven units in course order (live: Whole Numbers, Number Patterns, Statistics and Data → `year7-mathematics/statistics/`, 8 decks, Fractions and Percentages → `year7-mathematics/fractions/`, 14 decks, Decimals and Percentages → `year7-mathematics/decimals/`, 9 decks, Algebra → `year7-mathematics/algebra/`, 7 decks + 11 above level, Equations → `year7-mathematics/equations/`, 8 decks, Directed Numbers → `year7-mathematics/directed-numbers/`, 6 decks + 2 above level, Geometry → `year7-mathematics/geometry/`, 10 decks, Measurement → `year7-mathematics/measurement/`, 10 decks + 2 alternative (10D2 Pizza Party, 10IJ combined volume) + 5 above level; Probability → `year7-mathematics/probability/`, 8G–8I + L8 (two-step) + 3 above level; Geometry + Measurement share `Geometry_and_Measurement_Workbook_Yr7` (page `geometry/workbook.html`), Probability has `probability/workbook.html`; Geometry and Measurement share CAT 6: rubric marker in `year7-mathematics/cat6/` (the paper is deliberately not on the site) (`rubric.html` + `rubric-data.js`, the shared rubric.js engine)). Each live unit after the first two has its own A4 workbook: `<unit>/workbook.html` → `booklet/<Unit>_Workbook_Yr7.pdf` (Statistics and Data, Fractions and Percentages, Decimals and Percentages; Whole Numbers + Number Patterns share `workbook.html`; Directed Numbers has `directed-numbers/workbook.html`; Algebra + Equations share `algebra/workbook.html` → `booklet/Algebra_and_Equations_Workbook_Yr7.pdf`, one CAT). Every lesson deck shows a "Workbook p. N" chip from `assets/js/wbpages.js` (generated — never hand-edit; run `wb_pagemap.py` after rebuilding a book). Teacher copies gitignored; rebuild steps in tools/y7-maths-port/workbook/README.md (Decimals and Percentages has no art yet: `.cover-blank`) (2026 course outline), live ones
  as `<a>` with a `Unit` chip, the rest `.is-soon` with a **"Coming soon"**
  chip (George's wording) and the term/chapter as the description. Its cover
  art has **no title printed on it**, so each `<img>` sits in a `.cover-art`
  wrapper with a `.cover-label` (kicker + title, the `.cover-blank` type) set
  over the art's blank top band. Every Y7 maths lesson deck's slide 11 (You Do,
  textbook questions) gives the **page the exercise starts on** in its lede
  and box label (EMVC7 3rd ed. printed pages; list in
  tools/y7-maths-port/workbook/README.md) — new decks must too. Art with no blank top band would take
  `.cover-art.on-art` (the title on a paper label); none does now — Whole
  Numbers' art was replaced on 10 Dec 2026 with one that has the band. Ask for new covers with an empty top band. Covers live in `year7-mathematics/covers/` (1024w JPEG +
  480w copy, converted from George's PNGs). On a narrow card (two to a row on
  a phone) the chip drops under the description — an `@container` rule in
  course.css, for every shelf.

**A subject index carries its subject's theme class**, so the colour a
student sees on the year-level card carries through to the unit. Every
subject therefore needs a theme: `theme-foundation` (rust) and
`theme-maths` (the Methods blue, for Years 7–10 Mathematics) were added
for this. When you add a theme, also add a matching `.sn-t-<name>` dot
colour in sitenav.css — `build-sitemap.js` reads the theme class off
`<body>` into the tree's `k` field and the drawer paints a dot with it,
so a theme with no `.sn-t-` rule silently falls back to the generic
accent.

## Course hub pages (term/unit overviews)

Use `assets/css/hub.css` + `assets/js/hub.js` with
`<body class="hub-page theme-X">`. Reference implementation:
`year12-specialist/term-3/index.html`. Components: `.hub-head` header
band, `.timeline`/`.mile[data-date]` milestones, `#weeks` grid of
`.week[data-start]` cards, `.aos` chapter tags, `.milestone-chip`,
`.links`. hub.js auto-highlights the current week, marks past/next
milestones, and fills `.countdown[data-to]` elements.

A unit long enough to need **several week grids stacked** wraps each in a
`.chapter` opening with a `.ch-head` (`h2` + `.ch-meta`, then a `.ch-open`
pill on the right, or a `.ch-links` span when a chapter has more than one
destination — e.g. a question booklet beside the deck). A hub with a
single grid goes straight from `h2` to `.grid` and needs none of it.
Period lines carry their own link and label styling (`ul.periods a`,
`ul.periods li b` — the lead-in code or day, in the hub's amber), so
don't restate those per page.

A **whole course** is split into **topic pages**: the course home keeps
its `.hub-head` + milestone `.timeline` and then shows a
`nav.topic-grid` of `a.topic` buttons (`.tp-eyebrow` unit · weeks,
`.tp-title`, `.tp-meta` chapter · lesson count); each button opens that
topic's own hub page — a `.chapter` week grid inside
`<main class="topic-main">`, with a `nav.topic-pager` to the previous
and next topic. Reference implementation:
`year10-mathematics/10methods-primer/` — `index.html` plus
`unit1-linear-relations.html` … `unit8-probability.html` and
`wrapup-revision-cat3.html`. A new lesson goes on its topic page; the
lesson count on the home page's button is typed, so update it too.

**Generated course hub — `year12-specialist/2027/`.** The Specialist
course home and its ten topic pages are built from
`year12-specialist/2027/course.json` by `node tools/build-spm-course.js`
(`--check` exits 1 if any page is stale). **Never hand-edit those HTML
files**; change the JSON and regenerate. Week dates come from each
term's Week 1 Monday, events attach to the week they fall in, and an
unconfirmed milestone carries `"tbc": true`. Week cards carry their own
`data-end` (day after the last school day), which hub.js prefers, so a
term's last week stops being "current" in the holidays. Topics 7–9 link
into the 2026 `term-3/` decks by relative path; don't move those files.

**Topic numbering is positional** — the generator prints `Topic N` from
each topic's index, so inserting an entry renumbers everything after it
*and* every pager link. A topic that sits outside the sequence carries
`"label": "Orientation"` instead; labelled topics are skipped when the
numbers are assigned, so Topics 1–10 keep their numbers. `t00-orientation`
is the one that uses this. A labelled topic may also omit `unit`. Verify
any change to the generator with `--check` *before* editing course.json:
with no `label` anywhere the output must be byte-identical.

## Species / case-study profile pages

Use `assets/css/profile.css` + `assets/js/profile.js` with
`<body class="profile-page theme-X">`. A long-form reference page a
student reads *alongside* a unit — not a deck and not a worksheet.
Reference implementation:
`year7-science/bio-ecosystems/species-bandicoot.html` (ported from the
Eastern Barred Bandicoot species booklet docx).

- Structure: `.hero` (`.back-btn`, `.unit-tag`, `h1`, `.binomial`,
  `.sub`, `.meta-row` of chips) → sticky `.toc` chip nav → `<main>` of
  `section.pf`, each opening with `.pf-head` (`.pf-eyebrow` + `h2`).
  profile.js does one thing: marks the `.toc` chip for the section in
  view `.is-current`. Nothing else is scripted.
- Layout: `.cols`, `.cols.wide-left` (5:7), `.cols.thirds` — all collapse
  to one column under 760 px.
- Content components: `.panel` (+ `.panel-lbl`, `h4` subheads;
  `.panel.flush` when the panel's body *is* a table), `table.pf-tbl`
  (`.ladder` for a two-column classification ladder, `.plain` to drop the
  bold first column), `.figure` > img + figcaption, `.pill`
  (`.biotic`/`.abiotic`/`.up`/`.down`), `.taglist` > `.t`,
  `.strategy` (`.st-num`, `.st-how`, `.ad-grid` of `.ad`/`.dis`,
  `.status`), and `.ok`/`.no` for correct/incorrect examples.
- Callouts mirror deck.css: `.box`, `.box.key`, `.box.defn`,
  `.box.country`, each with a `<span class="lbl">` first child.
  `.box.country` keeps the earth tone across every subject, same as in
  decks and worksheets.
- Prose spacing comes from the section defaults (`section.pf > * + *`,
  `h3 + *`). Don't add per-section margins.
- Charts are inline SVG with a `<style>` block referencing tokens
  (`var(--accent)`, `var(--ink-soft)`) so they follow the theme — see the
  population graph in the bandicoot profile. Don't ship a matplotlib PNG
  where an SVG will do; photos stay as images under the unit's `img/`.
- Print rules are in profile.css: hero flattens to ink-on-white, the toc
  and back button are dropped, and each `section.pf` starts a new page.

## Printable worksheets

Use `assets/css/worksheet.css` with
`<body class="worksheet-page theme-X">`. Print-first: `@page` is A4 and
the on-screen `.sheet` is a paper preview at 210×297 mm. No JS module —
the only script is the inline `window.print()` on the toolbar button.
Reference implementation: `year7-science/bio-ecosystems/worksheet1.html`.

- One `.sheet` holds the whole worksheet and flows across printed pages;
  it opens with `.ws-head` (`.ws-tag`, `h1` with `.lnum`, `.ws-sub`,
  `.namebar`) and closes with `.ws-foot`. Don't split a worksheet into
  several `.sheet`s and don't add `.ws-runhead` (an optional hard page
  break) without measuring — the bio worksheets fill 90%+ of each sheet
  flowing, and a mid-part forced break dropped that to ~76% and added a
  whole page to five of the eleven. Pagination is safe because
  `break-inside: avoid` is set on questions, tables, sort columns and
  callouts, and no single block exceeds a page (tallest is ~190 mm
  against 273 mm of usable height).
- `.namebar` auto-draws its rules — the `span::after` fills the
  remaining width, so don't type underscores.
- Content: `section.part` + `.part-head` (`.part-label`, `.part-title`,
  `.marks`), `.q` with `.qn` + `.qbody`, `.sub-q` with `.sl`.
  A `.part-label` beginning `!` drops the "Part " prefix (used by the
  closing self-check block).
- Writing space is `.lines` with `data-lines="1".."10"` (8 mm rule),
  `.blank`/`.blank.sm`/`.blank.lg` inline, and `.drawbox`
  (`data-h="sm|md|lg"`) for diagrams. Never hand-draw rules with
  underscores or borders.
- Question furniture: `.opts`/`.opt` multiple choice, `.tick` checkbox
  list, `table.wtbl` with `td.fill` blank cells, `.sortcols[data-cols]`
  of `.sortcol`, `.chips`/`.chip` word bank.
- A figure the question is *about* (an orbit, a row of Moon phases) is an
  inline SVG in `figure.ws-fig`, with `data-h="xs|sm|md|lg"` capping its
  printed height. Keep fills greyscale so it survives a black-and-white
  printer, and draw ink with `currentColor` (the wrapper sets it to
  `--ink`). `.drawbox` stays the empty space a student draws in.
- Callouts: `.infobox` (accent), `.fnbox` (First Nations — earth tone,
  theme-independent like `.box.country` in decks), `.y8box` plus the
  inline `.y8` marker for Year 8 extension. Each takes a `.lbl` first
  child.
- Marks totals in `.namebar .marks-total`, the toolbar hint and the unit
  index `.wl-marks` must agree with the sum of the `.part-head` marks.
- Answers go in the unit's `solutions.css` page, tagged
  `<span class="tag ws">Worksheet</span>`, under a `.subhead` divider at
  the end of that lesson's section. Note that bio-ecosystems'
  `solutions.html` ships its answers as an encrypted blob — adding to it
  means decrypting, splicing, and re-encrypting via
  `tools/staff-crypt.html` (see "Staff-gated pages").

### Red answer copies

A worksheet's answer copy is **the same worksheet with answers written
into its own furniture** — blanks filled, ruled lines written on, table
cells completed, the chosen option ringed, boxes ticked — so it reads as
a completed sheet rather than a key beside one. The components are the
"red answer overlay" block in worksheet.css: `.wsa-in` (written into a
blank, cell or sort column), `.lines.filled` / `.halflines.filled`
(written on the rules; keep `data-lines` so `--n` still sets the minimum
height, and the block grows if the answer runs long), `.opt.chosen`,
`.tick li.ticked`, `.wsa-note` (marking guidance — the one thing outside
the student's furniture, because a student never wrote it) and `.wsa` as
a fallback. Red is `--neg`; the handwriting is `--font-hand` (Caveat, so
the gated shell must load it). The sheet takes `.sheet.staff` and a
`.staff-flag` chip beside the title.

**Generate both copies from one source.** `tools/revision1_worksheet.py`
is the pattern: the question wording exists once, a module-level
`ANSWERS` flag switches `blank()` / `lines()` / `cell()` / `note()` /
`drawbox()` between the two, and `--student` / `--answers` / `--both`
pick the output. A hand-copied key drifts the first time a question is
corrected, with nothing to signal it.

Two checks make that claim real, and both matter:

- **The round trip.** `verify()` strips the overlay back off the answer
  copy and asserts the result equals the student sheet's question markup
  *exactly*. That catches an answer that ate the question wording, a
  question dropped from one copy, and a `data-lines` that changed under
  an answer — none of which a count of filled slots would see. It also
  asserts every slot is filled, naming the deliberate exceptions (the
  exit self-rating column is the student's own judgement and stays
  blank).
- **That the check can fail.** `tools/test-revision1-worksheet.py` breaks
  each defect class in turn and requires `verify()` to raise. The rubric
  build once shipped with ~12,600 characters spliced out and a passing
  check, because the check only exercised the part that survived.

Pull the answers from the deck's own answer slides rather than
re-deriving them, so the key marks what the class was actually shown,
and say in a comment which slide each part came from. Where the student
sheet has a `.drawbox`, the answer copy replaces it with the deck's
model figure in a `figure.ws-fig` — on a marking copy it is no longer
space to draw in, it *is* a figure.

### Year 7 Science revision worksheets (one sheet per lesson, generated)

Every Year 7 Science lesson has a **revision worksheet that prints on one A4
sheet, front and back** (Dec 2026, Kodie's call — they replaced the 3–4 page
Ecosystems and Space worksheets). Per unit:

```
<unit>/worksheet-src/sheets.py            the questions AND answers (gitignored — edit this)
<unit>/worksheetN.html                    student sheet            (generated)
<unit>/worksheets-all.html                all sheets, duplex-ready (generated)
<unit>/worksheets-all-solutions.html      lock shell               (generated; keeps its BLOB)
<unit>/worksheets-all-solutions-payload.html  red answer copies    (gitignored)
```

```bash
python3 tools/revision_worksheets.py year7-science/forces           # build
python3 tools/revision_worksheets.py year7-science/forces --check   # verify only, write nothing
```

Then encrypt the payload through `tools/staff-crypt.html` and paste the
`var BLOB` line into the shell. The shell records the payload's sha256 and
**keeps its BLOB only while the payload is unchanged** — edit a question and
the next build resets it to the placeholder, so a stale key can never ship.

- **Never hand-edit the generated pages.** The student sheet and its answer
  copy come from the same helpers (`short`, `word`, `calc`, `fill`, `mc`,
  `table` with `A()` answer cells and `S()` scaffold cells, `parts`, `sort`,
  `vocab`), switched by one `ANSWERS` flag; `verify()` strips the red overlay
  off each answer copy and requires the student markup back exactly, and
  fails on an empty answer slot or a task that points outside the sheet
  ("booklet", "page 4", "the slide"…).
- **The build fits every sheet to exactly two pages** by printing it in
  Chromium: writing boxes start at 5 rows of dotted thirds (~5 cm) and grow
  to fill the sheet (up to 10 rows; working boxes in 10 mm steps), then the
  **answer copy is printed too** and boxes shrink until it also fits. A sheet
  that won't fit at the smallest boxes is an error — cut a question. Needs
  playwright + Chromium and the **Caveat** font installed locally (the red
  handwriting; without it the answer-copy check measures the wrong font).
- Kodie's worksheet rules are built in: no marks; (a), (b)… on their own
  lines with their own boxes; ≥ 5 cm for a written answer, ~1 cm for one
  word; write-in table rows ≥ 15 mm with full grid lines and the first row
  scaffolded in red; questions carry their own data.
- worksheet.css gained `.lines.thirds` (the dotted-thirds ruling, 9 mm rows),
  `data-lines` 9 and 11–16, `td.fill-md` (15 mm), `.drawbox[data-h="w3".."w10"]`
  and a print rule letting a multi-part `.q` break between its parts. Older
  worksheets are unaffected — all of it is opt-in.

On the unit landing page each worksheet is linked directly under its
lesson: wrap the `.deck-card` and a `.dc-wslink` in a `.deck-item`
(course.css). The wrapper is required because `.deck-card` is itself an
`<a>` and a link cannot be nested inside one — cards without a wrapper
are unaffected. course.css also has `.ws-strip` / `.ws-link` (`.wl-num`,
`.wl-title`, `.wl-marks`) under a `.section-head` + `.section-sub` for a
standalone all-worksheets list, if a unit wants one instead.

## Staff-gated pages

Some pages are for teachers only and ship their content as an encrypted
blob decrypted in the browser with the staff password. In
year7-science/bio-ecosystems: `solutions.html` (answer key),
`worksheets-all-solutions.html` (the collated worksheet booklet with
answers), `portfolio-solutions.html` (the Research Portfolio key) and
`rubric.html` (the Ecosystem Investigation marking tool). In
year7-science/forces: `solutions.html` (booklet answer key, generated --- see
"Forces solution set" below). In
year7-science/space: `solutions.html`,
`worksheet-revision-solutions.html` (the revision worksheet's answer
copy, same shell as `worksheets-all-solutions.html`) and
`worksheet-revision1-solutions.html` (the Revision 1 sheet's answer
copy, generated — see "Red answer copies" above). The last one's shell
is written by `tools/revision1_worksheet.py --answers`, which keeps any
`var BLOB` line already in the file, so a rebuild after encryption does
not throw the blob away.

### Forces solution set: one answer source, two outputs

The Forces Lesson Booklet's answers live **once**, in the gitignored
`year7-science/forces/booklet/teacher-answers/` (`L01.tex` ... `L14.tex`, one
`\defans{key}{answer}` per slot, plus `common.tex` drawing styles,
`appendix.tex` teacher notes and `web-notes.html`). Two things are built
from them:

- **Red teacher PDF** (`Forces_Motion_Lesson_Booklet_Yr7_8_Teacher.tex` + `.pdf`,
  gitignored): the Trebuchet / Ch3G-L pattern. The wrapper defines
  `\teacheranswers` and `\input`s the student `.tex`; every box, cell,
  drawing space and graph grid prints its answer in red, then a page of notes
  on the modelled experiment data. Answers shrink to fit
  (`\small` / `\footnotesize` / `\scriptsize`); `grep ANSOVERFLOW` the log.
- **Gated web key** `forces/solutions.html`: `python3 tools/forces_solutions.py`
  writes the shell and the gitignored `solutions-payload.html` (question text
  from the booklet source via pandoc, answers from the same `\defans`, drawings
  and graphs compiled from the same TikZ to SVG with dvisvgm). An existing
  `var BLOB` line is kept. It refuses to run if the student and teacher `.akp`
  logs disagree on any page, or if any key lacks an answer (or vice versa).
  Then encrypt through `tools/staff-crypt.html` and paste the BLOB line in.
  `node tools/test-gated-roundtrip.js <page> <payload>` checks the unlock code
  end to end with a throwaway password.

Every answer slot in the student `.tex` carries a **literal key** (`6.t3b` =
Task 6.3(b) when the keys were set, `6.x9` Extension, `6.c2` comprehension,
`6.wd1a` We do, `6.pred`, `6.v3` vocab row, `6.res-r2c3` results cell). Keys
never change when the booklet is renumbered, so answers never drift; the
printed labels in the web key come from the build's `.akp` log, not the key.
New furniture needs a new key and a new `\defans`. Build order: student copy
(three passes; `fill.py Forces_Motion_Lesson_Booklet_Yr7_8` after content
changes), teacher copy (three passes, reads the student `.abx`), then the
generator. The experiment results (Exps 2--5) are **modelled** from each
method's physics with realistic scatter --- the appendix says how.

**Neither rubric is gated.** `space/rubric.html` was, for a day, and every
content fix cost a decrypt / edit / re-encrypt / paste round that could not
be checked until after it shipped — four of them, three for defects a look
at the rendered page would have caught at once. Marks and student names live
in the teacher's browser, never in the page; the lock only covered the
criteria and band descriptors. Ungated 19 Oct 2026 at Kodie's call;
`bio-ecosystems/rubric.html` has been ungated since 8 Oct.

**`bio-ecosystems/rubric.html` is a standalone page**, rebuilt 8 Oct 2026:
no `tokens.css`, its own palette and fonts, no lockscreen, and its own copy
of the engine. A new unit's rubric is a **rubric file** on the shared engine,
not a copy of either page — see "Rubric marker" below. For the gated
shell itself, take `space/rubric.html` at `62a193d`, and note it used the
older single-layer unlock and could not open a v2 blob (see below).

**`portfolio-solutions.html` is not yet encrypted** — it ships the shell
with a placeholder `var BLOB = {v:2, iv:"", ct:"", keys:[]};`, so it
locks but cannot unlock. Encrypt `portfolio-solutions-payload.html`
through `tools/staff-crypt.html` and paste the emitted line over the
placeholder. Staff password only unless a student one is deliberately
added — that key answers a task students are meant to research
themselves. The shell links tokens.css +
solutions.css and uses the shared `.lockscreen` component; the payload
lives in a single `var BLOB = {salt, iv, iter, ct};` line
(PBKDF2-SHA256 → AES-GCM).

- **Run `node tools/check-gated.js` before pushing.** Editing a payload
  changes nothing on the site until the blob is re-encrypted, and that is
  a *silent* failure — the payload is right, the deployed page is valid
  HTML, and nothing complains. The Space answer key sat five days stale
  across two whole-booklet renumberings this way: the site served an
  8-section key while the booklet had moved to 10, so every answer past
  §2 was attached to the wrong question number. The check compares each
  payload's mtime against its gated page, flags a placeholder (empty
  `ct`) blob, and diffs the payload's `QN.M` set against the built
  booklet PDF. Exits 1 if anything is off.
- **The blob is v2**: the payload is encrypted once under a random content
  key, and that key is wrapped under each password in a `keys[]` array. An
  unlock handler must try each wrapper, derive the KEK, unwrap the content
  key, then decrypt the payload. The older single-layer
  `{salt, iv, iter, ct}` form reads `BLOB.salt`/`BLOB.iter`, which are
  `undefined` in a v2 blob — so it answers "Incorrect password" to every
  password. `space/worksheet-revision-solutions.html` has the current
  implementation; copy from there.
- **`tools/staff-crypt.html`** does the encrypting and decrypting —
  open it locally, it never sends the password anywhere. Editing a gated
  page means: decrypt → edit the payload → re-encrypt → paste the new
  `var BLOB` line. A *fresh* salt and iteration count each time is fine;
  the page reads both out of the blob. (Earlier notes here claimed they
  had to be reused — they don't.)
- Plaintext payloads are `*-payload.html` and are **gitignored**.
  Committing one defeats the lock. The encrypted page is the source of
  truth; round-trip through staff-crypt to make changes.
- `rubric.html` differs from `solutions.html` in that its payload is an
  *application*, not static markup. `innerHTML` never executes injected
  `<script>` elements, so the unlock handler re-creates each one as a
  fresh node. It also swaps `body.solutions-page` for
  `body.rubric-page` on unlock — otherwise the solutions-page rules
  out-specify the tool's own. Test the unlock handler's guard on
  `BLOB.ct`, not on `BLOB`: a placeholder blob is a truthy object, so a
  bare `!BLOB` check tells the teacher "Incorrect password" when the real
  fault is that nobody has encrypted the payload yet.
- The Space rubric is no longer a gated page, a payload or a build
  output — see "Rubric marker" below for how it is put together now.

## Rubric marker (shared engine + one file per rubric)

Since Nov 2026 the marker is one engine and any number of rubric files.
The marking grid, bands, comments, teaching groups, analysis, printable
rubrics, CSV and autosave are `assets/js/rubric.js` + `assets/css/rubric.css`;
everything specific to one assessment is a **rubric file**. Two pages run it:

- `year7-science/space/rubric.html` — a shell (`<div id="rubric-app">`) that
  loads `rubric-data.js` beside it (`window.RUBRIC = {…};`) and then the
  engine. **To change the Space rubric, edit `rubric-data.js`.** There is no
  build step any more: `tools/build_space_rubric.py` and its data/analysis
  modules were retired when the engine was split out, because re-running
  them would have rebuilt the old all-in-one page over the new one.
- `tools/rubric-marker.html` — the generic marker. `assets/js/rubric-open.js`
  lets a teacher open a rubric `.json` (or a unit's `rubric-data.js`, read as
  data and never executed), or a saved class, then loads the engine. It
  remembers the last rubric, lists classes autosaved under `rubric-marker:`
  keys, offers the site's rubrics (`data-examples`) and a starter to adapt
  (`tools/rubric-starter.json`, whose `_about` key documents the format).

A new unit's rubric = a `rubric-data.js` beside a copy of
`space/rubric.html` (change the `<title>`, theme class and back link), or
just a `.json` opened in the generic marker. The engine is a classic script,
not a module: the tests drive it through its globals.

**`tools/rubric-builder.html` writes rubric files** (`assets/js/rubric-builder.js`),
so nobody has to hand-edit JSON. Four tabs: *Task* (titles, nouns, theme,
band labels, pass mark, paper total), *Strands* (row heading, curriculum
code, highest band, and per band the descriptor, the two comment phrases and
the evidence label), *Questions* (parts of the paper, one row per
mark-bearing question tagged to a strand and band, a paste box that reads a
booklet's `Q3.2 (2 marks)` lines, and an evidence-by-band grid that shows
gaps in red) and *Check & export* (download `.json`, download a
`rubric-data.js` for a unit folder, or *Open in marker*). Things it gets
right that are easy to lose:

- **Its state is the rubric file.** Fields it has no form for (`save`,
  `demo`, `levels`, `back`, `_about` …) ride along untouched, so opening a
  rubric and exporting it gives the same rubric back —
  `tools/test-rubric-builder.js` asserts it for Space and the starter.
- **Validation is the marker's own.** The page loads `rubric.js` with
  `window.RUBRIC_NO_BOOT = true`, which defines the engine without building
  a marker, and calls `validateRubric()` on what it would export. Messages
  are rewritten to name strands by number and heading and questions by
  number, never by internal id.
- **Ids are stable.** Criteria keep the ids they were opened with (saved
  classes are keyed on them); new ones get an id minted from the question
  number on export, with `.` turned into `_` so `Q1.1` never becomes `Q11`.
  Strand `weight`, where present, is rewritten to the strand's marks; `total`
  is left alone, because it is the teacher's statement of what the paper is
  out of and the check exists to catch the difference.
- **Typing never rebuilds the box being typed in.** Inputs carry
  `data-f="path"` and are bound by one delegated listener; only structural
  changes rebuild a tab, with focus and caret put back.
- **Editing a rubric in use.** The builder remembers the rubric as opened
  (`rubric-builder:baseline`) and looks for a class marked on it in this
  browser (the marker's autosave under its `storageKey`, same site). The
  Check tab's *Marks already entered* card lists every change that alters
  marks — removed questions, changed maximums, questions moved to another
  strand or band, removed strands, lowered top bands, a changed id — with how
  many entered marks each touches, using the marker's own `rubricDiff()`.
  A banner on the other tabs counts them, removing a question with marks
  asks first, and such a change bumps `version`. Renumbering is always safe:
  marks follow the criterion id, which the builder never changes.
- **Hand-offs:** *Open in marker* writes the rubric to
  `rubric-marker:last`, which the marker opens first; the marker's *Edit in
  builder* writes `rubric-builder:incoming`, used once, and the draft it
  displaces stays one click away. The draft autosaves to
  `rubric-builder:draft`.
- **Curriculum** comes from `assets/js/vc2-curriculum.js` (`window.VC2`),
  generated by `tools/build-curriculum.py` from VCAA's scope-and-sequence
  Word charts — never edit it by hand. Without it the builder still works
  and codes are typed. Linking a code shows the content description and a
  **Towards / At / Above** panel: the achievement standards of the level
  below, the code's own level and the level above, narrowed to the code's
  sub-strand (Science) or strand (Mathematics). VCAA writes one standard per
  level and grades nothing inside it, so the continuum is the honest source
  of "towards" and "above" — never split one standard three ways. Clicking a
  sentence adds it to that band's descriptor (Towards → band 1, At → the
  first band labelled "at", Above → the top band), or to the box being
  written in if it is on the same strand. Level 10A has no standard; where it
  falls in a column, its content descriptions for the strand stand in, and
  the column says so. The data keeps Levels 5 and up (`MIN_LEVEL`) so that
  Level 7 and Levels 7–8 have a "towards".
- **Discrete skills — one per descriptor.** VCAA writes several skills into
  one sentence, and content descriptions bundle them too (VC2M8A02 is three:
  graph linear relations; solve linear equations and inequalities; verify
  solutions by substitution). A band is awarded only when every question
  behind it is done, so a descriptor must say what those questions show.
  `splitSkills()` breaks text at a comma, semicolon or "and" **only where
  the next word starts a new verb phrase and the piece before has its own
  object**: noun lists ("prime, composite, square and triangular numbers"),
  shared objects ("write and order decimals", "add and subtract fractions")
  and purpose clauses ("use them to model situations and solve problems")
  stay whole; a plural noun is never taken for a verb ("experiments",
  "measures of central tendency"). The Towards / At / Above columns show
  skills, not sentences. A linked code with several skills offers them as
  chips — the strand's `focus` (saved in the rubric, ignored by the marker)
  — and *One strand per skill* splits it into a strand each. The Check tab
  flags a descriptor naming more skills than it has questions behind it.
  `VERBS` in rubric-builder.js is the list the splitter knows; a skill that
  fails to split usually means a missing verb. A descriptor's own
  third-person verb pair ("Adds and subtracts integers", "Multiplies and
  divides …") is one skill: a lone `-s`/`-ies` verb before "and" is not taken
  as an object (fixed 14 Dec 2026 — the Check tab used to flag these).
- **Default statements.** *Fill empty boxes with defaults* on a linked
  strand (and automatically for a strand started from the picker) drafts the
  heading, every band descriptor, both comment phrases and the band 0 first
  step — **one skill per band**, the skill in its column closest to the
  strand's focus (or code), scored on shared distinctive words scaled by the
  skill's length: band 1 from Towards, the top band from Above, two At bands
  from the two closest At skills in curriculum order (a second pick must be
  at least half as close, or it is left blank). Where a level has nothing on
  the topic (Levels 5–6 have no forces), the band is **left blank** for the
  teacher rather than filled with something off-topic. VCAA's wording is kept and only
  reframed — "They represent …" becomes "Can represent …" (descriptor) and
  "represent …" ("Ava can now …") — because conjugating verbs by rule goes
  wrong. Fill **never overwrites** a box with text. Two At bands get the same
  At wording on purpose: the curriculum has one At standard, and what lifts
  work from one At band to the next is the teacher's call, so the Check tab
  says so rather than the builder inventing a difference. Every box still
  holding its default is listed there too (warnings, not errors).
- **Statement bank.** A teacher's own reusable statements
  (`rubric-builder:bank` in localStorage, `{text, tag}`), inserted into the
  box last written in. Exported and imported as a
  `rubric-statement-bank/1` file to share with colleagues; importing skips
  duplicates. It is per browser, not part of any rubric.
- **Strand libraries — the default way to start a rubric** (Kodie's call,
  14 Dec 2026). A library is a shared, reviewed set of strands for one
  subject and level, in `assets/js/strands/<id>.js`, each pushing one
  `strand-library/1` object onto `window.STRAND_LIBRARIES`; the builder page
  loads each with a script tag. *Choose from a strand library…* (Strands tab,
  and the new-rubric notice) lists them by curriculum strand with tick boxes;
  ticked strands become ordinary rubric strands carrying
  `library: {set, strand, version}`, the empty starting strand is replaced,
  and default band labels become the library's. Live: **Year 8 Mathematics**
  (`vc2-maths-8.js`, 33 strands). Rules for every library strand, all checked
  by `test-rubric-builder.js`: one strand per skill family (a bundled content
  description is split — VC2M8A01, A02 and N04 are); each band is **one**
  skill as the builder's `splitSkills()` reads it; bands run **Level 7, 8, 8,
  9** (band 1 the skill it builds on, band 3 the harder Level 8 case, band 4
  the Level 9 skill it leads to) and say so in `level`; a band entry keeps
  `{level, d, can, next, eg}` together (`eg`: one simple example question at
  that band, for the Word export); only `{their}` as a placeholder.
  **Library ids never change** — a strand keeps its id in every rubric, which
  is what lets results compare across tasks; reword freely and bump
  `version`, but a different skill is a new id. A strand whose wording no
  longer matches its library entry says so on its card ("edited for this
  task") with *Restore library wording*; a lowered top band or an evidence
  label is not an edit. Library strands hide the split-by-skill chips and fold
  the Towards / At / Above panel into a closed "for reference" section. The
  per-strand curriculum picker and defaults stay for anything a library
  doesn't cover. Next libraries: Year 7 Science (from the Space, Forces and
  Ecosystems rubrics), then the other Maths levels.
- **A question for each new strand** (Kodie's call, 14 Dec 2026). Adding a
  strand — from a library, the curriculum picker, *Add a strand* or a split —
  adds the next question number with one part per band ((a) band 1 … (d)
  band 4, 1 mark each, last section), so a paper laid out from scratch
  already matches the rubric. Those rows carry a builder-only `_auto` flag
  (stripped on export): while untouched they follow the strand's top band
  and are removed with the strand; editing any field of a row, or
  duplicating it, makes it the teacher's own. A checkbox on the Strands tab
  turns it off (remembered as `rubric-builder:autoq`) — do that when pasting
  an existing paper's questions.
- **Word question paper** (`assets/js/rubric-docx.js`, *Download question
  paper (.docx)* on the Check tab). A `.docx` laid out from the rubric:
  title, drawn name/class/date lines, a grey teacher note, a heading per
  section (only when there are several, or one is named) and per question
  with its marks, and for every part a "[Write the question here]"
  placeholder with its marks, an "Assesses:" line (band descriptor, band
  label, strand, code; "Asks for:" first when the row has one) and an
  **example in italics on a faint yellow shading** (`FFF4C2`). Examples are
  the library's per-band `eg`; a hand-written strand gets a highlighted
  prompt to write one. Written in the browser with no library: the
  WordprocessingML by hand and a store-only ZIP (CRC-32, no folder entries),
  A4 with 2 cm margins, Calibri. All text is escaped. The builder tests read
  the ZIP back (CRCs, parts, formatting, escaping); after changing the
  module, also validate a sample with the docx skill's
  `scripts/office/validate.py` and render it (LibreOffice) — the Dec 2026
  build passed both.
- **Sentence tagging.** Each standard is stored a sentence at a time with its
  strand and sub-strand. Mathematics' chart already splits the standard by
  strand. Science's doesn't, so `tag_standard()` places each paragraph by the
  words it shares with that level's content descriptions, then each sentence
  in a sub-strand, never going back to an earlier sub-strand (the standards
  run through them in table order). Every Science sentence was read by hand
  in Nov 2026; the one the words get wrong is fixed in `SUB_OVERRIDES`, which
  fails the build if its sentence ever stops matching exactly once. After a
  new chart, print the tags and read them before trusting them. **The Victorian Curriculum is © VCAA, licensed CC BY-NC 3.0
  AU**: fine for this free site, with attribution. Any rubric with a `VC2…`
  code gets an `attribution` line on export, which the marker shows under
  its Rubric reference table. Don't strip it.

**Bands as curriculum levels** (Kodie's call, 16 Dec 2026). A band is also
read as a Victorian Curriculum level, in half-level steps around the level L
the task is pitched at: band 0 → L−1.5, 1 → L−1, 2 → L, 3 → L+0.5, 4 → L+1
(a Level 8 task: 6.5, 7, 8, 8.5, 9). `curriculumLevel(R)` and `curValue()` in
rubric.js are the one rule, used by the marker and the student tracker. L is
the rubric's optional `level` (1–12, "10A" reads as 10), else a strand
library's level, else the "At" band label ("At the level (Level 7)"), else
"Year N" in the title, context or eyebrow; with none, the marker shows plain
bands as before. The marker's Bands column becomes "Strand levels", the
overall column "Curriculum level" (strands weighted by marks, unassessed as
band 0, the same weighting as the overall band), and the Analysis tab gains a
Curriculum level tile. A strand whose top band is 3 tops out at L+0.5. The
rubric builder has no field for `level` yet; add it to the file by hand where
the derivation would be wrong.

**The rubric file** (`"format": "rubric-marker/1"`) holds `id`, `title`,
four `bands` labels, `parts`, `strands` (each with a `bands[]` descriptor,
`can`, `next` and `start` comment phrases, `maxBand` 1–4, optional `weight`
and curriculum `code`) and `criteria` (each a question or part-question:
`q`, `sub`, `part`, `max` marks, `strand`, `band`, and optionally `subpart`
for a third level — `{q: "Q2", sub: "b", subpart: "ii"}` reads "Q2 (b)(ii)"
everywhere the marker labels a question; added 14 Dec 2026). `sub` stays
free text ("dii", "iv" = independent variable in Forces), so it is never
re-read as a numeral; the builder's Questions tab has its own Sub-part
column, its booklet paste puts a numeral there ("2b(ii) (1 mark)"), and
duplicating a row with sub-part (i) gives (ii). Optional: `task`,
`context`, `eyebrow`, `subtitle`, `back`, `theme`, `noun` (what the comment
calls the task and its items: Space says "test"/"question"), `columnOrder`
(`listed`, the default, or `question`), `pass` (default 0.5), `total`,
`levels`/`gloss` (overall-level wording), `storageKey`, `fileStem`, `save`
(`version`, `marksSince`, `migrations`) and `demo`.

**`validateRubric()` checks a rubric before anything is built from it**, and
a rubric that fails shows a list of problems instead of a marker. It carries
every rule the Space and bio rubrics taught:

- A strand needs **at least one criterion**; a strand with none is an
  error. **Empty bands are allowed** (2 Nov 2026): a band with no question
  behind it is a warning, not an error. It prints greyed out ("No question
  in this test."), is never awarded, `missedBelow()` penalties step down
  past it to the next band that has evidence, and the override list leaves
  it out (unless an old save already holds it). An empty *top* band gets
  advice to lower `maxBand` instead. Descriptor/`can`/`next` text is only
  required for bands that have questions; `normaliseRubric()` pads the rest
  with blanks.
- A strand's `weight` is its **actual marks** on the paper. Give it and it
  must equal the sum of its criteria's `max`; leave it out and it is summed.
  `total`, if given, must equal the paper's marks. Space's six strands sum
  to 50, so the overall level is weighted exactly as the paper is.
- Ids are plain (`[A-Za-z0-9_-]`), unique, and every `part`/`strand`
  reference resolves; `max` is a whole or half mark; `band` sits within the
  strand's `maxBand`; `can`/`next`/descriptors exist for every band that has a question.
- Everything else in a rubric is text the engine escapes. A rubric file
  is a document someone emailed, so markup in it must stay text.
  `tools/test-rubric-marker.js` puts an `<img onerror>` in every field
  and checks none reaches the page.

How the engine behaves (unchanged from the Space page it came from):

- Strengths rank on `band/maxBand` scaled by `√weight`; next steps on the
  *gap*, not the same figure — otherwise a low-`maxBand` strand comes out as
  both a strength and a next step.
- **Marks, not ticks.** The teacher types each criterion's mark: blank = not
  attempted, 0 = attempted with nothing creditable. A criterion counts
  towards its rubric cell at `pass` of its marks or more. A blank only reads
  as "not attempted" once that student has a mark somewhere *and* someone in
  the class has a mark in that column — otherwise a class marked
  question-by-question reads, part way through, as a class that skipped
  half the paper. The grid's inputs are updated in place, never re-rendered
  while typing — a re-render on input or blur destroys the cell the teacher
  is tabbing into. A tick-only task is a rubric whose criteria are all
  `max: 1`. Files saved before `save.marksSince` held ticks and still open
  (tick = full marks, `x` = blank, empty = 0); Space's is 2.
- **The Analysis tab** — summary tiles, spread of totals (ten bins whatever
  the total), bands by strand, and item-by-item facility with reteach /
  skipped flags — reads the grid and stores nothing. Its band charts use
  `--c-chart-band-0..4` from tokens.css, not the `--c-band-*` cell tints:
  those are pale backgrounds that can't be told apart as bars (bands 0–2
  within dE 3.3). Every segment carries its count, because bands 0–1 are
  under 3:1 contrast against the page.
- Part colours go by **position** (`partCls()`: first part `pA` …), not by
  id, so any rubric's parts are coloured.
- **Saved files carry their rubric** (`rubric` + `rubricId`), so a class can
  be reopened in the generic marker with nothing else to hand. A page with a
  different rubric built in **refuses** such a file rather than silently
  dropping every mark whose id it lacks; the generic marker switches to the
  file's rubric. Old Space saves (no rubric inside) still open on the Space page.
- **A mark is never dropped when a rubric changes.** A saved class carries
  the rubric it was marked against; opening it against a different version
  (same id) runs `rubricDiff()` and lists the changes that alter marks on
  the Class and Mark tabs. A mark this version can't hold — its question was
  removed, or it is over a lowered maximum — and a band override for a
  removed strand or above a lowered top band go into the student's `parked`
  list instead: kept in every save, shown with a reason, downloadable as CSV,
  and **tried first on every load**, so they go straight back if the
  question returns. *Discard set-aside marks* and *Clear all marks* are the
  only ways to remove them. Unedited comments are rebuilt for the new
  version; hand-edited ones are left alone. Before Nov 2026 those marks were
  skipped without a word.
- Each rubric autosaves under its **own `storageKey`** (default
  `rubric-marker:<id>`). Space keeps `"astronomy-rubric:v1"` so classes
  already part-marked survive the split; bio uses `"ecosystem-rubric:v1"`.
  Never change a live rubric's key or `save.version` without a migration.
- Autosave means student names and marks sit in the browser profile: use
  *Save file* then *Clear all marks* on a shared machine.
- The palette is mapped onto tokens in one `body.rubric-page` block in
  rubric.css — band ramp (`--c-band-0..4`) and part hues
  (`--c-part-b/c/d`) are primitives in tokens.css. Like the pedagogy colours
  these stay constant across subjects so a printed rubric reads the same
  whichever subject issued it; Part A follows the theme accent.

**Tests — run both after any change to the engine or a rubric file.**

```bash
node tools/test-space-rubric.js    # the Space page, driven as a teacher would
node tools/test-rubric-marker.js   # validation, escaping, another rubric, the generic page
node tools/test-rubric-builder.js  # builder round trips, building through the form, paste, picker
python3 tools/build-curriculum.py --check   # vc2-curriculum.js matches the charts in tools/vcaa/
```

The first inlines the page's own local scripts into jsdom and drives class
entry, mark entry, bands, comments, groups, print, autosave round-trip, CSV
and tick-era import. The first Space build once shipped with ~12,600
characters spliced out and a passing check, because the check only ran the
part that survived — so the second breaks **every validation rule on
purpose** and requires each to fail. Both need jsdom, installed **outside**
the repo root (e.g. `npm install --prefix ~/jsdeps jsdom`, then
`NODE_PATH=~/jsdeps/node_modules`), since `node_modules` in the repo breaks git here.

## Student tracker (bands across tasks and years)

`tools/student-tracker.html` (`assets/js/tracker.js` + `assets/css/tracker.css`,
a layer on rubric.css) follows students from task to task and year to year.
It reads the class files the rubric marker saves (*Save file*), works out
every band with **`classBands(save)` in rubric.js** — the marker's own band
logic, loaded with `RUBRIC_NO_BOOT` — and keeps them in one **record file**
(`"format": "student-record/1"`) per subject, all years, which the teacher
keeps on school OneDrive. Tabs: Record, Add results, Student (a strand-by-task
grid, notes, fix a wrong match), Class (latest band per strand, sortable),
Cohort (a year level year on year), Analytics (a student, a class or a
cohort: tiles, an average-band line, strand table sorted as teaching
priorities, who improved or went backwards; bands on a 0–4 scale so strands
with a lower top band average fairly; "at standard" is the marker's rule),
Handover (one printed page per student,
a record file or CSV for the next teacher).

- **The band logic lives once**, in `makeBands(R)` in rubric.js; the marker's
  `strandResult`, `isDone` etc. are aliases of its instance `BE`.
  `classBands()` mirrors the marker's import (migrations, range checks,
  set-aside marks, overrides) and `tools/test-student-tracker.js` checks it
  against the marker's own bands on 480 random students. Change one, run it.
- **Strands compare by key**: `lib:<set>:<strand>` for a strand-library strand
  (any rubric), else `rub:<rubric id>:<strand id>` (the same rubric reused).
  This is why library ids must never change.
- **Students match on school code, then name or alias.** The marker's class
  roll takes an optional code (`Ava Chen, she, ABC0001`, saved as `code`). A
  near name (Sam/Samuel, typo, swapped order) is only ever *offered*: Add is
  disabled until the teacher picks, and the name becomes an alias. Same name
  with a different code is a different student.
- Adding the same rubric + class + school year again **replaces** that task.
- Every band shows as a curriculum level (see "Bands as curriculum levels"
  under the rubric marker). A task stores `curLevel` from its rubric when
  added; older tasks fall back to their year level. Analytics averages and
  charts are in curriculum levels, so tasks at different levels line up.
- **Started Year 7** (the intake) is worked out per student as school year −
  (year level − 7) from their most recent task with a level of 7–12; the
  Student tab can override it (`entry`) for a student who repeated or skipped
  a year. Cohort compares one year level year on year (each column says its
  intake) or follows one intake up through the year levels.
- **Student data**: the record is in the teacher's file and this browser's
  localStorage (`student-tracker:record`) only. `.gitignore` blocks
  `*student-record*.json`. Save writes back to the opened file where the
  browser allows (File System Access), otherwise downloads.
- A record file is a document someone emailed: `cleanRecord()` rebuilds it
  field by field and every string is escaped on screen.

## Year 10 Algorithmics workbooks (generated marimo notebooks)

Every **coding** lesson in `year10-algorithmics` (the plan's "C" lessons)
has a self-checking marimo workbook that runs in the browser: students type
Python into real cells and a box under each task says *correct*, *not yet*
(with one hint) or *not started*. Units 1, 2 and the unplugged lessons have
none. Pipeline, per unit folder:

```
<unit>/workbooks/spec/wNN.py     the source: cells, tasks and checks   (edit this)
<unit>/workbooks/spec/solutions.py  model + wrong answers, STAFF ONLY (gitignored)
<unit>/workbooks/WNN-slug.py     the marimo notebook                   (generated)
<unit>/workbooks-web/wNN.html    the browser page                      (generated)
```

```bash
python3 tools/build-y10-workbooks.py year10-algorithmics/first-programs          # spec -> WNN-*.py
python3 tools/build-y10-workbooks.py year10-algorithmics/first-programs --test   # run every check
python3 tools/build-y10-workbooks.py year10-algorithmics/first-programs --check  # exit 1 if stale
python3 tools/build-workbooks-web.py year10-algorithmics/first-programs          # WNN-*.py -> wNN.html
```

Needs **marimo 0.25.1 exactly** (`pip install marimo==0.25.1`, outside the
repo root): the pages point at the shared `assets/marimo/` runtime, which is
that version's build, and `build-workbooks-web.py` refuses an export whose
runtime files differ. A new marimo means re-exporting every workbook on the
site and replacing `assets/marimo/` in one go.

- **Never hand-edit `WNN-*.py` or `wNN.html`.** Change the spec (or the
  generator) and rebuild. One check helper is stamped into every notebook;
  hand-kept copies drift.
- **A spec** sets `UNIT, NUMBER, SLUG, TITLE, INTRO` and `CELLS`, built with
  `md(...)`, `code(...)` (a runnable example) and
  `task(label, prompt, scaffold, check, stars=0)`. `check` is the body of a
  function: return `"todo"` while untouched, a list of hints (first one
  shown), or nothing when right. A `NameError` (the student's cell hasn't
  made the name yet, or errored) reads as *not started*. `TEST_INPUTS`
  answers `input()` during the test; `STEP_LIMIT` overrides the loop guard.
  The booklet page is **read from the unit page's `bk-page data-label="sec:N"`
  numbers**, never typed.
- **`--test` is the point.** For each task it requires the shipped scaffold
  not to pass, the model answer to pass (run through marimo itself), and
  every listed wrong answer to fail; it also fails a name made in two cells.
  A check that accepts everything is found here or nowhere. When writing
  one, list the wrong answers students really give, and choose default
  values that expose them (3.7c starts at 100 with 20 a move precisely so
  `>= 20` and `> 20` differ).
- **Checks work from the student's own values**, so before functions
  (Lesson 11) a hard-coded answer passes once and fails the moment they
  change an input, which the task asks them to do. From Lesson 11 the checks
  call the student's functions with test values of their own.
- **Loop guard.** On GitHub Pages marimo can't interrupt running code (no
  cross-origin isolation), so a never-ending loop would freeze the tab. The
  helper counts the lines a cell runs and stops it after `STEP_LIMIT`
  (default 500,000) with a plain message. It uses `sys.monitoring` (Python
  3.12+), switched on only for cell code, so library code runs at full
  speed; `sys.settrace` is only the fallback. Don't go back to settrace:
  Python switches a trace function off for good once it raises, so the
  guard worked once per session and the second runaway loop froze the tab.
  An `Ellipsis` left in a gap reads *not started*, not as a confusing hint.
  Never ship a scaffold whose infinite loop *prints*: the guard stops it,
  but only after flooding the page.
- **Things that bite in marimo, for beginners.** Each name can be made in
  only one cell, loop variables included, so every scaffold uses distinct
  names (and Workbooks 3.2 and 3.8 say so). The helper's names (`mo`,
  `check_task`, `output_of`, `is_gap`, `wb_results`) are reserved. A `...`
  gap is safe as a value but crashes arithmetic, comparisons and `range`,
  so a scaffold that would crash before it's touched is written as a
  deliberate bug to fix instead. A scaffold with a `SyntaxError` on purpose
  is fine: the editor shows the error in that cell and its check reads
  *not started*.
- **`input()` works** in the browser build: marimo shows a box under the cell.
- **CAT workbooks live in a gitignored `<unit>/cat2/` folder** (any
  `catN/`) until the day: the spec, model answers, a student notebook with
  **no checks** (it would mark itself) and a `-teacher` notebook with them,
  for marking. A spec sets `CAT = True` for this. `ready-to-publish/wNN.html`
  is already exported for the unit's public `workbooks-web/` folder, so on
  CAT day it is copied there and pushed: no build tools needed. All four
  site tools (`build-sitemap`, `check-links`, `add-sitenav`, `add-favicon`)
  skip `catN/` folders, which exist only on the teacher's machine.
- **Links.** Each coding deck's You do slide carries a `Workbook U.N` box
  (`wbbox()` in the unit's deck build); the unit page has a `.dc-wslink`
  (keyboard icon, "Python") under the lesson page; the planner's
  `{{PH:Workbook U.N — …}}` placeholders become links. The nav drawer labels
  `wNN.html` "Workbook U.N" through a rule in `build-sitemap.js`.
- **Checked live on GitHub Pages (10 Dec 2026):** Pyodide loads, the check
  boxes render, the loop guard stops a never-ending loop with its message,
  and `input()` shows its typing box. That check also found that nothing ran
  on open, because the export embeds the builder's marimo settings
  (`auto_instantiate` is off by default); `build-workbooks-web.py` now
  forces it on for every page it exports. Not yet tried on the school
  network.

## PDFs

Implemented. Embed with a native `<object type="application/pdf">` so the
browser's own viewer supplies search/zoom/print — no JS, no pdf.js.
Components live in **course.css**, not site.css as the original note
guessed: the pages that embed unit PDFs are course-pages. Lift them into
a shared file if a plain site.css index page ever needs one.

```html
<div class="pdf-frame">
  <object data="booklet/….pdf" type="application/pdf">
    <div class="pdf-fallback">…<a class="pdf-btn" href="…">Open</a></div>
  </object>
</div>
<div class="pdf-actions"><a class="pdf-btn" …>…</a></div>
```

- Full width, 80vh (60vh on phones and short viewports), card border.
- Mobile Safari and most Android browsers refuse to render a PDF in an
  `<object>`, so the fallback content is a real download card and
  `.pdf-actions` sits outside the frame where it always shows. Don't
  replace this with an `<iframe>` — the fallback stops working.
- Reference implementation:
  `year7-science/bio-ecosystems/research-portfolio.html` (the 27-page
  Research Portfolio question booklet, built from
  `booklet/Bio_Research_Portfolio_Yr7_8.tex` — the LaTeX stays the source
  of truth, the PDF beside it is the build output).

A unit's PDFs live in its own `booklet/` folder with the `.tex` beside
them, plus the `fonts/` the `.tex` loads by relative path (Lato +
Poppins) so the booklet builds from a clean checkout. `pdfs/` at the
repo root is for standalone question booklets that belong to no unit.

Build a booklet with `xelatex` run **three times** (TOC, then
`\LastPage`), from a scratch copy of `booklet/` — the `.aux`/`.log`/
`.toc` build artefacts are not committed, only the `.tex` and `.pdf`.

**Single-lesson handouts are generated, never hand-copied.**

```bash
node tools/build-lesson-print.js          # list the sections
node tools/build-lesson-print.js 1        # write Space_Lesson1_Print.tex
node tools/build-lesson-print.js --all
```

It slices the master `.tex` — preamble verbatim, a compact cover in
place of the titlepage and TOC, then the chosen `\section` block — and
never modifies the master. A hand-made second `.tex` would drift the
first time a question was corrected, with nothing to signal it; this
keeps one source of truth. The emitted file carries a "GENERATED —
do not edit" header, and is safe to commit alongside its PDF.

The one subtlety: it emits `\setcounter{section}{N-1}` before the body,
because `\question` numbers off `\thesection`. Without it Lesson 3's
handout would print Q1.1… instead of Q3.1… and could not be marked
against the existing answer key.

Booklets have a question apparatus already defined in the preamble —
`\question{marks}{text}`, `\anslines{n}` (ruled writing lines),
`\answerbox{height}`, `\markscount{n}`, and the `yr7box` (at the level)
/ `yr8box` (above the level) containers. Use these rather than inventing
new markup.

**Years 7–10 booklets rule every written-response box in dotted thirds**
(standard from Oct 2026, Kodie's call). Lines are 3 mm apart and run
dotted, dotted, solid (the baseline), repeating, and finish on one dotted
line — so each 9 mm writing row reads dotted / dotted / baseline. That
covers comprehension questions, We do boxes, Part C tasks and side-by-side
pairs, and Part D extensions. **Mathematical working space is the
exception and stays plain** — a calculation is set out in lines of
working, not written on handwriting rules — so it uses `\workbox{height}`.
`\drawbox` and write-in tables stay unruled too. Judge per box, not per
question: in a calculate-then-explain question, part (a) is a `\workbox`
and part (b) an `\answerbox`. The reference implementation is `\linedbox`
in
`year7-science/particle-model/booklet/Particle_Model_Lesson_Booklet_Yr7.tex`,
with `\let\workbox\answerbox` (keeping the plain box) and then
`\let\answerbox\linedbox`, so every existing `\answerbox` call picks up the
ruling. Copy that block into a new booklet's preamble. Two things it gets right
that are easy to lose:

- **The rows are counted from the box's final height in TeX**, not drawn
  at fixed positions, so the ruling still fills the box after `fill.py`
  has grown it. Rows are centred with at least 3 mm clear top and bottom.
- **Keep the dots dark** (`DarkGrey!70`, 0.9 pt on / 1.6 pt off). The
  first version used the pale box-frame grey and the dots disappeared on
  a school photocopier.

The Forces Lesson Booklet was converted on 30 Oct 2026 (keyed `\abox` /
`\wbox`, see "Forces solution set" below). Space and bio-ecosystems predate this and still
have plain boxes — convert one when you're next working in it, not as a
sweep.

**Question numbers are automatic — never write one by hand.** `\question`
steps a `qnum` counter that resets at each `\section`, printing
`Q<section>.<n>`, so inserting, deleting or reordering content renumbers
everything for free. (Space originally took the number as a literal
first argument; adding a subsection then meant hand-renumbering the rest
of the section *and* the answer key, which is exactly the failure this
avoids.) Two consequences: the numbers exist only in the built PDF, not
the `.tex`, so grepping the source for `Q1.9` finds nothing — extract
from the PDF with `pdftotext` instead; and because `\question` uses
`\refstepcounter`, a `\label` placed straight after one can be `\ref`'d.

The answer key still hardcodes `Q<n>.<n>` references, so it can drift
silently from an auto-numbered booklet. After changing question content,
diff the built PDF against the key:

```bash
pdftotext -layout booklet/*.pdf - | grep -o 'Q[0-9]*\.[0-9]* ([0-9]* marks\?)'
```

and check every number and mark allocation still matches
`solutions-payload.html`. Space's pattern: a `yr7box` headed "Check your
understanding" at the end of each subsection, questions numbered
`Q<lesson>.<n>` running continuously through the lesson, with the Year 8
box kept last. Don't number the "Your turn" `scaffold` blocks — they
drift out of sync when sections are reordered.

**Every `\section` and `\subsection` in the Space booklet carries a
`\label{sec:N}` / `\label{sub:N.M}`**, and the cover's contents table
`\pageref`s them. That serves two purposes: the contents table can never
list a stale page, and a reference sweep reads exact page numbers out of
the `.aux` —

```bash
grep -o '\\newlabel{su\?[bc]:[0-9.]*}{{[^}]*}{[0-9]*}' booklet/*.aux
```

— rather than scraping headings out of `pdftotext` output, which breaks
on whitespace and on any heading that wraps. Add the same labels to any
booklet that needs a sweep. Note the `.toc` file only exists when
`\tableofcontents` is present; the `.aux` is always written.

`.bookref` chips must be derived from the booklet's labels after a
build, never hand-written. Space's original chips cited pages 38–71 of a
22-page booklet — the numbers followed a synthetic `(N-1)*6+3` pattern —
and their `QX.Y` references pointed at numbered questions the booklet
never had (the only question labels in the `.tex` are five "Your turn"
scaffolds). Match old subsections to new ones by **title**, not number.

## Legacy content

Ported already: year12-specialist (term-3 decks, hub, landing),
year10-mathematics/10methods-primer (9 decks + hub), year7-science
bio-ecosystems (11 decks, landing, quiz, solutions, 11 worksheets — its
unit-local deck.css/deck.js are gone), and year7-science/space (8 decks,
landing, quiz, booklet — ported from the OneDrive `7 Science/Space`
folder, same unit-local shape bio-ecosystems had, then consolidated from
11 lessons to an 8-lesson 4-week program).

Space's consolidation is the reference for compressing a unit. Lessons
merge in pairs (old 2+3, 5+8, 6+10) chosen to sit inside one VC 2.0
content description; nothing was deleted, so merged decks run 21–22
slides and open each half with a `.section-slide` divider carrying that
part's learning intentions. Each merged content slide keeps a
`data-src-section` attribute recording the booklet section it came from
— that's what makes the `.bookref` chips re-pointable afterwards. The
booklet merges the same way: the second partner's `\section` becomes an
unnumbered "Part B" heading so `\subsection` numbering just continues
(2.1…2.5) rather than being demoted, which would have pushed a
`\subsubsection` down to `\paragraph` and broken its styling.

**Year 7 Mathematics Whole Numbers** (Dec 2026) came from single-file
V1 lessons (own nav script, ~9 KB `<style>`, ~50 inline styles each).
The one-off converter (`port_wn.py`, outside the repo) asserts no
visible text is lost, no `style=`/hex is left and every class exists in
the shared CSS. **The V1 generator has a bug**: Summary-slide lists were
emitted one `<li>` per *character* (a string iterated as a list); the
characters join back into the intended `<li>` markup. The OneDrive
Number Patterns lessons have it too — repair it when porting them.
Answer ids it generates start with a letter (`ans-1c-1`): an id that
starts with a digit is not a valid CSS selector, and deck.js's
`querySelector` throws on it and stops wiring the rest of the deck.

Nothing is left on inline styles: year11-methods chapters 9, 10 and 11 were
ported in Dec 2026 and are the reference for maths decks with diagrams: `9F`
shows paged steps and diagram reveals, `9D` the region buttons, `9E` the
sliders, `10AB` the sticky table fill, `10C` binomial coefficients
(`\binom`) and `.pairgrid` / `.pc` colour-paired cells, `11A` the
`data-shown` fades. The converter used (`port_deck.py`) was a one-off kept
outside the repo.

**A slide *export* is a different job from a unit-local deck.** Year 7
Space's `revision1.html` came in with 688 inline `style=` attributes, 53
hardcoded hexes, 24 inline SVGs, its own 1920x1080 scaling script and
`.slide` as the only class — so there was nothing to rename. Map by the
*role* the inline style encodes instead (`grid-template-columns:1fr 1fr`
&rarr; `.cols.even`, a card with its own background &rarr; `.box`, a card
whose first child is a bare number &rarr; `.step`+`.n`, a trailing
"Booklet §…" &rarr; `.bookref.book`, `data-notes` &rarr; `<details
class="teacher">`). `tools/revision1_build.py` is the worked example.
Three things that bite:

- **Check `</section>` counts.** An export's section bodies often already
  carry their closing tag; adding another closes `<main>` early and
  flattens every slide into one scrolling column.
- **Labels positioned over a figure** must move *into* the SVG as `<text>`,
  not just lose their positioning — otherwise they fall out of the picture
  and stack underneath it. The export's container size usually equals the
  viewBox, so the coordinates transfer unchanged and then scale with the
  figure.
- **Assert no text was lost.** Compare every visible string in the source
  against the output and fail the build on a miss. A structural transform
  that silently drops content looks fine until someone teaches from it.

Porting a unit-local deck set is mostly a rename job, and the vocabulary
repeats across units: `.kicker`→`.eyebrow`, `h1.slide-title`→`h2`,
`.body-text`/`.bullets`→ bare `<p>`/`<ul>`, `.callout`→`.box.key`,
`.discuss`→`.box.question`, `.fn-callout`→`.box.country`,
`.booklet-ref`→`.bookref`, `.diagram`→`.graph-card`, `.math`→`.formula`,
and the `.worked`/`.we-steps` block → `.box.question` + `ol.steps` +
`.reveal-btn`. Two things that bite: strip the inline `style=` spacing
hacks *before* the class renames (otherwise `<ul class="bullets"
style="…">` slips past an exact-match pattern), and don't promote a
"Recap" slide to `.exit-slide` — that variant centres its content, which
reads badly on a long summary list.

Themed colours inside SVG diagrams can't use `var()` in a presentation
attribute. Convert `fill="#hex"` to `style="fill:var(--accent)"` on the
element rather than leaving the hex or trying `fill="var(--accent)"`.

Note on SVG diagrams: convert *theme* colours in figures to tokens, but
leave genuinely illustrative hues (a fox is orange, water is blue) as
literal hex — those are content, not palette. The line falls in an
awkward place when the same hex does both jobs: in the Specialist Term 3
figures `#90A4AE` drew both dashed guide lines (chrome → `--ink-faint`)
and a second plotted curve (a data series that must stay distinguishable
from the accent → left as hex). Judge per element, not per colour.

Don't put a `<style>text{font-family:…}</style>` inside a figure. An SVG
has no inherited font, so a diagram with no rule falls back to the UA
serif — deck.css now handles that globally with
`.deck svg text:not([font-family])`. The `:not()` matters: a CSS
declaration beats an SVG presentation attribute at *any* specificity, so
without it the rule would silently override deliberate
`font-family="Bitter…"` display labels (there are 87 in bio-ecosystems).
Set the attribute on a `<text>` to opt it out.
