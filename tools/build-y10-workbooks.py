#!/usr/bin/env python3
"""Builds the Year 10 Algorithmics marimo workbooks from their specs.

    python3 tools/build-y10-workbooks.py year10-algorithmics/first-programs           # write W*.py
    python3 tools/build-y10-workbooks.py year10-algorithmics/first-programs --check   # exit 1 if stale
    python3 tools/build-y10-workbooks.py year10-algorithmics/first-programs --test    # run every check

Each workbook is a spec, `<unit>/workbooks/spec/wNN.py`, listing its cells:
markdown, runnable examples, and tasks. A task is a scaffold the student edits
plus a hidden check that reads what their cell defined and says what to fix.
This script turns a spec into a marimo notebook, `<unit>/workbooks/WNN-slug.py`,
which tools/build-workbooks-web.py then exports for the browser.

WHY GENERATED. Every notebook carries the same check helper (there is no
package to import: the browser build would have to ship it as a wheel, which
is the hard part of the Applied Computing workbooks and buys nothing here).
Thirty-odd hand-kept copies of one helper drift the first time it is fixed.
So the helper lives once, below, and is stamped into every notebook. Never
hand-edit a generated W*.py: edit the spec, or this file, and re-run.

THE TEST. Model answers are staff-only (the course plan keeps them out of the
public repo), so they live in `<unit>/workbooks/spec/solutions.py`, which is
gitignored. `--test` builds each notebook three ways and runs it headless:
  - as shipped: every task must read "not started" or "not yet", never "correct";
  - with the model answer in every task: every task must read "correct";
  - with each listed wrong answer in turn: that task must read "not yet".
A check that passes everything checks nothing, and the last two runs are the
only way to see that. A task with no model answer fails the test.
"""
import argparse
import importlib.util
import pathlib
import re
import sys
import tempfile
import textwrap

from marimo._ast.cell import CellConfig
from marimo._ast.codegen import generate_filecontents
from marimo._ast.app_config import _AppConfig

ROOT = pathlib.Path(__file__).resolve().parent.parent

