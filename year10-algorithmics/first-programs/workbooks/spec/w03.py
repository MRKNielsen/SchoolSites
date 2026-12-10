# Workbook 3.3 — Variables and types. Booklet Lesson 3.
UNIT, NUMBER, SLUG = 3, 3, "variables-and-types"
TITLE = "Variables and types"

INTRO = """
Today you store the rover's numbers and names in **variables**, and find out
what **type** each value is.
"""

CELLS = [
    md("""
    ## Try it

    The example from your booklet, with two extra lines. `type(...)` tells you
    what kind of value something is. Run it, then change `speed` to `2` and run
    it again. What happens to its type?
    """),
    code("""
    battery = 87
    speed = 1.5
    name = "Rover-1"
    sealed = True
    battery = battery - 7    # battery is now 80
    print(battery, type(battery))
    print(speed, type(speed))
    """),
    md("""
    | Type | Examples | Used for |
    | --- | --- | --- |
    | `int` | `87`, `-3`, `0` | counting: samples, sols, steps |
    | `float` | `21.4`, `1.5` | measuring: oxygen, speed, distance |
    | `str` | `"Kepler"`, `"7"` | names, messages, codes |
    | `bool` | `True`, `False` | yes/no facts: sealed, armed |
    """),
    task("3.3a", """
    Store four facts about a dust probe. Replace each `...` with a value of the
    right **type**.

    - it has collected **4** samples;
    - the oxygen reading is **20.9** percent;
    - its call sign is **K-7**;
    - its arm is **not** extended.
    """, """
    samples = ...
    oxygen = ...
    callsign = ...
    arm_extended = ...
    """, """
    if any(is_gap(v) for v in (samples, oxygen, callsign, arm_extended)):
        return "todo"
    if not isinstance(samples, int) or isinstance(samples, bool) or samples != 4:
        return ["`samples` should be the whole number 4: no quotes, no decimal point."]
    if not isinstance(oxygen, float) or oxygen != 20.9:
        return ["`oxygen` is a measurement, so it should be the float 20.9."]
    if callsign != "K-7":
        return ["`callsign` is text, so it goes in quotes: `\\"K-7\\"`."]
    if arm_extended is not False:
        return ["`arm_extended` is a yes/no fact. The arm is *not* extended, so it's `False` (capital F, no quotes)."]
    """),
    task("3.3b", """
    A sensor sends its numbers as **text**. This cell has two `TypeError`s:
    run it, read the error, fix that line, and run it again. When it works,
    `next_sol` is 13 and `label` says `Box 13`.
    """, """
    sols_text = "12"
    sols = sols_text
    next_sol = sols + 1
    label = "Box " + next_sol
    print(label)
    """, """
    if sols != 12 or not isinstance(sols, int):
        return ["`sols` should be the number 12. `int(sols_text)` turns the text into a number."]
    if next_sol != 13:
        return [f"`next_sol` is {next_sol!r}, but it should be 13."]
    if label != "Box 13":
        return [f"`label` is `{label!r}`, but it should be `'Box 13'`. You can only join text to text: `str(next_sol)`."]
    """),
    task("3.3c", """
    Write one line that makes `report` say exactly `Rover-1 has 80% battery`.
    Use the `name` and `battery` variables from **Try it**, not typed-in
    values, so it would still be right for another rover.
    """, """
    report = ...
    print(report)
    """, """
    if is_gap(report):
        return "todo"
    if not isinstance(report, str):
        return ["`report` should be text. Join the pieces with `+`, and use `str(battery)` for the number."]
    want = name + " has " + str(battery) + "% battery"
    if report == want:
        return None
    if report.replace(" ", "") == want.replace(" ", ""):
        return [f"Very close. Check the spaces: you have `{report!r}`, it should be `{want!r}`."]
    return [f"`report` is `{report!r}`, but it should be `{want!r}`."]
    """),
    task("3.3d", """
    The rover drives at `speed` metres per second (from **Try it**) for 9
    seconds. Make `whole_metres` the number of **whole** metres it travels,
    using `int()`. With `speed` at 1.5 that's 13.5 metres, so 13 whole metres.
    """, """
    whole_metres = ...
    print(whole_metres)
    """, """
    if is_gap(whole_metres):
        return "todo"
    exact = speed * 9
    if whole_metres == int(exact) and isinstance(whole_metres, int):
        return None
    if exact != int(exact) and whole_metres == int(exact) + 1:
        return [f"That rounded {exact} *up*. `int()` doesn't round: it chops the decimal part off."]
    if whole_metres == exact:
        return [f"{exact} is the distance. Now keep only the whole metres with `int(...)`."]
    return [f"`whole_metres` is {whole_metres!r}. Multiply `speed` by 9, then wrap it in `int(...)`."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet: the **Practice** tasks for Lesson 3. You can check
    Task 3.1 here: type each expression into a new cell, like `type("3" + "4")`.
    """),
]
