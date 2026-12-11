# Workbook 4.3 — Sets. Booklet Lesson 3.
UNIT, NUMBER, SLUG = 4, 3, "sets"
TITLE = "Sets: crew skills"

INTRO = """
Today: **sets**, which hold each value once, in no order, and answer *is it
in there?* fast. Union, intersection and difference come straight from the
crew lists.
"""

CELLS = [
    md("""
    ## Try it

    The worked example from your booklet. Run it, then add `"Lee"` to `pilots`
    with `pilots.add("Lee")` before the `both` line. Who can go now?
    """),
    code("""
    pilots = {"Ava", "Sam", "Jo"}
    medics = {"Lee", "Jo", "Ava"}
    both = pilots & medics
    print(both)
    print(set(["ice", "ice", "dust"]))
    """),
    md("""
    | Code | Gives | Called |
    | --- | --- | --- |
    | `pilots \\| medics` | everyone in either | union |
    | `pilots & medics` | everyone in both | intersection |
    | `medics - pilots` | medics who aren't pilots | difference |
    | `"Lee" in medics` | `True` | membership |
    """),
    task("4.3a", """
    Your booklet's Task 3.1, in code. Replace each `...` with a set
    operation on `A` and `B`.
    """, """
    A = {1, 2, 3, 4}
    B = {3, 4, 5}
    in_either = ...     # A | B
    a_not_b = ...       # in A but not B
    b_not_a = ...       # in B but not A
    how_many = ...      # how many in A | B
    print(in_either, a_not_b, b_not_a, how_many)
    """, """
    if any(is_gap(v) for v in (in_either, a_not_b, b_not_a, how_many)):
        return "todo"
    if in_either != A | B:
        return ["`in_either` is the union: `A | B`."]
    if a_not_b != A - B:
        return ["`a_not_b` is the difference `A - B`."]
    if b_not_a != B - A:
        return ["`b_not_a` is `B - A`. Order matters for difference."]
    if how_many != len(A | B):
        return ["`how_many` should be `len(A | B)`."]
    """),
    task("4.3b", """
    How many **kinds** of sample are there? Make `kinds` the set of different
    samples, and `n_kinds` how many there are. Then add another sample to the
    list and run it again.
    """, """
    samples = ["ice", "rock", "ice", "dust", "rock"]
    kinds = ...
    n_kinds = ...
    print(len(samples), n_kinds)
    """, """
    if is_gap(kinds) or is_gap(n_kinds):
        return "todo"
    if kinds != set(samples):
        return ["`kinds` should be `set(samples)`: a set keeps each value once."]
    if n_kinds != len(set(samples)):
        return [f"There are {len(set(samples))} kinds, but `n_kinds` is {n_kinds}."]
    """),
    task("4.3c", """
    Your booklet's Task 3.3. Make `exactly_one` the set of crew on **exactly
    one** of the two shifts: on one or the other, but not both.
    """, """
    day_shift = {"Ava", "Lee", "Sam", "Kai"}
    night_shift = {"Jo", "Lee", "Mo", "Kai"}
    exactly_one = ...
    print(exactly_one)
    """, """
    if is_gap(exactly_one):
        return "todo"
    want = (day_shift | night_shift) - (day_shift & night_shift)
    if exactly_one == day_shift | night_shift:
        return ["That's everyone on either shift. Take away the crew on *both*: `(day | night) - (day & night)`."]
    if exactly_one == day_shift & night_shift:
        return ["That's the crew on both shifts: the opposite of what's wanted."]
    if exactly_one != want:
        return [f"`exactly_one` should be {sorted(want)} (in any order), not {sorted(exactly_one) if isinstance(exactly_one, set) else exactly_one}."]
    """),
    task("4.3d", """
    Write `unique_in_order(items)` that returns a **list** of the items with
    repeats removed, keeping the order they first appear. Use a set to
    remember what you've already seen.
    """, """
    def unique_in_order(items):
        # your code here
        return ...
    """, """
    if is_gap(unique_in_order([1])):
        return "todo"
    for items in (["ice", "rock", "ice", "dust", "rock"], [], [3, 3, 3], [1, 2, 3], ["b", "a", "b", "c", "a"]):
        want = list(dict.fromkeys(items))
        got = unique_in_order(list(items))
        if got != want:
            if isinstance(got, set):
                return ["Return a *list*: a set has no order, and the task asks for the first-seen order."]
            return [f"`unique_in_order({items})` gives {got!r}, but should be {want}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 3 **Practice** tasks, including the
    stretch question on why `in` is faster for a set.
    """),
]
