#!/usr/bin/env python3
"""Year 7 Science revision worksheets: one A4 sheet (front and back) per lesson.

Each unit's sheets are written once, with their answers, in a gitignored
source file -- year7-science/<unit>/worksheet-src/sheets.py -- and built
into:

  <unit>/worksheetN.html                student sheet (committed)
  <unit>/worksheets-all.html            every sheet, one per printed sheet
  <unit>/worksheets-all-solutions.html  lock shell (committed; keeps its BLOB)
  <unit>/worksheets-all-solutions-payload.html
                                        red answer copies (gitignored --
                                        encrypt through tools/staff-crypt.html)

    python3 tools/revision_worksheets.py year7-science/particle-model          # build
    python3 tools/revision_worksheets.py year7-science/particle-model --check  # build to a temp dir, then
                                        # verify round trip + page count, write nothing

The student sheet and its answer copy come from the same helpers, switched by
the module-level ANSWERS flag, so they can't drift. verify() strips the red
overlay off each answer copy and requires the student markup back exactly.
fit() prints every sheet in Chromium and grows or shrinks the writing space
until it fills exactly one A4 sheet front and back (2 pages) -- a sheet that
won't fit at the smallest boxes allowed is an error to fix in the source.

Kodie's worksheet rules (see the project's preferences) are built in: no marks,
sub-parts on their own lines with their own boxes, at least 5 cm of writing for
a written answer and 1 cm for a one-word one, dotted-thirds ruling for writing
(.lines.thirds) and plain boxes for working, write-in tables with full grid
lines, rows at least 1.5 cm, and the first row scaffolded in red.
"""
import html, importlib.util, io, os, re, sys, asyncio, tempfile, shutil

ANSWERS = False
ROWS = {}           # per-box writing rows chosen by fit(): key -> rows
_box = [0]          # running box counter while a sheet is being built
MIN_ROWS, MAX_ROWS = 5, 10     # 5 rows of 9 mm + 3 mm = 48 mm (~5 cm); grow to fill the sheet

esc = html.escape


LIMITS = {}         # key -> (min, max) for the box registered under it


def _key(lo, hi):
    _box[0] += 1
    LIMITS[_box[0]] = (lo, hi)
    return _box[0]


# ------------------------------------------------------------------ furniture
def lines(ans=None, rows=None, word=False):
    """Writing space. word=True: a one-word answer (one 9 mm row, ~1 cm)."""
    if word:
        n = 1
    else:
        k = _key(rows or MIN_ROWS, MAX_ROWS)
        n = ROWS.get(k, rows or MIN_ROWS)
    if ANSWERS and ans:
        body = "".join(f"<p>{a}</p>" for a in (ans if isinstance(ans, (list, tuple)) else [ans]))
        return f'<div class="lines thirds filled" data-lines="{n}">{body}</div>'
    return f'<div class="lines thirds" data-lines="{n}"></div>'


WORK_BASE = {"sm": 3, "md": 4, "lg": 6}     # data-h="wN" is N x 10 mm


def workbox(ans=None, h="md"):
    """Plain box for calculations (no handwriting rules). Grows in 10 mm steps."""
    base = WORK_BASE[h]
    k = _key(base, 10)
    h = f"w{ROWS.get(k, base)}"
    inner = ""
    if ANSWERS and ans:
        inner = '<div class="wsa">' + "".join(f"<p>{a}</p>" for a in (ans if isinstance(ans, (list, tuple)) else [ans])) + "</div>"
    return f'<div class="drawbox" data-h="{h}">{inner}</div>'


def blank(ans=""):
    inner = f'<span class="wsa-in">{ans}</span>' if ANSWERS and ans else ""
    return f'<span class="blank">{inner}</span>'


def note(txt):
    return f'<span class="wsa-note">{txt}</span>' if ANSWERS and txt else ""


class A(str):
    """A table cell the student fills in; its text is the answer."""


class S(str):
    """A scaffold cell: filled in red on the student copy too."""


# ------------------------------------------------------------------ questions
# Each returns a function(n) -> html, so numbering is done by the part.
def _q(n, body):
    return f'<div class="q"><span class="qn">{n}</span>\n  <div class="qbody">{body}</div>\n</div>'


def short(q, ans, rows=None, nt=None):
    """A written answer: at least ~5 cm of dotted-thirds lines."""
    return lambda n: _q(n, f"<p>{q}</p>{lines(ans, rows)}{note(nt)}")


def word(q, ans, nt=None):
    """A one-word / one-phrase answer: one ruled row (~1 cm)."""
    return lambda n: _q(n, f"<p>{q}</p>{lines(ans, word=True)}{note(nt)}")


