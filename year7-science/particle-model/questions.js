/* ============================================================
   The Particle Model — Year 7 Spaced Retrieval Question Bank
   Format: { deck: N, q: "question text", opts: ["A","B","C","D"], ans: 0-indexed-int }
   Deck 0 is Lesson 1's warm-up on primary-school ideas (states of
   matter and mixtures from Levels 5–6), so every later deck excludes it
   with data-quiz-exclude="0", as Year 7 Forces does. Later decks draw
   3 questions from the lesson before and 2 from older lessons
   (data-quiz-recent="3"). Content follows the Lesson Booklet.
   Lesson 4 holds the old Lessons 4 and 5 (the particle model and
   particle motion), merged for 2027. Deck numbers are the 2027 lessons.
   ============================================================ */
window.RETRIEVAL_QUESTIONS = [

  /* ── LESSON 1 WARM-UP: what do you already know? (primary-school ideas) ─── */
  { deck: 0, q: "Which of these is a liquid at room temperature?", opts: ["Ice", "Milk", "Steam", "Sand"], ans: 1 },
  { deck: 0, q: "What happens to ice when it is left in a warm room?", opts: ["It melts into water", "It turns straight into a gas", "It gets heavier", "Nothing happens"], ans: 0 },
  { deck: 0, q: "Water turning into water vapour is called…", opts: ["melting", "freezing", "condensing", "evaporating"], ans: 3 },
  { deck: 0, q: "Drops of water form on the outside of a cold glass. This is called…", opts: ["melting", "condensation", "dissolving", "evaporation"], ans: 1 },
  { deck: 0, q: "Which of these is a gas?", opts: ["Honey", "A rock", "The air in a balloon", "Butter"], ans: 2 },
  { deck: 0, q: "Sugar stirred into water seems to disappear. What has it done?", opts: ["Melted", "Evaporated", "Dissolved", "Frozen"], ans: 2 },
  { deck: 0, q: "Which of these is a mixture?", opts: ["Pure water", "A fruit salad", "A gold ring", "Oxygen gas"], ans: 1 },
  { deck: 0, q: "Which is the best way to get sand out of water?", opts: ["Stir it", "Pour it through filter paper", "Freeze it", "Add more water"], ans: 1 },
  { deck: 0, q: "What happens to most materials when they are heated?", opts: ["They shrink", "They get heavier", "They expand a little", "They change colour"], ans: 2 },
  { deck: 0, q: "Water freezes at…", opts: ["0 °C", "10 °C", "50 °C", "100 °C"], ans: 0 },
  { deck: 0, q: "Water boils at…", opts: ["0 °C", "37 °C", "50 °C", "100 °C"], ans: 3 },
  { deck: 0, q: "A puddle dries up on a sunny day. Where has the water gone?", opts: ["It has soaked into nothing", "Into the air as water vapour", "It has turned into ice", "It has been destroyed"], ans: 1 },

  /* ── LESSON 1: States of Matter ─────────────────────────────────────── */
  { deck: 1, q: "Something is matter if it…", opts: ["can be seen", "has mass and takes up space", "is a solid", "gives off energy"], ans: 1 },
  { deck: 1, q: "Which of these is NOT matter?", opts: ["Air", "Water", "Light", "Sand"], ans: 2 },
  { deck: 1, q: "Which of these is matter?", opts: ["Sound", "Heat", "A shadow", "Helium in a balloon"], ans: 3 },
  { deck: 1, q: "Which state keeps its own shape and its own volume?", opts: ["Solid", "Liquid", "Gas", "All three"], ans: 0 },
  { deck: 1, q: "Which state keeps its volume but takes the shape of its container?", opts: ["Solid", "Liquid", "Gas", "None of them"], ans: 1 },
  { deck: 1, q: "Which state spreads out to fill its whole container?", opts: ["Solid", "Liquid", "Gas", "Solid and liquid"], ans: 2 },
  { deck: 1, q: "To compress something means to…", opts: ["heat it up", "squash it into a smaller volume", "pour it", "dissolve it"], ans: 1 },
  { deck: 1, q: "Which state can be compressed easily?", opts: ["Solid", "Liquid", "Gas", "None of them"], ans: 2 },
  { deck: 1, q: "The amount of space something takes up is its…", opts: ["mass", "weight", "volume", "state"], ans: 2 },
  { deck: 1, q: "250 mL of juice is poured into an empty 1 L jug. What volume of juice is in the jug?", opts: ["1 L", "250 mL", "500 mL", "It depends on the jug's shape"], ans: 1 },
  { deck: 1, q: "Sand pours, but scientists call it a solid. Why?", opts: ["Each grain keeps its own shape", "It is heavy", "It is found on beaches", "It can be compressed"], ans: 0 },
  { deck: 1, q: "Which is the best evidence that a material is a liquid?", opts: ["It looks wet", "It is see-through", "It flows and keeps the same volume in a new container", "It is cold"], ans: 2 },
  { deck: 1, q: "A sealed syringe of air is pushed from 50 mL to 30 mL. What does this show?", opts: ["Air has no mass", "Air can be compressed", "Air is a liquid", "Air keeps its own shape"], ans: 1 },
  { deck: 1, q: "Something you can observe or measure about a material is called a…", opts: ["state", "property", "mixture", "model"], ans: 1 },

  /* ── LESSON 2: What is a Scientific Model? ──────────────────────────── */
  { deck: 2, q: "Something you notice with your senses or measure with an instrument is…", opts: ["an inference", "an observation", "a prediction", "a theory"], ans: 1 },
  { deck: 2, q: "Which of these is an inference?", opts: ["The grass is wet", "The box has a mass of 450 g", "It rained last night", "The thermometer reads 31 °C"], ans: 2 },
  { deck: 2, q: "Which of these is an observation?", opts: ["The dog is happy", "The milk smells sour", "The milk has gone off", "There is a book in the box"], ans: 1 },
  { deck: 2, q: "A scientific model is…", opts: ["an exact copy of the real thing", "a simpler version that helps us explain or predict", "a guess with no evidence", "always a physical object"], ans: 1 },
  { deck: 2, q: "A weather forecast is an example of which kind of model?", opts: ["Physical", "Diagram", "Mathematical or computer", "It is not a model"], ans: 2 },
  { deck: 2, q: "A globe is a good model of the Earth's shape. What does it leave out?", opts: ["That the Earth is round", "Where the continents are", "The Earth's real size", "Where the oceans are"], ans: 2 },
  { deck: 2, q: "A statement of what should happen if a model is right is a…", opts: ["prediction", "observation", "method", "conclusion"], ans: 0 },
  { deck: 2, q: "What should scientists do when new evidence doesn't fit their model?", opts: ["Ignore the evidence", "Change the model", "Stop doing science", "Keep the model anyway"], ans: 1 },
  { deck: 2, q: "Aristotle saw that the Earth's shadow on the Moon is always curved. This was evidence that the Earth is…", opts: ["flat", "a sphere", "very small", "moving"], ans: 1 },
  { deck: 2, q: "A sealed box rattles loudly and many small things seem to slide together when it's tilted. The best inference is…", opts: ["one large ball", "many small, hard objects", "nothing — it's empty", "a liquid"], ans: 1 },
  { deck: 2, q: "A model that has been tested many times and explains a huge range of evidence is called a…", opts: ["guess", "theory", "observation", "method"], ans: 1 },
  { deck: 2, q: "Democritus called the tiny pieces that make up everything atomos. What does the word mean?", opts: ["Invisible", "Uncuttable", "Moving", "Small"], ans: 1 },

  /* ── LESSON 3: Experiment 1 — Matter Has Mass and Takes Up Space ─────── */
  { deck: 3, q: "To tare a balance means to…", opts: ["clean the pan", "set it to zero with the empty container on it", "weigh something twice", "turn it off"], ans: 1 },
  { deck: 3, q: "An empty beaker is 52.40 g. With salt it is 67.15 g. What is the mass of the salt?", opts: ["14.75 g", "15.25 g", "119.55 g", "67.15 g"], ans: 0 },
  { deck: 3, q: "The curved surface of water in a measuring cylinder is called the…", opts: ["meniscus", "scale", "tare", "division"], ans: 0 },
  { deck: 3, q: "Where should your eye be when you read a measuring cylinder?", opts: ["Above the cylinder", "Level with the liquid surface", "Below the bench", "It doesn't matter"], ans: 1 },
  { deck: 3, q: "Which part of the meniscus do you read for water?", opts: ["The top of the curve", "The bottom of the curve", "The middle of the glass", "The highest mark"], ans: 1 },
  { deck: 3, q: "On a 100 mL cylinder with a small mark halfway between each 10 mL, one small division is worth…", opts: ["1 mL", "2 mL", "5 mL", "10 mL"], ans: 2 },
  { deck: 3, q: "A ball gets heavier when more air is pumped into it. This shows that air…", opts: ["has mass", "has no mass", "is a liquid", "keeps its own shape"], ans: 0 },
  { deck: 3, q: "An upside-down cup is pushed straight down into water, and the paper towel inside stays dry. Why?", opts: ["The towel is waterproof", "Trapped air takes up the space", "Water can't go into cups", "The water is too cold"], ans: 1 },
  { deck: 3, q: "What an experiment is trying to find out is its…", opts: ["method", "aim", "result", "equipment"], ans: 1 },
  { deck: 3, q: "Why repeat a test three times?", opts: ["To make it take longer", "To check the results are reliable", "Because the first one is always wrong", "To use more equipment"], ans: 1 },
  { deck: 3, q: "A ball goes from 410.50 g to 413.10 g after pumping. What mass of air was added?", opts: ["2.60 g", "3.60 g", "26.0 g", "823.60 g"], ans: 0 },
  { deck: 3, q: "Galileo's container got lighter when he let extra air out. This showed that…", opts: ["air has mass", "air has no mass", "containers lose mass over time", "air is a solid"], ans: 0 },

  /* ── LESSON 4: The Particle Model (with particle motion) ────────────────────────────────────── */
  { deck: 4, q: "Which is NOT one of the four ideas of the particle model?", opts: ["Matter is made of tiny particles", "Particles are always moving", "Particles get bigger when heated", "There is empty space between particles"], ans: 2 },
  { deck: 4, q: "What is between the particles of a substance?", opts: ["Air", "Water", "Empty space", "Smaller particles"], ans: 2 },
  { deck: 4, q: "In a solid, the particles…", opts: ["move fast in all directions", "slide past each other", "vibrate in fixed places", "don't move at all"], ans: 2 },
  { deck: 4, q: "In a liquid, the particles are…", opts: ["far apart with no pattern", "close together with no pattern", "close together in a regular pattern", "not moving"], ans: 1 },
  { deck: 4, q: "In a gas, the particles are…", opts: ["far apart, moving fast in random directions", "close together, sliding past each other", "packed in a pattern", "touching but still"], ans: 0 },
  { deck: 4, q: "In which state is the attraction between particles strongest?", opts: ["Solid", "Liquid", "Gas", "It is the same in all three"], ans: 0 },
  { deck: 4, q: "A gas can be compressed because…", opts: ["its particles shrink", "there is lots of empty space between its particles", "its particles are touching", "its particles stop moving"], ans: 1 },
  { deck: 4, q: "A liquid flows because its particles…", opts: ["are far apart", "are held in fixed places", "can slide past each other", "are very small"], ans: 2 },
  { deck: 4, q: "To vibrate means to…", opts: ["move in a straight line", "jiggle backwards and forwards on the spot", "stop moving", "get bigger"], ans: 1 },
  { deck: 4, q: "In a particle diagram, the particles of one substance should be…", opts: ["different sizes in each state", "the same size in every state", "bigger in a gas", "smaller in a solid"], ans: 1 },
  { deck: 4, q: "Water can hardly be squashed because its particles…", opts: ["are far apart", "are close together with almost no space", "don't attract each other", "are moving too fast"], ans: 1 },
  { deck: 4, q: "A pull between particles that holds them together is called…", opts: ["attraction", "vibration", "pressure", "arrangement"], ans: 0 },

  { deck: 4, q: "Kinetic energy is…", opts: ["stored energy", "the energy something has because it is moving", "heat in a solid", "the energy of light"], ans: 1 },
  { deck: 4, q: "When a substance is heated, its particles…", opts: ["get bigger", "move faster", "stop moving", "move more slowly"], ans: 1 },
  { deck: 4, q: "When a substance is cooled, its particles…", opts: ["stop moving completely", "move more slowly", "get smaller", "move faster"], ans: 1 },
  { deck: 4, q: "Temperature is a measure of…", opts: ["how big the particles are", "how fast the particles are moving on average", "how many particles there are", "how heavy a substance is"], ans: 1 },
  { deck: 4, q: "The particles in a block of ice are…", opts: ["not moving at all", "still vibrating", "moving fast in all directions", "melting"], ans: 1 },
  { deck: 4, q: "Who first saw tiny grains jiggling in water through a microscope, in 1827?", opts: ["Albert Einstein", "Robert Brown", "Galileo Galilei", "Democritus"], ans: 1 },
  { deck: 4, q: "What makes a grain jiggle in Brownian motion?", opts: ["The grain is alive", "Moving water particles hit it unevenly from every side", "Light pushes it", "The microscope shakes"], ans: 1 },
  { deck: 4, q: "Why does a grain in Brownian motion move in a zigzag?", opts: ["It is pulled by gravity", "The side hit hardest keeps changing", "It is following a current", "It is spinning"], ans: 1 },
  { deck: 4, q: "When the water is warmed, grains in Brownian motion jiggle…", opts: ["more slowly", "faster", "the same", "not at all"], ans: 1 },
  { deck: 4, q: "A smell spreads across a room because…", opts: ["smell particles are knocked about by moving air particles and spread out", "smell particles are pulled towards noses", "air particles stand still", "the smell is a type of light"], ans: 0 },
  { deck: 4, q: "Hot tea and cold tea are made of…", opts: ["different particles", "the same particles, moving at different speeds", "particles of different sizes", "heat particles and water particles"], ans: 1 },
  { deck: 4, q: "To crash into something is to…", opts: ["vibrate", "collide", "attract", "compress"], ans: 1 },
  { deck: 4, q: "Which is a rule for drawing particle diagrams?", opts: ["Draw gas particles bigger", "Particles of one substance are the same size in every state", "Leave gaps between liquid particles", "Draw solid particles with no pattern"], ans: 1 },
  { deck: 4, q: "A diagram of liquid water shows the particles far apart with big gaps. What is wrong?", opts: ["Nothing", "Liquid particles should be touching", "The particles should be bigger", "They should be in rows"], ans: 1 },

  /* ── LESSON 5: Changes of State ─────────────────────────────────────────────── */
  { deck: 5, q: "When ice melts, its particles…", opts: ["melt", "stay the same, but their arrangement and movement change", "get bigger", "turn into different particles"], ans: 1 },
  { deck: 5, q: "Changing from a liquid to a solid is called…", opts: ["melting", "freezing", "boiling", "condensation"], ans: 1 },
  { deck: 5, q: "Melting is a physical change because…", opts: ["a new substance is made", "no new substance is made, and it can be reversed", "it needs heat", "it happens quickly"], ans: 1 },
  { deck: 5, q: "While crushed ice is melting, a thermometer in it reads…", opts: ["0 °C, until all the ice has melted", "a temperature that keeps rising", "100 °C", "below 0 °C"], ans: 0 },
  { deck: 5, q: "Mercury melts at −39 °C. At 20 °C, mercury is a…", opts: ["solid", "liquid", "gas", "mixture"], ans: 1 },
  { deck: 5, q: "On a heating curve, a flat part shows…", opts: ["the heater was turned off", "a change of state", "the substance cooling", "the end of the experiment"], ans: 1 },
  { deck: 5, q: "Ethanol melts at −114 °C and boils at 78 °C. At 90 °C, ethanol is a…", opts: ["solid", "liquid", "gas", "mixture"], ans: 2 },
  { deck: 5, q: "Which is true of evaporation?", opts: ["It happens only at the boiling point", "It happens at the surface, at any temperature", "It makes bubbles all through the liquid", "It is faster than boiling"], ans: 1 },
  { deck: 5, q: "A gas turning back into a liquid is called…", opts: ["evaporation", "condensation", "sublimation", "melting"], ans: 1 },
  { deck: 5, q: "Dry ice turning straight into a gas, without melting, is…", opts: ["melting", "boiling", "sublimation", "condensation"], ans: 2 },
  { deck: 5, q: "Drops of water form on a cold can from the fridge because…", opts: ["water leaks through the can", "water vapour in the air cools and condenses on it", "the can is melting", "the drink evaporates"], ans: 1 },
  { deck: 5, q: "The bubbles in boiling water contain…", opts: ["air", "water vapour", "oxygen", "nothing"], ans: 1 },
  { deck: 5, q: "Wet washing dries fastest on a day that is…", opts: ["cold and still", "warm and windy", "cold and windy", "warm and still"], ans: 1 },

  /* ── LESSON 6: Experiment 2 — A Cooling Curve ───────────────────────────────── */
  { deck: 6, q: "A graph of a substance's temperature falling over time is a…", opts: ["heating curve", "cooling curve", "bar graph", "pie chart"], ans: 1 },
  { deck: 6, q: "On a line graph of temperature against time, time goes on the…", opts: ["vertical axis", "horizontal axis", "title", "key"], ans: 1 },
  { deck: 6, q: "A flat part of a graph is called a…", opts: ["plateau", "peak", "slope", "anomaly"], ans: 0 },
  { deck: 6, q: "Coconut oil goes solid below about…", opts: ["0 °C", "25 °C", "44 °C", "100 °C"], ans: 1 },
  { deck: 6, q: "Why does the coconut oil cool in an ice-water bath, not on the bench?", opts: ["Ice water makes it a pure substance", "The room is close to its freezing temperature, so on the bench it might never freeze", "Coconut oil boils at room temperature", "Ice water makes the oil heavier"], ans: 1 },
  { deck: 6, q: "While a pure substance is freezing, its temperature…", opts: ["rises", "falls quickly", "stays the same", "goes up and down"], ans: 2 },
  { deck: 6, q: "During the plateau on a cooling curve, the particles are…", opts: ["stopping completely", "being pulled into fixed places in a pattern", "getting smaller", "escaping as a gas"], ans: 1 },
  { deck: 6, q: "Readings every minute: 40, 32, 26, 31, 23 °C. Which reading doesn't fit?", opts: ["40", "32", "31", "23"], ans: 2 },
  { deck: 6, q: "A line of best fit is…", opts: ["a ruled line joining every point", "one smooth line or curve through the middle of the points", "a line through the first and last points only", "only used for bar graphs"], ans: 1 },
  { deck: 6, q: "Times go from 0 to 12 minutes on a grid 15 big squares wide. A good scale is…", opts: ["1 minute per square", "5 minutes per square", "10 minutes per square", "half a minute per square"], ans: 0 },
  { deck: 6, q: "With twice as much coconut oil, the freezing point would be…", opts: ["twice as high", "the same", "half as high", "room temperature"], ans: 1 },
  { deck: 6, q: "A cooling curve whose flat part slopes gently, like coconut oil's, suggests the substance is…", opts: ["a pure substance", "a mixture", "a gas", "water"], ans: 1 },

  /* ── LESSON 7: Expansion, Contraction and Diffusion ─────────────────────────── */
  { deck: 7, q: "Particles spreading out on their own, from where there are many to where there are few, is…", opts: ["expansion", "diffusion", "condensation", "evaporation"], ans: 1 },
  { deck: 7, q: "How crowded the particles of a substance are in one place is its…", opts: ["density", "concentration", "rate", "volume"], ans: 1 },
  { deck: 7, q: "Diffusion is fastest in a…", opts: ["solid", "liquid", "gas", "It is the same in all three"], ans: 2 },
  { deck: 7, q: "Food colouring spreads faster in hot water because…", opts: ["hot water is thinner", "the particles move faster", "the colouring melts", "hot water has fewer particles"], ans: 1 },
  { deck: 7, q: "In a fair test you change…", opts: ["every variable", "only one variable", "no variables", "two variables at once"], ans: 1 },
  { deck: 7, q: "Which of these is NOT diffusion?", opts: ["A smell spreading through a room", "Ink spreading in still water", "Wind blowing smoke away", "Cordial colouring still water"], ans: 2 },
  { deck: 7, q: "When a solid is heated and expands, its particles…", opts: ["get bigger", "move further apart", "melt", "get smaller"], ans: 1 },
  { deck: 7, q: "A steel ring is left in the freezer. The ring…", opts: ["expands", "contracts", "melts", "stays exactly the same size"], ans: 1 },
  { deck: 7, q: "Which state expands the most when heated?", opts: ["Solid", "Liquid", "Gas", "They all expand the same"], ans: 2 },
  { deck: 7, q: "Small gaps are left between sections of railway track so that…", opts: ["rain can drain away", "the track has room to expand on hot days", "the train runs quietly", "it costs less"], ans: 1 },
  { deck: 7, q: "Power lines are hung loosely in summer because in winter the wires…", opts: ["expand", "contract", "melt", "get heavier"], ans: 1 },
  { deck: 7, q: "A bimetallic strip bends when it is heated because…", opts: ["one metal expands more than the other", "both metals melt", "it gets lighter", "its particles grow"], ans: 0 },

  /* ── LESSON 8: Density ──────────────────────────────────────────────────────── */
  { deck: 8, q: "Density is…", opts: ["how heavy an object is", "how much mass is packed into a certain volume", "how big an object is", "how fast the particles move"], ans: 1 },
  { deck: 8, q: "The formula for density is…", opts: ["D = m × V", "D = m ÷ V", "D = V ÷ m", "D = m + V"], ans: 1 },
  { deck: 8, q: "A stone has a mass of 54 g and a volume of 20 cm³. Its density is…", opts: ["2.7 g/cm³", "34 g/cm³", "1080 g/cm³", "0.37 g/cm³"], ans: 0 },
  { deck: 8, q: "An object with a density of 0.5 g/cm³ is put in water. It will…", opts: ["sink", "float", "dissolve", "expand"], ans: 1 },
  { deck: 8, q: "1 cm³ is the same volume as…", opts: ["1 L", "1 mL", "10 mL", "100 mL"], ans: 1 },
  { deck: 8, q: "A block 5 cm long, 2 cm wide and 2 cm high has a volume of…", opts: ["9 cm³", "20 cm³", "10 cm³", "14 cm³"], ans: 1 },
  { deck: 8, q: "A heavy log floats but a small pebble sinks because…", opts: ["the log is lighter", "wood is less dense than water and stone is more dense", "the pebble is smaller", "water pushes harder on logs"], ans: 1 },
  { deck: 8, q: "A lead cube and an aluminium cube are the same size, but the lead is far heavier. Lead must have…", opts: ["heavier particles", "bigger particles", "more empty space", "no attraction between particles"], ans: 0 },
  { deck: 8, q: "Steam is far less dense than liquid water because its particles are…", opts: ["smaller", "far apart", "lighter", "bigger"], ans: 1 },
  { deck: 8, q: "A 10 cm³ metal cube has a mass of 79 g. Iron is 7.9 g/cm³ and copper 8.9 g/cm³. The metal is…", opts: ["iron", "copper", "gold", "aluminium"], ans: 0 },
  { deck: 8, q: "Ice floats on water. This shows that ice is…", opts: ["more dense than water", "less dense than water", "heavier than water", "not made of water"], ans: 1 },
  { deck: 8, q: "The unit of density in this unit is…", opts: ["g", "cm³", "g/cm³", "mL"], ans: 2 },

  /* ── LESSON 9: Experiment 3 — Density by Displacement ───────────────────────── */
  { deck: 9, q: "Water being pushed out of the way when an object is put into it is…", opts: ["displacement", "diffusion", "density", "evaporation"], ans: 0 },
  { deck: 9, q: "The water rises from 50 mL to 62 mL when a rock is added. The rock's volume is…", opts: ["12 cm³", "62 cm³", "50 cm³", "112 cm³"], ans: 0 },
  { deck: 9, q: "The volume of an irregular object, like a rock, is found by…", opts: ["measuring it with a ruler", "displacement", "weighing it", "heating it"], ans: 1 },
  { deck: 9, q: "A 88.5 g sinker raises the water from 40 mL to 50 mL. Its density is…", opts: ["8.85 g/cm³", "1.77 g/cm³", "2.21 g/cm³", "885 g/cm³"], ans: 0 },
  { deck: 9, q: "Why lower each object in on a thread?", opts: ["So it floats", "So a dropped object doesn't crack the cylinder", "To measure its mass", "To keep it dry"], ans: 1 },
  { deck: 9, q: "An air bubble sticks to an object in the cylinder. The density you calculate will be…", opts: ["too big", "too small", "exactly right", "zero"], ans: 1 },
  { deck: 9, q: "How close a measurement is to the true value is its…", opts: ["accuracy", "conclusion", "density", "displacement"], ans: 0 },
  { deck: 9, q: "A conclusion should…", opts: ["answer the aim using data from the results", "list the equipment", "describe the method", "use “I” and “we”"], ans: 0 },
  { deck: 9, q: "A 34 g key raises the water from 50 mL to 54 mL. Its density is…", opts: ["8.5 g/cm³", "0.63 g/cm³", "34 g/cm³", "4 g/cm³"], ans: 0 },
  { deck: 9, q: "A cork floats, so to measure its volume by displacement you could…", opts: ["tie it to a sinker and subtract the sinker's volume", "weigh it", "melt it first", "use hot water"], ans: 0 },
];
