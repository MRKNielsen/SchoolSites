/* ============================================================
   Data Structures — Year 10 Algorithms Unit 4
   Spaced-retrieval question bank: 45 multiple-choice questions,
   five per lesson (1–9), tagged by the deck they come from.
   Format: { deck: N, q: "question text", opts: ["A","B","C","D"], ans: 0-indexed }
   Used by assets/js/quiz.js on any slide marked
   class="slide quiz-slide" data-quiz-before="N" (Lesson 10).
   Every answer is the booklet's own: check a question against its
   lesson before changing it.
   ============================================================ */
window.RETRIEVAL_QUESTIONS = [

  /* ── LESSON 1 ── */
  { deck: 1, q: "sols = [10, 20, 30, 40, 50]. What is sols[1:3]?", opts: ["[10, 20, 30]", "[20, 30]", "[20, 30, 40]", "[10, 20]"], ans: 1 },
  { deck: 1, q: "What does sols[3:] give for sols = [10, 20, 30, 40, 50]?", opts: ["[40, 50]", "[30, 40, 50]", "[10, 20, 30]", "40"], ans: 0 },
  { deck: 1, q: "In grid[r][c], which index comes first?", opts: ["The column", "Whichever is smaller", "It doesn't matter", "The row"], ans: 3 },
  { deck: 1, q: "What is a nested list?", opts: ["A list sorted in order", "A list with no elements", "A list whose elements are themselves lists", "A list of strings"], ans: 2 },
  { deck: 1, q: "Why does counting every cell of a grid need two loops?", opts: ["Python needs two loops for any list", "One for the rows, one for the cells in each row", "To count each cell twice", "One loop is for printing"], ans: 1 },

  /* ── LESSON 2 ── */
  { deck: 2, q: "stock = {\"water\": 40}. What does stock[\"water\"] give?", opts: ["40", "\"water\"", "An error", "[40]"], ans: 0 },
  { deck: 2, q: "What happens with stock[\"fuel\"] if there is no fuel key?", opts: ["It gives 0", "It adds fuel", "It gives None", "KeyError"], ans: 3 },
  { deck: 2, q: "What does for item in stock: give you each time round?", opts: ["Each value", "Each pair as a list", "Each key", "The length"], ans: 2 },
  { deck: 2, q: "Which fits a dictionary best?", opts: ["Hourly temperatures in order", "The price of each spare part, found by name", "The order rovers left", "The last 24 readings"], ans: 1 },
  { deck: 2, q: "stock[\"filters\"] = 6 when there's no filters key…", opts: ["adds a new pair", "causes a KeyError", "does nothing", "replaces the whole dictionary"], ans: 0 },

  /* ── LESSON 3 ── */
  { deck: 3, q: "What does a set never contain?", opts: ["Strings", "Numbers", "More than ten items", "Repeated items"], ans: 3 },
  { deck: 3, q: "A = {1, 2, 3}, B = {2, 3, 4}. What is A & B?", opts: ["{1, 2, 3, 4}", "{1}", "{2, 3}", "{4}"], ans: 2 },
  { deck: 3, q: "A = {1, 2, 3}, B = {2, 3, 4}. What is A - B?", opts: ["{4}", "{1}", "{2, 3}", "{1, 4}"], ans: 1 },
  { deck: 3, q: "Which operation gives everything in either set?", opts: ["Union |", "Intersection &", "Difference -", "Membership in"], ans: 0 },
  { deck: 3, q: "Why does pilots[0] fail for a set?", opts: ["The set is empty", "Sets start at index 1", "Names can't be indexed", "A set has no order, so no indexes"], ans: 3 },

  /* ── LESSON 4 ── */
  { deck: 4, q: "An abstract data type describes a structure by…", opts: ["the code inside it", "how much memory it uses", "the operations it offers", "the language it is written in"], ans: 2 },
  { deck: 4, q: "“A stack kept in a Python list” is…", opts: ["a specification", "an implementation", "an operation", "an abstraction"], ans: 1 },
  { deck: 4, q: "Which ADT fits “has this crew member had a check-up?”", opts: ["Set", "Stack", "Queue", "List"], ans: 0 },
  { deck: 4, q: "Which ADT fits messages read in the order they arrived?", opts: ["Stack", "Set", "Dictionary", "Queue"], ans: 3 },
  { deck: 4, q: "Why hide how an ADT is built?", opts: ["It runs faster", "Nobody can use it then", "It can be rebuilt without changing the code that uses it", "It saves typing"], ans: 2 },

  /* ── LESSON 5 ── */
  { deck: 5, q: "LIFO stands for…", opts: ["last in, final out", "last in, first out", "list in, first out", "first in, last out of order"], ans: 1 },
  { deck: 5, q: "Push 4, push 7, pop. What was popped?", opts: ["7", "4", "11", "Nothing"], ans: 0 },
  { deck: 5, q: "What does peek do?", opts: ["Removes the top item", "Adds an item", "Empties the stack", "Returns the top item without removing it"], ans: 3 },
  { deck: 5, q: "Do the brackets in ())( match?", opts: ["Yes", "No: the stack ends with two items", "No: a pop on an empty stack", "Yes, after sorting"], ans: 2 },
  { deck: 5, q: "Pushing \"one\", \"small\", \"step\" then popping all prints…", opts: ["one, small, step", "step, small, one", "small, step, one", "step, one, small"], ans: 1 },

  /* ── LESSON 6 ── */
  { deck: 6, q: "FIFO stands for…", opts: ["first in, first out", "fast in, fast out", "first in, final out", "full in, full out"], ans: 0 },
  { deck: 6, q: "Enqueue R1, enqueue R2, dequeue. What was dequeued?", opts: ["R2", "Both", "Nothing", "R1"], ans: 3 },
  { deck: 6, q: "Why is a queue fair for the airlock?", opts: ["It is faster than a stack", "The newest request goes first", "Whoever asked first is served first", "It never empties"], ans: 2 },
  { deck: 6, q: "Which is a stack, not a queue?", opts: ["Rovers waiting at one charger", "The back button in a browser", "Messages from Earth", "Print jobs"], ans: 1 },
  { deck: 6, q: "Where does an enqueued item join?", opts: ["The back", "The front", "The middle", "The top"], ans: 0 },

  /* ── LESSON 7 ── */
  { deck: 7, q: "What is a class?", opts: ["One object", "A kind of loop", "A list of methods only", "A blueprint for a type of object"], ans: 3 },
  { deck: 7, q: "What does __init__ do?", opts: ["Deletes an object", "Prints the object", "Sets up a new object's attributes when it is made", "Runs every method"], ans: 2 },
  { deck: 7, q: "In a method, self means…", opts: ["the class itself", "the object the method was called on", "the first parameter you pass", "the whole program"], ans: 1 },
  { deck: 7, q: "battery is an attribute. drive is…", opts: ["a method", "an attribute", "a class", "an instance"], ans: 0 },
  { deck: 7, q: "r1 = Rover(\"Dusty\") makes…", opts: ["a new class", "a method", "a copy of every rover", "an instance of Rover"], ans: 3 },

  /* ── LESSON 8 ── */
  { deck: 8, q: "In a Markov chain, the next word depends on…", opts: ["every word so far", "the whole corpus at once", "only the current word", "nothing: it is random"], ans: 2 },
  { deck: 8, q: "What is a corpus?", opts: ["The output it writes", "The text a model learns from", "The first word", "A kind of dictionary key"], ans: 1 },
  { deck: 8, q: "In the next-word table, each key is…", opts: ["a word, and its value the words that followed it", "a number, and its value a word", "a sentence", "the last word only"], ans: 0 },
  { deck: 8, q: "\"the\" was followed by rover, dome, rover. The chance of \"rover\" next is…", opts: ["1 in 3", "1 in 2", "3 in 3", "2 in 3"], ans: 3 },
  { deck: 8, q: "Why does the loop stop at len(words) - 1?", opts: ["To skip the first word", "To save time", "The last word has no word after it", "Python can't reach the end"], ans: 2 },

  /* ── LESSON 9 ── */
  { deck: 9, q: "What does random.choice(list) do?", opts: ["Picks the first item", "Picks one item, each equally likely", "Sorts the list", "Picks the most common item"], ans: 1 },
  { deck: 9, q: "What is a dead end in a Markov generator?", opts: ["A word with no next words", "The seed word", "A word that appears twice", "The longest word"], ans: 0 },
  { deck: 9, q: "Can a Markov generator write a word that wasn't in its corpus?", opts: ["Yes, often", "Only long words", "Only with a seed word", "No"], ans: 3 },
  { deck: 9, q: "What does break do inside a loop?", opts: ["Restarts the loop", "Skips one line", "Leaves the loop early", "Stops the whole program"], ans: 2 },
  { deck: 9, q: "How is a chatbot like a Markov generator?", opts: ["Both understand what they write", "Both write by predicting the next word", "Both use only one word of context", "Both learn from one small text"], ans: 1 }
];
