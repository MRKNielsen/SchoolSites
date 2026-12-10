# Workbook 3.5 — Decisions. Booklet Lesson 5.
UNIT, NUMBER, SLUG = 3, 5, "decisions"
TITLE = "Decisions"

INTRO = """
Today your programs **decide**, with `if`, `elif` and `else`. Every check
below works out the right answer from *your* values, so change them and run
again: if the box stays green, your decision works for that value too.
"""

CELLS = [
    md("""
    ## Try it

    The worked example from your booklet. Run it, then change `battery` to 50,
    then 19, then 10. Does each message match what you wrote in the We do?
    """),
    code("""
    battery = 35
    if battery < 20:
        print("Return to base")
    elif battery < 50:
        print("Short trips only")
    else:
        print("Full mission")
    """),
    md("""
    `==` asks *are these equal?* (one `=` stores a value). `!=` means *not
    equal*. Python checks the conditions from the top, and the **first** true
    one runs. The colon and the indent are required.
    """),
    task("3.5a", """
    The oxygen alarm. Replace each `...` with the message for that case:
    `"ALARM"` below 19.5, `"Too rich"` above 23.5, otherwise `"Normal"`.
    Then try `oxygen` at 15, 21 and 25.
    """, """
    oxygen = 18.2
    if oxygen < 19.5:
        air = ...
    elif oxygen > 23.5:
        air = ...
    else:
        air = ...
    print(air)
    """, """
    if is_gap(air):
        return "todo"
    want = "ALARM" if oxygen < 19.5 else "Too rich" if oxygen > 23.5 else "Normal"
    if air != want:
        return [f"With oxygen at {oxygen}, `air` is `{air!r}` but should be `{want!r}`. Check the spelling and capitals, too."]
    """),
    task("3.5b", """
    Fix the booklet's Task 5.3. It should set `found` to `"Ice found"` when
    `scan` is `"ice"`, and `"Nothing"` otherwise. Two mistakes are on the
    first line. Then change `scan` to `"rock"` to test the other way.
    """, """
    scan = "ice"
    if scan = "ice"
        found = "Ice found"
    else:
        found = "Nothing"
    print(found)
    """, """
    want = "Ice found" if scan == "ice" else "Nothing"
    if found != want:
        return [f"With `scan` as `{scan!r}`, `found` is `{found!r}` but should be `{want!r}`."]
    """),
    task("3.5c", """
    The airlock rule from Unit 2: the door opens only when the inner door is
    closed **and** the pressure is OK. Write an `if`/`else` that sets `door`
    to `"Open"` or `"Locked"`. Then try all four combinations of `True` and
    `False`, as in the table in your booklet.
    """, """
    inner_closed = True
    pressure_ok = False
    # Write your if/else here. It should set door to "Open" or "Locked".

    """, """
    want = "Open" if (inner_closed and pressure_ok) else "Locked"
    if door != want:
        return [f"With inner_closed={inner_closed} and pressure_ok={pressure_ok}, `door` should be `{want!r}`, not `{door!r}`."]
    """),
    task("3.5d", """
    The rover rule: it moves if the battery is OK **and** the path is clear,
    **or** if the commander overrides. Set `moves` to `True` or `False` with
    an `if`/`else`. Test it with the override on and off.
    """, """
    battery_ok = True
    path_clear = False
    override = True
    # Set moves to True or False here.

    """, """
    want = (battery_ok and path_clear) or override
    if moves is not want:
        return [f"With battery_ok={battery_ok}, path_clear={path_clear} and override={override}, `moves` should be `{want}`, not `{moves!r}`."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the **Practice** tasks for Lesson 5. Task 5.2 asks
    you to predict an output: check it here afterwards, in a new cell.
    """),
]
