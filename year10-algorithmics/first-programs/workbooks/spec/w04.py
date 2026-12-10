# Workbook 3.4 — Input, output and strings. Booklet Lesson 4.
UNIT, NUMBER, SLUG = 3, 4, "input-output-strings"
TITLE = "Input, output and strings"

INTRO = """
Today your programs ask questions, and you shape text with **f-strings** and
string tools.
"""

# Answers fed to input() when the build test runs this notebook headless.
TEST_INPUTS = ["Ava", "basalt", "340"]

CELLS = [
    md("""
    ## Try it: input

    Run this cell. A box appears under it: type a name and press **Enter**.
    `input()` always gives back **text**, even if you type a number.
    """),
    code("""
    crew_name = input("Crew name? ")
    print(f"Welcome aboard, {crew_name}")
    """),
    md("""
    ## Try it: a mission badge

    The worked example from your booklet. Change `name` to your own name and
    run it again: the badge and the letter count both follow.
    """),
    code("""
    name = "Ava Chen"
    sol = 31
    print(f"*** {name.upper()} ***")
    print(f"Sol {sol}, letters in name: {len(name)}")
    """),
    md("""
    | Code | Gives | Why |
    | --- | --- | --- |
    | `len("Mars")` | `4` | number of characters |
    | `"Mars"[0]` | `"M"` | indexes start at 0 |
    | `"Mars"[-1]` | `"s"` | `-1` is the last |
    | `"mars".upper()` | `"MARS"` | capitals |
    | `"Hi" * 3` | `"HiHiHi"` | repeat |
    """),
    task("3.4a", """
    Fill the two gaps in the f-string so `tag` says `Sample BASALT: 340 g`,
    with the rock's name in capitals.
    """, """
    rock = "basalt"
    mass = 340
    tag = f"Sample {...}: {...} g"
    print(tag)
    """, """
    if "Ellipsis" in tag:
        return "todo"
    want = f"Sample {rock.upper()}: {mass} g"
    if tag == want:
        return None
    if tag == f"Sample {rock}: {mass} g":
        return ["Nearly: the rock's name should be in capitals. Try `rock.upper()` inside the brackets."]
    return [f"`tag` is `{tag!r}`, but it should be `{want!r}`."]
    """),
    task("3.4b", """
    Use the string tools on `base`. Replace each `...`.
    """, """
    base = "Kepler"
    first_letter = ...    # the first letter
    last_letter = ...     # the last letter
    letters = ...         # how many letters
    shout = ...           # the whole word in capitals
    print(first_letter, last_letter, letters, shout)
    """, """
    if any(is_gap(v) for v in (first_letter, last_letter, letters, shout)):
        return "todo"
    if first_letter != base[0]:
        return ["`first_letter`: indexes start at 0, so the first letter is `base[0]`."]
    if last_letter != base[-1]:
        return ["`last_letter`: `base[-1]` is the last one, whatever the length."]
    if letters != len(base):
        return ["`letters` should be the number of characters: `len(base)`."]
    if shout != base.upper():
        return ["`shout` should be `base.upper()`."]
    """),
    task("3.4c", """
    Your booklet's Task 4.3, for real. Ask for the name of a rock sample and its
    mass in grams, then print a label like `Sample BASALT: 340 g`. Use these
    names, so the check can find them: `sample_name`, `sample_mass` and
    `sample_label`. Run it and answer the two questions in the box under the cell.
    """, """
    # Ask for the sample's name and mass, then build and print sample_label.

    """, """
    if not isinstance(sample_mass, int):
        return ["`input()` always gives text. Wrap it in `int(...)` so `sample_mass` is a number."]
    want = f"Sample {sample_name.upper()}: {sample_mass} g"
    if sample_label != want:
        return [f"`sample_label` is `{sample_label!r}`. For the answers you typed it should be `{want!r}`."]
    """),
    task("3.4d", """
    Make `initials` the initials of `first` and `last`, written as `A.C.`
    """, """
    first = "Ava"
    last = "Chen"
    initials = ...
    print(initials)
    """, """
    if is_gap(initials):
        return "todo"
    want = first[0] + "." + last[0] + "."
    if initials != want:
        return [f"`initials` is `{initials!r}`. It should be `{want!r}`: the first letter of each, each followed by a full stop."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the rest of the **Practice** tasks for Lesson 4.
    """),
]
