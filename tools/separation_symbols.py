#!/usr/bin/env python3
"""Year 7 Separation Technologies and Techniques lesson symbols (Lessons 1-18), for the site.

Same system as tools/space_symbols.py and tools/water_symbols.py, and it
borrows the Space drawing kit: one diagrammatic idea per lesson, flat cover
colours, lots of empty paper. The nine theory lessons follow the booklet's
own symbols (separation/booklet/art/sym.tex: a beaker of one kind of
particle, a beaker of two, a flowchart diamond, a sugar cube dissolving, a
funnel and flask, a basin over a flame with crystals, solid left at the
bottom of a saturated solution, a solubility curve and a chromatography
strip) so the contents page and the printed lesson openers show the same
picture. The nine experiments live in the Experiment Booklet and have no
lesson opener, so only the site needs them.

The booklet art is NOT written from here: sym.tex stays the source for
the ink PDFs. This script writes colour SVGs only.

    python3 tools/separation_symbols.py            # write the 18 site symbols
    python3 tools/separation_symbols.py --sheet    # also a preview sheet (needs rsvg-convert + Pillow)

Writes
    year7-science/separation/img/symbols/lN.svg   colour, transparent ground
"""
import math
import os
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from space_symbols import Pic  # noqa: E402  (shared drawing kit)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "year7-science", "separation", "img", "symbols")


def ink(p):
    return p.P["ink"]


def stroke(p, w=5):
    return f' stroke="{ink(p)}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def outline(p, d, w=6, fill="none"):
    p.raw(f'<path d="{d}" fill="{fill}"{stroke(p, w)}/>')


def arrowhead(p, x, y, ang, s=16, role="ink"):
    a = math.radians(ang)
    l = (x - s * math.cos(a) + s * .6 * math.sin(a), y - s * math.sin(a) - s * .6 * math.cos(a))
    r = (x - s * math.cos(a) - s * .6 * math.sin(a), y - s * math.sin(a) + s * .6 * math.cos(a))
    p.raw(f'<path d="M{x:.1f},{y:.1f} L{l[0]:.1f},{l[1]:.1f} L{r[0]:.1f},{r[1]:.1f} Z" fill="{p.P[role]}"/>')


def beaker(p, x0=52, x1=248, top=70, bot=262, liquid=None, role="pale"):
    """A beaker with a lip at the top left; optional liquid level."""
    if liquid is not None:
        p.raw(f'<rect x="{x0}" y="{liquid}" width="{x1 - x0}" height="{bot - liquid}" fill="{p.P[role]}"/>')
        p.line(x0 + 3, liquid, x1 - 3, liquid, 3, "ink")
    outline(p, f"M{x0 - 14},{top - 10} L{x0},{top} V{bot} H{x1} V{top - 4}", 7)


def particle(p, x, y, kind, r=17):
    role = "pale" if kind == 0 else "dark"
    p.circle(x, y, r, role, f' stroke="{ink(p)}" stroke-width="4"')


GRID = [(84, 234), (130, 234), (176, 234), (222, 234),
        (107, 194), (153, 194), (199, 194), (61, 194),
        (84, 154), (130, 154), (176, 154), (222, 154)]


def test_tube(p, x, top, bot, w=40, liquid=None, role="pale", extra=None):
    r = w / 2
    if liquid is not None:
        p.path(f"M{x - r},{liquid} V{bot - r} A{r},{r} 0 0 0 {x + r},{bot - r} V{liquid} Z", role)
    if extra:
        extra()
    outline(p, f"M{x - r},{top} V{bot - r} A{r},{r} 0 0 0 {x + r},{bot - r} V{top}", 6)
    p.line(x - r - 6, top, x - r, top, 6, "ink")
    p.line(x + r, top, x + r + 6, top, 6, "ink")


