# Workbook 3.7 — while loops. Booklet Lesson 7.
UNIT, NUMBER, SLUG = 3, 7, "while-loops"
TITLE = "while loops"

INTRO = """
Today your programs **repeat**. Ask the three loop questions every time:
where does it **start**, what **changes** each time round, and will it
definitely **stop**?

If a loop never stops, this page stops it for you after half a million steps
and says so. You won't lose your work.
"""

TEST_INPUTS = ["mars", "rover", "kepler"]

CELLS = [
    md("""
    ## Try it

    The worked example from your booklet. Run it and count the `Driving` lines.
    Then change `- 10` to `- 20`. How many now?
    """),
    code("""
    battery = 50
    while battery > 20:
        print(f"Driving, battery {battery}")
        battery = battery - 10
    print("Stop and recharge")
    """),
    task("3.7a", """
    This loop should add up 1 to 5 in `total`, but it never stops. Run it and
    read the message. Then fix it: one line is in the wrong place.
    """, """
    i = 1
    total = 0
    while i <= 5:
        total = total + i
    i = i + 1
    print(total)
    """, """
    if total != 15:
        return [f"`total` is {total}, but 1 + 2 + 3 + 4 + 5 is 15."]
    if i != 6:
        return [f"`i` ended at {i}. It should go up by 1 each time round, finishing at 6."]
    """),
    task("3.7b", """
    Your booklet's Task 7.3. Start `depth` at 0 and drill 15 cm at a time,
    printing the depth each time, until the depth is **at least** 100.
    """, """
    depth = 0
    # Your while loop here.

    """, """
    if depth < 100:
        return [f"`depth` stopped at {depth}, which is less than 100. Keep going while it's below 100."]
    if depth % 15 != 0:
        return [f"`depth` is {depth}. It should go up 15 at a time, so it's always a multiple of 15."]
    if depth - 15 >= 100:
        return [f"`depth` went to {depth}: one step too far. Stop as soon as it reaches 100 or more."]
    """),
    task("3.7c", """
    How many moves can the rover make? It starts with `start_battery`, each
    move uses `per_move`, and it must stop moving once the charge is 20 or
    below. Count the moves in `moves`, and leave the final charge in `charge`.
    Then change the two numbers at the top: does your answer still look right?
    """, """
    start_battery = 100
    per_move = 20
    charge = start_battery
    moves = 0
    # Your while loop here.

    print(moves, "moves, charge left", charge)
    """, """
    c, m = start_battery, 0
    while c > 20 and per_move > 0:
        c, m = c - per_move, m + 1
    if moves != m:
        return [f"With {start_battery} to start and {per_move} a move, the rover makes {m} moves, not {moves}. Does your loop change `moves` and `charge` each time round?"]
    if charge != c:
        return [f"`moves` is right, but `charge` should end at {c}, not {charge}."]
    """),
    task("3.7d", """
    Keep asking for the password until the user types `kepler`, storing each
    try in `guess`. Then set `access` to `"Access granted"`.
    """, """
    guess = ""
    # Your while loop here.

    access = ...
    print(access)
    """, """
    if guess != "kepler":
        return ["The loop should keep asking while `guess` isn't `\\"kepler\\"`, so it can only end when it is."]
    if access != "Access granted":
        return ["After the loop, set `access` to `\\"Access granted\\"`."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the **Practice** tasks for Lesson 7. Check your
    prediction for Task 7.1 by running it here in a new cell.
    """),
]
