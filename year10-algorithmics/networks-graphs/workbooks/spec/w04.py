# Workbook 6.4 — Breadth-first search. Booklet Lesson 4.
UNIT, NUMBER, SLUG = 6, 4, "bfs"
TITLE = "Breadth-first search"

INTRO = """
Today: **breadth-first search**, which explores in rings, nearest domes first,
using a **queue**. Take neighbours in alphabetical order, so your answers
match the booklet's traces.
"""

CELLS = [
    md("""
    ## Try it

    The outpost graph again. `sorted(...)` gives neighbours in alphabetical
    order; `deque` is the queue from Unit 4.
    """),
    code("""
    from collections import deque

    outpost = {
        "F": ["G", "L", "P"],
        "G": ["F", "H"],
        "H": ["G", "L", "M"],
        "L": ["F", "H", "M"],
        "M": ["H", "L", "P"],
        "P": ["F", "M"],
    }
    print(sorted(outpost["L"]))
    """),
    task("6.4a", """
    Your booklet's stretch task, made core. Finish `bfs(graph, start)` from
    the pseudocode: it returns the visit order as a list. BFS from H gives
    `['H', 'G', 'L', 'M', 'F', 'P']`.
    """, """
    def bfs(graph, start):
        visited = {start}
        queue = deque([start])
        order = []
        while len(queue) > 0:
            v = queue.popleft()
            order.append(v)
            for n in sorted(graph[v]):
                if n not in visited:
                    ...
                    ...
        return order

    print(bfs(outpost, "H"))
    """, """
    def ref(g, s):
        seen, q, out = {s}, deque([s]), []
        while q:
            v = q.popleft(); out.append(v)
            for n in sorted(g[v]):
                if n not in seen:
                    seen.add(n); q.append(n)
        return out
    other = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C", "E"], "E": ["D"], "Z": []}
    jumbled = {k: v[::-1] for k, v in outpost.items()}   # same graph, lists not in order
    for g, s in ((outpost, "H"), (outpost, "G"), (outpost, "P"), (other, "A"), (other, "Z"), (jumbled, "H")):
        got = bfs(g, s)
        if got != ref(g, s):
            if len(got) > len(ref(g, s)):
                return [f"BFS from {s} visits a dome more than once: {got}. Add each new neighbour to `visited` as you queue it."]
            return [f"BFS from {s} should visit {ref(g, s)}, not {got}." + (" (That graph's lists aren't in alphabetical order: use `sorted(graph[v])`.)" if g is jumbled else "")]
    """),
    task("6.4b", """
    Your booklet's Task 4.2. Write `tunnels_from(graph, start)`: a dictionary
    giving how many tunnels each reachable dome is from `start`. From P: P is
    0, F and M are 1. Hint: when you queue a neighbour, its distance is one
    more than the dome you came from.
    """, """
    def tunnels_from(graph, start):
        dist = {start: 0}
        # your BFS here

        return dist
    """, """
    def ref(g, s):
        d, q = {s: 0}, deque([s])
        while q:
            v = q.popleft()
            for n in sorted(g[v]):
                if n not in d:
                    d[n] = d[v] + 1; q.append(n)
        return d
    for s in ("P", "H", "G"):
        got = tunnels_from(outpost, s)
        if got != ref(outpost, s):
            return [f"From {s} it should be {ref(outpost, s)}, not {got}."]
    """),
    task("6.4c", """
    Lesson 6, early. Write `fewest_tunnels(graph, a, b)`: the route from `a`
    to `b` with the fewest tunnels, as a list of domes, or `None` if there
    isn't one. Record each dome's **parent** (the dome you reached it from)
    during BFS, then follow the parents back from `b`.
    """, """
    def fewest_tunnels(graph, a, b):
        # your code here
        return ...
    """, """
    if is_gap(fewest_tunnels(outpost, "H", "H")):
        return "todo"
    def ref_len(g, a, b):
        d, q = {a: 0}, deque([a])
        while q:
            v = q.popleft()
            for n in g[v]:
                if n not in d:
                    d[n] = d[v] + 1; q.append(n)
        return d.get(b)
    for a, b in (("H", "P"), ("G", "M"), ("F", "H"), ("P", "G")):
        r = fewest_tunnels(outpost, a, b)
        if not r or r[0] != a or r[-1] != b:
            return [f"The route from {a} to {b} should start at {a} and end at {b}; got {r}."]
        if any(y not in outpost[x] for x, y in zip(r, r[1:])):
            return [f"{r} uses a tunnel that doesn't exist."]
        if len(r) - 1 != ref_len(outpost, a, b):
            return [f"{r} uses {len(r) - 1} tunnels, but {ref_len(outpost, a, b)} is the fewest."]
    if fewest_tunnels(outpost, "H", "H") != ["H"]:
        return ["From a dome to itself, the route is just `[that dome]`."]
    if fewest_tunnels({"A": ["B"], "B": ["A"], "C": []}, "A", "C") is not None:
        return ["When there's no route, return `None`."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 4 **Practice** tasks. `bfs(outpost, "P")`
    checks your trace for Task 4.1.
    """),
]