def calc(q, ans, h="md", nt=None):
    return lambda n: _q(n, f"<p>{q}</p>{workbox(ans, h)}{note(nt)}")


def fill(q, text, nt=None):
    """Sentence(s) with blanks: write [[answer]] where a blank goes."""
    def build(n):
        body = re.sub(r"\[\[(.+?)\]\]", lambda m: blank(m.group(1)), text)
        return _q(n, f"<p>{q}</p><p class=\"fillin\">{body}</p>{note(nt)}")
    return build


def mc(q, opts, ans, one_col=False, nt=None):
    """Multiple choice; ans is the index of the right option."""
    L = "ABCDEFG"
    def build(n):
        items = "".join(
            f'<div class="opt{" chosen" if ANSWERS and i == ans else ""}"><span class="ol">{L[i]}</span>{o}</div>'
            for i, o in enumerate(opts))
        return _q(n, f'<p>{q}</p><div class="opts{" one-col" if one_col else ""}">{items}</div>{note(nt)}')
    return build


def table(q, head, rows, big=True, nt=None):
    """Write-in table. Plain str = given text; A('x') = blank for the student
    (x is the answer); S('x') = scaffold, shown in red on both copies. A row
    made only of S cells is the scaffold row (first row only)."""
    def build(n):
        return _q(n, (f"<p>{q}</p>" if q else "") + _table(head, rows, big) + note(nt))
    return build


def _table(head, rows, big):
    th = "".join(f"<th>{h}</th>" for h in head)
    trs = []
    for r in rows:
        scaff = any(isinstance(c, S) for c in r)
        tds = []
        for c in r:
            if isinstance(c, S):
                tds.append(f'<td class="scaffold">{c}</td>')
            elif isinstance(c, A):
                inner = f'<span class="wsa-in">{c}</span>' if ANSWERS and c else ""
                tds.append(f'<td class="{"fill-lg" if big else "fill-md"}">{inner}</td>')
            else:
                tds.append(f"<td>{c}</td>")
        trcls = ' class="scaffold"' if scaff else ""
        trs.append(f"<tr{trcls}>" + "".join(tds) + "</tr>")
    return f'<table class="wtbl"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table>'


def parts(q, subs, nt=None):
    """A question with (a), (b)... each on its own line with its own box.
    subs: list of (text, ans) or (text, ans, 'word'|'calc'|rows)."""
    def build(n):
        out = [f"<p>{q}</p>"] if q else []
        for i, s in enumerate(subs):
            text, ans = s[0], s[1]
            kind = s[2] if len(s) > 2 else None
            box = (lines(ans, word=True) if kind == "word" else workbox(ans, "sm") if kind == "calc"
                   else lines(ans, kind if isinstance(kind, int) else None))
            out.append(f'<div class="sub-q"><span class="sl">({"abcdefgh"[i]})</span>{text}{box}</div>')
        return _q(n, "".join(out) + note(nt))
    return build


def sort(q, items, cols, nt=None):
    """Sort the chips into columns. cols: {heading: [answers...]}."""
    def build(n):
        chips = "".join(f'<span class="chip">{c}</span>' for c in items)
        cs = []
        for head, ans in cols.items():
            inner = ('<div class="wsa-in">' + "<br>".join(ans) + "</div>") if ANSWERS else ""
            cs.append(f'<div class="sortcol"><div class="sc-head">{head}</div><div class="sc-body">'
                      f'<div class="lines" data-lines="{max(3, len(ans))}">{inner}</div></div></div>')
        return _q(n, f'<p>{q}</p><div class="chips">{chips}</div>'
                     f'<div class="sortcols" data-cols="{len(cols)}">{"".join(cs)}</div>{note(nt)}')
    return build


# ------------------------------------------------------------------ parts
def vocab(words):
    """Key vocabulary: word + definition to write. First row scaffolded."""
    rows = []
    for i, (w, d) in enumerate(words):
        rows.append([S(w), S(d)] if i == 0 else [f"<strong>{w}</strong>", A(d)])
    return ("Key vocabulary", "Write what each word means. The first one is done for you.",
            [table("", ["Word", "Meaning"], rows, big=False)])


def part(title, qs, instr=""):
    return (title, instr, qs)


