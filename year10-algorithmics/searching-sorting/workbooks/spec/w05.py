# Workbook 5.5 — Insertion sort. Booklet Lesson 5.
UNIT, NUMBER, SLUG = 5, 5, "insertion-sort"
TITLE = "Insertion sort"

INTRO = """
Today: **insertion sort**, the way most people sort a hand of cards. Take the
next item (the **key**), shift bigger sorted items one place right, and drop
the key into the gap.
"""

CELLS = [
    md("""
    ## Try it

    The booklet's Python, printing after each key is placed. Run it, then try
    the We do list, `[5, 2, 4, 1]`. Which key shifts the most?
    """),
    code("""
    def insertion_demo(L):
        for i in range(1, len(L)):
            key = L[i]
            j = i - 1
            while j >= 0 and L[j] > key:
                L[j + 1] = L[j]
                j = j - 1
            L[j + 1] = key
            print("key", key, "->", L)

    insertion_demo([29, 10, 14, 37, 13])
    """),
    task("5.5a", """
    Write `insertion_sort(L)`, sorting `L` in place. Fill the three gaps: the
    loop condition that keeps shifting, the shift, and where the key lands.
    """, """
    def insertion_sort(L):
        for i in range(1, len(L)):
            key = L[i]
            j = i - 1
            while j >= 0 and ...:
                L[j + 1] = ...
                j = j - 1
            L[...] = key
    """, """
    for lst in ([31, 41, 59, 26, 53], [29, 10, 14, 37, 13], [], [7], [1, 2, 3], [3, 2, 1], [3, 1, 3, 1]):
        work = list(lst)
        insertion_sort(work)
        if work != sorted(lst):
            return [f"After `insertion_sort`, {lst} became {work}, not {sorted(lst)}."]
    """),
    task("5.5b", """
    Count the work. Write `count_shifts(L)`: it insertion-sorts a copy of `L`
    and returns the total number of **shifts**. `[1, 2, 3, 5, 4]` needs just
    1, which is why insertion sort is quick on nearly sorted lists.
    """, """
    def count_shifts(L):
        work = list(L)
        shifts = 0
        # your code here

        return shifts
    """, """
    def ref(L):
        w, s = list(L), 0
        for i in range(1, len(w)):
            k, j = w[i], i - 1
            while j >= 0 and w[j] > k:
                w[j + 1] = w[j]; j -= 1; s += 1
            w[j + 1] = k
        return s
    for lst in ([1, 2, 3, 5, 4], [29, 10, 14, 37, 13], [5, 2, 4, 1], [1, 2, 3], [], [3, 3, 3]):
        if count_shifts(list(lst)) != ref(lst):
            return [f"`count_shifts({lst})` gives {count_shifts(list(lst))}, but insertion sort makes {ref(lst)} shift(s)."]
    """),
    task("5.5c", """
    Your booklet's stretch task. Set `worst_five` to a list of 5 different
    numbers that makes insertion sort do the **most shifts possible**, and
    `most_shifts` to how many that is, found with `count_shifts`.
    """, """
    worst_five = ...
    most_shifts = ...
    """, """
    if is_gap(worst_five) or is_gap(most_shifts):
        return "todo"
    if len(worst_five) != 5 or len(set(worst_five)) != 5:
        return ["`worst_five` should be 5 different numbers."]
    if worst_five != sorted(worst_five, reverse=True):
        return ["Not the worst yet. Which order makes *every* key shift past *every* item before it?"]
    if most_shifts != 10:
        return [f"`most_shifts` is {most_shifts}. Use `count_shifts(worst_five)`."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 5 **Practice** tasks. Task 5.2 asks
    how many shifts `[1, 2, 3, 5, 4]` needs: you've measured it.
    """),
]
