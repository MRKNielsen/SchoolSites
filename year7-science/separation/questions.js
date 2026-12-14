/* ============================================================
   Separation Technologies and Techniques — Year 7 Spaced Retrieval Question Bank
   Format: { deck: N, q: "question text", opts: ["A","B","C","D"], ans: 0-indexed-int }
   Deck 0 is Lesson 1's warm-up on what students bring to the unit from the
   Particle Model: particles, states and melting points. Lesson 1 draws its
   five from deck 0; Lesson 2 draws 3 from Lesson 1 and 2 from the warm-up;
   later decks exclude it with data-quiz-exclude="0" and draw 3 from the
   lesson before and 2 from older lessons (data-quiz-recent="3").
   Deck numbers are the 2027 lessons: the A5 Lesson Booklets (Books 1 and 2)
   and the Experiment Booklet (Experiments 1-9 are decks 3, 6, 9, 11, 13,
   14, 15, 17 and 18).
   ============================================================ */
window.RETRIEVAL_QUESTIONS = [

  /* ── LESSON 1 WARM-UP: from the Particle Model ───────────────────────── */
  { deck: 0, q: "All matter is made of…", opts: ["particles that only move when heated", "air and water", "one solid piece", "tiny particles that are always moving"], ans: 3 },
  { deck: 0, q: "In a solid, the particles are…", opts: ["not moving at all", "far apart and moving fast", "close together but sliding past each other", "packed closely in a pattern, vibrating in place"], ans: 3 },
  { deck: 0, q: "In a liquid, the particles are…", opts: ["far apart", "close together but able to slide past each other", "fixed in a pattern", "bigger than in a solid"], ans: 1 },
  { deck: 0, q: "In a gas, the particles are…", opts: ["close together and sliding", "touching in a pattern", "far apart, moving quickly in all directions", "stuck to the container"], ans: 2 },
  { deck: 0, q: "Melting is a change from…", opts: ["solid to liquid", "gas to liquid", "liquid to solid", "liquid to gas"], ans: 0 },
  { deck: 0, q: "When a substance is heated, its particles…", opts: ["turn into a new substance", "get bigger", "slow down", "move faster"], ans: 3 },
  { deck: 0, q: "Pure ice melts at…", opts: ["37 °C", "100 °C", "0 °C", "−10 °C"], ans: 2 },
  { deck: 0, q: "Pure water boils, at sea level, at…", opts: ["212 °C", "100 °C", "0 °C", "50 °C"], ans: 1 },
  { deck: 0, q: "A gas can be squashed into a smaller space because…", opts: ["there is lots of space between its particles", "it turns into a liquid", "its particles are soft", "its particles shrink"], ans: 0 },
  { deck: 0, q: "Which state keeps its own shape?", opts: ["all three", "liquid", "solid", "gas"], ans: 2 },
  { deck: 0, q: "A smell spreads across a room because…", opts: ["its particles grow", "its particles move and spread out among the air particles", "air pushes it in one direction", "the room heats up"], ans: 1 },
  { deck: 0, q: "Particles in a solid…", opts: ["still move: they vibrate on the spot", "move freely", "do not move at all", "move faster than in a gas"], ans: 0 },

  /* ── LESSON 1: Pure Substances ───────────────────────────────────────── */
  { deck: 1, q: "In science, a pure substance is…", opts: ["anything with nothing added", "always a liquid", "anything natural", "made of only one kind of particle"], ans: 3 },
  { deck: 1, q: "Which of these is a pure substance?", opts: ["distilled water", "orange juice", "sea water", "air"], ans: 0 },
  { deck: 1, q: "An element’s particles are made of…", opts: ["a mixture of substances", "groups of molecules", "two or more kinds of atom", "only one kind of atom"], ans: 3 },
  { deck: 1, q: "A compound is a pure substance whose particles are…", opts: ["one kind of atom", "identical groups of different atoms joined together", "two substances mixed but not joined", "always gases"], ans: 1 },
  { deck: 1, q: "Water is…", opts: ["a mixture", "a compound", "an atom", "an element"], ans: 1 },
  { deck: 1, q: "A molecule is…", opts: ["a type of solid", "one atom on its own", "a mixture of elements", "a small group of atoms joined together"], ans: 3 },
  { deck: 1, q: "Oxygen gas is…", opts: ["a mixture", "impure", "a compound", "an element"], ans: 3 },
  { deck: 1, q: "A pure substance melts and boils…", opts: ["at the same temperature as water", "only when stirred", "at exact temperatures", "over a range of temperatures"], ans: 2 },
  { deck: 1, q: "Adding impurities to a substance usually…", opts: ["has no effect at all", "changes its melting and boiling points", "stops it boiling", "makes it an element"], ans: 1 },
  { deck: 1, q: "In a particle diagram of a pure substance…", opts: ["there are two kinds of particle", "the particles are joined in a chain", "the particles are far apart", "every particle is the same"], ans: 3 },
  { deck: 1, q: "“100% pure orange juice” is, to a scientist,…", opts: ["a mixture: it holds many substances", "an element", "a compound", "a pure substance"], ans: 0 },

  /* ── LESSON 2: Mixtures ──────────────────────────────────────────────── */
  { deck: 2, q: "A mixture is…", opts: ["one substance on its own", "atoms joined in a group", "a pure substance", "two or more substances mixed together but not joined"], ans: 3 },
  { deck: 2, q: "Each substance in a mixture is called a…", opts: ["residue", "compound", "molecule", "component"], ans: 3 },
  { deck: 2, q: "Which is a uniform mixture?", opts: ["salt water", "fruit salad", "pizza", "muddy water"], ans: 0 },
  { deck: 2, q: "In a non-uniform mixture…", opts: ["you can see the different parts", "the parts are joined", "every sample is the same", "there is only one substance"], ans: 0 },
  { deck: 2, q: "A suspension, left to stand,…", opts: ["settles: the solid bits sink", "turns clear straight away", "turns into a solution", "stays cloudy for ever"], ans: 0 },
  { deck: 2, q: "The components of a mixture…", opts: ["keep their own properties", "become one new substance", "are always the same state", "lose their properties"], ans: 0 },
  { deck: 2, q: "Mixtures can be separated because…", opts: ["heating joins them", "the components are not joined and keep their properties", "they are pure", "they are always liquids"], ans: 1 },
  { deck: 2, q: "In a particle diagram, a mixture has…", opts: ["two or more kinds of particle that are not joined", "one kind of particle", "only joined atoms", "particles in a pattern"], ans: 0 },
  { deck: 2, q: "Air is…", opts: ["an element", "a compound", "a mixture of gases", "a pure substance"], ans: 2 },
  { deck: 2, q: "Muddy water is…", opts: ["an element", "a pure substance", "a non-uniform mixture", "a solution"], ans: 2 },

  /* ── LESSON 3: Experiment 1, Solubility ──────────────────────────────── */
  { deck: 3, q: "A substance that dissolves in water is…", opts: ["soluble", "saturated", "insoluble", "a suspension"], ans: 0 },
  { deck: 3, q: "After stirring, the liquid is clear blue with no solid left. The substance is…", opts: ["soluble: it made a solution", "partly soluble", "a suspension", "insoluble"], ans: 0 },
  { deck: 3, q: "After stirring, the liquid is cloudy and solid settles out. The substance is…", opts: ["soluble", "insoluble: it made a suspension", "a solution", "pure"], ans: 1 },
  { deck: 3, q: "“Clear” in a solubility test means…", opts: ["you can see through it, even if it is coloured", "colourless", "it fizzed", "no liquid left"], ans: 0 },
  { deck: 3, q: "In Experiment 1, the independent variable was…", opts: ["the temperature", "the substance being tested", "the volume of water", "the stirring time"], ans: 1 },
  { deck: 3, q: "Why did every test tube get 10 mL of water?", opts: ["to save water", "to keep the test fair", "so it would boil", "to make a suspension"], ans: 1 },
  { deck: 3, q: "Which of these is insoluble in water?", opts: ["sugar", "sand", "instant coffee", "salt"], ans: 1 },
  { deck: 3, q: "Writing in the third person means writing…", opts: ["in pen", "with three examples", "“The water was stirred”, not “I stirred the water”", "in three paragraphs"], ans: 2 },
  { deck: 3, q: "Kitchen substances in the lab must never be tasted because…", opts: ["lab equipment and substances may be contaminated", "they are expensive", "it spoils the results", "they are always poisonous"], ans: 0 },
  { deck: 3, q: "A controlled variable is one that you…", opts: ["keep the same", "measure", "guess", "change on purpose"], ans: 0 },

  /* ── LESSON 4: Classifying With Particle Diagrams ────────────────────── */
  { deck: 4, q: "The first question in the classifying flowchart is…", opts: ["How many kinds of particle are there?", "Is it hot?", "How big is the box?", "What colour are the particles?"], ans: 0 },
  { deck: 4, q: "A diagram with only one kind of particle shows…", opts: ["a pure substance", "a mixture", "a suspension", "a solution"], ans: 0 },
  { deck: 4, q: "Two or more kinds of particle, not joined, show…", opts: ["a pure substance", "an element", "a mixture", "a compound"], ans: 2 },
  { deck: 4, q: "Particles touching, in a regular pattern, show a…", opts: ["gas", "liquid", "solution", "solid"], ans: 3 },
  { deck: 4, q: "Particles touching but jumbled show a…", opts: ["solid", "gas", "liquid", "crystal"], ans: 2 },
  { deck: 4, q: "Particles far apart show a…", opts: ["solid", "liquid", "gas", "mixture"], ans: 2 },
  { deck: 4, q: "A key on a particle diagram shows…", opts: ["the temperature", "how to separate it", "the answer", "what each colour or symbol stands for"], ans: 3 },
  { deck: 4, q: "To justify a classification is to…", opts: ["give the evidence from the diagram", "draw it again", "add a key", "guess"], ans: 0 },
  { deck: 4, q: "Every particle is an identical group of two different atoms. This is…", opts: ["a mixture of elements", "an element", "a pure substance (a compound)", "a suspension"], ans: 2 },
  { deck: 4, q: "Criteria are…", opts: ["the particles", "the questions or rules used to decide which group something is in", "the answers", "the key"], ans: 1 },

  /* ── LESSON 5: Solute, Solvent and Solution ──────────────────────────── */
  { deck: 5, q: "In salt water, the solute is…", opts: ["the salt", "the salt water", "the beaker", "the water"], ans: 0 },
  { deck: 5, q: "In salt water, the solvent is…", opts: ["the air", "the solution", "the water", "the salt"], ans: 2 },
  { deck: 5, q: "A solution is…", opts: ["a uniform mixture made when a substance dissolves in a liquid", "a solid", "a cloudy mixture", "a pure substance"], ans: 0 },
  { deck: 5, q: "When sugar dissolves, its particles…", opts: ["turn into water", "spread evenly between the water particles", "disappear", "sink to the bottom"], ans: 1 },
  { deck: 5, q: "10 g of salt dissolves in 100 g of water. The solution’s mass is…", opts: ["100 g", "90 g", "10 g", "110 g"], ans: 3 },
  { deck: 5, q: "A concentrated solution has…", opts: ["a lot of solute in a little solvent", "only a little solute", "no solvent", "no solute"], ans: 0 },
  { deck: 5, q: "A dilute solution has…", opts: ["no solvent", "undissolved solid", "only a little solute dissolved", "a lot of solute"], ans: 2 },
  { deck: 5, q: "Whether a substance is soluble depends on…", opts: ["only the container", "only its colour", "nothing: it never changes", "the solvent as well as the substance"], ans: 3 },
  { deck: 5, q: "When salt dissolves in water, the salt…", opts: ["becomes a gas", "is still there and can be got back", "turns into water", "is destroyed"], ans: 1 },
  { deck: 5, q: "Oil doesn’t dissolve in water. Oil is… in water.", opts: ["saturated", "a solute", "soluble", "insoluble"], ans: 3 },

  /* ── LESSON 6: Experiment 2, Surface Area and Dissolving ─────────────── */
  { deck: 6, q: "A hypothesis must name…", opts: ["the answer", "only the equipment", "the safety rules", "the IV, the DV and which way the DV will change"], ans: 3 },
  { deck: 6, q: "Times of 42 s, 45 s and 39 s average…", opts: ["39 s", "42 s", "126 s", "45 s"], ans: 1 },
  { deck: 6, q: "An outlier is…", opts: ["the first result", "the average", "a result very different from the others", "a controlled variable"], ans: 2 },
  { deck: 6, q: "Times of 20 s, 23 s and 47 s. Leaving out the outlier, the average is…", opts: ["23 s", "21.5 s", "43 s", "30 s"], ans: 1 },
  { deck: 6, q: "Caster sugar dissolves faster than a sugar cube because…", opts: ["it is heavier", "it is colder", "it has a much larger surface area", "it is a different substance"], ans: 2 },
  { deck: 6, q: "In Experiment 2, the dependent variable was…", opts: ["the mass of sugar", "the time for the sugar to dissolve", "the size of the pieces", "the volume of water"], ans: 1 },
  { deck: 6, q: "Results that agree with a hypothesis…", opts: ["disprove it", "prove it", "replace it", "support it"], ans: 3 },
  { deck: 6, q: "Each test was done three times to…", opts: ["use up the sugar", "make it slower", "change the variable", "reduce the effect of chance errors"], ans: 3 },
  { deck: 6, q: "A 1 cm cube has a surface area of…", opts: ["1 cm²", "4 cm²", "6 cm²", "8 cm²"], ans: 2 },
  { deck: 6, q: "Cutting a solid into smaller pieces…", opts: ["increases its total surface area", "decreases its surface area", "changes its mass", "makes it insoluble"], ans: 0 },

  /* ── LESSON 7: Decanting, Filtration and Magnetic Separation ─────────── */
  { deck: 7, q: "Every separation technique uses…", opts: ["heat", "a magnet", "a property that differs between the components", "water"], ans: 2 },
  { deck: 7, q: "Sieving separates pieces by their…", opts: ["colour", "size", "magnetism", "solubility"], ans: 1 },
  { deck: 7, q: "Decanting is…", opts: ["using a magnet", "carefully pouring off a liquid, leaving a settled solid behind", "filtering through paper", "boiling a liquid"], ans: 1 },
  { deck: 7, q: "The solid left in the filter paper is the…", opts: ["distillate", "filtrate", "residue", "solvent"], ans: 2 },
  { deck: 7, q: "The liquid that passes through the filter paper is the…", opts: ["filtrate", "suspension", "solute", "residue"], ans: 0 },
  { deck: 7, q: "Sand and salt water are filtered. The salt…", opts: ["passes through in the filtrate", "evaporates", "stays in the paper", "sinks"], ans: 0 },
  { deck: 7, q: "Iron filings and sulfur are separated by…", opts: ["sieving", "filtration", "magnetic separation", "decanting"], ans: 2 },
  { deck: 7, q: "Filtration separates…", opts: ["two gases", "an insoluble solid from a liquid", "two liquids", "a dissolved solid from water"], ans: 1 },
  { deck: 7, q: "Winnowing separates husks from seeds using…", opts: ["a magnet", "water", "filter paper", "moving air: the light husks blow away"], ans: 3 },
  { deck: 7, q: "A hard mixture is separated…", opts: ["in one step", "by shaking it", "only by heating", "in several steps, in the right order"], ans: 3 },

  /* ── LESSON 8: Evaporation and Crystallisation ───────────────────────── */
  { deck: 8, q: "To get salt back from salt water,…", opts: ["decant it", "evaporate the water", "filter it", "use a magnet"], ans: 1 },
  { deck: 8, q: "Evaporating to dryness makes…", opts: ["no crystals", "tiny crystals and keeps every impurity", "large, pure crystals", "a solution"], ans: 1 },
  { deck: 8, q: "Crystallisation…", opts: ["makes tiny crystals fast", "slowly grows large, regular, purer crystals", "uses filter paper", "removes the solvent by boiling"], ans: 1 },
  { deck: 8, q: "In crystallisation, most impurities…", opts: ["stay in the left-over liquid", "go into the crystals", "sink", "evaporate"], ans: 0 },
  { deck: 8, q: "A salt pan is…", opts: ["a pan for cooking salt", "a deep lake", "a shallow pond where the Sun and wind evaporate sea water", "a filter"], ans: 2 },
  { deck: 8, q: "To separate salt from sand:", opts: ["dissolve → filter → evaporate", "sieve → magnet → decant", "filter → dissolve → evaporate", "evaporate → filter → dissolve"], ans: 0 },
  { deck: 8, q: "Leaching is…", opts: ["using a magnet", "washing a soluble substance out with water", "heating a solution", "growing crystals"], ans: 1 },
  { deck: 8, q: "An impurity is…", opts: ["the substance you want", "an unwanted substance mixed in with the one you want", "a crystal", "the solvent"], ans: 1 },
  { deck: 8, q: "When salt water evaporates, the particles that escape are…", opts: ["salt particles", "water particles", "both", "air particles"], ans: 1 },
  { deck: 8, q: "Evaporating to dryness is…", opts: ["fast", "very slow", "only done in the sun", "the same as filtering"], ans: 0 },

  /* ── LESSON 9: Experiment 3, Fast and Slow Evaporation ───────────────── */
  { deck: 9, q: "Fast evaporation makes…", opts: ["small crystals", "one big crystal", "large crystals", "no crystals"], ans: 0 },
  { deck: 9, q: "When evaporating a solution on a hot plate, turn it off when…", opts: ["the first crystals appear at the edge", "the basin is dry", "the basin glows", "it starts to steam"], ans: 0 },
  { deck: 9, q: "Heating salt solution all the way to dryness…", opts: ["makes bigger crystals", "makes the hot salt spit", "melts the basin", "is the safest way"], ans: 1 },
  { deck: 9, q: "Hot basins and hot plates…", opts: ["glow red", "always crack", "cool in a second", "look exactly like cold ones: move the basin with tongs"], ans: 3 },
  { deck: 9, q: "A scientific diagram is drawn…", opts: ["with labels on the drawing", "with shading", "in pen, in 3D", "in pencil, as a 2D side view, labels to the side"], ans: 3 },
  { deck: 9, q: "Salt farms use wide, shallow ponds because…", opts: ["deep ponds are illegal", "it keeps the salt cold", "salt sinks", "a large surface lets water evaporate faster"], ans: 3 },
  { deck: 9, q: "Evaporation is…", opts: ["a solid melting", "a liquid changing to a gas at its surface, below its boiling point", "a gas changing to a liquid", "boiling at 100 °C only"], ans: 1 },
  { deck: 9, q: "For fast evaporation, the hot plate is set to…", opts: ["setting 3", "the highest setting", "off", "the lowest setting"], ans: 1 },
  { deck: 9, q: "By the end, the water from the basin had…", opts: ["evaporated into the air as water vapour", "soaked into the basin", "condensed in the basin", "turned into salt"], ans: 0 },
  { deck: 9, q: "“Cause and effect” means…", opts: ["changing one thing makes another change", "the result is proven", "two things happen at once by chance", "nothing changes"], ans: 0 },

  /* ── LESSON 10: Solubility and Saturation ────────────────────────────── */
  { deck: 10, q: "A saturated solution…", opts: ["is always hot", "has no solute", "has dissolved as much solute as it can at that temperature", "is a suspension"], ans: 2 },
  { deck: 10, q: "Solubility is the mass of solute that dissolves in…", opts: ["100 g of water at a certain temperature", "1 kg of solid", "any amount of water", "a beaker of water"], ans: 0 },
  { deck: 10, q: "Add more solute to a saturated solution and it…", opts: ["stays undissolved at the bottom", "dissolves anyway", "turns into gas", "makes the solution dilute"], ans: 0 },
  { deck: 10, q: "For most solids, as the temperature rises, solubility…", opts: ["stays exactly the same", "falls", "drops to zero", "rises"], ans: 3 },
  { deck: 10, q: "The solubility of salt as water warms…", opts: ["doubles", "hardly changes", "rises sharply", "falls sharply"], ans: 1 },
  { deck: 10, q: "Potassium nitrate’s solubility at 20 °C is 32 g per 100 g of water. In 50 g of water,…", opts: ["32 g dissolves", "16 g dissolves", "8 g dissolves", "64 g dissolves"], ans: 1 },
  { deck: 10, q: "A saturated potassium nitrate solution in 100 g of water is cooled from 60 °C (110 g) to 20 °C (32 g). Crystals:", opts: ["142 g", "110 g", "78 g", "32 g"], ans: 2 },
  { deck: 10, q: "An unsaturated solution…", opts: ["has solid at the bottom", "is always cold", "has no solvent", "could still dissolve more solute"], ans: 3 },
  { deck: 10, q: "Salt’s solubility at 20 °C is about…", opts: ["110 g", "360 g", "36 g per 100 g of water", "3.6 g"], ans: 2 },
  { deck: 10, q: "Cooling a hot saturated solution…", opts: ["dissolves more solid", "makes crystals come out", "makes it unsaturated", "does nothing"], ans: 1 },

  /* ── LESSON 11: Experiment 4, Rates of Evaporation ───────────────────── */
  { deck: 11, q: "An aim follows the pattern…", opts: ["If…, then…", "To investigate the effect of changing [IV] on [DV]", "I think that…", "The results show…"], ans: 1 },
  { deck: 11, q: "A method is repeatable when…", opts: ["you can do it again tomorrow", "someone else can follow it and get similar results", "it is short", "it has a diagram"], ans: 1 },
  { deck: 11, q: "Start 62.4 g, end 49.5 g. Mass lost:", opts: ["111.9 g", "12.9 g", "13.1 g", "49.5 g"], ans: 1 },
  { deck: 11, q: "Which is a precise method step?", opts: ["Weigh it.", "Put some water in.", "Measure 20 mL of water with a measuring cylinder.", "Leave it for a while."], ans: 2 },
  { deck: 11, q: "Which makes water evaporate faster?", opts: ["a cooler room", "a larger surface area", "a lid", "a narrower container"], ans: 1 },
  { deck: 11, q: "Covering a container of water…", opts: ["speeds it up", "slows evaporation", "has no effect", "stops it boiling"], ans: 1 },
  { deck: 11, q: "Method steps should not use…", opts: ["numbers", "units", "personal pronouns (I, we, you)", "equipment names"], ans: 2 },
  { deck: 11, q: "Experiment 4 weighed to the nearest…", opts: ["10 g", "1 kg", "1 g", "0.1 g"], ans: 3 },
  { deck: 11, q: "The fastest rate of evaporation belongs to the container that…", opts: ["was heaviest", "lost the most mass in the same time", "was weighed first", "held the most water"], ans: 1 },
  { deck: 11, q: "Rate of evaporation in grams per day =", opts: ["mass lost ÷ number of days", "mass lost × days", "days ÷ mass lost", "start mass − days"], ans: 0 },

  /* ── LESSON 12: Solubility Curves ────────────────────────────────────── */
  { deck: 12, q: "On a solubility curve, temperature goes on the…", opts: ["horizontal axis", "title", "vertical axis", "key"], ans: 0 },
  { deck: 12, q: "To read a value from a curve, go…", opts: ["across, then down", "along the curve", "up from the temperature to the curve, then across", "straight to the axis"], ans: 2 },
  { deck: 12, q: "To interpolate is to…", opts: ["draw the axes", "repeat the experiment", "read a value between measured points", "guess beyond the data"], ans: 2 },
  { deck: 12, q: "Extrapolating is riskier than interpolating because…", opts: ["it is always wrong", "it is between points", "it goes beyond the measured data", "it uses a ruler"], ans: 2 },
  { deck: 12, q: "Potassium nitrate’s solubility at 50 °C is about…", opts: ["85 g per 100 g of water", "32 g", "50 g", "169 g"], ans: 0 },
  { deck: 12, q: "The potassium nitrate and potassium chloride curves cross at about…", opts: ["23 °C", "0 °C", "50 °C", "100 °C"], ans: 0 },
  { deck: 12, q: "Potassium chloride’s solubility at 30 °C is about…", opts: ["30 g", "56 g", "37 g per 100 g of water", "13 g"], ans: 2 },
  { deck: 12, q: "Crystals formed on cooling =", opts: ["hot mass + cool mass", "mass dissolved when hot − mass that stays dissolved when cool", "the hot mass only", "the cool mass only"], ans: 1 },
  { deck: 12, q: "A trend is…", opts: ["one result", "the title", "an anomaly", "the general direction a set of data follows"], ans: 3 },
  { deck: 12, q: "Solubility data should be joined with…", opts: ["straight lines dot to dot", "a smooth line through the data", "columns", "no line at all"], ans: 1 },

  /* ── LESSON 13: Experiment 5, Solubility and Temperature ─────────────── */
  { deck: 13, q: "In Experiment 5, the solution was saturated when…", opts: ["it got warm", "the first portion dissolved", "it went cloudy for a second", "a portion wouldn’t dissolve after a full minute of stirring"], ans: 3 },
  { deck: 13, q: "A line of best fit is…", opts: ["the x-axis", "a line joining every point", "a smooth line through the middle of the points", "a line through the first and last points"], ans: 2 },
  { deck: 13, q: "An anomaly is…", opts: ["the trend", "a controlled variable", "a result that doesn’t fit the pattern", "the average"], ans: 2 },
  { deck: 13, q: "The largest mass is 3.3 g and the grid is 20 squares high. A good scale is…", opts: ["0.1 g per square", "0.2 g per square", "1 g per square", "2 g per square"], ans: 1 },
  { deck: 13, q: "In Experiment 5, each group…", opts: ["tests one temperature only", "rotates to a new station after each temperature", "shares one boiling tube with the class", "skips the water bath"], ans: 1 },
  { deck: 13, q: "The boiling tube stood in a water bath to…", opts: ["weigh it", "cool it quickly", "dissolve the tube", "keep it at a steady temperature"], ans: 3 },
  { deck: 13, q: "Published value: 3.3 g dissolves in 20 mL at 60 °C and 1.9 g at 20 °C. Cooling from 60 °C to 20 °C gives…", opts: ["3.3 g", "1.9 g", "5.2 g", "1.4 g of crystals"], ans: 3 },
  { deck: 13, q: "Class values often come out lower than published ones because…", opts: ["the last part-portion isn’t counted and the tube cools", "sodium bicarbonate is insoluble", "the balance adds mass", "the water evaporates"], ans: 0 },
  { deck: 13, q: "Pooling class data means…", opts: ["combining every group’s results in one table", "copying one group", "throwing out results", "doing one test"], ans: 0 },
  { deck: 13, q: "As temperature rises, the mass of sodium bicarbonate that dissolves…", opts: ["increases steadily", "increases, then stops", "stays the same", "decreases"], ans: 0 },

  /* ── LESSON 14: Experiment 6, Growing Copper Sulfate Crystals ────────── */
  { deck: 14, q: "A hazard is…", opts: ["something that could cause harm", "what you do after an accident", "a type of crystal", "a safety rule"], ans: 0 },
  { deck: 14, q: "“Prevention” in a risk assessment is…", opts: ["the risk", "what you do after it happens", "what you do so the harm doesn’t happen", "the hazard itself"], ans: 2 },
  { deck: 14, q: "Leftover copper sulfate solution goes…", opts: ["into the bin", "down the sink", "into the labelled heavy metal waste container", "on the garden"], ans: 2 },
  { deck: 14, q: "Copper sulfate must not go down the sink because…", opts: ["it is expensive", "it turns the sink blue", "it is toxic to water life, and treatment doesn’t remove it all", "it blocks the pipes"], ans: 2 },
  { deck: 14, q: "A seed crystal is…", opts: ["a seed from a plant", "an impurity", "a small crystal that dissolved particles build onto", "a crystal that dissolves"], ans: 2 },
  { deck: 14, q: "The solution must be saturated before the seed goes in, or…", opts: ["it would grow too fast", "nothing would happen", "the seed crystal would dissolve", "it would turn white"], ans: 2 },
  { deck: 14, q: "Paper towel over the beaker…", opts: ["stops evaporation", "keeps dust out but lets water evaporate", "keeps it warm", "makes it saturated"], ans: 1 },
  { deck: 14, q: "Copper sulfate splashes in your eye. First…", opts: ["rub it", "wait and see", "keep working", "rinse it at the eyewash station and tell the teacher"], ans: 3 },
  { deck: 14, q: "The crystal grows because, as water evaporates,…", opts: ["the crystal absorbs water", "extra copper sulfate comes out of solution onto it", "the beaker dissolves", "the thread grows"], ans: 1 },
  { deck: 14, q: "Acting ethically in the lab means…", opts: ["using the most chemical", "getting the biggest crystal", "working quickly", "respecting people, living things and the environment"], ans: 3 },

  /* ── LESSON 15: Experiment 7, Filtration ─────────────────────────────── */
  { deck: 15, q: "To fold a filter paper:", opts: ["roll it into a tube", "fold it into eighths", "crumple it", "fold in half, fold again, open one layer into a cone"], ans: 3 },
  { deck: 15, q: "When filtering, keep the liquid…", opts: ["below the top of the filter paper", "boiling", "above the rim", "stirred inside the paper"], ans: 0 },
  { deck: 15, q: "Pour into a filter…", opts: ["down a stirring rod", "from a height", "while stirring inside the paper", "as fast as possible"], ans: 0 },
  { deck: 15, q: "Copper sulfate passed through the filter paper because…", opts: ["it is dissolved: its particles are far smaller than the pores", "it is insoluble", "the paper tore", "it is magnetic"], ans: 0 },
  { deck: 15, q: "Chalk was left on the filter paper because…", opts: ["it dissolves", "it is insoluble: its pieces are bigger than the pores", "it is a liquid", "it evaporated"], ans: 1 },
  { deck: 15, q: "To get copper sulfate back out of its filtrate,…", opts: ["filter it again", "evaporate the water", "use a magnet", "add chalk"], ans: 1 },
  { deck: 15, q: "Decant first, then filter, when…", opts: ["there is a lot of solid that settles quickly", "the mixture is a solution", "there is no solid", "the solid is magnetic"], ans: 0 },
  { deck: 15, q: "A pore is…", opts: ["one of the tiny holes in a filter", "a type of funnel", "the solid left behind", "the liquid that passes through"], ans: 0 },
  { deck: 15, q: "In a sand filter, the fine sand is…", opts: ["mixed with gravel", "left out", "on top, catching the smallest bits", "at the bottom"], ans: 2 },
  { deck: 15, q: "In Experiment 7, the residue from the chalk and water was…", opts: ["the chalk left on the filter paper", "the clear water", "the blue solution", "the funnel"], ans: 0 },

  /* ── LESSON 16: Distillation and Chromatography ──────────────────────── */
  { deck: 16, q: "Distillation…", opts: ["uses a magnet", "evaporates to dryness", "filters a solid", "boils a liquid and condenses the vapour"], ans: 3 },
  { deck: 16, q: "A condenser is cooled by…", opts: ["a fan", "cold water flowing around it", "ice inside it", "the Bunsen"], ans: 1 },
  { deck: 16, q: "Inky water is distilled. The distillate is…", opts: ["black", "cloudy", "blue", "clear and colourless"], ans: 3 },
  { deck: 16, q: "Big Australian desalination plants mostly use…", opts: ["distillation", "magnets", "chromatography", "very fine filters at high pressure"], ans: 3 },
  { deck: 16, q: "The chromatography start line is drawn in pencil because…", opts: ["pen is too dark", "pencil is cheaper", "pencil doesn’t dissolve and run", "it is easier to see"], ans: 2 },
  { deck: 16, q: "The ink spot must start…", opts: ["on the beaker", "above the level of the solvent", "at the top", "under the solvent"], ans: 1 },
  { deck: 16, q: "A black ink gives three spots. It contains…", opts: ["no dyes", "black dye only", "one dye", "three dyes"], ans: 3 },
  { deck: 16, q: "The dye that travels furthest up the paper is…", opts: ["insoluble", "the heaviest", "the darkest", "carried most easily by the solvent"], ans: 3 },
  { deck: 16, q: "To get pure water from muddy, salty water:", opts: ["distil, then filter", "use a magnet", "evaporate to dryness", "filter, then distil"], ans: 3 },
  { deck: 16, q: "A dye moves 30 mm while the solvent front moves 60 mm. Its Rf is…", opts: ["0.5", "90", "2", "30"], ans: 0 },

  /* ── LESSON 17: Experiment 8, Distillation ───────────────────────────── */
  { deck: 17, q: "Boiling chips are added so that the liquid…", opts: ["stays cold", "boils at a lower temperature", "boils smoothly, not in sudden bursts", "changes colour"], ans: 2 },
  { deck: 17, q: "The collecting tube stands in ice water to…", opts: ["cool the vapour so it condenses", "make ice", "keep the flask cold", "dissolve the copper sulfate"], ans: 0 },
  { deck: 17, q: "The end of the delivery tube stays above the liquid so that…", opts: ["the copper sulfate can get through", "cold water isn’t sucked back into the hot flask", "it looks neat", "the vapour escapes"], ans: 1 },
  { deck: 17, q: "You must never…", opts: ["use boiling chips", "wear safety glasses", "heat a sealed container", "clamp the flask"], ans: 2 },
  { deck: 17, q: "When the test tube is a quarter full,…", opts: ["add more solution", "lift the delivery tube out, then turn off the hot plate", "keep heating until dry", "turn off the hot plate, then wait"], ans: 1 },
  { deck: 17, q: "A drop of distillate evaporates on a watch glass and leaves…", opts: ["nothing behind", "a ring of copper sulfate", "blue colouring", "crystals"], ans: 0 },
  { deck: 17, q: "In the water cycle, the hot plate is like…", opts: ["the Sun", "the sea", "rain", "clouds"], ans: 0 },
  { deck: 17, q: "The copper sulfate stayed in the flask because…", opts: ["it is insoluble", "it floated", "its boiling point is far higher than water’s", "it is magnetic"], ans: 2 },
  { deck: 17, q: "The two changes of state in distillation are…", opts: ["condensing, then boiling", "boiling, then condensing", "freezing, then boiling", "melting, then freezing"], ans: 1 },
  { deck: 17, q: "The rubber bung…", opts: ["filters the salt", "seals the flask so vapour leaves only through the tube", "heats the flask", "cools the vapour"], ans: 1 },

  /* ── LESSON 18: Experiment 9, The Great Green Mix Up ─────────────────── */
  { deck: 18, q: "An empty basin is 52.8 g; with the salt it is 54.1 g. The salt is…", opts: ["106.9 g", "1.3 g", "52.8 g", "54.1 g"], ans: 1 },
  { deck: 18, q: "To find a mass by difference, you weigh the container…", opts: ["once", "empty, then with the substance in it", "only when it is wet", "on two different balances"], ans: 1 },
  { deck: 18, q: "Conservation of mass means…", opts: ["mass is not made or destroyed when substances are separated", "mass always goes down", "heavy things sink", "mass doubles when heated"], ans: 0 },
  { deck: 18, q: "In the Great Green Mix Up, filtration removes…", opts: ["the dissolved solids", "the insoluble solid", "the water", "the colouring"], ans: 1 },
  { deck: 18, q: "Distilling the filtrate separates…", opts: ["the insoluble solid", "the water from the dissolved solids", "the funnel from the flask", "nothing"], ans: 1 },
  { deck: 18, q: "Mass of the filtrate =", opts: ["D − C", "B − A", "E − C", "F − A"], ans: 0 },
  { deck: 18, q: "The parts usually weigh a little less than the mixture because…", opts: ["some mass is destroyed", "water soaks into the paper, sticks to the glass and escapes as steam", "the balance is broken", "dry salt is lighter"], ans: 1 },
  { deck: 18, q: "The hot plate is turned off before the flask boils dry because…", opts: ["a dry flask can crack and the solids can spit", "it saves time", "the balance needs it", "the water must stay green"], ans: 0 },
  { deck: 18, q: "Rinse water left in the measuring cylinder makes the mass of water collected…", opts: ["too large", "too small", "exactly right", "zero"], ans: 0 },
  { deck: 18, q: "The end of the glass tubing must stay…", opts: ["under the liquid in the boiling tube", "open, and above the liquid in the boiling tube", "sealed", "inside the flask"], ans: 1 },
];