# ------------------------------------------------------------------ pages
HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bitter:wght@500;700;800&family=Caveat:wght@500;700&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/css/tokens.css">
<link rel="stylesheet" href="../../assets/css/worksheet.css">
<link rel="stylesheet" href="../../assets/css/sitenav.css">
<script src="../../assets/js/sitenav.js" defer></script>
<link rel="icon" href="../../assets/icons/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../../assets/icons/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="../../assets/icons/apple-touch-icon.png">
<link rel="manifest" href="../../site.webmanifest">
<meta name="theme-color" content="#24576f">
</head>
<body class="worksheet-page {theme}">
"""


def sheet_body(unit, sh, staff=False):
    """The .sheet for one worksheet (no page chrome)."""
    _box[0] = 0
    qn = 0
    out = []
    flag = '<span class="staff-flag">Answers</span>' if staff else ""
    out.append(f'<div class="sheet{" staff" if staff else ""}" id="ws{sh["n"]}">')
    out.append(f'  <div class="ws-head">\n    <div class="ws-tag">Year 7 Science &middot; {unit["name"]} &middot; Revision</div>')
    out.append(f'    <h1><span class="lnum">Worksheet {sh["n"]}</span>{sh["title"]}{flag}</h1>')
    out.append(f'    <p class="ws-sub">{sh["sub"]}</p>')
    out.append('    <div class="namebar"><span>Name</span><span>Class</span><span>Date</span></div>\n  </div>')
    for li, (title, instr, qs) in enumerate(sh["parts"]):
        out.append('  <section class="part">')
        out.append(f'    <div class="part-head"><span class="part-label">Part {"ABCDEFG"[li]}</span>'
                   f'<span class="part-title">{title}</span></div>')
        if instr:
            out.append(f'    <p class="part-instr">{instr}</p>')
        for q in qs:
            if title == "Key vocabulary":
                out.append(q(0).replace('<span class="qn">0</span>', '<span class="qn"></span>'))
            else:
                qn += 1
                out.append(q(qn))
        out.append("  </section>")
    out.append(f'  <div class="ws-foot"><span>Worksheet {sh["n"]} &middot; {sh["title"]}</span>'
               f'<span>{sh.get("ref", "")}</span></div>')
    out.append("</div>")
    return "\n".join(out)


def student_page(unit, sh):
    global ANSWERS
    ANSWERS = False
    title = f'Worksheet {sh["n"]} &middot; {sh["title"]} | {unit["name"]}'
    bar = (f'<div class="ws-bar">\n  <a href="index.html">&#8592; Unit home</a>\n'
           f'  <a href="{sh["deck"]}">Lesson {sh["lesson"]} slides</a>\n  <span class="spacer"></span>\n'
           f'  <span class="hint">One sheet, front and back</span>\n'
           f'  <button type="button" onclick="window.print()">Print / Save as PDF</button>\n</div>\n')
    return HEAD.format(title=title, theme=unit["theme"]) + "\n" + bar + "\n" + sheet_body(unit, sh) + "\n\n</body>\n</html>\n"


def booklet(unit, sheets, staff):
    """All of a unit's sheets as one printout (students) or the answer payload."""
    global ANSWERS
    ANSWERS = staff
    body = "\n\n".join(sheet_body(unit, sh, staff) for sh in sheets)
    if staff:
        return body          # the payload is only the sheets; the shell supplies the page
    title = f'Revision Worksheets &middot; all {len(sheets)} | {unit["name"]}'
    bar = ('<div class="ws-bar">\n  <a href="index.html">&#8592; Unit home</a>\n  <span class="spacer"></span>\n'
           f'  <span class="hint">{len(sheets)} sheets, each printed front and back</span>\n'
           '  <button type="button" onclick="window.print()">Print / Save as PDF</button>\n</div>\n')
    return HEAD.format(title=title, theme=unit["theme"]) + "\n" + bar + "\n" + body + "\n\n</body>\n</html>\n"


PLACEHOLDER = 'var BLOB = {v:2, iv:"", ct:"", keys:[]};'