def flame(p, x, y, s=1.0, role="cool"):
    p.path(f"M{x},{y} C{x - 16 * s},{y - 22 * s} {x - 10 * s},{y - 44 * s} {x},{y - 62 * s} "
           f"C{x + 10 * s},{y - 44 * s} {x + 16 * s},{y - 22 * s} {x},{y} Z", role, stroke(p, 4))


def crystal(p, x, y, s, role="pale", w=3.5):
    p.path(f"M{x},{y - s} L{x + s},{y} L{x},{y + s} L{x - s},{y} Z", role, stroke(p, w))


# ---------------------------------------------------------------- 1
def lesson1(p):
    """Pure Substances: a beaker of one kind of particle."""
    beaker(p)
    for x, y in GRID:
        particle(p, x, y, 0)


# ---------------------------------------------------------------- 2
def lesson2(p):
    """Mixtures: a beaker of two kinds of particle, not joined."""
    beaker(p)
    kinds = [0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0]
    for (x, y), k in zip(GRID, kinds):
        particle(p, x, y, k)


# ---------------------------------------------------------------- 3
def lesson3(p):
    """Experiment 1, Solubility: three test tubes, clear, cloudy and settled."""
    test_tube(p, 70, 52, 262, liquid=120, role="cool")
    def specks():
        for i in range(16):
            p.circle(140 + (i * 23 % 34), 132 + (i * 41 % 106), 3, "warm")
    test_tube(p, 157, 52, 262, liquid=120, role="cream", extra=specks)
    def settled():
        p.path("M224,226 Q244,216 264,226 V242 A20,20 0 0 1 224,242 Z", "warm")
    test_tube(p, 244, 52, 262, liquid=120, role="pale", extra=settled)


# ---------------------------------------------------------------- 4
def lesson4(p):
    """Classifying With Particle Diagrams: a flowchart diamond splitting two ways."""
    p.path("M150,30 L222,100 L150,170 L78,100 Z", "mustard", stroke(p, 6))
    p.raw(f'<text x="150" y="122" text-anchor="middle" font-family="Georgia, serif" font-size="64" font-weight="700" fill="{ink(p)}">?</text>')
    for x0, y0, x1, y1, ang in ((112, 136, 74, 194, 123), (188, 136, 226, 194, 57)):
        p.line(x0, y0, x1 - 6 * math.cos(math.radians(ang)), y1 - 6 * math.sin(math.radians(ang)), 7)
        arrowhead(p, x1, y1, ang, 20)
    p.raw(f'<rect x="22" y="204" width="104" height="64" rx="8" fill="{p.P["pale"]}"{stroke(p, 6)}/>')
    p.raw(f'<rect x="174" y="204" width="104" height="64" rx="8" fill="{p.P["pale"]}"{stroke(p, 6)}/>')
    particle(p, 74, 236, 0, 15)
    particle(p, 208, 236, 1, 15)
    particle(p, 244, 236, 0, 15)


# ---------------------------------------------------------------- 5
def lesson5(p):
    """Solute, Solvent and Solution: a sugar cube dissolving into the water."""
    beaker(p, liquid=112, role="cool")
    p.raw(f'<rect x="118" y="196" width="64" height="64" fill="{p.P["pale"]}"{stroke(p, 5)}/>')
    for x, y in ((80, 150), (104, 128), (150, 160), (200, 132), (222, 176), (124, 176), (190, 196), (88, 214), (226, 226), (172, 140)):
        p.raw(f'<rect x="{x}" y="{y}" width="12" height="12" fill="{p.P["pale"]}" stroke="{ink(p)}" stroke-width="2"/>')


