import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
async def _():
    import marimo as mo
    import importlib, sys, os

    # This notebook runs two ways: downloaded and opened in marimo, or in the
    # browser with no filesystem beside it. In the browser the dataset still
    # lives on the site, so fetch it into the virtual filesystem first;
    # everything below then reads the files normally.
    WASM = sys.platform == "emscripten"
    NEEDS = ("climate.db", "climate-raw.db", "observation.csv",
             "observations_raw.csv", "station.csv", "region.csv")
    CHECK_FILES = ("__init__.py", "contract.py", "w03_database_design.py")

    if WASM:
        from pyodide.http import pyfetch

        async def _grab(url, dest):
            _r = await pyfetch(url)
            if _r.status != 200:
                raise RuntimeError(f"Could not load {url} ({_r.status}).")
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "wb") as _f:
                _f.write(await _r.bytes())

        # Finding the unit folder from here is not obvious. The cell runs in a
        # web worker, so there is no window.location for the page, and
        # mo.notebook_location() reports the folder marimo's own runtime was
        # loaded from - which this site shares across every workbook, so it is
        # /assets/marimo, not the folder holding this page. Hence: derive the
        # site root from it, and still probe, so a build with its own assets
        # beside the page keeps working.
        _loc = str(mo.notebook_location()).rstrip("/")
        _root = _loc.split("/assets/")[0]
        _unit, _tried = None, []
        for _cand in (_root + "/year11-applied-computing/unit-1",
                      _loc + "/..", _loc + "/../..", _loc):
            try:
                _status = (await pyfetch(_cand + "/data/climate.db")).status
            except Exception as _e:
                _status = type(_e).__name__
            _tried.append(f"{_cand} -> {_status}")
            if _status == 200:
                _unit = _cand
                break
        if _unit is None:
            raise RuntimeError(
                f"Could not find the unit folder. notebook_location()={_loc!r}. "
                "Tried: " + " | ".join(_tried))

        for _name in NEEDS:
            await _grab(f"{_unit}/data/{_name}", "/site/data/" + _name)
        for _name in CHECK_FILES:
            await _grab(f"{_unit}/workbooks/checks/{_name}", "/site/checks/" + _name)
        sys.path.insert(0, "/site")
        nb_dir = "/site/data"
    else:
        nb_dir = os.path.dirname(os.path.abspath(__file__))
        sys.path.insert(0, nb_dir)

    # Imported by name, not with `from checks import ...`: a static import of a
    # local package makes the browser build ship it as a wheel and depend on it
    # through PEP 723, which micropip cannot resolve from a relative path.
    contract = importlib.import_module("checks.contract")
    if WASM:
        contract.set_data_dir(nb_dir)

    data_path = contract.data_path
    return CHECK_FILES, NEEDS, WASM, contract, data_path, importlib, mo, nb_dir, os, sys


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        # Workbook 3 — Database design

        Goes with **Topics 10 and 11**. You are going to build the database yourself, in DB Browser for SQLite,
        and this workbook will check it. Three checks, each stricter than the last.
        """
    )
    return


@app.cell(hide_code=True)
def _(contract, importlib):
    # Takes `contract` so this cell can only run after the bootstrap
    # above: the bank resolves its fixture paths at import time.
    bank = importlib.import_module("checks.w03_database_design")
    CHECKS = bank.build()
    return CHECKS, bank


@app.cell(hide_code=True)
def _(CHECKS, mo):
    def panel(eid, submission):
        c = CHECKS[eid]
        r = c.run(submission)
        head = f"**{eid} — {'correct' if r.passed else 'not yet'}**"
        rows = ""
        if isinstance(r.detail, list) and r.detail:
            shown = r.detail[:6]
            width = len(shown[0]) if isinstance(shown[0], tuple) else 1
            rows = ("\n\n|" + " |" * width + "\n|" + " --- |" * width + "\n"
                    + "\n".join("| " + " | ".join(str(x) for x in row) + " |" for row in shown))
            if len(r.detail) > 6:
                rows += f"\n\n*{len(r.detail) - 6} more row(s)*"
        return mo.md(head + "\n\n" + r.feedback + rows)
    return (panel,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Key words for today

        `entity`  ·  `attribute`  ·  `record`  ·  `primary key`  ·  `foreign key`  ·  `one-to-many`  ·  `normalisation`  ·  `referential integrity`  ·  `orphan record`
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## The problem with one big table

        Run this cell. It prints the column names of the raw extract and the first two rows.
        """
    )
    return


