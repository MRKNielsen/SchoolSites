# Workbook 3.16 — Rover project: finish and evaluate. Booklet Lesson 16.
UNIT, NUMBER, SLUG = 3, 16, "rover-project-evaluate"
TITLE = "Rover project: finish and evaluate"

INTRO = """
Today you gather the **evidence** that your program meets the commander's
needs, and make one improvement. Start by bringing your code across from
Workbook 3.15.
"""

CELLS = [
    md("""
    ## Bring your code across

    Copy your `needs_return`, `report` and `mission` functions from Workbook
    3.15 and paste them into the cell below, replacing the comment. Run it.
    """),
    task("3.16a", """
    Your rover program from last lesson, pasted in. This check runs it
    against the commander's main requirements again.
    """, """
    # Paste needs_return, report and mission from Workbook 3.15 here.

    """, """
    def expect(sites):
        b, n = 100, 0
        for _ in sites:
            if b < 25:
                return "returned early", n
            b, n = b - 15, n + 1
        return "complete", n
    for sites in ([], ["A", "B", "C"], [f"S{k}" for k in range(1, 7)], [f"S{k}" for k in range(1, 9)]):
        out, status = output_of(mission, list(sites))
        want, n = expect(sites)
        reports = [ln for ln in out.splitlines() if ln.startswith("Sol")]
        if (status, len(reports)) != (want, n):
            return [f"With {len(sites)} sites, `mission` gives {status!r} and {len(reports)} report(s); expected {want!r} and {n}. Finish Workbook 3.15b first."]
    if not needs_return(24) or needs_return(25):
        return ["`needs_return` should be `True` below 25 and `False` at 25."]
    """),
    task("3.16b", """
    **Evidence.** Write a test table for `mission` as a list of
    `(sites, expected result)`: at least four tests, including no sites at
    all, a short trip, and a trip long enough that the rover must return
    early. The cell prints each test with a tick or a cross: that table is
    the evidence for your booklet's evaluation.
    """, """
    mission_tests = [
        ([], "complete"),
        # add your tests here
    ]
    for trip, expected in mission_tests:
        _, result = output_of(mission, trip)
        print("PASS" if result == expected else "FAIL", len(trip), "sites:", result)
    """, """
    def rule(sites):
        b = 100
        for _ in sites:
            if b < 25:
                return "returned early"
            b = b - 15
        return "complete"
    if len(mission_tests) < 4:
        return [f"You have {len(mission_tests)} test(s). Write at least four."]
    for trip, exp in mission_tests:
        if exp != rule(trip):
            return [f"With {len(trip)} sites the commander's rules say {rule(trip)!r}, but your test expects {exp!r}. Trace it: 100, 85, 70..."]
    if not any(rule(t) == "returned early" for t, _ in mission_tests):
        return ["Add a trip long enough that the rover has to come home early."]
    if not any(0 < len(t) and rule(t) == "complete" for t, _ in mission_tests):
        return ["Add a short trip that the rover can finish."]
    """),
    task("3.16c", """
    **An improvement.** The commander said: *"I don't want it scanning the same
    rock twice."* Write `mission_v2(sites)`, a copy of `mission` that skips
    any site it has already visited, so a repeated site costs no battery and
    prints no report. (Keep a list of the sites visited so far.)
    """, """
    def mission_v2(sites):
        # start from a copy of your mission
        return ...
    """, """
    def expect(sites):
        b, n, seen = 100, 0, []
        for s in sites:
            if s in seen:
                continue
            if b < 25:
                return "returned early", n
            seen.append(s)
            b, n = b - 15, n + 1
        return "complete", n
    if is_gap(output_of(mission_v2, ["A"])[1]):
        return "todo"
    for sites in (["A", "A", "B"], ["A", "B", "A", "B", "C"], ["A", "B", "C"],
                  ["S1", "S1", "S2", "S3", "S4", "S5", "S6", "S7"], [f"S{k}" for k in range(1, 9)]):
        out, status = output_of(mission_v2, list(sites))
        want, n = expect(sites)
        reports = [ln for ln in out.splitlines() if ln.startswith("Sol")]
        if len(reports) != n:
            return [f"For {sites}, `mission_v2` printed {len(reports)} report(s), but there are only {n} different site(s) it can reach."]
        if status != want:
            return [f"For {sites}, `mission_v2` returns {status!r}, but it should be {want!r}. Does a skipped site still use battery?"]
    """, stars=1),
    md("""
    ## Before you finish

    Your evaluation in the booklet (Lesson 16) asks *which requirements does it
    meet, with what evidence, and what would you improve?* Your test table
    from 3.16b is the evidence. Quote it.
    """),
]