# ---------------------------------------------------------------- 6
def lesson6(p):
    """Experiment 2, Surface Area and Dissolving: one big cube beside the
    same sugar cut into small pieces, and a stopwatch."""
    p.raw(f'<rect x="30" y="152" width="96" height="96" fill="{p.P["pale"]}"{stroke(p, 6)}/>')
    for i in range(3):
        for j in range(3):
            p.raw(f'<rect x="{160 + i * 38}" y="{176 + j * 30 - (i % 2) * 6}" width="26" height="26" fill="{p.P["pale"]}"{stroke(p, 4)}/>')
    # stopwatch
    sx, sy = 150, 84
    p.raw(f'<rect x="{sx - 10}" y="{sy - 64}" width="20" height="14" rx="3" fill="{p.P["dark"]}"/>')
    p.circle(sx, sy, 50, "cream", f' stroke="{ink(p)}" stroke-width="6"')
    p.path(f"M{sx},{sy} L{sx},{sy - 40} A40,40 0 0 1 {sx + 40 * math.sin(math.radians(110)):.1f},{sy - 40 * math.cos(math.radians(110)):.1f} Z", "mustard")
    p.line(sx, sy, sx, sy - 40, 6, "ink")
    p.circle(sx, sy, 6, "ink")


# ---------------------------------------------------------------- 7
def lesson7(p):
    """Decanting, Filtration and Magnetic Separation: a funnel with a filter
    paper over a flask, catching the residue."""
    outline(p, "M42,40 L132,148 V196 M258,40 L168,148 V196", 7)
    p.path("M66,50 L150,150 L234,50 Z", "pale", stroke(p, 4))
    p.path("M110,104 L150,150 L190,104 Q150,94 110,104 Z", "warm")
    p.path("M126,200 V214 L64,280 H236 L174,214 V200", "cool", ' fill-opacity="0"')
    p.path("M84,258 H216 L236,280 H64 Z", "cool")
    outline(p, "M124,186 V214 L64,280 H236 L176,214 V186", 7)
    p.circle(150, 232, 7, "cool", f' stroke="{ink(p)}" stroke-width="3"')


# ---------------------------------------------------------------- 8
def lesson8(p):
    """Evaporation and Crystallisation: a basin over a flame, crystals left behind."""
    p.path("M36,118 C60,196 240,196 264,118 Z", "pale", stroke(p, 7))
    for x in (98, 130, 162, 194):
        crystal(p, x + 4, 150, 15, "cool")
    p.line(22, 196, 278, 196, 7)
    flame(p, 150, 278, 1.2, "cool")
    for x in (114, 150, 186):
        p.raw(f'<path d="M{x},96 q10,-14 0,-28 q-10,-14 0,-28" fill="none" stroke="{p.P["warm"]}" stroke-width="6" stroke-linecap="round"/>')


# ---------------------------------------------------------------- 9
def lesson9(p):
    """Experiment 3, Fast and Slow Evaporation: big crystals on a watch glass,
    seen through a hand lens."""
    p.path("M24,232 Q150,272 276,232", "pale", stroke(p, 6))
    for x, y, s in ((92, 230, 14), (124, 236, 10), (176, 236, 12), (208, 230, 9)):
        p.raw(f'<rect x="{x - s}" y="{y - 2 * s}" width="{2 * s}" height="{2 * s}" fill="{p.P["pale"]}" stroke="{ink(p)}" stroke-width="3"/>')
    # hand lens
    cx, cy, r = 128, 112, 66
    p.circle(cx, cy, r, "pale", f' fill-opacity="0.6" stroke="{ink(p)}" stroke-width="9"')
    for x, y, s in ((106, 124, 22), (148, 104, 18), (124, 82, 12)):
        p.raw(f'<rect x="{x - s}" y="{y - s}" width="{2 * s}" height="{2 * s}" fill="{p.P["cool"]}" stroke="{ink(p)}" stroke-width="4"/>')
        p.line(x - s, y - s, x - s + 8, y - s - 8, 3)
    a = math.radians(42)
    x0, y0 = cx + (r + 4) * math.cos(a), cy + (r + 4) * math.sin(a)
    p.line(x0, y0, x0 + 64 * math.cos(a), y0 + 64 * math.sin(a), 18, "ink")
    p.line(x0 + 4, y0 + 4, x0 + 60 * math.cos(a), y0 + 60 * math.sin(a), 10, "mustard")