# ─────────────────────────────────────────────────────────────────────────────
# The helper stamped into every notebook. Its names (mo, check_task, output_of,
# is_gap, wb_results) are reserved: a student cell that reuses one gets
# marimo's "defined in another cell" error, which Workbook 3.2 explains.
# ─────────────────────────────────────────────────────────────────────────────
HELPER = '''
# The workbook's checking tools. You don't need to read or change this cell.
import marimo as mo
import contextlib as _contextlib
import io as _io

# Filled in by every check as it runs; the build test reads it.
wb_results = {}

# A loop that never ends would freeze this page for good: in the browser,
# marimo can't interrupt running code on a site like this one. So count the
# lines each cell runs, and stop it with a message well before that.
#
# This uses sys.monitoring (Python 3.12+), not sys.settrace: a trace function
# that raises is switched off by Python for good, so a settrace guard stops
# the first runaway loop and then silently stops guarding. Monitoring
# callbacks can raise every time.
import sys as _sys
_STEP_LIMIT = __STEP_LIMIT__
_steps = [0]
_MESSAGE = (f"Stopped after {_STEP_LIMIT:,} steps. A loop that never ends is the "
            "usual cause: check that something inside the loop changes, so "
            "its condition becomes False.")

# Cells' code: "__marimo__cell_..." in the editor and the browser; the
# notebook's own file when marimo runs it as a script (as the build test does).
_HERE = _sys._getframe().f_code.co_filename

def _wb_is_cell(_fn):
    return "__marimo__cell_" in _fn or _fn == "cell" or _fn == _HERE

_mon = getattr(_sys, "monitoring", None)
if _mon is not None:
    _E = _mon.events
    _TOOL = None
    for _t in (4, 3, 2, 1):
        _who = _mon.get_tool(_t)
        if _who == "workbook-guard":
            _mon.free_tool_id(_t)       # this cell ran before: start afresh
        if _mon.get_tool(_t) is None:
            _mon.use_tool_id(_t, "workbook-guard")
            _TOOL = _t
            break

    def _wb_start(_code, _offset):
        if not _wb_is_cell(_code.co_filename):
            return _mon.DISABLE         # library code: never look again
        if _code.co_name == "<module>" or (_code.co_filename == _HERE and _code.co_name == "_"):
            _steps[0] = 0               # a cell starting to run (as a script, cells are functions named _)
        _mon.set_local_events(_TOOL, _code, _E.LINE)

    def _wb_line(_code, _line):
        _steps[0] += 1
        if _steps[0] > _STEP_LIMIT:
            _steps[0] = 0
            raise RuntimeError(_MESSAGE)

    if _TOOL is not None:
        _mon.register_callback(_TOOL, _E.PY_START, _wb_start)
        _mon.register_callback(_TOOL, _E.LINE, _wb_line)
        _mon.set_events(_TOOL, _E.PY_START)
else:
    def _wb_line(_frame, _event, _arg):
        if _event == "line":
            _steps[0] += 1
            if _steps[0] > _STEP_LIMIT:
                _steps[0] = 0
                raise RuntimeError(_MESSAGE)
        return _wb_line

    def _wb_call(_frame, _event, _arg):
        if _wb_is_cell(_frame.f_code.co_filename):
            if _frame.f_code.co_name == "<module>":
                _steps[0] = 0
            return _wb_line
        return None

    _sys.settrace(_wb_call)

def is_gap(value):
    """True while a scaffold gap still holds the ... placeholder."""
    return value is ...

def output_of(fn, *args):
    """Calls fn(*args) and returns (what it printed, what it returned)."""
    _buf = _io.StringIO()
    with _contextlib.redirect_stdout(_buf):
        _ret = fn(*args)
    return _buf.getvalue(), _ret

def check_task(label, test):
    """Runs one task's test and shows the verdict under the student's cell.

    test() returns None or [] when the answer is right, the string "todo"
    while the scaffold is untouched, or a list of hints, first one shown.
    """
    try:
        _hints = test()
    except NameError as _e:
        _name = str(_e).split("'")[1] if "'" in str(_e) else "a name"
        _hints = "todo:" + _name
    except Exception as _e:
        _hints = [f"When I tested your code it stopped with "
                  f"`{type(_e).__name__}: {_e}`. Read that message: it says what went wrong."]
    # An unfilled ... gap shows up as the value Ellipsis, or as an error about
    # an 'ellipsis' object. Either way the student hasn't started: say so,
    # rather than quoting a confusing message about Ellipsis at them.
    if isinstance(_hints, list) and _hints and "llipsis" in _hints[0]:
        _hints = "todo"
    if _hints is None or _hints == []:
        wb_results[label] = "correct"
        return mo.callout(mo.md(f"**{label} \\u2014 correct.** Well done."), kind="success")
    if isinstance(_hints, str) and _hints.startswith("todo"):
        wb_results[label] = "todo"
        _why = ("Fill in the gaps marked `...`, then run the cell."
                if _hints == "todo" else
                f"Your cell doesn't make `{_hints[5:]}` yet. Run it, or fix the error it shows.")
        return mo.callout(mo.md(f"**{label} \\u2014 not started.** {_why}"), kind="neutral")
    wb_results[label] = "not yet"
    return mo.callout(mo.md(f"**{label} \\u2014 not yet.** {_hints[0]}"), kind="warn")
'''.strip()


# ─────────────────────────────────────────────────────────────────────────────
# Spec vocabulary. A spec module defines UNIT, NUMBER, TITLE, SLUG,
# INTRO and CELLS (the booklet page is looked up); CELLS is a list made with
# the functions below.
# ─────────────────────────────────────────────────────────────────────────────
class Cell:
    def __init__(self, kind, **kw):
        self.kind = kind
        self.__dict__.update(kw)


def md(text):
    """A markdown cell (code hidden)."""
    return Cell("md", text=textwrap.dedent(text).strip())


def code(src):
    """A runnable example the student can read, run and change."""
    return Cell("code", src=textwrap.dedent(src).strip())


def task(label, prompt, scaffold, check, stars=0):
    """A task: the prompt, the student's cell (pre-filled with `scaffold`),
    and a hidden check. `check` is the body of a function taking no
    arguments; it returns "todo", a list of hints, or nothing when right."""
    return Cell("task", label=label, prompt=textwrap.dedent(prompt).strip(),
                scaffold=textwrap.dedent(scaffold).strip(),
                check=textwrap.dedent(check).strip(), stars=stars)


def booklet_pages(unit):
    """Lesson start pages, read from the unit page, where booklet_pages.py
    (or the unit build) has already written them from the booklet's .aux.
    One source, so a workbook can't name a different page from the unit page."""
    html = (unit / "index.html").read_text(encoding="utf-8")
    return {int(n): int(p) for n, p in
            re.findall(r'data-label="sec:(\d+)">(\d+)<', html)}


