/* ============================================================
   First Programs — Year 10 Algorithms Unit 3
   Spaced-retrieval question bank: 75 multiple-choice questions,
   five per lesson (1–15), tagged by the deck they come from.
   Format: { deck: N, q: "question text", opts: ["A","B","C","D"], ans: 0-indexed }
   Used by assets/js/quiz.js on any slide marked
   class="slide quiz-slide" data-quiz-before="N" (Lessons 9 and 16).
   Every answer is the booklet's own: check a question against its
   lesson before changing it.
   ============================================================ */
window.RETRIEVAL_QUESTIONS = [

  /* ── LESSON 1 ── */
  { deck: 1, q: "What is an algorithm?", opts: ["Any computer program", "A precise, ordered set of steps that solves a problem", "A diagram of a computer", "A list of rough ideas"], ans: 1 },
  { deck: 1, q: "Which flowchart shape asks a yes/no question?", opts: ["Diamond", "Rectangle", "Parallelogram", "Rounded box"], ans: 0 },
  { deck: 1, q: "Which flowchart shape shows input or output?", opts: ["Diamond", "Rectangle", "Circle", "Parallelogram"], ans: 3 },
  { deck: 1, q: "Why can't a computer follow “drive forward a bit”?", opts: ["Computers can't drive", "The sentence is too short", "“A bit” has no exact meaning", "It has no verb"], ans: 2 },
  { deck: 1, q: "In a correct flowchart, every path from Start…", opts: ["goes through every shape", "reaches Stop", "has a decision", "goes back up the page"], ans: 1 },

  /* ── LESSON 2 ── */
  { deck: 2, q: "What does print(3 + 4) show?", opts: ["7", "3 + 4", "\"3 + 4\"", "34"], ans: 0 },
  { deck: 2, q: "What does Python do with a line starting with #?", opts: ["Prints it", "Runs it twice", "Shows an error", "Skips it: it is a comment"], ans: 3 },
  { deck: 2, q: "print(\"Oxygen OK\" — which kind of error?", opts: ["NameError", "TypeError", "SyntaxError", "No error"], ans: 2 },
  { deck: 2, q: "prnt(\"hi\") gives which error?", opts: ["SyntaxError", "NameError", "TypeError", "No error"], ans: 1 },
  { deck: 2, q: "Where should you start reading an error message?", opts: ["The last line", "The first line", "The middle", "The line numbers only"], ans: 0 },

  /* ── LESSON 3 ── */
  { deck: 3, q: "What type is \"7\"?", opts: ["int", "float", "bool", "str"], ans: 3 },
  { deck: 3, q: "What is \"7\" + \"3\"?", opts: ["10", "\"10\"", "\"73\"", "An error"], ans: 2 },
  { deck: 3, q: "What does int(2.9) give?", opts: ["3", "2", "2.9", "An error"], ans: 1 },
  { deck: 3, q: "After battery = 87 then battery = 80, battery holds…", opts: ["80", "87", "167", "both 87 and 80"], ans: 0 },
  { deck: 3, q: "What type is 10 / 4?", opts: ["int", "str", "bool", "float"], ans: 3 },

  /* ── LESSON 4 ── */
  { deck: 4, q: "input() always gives back…", opts: ["an integer", "a float", "a string", "whatever type was typed"], ans: 2 },
  { deck: 4, q: "What is \"Mars\"[0]?", opts: ["\"a\"", "\"M\"", "\"s\"", "An error"], ans: 1 },
  { deck: 4, q: "What is len(\"Ava Chen\")?", opts: ["8", "7", "2", "6"], ans: 0 },
  { deck: 4, q: "name = \"Lee\". What does print(f\"Hi {name}\") show?", opts: ["Hi {name}", "Hi name", "f\"Hi Lee\"", "Hi Lee"], ans: 3 },
  { deck: 4, q: "What is \"mars\".upper()?", opts: ["\"Mars\"", "\"mars\"", "\"MARS\"", "4"], ans: 2 },

  /* ── LESSON 5 ── */
  { deck: 5, q: "Which operator asks “are these equal?”", opts: ["=", "==", "!=", "=>"], ans: 1 },
  { deck: 5, q: "With if / elif / else, which block runs?", opts: ["The first one whose condition is True", "Every one whose condition is True", "Always the last one", "The else block first"], ans: 0 },
  { deck: 5, q: "battery = 35. if battery < 20 … elif battery < 50 … else … Which branch runs?", opts: ["The if branch", "The else branch", "All three", "The elif branch"], ans: 3 },
  { deck: 5, q: "What two things must end an if line and start its block?", opts: ["A semicolon, then a space", "Brackets", "A colon, then an indent", "The word then"], ans: 2 },
  { deck: 5, q: "inner_closed and pressure_ok is True when…", opts: ["either is True", "both are True", "neither is True", "inner_closed is True"], ans: 1 },

  /* ── LESSON 6 ── */
  { deck: 6, q: "In pseudocode, x ← 5 means…", opts: ["x becomes 5", "x is less than 5", "x equals 5, a question", "x points to 5"], ans: 0 },
  { deck: 6, q: "In VCAA pseudocode, what shows which lines are inside a block?", opts: ["End If lines", "Curly brackets", "Line numbers", "Indenting"], ans: 3 },
  { deck: 6, q: "Pseudocode written as Python: = in a condition becomes…", opts: ["=", "←", "==", ":="], ans: 2 },
  { deck: 6, q: "Why write pseudocode before Python?", opts: ["Python can't run without it", "To get the logic right without worrying about Python's grammar", "It runs faster", "It is shorter than Python"], ans: 1 },
  { deck: 6, q: "Python's elif is written in pseudocode as…", opts: ["Else If", "Elif Do", "Otherwise", "If Not"], ans: 0 },

  /* ── LESSON 7 ── */
  { deck: 7, q: "When does a while loop check its condition?", opts: ["Only once, at the start", "After the loop ends", "Only at the end of each pass", "Before every pass"], ans: 3 },
  { deck: 7, q: "What causes an infinite loop?", opts: ["Too many lines in the loop", "Using a for loop", "Nothing in the loop changes what the condition depends on", "A missing print"], ans: 2 },
  { deck: 7, q: "n = 3; while n > 0: print(n); n = n - 1. How many numbers print?", opts: ["2", "3", "4", "It never stops"], ans: 1 },
  { deck: 7, q: "Which loop fits “repeat until the battery is low”?", opts: ["while", "for", "if", "elif"], ans: 0 },
  { deck: 7, q: "The three questions for every loop are start, change and…", opts: ["speed", "sum", "save", "stop"], ans: 3 },

  /* ── LESSON 8 ── */
  { deck: 8, q: "What numbers does range(5) give?", opts: ["1, 2, 3, 4, 5", "0, 1, 2, 3, 4, 5", "0, 1, 2, 3, 4", "5"], ans: 2 },
  { deck: 8, q: "What numbers does range(2, 7) give?", opts: ["2, 3, 4, 5, 6, 7", "2, 3, 4, 5, 6", "3, 4, 5, 6, 7", "2, 7"], ans: 1 },
  { deck: 8, q: "for ch in \"MARS\": runs how many times?", opts: ["4", "1", "3", "5"], ans: 0 },
  { deck: 8, q: "An accumulator is…", opts: ["the last value in a list", "a loop that never ends", "a kind of error", "a variable that builds up a result across a loop"], ans: 3 },
  { deck: 8, q: "In the Caesar code, % 26 makes sure…", opts: ["the letters are capitals", "the message is 26 letters", "Z wraps round to A", "the key is 26"], ans: 2 },

  /* ── LESSON 9 ── */
  { deck: 9, q: "A trace table has a column for…", opts: ["each line of code", "each variable, the condition and the output", "each test", "each error"], ans: 1 },
  { deck: 9, q: "A dry run is…", opts: ["running a program on paper", "running it with no input", "running it twice", "deleting the output"], ans: 0 },
  { deck: 9, q: "s = 1; while s < 20: s = s * 3. What is s at the end?", opts: ["9", "20", "18", "27"], ans: 3 },
  { deck: 9, q: "t = 0; for k in range(1, 4): t = t + k. What is t?", opts: ["10", "3", "6", "4"], ans: 2 },
  { deck: 9, q: "Why trace by hand?", opts: ["It is faster than running the code", "It shows every value at every step, so you see where it goes wrong", "The computer can't run loops", "It fixes the bug for you"], ans: 1 },

  /* ── LESSON 10 ── */
  { deck: 10, q: "A boundary value is…", opts: ["right on the edge where the behaviour should change", "the biggest possible number", "any value in the middle", "a value that crashes the program"], ans: 0 },
  { deck: 10, q: "When should you write the expected result?", opts: ["After running the test", "Only if the test fails", "Never: the computer decides", "Before running the test"], ans: 3 },
  { deck: 10, q: "At least 16 may use the gym. The code says age > 16. Which test finds the bug?", opts: ["30", "10", "16", "15"], ans: 2 },
  { deck: 10, q: "Speeds from 0 up to and including 3 are allowed. Which is invalid data?", opts: ["3", "\"fast\"", "0", "1.5"], ans: 1 },
  { deck: 10, q: "If expected and actual results differ…", opts: ["you have found a bug", "the test is wrong", "you should delete the test", "the program is finished"], ans: 0 },

  /* ── LESSON 11 ── */
  { deck: 11, q: "What is a parameter?", opts: ["The value passed in when calling", "The result a function gives back", "A comment inside a function", "A name a function uses for one of its inputs"], ans: 3 },
  { deck: 11, q: "What does a function with no return give back?", opts: ["0", "An error", "None", "Its last printed value"], ans: 2 },
  { deck: 11, q: "def area(w, h): return w * h. What is area(12, 8)?", opts: ["20", "96", "128", "An error"], ans: 1 },
  { deck: 11, q: "Which keyword starts a function definition?", opts: ["def", "function", "return", "call"], ans: 0 },
  { deck: 11, q: "When does the code inside a function run?", opts: ["As soon as it is defined", "Only once, at the start", "Never", "When the function is called"], ans: 3 },

  /* ── LESSON 12 ── */
  { deck: 12, q: "What is [-62, -55, -48][-1]?", opts: ["-62", "-55", "-48", "3"], ans: 2 },
  { deck: 12, q: "What does crew.append(\"Jo\") do?", opts: ["Adds \"Jo\" to the start", "Adds \"Jo\" to the end of the list", "Replaces the first element", "Joins \"Jo\" to every element"], ans: 1 },
  { deck: 12, q: "s = [4, 8, 15]. What is len(s)?", opts: ["3", "15", "27", "2"], ans: 0 },
  { deck: 12, q: "Why start biggest at the first reading, not 0?", opts: ["Python needs a list value", "0 is not a number", "It runs faster", "So it still works if every reading is negative"], ans: 3 },
  { deck: 12, q: "What does readings = [] make?", opts: ["A list holding 0", "An error", "An empty list", "A string"], ans: 2 },

  /* ── LESSON 13 ── */
  { deck: 13, q: "A program gives wrong answers but no error message. Which kind of error?", opts: ["Syntax", "Logic", "Runtime", "None"], ans: 1 },
  { deck: 13, q: "A program crashes part way through. Which kind of error?", opts: ["Runtime", "Syntax", "Logic", "None"], ans: 0 },
  { deck: 13, q: "count + 1 inside a loop leaves count at 0. Why?", opts: ["count is a string", "The loop never runs", "+ doesn't work on numbers", "The new value is never stored"], ans: 3 },
  { deck: 13, q: "Dividing by len([]) gives which error?", opts: ["NameError", "SyntaxError", "ZeroDivisionError", "TypeError"], ans: 2 },
  { deck: 13, q: "After fixing a bug, you should…", opts: ["delete the test that failed", "run all your tests again", "only rerun the failing test", "add a comment and stop"], ans: 1 },

  /* ── LESSON 14 ── */
  { deck: 14, q: "Which is a functional requirement?", opts: ["Print the site and battery after each move", "Messages are easy to read", "The code is tidy", "The rover is red"], ans: 0 },
  { deck: 14, q: "Which is a non-functional requirement?", opts: ["Return home when the battery is below 25", "Scan each site", "Print the battery", "Messages are short enough for a tired crew member"], ans: 3 },
  { deck: 14, q: "Who is the stakeholder in the rover project?", opts: ["The rover", "Python", "The mission commander", "The flowchart"], ans: 2 },
  { deck: 14, q: "Decomposition means…", opts: ["deleting unused code", "breaking a problem into smaller parts, each with one job", "testing every value", "drawing a flowchart"], ans: 1 },
  { deck: 14, q: "A good requirement is one you can…", opts: ["test", "draw", "delete", "guess"], ans: 0 },

  /* ── LESSON 15 ── */
  { deck: 15, q: "Incremental development means…", opts: ["writing the whole program, then testing", "copying code from the design", "adding comments to every line", "building a small piece at a time and testing each before adding the next"], ans: 3 },
  { deck: 15, q: "Which is the most meaningful variable name?", opts: ["b", "x1", "battery", "thing"], ans: 2 },
  { deck: 15, q: "A good comment says…", opts: ["exactly what the code already says", "why the code does something", "nothing at all", "the date"], ans: 1 },
  { deck: 15, q: "Which should you write last?", opts: ["The main algorithm that calls the tested functions", "The smallest function", "The tests", "The first function in the tree"], ans: 0 },
  { deck: 15, q: "When is a program finished?", opts: ["When it runs without errors", "When it is long enough", "When the lesson ends", "When it meets the requirements, with test evidence"], ans: 3 }
];
