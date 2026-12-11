# Workbook 6.5 — Depth-first search. Booklet Lesson 5.
UNIT, NUMBER, SLUG = 6, 5, "dfs"
TITLE = "Depth-first search"

INTRO = """
Today: **depth-first search**, which goes as deep as it can, then
**backtracks**. A **stack** holds the path back. Neighbours in alphabetical
order, as before.
"""

CELLS = [
    md("""
    ## Try it

    The outpost graph, and the BFS order from H to compare against.
    """),
    code("""
    outpost = {
        "F": ["G", "L", "P"],
        "G": ["F", "H"],
        "H": ["G", "L", "M"],
        "L": ["F", "H", "M"],
        "M": ["H", "L", "P"],
        "P": ["F", "M"],
    }
    print("BFS from H: H, G, L, M, F, P")
    """),
    task("6.5a", """
    Write `dfs(graph, start)` from the pseudocode in your booklet: peek at
    the top of the stack; if it has an unvisited neighbour, visit the first
    one (alphabetically) and push it; otherwise pop. Return the visit order.
    DFS from H gives `['H', 'G', 'F', 'L', 'M', 'P']`.
    """, """
    def dfs(graph, start):
        visited = {start}
        order = [start]
        stack = [start]
        while len(stack) > 0:
            v = stack[-1]
            # the first unvisited neighbour of v, alphabetically, or None
            nxt = None
            ...
            if nxt is not None:
                ...
            else:
                stack.pop()
        return order

    print(dfs(outpost, "H"))
    """, """
    def ref(g, s):
        seen, out, st = {s}, [s], [s]
        while st:
            v = st[-1]
            nx = next((n for n in sorted(g[v]) if n not in seen), None)
            if nx is None:
                st.pop()
            else:
                seen.add(nx); out.append(nx); st.append(nx)
        return out
    other = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C", "E"], "E": ["D"]}
    jumbled = {k: v[::-1] for k, v in outpost.items()}   # same graph, lists not in order
    for g, s in ((outpost, "H"), (outpost, "P"), (outpost, "G"), (other, "A"), (other, "E"), (jumbled, "H")):
        if dfs(g, s) != ref(g, s):
            return [f"DFS from {s} should visit {ref(g, s)}, not {dfs(g, s)}."]
    """),
    task("6.5b", """
    Your booklet's Task 5.2, as evidence. Set `bfs_from_g` and `dfs_from_g`
    to the two visit orders from G, as lists. (Your `dfs` gives one. For BFS,
    trace it from your booklet or copy your `bfs` from Workbook 6.4.) Describe
    the difference in your booklet.
    """, """
    bfs_from_g = ...
    dfs_from_g = ...
    """, """
    if is_gap(bfs_from_g) or is_gap(dfs_from_g):
        return "todo"
    if bfs_from_g != ["G", "F", "H", "L", "P", "M"]:
        return [f"`bfs_from_g` is {bfs_from_g}. Check your BFS trace: from G, first F and H, then their unvisited neighbours."]
    if dfs_from_g != ["G", "F", "L", "H", "M", "P"]:
        return [f"`dfs_from_g` is {dfs_from_g}. Go deep: G, then F, then F's first unvisited neighbour..."]
    """),
    task("6.5c", """
    Your booklet's stretch task. Write `dfs_recursive(graph, v, visited)`: it
    visits `v`, then calls itself on each unvisited neighbour in alphabetical
    order, and returns the visit order. Python's own **call stack** does the
    backtracking. Call it as `dfs_recursive(outpost, "H", [])`.
    """, """
    def dfs_recursive(graph, v, visited):
        # your code here
        return ...
    """, """
    if is_gap(dfs_recursive({"A": []}, "A", [])):
        return "todo"
    want = {"H": ["H", "G", "F", "L", "M", "P"], "P": ["P", "F", "G", "H", "L", "M"], "G": ["G", "F", "L", "H", "M", "P"]}
    jumbled = {k: v[::-1] for k, v in outpost.items()}
    for s in ("H", "P", "G"):
        got = dfs_recursive(jumbled, s, [])
        if got != want[s]:
            return [f"`dfs_recursive(outpost, {s!r}, [])` gives {got}, but DFS from {s} is {want[s]}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 5 **Practice** tasks. `dfs(outpost, "G")`
    checks your trace for Task 5.1.
    """),
]
