#!/usr/bin/env python3
"""Year 7 Water Cycle and Resources lesson symbols (Lessons 1-6), for the site.

Same system as tools/space_symbols.py and it borrows that file's drawing
kit: one diagrammatic idea per lesson, flat cover colours, lots of empty
paper. Lessons 1, 3, 4 and 5 follow the booklet's own symbols
(water-resources/booklet/art/sym.tex: a cloud raining on the sea with a
rising arrow, a hill with a mine and a tree, three chasing arrows, a wind
turbine and the Sun) so the contents page and the printed lesson openers
show the same picture. Lessons 2 and 6 are the practicals, which live in
the Experiment Booklet and have no lesson opener, so only the site needs
them.

The booklet art is NOT written from here: sym.tex stays the source for
the ink PDFs. This script writes colour SVGs only.

    python3 tools/water_symbols.py            # write the six site symbols
    python3 tools/water_symbols.py --sheet    # also a preview sheet (needs rsvg-convert + Pillow)

Writes
    year7-science/water-resources/img/symbols/lN.svg   colour, transparent ground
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
SITE = os.path.join(ROOT, "year7-science", "water-resources", "img", "symbols")


def ink(p):
    return p.P["ink"]


def outline(p, d, w=3.0, fill="none"):
    p.raw(f'<path d="{d}" fill="{fill}" stroke="{ink(p)}" stroke-width="{w}" '
          f'stroke-linejoin="round" stroke-linecap="round"/>')


def arrowhead(p, x, y, ang, s=16, role="ink"):
    a = math.radians(ang)
    l = (x - s * math.cos(a) + s * .6 * math.sin(a), y - s * math.sin(a) - s * .6 * math.cos(a))
    r = (x - s * math.cos(a) - s * .6 * math.sin(a), y - s * math.sin(a) + s * .6 * math.cos(a))
    p.raw(f'<path d="M{x:.1f},{y:.1f} L{l[0]:.1f},{l[1]:.1f} L{r[0]:.1f},{r[1]:.1f} Z" fill="{p.P[role]}"/>')


def cloud(p, cx, cy, s=1.0, role="pale"):
    for dx, dy, r in [(-46, 8, 30), (-10, -14, 40), (34, 0, 32), (58, 18, 20), (-24, 22, 24), (14, 24, 24)]:
        p.circle(cx + dx * s, cy + dy * s, (r + 4) * s, "ink")
    for dx, dy, r in [(-46, 8, 30), (-10, -14, 40), (34, 0, 32), (58, 18, 20), (-24, 22, 24), (14, 24, 24)]:
        p.circle(cx + dx * s, cy + dy * s, r * s, role)


def waves(p, y0, role="cool", x0=14, x1=286):
    d = f"M{x0},{y0}"
    x = x0
    k = 0
    while x < x1:
        d += f" q17,{-10 if k % 2 == 0 else 10} 34,0"
        x += 34
        k += 1
    p.path(d + f" L{x1},286 L{x0},286 Z", role)
    p.raw(f'<path d="{d}" fill="none" stroke="{ink(p)}" stroke-width="4" stroke-linecap="round"/>')


# ---------------------------------------------------------------- 1
def lesson1(p):
    """What is the Water Cycle? A cloud raining towards the sea, and water
    rising from the sea back up to the cloud."""
    waves(p, 232)
    cloud(p, 118, 88)
    for x in (88, 118, 148):
        p.line(x, 140, x - 14, 186, 7, "dark", ' stroke-dasharray="14 12"')
    # rising arrow: evaporation back to the cloud
    p.raw(f'<path d="M232,214 C262,160 250,92 196,76" fill="none" stroke="{p.P["warm"]}" stroke-width="9" stroke-linecap="round"/>')
    arrowhead(p, 186, 74, 192, 22, "warm")


# ---------------------------------------------------------------- 2
def lesson2(p):
    """Experiment 1, Model of the Water Cycle: warm water in a beaker under
    a watch glass with a bag of ice on it; water rises as vapour, droplets
    form under the cold glass and a drop falls back."""
    # the beaker: glass tint, water, then the outline with its lip
    p.path("M78,104 H222 V262 Q222,272 212,272 H88 Q78,272 78,262 Z", "pale", ' fill-opacity="0.55"')
    p.path("M78,206 H222 V262 Q222,272 212,272 H88 Q78,272 78,262 Z", "cool")
    outline(p, "M62,92 L78,104 L78,262 Q78,272 88,272 L212,272 Q222,272 222,262 L222,98", 7)
    # evaporation: two wavy arrows rising from the warm water
    for x in (106, 194):
        p.raw(f'<path d="M{x},198 C{x - 9},186 {x + 9},176 {x},162" fill="none" stroke="{p.P["warm"]}" '
              f'stroke-width="7" stroke-linecap="round"/>')
        arrowhead(p, x, 150, 270, 16, "warm")
    # the watch glass, resting on the rim
    outline(p, "M46,94 Q150,142 254,94", 7)
    # the bag of ice sitting in the glass
    p.path("M98,110 C84,62 132,44 144,52 L138,28 L162,28 L156,52 C168,44 216,62 202,110 C178,122 122,122 98,110 Z",
           "pale", f' stroke="{ink(p)}" stroke-width="5" stroke-linejoin="round"')
    for x, y, a in ((122, 94, 15), (150, 99, -10), (178, 94, 30), (136, 72, 40), (164, 73, 5)):
        p.raw(f'<rect x="{x - 10}" y="{y - 10}" width="20" height="20" rx="3" fill="#ffffff" stroke="{ink(p)}" '
              f'stroke-width="3" transform="rotate({a} {x} {y})"/>')
    # droplets under the cold glass, a drop hanging at the lowest point and one falling
    for x, y, r in ((100, 123, 5), (124, 127, 6), (176, 127, 6), (200, 123, 5)):
        p.circle(x, y, r, "pale", f' stroke="{ink(p)}" stroke-width="2.5"')
    p.path("M150,121 C139,135 141,146 150,146 C159,146 161,135 150,121 Z", "cool", f' stroke="{ink(p)}" stroke-width="2.5"')
    p.path("M150,160 C141,172 143,181 150,181 C157,181 159,172 150,160 Z", "cool", f' stroke="{ink(p)}" stroke-width="2.5"')


# ---------------------------------------------------------------- 3
def lesson3(p):
    """Resources: a hill with a mine entrance, and a tree beside it."""
    gy = 244
    p.path(f"M24,{gy} L136,72 L248,{gy} Z", "deep", f' stroke="{ink(p)}" stroke-width="5" stroke-linejoin="round"')
    # mine entrance: an arch with timber frame
    p.path(f"M112,{gy} V196 A24,24 0 0 1 160,196 V{gy} Z", "night", f' stroke="{ink(p)}" stroke-width="5"')
    p.line(118, gy, 118, 192, 6, "mustard")
    p.line(154, gy, 154, 192, 6, "mustard")
    p.line(114, 190, 158, 190, 6, "mustard")
    # ore glints
    for x, y in ((92, 176), (178, 160), (150, 128)):
        p.path(f"M{x},{y - 10} L{x + 9},{y} L{x},{y + 10} L{x - 9},{y} Z", "warm")
    # tree
    p.line(262, gy, 262, 170, 9, "ink")
    p.circle(262, 148, 32, "cool", f' stroke="{ink(p)}" stroke-width="5"')
    p.line(14, gy, 288, gy, 5, "ink")


# ---------------------------------------------------------------- 4
def lesson4(p):
    """Renewability and Sustainability: three chasing arrows."""
    cx, cy, R = 150, 156, 92
    roles = ["dark", "cool", "mustard"]
    for k, a0 in enumerate((90, 210, 330)):
        s, e = math.radians(a0 + 14), math.radians(a0 + 88)
        x0, y0 = cx + R * math.cos(s), cy - R * math.sin(s)
        x1, y1 = cx + R * math.cos(e), cy - R * math.sin(e)
        p.raw(f'<path d="M{x0:.1f},{y0:.1f} A{R},{R} 0 0 0 {x1:.1f},{y1:.1f}" fill="none" '
              f'stroke="{ink(p)}" stroke-width="30" stroke-linecap="butt"/>')
        p.raw(f'<path d="M{x0:.1f},{y0:.1f} A{R},{R} 0 0 0 {x1:.1f},{y1:.1f}" fill="none" '
              f'stroke="{p.P[roles[k]]}" stroke-width="22" stroke-linecap="butt"/>')
        # arrowhead at the end of the arc, pointing on round the circle
        tx, ty = -math.sin(e), -math.cos(e)       # direction of travel on screen
        nx, ny = math.cos(e), -math.sin(e)        # outward from the centre
        tip = (x1 + tx * 34, y1 + ty * 34)
        b1 = (x1 + nx * 26, y1 + ny * 26)
        b2 = (x1 - nx * 26, y1 - ny * 26)
        p.raw(f'<path d="M{tip[0]:.1f},{tip[1]:.1f} L{b1[0]:.1f},{b1[1]:.1f} L{b2[0]:.1f},{b2[1]:.1f} Z" fill="{p.P[roles[k]]}" '
              f'stroke="{ink(p)}" stroke-width="4" stroke-linejoin="round"/>')


# ---------------------------------------------------------------- 5
def lesson5(p):
    """Energy and Renewable Energy: a wind turbine, and the Sun."""
    hx, hy = 124, 112
    p.path(f"M{hx - 7},{hy} L{hx - 13},262 H{hx + 13} L{hx + 7},{hy} Z", "pale", f' stroke="{ink(p)}" stroke-width="4"')
    for a in (90, 210, 330):
        r = math.radians(a)
        tx, ty = hx + 98 * math.cos(r), hy - 98 * math.sin(r)
        nx, ny = math.sin(r), math.cos(r)            # across the blade
        p.path(f"M{hx + nx * 9:.1f},{hy + ny * 9:.1f} L{tx + nx * 3:.1f},{ty + ny * 3:.1f} "
               f"L{tx - nx * 3:.1f},{ty - ny * 3:.1f} L{hx - nx * 5:.1f},{hy - ny * 5:.1f} Z",
               "pale", f' stroke="{ink(p)}" stroke-width="4" stroke-linejoin="round"')
    p.circle(hx, hy, 11, "dark")
    p.line(60, 262, 190, 262, 5, "ink")
    # Sun
    sx, sy = 236, 70
    for k in range(10):
        a = math.radians(k * 36)
        p.line(sx + 34 * math.cos(a), sy + 34 * math.sin(a), sx + 50 * math.cos(a), sy + 50 * math.sin(a), 7, "mustard")
    p.circle(sx, sy, 26, "sun", f' stroke="{ink(p)}" stroke-width="4"')


# ---------------------------------------------------------------- 6
def lesson6(p):
    """Experiment 2, Household Energy Audit: a house with a lightning bolt,
    and a star rating underneath."""
    p.path("M48,140 L150,52 L252,140 Z", "warm", f' stroke="{ink(p)}" stroke-width="5" stroke-linejoin="round"')
    p.raw(f'<rect x="70" y="138" width="160" height="110" fill="{p.P["cream"]}" stroke="{ink(p)}" stroke-width="5"/>')
    p.path("M162,150 L124,202 H150 L136,242 L182,186 H154 L170,150 Z", "mustard", f' stroke="{ink(p)}" stroke-width="4" stroke-linejoin="round"')
    for k in range(5):
        x = 102 + 24 * k
        pts = []
        for j in range(10):
            rr = 10 if j % 2 == 0 else 4.4
            aa = math.radians(90 + j * 36)
            pts.append(f"{x + rr * math.cos(aa):.1f},{272 - rr * math.sin(aa):.1f}")
        role = "dark" if k < 4 else "pale"
        p.raw(f'<polygon points="{" ".join(pts)}" fill="{p.P[role]}" stroke="{ink(p)}" stroke-width="1.8"/>')


LESSONS = {n: globals()[f"lesson{n}"] for n in range(1, 7)}


def render(n, ground_=False):
    p = Pic("colour", f"wr{n}")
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
        sheet = Image.new("RGB", (len(tiles) * 230 + 10, 240), "#888")
        for i, t in enumerate(tiles):
            sheet.paste(t, (10 + i * 230, 10))
        out = (argv[argv.index("--sheet-out") + 1] if "--sheet-out" in argv
               else os.path.join(tempfile.gettempdir(), "water-symbols-sheet.png"))
        sheet.save(out)
        print(f"preview sheet: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
