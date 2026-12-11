# Workbook 4.10 — Practice for CAT 2. Booklet Lesson 10.
UNIT, NUMBER, SLUG = 4, 10, "practice-cat-2"
TITLE = "Practice for CAT 2"

INTRO = """
CAT 2 is a workbook like this one: write, test and fix short programs using
decisions, loops, functions, lists, dictionaries and a class, then explain
your code to your teacher.

**One difference:** in the CAT there are no boxes telling you how you're
going. So practise the habit now. After each task, add a line that **calls
your function with your own test values**, and check the answer yourself
*before* you look at the box.
"""

CELLS = [
    task("4.10a", """
    Your booklet's Task 10.2, as a function. Write `steps_to_one(n)`: while `n`
    isn't 1, halve it if it's even (`n // 2`), otherwise make it `3 * n + 1`.
    Return how many steps it takes. `steps_to_one(10)` is 6.
    """, """
    def steps_to_one(n):
        steps = 0
        # your loop here

        return steps

    print(steps_to_one(10))
    """, """
    def ref(n):
        s = 0
        while n != 1:
            n = n // 2 if n % 2 == 0 else 3 * n + 1
            s += 1
        return s
    for n in (10, 1, 2, 3, 7, 27):
        if steps_to_one(n) != ref(n):
            return [f"`steps_to_one({n})` gives {steps_to_one(n)}, but should be {ref(n)}."]
    """),
    task("4.10b", """
    Your booklet's Task 10.3. `biggest` should return the largest **value** in
    a dictionary, but it has two bugs: one makes it crash, and one gives a
    wrong answer when every value is negative. Fix both.
    """, """
    def biggest(d):
        best = 0
        for k in d:
            if d[k] > best:
                best = k
        return best
    """, """
    for d in ({"a": 3, "b": 9, "c": 5}, {"x": 7}, {"a": -4, "b": -2}, {"a": 5, "b": 5}, {"p": 0, "q": -1}):
        got = biggest(dict(d))
        if got != max(d.values()):
            hint = " Every value here is negative, so starting `best` at 0 means nothing beats it." if max(d.values()) < 0 else ""
            return [f"`biggest({d})` gives {got!r}, but the largest value is {max(d.values())}.{hint}"]
    """),
    task("4.10c", """
    Your booklet's Task 10.4. Write `crew_on(shift, roster)`: it returns a
    list of the names whose value in the dictionary `roster` equals `shift`,
    in the order they appear.
    """, """
    def crew_on(shift, roster):
        # your code here
        return ...

    print(crew_on("day", {"Ava": "day", "Lee": "night", "Sam": "day"}))
    """, """
    r = {"Ava": "day", "Lee": "night", "Sam": "day", "Jo": "night", "Kai": "day"}
    if is_gap(crew_on("day", r)):
        return "todo"
    for sh in ("day", "night", "dawn"):
        want = [n for n in r if r[n] == sh]
        if crew_on(sh, dict(r)) != want:
            return [f"`crew_on({sh!r}, roster)` gives {crew_on(sh, dict(r))!r}, but should be {want}."]
    if crew_on("day", {}) != []:
        return ["An empty roster should give an empty list."]
    """),
    task("4.10d", """
    **A class.** Write `Inventory`, which keeps stock in a dictionary inside it:

    - `add(item, n)` adds `n` of `item` (starting from 0 if it's new);
    - `take(item, n)` removes `n` and returns `True`, or, if there aren't
      enough, changes nothing and returns `False`;
    - `count(item)` returns how many there are (0 if it's never been added).
    """, """
    class Inventory:
        def __init__(self):
            self.stock = {}

        # add, take and count here
    """, """
    inv = Inventory()
    for m in ("add", "take", "count"):
        if not hasattr(inv, m):
            return [f"`Inventory` has no `{m}` method yet."]
    if inv.count("water") != 0:
        return ["`count` of something never added should be 0: use `self.stock.get(item, 0)`."]
    inv.add("water", 10); inv.add("water", 5); inv.add("food", 3)
    if inv.count("water") != 15:
        return [f"After adding 10 and 5 water, `count` gives {inv.count('water')}, not 15."]
    if inv.take("water", 4) is not True or inv.count("water") != 11:
        return ["Taking 4 of 15 water should return `True` and leave 11."]
    if inv.take("food", 9) is not False:
        return ["Taking 9 food when there are only 3 should return `False`."]
    if inv.count("food") != 3:
        return ["A `take` that fails should change nothing: food should still be 3."]
    if inv.take("fuel", 1) is not False:
        return ["Taking something that was never added should return `False`, not crash."]
    other = Inventory()
    if other.count("water") != 0:
        return ["Each inventory should have its own stock: make the dictionary in `__init__`."]
    """),
    task("4.10e", """
    Your booklet's stretch task. Write a test table for `biggest` as a list of
    `(dictionary, expected)`: at least **four** tests, including a single
    item, every value negative, and two equal largest values. The cell runs
    them on your fixed `biggest`, so do 4.10b first.
    """, """
    biggest_tests = [
        ({"a": 3, "b": 9, "c": 5}, 9),
        # add your tests here
    ]
    for d, expected in biggest_tests:
        print("PASS" if biggest(d) == expected else "FAIL", d, expected)
    """, """
    if len(biggest_tests) < 4:
        return [f"You have {len(biggest_tests)} test(s). Write at least four."]
    for d, exp in biggest_tests:
        if not d:
            return ["An empty dictionary has no largest value: leave that one out, or say what you'd expect and why in a comment."]
        if exp != max(d.values()):
            return [f"Check `({d}, {exp})`: the largest value is {max(d.values())}."]
    if not any(len(d) == 1 for d, _ in biggest_tests):
        return ["Add a test with a single item."]
    if not any(max(d.values()) < 0 for d, _ in biggest_tests):
        return ["Add a test where every value is negative: that's the bug from 4.10b."]
    if not any(list(d.values()).count(max(d.values())) > 1 for d, _ in biggest_tests):
        return ["Add a test with two equal largest values."]
    """, stars=1),
    md("""
    ## Before you finish

    Practise the conference: for one function you wrote today, say out loud
    what each line does, what would happen with a value of 0, and how you
    tested it. Then tick the revision checklist in your booklet.
    """),
]