# ---------------------------------------------------------------- 10
def lesson10(p):
    """Solubility and Saturation: solid left undissolved at the bottom."""
    beaker(p, liquid=112, role="cool")
    p.path("M52,262 V230 C110,206 190,206 248,226 V262 Z", "dark")
    for x, y in ((84, 150), (130, 132), (176, 168), (212, 140), (104, 190), (166, 128)):
        p.raw(f'<rect x="{x}" y="{y}" width="12" height="12" fill="{p.P["pale"]}" stroke="{ink(p)}" stroke-width="2"/>')


# ---------------------------------------------------------------- 11
def lesson11(p):
    """Experiment 4, Rates of Evaporation: a dish of water on a balance, losing vapour."""
    p.raw(f'<rect x="40" y="196" width="220" height="72" rx="10" fill="{p.P["dark"]}"{stroke(p, 5)}/>')
    p.raw(f'<rect x="116" y="222" width="104" height="30" rx="4" fill="{p.P["cream"]}" stroke="{ink(p)}" stroke-width="3"/>')
    for k in range(3):
        p.raw(f'<rect x="{126 + k * 30}" y="229" width="20" height="16" rx="2" fill="{p.P["dark"]}"/>')
    p.raw(f'<rect x="70" y="182" width="160" height="14" rx="3" fill="{p.P["pale"]}"{stroke(p, 4)}/>')
    p.path("M80,144 H220 V176 Q220,182 214,182 H86 Q80,182 80,176 Z", "cool")
    outline(p, "M80,140 V176 Q80,182 86,182 H214 Q220,182 220,176 V140", 5)
    for x in (110, 150, 190):
        p.raw(f'<path d="M{x},128 q12,-16 0,-32 q-12,-16 0,-32" fill="none" stroke="{p.P["warm"]}" stroke-width="7" stroke-linecap="round"/>')
        arrowhead(p, x, 54, 270, 18, "warm")


# ---------------------------------------------------------------- 12
def lesson12(p):
    """Solubility Curves: a rising curve and a flat one on a pair of axes."""
    p.line(44, 256, 270, 256, 7)
    p.line(44, 256, 44, 38, 7)
    arrowhead(p, 280, 256, 0, 20)
    arrowhead(p, 44, 28, 270, 20)
    p.raw(f'<path d="M58,228 C130,222 200,190 252,64" fill="none" stroke="{p.P["warm"]}" stroke-width="10" stroke-linecap="round"/>')
    p.raw(f'<path d="M58,178 L252,164" fill="none" stroke="{p.P["dark"]}" stroke-width="8" stroke-linecap="round" stroke-dasharray="16 12"/>')
    for x, y in ((96, 224), (150, 210), (196, 170), (232, 112)):
        p.circle(x, y, 7, "pale", f' stroke="{ink(p)}" stroke-width="3"')


# ---------------------------------------------------------------- 13
def lesson13(p):
    """Experiment 5, Solubility and Temperature: a boiling tube with a
    thermometer in a water bath."""
    p.raw(f'<rect x="40" y="140" width="220" height="122" fill="{p.P["cream"]}"/>')
    outline(p, "M26,100 L40,110 V262 H260 V104", 7)
    def solid():
        for k in range(6):
            p.raw(f'<rect x="{128 + k * 9}" y="{238 - (k % 2) * 6}" width="8" height="8" fill="{p.P["pale"]}" stroke="{ink(p)}" stroke-width="1.5"/>')
    test_tube(p, 150, 40, 256, w=56, liquid=150, role="pale", extra=solid)
    p.raw(f'<rect x="166" y="22" width="16" height="214" rx="8" fill="{p.P["pale"]}"{stroke(p, 4)}/>')
    p.raw(f'<rect x="170" y="112" width="8" height="116" fill="{p.P["warm"]}"/>')
    p.circle(174, 234, 12, "warm", f' stroke="{ink(p)}" stroke-width="4"')


