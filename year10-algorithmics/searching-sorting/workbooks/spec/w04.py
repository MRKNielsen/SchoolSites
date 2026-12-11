# Workbook 5.4 — Selection sort. Booklet Lesson 4.
UNIT, NUMBER, SLUG = 5, 4, "selection-sort"
TITLE = "Selection sort"

INTRO = """
Today: **selection sort**. On each pass, find the smallest item in the
unsorted part and swap it to the front of that part.
"""

CELLS = [
    md("""
    ## Try it

    The booklet's Python, printing the list after each pass. Run it, then try
    the We do list, `[8, 3, 6, 1]`. `a, b = b, a` swaps two values in one line.
    """),
    code("""
    def selection_demo(L):
        for i in range(len(L) - 1):
            smallest = i
            for j in range(i + 1, len(L)):
                if L[j] < L[smallest]:
                    smallest = j
            L[i], L[smallest] = L[smallest], L[i]
            print("pass", i + 1, L)

    selection_demo([29, 10, 14, 37, 13])
    """),
    task("5.4a", """
    Write `selection_sort(L)` yourself, without copying **Try it**: it sorts
    `L` in place (it changes the list, and needn't return anything). The two
    gaps are the heart of it.
    """, """
    def selection_sort(L):
        for i in range(len(L) - 1):
            smallest = i
            for j in range(i + 1, len(L)):
                if ...:
                    smallest = j
            L[i], L[smallest] = L[smallest], L[i]
    """, """
    for lst in ([64, 25, 12, 22, 11], [29, 10, 14, 37, 13], [], [7], [1, 2, 3], [3, 2, 1], [3, 1, 3, 1]):
        work = list(lst)
        selection_sort(work)
        if work != sorted(lst):
            return [f"After `selection_sort`, {lst} became {work}, not {sorted(lst)}."]
    """),
    task("5.4b", """
    Your booklet's Task 4.1, done by the computer. Write
    `selection_passes(L)`: it sorts a **copy** of `L` and returns a list of
    the list after each pass. For `[64, 25, 12, 22, 11]` the first entry is
    `[11, 25, 12, 22, 64]`.
    """, """
    def selection_passes(L):
        work = list(L)
        passes = []
        # your code here: sort work, appending list(work) after each pass

        return passes
    """, """
    def ref(L):
        w, out = list(L), []
        for i in range(len(w) - 1):
            s = i
            for j in range(i + 1, len(w)):
                if w[j] < w[s]:
                    s = j
            w[i], w[s] = w[s], w[i]
            out.append(list(w))
        return out
    for lst in ([64, 25, 12, 22, 11], [8, 3, 6, 1], [1, 2], [5]):
        got = selection_passes(list(lst))
        if got != ref(lst):
            if got and got[0] is got[-1]:
                return ["Every entry is the same list. Append a *copy* each pass: `passes.append(list(work))`."]
            return [f"For {lst} the passes should be {ref(lst)}, not {got}."]
    """),
    task("5.4c", """
    Your booklet's stretch task. Write `selection_sort_desc(L)`, sorting from
    **largest to smallest**. One character changes.
    """, """
    def selection_sort_desc(L):
        for i in range(len(L) - 1):
            pick = i
            for j in range(i + 1, len(L)):
                if L[j] < L[pick]:
                    pick = j
            L[i], L[pick] = L[pick], L[i]
    """, """
    for lst in ([64, 25, 12, 22, 11], [1, 2, 3], [], [3, 1, 3]):
        work = list(lst)
        selection_sort_desc(work)
        if work != sorted(lst, reverse=True):
            return [f"{lst} became {work}, not {sorted(lst, reverse=True)}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 4 **Practice** tasks. Your
    `selection_passes` checks Task 4.1.
    """),
]
