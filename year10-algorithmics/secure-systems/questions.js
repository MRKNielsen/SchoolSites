/* ============================================================
   Secure Systems — Year 10 Algorithms Unit 1
   Spaced-retrieval question bank: 40 multiple-choice questions,
   five per lesson (1–8), tagged by the deck they come from.
   Format: { deck: N, q: "question text", opts: ["A","B","C","D"], ans: 0-indexed }
   Used by assets/js/quiz.js on any slide marked
   class="slide quiz-slide" data-quiz-before="N".
   Every answer is the booklet's own: check a question against its
   lesson's Part B/D before changing it.
   ============================================================ */
window.RETRIEVAL_QUESTIONS = [

  /* ── LESSON 1: What is computer science? ──────────────────────── */
  { deck: 1, q: "Which of these is information, not just data?", opts: ["21.4", "05:58, 06:01, 06:03", "Dome 2", "Oxygen in Dome 2 is 21.4%, which is normal"], ans: 3 },
  { deck: 1, q: "A record has no name, but says “the only crew member born in Perth who works nights”. Is it personal information?", opts: ["No — there is no name", "Yes — the person is reasonably identifiable", "Only if it is written down", "Only if it is sensitive"], ans: 1 },
  { deck: 1, q: "Which of these is sensitive information under Australian privacy law?", opts: ["A crew member's favourite food", "A crew member's shift times", "A crew member's medical records", "A crew member's job title"], ans: 2 },
  { deck: 1, q: "A forged order to vent the airlock arrives. Which property has been broken?", opts: ["Integrity", "Confidentiality", "Availability", "None of them"], ans: 0 },
  { deck: 1, q: "The oxygen readings can't be loaded during a dust storm. Which property has been broken?", opts: ["Confidentiality", "Integrity", "Authenticity", "Availability"], ans: 3 },

  /* ── LESSON 2: Secret messages ────────────────────────────────── */
  { deck: 2, q: "What is ciphertext?", opts: ["The key", "The original message", "The scrambled message", "The method used to scramble"], ans: 2 },
  { deck: 2, q: "Encrypt DOME with a Caesar cipher, key 3.", opts: ["GRPH", "ALJB", "EPNF", "DOME"], ans: 0 },
  { deck: 2, q: "Decrypt VWRUP. The key is 3.", opts: ["YZUXS", "TUPSN", "SWORM", "STORM"], ans: 3 },
  { deck: 2, q: "With a Caesar cipher and key 3, what does X become?", opts: ["U", "Z", "C", "A"], ans: 3 },
  { deck: 2, q: "For a cipher to keep a message secret, what must stay secret?", opts: ["The method", "The key", "The plaintext alphabet", "The length of the message"], ans: 1 },

  /* ── LESSON 3: Breaking codes ─────────────────────────────────── */
  { deck: 3, q: "How many keys does a Caesar cipher have (not counting a shift of 0)?", opts: ["3", "13", "25", "26 × 26"], ans: 2 },
  { deck: 3, q: "What is the most common letter in English text?", opts: ["A", "T", "S", "E"], ans: 3 },
  { deck: 3, q: "Frequency analysis works on a Caesar cipher because…", opts: ["every E becomes the same letter", "the key is always 3", "spaces are removed", "the message is short"], ans: 0 },
  { deck: 3, q: "Encrypt AIR with the Vigenère keyword BAD (A = 0).", opts: ["BJS", "AIR", "BIU", "CJU"], ans: 2 },
  { deck: 3, q: "Why does a Vigenère cipher resist simple frequency analysis?", opts: ["It has only one key", "The same letter can become different letters", "It removes the vowels", "It uses numbers instead of letters"], ans: 1 },

  /* ── LESSON 4: Passwords and hashing ──────────────────────────── */
  { deck: 4, q: "How many four-digit PINs are there?", opts: ["40", "9999", "4 × 10", "10 000"], ans: 3 },
  { deck: 4, q: "A password is L characters long, each from N possible characters. How many passwords are possible?", opts: ["N × L", "N + L", "Lᴺ (L to the power N)", "Nᴸ (N to the power L)"], ans: 3 },
  { deck: 4, q: "A dictionary attack…", opts: ["tries common passwords and real words first", "tries every password in order", "reads the hashes backwards", "guesses the user's name"], ans: 0 },
  { deck: 4, q: "Why does a system store the hash of your password instead of the password?", opts: ["Hashes are shorter to type", "A stolen hash can't be turned back into the password", "Hashes never repeat", "It makes logging in faster"], ans: 1 },
  { deck: 4, q: "What is the Kepler hash of DOME? (A = 1 … Z = 26, add, keep the last two digits)", opts: ["37", "73", "41", "15"], ans: 0 },

  /* ── LESSON 5: Sharing secrets without meeting ────────────────── */
  { deck: 5, q: "Earth sends a secret to Kepler. Which key does Earth lock it with?", opts: ["Earth's private key", "Kepler's private key", "Kepler's public key", "Earth's public key"], ans: 2 },
  { deck: 5, q: "Mission Control signs an order. Which key does it sign with?", opts: ["Mission Control's private key", "Mission Control's public key", "Kepler's public key", "A shared Caesar key"], ans: 0 },
  { deck: 5, q: "In the padlock model, what plays the part of the public key?", opts: ["The key that opens the padlock", "The box", "The open padlock", "The message"], ans: 2 },
  { deck: 5, q: "What is the key-sharing problem?", opts: ["Keys are too long to remember", "Losing the private key", "Two people choosing the same password", "Getting a secret key to the other end without anyone overhearing it"], ans: 3 },
  { deck: 5, q: "A valid digital signature shows that a message…", opts: ["is secret", "arrived quickly", "was encrypted twice", "came from the sender and hasn't been changed"], ans: 3 },

  /* ── LESSON 6: How data moves ─────────────────────────────────── */
  { deck: 6, q: "Why does each packet carry a sequence number?", opts: ["To choose its route", "So the message can be put back in order", "To encrypt it", "To show who sent it"], ans: 1 },
  { deck: 6, q: "A fingerprint scan at the airlock is an example of…", opts: ["authorisation", "authentication", "encryption", "access control"], ans: 1 },
  { deck: 6, q: "The doctor can open medical records but the cook can't. This is…", opts: ["authentication", "multi-factor authentication", "authorisation", "hashing"], ans: 2 },
  { deck: 6, q: "Which pair is real multi-factor authentication?", opts: ["A password and a PIN", "Two passwords", "A password and a code sent to your phone", "A PIN and your date of birth"], ans: 2 },
  { deck: 6, q: "Packets OPEN, VEN and T 3 can arrive…", opts: ["only in order", "in any order, by different routes", "only all together", "only if encrypted"], ans: 1 },

  /* ── LESSON 7: Threat modelling the outpost ───────────────────── */
  { deck: 7, q: "“Orders aren't signed, so anyone can claim to be Mission Control.” This is a…", opts: ["vulnerability", "control", "asset", "threat"], ans: 0 },
  { deck: 7, q: "Risk combines…", opts: ["cost and time", "speed and security", "threats and assets", "likelihood and impact"], ans: 3 },
  { deck: 7, q: "A threat is likely and its impact would be high. Its risk is…", opts: ["low", "medium", "it can't be rated", "high"], ans: 3 },
  { deck: 7, q: "A software update is tampered with at the relay satellite. This is a weakness in the…", opts: ["key space", "supply chain", "access-control table", "packet header"], ans: 1 },
  { deck: 7, q: "Which control stops a tampered update being installed?", opts: ["Longer passwords", "Checking the update's digital signature before installing", "Sending it in more packets", "A backup radio link"], ans: 1 },

  /* ── LESSON 8: Privacy and your digital footprint ─────────────── */
  { deck: 8, q: "Which Australian Privacy Principle says collect only what you need for your purpose?", opts: ["APP 3", "APP 5", "APP 11", "APP 12"], ans: 0 },
  { deck: 8, q: "A fitness app uses your sleep data to show mattress ads. Which APP does it break?", opts: ["APP 12 (access)", "APP 11 (security)", "APP 6 (use and disclosure)", "None — it's allowed"], ans: 2 },
  { deck: 8, q: "Which is a passive trace in your digital footprint?", opts: ["A photo you post", "A comment you write", "Your location history", "A video you upload"], ans: 2 },
  { deck: 8, q: "An app keeps your data forever, even after you leave. Which APP is that about?", opts: ["APP 3 (collection)", "APP 11 (security)", "APP 5 (notification)", "APP 12 (access)"], ans: 1 },
  { deck: 8, q: "De-identification means…", opts: ["deleting all the data", "encrypting the data", "asking for consent", "removing or changing details so a person can't be identified"], ans: 3 }
];
