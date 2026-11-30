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
    CHECK_FILES = ("__init__.py", "contract.py", "w06_aggregation.py")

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
        # Workbook 6 — SQL III — aggregation

        Goes with **Topic 14**. Up to now every query returned rows of the data. Aggregation returns a summary of it —
        and the thing to watch is which rows end up in each group.
        """
    )
    return


@app.cell(hide_code=True)
def _(contract, importlib):
    # Takes `contract` so this cell can only run after the bootstrap
    # above: the bank resolves its fixture paths at import time.
    bank = importlib.import_module("checks.w06_aggregation")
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

        `aggregate function`  ·  `COUNT`  ·  `SUM`  ·  `AVG`  ·  `MIN`  ·  `MAX`  ·  `GROUP BY`  ·  `HAVING`  ·  `alias`
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### The database

        Every SQL question below runs against `climate.db`. Three tables:

        | table | columns |
        | --- | --- |
        | `region` | `region_id`, `region_name`, `state` |
        | `station` | `station_id`, `station_name`, `region_id`, `latitude`, `longitude`, `elevation_m`, `opened` |
        | `observation` | `obs_id`, `station_id`, `obs_date`, `min_temp_c`, `max_temp_c`, `rainfall_mm`, `humidity_9am` |

        Six stations, four regions, 2190 daily observations for the 2025 calendar year.
        `station.region_id` points at `region.region_id`; `observation.station_id` points at `station.station_id`.
        Dates are stored as text in `YYYY-MM-DD`.

        The stations are **86038** Melbourne Airport, **86338** Essendon Airport,
        **85072** East Sale Airport, **76031** Mildura Airport,
        **90015** Cape Otway Lighthouse and **87031** Laverton RAAF.
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## The worked one

        *What is the wettest single day at each station?* `GROUP BY` collapses the 2190 rows into one row per station; `MAX` then runs inside each group, not across the lot.

        `AS` renames a computed column. Without it the column comes back called `MAX(rainfall_mm)`, which is awkward to refer to and ugly in a report.
        """
    )
    return


@app.cell
def _(data_path):
    import sqlite3
    con = sqlite3.connect(data_path("climate.db"))
    con.execute("""
        SELECT station_id, MAX(rainfall_mm) AS wettest_day
        FROM observation
        GROUP BY station_id
        ORDER BY wettest_day DESC
    """).fetchall()
    return (con, sqlite3)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 6.1

        How many observations are in the database? One number, no grouping.
        """
    )
    return


@app.cell
def _():
    answer_6_1 = """
    -- your query here
    """
    return (answer_6_1,)


@app.cell(hide_code=True)
def _(answer_6_1, panel):
    panel("6.1", answer_6_1)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 6.2

        For each station, how many days it recorded and its mean maximum temperature, warmest station first.

        Show the station id, the day count, and the mean rounded to one decimal place — `ROUND(x, 1)`.
        """
    )
    return


@app.cell
def _():
    answer_6_2 = """
    -- your query here
    """
    return (answer_6_2,)


@app.cell(hide_code=True)
def _(answer_6_2, panel):
    panel("6.2", answer_6_2)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 6.3

        For each station, how many **wet days** it had — days where any rain at all fell.

        Most days in this dataset recorded 0.0 mm, and a day that recorded 0.0 mm is not a wet day. `WHERE` runs before the grouping, so that is where the filter goes.
        """
    )
    return


@app.cell
def _():
    answer_6_3 = """
    -- your query here
    """
    return (answer_6_3,)


@app.cell(hide_code=True)
def _(answer_6_3, panel):
    panel("6.3", answer_6_3)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 6.4

        Same as 6.3, but only the stations with more than 100 wet days.

        You cannot put `COUNT(*)` in a `WHERE` — at that point the groups do not exist yet. `HAVING` filters the groups after they are formed.
        """
    )
    return


@app.cell
def _():
    answer_6_4 = """
    -- your query here
    """
    return (answer_6_4,)


@app.cell(hide_code=True)
def _(answer_6_4, panel):
    panel("6.4", answer_6_4)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 6.5

        For each region, the mean maximum temperature across all its stations, warmest first.

        Show the region **name** and the mean to one decimal. Join first, then group.
        """
    )
    return


@app.cell
def _():
    answer_6_5 = """
    -- your query here
    """
    return (answer_6_5,)


@app.cell(hide_code=True)
def _(answer_6_5, panel):
    panel("6.5", answer_6_5)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ---

        **In your booklet:** in your own words, the difference between `WHERE` and `HAVING`, and one example of a question that needs both. Then: region means average over *stations*, not over people — write one sentence on why that makes 'the warmest region' a slightly misleading phrase.
        """
    )
    return


if __name__ == "__main__":
    app.run()
