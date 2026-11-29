#!/usr/bin/env python3
"""Makes the Unit 1 workbooks run both ways: downloaded in marimo, and in a
browser through the WASM export.

Three changes per notebook:
  1. The header cell becomes a bootstrap that, in the browser, fetches the unit
     dataset into Pyodide's virtual filesystem and points contract at it.
     Locally that branch is skipped and the old sys.path line still applies.
  2. `import wNN_xxx as bank` becomes `from checks import wNN_xxx as bank`, and
     the cell takes `contract` so it cannot run before the bootstrap — the
     banks resolve their fixture paths at import time. Reached only through
     checks/__init__.py's sys.path shim, those modules are also invisible to
     the export's import tracing and would be left out of the wheel.
  3. W03 only: its three exercises check a database file the student built on
     their own computer, which the browser cannot see. In the browser those
     panels say so instead of reporting a missing file.

Idempotent: a notebook already converted is left alone.
"""
import pathlib
import re
import sys

# Every bank imports both databases at module level, so all eight notebooks
# need them. The CSVs are small; fetching one list everywhere beats eight
# per-notebook lists that quietly rot when the dataset is regenerated.
DATA = ('"climate.db", "climate-raw.db", "observation.csv",\n'
        '             "observations_raw.csv", "station.csv", "region.csv"')

OLD_HEADER = '''@app.cell(hide_code=True)
def _():
    import marimo as mo
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "checks"))
    from contract import data_path
    nb_dir = os.path.dirname(os.path.abspath(__file__))
    return data_path, mo, nb_dir, os, sys'''

NEW_HEADER = '''@app.cell(hide_code=True)
async def _():
    import marimo as mo
    import sys, os

    # This notebook runs two ways: downloaded and opened in marimo, or in the
    # browser with no filesystem beside it. In the browser the dataset still
    # lives on the site, so fetch it into the virtual filesystem first;
    # everything below then reads the files normally.
    WASM = sys.platform == "emscripten"
    NEEDS = (%s)

    if WASM:
        from pyodide.http import pyfetch
        # notebook_location() is documented as the base you join "public" to,
        # but accept the page URL too rather than depend on which it is.
        base = str(mo.notebook_location()).rstrip("/")
        if base.endswith(".html"):
            base = base.rsplit("/", 1)[0]
        base += "/../data/"
        os.makedirs("/data", exist_ok=True)
        for _name in NEEDS:
            _r = await pyfetch(base + _name)
            if _r.status != 200:
                raise RuntimeError(
                    f"Could not load {_name} ({_r.status}) from {base} - "
                    "the unit dataset is not where this page expected it.")
            with open("/data/" + _name, "wb") as _f:
                _f.write(await _r.bytes())
        nb_dir = "/data"
    else:
        nb_dir = os.path.dirname(os.path.abspath(__file__))
        sys.path.insert(0, nb_dir)

    # Imported through the package, not as a bare `import contract`: the export
    # traces imports to decide what to ship, and a module reached only through
    # checks/__init__.py's sys.path shim is left out of the wheel.
    from checks import contract
    if WASM:
        contract.set_data_dir(nb_dir)

    data_path = contract.data_path
    return NEEDS, WASM, contract, data_path, mo, nb_dir, os, sys''' % DATA

BANK_RE = re.compile(
    r'@app\.cell\(hide_code=True\)\ndef _\(\):\n    import (w\d\d_\w+) as bank\n    CHECKS = bank\.build\(\)\n    return CHECKS, bank')

BANK_NEW = (
    '@app.cell(hide_code=True)\n'
    'def _(contract):\n'
    '    # Takes `contract` so this cell can only run after the bootstrap\n'
    '    # above: the bank resolves its fixture paths at import time.\n'
    '    from checks import \\1 as bank\n'
    '    CHECKS = bank.build()\n'
    '    return CHECKS, bank')

# W03's panels check a file on the student's own computer.
W03_OLD = '''def _({args}, nb_dir, os, panel):
    panel("{eid}", {ans} if os.path.isabs({ans}) else os.path.join(nb_dir, {ans}))'''
W03_NEW = '''def _(WASM, {args}, mo, nb_dir, os, panel):
    mo.md(
        "**{eid} \\u2014 needs the downloadable workbook.** This exercise checks a "
        "database file you built on your own computer, which this page cannot see. "
        "Download the notebook from the workbooks page to do it."
    ) if WASM else panel(
        "{eid}", {ans} if os.path.isabs({ans}) else os.path.join(nb_dir, {ans}))'''


def convert(path: pathlib.Path) -> str:
    src = path.read_text(encoding="utf-8")
    if "emscripten" in src:
        return "already converted"

    if OLD_HEADER not in src:
        sys.exit(f"{path.name}: header cell is not the shape this script expects — convert it by hand")
    src = src.replace(OLD_HEADER, NEW_HEADER)

    src, n = BANK_RE.subn(BANK_NEW, src)
    if n != 1:
        sys.exit(f"{path.name}: expected one bank-import cell, found {n}")

    notes = ""
    if path.name.startswith("W03"):
        for eid in ("3.1", "3.2", "3.3"):
            ans = "answer_" + eid.replace(".", "_")
            old = W03_OLD.format(args=ans, eid=eid, ans=ans)
            if old not in src:
                sys.exit(f"{path.name}: could not find the {eid} panel cell")
            src = src.replace(old, W03_NEW.format(args=ans, eid=eid, ans=ans))
        notes = " (+3 schema panels gated)"

    path.write_text(src, encoding="utf-8")
    return "converted" + notes


if __name__ == "__main__":
    folder = pathlib.Path(sys.argv[1])
    for nb in sorted(folder.glob("W0*.py")):
        print(f"  {nb.name}: {convert(nb)}")
