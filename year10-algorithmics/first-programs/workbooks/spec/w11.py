# Workbook 3.11 — Functions. Booklet Lesson 11.
UNIT, NUMBER, SLUG = 3, 11, "functions"
TITLE = "Functions"

INTRO = """
Today you write your own **functions**: named blocks of code that take
inputs (**parameters**) and hand back a result with `return`. The checks
call your functions with values of their own, including the awkward ones.
"""

CELLS = [
    md("""
    ## Try it

    The example from your booklet. Nothing runs until the function is
    **called**. Add a line that prints `to_fahrenheit(0)`. What do you expect?
    """),
    code("""
    def to_fahrenheit(c):
        f = c * 9 / 5 + 32
        return f

    print(to_fahrenheit(100))
    outside = to_fahrenheit(-60)
    print(outside)
    """),
    md("""
    `print` shows a value on screen, and that's the end of it. `return` hands
    the value back, so the program can store it, compare it or pass it on. A
    function that only prints gives back `None`.
    """),
    task("3.11a", """
    Finish `to_kelvin`: kelvin is degrees Celsius plus 273.15. Replace the
    `...` and keep the `return`.
    """, """
    def to_kelvin(c):
        k = ...
        return k

    print(to_kelvin(-60))
    """, """
    if is_gap(to_kelvin(0)):
        return "todo"
    for c in (0, 100, -60, -273.15):
        got = to_kelvin(c)
        if got is None or abs(got - (c + 273.15)) > 1e-9:
            return [f"`to_kelvin({c})` gives {got!r}, but it should be {c + 273.15}."]
    """),
    task("3.11b", """
    Your booklet's Task 11.2. This should print 20 **once**, but it prints 20
    and then `None`. Fix the function so `x` holds 20.
    """, """
    def double(n):
        print(n * 2)

    x = double(10)
    print(x)
    """, """
    if x != 20:
        return [f"`x` is {x!r}. `double` prints its answer but doesn't **return** it, so `x` gets `None`."]
    out, got = output_of(double, 7)
    if got != 14:
        return [f"`double(7)` returns {got!r}. It should return 14, for any number."]
    if out:
        return ["Nearly: `double` still prints as well as returning. Take the `print` out of the function, so 20 only appears once."]
    """),
    task("3.11c", """
    Your booklet's Task 11.3. Write `is_safe(oxygen)`: it returns `True` if
    oxygen is from 19.5 to 23.5 **inclusive**, and `False` otherwise.
    """, """
    def is_safe(oxygen):
        # your code here
        return ...

    print(is_safe(21), is_safe(18))
    """, """
    if is_gap(is_safe(21)):
        return "todo"
    for v in (21, 18, 19.5, 23.5, 19.4, 23.6, 0, 100):
        want = 19.5 <= v <= 23.5
        if is_safe(v) is not want:
            edge = " That's a boundary: *inclusive* means it counts." if v in (19.5, 23.5) else ""
            return [f"`is_safe({v})` gives {is_safe(v)!r}, but it should be {want}.{edge}"]
    """),
    task("3.11d", """
    The We do from your booklet. Write `area(w, h)` that **returns** the area
    of a rectangle, then use it to store the area of a 12 by 8 solar panel in
    `panel`.
    """, """
    # Write area(w, h) here, then the line that makes panel.

    """, """
    for w, h in ((12, 8), (3, 4), (2.5, 2), (0, 7)):
        if area(w, h) != w * h:
            return [f"`area({w}, {h})` gives {area(w, h)!r}, not {w * h}. Does it *return* the area?"]
    if panel != 96:
        return [f"`panel` is {panel!r}. Store `area(12, 8)` in it."]
    """),
    task("3.11e", """
    Your booklet's stretch task. Write `caesar(message, key)` that returns a
    message of capital letters encrypted with a Caesar cipher, shifting each
    letter `key` places and wrapping Z round to A. The Lesson 8 loop is the
    inside of this function.
    """, """
    def caesar(message, key):
        # your code here
        return ...
    """, """
    if is_gap(caesar("MARS", 3)):
        return "todo"
    def ref(m, k):
        return "".join(chr((ord(ch) - 65 + k) % 26 + 65) for ch in m)
    for m, k in (("MARS", 3), ("ZOO", 3), ("KEPLER", 13), ("ABC", 0), ("XYZ", 25), ("HELLO", 29)):
        if caesar(m, k) != ref(m, k):
            return [f"`caesar({m!r}, {k})` gives {caesar(m, k)!r}, but it should be {ref(m, k)!r}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 11 **Practice** tasks. Check your
    prediction for Task 11.1 in a new cell here.
    """),
]
