# Workbook 5.2 — Binary search. Booklet Lesson 2.
UNIT, NUMBER, SLUG = 5, 2, "binary-search"
TITLE = "Binary search"

INTRO = """
Today: **binary search**, which throws away half of what's left with every
comparison, as long as the list is **sorted**.
"""

CELLS = [
    md("""
    ## Try it

    A trace of the worked example: find 42 in a sorted list. Change `target`
    to 8, the We do from your booklet. Does the trace match yours?
    """),
    code("""
    S = [3, 8, 15, 21, 30, 42, 57]
    target = 42
    low, high = 0, len(S) - 1
    while low <= high:
        mid = (low + high) // 2
        print(f"low {low}, high {high}, mid {mid}, S[mid] = {S[mid]}")
        if S[mid] == target:
            print("found at", mid)
            break
        elif S[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    """),
    task("5.2a", """
    Your booklet's Task 2.3. Finish `binary_search(L, target)` from the
    pseudocode: return the position of `target` in the sorted list `L`, or
    `-1` if it isn't there.
    """, """
    def binary_search(L, target):
        low = 0
        high = len(L) - 1
        while low <= high:
            mid = (low + high) // 2
            if L[mid] == target:
                return mid
            elif L[mid] < target:
                low = ...
            else:
                high = ...
        return -1
    """, """
    big = list(range(0, 300, 3))
    for lst, t in (([3, 8, 15, 21, 30, 42, 57], 42), ([3, 8, 15, 21, 30, 42, 57], 3), ([3, 8, 15, 21, 30, 42, 57], 57),
                   ([3, 8, 15, 21, 30, 42, 57], 20), ([2, 9, 14, 23, 31, 47, 52, 64, 77, 90], 5), ([], 1), ([7], 7), (big, 297), (big, 1)):
        want = lst.index(t) if t in lst else -1
        got = binary_search(list(lst), t)
        if got != want:
            return [f"`binary_search({lst if len(lst) < 11 else 'list(range(0, 300, 3))'}, {t})` gives {got!r}, but should be {want}. `low` and `high` move *past* `mid`: `mid + 1` and `mid - 1`."]
    """),
    task("5.2b", """
    How much faster? Write `binary_steps(L, target)` that returns how many
    times binary search compares `L[mid]` with the target (count each pass of
    the loop once). Then set `steps_1000` to `binary_steps` for the **last**
    item of `list(range(1000))`. Compare it with linear search's 1000.
    """, """
    def binary_steps(L, target):
        steps = 0
        # your code here

        return steps

    steps_1000 = ...
    print(steps_1000)
    """, """
    def ref(L, t):
        lo, hi, s = 0, len(L) - 1, 0
        while lo <= hi:
            m = (lo + hi) // 2
            s += 1
            if L[m] == t:
                return s
            if L[m] < t:
                lo = m + 1
            else:
                hi = m - 1
        return s
    if is_gap(steps_1000):
        return "todo"
    for lst, t in (([3, 8, 15, 21, 30, 42, 57], 42), ([3, 8, 15, 21, 30, 42, 57], 8), ([3, 8, 15, 21, 30, 42, 57], 99), ([], 4), (list(range(1000)), 999)):
        if binary_steps(list(lst), t) != ref(lst, t):
            return [f"Searching {lst if len(lst) < 8 else 'list(range(1000))'} for {t} takes {ref(lst, t)} step(s), but `binary_steps` says {binary_steps(list(lst), t)}."]
    if steps_1000 != ref(list(range(1000)), 999):
        return [f"`steps_1000` should be `binary_steps(list(range(1000)), 999)`, which is {ref(list(range(1000)), 999)}."]
    """),
    task("5.2c", """
    Your booklet's Task 2.2, as evidence. Set `unsorted_result` to what
    `binary_search` gives when searching `[30, 4, 17, 8, 25]` for 30, and
    `true_position` to where 30 really is. They differ: explain why in your
    booklet.
    """, """
    unsorted_result = ...
    true_position = ...
    print(unsorted_result, true_position)
    """, """
    if is_gap(unsorted_result) or is_gap(true_position):
        return "todo"
    if true_position != 0:
        return ["`true_position`: 30 is the first item, position 0."]
    if unsorted_result != binary_search([30, 4, 17, 8, 25], 30):
        return ["`unsorted_result` should be `binary_search([30, 4, 17, 8, 25], 30)`: run it, don't predict it."]
    """),
    task("5.2d", """
    A sorted list can hold the same value more than once. Write
    `first_position(L, target)`, a binary search that returns the **first**
    position of `target` (or `-1`). Hint: when you find it, remember where,
    and keep searching to the left.
    """, """
    def first_position(L, target):
        # your code here
        return ...
    """, """
    if is_gap(first_position([1], 1)):
        return "todo"
    for lst, t in (([1, 2, 2, 2, 3], 2), ([5, 5, 5, 5], 5), ([1, 3, 5], 4), ([], 2), ([2, 4, 4], 4), ([1, 1, 2], 1)):
        want = lst.index(t) if t in lst else -1
        if first_position(list(lst), t) != want:
            return [f"`first_position({lst}, {t})` gives {first_position(list(lst), t)!r}, but should be {want}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 2 **Practice** tasks. Check your trace
    for Task 2.1 by changing **Try it** to search for 64 in the Task 2.1 list.
    """),
]
