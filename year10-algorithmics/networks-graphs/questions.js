/* ============================================================
   Networks & Graphs — Year 10 Algorithms Unit 6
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
  { deck: 1, q: "In the outpost graph, the domes are the…", opts: ["edges", "vertices", "degrees", "paths"], ans: 1 },
  { deck: 1, q: "The degree of a vertex is…", opts: ["how many edges meet there", "how far it is from the start", "the number of paths through it", "its distance in hundreds of metres"], ans: 0 },
  { deck: 1, q: "Adding up every vertex's degree always gives…", opts: ["the number of vertices", "the number of edges", "an odd number", "twice the number of edges"], ans: 3 },
  { deck: 1, q: "A path that returns to where it started is a…", opts: ["tree", "bridge", "cycle", "degree"], ans: 2 },
  { deck: 1, q: "A graph is connected when…", opts: ["every vertex has degree 2", "there is a path between every pair of vertices", "it has no cycles", "every vertex joins every other"], ans: 1 },

  /* ── LESSON 2 ── */
  { deck: 2, q: "One-way air vents are best modelled by a…", opts: ["directed graph", "tree", "weighted graph only", "matrix"], ans: 0 },
  { deck: 2, q: "Tunnel lengths are shown on a…", opts: ["directed graph", "tree", "cycle", "weighted graph"], ans: 3 },
  { deck: 2, q: "A graph that must have no loops is a…", opts: ["cycle", "weighted graph", "tree", "complete graph"], ans: 2 },
  { deck: 2, q: "How many edges does a tree with 6 vertices have?", opts: ["6", "5", "7", "It depends"], ans: 1 },
  { deck: 2, q: "Who follows whom on a social app is…", opts: ["directed", "undirected", "a tree", "weighted by distance"], ans: 0 },

  /* ── LESSON 3 ── */
  { deck: 3, q: "In an adjacency matrix, a 1 means…", opts: ["the vertex has degree 1", "the edge has length 1", "it is the start", "the two vertices are joined"], ans: 3 },
  { deck: 3, q: "Why is an undirected graph's matrix symmetric?", opts: ["It has no cycles", "Every row is the same", "Each edge goes both ways", "Vertices are in alphabetical order"], ans: 2 },
  { deck: 3, q: "outpost[\"H\"] in the adjacency-list dictionary gives…", opts: ["H's degree", "H's neighbours", "the edge H-H", "H's row of 0s and 1s"], ans: 1 },
  { deck: 3, q: "Which suits a huge graph with few edges per vertex?", opts: ["Adjacency list", "Adjacency matrix", "Either: no difference", "A single list of vertices"], ans: 0 },
  { deck: 3, q: "len(outpost[\"G\"]) is G's…", opts: ["distance", "parent", "weight", "degree"], ans: 3 },

  /* ── LESSON 4 ── */
  { deck: 4, q: "BFS keeps the vertices waiting to be visited in a…", opts: ["stack", "set", "queue", "tree"], ans: 2 },
  { deck: 4, q: "Why does BFS find routes with the fewest edges?", opts: ["It always takes the shortest edge", "It explores in rings, nearest first", "It sorts the vertices", "It tries every route"], ans: 1 },
  { deck: 4, q: "BFS from H on the outpost visits…", opts: ["H, G, L, M, F, P", "H, G, F, L, M, P", "H, M, L, G, P, F", "H, L, M, G, F, P"], ans: 0 },
  { deck: 4, q: "What is the visited set for?", opts: ["To count the edges", "To sort the queue", "To find the weights", "So no vertex is added twice"], ans: 3 },
  { deck: 4, q: "In which order do we take neighbours, so traces match?", opts: ["By weight", "Randomly", "Alphabetical", "By degree"], ans: 2 },

  /* ── LESSON 5 ── */
  { deck: 5, q: "DFS keeps its path in a…", opts: ["queue", "stack", "dictionary", "matrix"], ans: 1 },
  { deck: 5, q: "At a dead end, DFS…", opts: ["backtracks by popping the stack", "starts again from the beginning", "dequeues the front", "stops completely"], ans: 0 },
  { deck: 5, q: "DFS from H on the outpost visits…", opts: ["H, G, L, M, F, P", "H, L, M, P, F, G", "H, M, P, F, L, G", "H, G, F, L, M, P"], ans: 3 },
  { deck: 5, q: "Mapping every passage of a cave suits…", opts: ["BFS", "Neither", "DFS", "Binary search"], ans: 2 },
  { deck: 5, q: "In recursive DFS, what plays the part of the stack?", opts: ["A queue", "Python's call stack", "The visited list", "The adjacency matrix"], ans: 1 },

  /* ── LESSON 6 ── */
  { deck: 6, q: "To find a route with BFS, record each vertex's…", opts: ["parent", "degree", "weight", "cycle"], ans: 0 },
  { deck: 6, q: "H to P: H-M-P is 2 tunnels and 7 long; H-L-M-P is 3 tunnels and…", opts: ["8 long", "7 long", "9 long", "6 long"], ans: 3 },
  { deck: 6, q: "The fewest-tunnel route is always the shortest by distance.", opts: ["True", "Only in a tree", "False", "Only for 6 domes"], ans: 2 },
  { deck: 6, q: "Dijkstra's algorithm repeatedly settles…", opts: ["the vertex with the most edges", "the unsettled vertex with the smallest distance", "the next vertex alphabetically", "the furthest vertex"], ans: 1 },
  { deck: 6, q: "Why not list every route in a city's road network?", opts: ["There are far too many routes", "Roads have no weights", "Routes repeat vertices", "Cities are trees"], ans: 0 },

  /* ── LESSON 7 ── */
  { deck: 7, q: "A spanning tree…", opts: ["uses every edge", "has one more edge than vertices", "must start at the hub", "connects every vertex with no cycles"], ans: 3 },
  { deck: 7, q: "How many tunnels in any spanning tree of the 6-dome outpost?", opts: ["6", "8", "5", "3"], ans: 2 },
  { deck: 7, q: "Prim's algorithm adds…", opts: ["the longest edge first", "the cheapest edge from the tree to a new vertex", "every edge in order", "edges at random"], ans: 1 },
  { deck: 7, q: "Why do the crew dislike a spanning tree for tunnels?", opts: ["Any one collapse cuts some domes off", "It is too expensive", "It has cycles", "It has too many tunnels"], ans: 0 },
  { deck: 7, q: "The minimum spanning tree of the outpost weighs…", opts: ["18", "17", "8", "11"], ans: 3 },

  /* ── LESSON 8 ── */
  { deck: 8, q: "How many orders does brute force check for 5 places?", opts: ["25", "10", "120", "5"], ans: 2 },
  { deck: 8, q: "A greedy algorithm…", opts: ["tries every possibility", "takes the best-looking choice now and never reconsiders", "always gives the best answer", "works backwards from the end"], ans: 1 },
  { deck: 8, q: "Nearest neighbour is a…", opts: ["heuristic", "guarantee of the best trip", "brute-force method", "kind of tree"], ans: 0 },
  { deck: 8, q: "Why can greedy be fooled?", opts: ["It checks too many trips", "It can't compare distances", "It only works on trees", "An early cheap choice can strand it far from the rest"], ans: 3 },
  { deck: 8, q: "n! for 4 sites is…", opts: ["16", "4", "24", "12"], ans: 2 },

  /* ── LESSON 9 ── */
  { deck: 9, q: "A bridge is an edge that…", opts: ["has the biggest weight", "disconnects the graph when removed", "joins two trees", "is used by BFS first"], ans: 1 },
  { deck: 9, q: "To re-plan after a collapse, first…", opts: ["remove the edge from both vertices' lists", "delete one vertex", "sort the edges", "run DFS backwards"], ans: 0 },
  { deck: 9, q: "A network with no bridges is…", opts: ["a tree", "disconnected", "directed", "robust"], ans: 3 },
  { deck: 9, q: "G-F and G-H both collapse. The garage can reach…", opts: ["every dome", "only F", "no other dome", "only H"], ans: 2 },
  { deck: 9, q: "How do you test whether one edge is a bridge?", opts: ["Count its weight", "Remove it, run BFS, check every vertex is visited", "Check its degree", "Run Prim's algorithm"], ans: 1 }
];
