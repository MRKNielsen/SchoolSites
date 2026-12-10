# Workbook 3.12 — Lists. Booklet Lesson 12.
UNIT, NUMBER, SLUG = 3, 12, "lists"
TITLE = "Lists"

INTRO = """
Today you store many values in one **list**, and walk through it with a loop.
Several checks below work from *your* list, so change the numbers and run
again to test your code on new data.
"""

CELLS = [
    md("""
    ## Try it

    From your booklet. Indexes start at 0, and `-1` is the last one. Run it,
    then add `temps.append(-40)` before the last line. What does `len` say now?
    """),
    code("""
    temps = [-62, -55, -48, -51]
    print(temps[0])     # -62: indexes start at 0
    print(temps[-1])    # -51: the last one
    temps[1] = -50      # change an element
    print(len(temps))   # 4
    """),
    md("""
    ## Try it: total and maximum

    The worked example. `biggest` starts at the **first** reading, not 0, so it
    still works if every reading is negative.
    """),
    code("""
    dust = [12, 30, 7, 25]
    dust_total = 0
    biggest = dust[0]
    for d in dust:
        dust_total = dust_total + d
        if d > biggest:
            biggest = d
    print(dust_total, biggest)
    """),
    task("3.12a", """
    Use `s`. Replace each `...` with an expression that **uses `s`**, so it
    would still be right if the list changed.
    """, """
    s = [4, 8, 15, 16, 23]
    third = ...        # the third element
    final = ...        # the last element
    count = ...        # how many elements
    pair = ...         # the second element plus the fourth
    print(third, final, count, pair)
    """, """
    if any(is_gap(v) for v in (third, final, count, pair)):
        return "todo"
    if third != s[2]:
        return ["`third`: the first element is `s[0]`, so the third is `s[2]`."]
    if final != s[-1]:
        return ["`final`: use `s[-1]` for the last element."]
    if count != len(s):
        return ["`count` should be `len(s)`."]
    if pair != s[1] + s[3]:
        return ["`pair` is the second element plus the fourth: `s[1] + s[3]`."]
    """),
    task("3.12b", """
    Your booklet's Task 12.3. Find the average of `readings` and store it in
    `average`. Use a loop with an accumulator, or `sum`: but don't type the
    numbers in again. Then add another reading to the list and run it again.
    """, """
    readings = [-62, -55, -48, -51]
    # your code here
    average = ...
    print(average)
    """, """
    if is_gap(average):
        return "todo"
    want = sum(readings) / len(readings)
    if abs(average - want) > 1e-9:
        return [f"For these readings the average is {want}, but `average` is {average}. Total them, then divide by `len(readings)`."]
    """),
    task("3.12c", """
    Make a new list `high` holding every value in `levels` that is greater
    than `limit`, in order. Start with an empty list and `append`.
    """, """
    levels = [3, 9, 4, 12, 6]
    limit = 5
    high = []
    # your loop here

    print(high, len(high))
    """, """
    want = [x for x in levels if x > limit]
    if high != want:
        if sorted(high) == sorted(want):
            return ["The right values, but not in their original order. Go through `levels` from the start."]
        return [f"With limit {limit}, `high` should be {want}, not {high}. Is it *greater than*, not greater-or-equal?"]
    """),
    task("3.12d", """
    Your booklet's stretch task. Write `coldest(values)` that returns the
    **lowest** value in a list, without using Python's `min`. Copy the idea
    of `biggest` from the worked example.
    """, """
    def coldest(values):
        # your code here
        return ...
    """, """
    if is_gap(coldest([3, 1, 2])):
        return "todo"
    for vals in ([3, 1, 2], [-62, -55, -48, -51], [5], [-1, -9, -3], [0, 4, 0], [10, 20, 30]):
        if coldest(list(vals)) != min(vals):
            hint = " Did you start at 0? Start at the first value instead." if coldest(list(vals)) == 0 and min(vals) > 0 else ""
            return [f"`coldest({vals})` gives {coldest(list(vals))!r}, but the lowest is {min(vals)}.{hint}"]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 12 **Practice** tasks.
    """),
]
