# Workbook 3.8 — for loops and the Caesar cipher. Booklet Lesson 8.
UNIT, NUMBER, SLUG = 3, 8, "for-loops-caesar"
TITLE = "for loops and the Caesar cipher"

INTRO = """
Today: `for` loops, `range`, and the Caesar cipher from Unit 1, now done by
the computer.

**One marimo rule that bites with loops:** a loop's variable is a name like
any other, so each loop needs its own (`ch`, `letter`, `k`...). If marimo says
a name is *defined in another cell*, rename it.
"""

CELLS = [
    md("""
    ## Try it: range

    Run it, then change the numbers in each `range` and predict before you run.
    """),
    code("""
    print(list(range(5)))
    print(list(range(1, 6)))
    print(list(range(0, 20, 5)))
    """),
    md("""
    `range(5)` gives 0, 1, 2, 3, 4: it stops **before** 5. `list(...)` just
    lets you see them all at once.

    ## Try it: the Caesar cipher

    The worked example from your booklet. `ord("A")` is 65 and `chr(65)` is
    `"A"`, as in ASCII. `%` gives the remainder, so Z wraps round to A.
    Change `message` to `"ZOO"`. Was your We do answer right?
    """),
    code("""
    message = "MARS"
    secret = ""
    for ch in message:
        n = (ord(ch) - 65 + 3) % 26
        secret = secret + chr(n + 65)
    print(secret)
    """),
    task("3.8a", """
    The accumulator pattern. This should add up the sols from 1 to `last_sol`
    in `sol_total`: 1 + 2 + ... + 10 is 55. Run it: it gives 45. Fix the
    `range`, then try other values of `last_sol`.
    """, """
    last_sol = 10
    sol_total = 0
    for s in range(1, last_sol):
        sol_total = sol_total + s
    print(sol_total)
    """, """
    want = last_sol * (last_sol + 1) // 2
    if sol_total == want - last_sol:
        return [f"`sol_total` is {sol_total}: it stopped one short. `range` stops *before* its end number, so use `last_sol + 1`."]
    if sol_total != want:
        return [f"`sol_total` is {sol_total}, but 1 + 2 + ... + {last_sol} is {want}."]
    """),
    task("3.8b", """
    Count the letter `"E"` in `word` and store the count in `e_count`.
    Then change `word` to `"PEREGRINE"` and run again.
    """, """
    word = "KEPLER"
    e_count = 0
    # Your for loop here.

    print(e_count)
    """, """
    if e_count != word.count("E"):
        return [f"`{word}` has {word.count('E')} E's, but `e_count` is {e_count}. Add 1 inside an `if letter == \\"E\\":`."]
    """),
    task("3.8c", """
    Your booklet's Task 8.3: the 5 times table from `5 x 1 = 5` to
    `5 x 10 = 50`, one line each. Print each line, and also add it to the list
    `table` with `table.append(line)` (lists are coming in Lesson 12; `append`
    just adds one more to the end).
    """, """
    table = []
    # Your for loop here.

    """, """
    want = [f"5 x {k} = {5 * k}" for k in range(1, 11)]
    if len(table) != 10:
        return [f"`table` has {len(table)} lines. It should have 10, from `5 x 1` to `5 x 10`: `range(1, 11)`."]
    for got, ok in zip(table, want):
        if got != ok:
            return [f"One line is `{got}`, but it should be `{ok}`. Check the spaces and the `x`."]
    """),
    task("3.8d", """
    The probe sends `"KHOOR"`, encrypted with an unknown key. Decrypt it with
    every key from 1 to 25, adding each attempt to `attempts`, and print them
    all. Then set `real_message` to the one that makes sense.
    """, """
    probe = "KHOOR"
    attempts = []
    # Your loops here. (A loop inside a loop, each with its own name.)

    real_message = ...
    """, """
    def shift(text, k):
        return "".join(chr((ord(c) - 65 - k) % 26 + 65) for c in text)
    want = [shift(probe, k) for k in range(1, 26)]
    if attempts != want:
        if sorted(attempts) == sorted(want):
            return ["All 25 are there, but in a different order. Go through the keys from 1 to 25."]
        return [f"`attempts` should hold 25 decryptions, starting `{want[0]}`, `{want[1]}`... Shift each letter *back* by the key."]
    if is_gap(real_message):
        return "todo"
    if real_message != "HELLO":
        return ["Read through `attempts` again: one of them is a real word."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the **Practice** tasks for Lesson 8.
    """),
]
