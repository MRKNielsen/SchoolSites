# Workbook 3.15 — Rover project: build and test. Booklet Lesson 15.
UNIT, NUMBER, SLUG = 3, 15, "rover-project-build"
TITLE = "Rover project: build and test"

INTRO = """
Today you build the rover program from your design, **one piece at a time**:
write a function, test it on its own, then add the next. The checks below
follow the worked design in your booklet: the battery starts at 100, each
move uses 15, and the rover goes home when the battery is **below 25**. If
your design differs, build yours in new cells below these as well.
"""

CELLS = [
    md("""
    ## Try it: one piece, tested alone

    The worked example from your booklet. Run it: all three tests match, so
    this piece is done.
    """),
    code("""
    def needs_return(battery):
        # 25 leaves enough charge to reach the garage
        return battery < 25

    print(needs_return(30))   # False
    print(needs_return(25))   # False: boundary
    print(needs_return(24))   # True
    """),
    task("3.15a", """
    **Requirement F1:** after each move, report the site and the battery.
    **N1:** messages are short and start with the sol number. Write
    `report(sol, site, battery)` that **returns** a line such as
    `Sol 3: Crater B, battery 70%`. Test it with a call or two.
    """, """
    def report(sol, site, battery):
        # your code here
        return ...

    print(report(3, "Crater B", 70))
    """, """
    line = report(3, "Crater B", 70)
    if is_gap(line):
        return "todo"
    if not isinstance(line, str):
        return ["`report` should *return* the line of text, not print it."]
    for sol, site, bat in ((3, "Crater B", 70), (12, "Ridge", 25), (1, "Dune 4", 100)):
        got = report(sol, site, bat)
        if not got.startswith(f"Sol {sol}"):
            return [f"`report({sol}, {site!r}, {bat})` gives {got!r}. **N1** says it starts with the sol number: `Sol {sol}`."]
        if site not in got or str(bat) not in got:
            return [f"`report({sol}, {site!r}, {bat})` gives {got!r}. **F1** says it names the site and the battery."]
    """),
    task("3.15b", """
    Now the main algorithm, from the pseudocode in your booklet. Write
    `mission(sites)`: start the battery at 100; for each site, go home and
    return `"returned early"` if `needs_return` says so; otherwise drive
    there, take 15 off the battery, and **print** a report (use the move
    number as the sol). If every site is visited, return `"complete"`.
    """, """
    def mission(sites):
        battery = 100
        sol = 0
        # your loop here

        return "complete"

    print(mission(["Crater B", "Ridge", "Dune 4"]))
    """, """
    def expect(sites):
        b, n = 100, 0
        for _ in sites:
            if b < 25:
                return "returned early", n
            b, n = b - 15, n + 1
        return "complete", n
    trips = ([], ["Crater B", "Ridge", "Dune 4"], ["S1", "S2", "S3", "S4", "S5"],
             [f"S{k}" for k in range(1, 7)], [f"S{k}" for k in range(1, 8)],
             [f"S{k}" for k in range(1, 13)])
    for sites in trips:
        out, status = output_of(mission, list(sites))
        want, n = expect(sites)
        reports = [ln for ln in out.splitlines() if ln.startswith("Sol")]
        if status != want:
            return [f"With {len(sites)} sites, `mission` returns {status!r}, but it should return {want!r}. Check `needs_return` *before* each drive."]
        if len(reports) != n:
            return [f"With {len(sites)} sites the rover makes {n} move(s), so it should print {n} report(s); it printed {len(reports)}. Print `report(...)` after each move."]
    """),
    md("""
    ## Before you finish

    Fill in your **build log** (booklet Task 15.1) with each function you
    built and the calls you tested it with. Next lesson you test the whole
    program against your requirements, so keep this workbook's code: you'll
    paste it into Workbook 3.16.
    """),
]
