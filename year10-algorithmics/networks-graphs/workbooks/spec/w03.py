# Workbook 6.3 — Storing a graph. Booklet Lesson 3.
UNIT, NUMBER, SLUG = 6, 3, "storing-a-graph"
TITLE = "Storing a graph"

INTRO = """
Today you store the outpost's tunnels in Python: as an **adjacency list**, a
dictionary of lists, and as an **adjacency matrix**, a grid of 0s and 1s.
"""

CELLS = [
    md("""
    ## Try it

    The outpost graph from your booklet, as an adjacency list.
    `outpost["H"]` is H's neighbours, and `len(outpost["H"])` is its degree.
    Run it, then print the neighbours of P.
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
    print(outpost["H"], len(outpost["H"]))
    """),
    task("6.3a", """
    The We do from your booklet. Four domes with tunnels G–H, H–L, H–M and
    L–M. Write their adjacency list as a dictionary, `four_domes`, with each
    list in alphabetical order. Every tunnel appears **twice**: once in each
    dome's list.
    """, """
    four_domes = {
        "G": ["H"],
        # H, L and M here
    }
    """, """
    want = {"G": ["H"], "H": ["G", "L", "M"], "L": ["H", "M"], "M": ["H", "L"]}
    if set(four_domes) != set(want):
        return [f"`four_domes` should have exactly the keys G, H, L and M; it has {sorted(four_domes)}."]
    for v in want:
        if sorted(four_domes[v]) != want[v]:
            return [f"Dome {v}'s neighbours should be {want[v]}, not {four_domes[v]}. Is each tunnel in *both* domes' lists?"]
        if four_domes[v] != want[v]:
            return [f"Put {v}'s neighbours in alphabetical order: {want[v]}."]
    """),
    task("6.3b", """
    Your booklet's Task 3.3. Write `degree(graph, v)`: the degree of vertex
    `v` in an adjacency-list dictionary.
    """, """
    def degree(graph, v):
        # your code here
        return ...
    """, """
    if is_gap(degree({"A": []}, "A")):
        return "todo"
    for v in outpost:
        if degree(outpost, v) != len(outpost[v]):
            return [f"`degree(outpost, {v!r})` gives {degree(outpost, v)!r}, but {v} has {len(outpost[v])} tunnels."]
    if degree({"A": []}, "A") != 0:
        return ["A vertex with no edges has degree 0."]
    """),
    task("6.3c", """
    Your booklet's Task 3.1, done by the computer. Write
    `to_matrix(graph, order)`: it returns the adjacency matrix as a list of
    rows, with the vertices in the given `order`. Put 1 where two vertices are
    joined and 0 elsewhere. Row F of the outpost, in order F, G, H, L, M, P,
    is `[0, 1, 0, 1, 0, 1]`.
    """, """
    def to_matrix(graph, order):
        matrix = []
        # one row for each vertex in order, one 0 or 1 for each column

        return matrix

    print(to_matrix(outpost, ["F", "G", "H", "L", "M", "P"]))
    """, """
    def ref(g, o):
        return [[1 if c in g[r] else 0 for c in o] for r in o]
    order = ["F", "G", "H", "L", "M", "P"]
    got = to_matrix(outpost, order)
    if got == []:
        return "todo"
    if got != ref(outpost, order):
        return [f"The outpost's matrix should start `{ref(outpost, order)[0]}` and `{ref(outpost, order)[1]}`. Row r, column c is 1 if c is in r's list."]
    if to_matrix(outpost, order[::-1]) != ref(outpost, order[::-1]):
        return ["Use the `order` you're given for the rows *and* the columns."]
    """),
    task("6.3d", """
    Write `edge_count(graph)`: how many tunnels a graph has. (Each tunnel is
    in two lists, so add up the degrees and halve it.) The outpost has 8.
    """, """
    def edge_count(graph):
        # your code here
        return ...
    """, """
    if is_gap(edge_count({})):
        return "todo"
    if edge_count(outpost) != 8:
        return [f"`edge_count(outpost)` gives {edge_count(outpost)!r}, but the outpost has 8 tunnels. Did you halve the total?"]
    if edge_count({"A": ["B"], "B": ["A"]}) != 1 or edge_count({}) != 0:
        return ["Check a single tunnel (1) and an empty graph (0)."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 3 **Practice** tasks. Your `to_matrix`
    checks Task 3.1.
    """),
]
