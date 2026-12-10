# Workbook 3.10 — Testing. Booklet Lesson 10.
UNIT, NUMBER, SLUG = 3, 10, "testing"
TITLE = "Testing"

INTRO = """
Today you **test** code that someone else wrote, the way the booklet shows:
choose typical, boundary and invalid values, decide the **expected** result
*before* you run anything, then compare.
"""

CELLS = [
    md("""
    ## Try it: the test bench

    This cell makes a tool, `run_tests`. Give it a function and a list of tests,
    each written `(value, expected)`, and it prints a test table. Run it: it
    tests the booklet's oxygen alarm, which has a bug at the boundary.

    (The `def` lines make **functions**: rules you can use again with new
    values. You'll write your own next lesson. Today you only use them.)
    """),
    code('''
    def run_tests(fn, tests):
        """Prints a test table: one row per test, FAIL where they differ."""
        print(f"{'Value':>8}  {'Expected':>10}  {'Actual':>10}")
        for value, expected in tests:
            actual = fn(value)
            mark = "" if actual == expected else "   <-- FAIL"
            print(f"{value!s:>8}  {expected!s:>10}  {actual!s:>10}{mark}")

    # Rule: the alarm sounds when oxygen is BELOW 19.5.
    def alarm(oxygen):
        return oxygen <= 19.5

    run_tests(alarm, [(21.0, False), (15.0, True), (19.5, False), (19.4, True)])
    '''),
    md("""
    The table shows the boundary test failing: 19.5 is not *below* 19.5.
    That's the point of testing: finding the bug before the crew does.
    """),
    task("3.10a", """
    **The gym rule:** a crew member may use the gym if they are **at least
    16**. Write a test table for `gym_allowed` with at least five tests:
    typical values both ways, and the boundary with one either side. Write
    the expected result from the **rule**, not from what the code does.
    """, """
    def gym_allowed(age):
        return age > 16

    gym_tests = [
        (30, True),
        # add your tests here, as (age, expected)
    ]
    run_tests(gym_allowed, gym_tests)
    """, """
    rule = lambda a: a >= 16
    if len(gym_tests) < 5:
        return [f"You have {len(gym_tests)} test(s). Write at least five."]
    for age, exp in gym_tests:
        if exp != rule(age):
            return [f"Check `({age}, {exp})`: the *rule* says someone aged {age} is {'allowed' if rule(age) else 'not allowed'}. Expected results come from the rule, not the code."]
    ages = {a for a, _ in gym_tests}
    if 16 not in ages:
        return ["Test the boundary itself: 16."]
    if not ({15, 17} & ages):
        return ["Add a value just either side of the boundary, like 15 or 17."]
    if not any(rule(a) is False for a in ages):
        return ["Add a typical value that *isn't* allowed, like 10."]
    """),
    task("3.10b", """
    Your table found the bug. Here's a copy of the function, called
    `gym_allowed_fixed`. Fix it by changing one thing on one line, so every
    row passes. (Your tests from 3.10a run again here.)
    """, """
    def gym_allowed_fixed(age):
        return age > 16

    run_tests(gym_allowed_fixed, gym_tests)
    """, """
    for a in (0, 10, 15, 16, 17, 30, 99):
        if gym_allowed_fixed(a) != (a >= 16):
            return [f"For age {a} it gives {gym_allowed_fixed(a)}, but the rule says {a >= 16}. The rule is *at least* 16."]
    """),
    task("3.10c", """
    **The grade program:** A for 80 to 100, B for 60 to 79, C below 60.
    `grade` has one boundary bug. Write at least six tests, including both
    sides of **both** boundaries, run them, then set `bug_at` to the score
    where it goes wrong.
    """, """
    def grade(score):
        if score > 80:
            return "A"
        elif score >= 60:
            return "B"
        else:
            return "C"

    grade_tests = [
        # (score, expected)
    ]
    run_tests(grade, grade_tests)
    bug_at = ...
    """, """
    rule = lambda s: "A" if s >= 80 else "B" if s >= 60 else "C"
    if len(grade_tests) < 6:
        return "todo" if not grade_tests else [f"You have {len(grade_tests)} tests. Write at least six."]
    for s, exp in grade_tests:
        if exp != rule(s):
            return [f"Check `({s}, {exp!r})`: by the rule, {s} is a {rule(s)}."]
    have = {s for s, _ in grade_tests}
    for edge in (80, 79, 60, 59):
        if edge not in have:
            return [f"Test both sides of each boundary: you're missing {edge}."]
    if is_gap(bug_at):
        return "todo"
    if bug_at != 80:
        return ["Look for the row marked FAIL in your table: that score is `bug_at`."]
    """),
    task("3.10d", """
    **Invalid values.** The rover may drive at speeds from 0 up to and
    including 3 m/s; anything else is invalid and `speed_ok` should say
    `False`. Write tests that include both boundaries **and** an invalid value
    on each side, then fix the function.
    """, """
    def speed_ok(speed):
        return 0 < speed <= 3

    speed_tests = [
        # (speed, expected)
    ]
    run_tests(speed_ok, speed_tests)
    """, """
    rule = lambda v: 0 <= v <= 3
    if not speed_tests:
        return "todo"
    for v, exp in speed_tests:
        if exp != rule(v):
            return [f"Check `({v}, {exp})`: by the rule, a speed of {v} is {'OK' if rule(v) else 'invalid'}."]
    have = {v for v, _ in speed_tests}
    if not {0, 3} <= have:
        return ["Test both boundaries: 0 and 3."]
    if not any(v < 0 for v in have) or not any(v > 3 for v in have):
        return ["Add an invalid value on each side: one below 0 and one above 3."]
    for v in (-1, 0, 0.5, 3, 3.1, 10):
        if speed_ok(v) != rule(v):
            return [f"Your tests are good. Now fix `speed_ok`: at the moment it says {speed_ok(v)} for {v}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 10 **Practice** tasks. Your test tables
    from today are the evidence for Tasks 10.1 and 10.2.
    """),
]
