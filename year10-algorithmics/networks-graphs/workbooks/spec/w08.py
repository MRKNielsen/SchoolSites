# Workbook 6.8 — Greedy versus brute force. Booklet Lesson 8.
UNIT, NUMBER, SLUG = 6, 8, "greedy-vs-brute-force"
TITLE = "Greedy versus brute force"

INTRO = """
The inspector must visit every site once and come home. Today you write a
**greedy** planner (always go to the nearest unvisited site) and a **brute
force** one (try every order), and compare them.
"""

CELLS = [
    md("""
    ## Try it

    The distances from your booklet's Task 8.1, as a dictionary of
    dictionaries: `dist["A"]["C"]` is the distance from A to C.
    `itertools.permutations` lists every order of some items.
    """),
    code("""
    import itertools

    dist = {
        "G": {"A": 1, "B": 3, "C": 10},
        "A": {"G": 1, "B": 1, "C": 4},
        "B": {"G": 3, "A": 1, "C": 2},
        "C": {"G": 10, "A": 4, "B": 2},
    }
    print(dist["A"]["C"])
    print(list(itertools.permutations(["A", "B", "C"])))
    """),
    task("6.8a", """
    Write `trip_length(dist, trip)`: the total distance of a trip given as a
    list of places, like `["G", "A", "B", "C", "G"]` (which is 14).
    """, """
    def trip_length(dist, trip):
        total = 0
        # add the distance for each pair of neighbouring places

        return total
    """, """
    for trip in (["G", "A", "B", "C", "G"], ["G", "C", "B", "A", "G"], ["G", "B", "A", "C", "G"], ["G"], ["A", "C"]):
        want = sum(dist[a][b] for a, b in zip(trip, trip[1:]))
        if trip_length(dist, list(trip)) != want:
            return [f"`trip_length(dist, {trip})` gives {trip_length(dist, list(trip))}, but it's {want}."]
    """),
    task("6.8b", """
    The greedy planner. Write `nearest_neighbour(dist, start)`: from the
    current place, go to the closest place not yet visited; when every place
    is visited, go home. Return the trip as a list, starting and ending at
    `start`.
    """, """
    def nearest_neighbour(dist, start):
        trip = [start]
        # your code here

        return trip
    """, """
    def ref(d, s):
        trip, left = [s], set(d) - {s}
        while left:
            here = trip[-1]
            nxt = min(sorted(left), key=lambda p: d[here][p])
            trip.append(nxt); left.remove(nxt)
        return trip + [s]
    three = {"G": {"A": 1, "B": 4, "C": 3}, "A": {"G": 1, "B": 2, "C": 6},
             "B": {"G": 4, "A": 2, "C": 2}, "C": {"G": 3, "A": 6, "B": 2}}
    for d, s in ((dist, "G"), (three, "G"), (dist, "C")):
        got = nearest_neighbour(d, s)
        if got != ref(d, s):
            if got and got[-1] != s:
                return ["The trip should end back at the start."]
            return [f"Greedy from {s} should go {ref(d, s)}, not {got}."]
    """),
    task("6.8c", """
    The brute-force planner. Write `best_trip(dist, start)`: try every order
    of the other places, and return the shortest trip (as a list) and its
    length, as a pair: `return trip, length`. Then compare it with your
    greedy trip, and in your booklet say what greedy got wrong.
    """, """
    def best_trip(dist, start):
        others = [p for p in dist if p != start]
        best, best_len = None, None
        # try every order of others

        return best, best_len

    print(best_trip(dist, "G"))
    print(nearest_neighbour(dist, "G"))
    """, """
    def length(t):
        return sum(dist[a][b] for a, b in zip(t, t[1:]))
    got = best_trip(dist, "G")
    if not isinstance(got, tuple) or len(got) != 2:
        return ["Return two things: `return best, best_len`."]
    trip, ln = got
    if trip is None:
        return "todo"
    if ln != 10:
        return [f"The shortest trip is 10 long, but you found {ln}. Check every order with `itertools.permutations(others)`."]
    if trip[0] != "G" or trip[-1] != "G" or sorted(trip[1:-1]) != ["A", "B", "C"] or length(trip) != 10:
        return [f"{trip} isn't a trip of length 10 from G back to G that visits A, B and C once each."]
    """),
    md("""
    ## How many orders?

    Brute force checks every order: with `n` sites that's `n!`. Run this.
    """),
    code("""
    import math
    for n in (3, 5, 10, 20):
        print(n, "sites:", f"{math.factorial(n):,}", "orders")
    """),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 8 **Practice** tasks. Your two
    planners check Tasks 8.1 to 8.3.
    """),
]