@app.cell
def _(data_path):
    import csv
    raw = list(csv.DictReader(open(data_path("observations_raw.csv"), encoding="utf-8")))
    list(raw[0].keys())
    return (csv, raw)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        Look at what repeats. `Mildura Airport`, `Mallee` and `VIC` are written out **365 times** between them. Every one of those copies is a chance to spell it differently, and you saw in Workbook 2 that some of them are.

        Run this to see the scale of it.
        """
    )
    return


@app.cell
def _(raw):
    names = {}
    for r in raw:
        names[r["station_name"]] = names.get(r["station_name"], 0) + 1
    sorted(names.items(), key=lambda kv: -kv[1])
    return (names, r)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## The design you are building

        Three tables, because the data describes three different kinds of thing:

        | table | primary key | holds |
        | --- | --- | --- |
        | `region` | `region_id` | the four regions and their state |
        | `station` | `station_id` | the six stations, each naming its region |
        | `observation` | `obs_id` | one row per station per day |

        Two foreign keys: `station.region_id` → `region.region_id`, and `observation.station_id` → `station.station_id`.

        Column names are **lower_snake_case** throughout — no capitals, no spaces, no hyphens. That is a convention, not a rule of SQLite, and the check enforces it because every professional codebase does.
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Building it

        In DB Browser for SQLite:

        (a) **File → New Database**, and save it as `climate-mine.db` **in the same folder as this workbook**.

        (b) **Create Table** for `region` first. A table can only reference one that already exists, so build them in the order region, station, observation.

        (c) For each primary key, tick **PK** and **NN** (not null).

        (d) For each foreign key, use the **Foreign Key** column in the table designer.

        (e) **File → Import → Table from CSV file** for the data. Import `region.csv`, `station.csv` and `observation.csv` from the `data` folder into the matching table.

        (f) **Write Changes** before you check. DB Browser holds your edits in memory until you do, and this workbook reads the file on disk.
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 3.1 — the three tables exist

        Type the name of your database file below. It must sit in the same folder as this workbook.
        """
    )
    return


@app.cell
def _():
    answer_3_1 = 'climate-mine.db'
    return (answer_3_1,)


@app.cell(hide_code=True)
def _(WASM, answer_3_1, mo, nb_dir, os, panel):
    mo.md(
        "**3.1 \u2014 needs the downloadable workbook.** This exercise checks a "
        "database file you built on your own computer, which this page cannot see. "
        "Download the notebook from the workbooks page to do it."
    ) if WASM else panel(
        "3.1", answer_3_1 if os.path.isabs(answer_3_1) else os.path.join(nb_dir, answer_3_1))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 3.2 — the keys and the naming

        Same file. This check looks at the primary keys, and at whether every table and column name is lower_snake_case.
        """
    )
    return


@app.cell
def _():
    answer_3_2 = 'climate-mine.db'
    return (answer_3_2,)


@app.cell(hide_code=True)
def _(WASM, answer_3_2, mo, nb_dir, os, panel):
    mo.md(
        "**3.2 \u2014 needs the downloadable workbook.** This exercise checks a "
        "database file you built on your own computer, which this page cannot see. "
        "Download the notebook from the workbooks page to do it."
    ) if WASM else panel(
        "3.2", answer_3_2 if os.path.isabs(answer_3_2) else os.path.join(nb_dir, answer_3_2))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 3.3 — the relationships hold

        Same file again. This check looks for the two foreign keys, and then counts rows that point at a record which does not exist.

        If it reports orphans: SQLite declares foreign keys but does **not** enforce them unless you turn them on. In DB Browser that is **Edit → Preferences → Database → Foreign keys**. Clean the orphan rows out of your import file and import again.
        """
    )
    return


@app.cell
def _():
    answer_3_3 = 'climate-mine.db'
    return (answer_3_3,)


@app.cell(hide_code=True)
def _(WASM, answer_3_3, mo, nb_dir, os, panel):
    mo.md(
        "**3.3 \u2014 needs the downloadable workbook.** This exercise checks a "
        "database file you built on your own computer, which this page cannot see. "
        "Download the notebook from the workbooks page to do it."
    ) if WASM else panel(
        "3.3", answer_3_3 if os.path.isabs(answer_3_3) else os.path.join(nb_dir, answer_3_3))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ---

        **In your booklet:** draw the entity relationship diagram for the database you just built. Mark the primary keys, the foreign keys and the direction of each one-to-many relationship. Then write one sentence on what the one big table made impossible that three tables make easy.
        """
    )
    return


if __name__ == "__main__":
    app.run()