def shell(unit, sheets, template, old, sha):
    """The lock page, from an existing v2 shell. Keeps the BLOB already there
    only if it was made from this exact payload (the sha is recorded in the
    shell), so a stale blob can never survive a content change."""
    s = template
    blob = PLACEHOLDER
    if old and f"payload-sha256: {sha}" in old:
        m = re.search(r"^\s*var BLOB = .*$", old, re.M)
        if m:
            blob = m.group(0).strip()
    s = re.sub(r"^\s*var BLOB = .*$", "  " + blob, s, count=1, flags=re.M)
    s = re.sub(r"<title>.*?</title>", f'<title>Revision Worksheets &mdash; Answers | {unit["name"]}</title>', s)
    s = re.sub(r"<h1>.*?</h1>", "<h1>Revision Worksheets &mdash; Answers</h1>", s, count=1)
    s = re.sub(r'<p class="sub">.*?</p>',
               f'<p class="sub">All {len(sheets)} revision worksheets with the answers written in red, one sheet each, '
               'ready to print as a marking copy.</p>', s, count=1, flags=re.S)
    s = re.sub(r'<div class="meta-row">.*?</div>',
               f'<div class="meta-row">\n    <span>{len(sheets)} worksheets</span><span>&middot;</span>\n'
               '    <span>One A4 sheet each, front and back</span>\n  </div>', s, count=1, flags=re.S)
    s = re.sub(r'<div class="teacher-note">.*?</div>',
               '<div class="teacher-note">\n    <strong>How to use:</strong> answers are model responses, not the only '
               'acceptable wording &mdash; accept any answer that shows the same understanding. Red italic notes are '
               'marking guidance.\n  </div>', s, count=1, flags=re.S)
    s = s.replace("theme-science", unit["theme"])
    s = re.sub(r"\n<!-- payload-sha256: \w+ -->", "", s)
    s = s.replace("<body", f"<!-- payload-sha256: {sha} -->\n<body", 1)
    return s


# ------------------------------------------------------------------ checks
def unfill(payload_sheet):
    """Strip the red overlay so the answer copy should equal the student sheet."""
    s = payload_sheet
    s = re.sub(r'<span class="wsa-in">.*?</span>', "", s, flags=re.S)
    s = re.sub(r'<div class="wsa-in">.*?</div>', "", s, flags=re.S)
    s = re.sub(r'<span class="wsa-note">.*?</span>', "", s, flags=re.S)
    s = re.sub(r'<div class="wsa">.*?</div>', "", s, flags=re.S)
    s = re.sub(r'(<div class="lines thirds) filled(" data-lines="\d+">).*?</div>', r"\1\2</div>", s, flags=re.S)
    s = s.replace(' class="opt chosen"', ' class="opt"').replace('<span class="staff-flag">Answers</span>', "")
    s = s.replace('<div class="sheet staff"', '<div class="sheet"')
    return s


def verify(unit, sheets):
    global ANSWERS
    problems = []
    for sh in sheets:
        ANSWERS = False
        stu = sheet_body(unit, sh)
        ANSWERS = True
        ans = sheet_body(unit, sh, staff=True)
        if unfill(ans) != stu:
            problems.append(f'Worksheet {sh["n"]}: answer copy does not strip back to the student sheet')
        # every answer slot has an answer
        n_slots = stu.count('class="lines thirds"') + stu.count('class="fill-lg"') + stu.count('class="fill-md"') \
            + stu.count('class="blank"') + stu.count('class="drawbox"') + stu.count('class="sortcol"')
        n_ans = ans.count('class="lines thirds filled"') + ans.count('<span class="wsa-in">') \
            + ans.count('<div class="wsa-in">') + ans.count('<div class="wsa">')
        if n_ans < n_slots:
            problems.append(f'Worksheet {sh["n"]}: {n_slots - n_ans} answer slot(s) with no answer')
        if stu.count('class="opts') != ans.count('class="opt chosen"'):
            problems.append(f'Worksheet {sh["n"]}: a multiple-choice question has no answer')
        txt = re.sub(r"<[^>]+>", " ", stu.split("ws-foot")[0])
        hits = re.findall(r"[^.]*\b(?:booklet|page \d+|p\. ?\d+|figure \d|(?:in|from) the reading|the slide)\b[^.]*", txt, re.I)
        if hits:
            problems.append(f'Worksheet {sh["n"]}: refers outside the sheet: {hits[:2]}')
    return problems


async def _pages(browser, path):
    from pypdf import PdfReader
    pg = await browser.new_page()
    await pg.route(lambda u: not u.startswith("file:"), lambda r: r.abort())
    await pg.goto("file://" + os.path.abspath(path))
    await pg.wait_for_timeout(150)
    pdf = await pg.pdf(format="A4", prefer_css_page_size=True, print_background=True)
    await pg.close()
    return len(PdfReader(io.BytesIO(pdf)).pages)


