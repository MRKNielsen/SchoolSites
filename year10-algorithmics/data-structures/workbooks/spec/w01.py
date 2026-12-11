# Workbook 4.1 — Slicing and grids. Booklet Lesson 1.
UNIT, NUMBER, SLUG = 4, 1, "slicing-and-grids"
TITLE = "Slicing and grids"

INTRO = """
Today: taking **slices** of a list, and **grids**, lists of rows, as a map of
the outpost. The checks work from *your* lists, so change the numbers and run
again to test your code on new data.

**Remember marimo's rule:** each name can be made in only one cell, and that
includes loop variables. **Try it** uses `row` and `cell`, so your loops need
other names.
"""

CELLS = [
    md("""
    ## Try it: slicing

    `s[start:stop]` gives the elements from `start` up to, but **not
    including**, `stop`. Leave one out to go from the beginning or to the end.
    Change the numbers in the brackets and predict before you run.
    """),
    code("""
    sols = [10, 20, 30, 40, 50]
    print(sols[1:3])
    print(sols[:2])
    print(sols[3:])
    """),
    md("""
    ## Try it: a grid

    A grid is a list of rows. `grid[r][c]` is row `r`, column `c`, both counting
    from 0. `D` is a dome, `#` a crater and `G` the garage. This is the worked
    example from your booklet: a loop inside a loop visits every cell once.
    """),
    code("""
    grid = [["D", ".", "."],
            [".", "#", "."],
            [".", ".", "G"]]
    craters = 0
    for row in grid:
        for cell in row:
            if cell == "#":
                craters = craters + 1
    print(craters)
    """),
    task("4.1a", """
    Your booklet's Task 1.1, in code. Replace each `...` with a slice of `t`.
    """, """
    t = [-60, -55, -50, -48, -52, -58]
    first_two = ...     # the first two readings
    middle = ...        # the readings at positions 2, 3 and 4
    last_two = ...      # from position 4 to the end
    first_three = ...   # the first three
    print(first_two, middle, last_two, first_three)
    """, """
    if any(is_gap(v) for v in (first_two, middle, last_two, first_three)):
        return "todo"
    if first_two != t[0:2]:
        return ["`first_two` should be `t[0:2]`, or `t[:2]`."]
    if middle != t[2:5]:
        return [f"`middle` is {middle}. Positions 2, 3 and 4 are `t[2:5]`: the stop number isn't included."]
    if last_two != t[4:]:
        return ["`last_two`: leave out the stop number to go to the end: `t[4:]`."]
    if first_three != t[:3]:
        return ["`first_three` should be `t[:3]`."]
    """),
    task("4.1b", """
    A new map. Change the **top-right** cell of `site_map` to `"D"`, then make
    `middle_row` the whole middle row.
    """, """
    site_map = [[".", ".", "."],
                [".", "#", "G"],
                [".", ".", "."]]
    # change the top-right cell here

    middle_row = ...
    print(site_map)
    """, """
    if is_gap(middle_row):
        return "todo"
    if site_map[0][-1] != "D":
        return ["The top-right cell is row 0, last column: `site_map[0][2] = \\"D\\"`."]
    if sum(cell == "D" for row in site_map for cell in row) != 1:
        return ["Only the top-right cell should change to `\\"D\\"`."]
    if middle_row is not site_map[1] and middle_row != site_map[1]:
        return ["`middle_row` is a whole row, so it takes one index: `site_map[1]`."]
    """),
    task("4.1c", """
    Your booklet's Task 1.3. Add up every number in `m` and store the total in
    `m_total`. The loops are there: finish the inside. Then change some
    numbers in `m` and run it again.
    """, """
    m = [[1, 0, 0, 1],
         [0, 0, 1, 0],
         [1, 1, 0, 0]]
    m_total = 0
    for line in m:
        for value in line:
            ...   # add value to m_total

    print(m_total)
    """, """
    want = sum(sum(r) for r in m)
    if m_total != want:
        return [f"The numbers in `m` add to {want}, but `m_total` is {m_total}. Loop over each row, then over each number in it."]
    """),
    task("4.1d", """
    Your booklet's stretch task. Add up **column 0** of `m` only, in
    `col0_total`. One loop is enough.
    """, """
    col0_total = 0
    # your loop here

    print(col0_total)
    """, """
    want = sum(r[0] for r in m)
    if col0_total == want:
        return None
    if col0_total == sum(m[0]):
        return ["That's the total of row 0. Column 0 is the *first number of every row*: `row[0]`."]
    if col0_total != want:
        return [f"Column 0 of `m` adds to {want}, but `col0_total` is {col0_total}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 1 **Practice** tasks.
    """),
]