# ---------------------------------------------------------------- 14
def lesson14(p):
    """Experiment 6, Growing Copper Sulfate Crystals: a blue crystal hanging
    on a thread from a pencil, in saturated solution."""
    beaker(p, top=92, liquid=128, role="cool")
    p.raw(f'<rect x="18" y="70" width="232" height="20" rx="3" fill="{p.P["mustard"]}"{stroke(p, 4)}/>')
    p.path("M250,70 L284,80 L250,90 Z", "cream", stroke(p, 4))
    p.line(150, 90, 150, 172, 4)
    p.path("M126,186 L150,166 L180,178 L174,214 L146,226 L120,210 Z", "dark", stroke(p, 5))
    p.line(150, 166, 146, 226, 3, "cool")
    for x, y in ((66, 250), (232, 248)):
        crystal(p, x, y, 9, "dark", 3)


# ---------------------------------------------------------------- 15
def lesson15(p):
    """Experiment 7, Filtration: muddy water poured down a glass rod into a filter."""
    # funnel and residue
    outline(p, "M76,132 L148,212 V262 M252,132 L180,212 V262", 7)
    p.path("M96,140 L164,212 L232,140 Z", "pale", stroke(p, 4))
    p.path("M134,180 L164,212 L194,180 Q164,172 134,180 Z", "warm")
    # rod
    p.line(176, 36, 140, 170, 7)
    # tilted beaker pouring
    p.raw(f'<g transform="rotate(-38 96 76)">'
          f'<rect x="52" y="40" width="96" height="74" fill="{p.P["warm"]}" opacity="0.85"/>'
          f'<path d="M40,26 L52,36 V114 H148 V30" fill="none"{stroke(p, 7)}/></g>')
    p.raw(f'<path d="M150,70 Q160,92 156,118" fill="none" stroke="{p.P["warm"]}" stroke-width="7" stroke-linecap="round"/>')
    for y in (232, 252):
        p.circle(164, y, 5, "cool", f' stroke="{ink(p)}" stroke-width="2"')


# ---------------------------------------------------------------- 16
def lesson16(p):
    """Distillation and Chromatography: a paper strip with the spots separated."""
    p.raw(f'<rect x="96" y="22" width="108" height="262" fill="{p.P["pale"]}"{stroke(p, 7)}/>')
    p.line(100, 236, 200, 236, 4, "ink", ' stroke-dasharray="8 7"')
    p.circle(150, 236, 11, "ink")
    p.raw(f'<ellipse cx="150" cy="186" rx="20" ry="13" fill="{p.P["mustard"]}" stroke="{ink(p)}" stroke-width="3"/>')
    p.raw(f'<ellipse cx="150" cy="132" rx="20" ry="13" fill="{p.P["warm"]}" stroke="{ink(p)}" stroke-width="3"/>')
    p.raw(f'<ellipse cx="150" cy="80" rx="20" ry="13" fill="{p.P["dark"]}" stroke="{ink(p)}" stroke-width="3"/>')
    p.line(100, 52, 200, 52, 4, "cool")


