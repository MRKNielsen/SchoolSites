/* ============================================================
   Thinking Machines — Year 10 Algorithms Unit 2
   Spaced-retrieval question bank: 40 multiple-choice questions,
   five per lesson (1–8), tagged by the deck they come from.
   Format: { deck: N, q: "question text", opts: ["A","B","C","D"], ans: 0-indexed }
   Used by assets/js/quiz.js on any slide marked
   class="slide quiz-slide" data-quiz-before="N". Every answer is the
   booklet's own: check a question against its lesson before changing it.
   ============================================================ */
window.RETRIEVAL_QUESTIONS = [

  /* ── LESSON 1 ── */
  { deck: 1, q: "Who published the first program, for the Analytical Engine?", opts: ["Charles Babbage", "Ada Lovelace", "Alan Turing", "John Atanasoff"], ans: 1 },
  { deck: 1, q: "What does “digital” mean?", opts: ["Made of separate on-off steps", "Made of gears", "Very fast", "Connected to the internet"], ans: 0 },
  { deck: 1, q: "Why do computers use binary rather than ten digits?", opts: ["Binary numbers are shorter", "Ten digits would need more gears", "Turing proved binary is faster", "Telling on from off is reliable even when the voltage wobbles"], ans: 3 },
  { deck: 1, q: "What replaced vacuum tubes as computers' switches?", opts: ["The punched card", "The integrated chip's gears", "The transistor", "The universal machine"], ans: 2 },
  { deck: 1, q: "What was Turing's “universal machine”?", opts: ["The first electronic computer", "One machine that can do any other machine's job, given the right rules", "A machine built from transistors", "A calculator for every country"], ans: 1 },

  /* ── LESSON 2 ── */
  { deck: 2, q: "In the Turing test, a machine passes if…", opts: ["the judge can't reliably tell it from the person", "it answers every question correctly", "it says it is thinking", "it is faster than the person"], ans: 0 },
  { deck: 2, q: "What is the Chinese Room argument's main point?", opts: ["Machines can never give right answers", "Chinese is harder for computers than English", "A machine that passes the Turing test must understand", "Following rules to give right answers isn't the same as understanding"], ans: 3 },
  { deck: 2, q: "A chatbot states a made-up fact confidently. This is called…", opts: ["a Turing test", "training data", "a hallucination", "a cipher"], ans: 2 },
  { deck: 2, q: "Chatbots produce text by…", opts: ["looking up a dictionary", "predicting which words are likely to come next", "understanding the question", "copying a human typist"], ans: 1 },
  { deck: 2, q: "Before acting on KEPLER's report, the crew should…", opts: ["check the important facts against a trusted source", "trust it, because it sounds confident", "ask KEPLER whether it is sure", "delete the report"], ans: 0 },

  /* ── LESSON 3 ── */
  { deck: 3, q: "What is binary 1101 in denary?", opts: ["11", "1101", "15", "13"], ans: 3 },
  { deck: 3, q: "What is 37 in binary?", opts: ["110111", "100011", "100101", "37"], ans: 2 },
  { deck: 3, q: "What is the largest number one byte can hold?", opts: ["256", "255", "128", "8"], ans: 1 },
  { deck: 3, q: "How many different values can 5 bits hold?", opts: ["32", "5", "25", "31"], ans: 0 },
  { deck: 3, q: "How many bits are in a byte?", opts: ["2", "10", "16", "8"], ans: 3 },

  /* ── LESSON 4 ── */
  { deck: 4, q: "In ASCII, A is 65. What is C?", opts: ["66", "68", "67", "3"], ans: 2 },
  { deck: 4, q: "What does colour depth measure?", opts: ["How dark the image is", "The number of bits used for each pixel's colour", "The number of pixels", "The size of the screen"], ans: 1 },
  { deck: 4, q: "File size in bits = …", opts: ["width × height × colour depth", "width + height + colour depth", "width × height", "resolution ÷ 8"], ans: 0 },
  { deck: 4, q: "Why can Unicode store an emoji when ASCII can't?", opts: ["Emoji are images, not text", "ASCII is older than computers", "Unicode uses fewer bits", "ASCII only has codes for English characters"], ans: 3 },
  { deck: 4, q: "A 20 × 10 image uses 8-bit colour. How many bytes?", opts: ["1600", "28", "200", "160"], ans: 2 },

  /* ── LESSON 5 ── */
  { deck: 5, q: "A AND B is true when…", opts: ["at least one is true", "both A and B are true", "neither is true", "A is true"], ans: 1 },
  { deck: 5, q: "A OR B is false when…", opts: ["both A and B are false", "both are true", "only A is true", "only B is true"], ans: 0 },
  { deck: 5, q: "How many rows does a truth table with 3 inputs need?", opts: ["3", "6", "9", "8"], ans: 3 },
  { deck: 5, q: "NOT 1 = ?", opts: ["1", "2", "0", "true"], ans: 2 },
  { deck: 5, q: "The outer door opens if I AND P. When does it open?", opts: ["When either is true", "Only when both I and P are true", "Always", "Never"], ans: 1 },

  /* ── LESSON 6 ── */
  { deck: 6, q: "Which gate has a small circle on its output?", opts: ["NOT", "AND", "OR", "None of them"], ans: 0 },
  { deck: 6, q: "Simplify A OR 1.", opts: ["A", "0", "NOT A", "1"], ans: 3 },
  { deck: 6, q: "Simplify NOT (NOT D).", opts: ["NOT D", "0", "D", "1"], ans: 2 },
  { deck: 6, q: "In a circuit, inputs come in on the…", opts: ["right", "left", "top", "bottom"], ans: 1 },
  { deck: 6, q: "Q = (A OR B) AND (NOT C). A = 1, B = 0, C = 0. What is Q?", opts: ["1", "0", "2", "It can't be worked out"], ans: 0 },

  /* ── LESSON 7 ── */
  { deck: 7, q: "Which compression lets you rebuild the original exactly?", opts: ["Lossy", "Both", "Neither", "Lossless"], ans: 3 },
  { deck: 7, q: "Run-length encode OOOOOOOOXXOOOO.", opts: ["8O2X", "O8X2O4", "8O2X4O", "14O"], ans: 2 },
  { deck: 7, q: "Decode 3K2E1P.", opts: ["KEP", "KKKEEP", "3K2E1P", "KEEPPP"], ans: 1 },
  { deck: 7, q: "Which file is usually compressed lossy?", opts: ["A photo (JPEG)", "A ZIP of mission logs", "A PNG diagram", "A program's code"], ans: 0 },
  { deck: 7, q: "When does RLE make a file bigger?", opts: ["When the file is a photo", "When there are long runs", "Never", "When there are no long runs, like BWBWBW"], ans: 3 },

  /* ── LESSON 8 ── */
  { deck: 8, q: "Decrypt FUHZ with a Caesar cipher, key 3.", opts: ["IXKC", "FUHZ", "CREW", "DREW"], ans: 2 },
  { deck: 8, q: "What is 110010 in denary?", opts: ["40", "50", "52", "110"], ans: 1 },
  { deck: 8, q: "How many 6-digit passwords using only 0–9 are there?", opts: ["1 000 000", "60", "100 000", "999 999"], ans: 0 },
  { deck: 8, q: "Run-length encode AAAAAAABBBCCCCCCCC.", opts: ["7A8C", "A7B3C8", "18ABC", "7A3B8C"], ans: 3 },
  { deck: 8, q: "An app keeps location history forever after accounts are deleted. Which APP does it break?", opts: ["APP 3 (collection)", "APP 5 (notification)", "APP 11 (security)", "APP 12 (access)"], ans: 2 }
];
