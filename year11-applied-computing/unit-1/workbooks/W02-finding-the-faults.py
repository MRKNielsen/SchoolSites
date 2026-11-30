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
    CHECK_FILES = ("__init__.py", "contract.py", "w02_data_quality.py")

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
        # Workbook 2 — Finding the faults

        Goes with **Topic 4**. This is the raw extract, exactly as a data dump arrives.
        It has nine kinds of fault in it. Your job is to find and count them — and to name the damage each one does.
        """
    )
    return


@app.cell(hide_code=True)
def _(contract, importlib):
    # Takes `contract` so this cell can only run after the bootstrap
    # above: the bank resolves its fixture paths at import time.
    bank = importlib.import_module("checks.w02_data_quality")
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

        The five quality factors from Topic 4, plus what you will meet today:

        `accuracy`  ·  `bias`  ·  `integrity`  ·  `relevance`  ·  `reliability`  ·  `outlier`  ·  `missing value`  ·  `duplicate`  ·  `orphan record`
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## The raw extract

        `observations_raw.csv` is one wide table — denormalised, unvalidated, and wrong in nine different ways. Load it and look at a row.
        """
    )
    return


@app.cell
def _(data_path):
    import csv
    raw = list(csv.DictReader(open(data_path("observations_raw.csv"), encoding="utf-8")))
    raw[0]
    return (csv, raw)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 2.1

        How many data rows does the raw extract hold? The header line does not count.

        *(The clean dataset holds 2190. This one does not.)*
        """
    )
    return


@app.cell
def _():
    answer_2_1 = ''
    return (answer_2_1,)


@app.cell(hide_code=True)
def _(answer_2_1, panel):
    panel("2.1", answer_2_1)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Missing values

        An empty cell is **not** a zero. Zero means somebody stood at the gauge and measured no rain. Empty means nobody recorded anything. Treating one as the other drags every average you compute afterwards.
        """
    )
    return


@app.cell
def _(raw):
    missing = [r for r in raw if r["rainfall_mm"].strip() == ""]
    len(missing)
    return (missing,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 2.2

        How many rows have no rainfall value at all?
        """
    )
    return


@app.cell
def _():
    answer_2_2 = ''
    return (answer_2_2,)


@app.cell(hide_code=True)
def _(answer_2_2, panel):
    panel("2.2", answer_2_2)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Type contamination

        Somebody typed the unit into the value, so the column is no longer a number. `float("24.4°C")` raises an error; the whole column has to be cleaned before any arithmetic works.
        """
    )
    return


@app.cell
def _(raw):
    contaminated = [r for r in raw if "\u00b0" in r["max_temp_c"]]
    contaminated[:3]
    return (contaminated,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 2.3

        How many rows carry a unit inside the `max_temp_c` column?
        """
    )
    return


@app.cell
def _():
    answer_2_3 = ''
    return (answer_2_3,)


@app.cell(hide_code=True)
def _(answer_2_3, panel):
    panel("2.3", answer_2_3)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Duplicates

        A duplicate is a row identical to one already seen. Here is the pattern: build a key from the whole row, and remember every key you have met.
        """
    )
    return


@app.cell
def _(raw):
    seen, dupes = set(), []
    for r in raw:
        key = tuple(r.values())
        if key in seen:
            dupes.append(r)
        seen.add(key)
    len(dupes)
    return (dupes, key, r, seen)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 2.4

        How many duplicate rows are there?
        """
    )
    return


@app.cell
def _():
    answer_2_4 = ''
    return (answer_2_4,)


@app.cell(hide_code=True)
def _(answer_2_4, panel):
    panel("2.4", answer_2_4)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Broken relationships

        Some rows name station `99999`, which is not one of the six real stations (86038, 86338, 85072, 76031, 90015, 87031). A row pointing at a record that does not exist is an **orphan**.

        Adapt the counting pattern from above.
        """
    )
    return


@app.cell
def _(raw):
    # count the orphan rows



    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 2.5

        How many rows reference station `99999`?
        """
    )
    return


@app.cell
def _():
    answer_2_5 = ''
    return (answer_2_5,)


@app.cell(hide_code=True)
def _(answer_2_5, panel):
    panel("2.5", answer_2_5)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Impossible values

        Three things cannot be true: a maximum above 55 °C, negative rainfall, or humidity above 100%.

        Watch your conversions — some of these cells are contaminated too, so `float()` will raise. Count each bad row once, even if it breaks two rules.
        """
    )
    return


@app.cell
def _(raw):
    # count the impossible rows



    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 2.6

        How many rows hold an impossible value?
        """
    )
    return


@app.cell
def _():
    answer_2_6 = ''
    return (answer_2_6,)


@app.cell(hide_code=True)
def _(answer_2_6, panel):
    panel("2.6", answer_2_6)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Whitespace

        Leading and trailing spaces break every join and every grouping, silently — `"Mildura Airport"` and `"Mildura Airport "` group as two different places.

        Compare each `station_name` to itself with `.strip()` applied.
        """
    )
    return


@app.cell
def _(raw):
    # count the padded station names



    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 2.7

        How many rows carry stray whitespace in `station_name`?
        """
    )
    return


@app.cell
def _():
    answer_2_7 = ''
    return (answer_2_7,)


@app.cell(hide_code=True)
def _(answer_2_7, panel):
    panel("2.7", answer_2_7)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## The clean-up

        If you removed the duplicate rows and the orphan-station rows, how many rows would be left?

        Two of the faults above overlap with neither, so this is just a subtraction.
        """
    )
    return


@app.cell
def _():
    answer_2_8 = ''
    return (answer_2_8,)


@app.cell(hide_code=True)
def _(answer_2_8, panel):
    panel("2.8", answer_2_8)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ---

        **In your booklet:** for each fault you counted, write one sentence naming the quality factor it damages — accuracy, bias, integrity, relevance or reliability — and one sentence on what it would do to a mean rainfall figure if it went unfixed.
        """
    )
    return


if __name__ == "__main__":
    app.run()
