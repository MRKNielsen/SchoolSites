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
    CHECK_FILES = ("__init__.py", "contract.py", "w08_visualisation.py")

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
        # Workbook 8 — Visualisation conventions

        Goes with **Topic 16**. Every number below is a decision about a chart. Work them out first, then draw —
        because a chart drawn before you knew the numbers is a chart that chose its own axes.
        """
    )
    return


@app.cell(hide_code=True)
def _(contract, importlib):
    # Takes `contract` so this cell can only run after the bootstrap
    # above: the bank resolves its fixture paths at import time.
    bank = importlib.import_module("checks.w08_visualisation")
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

        `axis`  ·  `scale`  ·  `truncated axis`  ·  `gridline`  ·  `legend`  ·  `series`  ·  `categorical`  ·  `continuous`  ·  `chart junk`  ·  `aspect ratio`
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## The chart you are building

        A line chart of daily maximum temperature at **Mildura Airport, station 76031** across 2025, drawn in `climate-observations.xlsx` in the `data` folder.

        Before you draw anything you need to know how many points it holds and what the y-axis has to cover.
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 8.1

        How many points will that line chart have?
        """
    )
    return


@app.cell
def _():
    answer_8_1 = ''
    return (answer_8_1,)


@app.cell(hide_code=True)
def _(answer_8_1, panel):
    panel("8.1", answer_8_1)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 8.2

        The mean maximum temperature at station 76031 **in January 2025 only**, in °C to one decimal place.

        January is `2025-01-01` to `2025-01-31`.
        """
    )
    return


@app.cell
def _():
    answer_8_2 = ''
    return (answer_8_2,)


@app.cell(hide_code=True)
def _(answer_8_2, panel):
    panel("8.2", answer_8_2)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## One axis for six stations

        Now a bar chart: the mean maximum temperature of each of the six stations, side by side. **86038** Melbourne Airport, **86338** Essendon Airport, **85072** East Sale Airport, **76031** Mildura Airport, **90015** Cape Otway Lighthouse, **87031** Laverton RAAF.

        Work out each station's mean maximum to one decimal place, then answer the next three.
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 8.3

        Of those six means, the **lowest**, in °C.
        """
    )
    return


@app.cell
def _():
    answer_8_3 = ''
    return (answer_8_3,)


@app.cell(hide_code=True)
def _(answer_8_3, panel):
    panel("8.3", answer_8_3)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 8.4

        Of those six means, the **highest**, in °C.
        """
    )
    return


@app.cell
def _():
    answer_8_4 = ''
    return (answer_8_4,)


@app.cell(hide_code=True)
def _(answer_8_4, panel):
    panel("8.4", answer_8_4)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ### 8.5

        Highest minus lowest, in °C.
        """
    )
    return


@app.cell
def _():
    answer_8_5 = ''
    return (answer_8_5,)


@app.cell(hide_code=True)
def _(answer_8_5, panel):
    panel("8.5", answer_8_5)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## What 8.5 is for

        Draw that bar chart twice.

        (a) Once with the y-axis starting at **zero**.

        (b) Once with the y-axis starting just below your answer to 8.3.

        Both charts come from identical data and neither contains a false number. In the second one the tallest bar looks several times the shortest. Your answer to 8.5 is the real difference.

        A truncated axis is not always dishonest — sometimes it is the only way to see a small real change. It becomes dishonest when the reader is not told.
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Choosing the chart type

        ### 8.6

        Total rainfall for the year at **Cape Otway Lighthouse, station 90015**, in mm to the nearest whole millimetre. Dry days included — they add zero, but they are still days.
        """
    )
    return


@app.cell
def _():
    answer_8_6 = ''
    return (answer_8_6,)


@app.cell(hide_code=True)
def _(answer_8_6, panel):
    panel("8.6", answer_8_6)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        Now think about what you would draw that with. A **line** implies the values join up and that the distance between them means something — true of daily temperature, false of annual totals at six separate places. A **bar** compares separate things. A **pie** claims the parts make a meaningful whole, and total rainfall across six stations does not add up to anything that exists.

        There is no check on this part. It is the part the assessment asks about.
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ## Your turn

        Using the spreadsheet, draw one chart that answers *is Mildura hotter than Cape Otway, and by how much, through the year?* You choose the chart type, the axes and the labels.

        Write underneath it, in one sentence, what a reader should take away — then check that your chart shows that, and not something else.
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
        ---

        **In your booklet:** take the two bar charts from 8.5 and write, for each, one audience it would suit and one it would mislead. Then list the five things every chart you submit this year must have, and tick them off against the chart you just drew.
        """
    )
    return


if __name__ == "__main__":
    app.run()
