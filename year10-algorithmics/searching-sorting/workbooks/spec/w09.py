# Workbook 5.9 — Divide and conquer (stretch). Booklet Lesson 9.
UNIT, NUMBER, SLUG = 5, 9, "divide-and-conquer"
TITLE = "Divide and conquer (stretch)"

INTRO = """
This is a **stretch** workbook: everything in it goes beyond what CAT 3 asks.
Today you write **merge**, then **merge sort**, and your first **recursive**
function: one that calls itself on a smaller piece of the problem.
"""

CELLS = [
    md("""
    ## Try it: a recursive function

    `countdown` calls itself with a smaller number each time, until it reaches
    the **base case**, 0, which doesn't call itself. Without a base case it
    would never stop.
    """),
    code("""
    def countdown(n):
        if n == 0:
            print("Launch")
            return
        print(n)
        countdown(n - 1)

    countdown(3)
    """),
    task("5.9a", """
    Write `merge(a, b)`: both lists are sorted; return one sorted list of all
    their items. Keep comparing the fronts and take the smaller. When one list
    runs out, add the rest of the other. `merge([2, 9, 15], [4, 5, 20])` is
    `[2, 4, 5, 9, 15, 20]`.
    """, """
    def merge(a, b):
        out = []
        i, j = 0, 0
        while i < len(a) and j < len(b):
            # take the smaller front item
            ...
        # add whatever is left of a and of b

        return out
    """, """
    for a, b in (([2, 9, 15], [4, 5, 20]), ([3, 7], [1, 9]), ([1, 6, 8], [2, 3, 9]), ([], [1, 2]), ([4], []), ([], []), ([1, 1], [1])):
        got = merge(list(a), list(b))
        if got != sorted(a + b):
            return [f"`merge({a}, {b})` gives {got}, but should be {sorted(a + b)}. Don't forget the leftovers when one list runs out."]
    """),
    task("5.9b", """
    Now `merge_sort(L)`, returning a new sorted list. **Base case:** a list of
    0 or 1 items is already sorted. **Otherwise:** split it in half, merge-sort
    each half (that's the recursion), and `merge` the two results.
    """, """
    def merge_sort(L):
        if len(L) <= 1:
            return list(L)
        mid = len(L) // 2
        # your code here
        return ...
    """, """
    if is_gap(merge_sort([2, 1])):
        return "todo"
    for lst in ([38, 27, 43, 3], [5, 2, 8, 1, 9, 3, 7, 4], [], [7], [3, 1, 3, 1], list(range(20, 0, -1))):
        got = merge_sort(list(lst))
        if got != sorted(lst):
            return [f"`merge_sort({lst})` gives {got}, but should be {sorted(lst)}."]
    """),
    task("5.9c", """
    Divide and conquer without sorting. Write `biggest(L)` recursively: the
    biggest of a one-item list is that item; otherwise it's the larger of the
    biggest of each half. No loops and no `max` on the whole list.
    """, """
    def biggest(L):
        # your code here
        return ...
    """, """
    if is_gap(biggest([1])):
        return "todo"
    for lst in ([3, 9, 2], [7], [-5, -1, -9], [4, 4, 1, 8, 2], list(range(40))):
        if biggest(list(lst)) != max(lst):
            return [f"`biggest({lst if len(lst) < 10 else 'list(range(40))'})` gives {biggest(list(lst))!r}, but should be {max(lst)}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 9 **Practice** tasks. Your `merge`
    checks Task 9.1.
    """),
]
