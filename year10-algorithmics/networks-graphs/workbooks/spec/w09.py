# Workbook 6.9 — Rescue mission. Booklet Lesson 9.
UNIT, NUMBER, SLUG = 6, 9, "rescue-mission"
TITLE = "Rescue mission"

INTRO = """
Tunnels collapse. Today you remove edges from the graph, re-plan with BFS,
and find **bridges**: tunnels whose loss would cut domes off.
"""

CELLS = [
    md("""
    ## Try it

    The outpost graph and a BFS, ready to use. `copy.deepcopy` makes an
    independent copy, so you can collapse tunnels in the copy and leave the
    original alone.
    """),
    code("""
    import copy
    from collections import deque

    outpost = {
        "F": ["G", "L", "P"],
        "G": ["F", "H"],
        "H": ["G", "L", "M"],
        "L": ["F", "H", "M"],
        "M": ["H", "L", "P"],
        "P": ["F", "M"],
    }

    def bfs(graph, start):
        visited, queue, order = {start}, deque([start]), []
        while queue:
            v = queue.popleft()
            order.append(v)
            for n in sorted(graph[v]):
                if n not in visited:
                    visited.add(n)
                    queue.append(n)
        return order

    print(bfs(outpost, "G"))
    """),
    task("6.9a", """
    Write `remove_tunnel(graph, a, b)` from your booklet: it removes the
    tunnel from **both** domes' lists, changing the graph it's given.
    """, """
    def remove_tunnel(graph, a, b):
        # your code here
        ...
    """, """
    g = copy.deepcopy(outpost)
    remove_tunnel(g, "H", "M")
    if "M" in g["H"] and "H" in g["M"]:
        return "todo"
    if "M" in g["H"] or "H" in g["M"]:
        return ["Remove the tunnel from *both* lists: `graph[a].remove(b)` and `graph[b].remove(a)`."]
    want = copy.deepcopy(outpost); want["H"].remove("M"); want["M"].remove("H")
    if g != want:
        return ["Only the H–M tunnel should go; something else changed too."]
    """),
    task("6.9b", """
    The booklet's We do. G–F and G–H both collapse. Using a **copy** of
    `outpost`, remove both tunnels and set `garage_reaches` to the list of
    domes BFS can reach from G.
    """, """
    collapsed = copy.deepcopy(outpost)
    # remove the two tunnels, then run BFS from G

    garage_reaches = ...
    """, """
    if is_gap(garage_reaches):
        return "todo"
    if outpost["G"] != ["F", "H"]:
        return ["The original `outpost` changed. Work on `collapsed`, the copy."]
    if garage_reaches != ["G"]:
        return [f"`garage_reaches` is {garage_reaches}. With both of G's tunnels gone, BFS from G can only reach G itself."]
    """),
    task("6.9c", """
    Write `is_bridge(graph, a, b)`: `True` if removing the tunnel a–b would
    leave some dome unreachable. Work on a copy, remove the tunnel, run BFS
    from `a`, and check whether every dome is visited. Don't change `graph`.
    """, """
    def is_bridge(graph, a, b):
        # your code here
        return ...
    """, """
    if is_gap(is_bridge(outpost, "H", "M")):
        return "todo"
    before = copy.deepcopy(outpost)
    for a, b in (("H", "M"), ("G", "F"), ("M", "P"), ("L", "F")):
        if is_bridge(outpost, a, b) is not False:
            return [f"The outpost has no bridges, but `is_bridge(outpost, {a!r}, {b!r})` says {is_bridge(outpost, a, b)!r}."]
    if outpost != before:
        return ["`is_bridge` changed the graph it was given. Work on `copy.deepcopy(graph)`."]
    chain = {"A": ["B"], "B": ["A", "C"], "C": ["B"]}
    if is_bridge(chain, "A", "B") is not True or is_bridge(chain, "B", "C") is not True:
        return ["In a chain A–B–C every tunnel is a bridge; `is_bridge` should say `True`."]
    review = {"A": ["B", "C"], "B": ["A", "C", "D"], "C": ["A", "B"], "D": ["B", "E", "F"], "E": ["D", "F"], "F": ["D", "E"]}
    if is_bridge(review, "B", "D") is not True or is_bridge(review, "A", "B") is not False:
        return ["Check a graph with one bridge, B–D, joining two triangles."]
    """),
    task("6.9d", """
    Your booklet's stretch task. Write `all_bridges(graph)`: a list of every
    bridge, each as a pair `(a, b)` with `a` before `b` alphabetically, in
    alphabetical order. How many times does it run BFS?
    """, """
    def all_bridges(graph):
        # your code here
        return ...
    """, """
    if is_gap(all_bridges({})):
        return "todo"
    review = {"A": ["B", "C"], "B": ["A", "C", "D"], "C": ["A", "B"], "D": ["B", "E", "F"], "E": ["D", "F"], "F": ["D", "E"]}
    chain = {"A": ["B"], "B": ["A", "C"], "C": ["B"]}
    for g, want in ((outpost, []), (review, [("B", "D")]), (chain, [("A", "B"), ("B", "C")])):
        got = all_bridges(copy.deepcopy(g))
        if [tuple(x) for x in got] != want:
            return [f"`all_bridges` should find {want}, not {got}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 9 **Practice** tasks. For Task 9.3,
    try it here first: on a copy of `outpost`, remove H–M with
    `remove_tunnel`, then check whether M is in `bfs(collapsed, "G")`.
    """),
]
