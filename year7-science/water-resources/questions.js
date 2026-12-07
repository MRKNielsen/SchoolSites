/* ============================================================
   Water Cycle and Resources — Year 7 Spaced Retrieval Question Bank
   Format: { deck: N, q: "question text", opts: ["A","B","C","D"], ans: 0-indexed-int }
   Deck 0 is Lesson 1's warm-up on what students bring to the unit:
   changes of state from the Particle Model and water ideas from primary
   school. Lesson 2 draws 3 questions from Lesson 1 and 2 from the
   warm-up; later decks exclude it with data-quiz-exclude="0" and draw
   3 from the lesson before and 2 from older lessons (data-quiz-recent="3").
   Deck numbers are the 2027 lessons; content follows the Lesson Booklet
   and the Experiment Booklet.
   ============================================================ */
window.RETRIEVAL_QUESTIONS = [

  /* ── LESSON 1 WARM-UP: from the Particle Model and primary school ─────── */
  { deck: 0, q: "A liquid turning into a gas is called…", opts: ["condensation", "evaporation", "freezing", "melting"], ans: 1 },
  { deck: 0, q: "A gas turning back into a liquid is called…", opts: ["evaporation", "melting", "condensation", "sublimation"], ans: 2 },
  { deck: 0, q: "Water in the gas state is called…", opts: ["steam only", "water vapour", "air", "cloud"], ans: 1 },
  { deck: 0, q: "Wet washing dries fastest on a day that is…", opts: ["cold and still", "warm and windy", "cold and windy", "warm and still"], ans: 1 },
  { deck: 0, q: "Drops form on a cold can from the fridge because…", opts: ["water leaks through the can", "water vapour in the air cools and condenses on it", "the can is melting", "the drink evaporates"], ans: 1 },
  { deck: 0, q: "When water evaporates, its particles…", opts: ["get bigger", "escape from the surface and spread far apart", "turn into air particles", "stop moving"], ans: 1 },
  { deck: 0, q: "Evaporation happens…", opts: ["only at 100 °C", "only in the sea", "at the surface of a liquid, at any temperature", "only when it rains"], ans: 2 },
  { deck: 0, q: "Rain, hail and snow all fall from…", opts: ["the Sun", "clouds", "mountains", "the sea"], ans: 1 },
  { deck: 0, q: "Melting ice and freezing water are…", opts: ["chemical changes", "physical changes", "not changes at all", "only possible in a lab"], ans: 1 },
  { deck: 0, q: "Water freezes at…", opts: ["100 °C", "0 °C", "−39 °C", "37 °C"], ans: 1 },
  { deck: 0, q: "Clouds are made of…", opts: ["water vapour you can't see", "tiny drops of liquid water or ice", "smoke", "air only"], ans: 1 },
  { deck: 0, q: "A puddle disappears on a sunny day mainly because the water…", opts: ["soaks into the air", "evaporates", "condenses", "freezes"], ans: 1 },

  /* ── LESSON 1: What is the Water Cycle? ──────────────────────────── */
  { deck: 1, q: "What drives the water cycle?", opts: ["The Moon", "The Sun", "The wind", "The oceans"], ans: 1 },
  { deck: 1, q: "Plants releasing water vapour through their leaves is…", opts: ["precipitation", "transpiration", "infiltration", "condensation"], ans: 1 },
  { deck: 1, q: "Water vapour cooling and turning into droplets in clouds is…", opts: ["evaporation", "condensation", "collection", "transpiration"], ans: 1 },
  { deck: 1, q: "Water falling from clouds as rain, hail or snow is…", opts: ["precipitation", "evaporation", "infiltration", "condensation"], ans: 0 },
  { deck: 1, q: "Rain soaking into the ground to become groundwater is…", opts: ["collection", "infiltration", "transpiration", "evaporation"], ans: 1 },
  { deck: 1, q: "Which process needs energy from the Sun?", opts: ["Condensation", "Evaporation", "Precipitation", "Infiltration"], ans: 1 },
  { deck: 1, q: "About how much of Earth's water is salty sea water?", opts: ["3%", "50%", "97%", "100%"], ans: 2 },
  { deck: 1, q: "Most of Earth's fresh water is…", opts: ["in rivers", "frozen in ice sheets", "in the air", "in dams"], ans: 1 },
  { deck: 1, q: "If all Earth's water were a 10-litre bucket, the fresh water would be about…", opts: ["0.3 litres", "3 litres", "5 litres", "9.7 litres"], ans: 0 },
  { deck: 1, q: "Water is a renewable resource because…", opts: ["it never evaporates", "the water cycle keeps renewing it", "we can make more in factories", "there is so much salt water"], ans: 1 },
  { deck: 1, q: "In condensation, the change of state is…", opts: ["liquid to gas", "gas to liquid", "solid to liquid", "liquid to solid"], ans: 1 },
  { deck: 1, q: "Rain running off the land into rivers and the sea is…", opts: ["collection", "transpiration", "condensation", "evaporation"], ans: 0 },

  /* ── LESSON 2: Experiment 1 — Water Cycle in a Bag ───────────────── */
  { deck: 2, q: "A model is…", opts: ["an exact copy of something real", "a simpler version of something real, used to explain it", "always made of plastic", "a type of experiment that gives numbers"], ans: 1 },
  { deck: 2, q: "Something a model leaves out or shows wrongly is a…", opts: ["strength", "limitation", "variable", "conclusion"], ans: 1 },
  { deck: 2, q: "Droplets forming on the top of the sunny bag show…", opts: ["evaporation and condensation", "infiltration", "transpiration", "freezing"], ans: 0 },
  { deck: 2, q: "Drops running down the sides of the bag stand for…", opts: ["clouds", "rain (precipitation)", "the Sun", "groundwater"], ans: 1 },
  { deck: 2, q: "The bag in the dark cupboard had far fewer droplets because…", opts: ["it had less water", "it got very little energy to evaporate the water", "its bag leaked", "cupboards are dry"], ans: 1 },
  { deck: 2, q: "The droplets at the top of a bag of blue water are clear because…", opts: ["the colouring evaporates first", "only the water evaporates; the colouring stays behind", "the plastic removes the colour", "light bleaches them"], ans: 1 },
  { deck: 2, q: "The water at the bottom of the sealed bag hardly changed all week because…", opts: ["nothing evaporated", "the water went round and round in a cycle", "the bag was too small", "the colouring stopped it"], ans: 1 },
  { deck: 2, q: "Which is the most precise observation?", opts: ["The bag looked wet.", "There was some water.", "Small clear droplets covered the top third of the bag.", "It was nice."], ans: 2 },
  { deck: 2, q: "To make observations over several days comparable, you should…", opts: ["observe at a different time each day", "observe at about the same time, from the same position", "only observe when it is sunny", "observe once"], ans: 1 },
  { deck: 2, q: "One limitation of the bag model is that it…", opts: ["shows evaporation", "has no land, plants or groundwater", "uses real water", "is driven by the Sun"], ans: 1 },

  /* ── LESSON 3: Resources ─────────────────────────────────────────── */
  { deck: 3, q: "A resource is…", opts: ["anything made in a factory", "something from the natural world that people use", "only something that is mined", "a type of fuel"], ans: 1 },
  { deck: 3, q: "A resource that nature replaces within a human lifetime is…", opts: ["non-renewable", "renewable", "a fossil fuel", "an ore"], ans: 1 },
  { deck: 3, q: "Coal, oil and natural gas are…", opts: ["renewable resources", "fossil fuels", "ores", "metals"], ans: 1 },
  { deck: 3, q: "A rock with enough metal in it to be worth mining is…", opts: ["an ore", "a fossil", "a fuel", "a crystal"], ans: 0 },
  { deck: 3, q: "Getting a resource out of the ground is called…", opts: ["extraction", "recycling", "conservation", "evaporation"], ans: 0 },
  { deck: 3, q: "Which resource is non-renewable?", opts: ["Wind", "Cotton", "Iron ore", "Sunlight"], ans: 2 },
  { deck: 3, q: "Fish are renewable, but a fish population can collapse if…", opts: ["the water is too cold", "they are caught faster than they breed", "people stop eating fish", "the sea is too salty"], ans: 1 },
  { deck: 3, q: "To get a metal from its ore, the ore is mined, then…", opts: ["painted", "crushed and processed to separate the metal", "melted with ice", "left in the sun"], ans: 1 },
  { deck: 3, q: "Which is a RISK of opening a mine?", opts: ["Jobs for the town", "Money from selling the resource", "Cleared land and lost habitat", "Materials for phones"], ans: 2 },
  { deck: 3, q: "Before a mine opens, whose interests should be weighed?", opts: ["Only the mining company's", "Only the government's", "Everyone affected, including the Traditional Owners", "Only people who buy the metal"], ans: 2 },

  /* ── LESSON 4: Renewability and Sustainability ───────────────────── */
  { deck: 4, q: "Using a resource in a way that leaves enough for people in the future is…", opts: ["extraction", "sustainable", "non-renewable", "a fossil fuel"], ans: 1 },
  { deck: 4, q: "Turning off the tap while brushing your teeth is an example of…", opts: ["reduce", "reuse", "recycle", "substitute"], ans: 0 },
  { deck: 4, q: "Using a glass jar to store pencils is an example of…", opts: ["reduce", "reuse", "recycle", "substitute"], ans: 1 },
  { deck: 4, q: "Using rainwater to flush the toilet instead of drinking water is an example of…", opts: ["reduce", "reuse", "recycle", "substitute"], ans: 3 },
  { deck: 4, q: "Breaking a material down and making it into something new is…", opts: ["reducing", "reusing", "recycling", "substituting"], ans: 2 },
  { deck: 4, q: "Using a renewable resource sustainably means using it…", opts: ["as fast as possible", "no faster than it is replaced", "only in winter", "never"], ans: 1 },
  { deck: 4, q: "During the Millennium Drought, Melbourne's dams fell to about…", opts: ["a quarter full", "half full", "completely empty", "overflowing"], ans: 0 },
  { deck: 4, q: "A desalination plant…", opts: ["makes rain", "takes the salt out of sea water", "stores rainwater", "cleans air"], ans: 1 },
  { deck: 4, q: "Why is reducing better than recycling?", opts: ["Recycling is illegal", "Reducing avoids using the resource and energy in the first place", "Recycling makes more rubbish", "Reducing is more expensive"], ans: 1 },
  { deck: 4, q: "Burning coal for electricity is not sustainable because coal is…", opts: ["renewable and clean", "non-renewable, and burning it releases greenhouse gases", "too heavy", "found only in Victoria"], ans: 1 },

  /* ── LESSON 5: Energy and Renewable Energy ───────────────────────── */
  { deck: 5, q: "A machine that turns the spinning of a turbine into electricity is a…", opts: ["generator", "battery", "solar panel", "boiler"], ans: 0 },
  { deck: 5, q: "In a coal power station, the steam…", opts: ["is sold as electricity", "spins a turbine", "cools the coal", "makes clouds for rain"], ans: 1 },
  { deck: 5, q: "Put these in order: generator, steam, burning coal, turbine.", opts: ["burning coal → steam → turbine → generator", "turbine → steam → burning coal → generator", "generator → turbine → steam → burning coal", "steam → burning coal → generator → turbine"], ans: 0 },
  { deck: 5, q: "Which source needs no turbine at all?", opts: ["Wind", "Hydro", "Solar panels", "Coal"], ans: 2 },
  { deck: 5, q: "Carbon dioxide from burning coal is a…", opts: ["renewable resource", "greenhouse gas", "type of ore", "kind of water vapour"], ans: 1 },
  { deck: 5, q: "How dependably a source can make electricity whenever it is needed is its…", opts: ["power", "reliability", "renewability", "efficiency"], ans: 1 },
  { deck: 5, q: "Which is a renewable source of electricity?", opts: ["Brown coal", "Natural gas", "Wind", "Oil"], ans: 2 },
  { deck: 5, q: "Solar power systems often have a battery because…", opts: ["panels need charging", "the Sun doesn't shine at night", "batteries make electricity", "it is the law"], ans: 1 },
  { deck: 5, q: "In a hydro power station, what spins the turbine?", opts: ["Steam", "Falling water", "Burning gas", "Sunlight"], ans: 1 },
  { deck: 5, q: "A drawback of wind power is that…", opts: ["it releases greenhouse gases", "it uses up the wind", "it makes no electricity when the wind isn't blowing", "it is non-renewable"], ans: 2 },

  /* ── LESSON 6: Experiment 2 — Household Energy Audit ─────────────── */
  { deck: 6, q: "Energy (kWh) is calculated as…", opts: ["power (kW) + time (h)", "power (kW) × time (h)", "power (kW) ÷ time (h)", "time (h) ÷ power (kW)"], ans: 1 },
  { deck: 6, q: "1 kW is the same as…", opts: ["10 W", "100 W", "1000 W", "1 W"], ans: 2 },
  { deck: 6, q: "A 2000 W kettle used for 15 minutes a day uses…", opts: ["0.5 kWh", "30 kWh", "2 kWh", "0.25 kWh"], ans: 0 },
  { deck: 6, q: "A 120 W television on for 4 hours uses…", opts: ["480 kWh", "0.48 kWh", "30 kWh", "4.8 kWh"], ans: 1 },
  { deck: 6, q: "More stars on an energy rating label means the appliance…", opts: ["uses more energy", "uses less energy than others of its size", "is bigger", "is cheaper to buy"], ans: 1 },
  { deck: 6, q: "Which source of energy advice is most reliable?", opts: ["An advertisement for a heater", "A friend's opinion", "A government site that tests every appliance the same way", "A comment on social media"], ans: 2 },
  { deck: 6, q: "Energy use goes up in winter. What actually uses the extra energy?", opts: ["The cold weather itself", "Heaters, dryers and lights", "The sun", "The walls of the house"], ans: 1 },
  { deck: 6, q: "Before auditing a home you must…", opts: ["unplug every appliance", "get permission from the adults who live there", "write down the family's names and bills", "open each appliance"], ans: 1 },
  { deck: 6, q: "Ceiling insulation saves energy because it…", opts: ["makes electricity", "keeps heat in during winter and out in summer", "lets more sun in", "uses less water"], ans: 1 },
  { deck: 6, q: "Fridge A uses 450 kWh a year and Fridge B uses 300 kWh. Fridge B saves…", opts: ["150 kWh a year", "750 kWh a year", "300 kWh a year", "1.5 kWh a year"], ans: 0 },
];