def load(path, vocab=False):
    """Imports a file as a module. Specs get md/code/task handed to them,
    so a spec needs no import line and can't pick up the wrong helper."""
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    if vocab:
        mod.md, mod.code, mod.task = md, code, task
    sys.modules[path.stem] = mod
    spec.loader.exec_module(mod)
    return mod


def check_cell(c):
    body = textwrap.indent(c.check, "    ")
    return (f"# Checks {c.label}. You don't need to read this: the box below says how you're going.\n"
            f"def _test():\n{body}\n\ncheck_task({c.label!r}, _test)")


def md_cell(text):
    return "mo.md(\n    r\"\"\"\n" + textwrap.indent(text, "    ") + "\n    \"\"\"\n)"


def notebook_cells(nb, answers=None, checks=True):
    """(code, hide_code) pairs for one notebook. `answers` maps a task label
    to the code to put in its cell instead of the scaffold. checks=False
    leaves out every check cell: the student copy of a CAT."""
    out = [(HELPER.replace("__STEP_LIMIT__", f"{getattr(nb, 'STEP_LIMIT', 500_000):_}"), True)]
    if getattr(nb, "CAT", False):
        head = f"# {nb.TITLE}\n\n" + textwrap.dedent(nb.INTRO).strip()
    else:
        head = (f"# Workbook {nb.UNIT}.{nb.NUMBER} — {nb.TITLE}\n\n"
                f"Goes with **Lesson {nb.UNIT}.{nb.NUMBER}** · booklet page {nb.BOOKLET_PAGE}.\n\n"
                + textwrap.dedent(nb.INTRO).strip())
    out.append((md_cell(head), True))
    for c in nb.CELLS:
        if c.kind == "md":
            out.append((md_cell(c.text), True))
        elif c.kind == "code":
            out.append((c.src, False))
        else:
            star = " ★" * c.stars
            out.append((md_cell(f"### {c.label}{star}\n\n{c.prompt}"), True))
            src = c.scaffold if answers is None or c.label not in answers else answers[c.label]
            out.append((src, False))
            if checks:
                out.append((check_cell(c), True))
    return out


def title_of(nb):
    if getattr(nb, "CAT", False):
        return nb.TITLE
    return f"Workbook {nb.UNIT}.{nb.NUMBER} \u00b7 {nb.TITLE}"


def render(nb, answers=None, checks=True):
    cells = notebook_cells(nb, answers, checks)
    codes = [c for c, _ in cells]
    configs = [CellConfig(hide_code=h) for _, h in cells]
    header = (f"# GENERATED by tools/build-y10-workbooks.py from spec/{nb.__name__}.py"
              " — do not edit; change the spec and rebuild.")
    return generate_filecontents(codes, ["_"] * len(codes), configs,
                                 config=_AppConfig(width="medium", app_title=title_of(nb)),
                                 header_comments=header)


class fed_input:
    """Answers input() from a spec's TEST_INPUTS while a notebook runs headless,
    in order and round again, so a cell that asks questions can still be tested."""
    def __init__(self, answers):
        self.answers = list(answers) or ["5"]

    def __enter__(self):
        import builtins, itertools
        self.real, feed = builtins.input, itertools.cycle(self.answers)
        builtins.input = lambda prompt="": next(feed)

    def __exit__(self, *exc):
        import builtins
        builtins.input = self.real


def run_marimo(source):
    """Runs a notebook through marimo itself and returns its wb_results.
    Strict: stops at the first error, and catches marimo-only mistakes such
    as a name defined in two cells. Used for the model answers."""
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp) / "nb.py"
        p.write_text(source, encoding="utf-8")
        mod = load(p)
        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()):
            _, defs = mod.app.run()
        return dict(defs["wb_results"])


def run_cells(nb, answers=None):
    """Runs a notebook's cells in order, each in its own try, the way the
    editor isolates a failing cell. Returns wb_results. Used where a cell is
    meant to fail: the shipped scaffolds and the wrong answers."""
    import contextlib, io
    ns = {"__name__": "wb"}
    for src, _ in notebook_cells(nb, answers):
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(src, "cell", "exec"), ns)
        except Exception:
            pass
    return dict(ns.get("wb_results", {}))


