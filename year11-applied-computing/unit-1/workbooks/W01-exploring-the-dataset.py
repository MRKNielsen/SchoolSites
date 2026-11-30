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
    CHECK_FILES = ("__init__.py", "contract.py", "w01_exploring.py")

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
        # Workbook 1 — Exploring the dataset

        Goes with **Topics 2 and 3**. Before you can analyse data you have to know what you are holding.
        Work through each cell in order. Type your answers where it says to, and the feedback under the cell updates itself.
        """
    )
    return


@app.cell(hide_code=True)
def _(contract, importlib):
    # Takes `contract` so this cell can only run after the bootstrap
    # above: the bank resolves its fixture paths at import time.
    bank = importlib.import_module("checks.w01_exploring")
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

        Write a definition for each as it comes up:

        `data`  ·  `information`  ·  `record`  ·  `field`  ·  `qualitative`  ·  `quantitative`  ·  `data type`
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Loading the data

        Run this cell. It reads the three files into lists of dictionaries.
        """
    )
    return


@app.cell
def _(data_path):
    import csv
    observations = list(csv.DictReader(open(data_path("observation.csv"), encoding="utf-8")))
    stations     = list(csv.DictReader(open(data_path("station.csv"),     encoding="utf-8")))
    regions      = list(csv.DictReader(open(data_path("region.csv"),      encoding="utf-8")))
    len(observations), len(stations), len(regions)
    return (csv, observations, regions, stations)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## What is in a row?

        Look at the first observation and the first station. Notice that **every value is a string** — `csv` does not know your data types. That is the first thing you have to fix.
        """
    )
    return


@app.cell
def _(observations, stations):
    observations[0], stations[0]
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 1.1

        How many observations are in `observation.csv`?
        """
    )
    return


@app.cell
def _():
    answer_1_1 = ''
    return (answer_1_1,)


@app.cell(hide_code=True)
def _(answer_1_1, panel):
    panel("1.1", answer_1_1)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 1.2

        How many weather stations are in `station.csv`?
        """
    )
    return


@app.cell
def _():
    answer_1_2 = ''
    return (answer_1_2,)


@app.cell(hide_code=True)
def _(answer_1_2, panel):
    panel("1.2", answer_1_2)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 1.3

        Every station recorded the same number of days. How many days is that?

        Work it out in the cell below, then type the number in.
        """
    )
    return


@app.cell
def _(observations, stations):
    # work it out here



    return


@app.cell
def _():
    answer_1_3 = ''
    return (answer_1_3,)


@app.cell(hide_code=True)
def _(answer_1_3, panel):
    panel("1.3", answer_1_3)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Finding the extreme

        Here is the pattern for pulling one number out of 2190 rows. `float()` is doing the real work — without it you would be comparing text, and `"9.0"` sorts above `"25.1"`.
        """
    )
    return


@app.cell
def _(observations):
    hottest = max(float(r["max_temp_c"]) for r in observations)
    hottest
    return (hottest,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 1.4

        What was the highest maximum temperature recorded anywhere in the file, in °C?
        """
    )
    return


@app.cell
def _():
    answer_1_4 = ''
    return (answer_1_4,)


@app.cell(hide_code=True)
def _(answer_1_4, panel):
    panel("1.4", answer_1_4)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Your turn without the pattern

        Use the cell below to find the **coldest minimum** anywhere in the file. There is no check on this one — bring the number to the next lesson.
        """
    )
    return


@app.cell
def _(observations):
    # coldest minimum



    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ---

        **Before you leave:** of the seven columns in `observation.csv`, which are quantitative, which are qualitative, and which are identifiers that only look numeric? Write your answer in your booklet.
        """
    )
    return


if __name__ == "__main__":
    app.run()
