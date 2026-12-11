# Workbook 5.1 — Linear search. Booklet Lesson 1.
UNIT, NUMBER, SLUG = 5, 1, "linear-search"
TITLE = "Linear search"

INTRO = """
Today: **linear search**, checking every item one by one, and counting how
many **comparisons** it takes. The checks run your functions on lists of
their own, including the awkward ones.
"""

CELLS = [
    md("""
    ## Try it

    The worked example from your booklet: find sample 31. Change `target` to
    26, then to 50. How many comparisons each time?
    """),
    code("""
    L = [17, 42, 8, 31, 26]
    target = 31
    for i in range(len(L)):
        print(f"L[{i}] = {L[i]}?")
        if L[i] == target:
            print("found at", i)
            break
    """),
    task("5.1a", """
    Your booklet's Task 1.2. Finish `linear_search(L, target)`: return the
    position of `target`, or `-1` if it isn't there.
    """, """
    def linear_search(L, target):
        for i in range(len(L)):
            if ...:
                return ...
        return ...
    """, """
    for lst, t in (([17, 42, 8, 31, 26], 31), ([17, 42, 8, 31, 26], 17), ([17, 42, 8, 31, 26], 26),
                   ([17, 42, 8, 31, 26], 50), ([], 3), ([5, 5, 5], 5)):
        want = lst.index(t) if t in lst else -1
        got = linear_search(list(lst), t)
        if got != want:
            return [f"`linear_search({lst}, {t})` gives {got!r}, but should be {want}."]
    """),
    task("5.1b", """
    Count the work. Write `count_comparisons(L, target)`: it does a linear
    search and returns **how many comparisons** it made. Searching
    `[17, 42, 8, 31, 26]` for 31 makes 4. Then try a missing target.
    """, """
    def count_comparisons(L, target):
        comparisons = 0
        # your loop here

        return comparisons

    print(count_comparisons([17, 42, 8, 31, 26], 31))
    """, """
    for lst, t in (([17, 42, 8, 31, 26], 31), ([17, 42, 8, 31, 26], 17), ([17, 42, 8, 31, 26], 50),
                   ([], 1), (list(range(100)), 99)):
        want = lst.index(t) + 1 if t in lst else len(lst)
        got = count_comparisons(list(lst), t)
        if got != want:
            return [f"Searching {lst if len(lst) < 8 else 'a list of ' + str(len(lst))} for {t} makes {want} comparison(s), but `count_comparisons` says {got}. Count each `==` test, and stop when you find it."]
    """),
    task("5.1c", """
    Your booklet's Task 1.3, measured. Make `archive` a list of 10,000 sample
    numbers (`list(range(10000))` will do), then set `worst` to the most
    comparisons a search of it can need, **found with your
    `count_comparisons`**, not worked out by hand.
    """, """
    archive = ...
    worst = ...
    print(worst)
    """, """
    if is_gap(archive) or is_gap(worst):
        return "todo"
    if len(archive) != 10000:
        return [f"`archive` has {len(archive)} items; it should have 10,000."]
    if worst != 10000:
        return [f"`worst` is {worst}. The worst case is the target being last, or not there at all."]
    """),
    task("5.1d", """
    Your booklet's stretch task. Write `count_target(L, target)` that returns
    how many times `target` appears. (How many comparisons does it always
    make? Answer that in your booklet.)
    """, """
    def count_target(L, target):
        # your code here
        return ...
    """, """
    if is_gap(count_target([1], 1)):
        return "todo"
    for lst, t in (([3, 1, 3, 2, 3], 3), ([], 4), ([1, 2], 9), ([7], 7)):
        if count_target(list(lst), t) != lst.count(t):
            return [f"`count_target({lst}, {t})` gives {count_target(list(lst), t)!r}, but {t} appears {lst.count(t)} time(s)."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 1 **Practice** tasks. Use
    `count_comparisons` to check your table for Task 1.1.
    """),
]
