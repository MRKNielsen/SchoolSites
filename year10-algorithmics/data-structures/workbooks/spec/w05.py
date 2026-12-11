# Workbook 4.5 — Stacks. Booklet Lesson 5.
UNIT, NUMBER, SLUG = 4, 5, "stacks"
TITLE = "Stacks"

INTRO = """
Today: the **stack**, last in, first out. A Python list makes a good stack:
its end is the top, `append` pushes and `pop` pops.
"""

CELLS = [
    md("""
    ## Try it

    From your booklet. Run it, then add another `push` and a second `pop`.
    What comes off first?
    """),
    code("""
    s = []
    s.append("A")   # push
    s.append("B")   # push
    top = s[-1]     # peek: "B"
    x = s.pop()     # pop: "B"
    print(top, x, s)
    """),
    md("""
    Popping an **empty** stack is an error, so check `len(stack) > 0` first.
    """),
    task("4.5a", """
    Your booklet's Task 5.1, in code. Push `"D1"`, `"D2"` and `"D3"` onto
    `crates`. Pop once into `first_out`, peek into `on_top`, then pop again
    into `second_out`.
    """, """
    crates = []
    # push D1, D2 and D3 here

    first_out = ...
    on_top = ...
    second_out = ...
    print(first_out, on_top, second_out, crates)
    """, """
    if any(is_gap(v) for v in (first_out, on_top, second_out)):
        return "todo"
    if first_out != "D3":
        return [f"`first_out` is {first_out!r}. The last crate pushed comes off first: `crates.pop()`."]
    if on_top != "D2":
        return [f"`on_top` is {on_top!r}. Peek looks at the top without removing it: `crates[-1]`."]
    if second_out != "D2":
        return ["`second_out` should be another `crates.pop()`, after the peek."]
    if crates != ["D1"]:
        return [f"`crates` should end as `['D1']`, but it's {crates}. Did the peek remove something?"]
    """),
    task("4.5b", """
    Write `reverse_with_stack(items)`: push every item onto a stack, then pop
    them all off into a new list, and return it. No slicing or `reverse()`:
    the stack does the work.
    """, """
    def reverse_with_stack(items):
        stack = []
        out = []
        # your code here

        return out
    """, """
    for items in (["one", "small", "step"], [1, 2, 3, 4], [], ["solo"]):
        got = reverse_with_stack(list(items))
        if got != items[::-1]:
            return [f"`reverse_with_stack({items})` gives {got!r}, not {items[::-1]}. Push them all, then pop while the stack isn't empty."]
    """),
    task("4.5c", """
    **Bracket matching.** Write `matches(text)`: push at each `(`, pop at each
    `)`. Return `False` if you ever need to pop an empty stack, or if anything
    is left at the end; otherwise `True`. Other characters are ignored.
    """, """
    def matches(text):
        stack = []
        for ch in text:
            if ch == "(":
                ...
            elif ch == ")":
                ...
        return ...
    """, """
    cases = ["(()())", "())(", "(()(()))", "(()))(", "", "(", ")", "print((1 + 2) * 3)", "f(x)(y))"]
    def ref(t):
        d = 0
        for ch in t:
            if ch == "(":
                d += 1
            elif ch == ")":
                if d == 0:
                    return False
                d -= 1
        return d == 0
    if is_gap(matches("")):
        return "todo"
    for t in cases:
        if matches(t) is not ref(t):
            why = ""
            if t in (")", "())("):
                why = " It closes a bracket that was never opened: check the stack is empty *before* you pop."
            elif t == "(":
                why = " A bracket is left open: the stack must be empty at the end."
            return [f"`matches({t!r})` gives {matches(t)!r}, but should be {ref(t)}.{why}"]
    """),
    task("4.5d", """
    Brackets come in three kinds: `()`, `[]` and `{}`. Write `matches_all(text)`:
    each closing bracket must match the **kind** on top of the stack, so
    `"([)]"` doesn't match but `"([])"` does.
    """, """
    def matches_all(text):
        # your code here
        return ...
    """, """
    pairs = {")": "(", "]": "[", "}": "{"}
    def ref(t):
        st = []
        for ch in t:
            if ch in "([{":
                st.append(ch)
            elif ch in pairs:
                if not st or st.pop() != pairs[ch]:
                    return False
        return not st
    if is_gap(matches_all("")):
        return "todo"
    for t in ["([])", "([)]", "{[()()]}", "((", "]", "", "a[b(c)d]e", "{)"]:
        if matches_all(t) is not ref(t):
            return [f"`matches_all({t!r})` gives {matches_all(t)!r}, but should be {ref(t)}."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 5 **Practice** tasks. Check your
    bracket traces for Task 5.2 with your `matches`.
    """),
]
