# Workbook 3.2 — Meet marimo. Booklet Lesson 2 (sec:2).
UNIT, NUMBER, SLUG = 3, 2, "meet-marimo"
TITLE = "Meet marimo"

INTRO = """
Python runs right here in your browser: nothing to install, and nothing you
type leaves your computer. Work down the page. Under each task a box tells you
how you're going, and it updates every time you run your cell.
"""

CELLS = [
    md("""
    ## How a workbook works

    - Each grey box is a **cell**. Click into one and press **Ctrl + Enter**
      (**Cmd + Enter** on a Mac) to **run** it, or click the ▶ button beside it.
    - What the cell prints appears right underneath it.
    - Change a cell and run it again. That's the whole idea: try something, look,
      change it.
    - **One rule marimo is strict about:** each name can only be made in *one*
      cell. If you see *"defined in another cell"*, pick a different name.
      (A few names are already taken by this page: `mo`, `check_task`,
      `output_of`, `is_gap` and `wb_results`.)
    """),
    md("""
    ## Try it

    This is the example from your booklet. Run it, then change the message and
    run it again.
    """),
    code("""
    # The rover says hello
    print("Hello from Outpost Kepler")
    print(3 + 4)
    """),
    task("3.2a", """
    Give the rover a **call sign**. Replace the `...` with a name in quotes,
    like `"Rover-1"`, then run the cell.
    """, """
    callsign = ...
    print("Rover call sign:", callsign)
    """, """
    if is_gap(callsign):
        return "todo"
    if not isinstance(callsign, str):
        return ["Put the call sign in quotes, so Python treats it as text: `callsign = \\"Rover-1\\"`."]
    if callsign.strip() == "":
        return ["The call sign is empty. Type some letters between the quotes."]
    """),
    md("""
    ## Reading an error message

    The next three cells are broken on purpose. Run each one and read the error
    from the **bottom**: the last line says what kind of error it is. Then fix
    the cell.

    | Error | Usually means |
    | --- | --- |
    | `SyntaxError` | broken grammar: a missing bracket, quote or colon |
    | `NameError` | a name Python doesn't know: often a typo |
    | `TypeError` | mixing things that don't go together, like text + a number |
    """),
    task("3.2b", """
    This is the worked example from your booklet. Fix it so it prints
    `Battery check`.
    """, """
    status = "Battery check
    print(status)
    """, """
    if status != "Battery check":
        return ["`status` should be the text `Battery check`, exactly. Did a word change?"]
    """),
    task("3.2c", """
    Fix the `NameError` so the cell prints `Ready: Rover-1`.
    """, """
    rover_name = "Rover-1"
    greeting = "Ready: " + rovr_name
    print(greeting)
    """, """
    if greeting != "Ready: Rover-1":
        return [f"`greeting` is `{greeting!r}`. It should be `'Ready: Rover-1'`."]
    """),
    task("3.2d", """
    Fix the `TypeError` so the cell prints `Sol 12`. Keep `sol` as the number 12.
    """, """
    sol = 12
    day_label = "Sol " + sol
    print(day_label)
    """, """
    if sol != 12 or not isinstance(sol, int):
        return ["Keep `sol = 12` as a number, and change the line that joins it to the text instead."]
    if day_label == "Sol12":
        return ["Nearly: there's no space between `Sol` and `12`. Look inside the quotes."]
    if day_label != "Sol 12":
        return [f"`day_label` is `{day_label!r}`. It should be `'Sol 12'`. `str(sol)` turns the number into text."]
    """),
    task("3.2e", """
    **Error hunt.** This cell has three mistakes, one of each kind. Fix them
    all so it prints `Crew: Lee, dome 3`.
    """, """
    crew = "Lee
    dome = 3
    report = "Crew: " + crew + ", dome " + dome
    prnt(report)
    """, """
    if report != "Crew: Lee, dome 3":
        return [f"`report` is `{report!r}`. It should be `'Crew: Lee, dome 3'`."]
    """, stars=1),
    md("""
    ## Before you finish

    Back in your booklet, do the **Practice** tasks for Lesson 2. You can check
    your answer to Task 2.1 by typing the code into a new cell. (Click the
    **+** below any cell to add one.)
    """),
]
