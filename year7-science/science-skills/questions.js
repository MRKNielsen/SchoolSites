/* ============================================================
   Science Skills and Safety — Year 7 Spaced Retrieval Question Bank
   Format: { deck: N, q: "question text", opts: ["A","B","C","D"], ans: 0-indexed-int }
   Deck 0 is Lesson 1's warm-up on primary-school ideas (fair tests,
   measuring, staying safe), so every later deck excludes it with
   data-quiz-exclude="0". Later decks draw 3 questions from the lesson
   before and 2 from older lessons (data-quiz-recent="3").
   Deck 5's bank doubles as the safety quiz at the end of Lesson 5
   (data-quiz-before="6" data-quiz-recent="10"), so it holds at least
   ten questions. Content follows the Lesson and Experiment Booklets.
   ============================================================ */
window.RETRIEVAL_QUESTIONS = [

  /* ── LESSON 1 WARM-UP: what do you already know? (primary-school ideas) ─── */
  { deck: 0, q: "In a fair test, how many things should you change at a time?", opts: ["None", "One", "Two", "As many as you like"], ans: 1 },
  { deck: 0, q: "Which tool would you use to measure the length of your desk?", opts: ["Thermometer", "Stopwatch", "Measuring tape", "Scales"], ans: 2 },
  { deck: 0, q: "Which tool measures how hot or cold something is?", opts: ["Thermometer", "Ruler", "Measuring jug", "Stopwatch"], ans: 0 },
  { deck: 0, q: "A prediction is…", opts: ["what you measured", "what you think will happen, before you test it", "a list of equipment", "the title of an experiment"], ans: 1 },
  { deck: 0, q: "Why do scientists repeat an experiment?", opts: ["To use up the equipment", "To check that the results are reliable", "Because the first try is always wrong", "To make it take longer"], ans: 1 },
  { deck: 0, q: "Grams (g) and kilograms (kg) are units of…", opts: ["length", "time", "temperature", "mass"], ans: 3 },
  { deck: 0, q: "Millilitres (mL) are used to measure…", opts: ["volume", "mass", "time", "temperature"], ans: 0 },
  { deck: 0, q: "Which is the safest thing to do if a glass breaks in class?", opts: ["Pick it up quickly", "Tell the teacher", "Kick it under the desk", "Put it in the normal bin"], ans: 1 },
  { deck: 0, q: "What is the best way to show the results of an experiment so they are easy to read?", opts: ["Write them in a long sentence", "Put them in a table", "Remember them", "Draw a picture of the equipment"], ans: 1 },
  { deck: 0, q: "Which of these is a question you could test with an experiment?", opts: ["Which colour is the nicest?", "Does salt water freeze at a lower temperature than tap water?", "Is maths better than English?", "What is the best song?"], ans: 1 },
  { deck: 0, q: "Why should you wear safety glasses in a science experiment?", opts: ["To see better", "To protect your eyes from splashes", "To look like a scientist", "To keep your hair back"], ans: 1 },
  { deck: 0, q: "Time is measured in…", opts: ["seconds and minutes", "metres", "degrees Celsius", "grams"], ans: 0 },

  /* ── LESSON 1: What is Science? ─────────────────────────────────────── */
  { deck: 1, q: "Science is a way of finding out about the natural world by…", opts: ["agreeing with experts", "testing ideas against evidence", "voting on the best idea", "reading old books"], ans: 1 },
  { deck: 1, q: "Which of these is an observation?", opts: ["The grass is wet.", "It rained last night.", "Someone left the sprinkler on.", "The dog dug up the garden."], ans: 0 },
  { deck: 1, q: "Which of these is an inference?", opts: ["The glass is cold to touch.", "There is water in the glass.", "Someone drank most of the water.", "The glass is on the bench."], ans: 2 },
  { deck: 1, q: "An inference is…", opts: ["something you notice with your senses or measure", "an explanation of what you observed", "a list of results", "a piece of equipment"], ans: 1 },
  { deck: 1, q: "Which question can science investigate?", opts: ["Which ice-cream flavour is best?", "Is football better than netball?", "Does salt make ice melt faster?", "Which colour is the prettiest?"], ans: 2 },
  { deck: 1, q: "An investigable question names…", opts: ["what you change and what you measure", "who did the experiment", "the date and the place", "the answer you expect"], ans: 0 },
  { deck: 1, q: "Warren and Marshall showed that stomach ulcers can be caused by…", opts: ["spicy food", "stress", "bacteria", "too much acid"], ans: 2 },
  { deck: 1, q: "What does the stomach-ulcer story show about science?", opts: ["Ideas never change", "Even ideas everyone believes can change with new evidence", "Doctors are always right", "Evidence does not matter"], ans: 1 },

  /* ── LESSON 2: Experiment 1 — Exploring the Lab ──────────────────────── */
  { deck: 2, q: "Which piece of equipment is used to hold, mix and heat liquids?", opts: ["Beaker", "Thermometer", "Filter funnel", "Tripod"], ans: 0 },
  { deck: 2, q: "Which piece of equipment measures volume most accurately?", opts: ["Beaker", "Measuring cylinder", "Conical flask", "Evaporating basin"], ans: 1 },
  { deck: 2, q: "A scientific diagram is drawn…", opts: ["in pen, in 3D, coloured in", "in pencil, with a ruler, as a flat 2D outline", "freehand, with shading", "as a photo"], ans: 1 },
  { deck: 2, q: "In a scientific diagram, label lines should…", opts: ["cross over each other", "be ruled and touch the part they name", "be curly", "go inside the equipment"], ans: 1 },
  { deck: 2, q: "Which safety equipment would you use if someone's clothing caught fire?", opts: ["Eyewash station", "Spill kit", "Fire blanket", "Broken-glass bin"], ans: 2 },
  { deck: 2, q: "A chemical splashes into someone's eye. Which safety equipment is used?", opts: ["Fire extinguisher", "Eyewash station", "First-aid kit plaster", "Safety shower only"], ans: 1 },
  { deck: 2, q: "Which equipment is used to separate sand from water?", opts: ["Thermometer", "Filter funnel", "Measuring cylinder", "Test-tube holder"], ans: 1 },
  { deck: 2, q: "Where should broken glass go?", opts: ["The normal bin", "The sink", "The broken-glass bin", "The recycling bin"], ans: 2 },

  /* ── LESSON 3: Experiment 2 — Measuring Mass and Volume ──────────────── */
  { deck: 3, q: "Pressing TARE on an electronic balance…", opts: ["turns it off", "sets the reading to zero", "doubles the mass", "measures volume"], ans: 1 },
  { deck: 3, q: "A balance shows 24.68 g. How should you record it?", opts: ["25 g", "24.7 g", "24.68 g", "24.68"], ans: 2 },
  { deck: 3, q: "The curve at the top of water in a measuring cylinder is called the…", opts: ["meniscus", "tare", "scale", "division"], ans: 0 },
  { deck: 3, q: "Where do you read a measuring cylinder?", opts: ["At the top of the meniscus, from above", "At the bottom of the meniscus, at eye level", "At the bottom of the cylinder", "Wherever is easiest"], ans: 1 },
  { deck: 3, q: "Labelled marks 30 and 40 are 10 mL apart with 10 spaces between them. One small division is…", opts: ["0.1 mL", "1 mL", "10 mL", "40 mL"], ans: 1 },
  { deck: 3, q: "You need 8 mL of water. Which measuring cylinder is most precise?", opts: ["10 mL", "50 mL", "100 mL", "250 mL"], ans: 0 },
  { deck: 3, q: "In a results table, units go…", opts: ["after every number", "in the column headings only", "in the title only", "nowhere"], ans: 1 },
  { deck: 3, q: "A beaker is 52.30 g. With water it is 87.65 g. The mass of the water is…", opts: ["35.35 g", "139.95 g", "52.30 g", "87.65 g"], ans: 0 },
  { deck: 3, q: "Three readings are 5.62 g, 5.61 g and 5.16 g. Which is the anomaly?", opts: ["5.62 g", "5.61 g", "5.16 g", "None of them"], ans: 2 },

  /* ── LESSON 4: The Scientific Method ─────────────────────────────────── */
  { deck: 4, q: "The independent variable is the variable you…", opts: ["measure", "change", "keep the same", "ignore"], ans: 1 },
  { deck: 4, q: "The dependent variable is the variable you…", opts: ["measure", "change", "keep the same", "choose first"], ans: 0 },
  { deck: 4, q: "Controlled variables are kept the same so that…", opts: ["the experiment is faster", "the test is fair", "there is less to write", "the results are bigger"], ans: 1 },
  { deck: 4, q: "Which comes first in an investigation?", opts: ["Conclusion", "Results", "Question", "Method"], ans: 2 },
  { deck: 4, q: "Which is written as a hypothesis?", opts: ["To investigate ramps and cars.", "If the height of the ramp is increased, the distance the car rolls will increase.", "The car rolled 2 m.", "Ramps are fun."], ans: 1 },
  { deck: 4, q: "Mia changed the blade length of her paper helicopters. Blade length was her…", opts: ["dependent variable", "controlled variable", "independent variable", "conclusion"], ans: 2 },
  { deck: 4, q: "A fair test is one where…", opts: ["everyone gets a turn", "only one variable is changed and the others are kept the same", "the results match the hypothesis", "the experiment is done once"], ans: 1 },
  { deck: 4, q: "A conclusion says…", opts: ["what equipment was used", "what the results show and whether they support the hypothesis", "the steps to follow", "what you predicted"], ans: 1 },

  /* ── LESSON 5: Safety (also the safety quiz) ─────────────────────────── */
  { deck: 5, q: "A hazard is…", opts: ["anything that could cause harm", "the chance of being hurt", "a way to prevent harm", "a piece of safety equipment"], ans: 0 },
  { deck: 5, q: "A risk is…", opts: ["anything that could cause harm", "the chance that a hazard causes harm, and how bad it would be", "a rule in the lab", "a hazard symbol"], ans: 1 },
  { deck: 5, q: "Which of these is prevention?", opts: ["Cooling a burn under running water", "Wearing safety glasses", "Telling the teacher after a spill", "Using the eyewash station"], ans: 1 },
  { deck: 5, q: "Which of these is responding?", opts: ["Tying back long hair", "Standing up while heating", "Cooling a burn under running water for 20 minutes", "Putting the lid back on a bottle"], ans: 2 },
  { deck: 5, q: "PPE stands for…", opts: ["Personal protective equipment", "Practical physics experiment", "Prevent, protect, escape", "Please put everything away"], ans: 0 },
  { deck: 5, q: "A label shows a flame inside a red-bordered diamond. The substance is…", opts: ["corrosive", "explosive", "flammable", "harmless"], ans: 2 },
  { deck: 5, q: "A corrosive substance…", opts: ["catches fire easily", "eats away skin and metal", "is safe to touch", "glows in the dark"], ans: 1 },
  { deck: 5, q: "How should you smell a substance in the lab?", opts: ["Sniff it directly", "Waft it towards your nose", "Taste it first", "Never — always ask a friend"], ans: 1 },
  { deck: 5, q: "A Bunsen burner is lit but nobody is using it. What should happen?", opts: ["Leave it on the blue flame", "Turn the gas off at the tap", "Cover it with paper", "Walk away"], ans: 1 },
  { deck: 5, q: "Why is “be careful” not prevention?", opts: ["It is too long to write", "It doesn't say what to do", "Teachers don't like it", "It is a hazard"], ans: 1 },
  { deck: 5, q: "Most lab accidents happen when someone…", opts: ["follows every instruction", "rushes, ignores an instruction or doesn't report a small problem", "wears safety glasses", "reads the method first"], ans: 1 },
  { deck: 5, q: "A chemical gets in your eye. What do you do?", opts: ["Rub it", "Use the eyewash station for at least 10 minutes and tell the teacher", "Wait for it to stop stinging", "Put a plaster on it"], ans: 1 },
  { deck: 5, q: "Where do bags go in the lab?", opts: ["On the bench", "In the aisle", "Under the bench", "On the stool"], ans: 2 },
  { deck: 5, q: "Which way should a heated test tube point?", opts: ["At your partner", "At yourself", "Away from yourself and other people", "At the ceiling light"], ans: 2 },

  /* ── LESSON 6: Experiment 3 — Measuring Temperature and Time ─────────── */
  { deck: 6, q: "Which Bunsen flame is used when you are NOT heating?", opts: ["The blue heating flame", "The yellow safety flame", "No flame — turn it to roaring", "Either, it doesn't matter"], ans: 1 },
  { deck: 6, q: "To get the blue heating flame you…", opts: ["close the air hole", "open the air hole", "turn the gas off", "blow on the flame"], ans: 1 },
  { deck: 6, q: "What do you light first?", opts: ["The gas tap", "The match or striker", "The collar", "It doesn't matter"], ans: 1 },
  { deck: 6, q: "The bulb of a thermometer should…", opts: ["touch the bottom of the beaker", "sit in the middle of the liquid", "be out of the water", "touch the side of the beaker"], ans: 1 },
  { deck: 6, q: "Marks 40 and 50 are 10 °C apart with 10 spaces. One small division is…", opts: ["0.1 °C", "1 °C", "5 °C", "10 °C"], ans: 1 },
  { deck: 6, q: "Recording the temperature every minute means the readings are taken at regular…", opts: ["intervals", "variables", "hazards", "divisions"], ans: 0 },
  { deck: 6, q: "Water boils at… (at sea level)", opts: ["0 °C", "50 °C", "100 °C", "212 °C"], ans: 2 },
  { deck: 6, q: "Results can ___ a hypothesis, but they never ___ it.", opts: ["support … prove", "prove … support", "measure … test", "change … help"], ans: 0 },
];
