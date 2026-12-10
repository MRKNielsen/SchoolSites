# Workbook 3.13 — Debugging. Booklet Lesson 13.
UNIT, NUMBER, SLUG = 3, 13, "debugging"
TITLE = "Debugging"

INTRO = """
Every cell below has at least one bug. For each one, use the routine from your
booklet: find a test that fails, show the values as it runs (add `print`
lines), find the **first** line where a value goes wrong, fix it, then test
again.
"""

CELLS = [
    md("""
    | Kind | What you see | What to do |
    | --- | --- | --- |
    | Syntax | an error before anything runs | read the line the traceback names |
    | Runtime | a crash part way through | read the traceback; check the values on that line |
    | Logic | wrong answers, no error | trace and test; compare expected with actual |
    """),
    task("3.13a", """
    Your booklet's Task 13.2. This should count the readings above 20, but it
    always gives 0. No error, so it's a **logic** error.
    """, """
    readings = [25, 18, 31, 22]
    above_20 = 0
    for r in readings:
        if r > 20:
            above_20 + 1
    print(above_20)
    """, """
    want = sum(1 for v in readings if v > 20)
    if above_20 != want:
        return [f"`above_20` is {above_20}, but {want} readings are above 20. Line 5 works out `above_20 + 1`, then throws the answer away. Store it."]
    """),
    task("3.13b", """
    Your booklet's Task 13.1: three bugs, one of each kind. Fix them all. The
    report line should read `Average mass: 5.0`, and an empty list of samples
    should give an average of 0 rather than a crash.
    """, """
    def report(samples)
        total = 0
        for s in samples:
            total = total + s
        return total / len(samples)

    mass_line = "Average mass: " + report([4, 6])
    print(mass_line)
    print(report([]))
    """, """
    if mass_line != "Average mass: 5.0":
        return [f"`mass_line` is {mass_line!r}. You can only join text to text: `str(report([4, 6]))`."]
    for vals in ([4, 6], [1, 2, 3], [7]):
        if report(vals) != sum(vals) / len(vals):
            return [f"`report({vals})` gives {report(vals)!r}, but the average is {sum(vals) / len(vals)}."]
    if report([]) != 0:
        return [f"`report([])` gives {report([])!r}. With no samples, return 0 before dividing, because you can't divide by `len([])`, which is 0."]
    """),
    task("3.13c", """
    `warmest` should be the highest temperature, but it says 0, which isn't
    even in the list. Find and fix the logic error.
    """, """
    night = [-62, -55, -48, -51]
    warmest = 0
    for t in night:
        if t > warmest:
            warmest = t
    print(warmest)
    """, """
    if warmest != max(night):
        return [f"`warmest` is {warmest}, but the highest is {max(night)}. Every reading is below 0, so starting at 0 means nothing beats it. Start at `night[0]`."]
    """),
    task("3.13d", """
    `total_mass` should add up every crate, but its answers are always too
    small. Add `print` lines inside the loop to see which crates it visits,
    then fix it.
    """, """
    def total_mass(crates):
        total = 0
        for i in range(1, len(crates)):
            total = total + crates[i]
        return total

    print(total_mass([10, 20, 30]))
    """, """
    for c in ([10, 20, 30], [5], [1, 2, 3, 4], [], [7, 0, 7]):
        if total_mass(list(c)) != sum(c):
            return [f"`total_mass({c})` gives {total_mass(list(c))}, but the crates add to {sum(c)}. Which index does the loop start at?"]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet: fill in the table for Task 13.1 with the line, kind
    and fix of each bug you just found.
    """),
]
