# Workbook 4.8 — Markov text generator, part 1. Booklet Lesson 8.
UNIT, NUMBER, SLUG = 4, 8, "markov-part-1"
TITLE = "Markov text generator, part 1"

INTRO = """
Today you build the **next-word table**: for every word in a text, the list of
words that came straight after it. It's a dictionary of lists, and next lesson
it writes new text.
"""

CELLS = [
    md("""
    ## Try it

    `split()` breaks text into a list of words. Change the text and run it.
    """),
    code("""
    sample = "the rover saw the dome"
    print(sample.split())
    print(len(sample.split()))
    """),
    task("4.8a", """
    The worked example from your booklet, with one bug: it crashes with an
    `IndexError`. Read the error, work out which `i` goes too far, and fix the
    `range`. When it works, `nxt["the"]` is `['rover', 'dome', 'rover']`.
    """, """
    text = "the rover saw the dome and the rover stopped"
    words = text.split()
    nxt = {}
    for i in range(len(words)):
        w = words[i]
        if w not in nxt:
            nxt[w] = []
        nxt[w].append(words[i + 1])
    print(nxt)
    """, """
    ws = text.split()
    want = {}
    for i in range(len(ws) - 1):
        want.setdefault(ws[i], []).append(ws[i + 1])
    if nxt != want:
        return [f"`nxt` should be {want}. Each word's list holds every word that came right after it, repeats included."]
    """),
    task("4.8b", """
    Turn it into a function: `next_words(text)` returns the next-word table
    for any text. Then try it on the text from your booklet's Task 8.1,
    `"ice is cold and ice is hard and dust is soft"`, and check your table.
    """, """
    def next_words(text):
        # your code here
        return ...

    print(next_words("ice is cold and ice is hard and dust is soft"))
    """, """
    def ref(t):
        ws, out = t.split(), {}
        for i in range(len(ws) - 1):
            out.setdefault(ws[i], []).append(ws[i + 1])
        return out
    if is_gap(next_words("a b")):
        return "todo"
    for t in ("ice is cold and ice is hard and dust is soft", "a b a b a", "one", "", "x y z"):
        if next_words(t) != ref(t):
            return [f"`next_words({t!r})` gives {next_words(t)!r}, but should be {ref(t)}."]
    """),
    task("4.8c", """
    Your booklet's Task 8.2. Write `chance(table, word, after)`: the chance
    (a number from 0 to 1) that `after` comes next after `word`. In the ice
    text, the chance that `"cold"` follows `"is"` is 1 in 3. A word with no
    entry gives 0.
    """, """
    def chance(table, word, after):
        # your code here
        return ...

    ice_table = next_words("ice is cold and ice is hard and dust is soft")
    print(chance(ice_table, "is", "cold"))
    """, """
    t = {"is": ["cold", "hard", "soft"], "the": ["rover", "dome", "rover"], "and": ["ice", "dust"]}
    if is_gap(chance(t, "is", "cold")):
        return "todo"
    for w, a, want in (("is", "cold", 1 / 3), ("the", "rover", 2 / 3), ("the", "dome", 1 / 3),
                       ("and", "rock", 0), ("zzz", "x", 0)):
        got = chance(t, w, a)
        if got is None or abs(got - want) > 1e-9:
            return [f"`chance(table, {w!r}, {a!r})` gives {got!r}, but should be {round(want, 4)}. Count how often it appears in the list, and divide by the list's length."]
    """),
    task("4.8d", """
    Your booklet's stretch idea. Write `pair_words(text)`: a table whose keys
    are **pairs** of words, as tuples like `("the", "rover")`, and whose
    values are the words that followed that pair.
    """, """
    def pair_words(text):
        # your code here
        return ...
    """, """
    def ref(t):
        ws, out = t.split(), {}
        for i in range(len(ws) - 2):
            out.setdefault((ws[i], ws[i + 1]), []).append(ws[i + 2])
        return out
    if is_gap(pair_words("a b c")):
        return "todo"
    for t in ("the rover saw the dome and the rover stopped", "a b a b a", "a b", ""):
        if pair_words(t) != ref(t):
            return [f"`pair_words({t!r})` gives {pair_words(t)!r}, but should be {ref(t)}. The last pair with a word after it starts at `len(words) - 3`."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet: Task 8.1's table should match your `next_words` for
    the ice text. Keep your `next_words`: you'll paste it into Workbook 4.9.
    """),
]
