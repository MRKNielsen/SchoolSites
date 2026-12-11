# Workbook 4.9 — Markov text generator, part 2. Booklet Lesson 9.
UNIT, NUMBER, SLUG = 4, 9, "markov-part-2"
TITLE = "Markov text generator, part 2"

INTRO = """
Today the table **writes**. Start at a word, pick one of the words that
followed it, and repeat. Because the choice is random, the checks run your
code many times and look at what it *could* say, not one fixed answer.
"""

CELLS = [
    md("""
    ## Try it: the generator

    The booklet's code, with the table already built. Run it several times
    (Ctrl + Enter again): the output changes each time.
    """),
    code("""
    import random

    nxt = {"the": ["rover", "dome", "rover"], "rover": ["saw", "stopped"],
           "saw": ["the"], "dome": ["and"], "and": ["the"]}
    word = "the"
    out = [word]
    for step in range(8):
        if word not in nxt:
            break
        word = random.choice(nxt[word])
        out.append(word)
    print(" ".join(out))
    """),
    md("""
    `break` leaves the loop early, at a dead end. `" ".join(out)` glues a list
    of words into one string with spaces.
    """),
    task("4.9a", """
    Make the generator a function. `generate(table, start, max_words)` returns
    a **list** of words: it begins with `start`, adds at most `max_words` more,
    and stops early at a dead end.
    """, """
    def generate(table, start, max_words):
        word = start
        out = [word]
        # your loop here

        return out
    """, """
    t = {"the": ["rover", "dome", "rover"], "rover": ["saw", "stopped"],
         "saw": ["the"], "dome": ["and"], "and": ["the"]}
    seen = set()
    for _ in range(60):
        got = generate(t, "the", 8)
        if not isinstance(got, list) or not got or got[0] != "the":
            return ["`generate` should return a list that starts with `start`."]
        if len(got) > 9:
            return [f"With `max_words` 8 it returned {len(got)} words. Start plus at most 8 more is 9."]
        for a, b in zip(got, got[1:]):
            if b not in t.get(a, []):
                return [f"It went from {a!r} to {b!r}, but {b!r} never followed {a!r}. Choose from `table[word]`."]
        if len(got) < 9 and got[-1] in t:
            return [f"It stopped at {got[-1]!r} after {len(got)} words, but {got[-1]!r} isn't a dead end."]
        seen.add(" ".join(got))
    if generate(t, "stopped", 5) != ["stopped"]:
        return ["Starting at a dead end, it should return just `[start]`."]
    if generate(t, "the", 0) != ["the"]:
        return ["With `max_words` 0 it should return just `[start]`."]
    if len(seen) < 3:
        return ["It gives the same text every time. Use `random.choice(table[word])`."]
    """),
    task("4.9b", """
    Your own corpus. Put at least **20 words** of text in `my_text` (some of it
    radio chatter from the outpost, say), build its table with your
    `next_words` from Workbook 4.8 (paste it in), and store one generated line,
    as a string, in `chatter`.
    """, """
    # Paste next_words from Workbook 4.8 here.

    my_text = "..."
    my_table = ...
    chatter = ...
    print(chatter)
    """, """
    if is_gap(my_table) or is_gap(chatter) or my_text == "...":
        return "todo"
    if len(my_text.split()) < 20:
        return [f"`my_text` has {len(my_text.split())} words. Write at least 20."]
    ws = my_text.split()
    want = {}
    for i in range(len(ws) - 1):
        want.setdefault(ws[i], []).append(ws[i + 1])
    if my_table != want:
        return ["`my_table` should be `next_words(my_text)`."]
    if not isinstance(chatter, str):
        return ["`chatter` should be a string: `\\" \\".join(generate(my_table, ...))`."]
    cw = chatter.split()
    if not cw or any(b not in want.get(a, []) for a, b in zip(cw, cw[1:])):
        return ["Every pair of neighbouring words in `chatter` should come from your table. Generate it, don't type it."]
    """),
    task("4.9c", """
    Your booklet's stretch task. Write `generate_sentence(table, start, limit)`
    that keeps going until it adds a word ending in a full stop (or hits a dead
    end, or `limit` words), and returns the text as one string.
    """, """
    def generate_sentence(table, start, limit):
        # your code here
        return ...
    """, """
    t = {"the": ["rover", "dome."], "rover": ["saw", "stopped."], "saw": ["the"],
         "stopped.": ["the"], "dome.": ["and"], "and": ["the"]}
    if is_gap(generate_sentence(t, "the", 20)):
        return "todo"
    for _ in range(40):
        s = generate_sentence(t, "the", 20)
        if not isinstance(s, str):
            return ["Return one string: join the words with spaces."]
        w = s.split()
        if not w or w[0] != "the":
            return ["The sentence should start with `start`."]
        for a, b in zip(w, w[1:]):
            if b not in t.get(a, []):
                return [f"It went from {a!r} to {b!r}, which isn't in the table."]
        if any(x.endswith(".") for x in w[:-1]):
            return ["It carried on after a word ending in a full stop. Stop as soon as you add one."]
        if not w[-1].endswith(".") and len(w) < 21 and w[-1] in t:
            return [f"It stopped at {w[-1]!r}, which doesn't end the sentence."]
    """, stars=1),
    md("""
    ## Before you finish

    Back to your booklet for the Lesson 9 **Practice** tasks. Task 9.3 asks
    you to judge the generator as a report writer: your `chatter` is evidence.
    """),
]