def multiply_defined(source):
    """Names made in more than one cell. marimo refuses to run every cell
    involved, and running cells one by one (run_cells) would never notice."""
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp) / "nb.py"
        p.write_text(source, encoding="utf-8")
        mod = load(p)
        try:
            mod.app._maybe_initialize()
        except Exception:
            pass  # an unparsable scaffold; its names are checked via blank
        return sorted(mod.app._graph.get_multiply_defined())


def tasks_of(nb):
    return [c for c in nb.CELLS if c.kind == "task"]


def test(nb, sols):
    fails = []
    labels = [c.label for c in tasks_of(nb)]
    # A scaffold that is broken on purpose (a SyntaxError to find and fix)
    # makes the notebook unrunnable headless, though the editor loads it and
    # shows the error in that cell. Stand in an empty cell for those, so
    # their checks can still be seen to read "not started".
    blank = {}
    for c in tasks_of(nb):
        try:
            compile(c.scaffold, c.label, "exec")
        except SyntaxError:
            blank[c.label] = "pass"
    for name in multiply_defined(render(nb, blank)):
        fails.append(f"`{name}` is made in more than one cell as shipped")
    with fed_input(getattr(nb, "TEST_INPUTS", [])):
        shipped = run_cells(nb, blank)
    for lab in labels:
        if shipped.get(lab) == "correct":
            fails.append(f"{lab}: the scaffold already passes its own check")
        if lab not in shipped:
            fails.append(f"{lab}: its check never ran as shipped")
    missing = [l for l in labels if l not in sols]
    fails += [f"{l}: no model answer in solutions.py" for l in missing]
    model = {l: sols[l][0] for l in labels if l in sols}
    clashes = multiply_defined(render(nb, model))
    for name in clashes:
        fails.append(f"`{name}` is made in more than one cell in the model answers")
    if clashes:
        return fails, len(labels), 0   # marimo won't run it at all
    with fed_input(getattr(nb, "TEST_INPUTS", [])):
        got = run_marimo(render(nb, model))
    for lab in model:
        if got.get(lab) != "correct":
            fails.append(f"{lab}: the model answer reads {got.get(lab)!r}, not 'correct'")
    n_wrong = 0
    for lab in model:
        for i, wrong in enumerate(sols[lab][1]):
            n_wrong += 1
            with fed_input(getattr(nb, "TEST_INPUTS", [])):
                r = run_cells(nb, {**model, lab: wrong}).get(lab)
            if r == "correct":
                fails.append(f"{lab}: wrong answer #{i + 1} is accepted")
    return fails, len(labels), n_wrong


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("unit")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    unit = (ROOT / a.unit).resolve()
    spec_dir = unit / "workbooks" / "spec"
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    specs = sorted(spec_dir.glob("w[0-9][0-9].py"))
    if not specs:
        sys.exit(f"No spec/wNN.py under {unit / 'workbooks'}")
    sols = {}
    if a.test:
        sp = spec_dir / "solutions.py"
        if not sp.is_file():
            sys.exit(f"--test needs {sp.relative_to(ROOT)} (staff-only, gitignored).")
        sols = load(sp).SOLUTIONS
    stale, bad = [], 0
    pages = booklet_pages(unit) if (unit / "index.html").is_file() else {}
    for sp in specs:
        nb = load(sp, vocab=True)
        cat = getattr(nb, "CAT", False)
        if not cat:
            nb.BOOKLET_PAGE = pages[nb.NUMBER]
        out = unit / "workbooks" / f"W{nb.NUMBER:02d}-{nb.SLUG}.py"
        # A CAT gets two notebooks: the student's, with no checks (it would
        # mark itself), and the teacher's, with them, to run over a
        # student's work when marking. Both live in a gitignored folder.
        builds = [(out, render(nb, checks=not cat))]
        if cat:
            builds.append((out.with_name(out.stem + "-teacher.py"), render(nb)))
        for path, text in builds:
            if a.check:
                if not path.is_file() or path.read_text(encoding="utf-8") != text:
                    stale.append(path.name)
            elif not a.test:
                path.write_text(text, encoding="utf-8")
                print(f"  wrote {path.relative_to(ROOT)}")
        if a.test:
            fails, n, w = test(nb, sols)
            bad += len(fails)
            print(f"  {out.name}: {n} tasks, {w} wrong answers tried"
                  + ("" if not fails else "\n    " + "\n    ".join(fails)))
    if a.check:
        if stale:
            sys.exit("Stale (re-run without --check): " + ", ".join(stale))
        print("All workbooks are current.")
    if a.test and bad:
        sys.exit(f"{bad} problem(s).")


if __name__ == "__main__":
    main()