# ---------------------------------------------------------------- 17
def lesson17(p):
    """Experiment 8, Distillation: a flask over a flame, a delivery tube down
    into a test tube standing in ice water."""
    # flask
    p.path("M48,172 L30,218 Q28,226 36,226 H116 Q124,226 122,218 L104,172 Z", "dark")
    outline(p, "M64,84 V124 L30,218 Q28,226 36,226 H116 Q124,226 122,218 L88,124 V84", 6)
    p.raw(f'<rect x="60" y="70" width="32" height="20" rx="3" fill="{p.P["warm"]}"{stroke(p, 4)}/>')
    flame(p, 76, 290, 0.75, "cool")
    # delivery tube
    p.raw(f'<path d="M76,72 V40 Q76,30 86,32 L226,108 V214" fill="none" stroke="{ink(p)}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/>')
    p.raw(f'<path d="M76,72 V40 Q76,30 86,32 L226,108 V214" fill="none" stroke="{p.P["pale"]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
    # ice-water beaker and test tube
    p.raw(f'<rect x="162" y="170" width="124" height="104" fill="{p.P["cool"]}" opacity="0.5"/>')
    for x, y in ((178, 190), (268, 204), (182, 248), (270, 254)):
        p.raw(f'<rect x="{x - 10}" y="{y - 10}" width="20" height="20" rx="3" fill="{p.P["pale"]}" stroke="{ink(p)}" stroke-width="2" transform="rotate(20 {x} {y})"/>')
    test_tube(p, 226, 126, 262, w=36, liquid=226, role="pale")
    outline(p, "M150,152 L162,160 V274 H286 V156", 6)


# ---------------------------------------------------------------- 18
def lesson18(p):
    """Experiment 9, The Great Green Mix Up: a sieve of green peas, and a
    magnet holding iron filings."""
    p.path("M28,150 Q118,236 208,150 Z", "cream", stroke(p, 6))
    for k in range(5):
        x = 50 + k * 34
        p.line(x, 152, x + 6, 160 + (k % 3) * 8, 2, "ink")
    for x, y in ((68, 148), (96, 142), (124, 146), (152, 140), (180, 148), (110, 162), (140, 164), (82, 160)):
        p.circle(x, y, 13, "deep", f' stroke="{ink(p)}" stroke-width="3"')
    p.line(28, 150, 8, 136, 9)
    # horseshoe magnet with filings
    p.raw(f'<path d="M196,64 V112 A42,42 0 0 0 280,112 V64" fill="none" stroke="{ink(p)}" stroke-width="34"/>')
    p.raw(f'<path d="M196,64 V112 A42,42 0 0 0 280,112 V64" fill="none" stroke="{p.P["warm"]}" stroke-width="24"/>')
    for x in (196, 280):
        p.raw(f'<rect x="{x - 13}" y="58" width="26" height="22" fill="{p.P["pale"]}" stroke="{ink(p)}" stroke-width="4"/>')
    for i in range(14):
        x = 184 + (i * 7 % 24) + (84 if i % 2 else 0)
        y = 50 - (i * 13 % 14)
        p.line(x, y, x + 6, y - 4, 3)
    # salt grains below
    for x, y in ((66, 262), (96, 270), (130, 258), (160, 270), (196, 262), (228, 272)):
        p.raw(f'<rect x="{x}" y="{y}" width="11" height="11" fill="{p.P["pale"]}" stroke="{ink(p)}" stroke-width="2"/>')
    p.line(40, 284, 260, 284, 5)


LESSONS = {n: globals()[f"lesson{n}"] for n in range(1, 19)}


def render(n, ground_=False):
    p = Pic("colour", f"sep{n}")
    LESSONS[n](p)
    return p.svg(ground=ground_)


def main(argv):
    os.makedirs(SITE, exist_ok=True)
    for n in LESSONS:
        with open(os.path.join(SITE, f"l{n}.svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render(n))
    print(f"wrote {len(LESSONS)} colour symbols to {os.path.relpath(SITE, ROOT)}")
    if "--sheet" in argv:
        from PIL import Image
        rsvg = shutil.which("rsvg-convert")
        tiles = []
        with tempfile.TemporaryDirectory() as tmp:
            for n in LESSONS:
                svg = os.path.join(tmp, f"{n}.svg")
                with open(svg, "w") as f:
                    f.write(render(n, True))
                subprocess.run([rsvg, "-w", "220", svg, "-o", svg[:-4] + ".png"], check=True)
                tiles.append(Image.open(svg[:-4] + ".png").convert("RGB"))
        cols = 6
        rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 230 + 10, rows * 230 + 10), "#888")
        for i, t in enumerate(tiles):
            sheet.paste(t, (10 + (i % cols) * 230, 10 + (i // cols) * 230))
        out = (argv[argv.index("--sheet-out") + 1] if "--sheet-out" in argv
               else os.path.join(tempfile.gettempdir(), "separation-symbols-sheet.png"))
        sheet.save(out)
        print(f"preview sheet: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