async def _fit_all(unit_dir, unit, sheets):
    """Grow every writing box as far as the sheet allows; shrink if over 2 pages."""
    from playwright.async_api import async_playwright
    global ROWS
    report = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        tmp = os.path.join(unit_dir, "_fit_tmp.html")
        try:
            for sh in sheets:
                def render(rows):
                    global ROWS
                    ROWS = rows
                    open(tmp, "w", encoding="utf8").write(student_page(unit, sh))
                ROWS = {}
                student_page(unit, sh)
                nbox = _box[0]
                lim = dict(LIMITS)
                rows = {k: lim[k][0] for k in range(1, nbox + 1)}
                render(rows)
                pages = await _pages(b, tmp)
                if pages > 2:
                    report.append(f'Worksheet {sh["n"]}: {pages} pages even at the smallest writing boxes -- shorten it')
                    sh["rows"] = rows
                    continue
                # grow every box together while the sheet still fits ...
                while True:
                    trial = {k: min(v + 1, lim[k][1]) for k, v in rows.items()}
                    if trial == rows:
                        break
                    render(trial)
                    if await _pages(b, tmp) > 2:
                        break
                    rows = trial
                # ... then round-robin, one box at a time, until a 3rd page appears
                grew = True
                while grew:
                    grew = False
                    for k in range(1, nbox + 1):
                        if rows[k] >= lim[k][1]:
                            continue
                        rows[k] += 1
                        render(rows)
                        if await _pages(b, tmp) > 2:
                            rows[k] -= 1
                        else:
                            grew = True
                # the red answer copy must also stay on one sheet: shrink the
                # biggest boxes a step at a time until it does
                def render_ans(rows):
                    global ROWS, ANSWERS
                    ROWS = rows
                    ANSWERS = True
                    page = student_page(unit, sh)
                    ANSWERS = True
                    body = sheet_body(unit, sh, staff=True)
                    ANSWERS = False
                    open(tmp, "w", encoding="utf8").write(page.split('<div class="sheet"')[0] + body + "\n</body>\n</html>\n")
                render_ans(rows)
                while await _pages(b, tmp) > 2:
                    k = max((k for k in rows if rows[k] > lim[k][0]), key=lambda k: rows[k] - lim[k][0], default=None)
                    if k is None:
                        report.append(f'Worksheet {sh["n"]}: answer copy runs past one sheet -- shorten an answer')
                        break
                    rows[k] -= 1
                    render_ans(rows)
                render(rows)
                sh["rows"] = dict(rows)
                sh["pages"] = await _pages(b, tmp)
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
        await b.close()
    return report


def load(unit_dir):
    src = os.path.join(unit_dir, "worksheet-src", "sheets.py")
    spec = importlib.util.spec_from_file_location("sheets", src)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["revision_worksheets"] = sys.modules[__name__]
    spec.loader.exec_module(mod)
    return mod.UNIT, mod.SHEETS


def main(argv):
    global ROWS, ANSWERS
    unit_dir = argv[1].rstrip("/")
    check = "--check" in argv
    unit, sheets = load(unit_dir)
    probs = verify(unit, sheets)
    probs += asyncio.run(_fit_all(unit_dir, unit, sheets))
    for sh in sheets:            # answer copies must also stay on one sheet
        ROWS = sh["rows"]
    if probs:
        print("\n".join(probs))
        return 1
    if check:
        print(f"{len(sheets)} sheets OK")
        return 0
    template = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                 "year7-science", "bio-ecosystems", "worksheets-all-solutions.html"), encoding="utf8").read() \
        if not unit.get("shell_template") else open(unit["shell_template"], encoding="utf8").read()
    for sh in sheets:
        ROWS = sh["rows"]
        open(os.path.join(unit_dir, f'worksheet{sh["n"]}.html'), "w", encoding="utf8").write(student_page(unit, sh))
    # booklets use each sheet's own fitted rows
    def book(staff):
        global ROWS, ANSWERS
        ANSWERS = staff
        parts_ = []
        for sh in sheets:
            ROWS = sh["rows"]
            parts_.append(sheet_body(unit, sh, staff))
        return "\n\n".join(parts_)
    stu = booklet(unit, sheets, False)
    stu = stu.split('<div class="sheet"', 1)[0] + book(False) + "\n\n</body>\n</html>\n"
    open(os.path.join(unit_dir, "worksheets-all.html"), "w", encoding="utf8").write(stu)
    payload = book(True) + "\n"
    open(os.path.join(unit_dir, "worksheets-all-solutions-payload.html"), "w", encoding="utf8").write(payload)
    import hashlib
    sha = hashlib.sha256(payload.encode()).hexdigest()[:16]
    shell_path = os.path.join(unit_dir, "worksheets-all-solutions.html")
    old = open(shell_path, encoding="utf8").read() if os.path.exists(shell_path) else ""
    open(shell_path, "w", encoding="utf8").write(shell(unit, sheets, template, old, sha))
    print(f'{unit_dir}: {len(sheets)} sheets, ' +
          ", ".join(f'W{sh["n"]} {sh["pages"]}p' for sh in sheets))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
