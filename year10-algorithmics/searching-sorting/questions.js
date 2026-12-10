/* ============================================================
   Searching & Sorting — Year 10 Algorithms Unit 5
   Spaced-retrieval question bank: 50 multiple-choice questions,
   five per lesson (1–10), tagged by the deck they come from.
   Format: { deck: N, q: "question text", opts: ["A","B","C","D"], ans: 0-indexed }
   Used by assets/js/quiz.js on any slide marked
   class="slide quiz-slide" data-quiz-before="N" (Lesson 11).
   Every answer is the booklet's own: check a question against its
   lesson before changing it.
   ============================================================ */
window.RETRIEVAL_QUESTIONS = [

  /* ── LESSON 1 ── */
  { deck: 1, q: "What is the worst case for linear search on n items?", opts: ["1 comparison", "n comparisons", "n ÷ 2 comparisons", "2 comparisons"], ans: 1 },
  { deck: 1, q: "When does linear search's best case happen?", opts: ["The target is first", "The target is last", "The target isn't there", "The list is sorted"], ans: 0 },
  { deck: 1, q: "What does LinearSearch return when the target isn't there?", opts: ["0", "The last index", "None of the items", "-1"], ans: 3 },
  { deck: 1, q: "Linear search works on…", opts: ["sorted lists only", "lists of numbers only", "any list, sorted or not", "lists with no repeats"], ans: 2 },
  { deck: 1, q: "L = [17, 42, 8, 31, 26]. Comparisons to find 31?", opts: ["3", "4", "1", "5"], ans: 1 },

  /* ── LESSON 2 ── */
  { deck: 2, q: "Why does binary search need a sorted list?", opts: ["So it knows which half can't hold the target", "Sorted lists are shorter", "It reads from the end", "It only works on numbers"], ans: 0 },
  { deck: 2, q: "In binary search, what does mid ← (low + high) div 2 find?", opts: ["The middle of the whole list always", "The target", "The last item checked", "The middle of the part still being searched"], ans: 3 },
  { deck: 2, q: "L[mid] < target. What happens next?", opts: ["high ← mid - 1", "Return mid", "low ← mid + 1", "Return -1"], ans: 2 },
  { deck: 2, q: "When does binary search know the target isn't there?", opts: ["When mid is 0", "When low passes high", "After 10 comparisons", "When L[mid] is bigger"], ans: 1 },
  { deck: 2, q: "[3, 8, 15, 21, 30, 42, 57]: comparisons to find 42?", opts: ["2", "6", "1", "4"], ans: 0 },

  /* ── LESSON 3 ── */
  { deck: 3, q: "When n doubles, linear search's worst-case steps…", opts: ["stay the same", "grow by one", "quadruple", "double"], ans: 3 },
  { deck: 3, q: "When n doubles, binary search's worst-case steps…", opts: ["double", "stay the same", "grow by one", "quadruple"], ans: 2 },
  { deck: 3, q: "About how many steps for binary search on a million items?", opts: ["1 000", "20", "500 000", "1 000 000"], ans: 1 },
  { deck: 3, q: "Why count steps instead of timing programs?", opts: ["A faster computer would win whatever the method", "Timers aren't accurate", "Steps are easier to add", "Programs can't be timed"], ans: 0 },
  { deck: 3, q: "Comparing every item with every other: when n doubles, the work…", opts: ["doubles", "grows by one", "stays the same", "roughly quadruples"], ans: 3 },

  /* ── LESSON 4 ── */
  { deck: 4, q: "Each pass of selection sort…", opts: ["swaps every pair of neighbours", "slides one item into place", "finds the smallest unsorted item and swaps it to the front of the unsorted part", "splits the list in half"], ans: 2 },
  { deck: 4, q: "How many passes does selection sort need for n items?", opts: ["n", "n − 1", "n ÷ 2", "1"], ans: 1 },
  { deck: 4, q: "How many comparisons does selection sort make on 5 items?", opts: ["10", "5", "4", "25"], ans: 0 },
  { deck: 4, q: "Is selection sort faster on a list that's already sorted?", opts: ["Yes: it stops after one pass", "Yes: it skips the inner loop", "It can't sort a sorted list", "No: it makes the same comparisons"], ans: 3 },
  { deck: 4, q: "[29, 10, 14, 37, 13] after pass 1 of selection sort?", opts: ["[10, 14, 29, 37, 13]", "[29, 10, 14, 13, 37]", "[10, 29, 14, 37, 13]", "[10, 13, 14, 29, 37]"], ans: 2 },

  /* ── LESSON 5 ── */
  { deck: 5, q: "Insertion sort is most like…", opts: ["picking the smallest each time", "sorting a hand of cards as they're dealt", "bubbles rising", "splitting into piles"], ans: 1 },
  { deck: 5, q: "In insertion sort, the key is…", opts: ["the item being placed", "the smallest item", "the first item", "the number of shifts"], ans: 0 },
  { deck: 5, q: "Insertion sort is fastest on…", opts: ["a reversed list", "a list of duplicates", "a very long random list", "a nearly sorted list"], ans: 3 },
  { deck: 5, q: "Shifts insertion sort makes on [5, 4, 3, 2, 1]?", opts: ["4", "5", "10", "0"], ans: 2 },
  { deck: 5, q: "[5, 2, 4, 1] after the key 2 is placed?", opts: ["[1, 2, 4, 5]", "[2, 5, 4, 1]", "[2, 4, 5, 1]", "[5, 4, 2, 1]"], ans: 1 },

  /* ── LESSON 6 ── */
  { deck: 6, q: "Bubble sort compares…", opts: ["adjacent items", "the first and last items", "each item with the smallest", "items in two halves"], ans: 0 },
  { deck: 6, q: "After one pass of bubble sort, which item is in its final place?", opts: ["The smallest", "The first", "None yet", "The largest"], ans: 3 },
  { deck: 6, q: "What does the swapped flag let bubble sort do?", opts: ["Swap two items at once", "Skip the first pass", "Stop early when a pass makes no swaps", "Sort in reverse"], ans: 2 },
  { deck: 6, q: "Swaps in pass 1 of bubble sort on [5, 4, 3, 2, 1]?", opts: ["1", "4", "5", "10"], ans: 1 },
  { deck: 6, q: "Passes for bubble sort with an early stop on [1, 2, 3, 4]?", opts: ["1", "3", "4", "0"], ans: 0 },

  /* ── LESSON 7 ── */
  { deck: 7, q: "In VCAA pseudocode, For i from 0 To 3 runs i as…", opts: ["0, 1, 2", "1, 2, 3", "0 and 3 only", "0, 1, 2, 3"], ans: 3 },
  { deck: 7, q: "How do you check that pseudocode works?", opts: ["Count its lines", "Run it in Python first", "Trace it by hand on a small example", "Read it aloud"], ans: 2 },
  { deck: 7, q: "What does ← mean in pseudocode?", opts: ["Less than", "Assignment: the variable becomes the value", "Return", "Go back a line"], ans: 1 },
  { deck: 7, q: "Largest(L) uses If L[i] < big. What does it return for [2, 9, 4]?", opts: ["2", "9", "4", "15"], ans: 0 },
  { deck: 7, q: "Which is easier once a list is sorted?", opts: ["Adding the items up", "Counting the items", "Printing the first item", "Finding the median"], ans: 3 },

  /* ── LESSON 8 ── */
  { deck: 8, q: "Which test would show a sort crashes on L[0]?", opts: ["A reversed list", "A typical list", "An empty list", "A sorted list"], ans: 2 },
  { deck: 8, q: "A reversed list tests a sort's…", opts: ["early stop", "worst case", "handling of empty lists", "duplicates"], ans: 1 },
  { deck: 8, q: "Which list can reveal < where <= was meant?", opts: ["[3, 1, 3, 1]", "[1, 2, 3, 4]", "[7]", "[]"], ans: 0 },
  { deck: 8, q: "Binary search with while low < high fails on…", opts: ["a long list", "a list of even length", "a target in the middle", "a one-item list"], ans: 3 },
  { deck: 8, q: "For a search, which targets should you test?", opts: ["Only the middle one", "Only ones that are there", "First, last and missing", "Random ones only"], ans: 2 },

  /* ── LESSON 9 ── */
  { deck: 9, q: "The three parts of divide and conquer are…", opts: ["sort, search, swap", "divide, conquer, combine", "guess, check, fix", "start, loop, stop"], ans: 1 },
  { deck: 9, q: "Merge [2, 9, 15] and [4, 5, 20]:", opts: ["[2, 4, 5, 9, 15, 20]", "[2, 9, 15, 4, 5, 20]", "[2, 4, 9, 5, 15, 20]", "[4, 5, 20, 2, 9, 15]"], ans: 0 },
  { deck: 9, q: "In merge sort, what is the base case?", opts: ["A list of 2 items", "A sorted half", "The whole list", "A list of 0 or 1 items"], ans: 3 },
  { deck: 9, q: "Recursion is when…", opts: ["a loop never ends", "two lists are merged", "a function calls itself", "a list is reversed"], ans: 2 },
  { deck: 9, q: "About how many halvings take 1000 items to one?", opts: ["500", "10", "100", "1000"], ans: 1 },

  /* ── LESSON 10 ── */
  { deck: 10, q: "Brute force means…", opts: ["trying every possibility", "using the fastest computer", "guessing once", "sorting first"], ans: 0 },
  { deck: 10, q: "Breaking a Caesar cipher by brute force is sensible because…", opts: ["it is the only method", "computers can't count", "the message is short", "there are only 25 keys"], ans: 3 },
  { deck: 10, q: "12 names, searched once a week. Best choice?", opts: ["Sort, then binary search", "Merge sort", "Linear search", "Brute force on every order"], ans: 2 },
  { deck: 10, q: "One new reading added to a sorted list. Best sort?", opts: ["Selection sort", "Insertion sort", "Bubble sort without early stop", "Merge sort"], ans: 1 },
  { deck: 10, q: "Packing the most valuable set: brute force tries 2^n sets. Each extra item…", opts: ["doubles the work", "adds one step", "halves the work", "changes nothing"], ans: 0 }
];
