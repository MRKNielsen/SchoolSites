# Workbook 5.6 — Bubble sort. Booklet Lesson 6.
UNIT, NUMBER, SLUG = 5, 6, "bubble-sort"
TITLE = "Bubble sort"

INTRO = """
Today: **bubble sort**. Compare neighbours, swap any pair in the wrong order,
and after each pass the largest item left has bubbled to the end. A **flag**
lets it stop early once a pass makes no swaps.
"""

CELLS = [
    md("""
    ## Try it

    The booklet's Python, printing after each pass. Run it, then try `[3, 1, 2]`,
    the We do. On which pass does it stop early?
    """),
    code("""
    def bubble_demo(L):
        for end in range(len(L) - 1, 0, -1):
            swapped = False
            for i in range(end):
                if L[i] > L[i + 1]:
                    L[i], L[i + 1] = L[i + 1], L[i]
                    swapped = True
            print("pass ->", L, "(swaps)" if swapped else "(no swaps: stop)")
            if not swapped:
                break

    bubble_demo([5, 1, 4, 2, 8])
    """),
    task("5.6a", """
    Write `bubble_sort(L)`, sorting in place, **with** the early stop. Fill
    the gaps: the swap, and setting the flag.
    """, """
    def bubble_sort(L):
        for end in range(len(L) - 1, 0, -1):
            swapped = False
            for i in range(end):
                if L[i] > L[i + 1]:
                    L[i], L[i + 1] = ...
                    swapped = ...
            if not swapped:
                break
    """, """
    for lst in ([6, 3, 8, 2, 5], [5, 1, 4, 2, 8], [], [7], [1, 2, 3], [5, 4, 3, 2, 1], [3, 1, 3, 1]):
        work = list(lst)
        bubble_sort(work)
        if work != sorted(lst):
            return [f"After `bubble_sort`, {lst} became {work}, not {sorted(lst)}."]
    """),
    task("5.6b", """
    How many passes? Write `count_passes(L)`: bubble sort a copy of `L` with
    the early stop, and return how many passes it ran, **including** the
    final pass that made no swaps. `[5, 1, 4, 2, 8]` takes 3; an already
    sorted list takes 1.
    """, """
    def count_passes(L):
        work = list(L)
        passes = 0
        # your code here

        return passes
    """, """
    def ref(L):
        w, p = list(L), 0
        for end in range(len(w) - 1, 0, -1):
            p += 1
            sw = False
            for i in range(end):
                if w[i] > w[i + 1]:
                    w[i], w[i + 1] = w[i + 1], w[i]; sw = True
            if not sw:
                break
        return p
    for lst in ([5, 1, 4, 2, 8], [1, 2, 3, 4], [6, 3, 8, 2, 5], [5, 4, 3, 2, 1], [], [9]):
        if count_passes(list(lst)) != ref(lst):
            return [f"`count_passes({lst})` gives {count_passes(list(lst))}, but bubble sort with the early stop runs {ref(lst)} pass(es)."]
    """),
    task("5.6c", """
    Your booklet's Task 6.2, and more. Write `count_swaps(L)` returning how
    many swaps bubble sort makes in total. Then set `reversed_swaps` to the
    count for `[5, 4, 3, 2, 1]`.
    """, """
    def count_swaps(L):
        # your code here
        return ...

    reversed_swaps = ...
    """, """
    def ref(L):
        w, s = list(L), 0
        for end in range(len(w) - 1, 0, -1):
            for i in range(end):
                if w[i] > w[i + 1]:
                    w[i], w[i + 1] = w[i + 1], w[i]; s += 1
        return s
    if is_gap(reversed_swaps) or is_gap(count_swaps([1])):
        return "todo"
    for lst in ([5, 4, 3, 2, 1], [5, 1, 4, 2, 8], [1, 2, 3], []):
        if count_swaps(list(lst)) != ref(lst):
            return [f"`count_swaps({lst})` gives {count_swaps(list(lst))}, but there are {ref(lst)} swaps."]
    if reversed_swaps != 10:
        return ["`reversed_swaps` should be `count_swaps([5, 4, 3, 2, 1])`."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 6 **Practice** tasks.
    """),
]
