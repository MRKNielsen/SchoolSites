# Workbook 5.8 — Testing algorithms. Booklet Lesson 8.
UNIT, NUMBER, SLUG = 5, 8, "testing-algorithms"
TITLE = "Testing algorithms"

INTRO = """
Today you **break** sorts. Three of them below each look fine on a typical
list but have one bug. Your test lists have to catch all three.
"""

CELLS = [
    md("""
    ## Five lists to test every sort

    | Test | Example | Catches |
    | --- | --- | --- |
    | Empty | `[]` | loops or indexes that assume an item |
    | One item | `[7]` | off-by-one loop limits |
    | Already sorted | `[1, 2, 3, 4]` | wasted work; early stop |
    | Reversed | `[4, 3, 2, 1]` | the worst case |
    | Duplicates | `[3, 1, 3, 1]` | `<` where `<=` was meant |

    ## Try it: three suspect sorts

    Each returns a new sorted list. On a typical list all three look right.
    Run the cell. (One of them loops for ever on some lists: this page stops it
    after half a million steps, so that's safe to try.)
    """),
    code("""
    def sort_a(L):
        work = list(L)
        first = work[0]
        for i in range(1, len(work)):
            key, j = work[i], i - 1
            while j >= 0 and work[j] > key:
                work[j + 1] = work[j]
                j = j - 1
            work[j + 1] = key
        return work

    def sort_b(L):
        work = list(L)
        for i in range(1, len(work) - 1):
            key, j = work[i], i - 1
            while j >= 0 and work[j] > key:
                work[j + 1] = work[j]
                j = j - 1
            work[j + 1] = key
        return work

    def sort_c(L):
        work = list(L)
        while True:
            swapped = False
            for i in range(len(work) - 1):
                if work[i] >= work[i + 1]:
                    work[i], work[i + 1] = work[i + 1], work[i]
                    swapped = True
            if not swapped:
                return work

    print(sort_a([5, 2, 9, 1]), sort_b([5, 2, 9, 1]), sort_c([5, 2, 9, 1]))
    """),
    task("5.8a", """
    Write a list of test lists, `sort_tests`, that makes **each** of the three
    sorts fail at least once. The cell shows which sorts each test catches.
    Then, in your booklet, say what each bug is.
    """, """
    sort_tests = [
        [5, 2, 9, 1],
        # add your test lists here
    ]

    def outcome(sort_fn, L):
        try:
            return "ok" if sort_fn(L) == sorted(L) else "WRONG"
        except Exception as e:
            return type(e).__name__
    for t in sort_tests:
        print(t, [outcome(f, t) for f in (sort_a, sort_b, sort_c)])
    """, """
    def fails(fn, L):
        try:
            return fn(list(L)) != sorted(L)
        except Exception:
            return True
    caught = {name: any(fails(fn, t) for t in sort_tests)
              for name, fn in (("sort_a", sort_a), ("sort_b", sort_b), ("sort_c", sort_c))}
    missed = [n for n, c in caught.items() if not c]
    if missed:
        hints = {"sort_a": "Which list has no `work[0]`?", "sort_b": "Look at its loop's range: which item never gets placed?",
                 "sort_c": "Look at its `>=`: what happens to two equal neighbours?"}
        return [f"Nothing catches `{missed[0]}` yet. {hints[missed[0]]}"]
    """),
    task("5.8b", """
    Your booklet's stretch task, part 1. Write `is_sorted(L)`: `True` if every
    item is less than or equal to the next.
    """, """
    def is_sorted(L):
        # your code here
        return ...
    """, """
    if is_gap(is_sorted([1])):
        return "todo"
    for lst, want in (([1, 2, 3], True), ([3, 1], False), ([], True), ([7], True), ([2, 2, 2], True), ([1, 3, 2, 4], False), ([1, 2, 1], False)):
        if is_sorted(list(lst)) is not want:
            return [f"`is_sorted({lst})` gives {is_sorted(list(lst))!r}, but should be {want}."]
    """),
    task("5.8c", """
    Part 2: automatic testing. Write `random_test(sort_fn, trials)`: make
    `trials` random lists (any lengths from 0 to 8, values from 1 to 5, using
    `random.randint`), sort each with `sort_fn`, and return `False` as soon as
    one result isn't sorted **or doesn't hold the same items**; otherwise
    `True`. Treat a crash as a failure too.
    """, """
    import random

    def random_test(sort_fn, trials):
        # your code here
        return ...
    """, """
    if is_gap(random_test(sorted, 1)):
        return "todo"
    if random_test(sorted, 200) is not True:
        return ["Python's own `sorted` should pass: is something wrong with your checks?"]
    def loses(L):
        return sorted(set(L))
    def no_sort(L):
        return list(L)
    if random_test(no_sort, 200) is not False:
        return ["A 'sort' that does nothing should fail. Check each result with `is_sorted`."]
    if random_test(loses, 200) is not False:
        return ["A 'sort' that drops duplicates should fail: check the result holds the same items, e.g. `sorted(result) == sorted(L)`."]
    if random_test(sort_a, 300) is not False:
        return ["`sort_a` crashes on an empty list, so it should fail. Catch errors with `try`/`except`, and include length 0."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 8 **Practice** tasks. Task 8.3 asks
    what makes a sort loop for ever on duplicates: you've seen it in `sort_c`.
    """),
]
