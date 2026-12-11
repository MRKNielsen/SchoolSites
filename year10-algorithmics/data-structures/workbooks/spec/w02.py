# Workbook 4.2 — Dictionaries. Booklet Lesson 2.
UNIT, NUMBER, SLUG = 4, 2, "dictionaries"
TITLE = "Dictionaries: the supply inventory"

INTRO = """
Today: **dictionaries**, which find a value by its name (its **key**). The
supply dome's inventory is your data.
"""

CELLS = [
    md("""
    ## Try it

    From your booklet. Run it, then try `stock["fuel"]` in a new cell: what
    kind of error do you get, and what does it mean?
    """),
    code("""
    stock = {"oxygen": 12, "water": 40, "food": 25}
    print(stock["water"])
    stock["water"] = 38
    stock["filters"] = 6
    print("food" in stock)
    print(stock)
    """),
    md("""
    `for item in stock:` gives each **key**; look up its value inside the loop.
    Use a **list** when you find things by position, and a **dictionary** when
    you find them by name.
    """),
    task("4.2a", """
    Use `supplies`. Replace each `...`: take 3 oxygen canisters, add 6
    `"filters"`, and set `has_fuel` to whether `"fuel"` is in the dictionary.
    """, """
    supplies = {"oxygen": 12, "water": 40, "food": 8}
    supplies["oxygen"] = ...
    supplies["filters"] = ...
    has_fuel = ...
    print(supplies, has_fuel)
    """, """
    if any(is_gap(v) for v in supplies.values()) or is_gap(has_fuel):
        return "todo"
    if supplies.get("oxygen") != 9:
        return [f"Oxygen should go from 12 to 9: `supplies[\\"oxygen\\"] - 3`. It's {supplies.get('oxygen')}."]
    if supplies.get("filters") != 6:
        return ["`supplies[\\"filters\\"]` should be 6."]
    if has_fuel is not False:
        return ["`has_fuel` should be `\\"fuel\\" in supplies`, which is `False` here."]
    """),
    task("4.2b", """
    The low-stock report, as a list. Make `reorder` a list of every item in
    `pantry` with **fewer than 10** left, in the order they appear. Then change
    the numbers and run it again.
    """, """
    pantry = {"oxygen": 12, "water": 40, "food": 8, "filters": 3}
    reorder = []
    # your loop here

    print(reorder)
    """, """
    want = [k for k in pantry if pantry[k] < 10]
    if reorder != want:
        if sorted(reorder) == sorted(want):
            return ["The right items, but in a different order. Go through `pantry` in order."]
        return [f"Items under 10 in `pantry` are {want}, but `reorder` is {reorder}. Loop over the keys, look up each value, and `append` the key."]
    """),
    task("4.2c", """
    Your booklet's Task 2.3. Count how many times each word appears in
    `words`, storing the counts in the dictionary `counts`, so that
    `counts["ice"]` is 3.
    """, """
    words = ["ice", "dust", "ice", "rock", "ice"]
    counts = {}
    # your loop here

    print(counts)
    """, """
    want = {}
    for w in words:
        want[w] = want.get(w, 0) + 1
    if counts != want:
        missing = [w for w in want if w not in counts]
        if missing:
            return [f"`counts` has no entry for `{missing[0]!r}`. The first time you meet a word, set its count to 1."]
        return [f"`counts` should be {want}, not {counts}."]
    """),
    task("4.2d", """
    Your booklet's stretch task. Write `total_stock(stock)` that returns the
    sum of every value in a stock dictionary.
    """, """
    def total_stock(stock):
        # your code here
        return ...
    """, """
    if is_gap(total_stock({"a": 1})):
        return "todo"
    for d in ({"oxygen": 12, "water": 40, "food": 25}, {}, {"x": 7}, {"a": 0, "b": 5}):
        if total_stock(dict(d)) != sum(d.values()):
            return [f"`total_stock({d})` gives {total_stock(dict(d))!r}, but the values add to {sum(d.values())}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 2 **Practice** tasks.
    """),
]
