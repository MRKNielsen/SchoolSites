# Workbook 4.6 — Queues. Booklet Lesson 6.
UNIT, NUMBER, SLUG = 4, 6, "queues"
TITLE = "Queues: airlock requests"

INTRO = """
Today: the **queue**, first in, first out. Python's `deque` adds at the back
with `append` and serves the front with `popleft`.
"""

CELLS = [
    md("""
    ## Try it

    From your booklet. Run it, then add `"Sam"` to the queue and serve twice
    more. What happens on the last one?
    """),
    code("""
    from collections import deque
    q = deque()
    q.append("Ava")       # enqueue
    q.append("Lee")       # enqueue
    first = q.popleft()   # dequeue: "Ava"
    print(first, list(q))
    """),
    task("4.6a", """
    Your booklet's Task 6.1, in code. Enqueue `"Jo"` and `"Kai"` on `requests`,
    dequeue into `served_1`, enqueue `"Mo"` and `"Ida"`, then dequeue into
    `served_2`.
    """, """
    requests = deque()
    # your code here

    served_1 = ...
    served_2 = ...
    print(served_1, served_2, list(requests))
    """, """
    if is_gap(served_1) or is_gap(served_2):
        return "todo"
    if served_1 != "Jo":
        return [f"`served_1` is {served_1!r}. Jo asked first, so Jo is served first: `requests.popleft()`."]
    if served_2 != "Kai":
        return [f"`served_2` is {served_2!r}. After Jo, the front of the queue is Kai."]
    if list(requests) != ["Mo", "Ida"]:
        return [f"The queue should end as `['Mo', 'Ida']`, not {list(requests)}."]
    """),
    task("4.6b", """
    Your booklet's stretch task, as a function. Write `serve_all(queue)`: it
    takes names off the front until the queue is empty and returns a list of
    lines like `Now serving Ava`. (Print them too, if you like.)
    """, """
    def serve_all(queue):
        lines = []
        # your loop here

        return lines
    """, """
    for names in (["Ava", "Lee", "Sam"], [], ["Jo"]):
        q2 = deque(names)
        out, got = output_of(serve_all, q2)
        want = [f"Now serving {n}" for n in names]
        if got != want:
            return [f"For a queue of {names}, `serve_all` returns {got!r}, but should return {want}."]
        if len(q2) != 0:
            return ["The queue should be empty afterwards: take each name off with `popleft()`."]
    """),
    task("4.6c", """
    Your booklet's Task 6.3. Crew request the airlock at the minutes in
    `arrivals` (in order), and each use takes `use` minutes. Write
    `finish_times(arrivals, use)` returning when each one finishes. Someone
    who arrives while the airlock is busy waits for it.
    """, """
    def finish_times(arrivals, use):
        free_at = 0
        finishes = []
        # your loop here

        return finishes

    print(finish_times([0, 1, 1, 5], 3))
    """, """
    def ref(arr, u):
        free, out = 0, []
        for a in arr:
            start = max(a, free)
            free = start + u
            out.append(free)
        return out
    for arr, u in (([0, 1, 1, 5], 3), ([0, 1, 2], 2), ([0, 10, 20], 3), ([], 4), ([5], 1)):
        got = finish_times(list(arr), u)
        if got != ref(arr, u):
            return [f"`finish_times({arr}, {u})` gives {got}, but should be {ref(arr, u)}. Each person starts at their arrival or when the airlock is free, whichever is *later*."]
    """),
    task("4.6d", """
    The commander wants to know how fair the airlock is. Write
    `average_wait(arrivals, use)`: the average number of minutes people wait
    between arriving and starting. Return 0 when nobody comes.
    """, """
    def average_wait(arrivals, use):
        # your code here
        return ...
    """, """
    def ref(arr, u):
        free, waits = 0, []
        for a in arr:
            start = max(a, free)
            waits.append(start - a)
            free = start + u
        return sum(waits) / len(waits) if waits else 0
    if is_gap(average_wait([0], 1)):
        return "todo"
    for arr, u in (([0, 1, 2], 2), ([0, 1, 1, 5], 3), ([0, 10], 3), ([], 3)):
        got = average_wait(list(arr), u)
        if got is None or abs(got - ref(arr, u)) > 1e-9:
            return [f"`average_wait({arr}, {u})` gives {got!r}, but should be {ref(arr, u)}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 6 **Practice** tasks. Check your answer
    to Task 6.3 against your `finish_times`.
    """),
]
