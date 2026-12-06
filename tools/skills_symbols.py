#!/usr/bin/env python3
"""Year 7 Science Skills and Safety lesson symbols (Lessons 1-6), for the site.

Same system as tools/space_symbols.py and it borrows that file's drawing
kit: one diagrammatic idea per lesson, flat cover colours, lots of empty
paper. Lessons 1, 4 and 5 follow the booklet's own symbols
(science-skills/booklet/art/sym.tex: a magnifying glass over a question
mark, a loop of five steps, safety glasses over a hazard triangle) so the
contents page and the printed lesson openers show the same picture.
Lessons 2, 3 and 6 are the practicals, which live in the Experiment
Booklet and have no lesson opener, so only the site needs them.

The booklet art is NOT written from here: sym.tex stays the source for
the ink PDFs. This script writes colour SVGs only.

    python3 tools/skills_symbols.py            # write the six site symbols
    python3 tools/skills_symbols.py --sheet    # also a preview sheet (needs rsvg-convert + Pillow)

Writes
    year7-science/science-skills/img/symbols/lN.svg   colour, transparent ground
"""
import math
import os
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from space_symbols import Pic, W, H  # noqa: E402  (shared drawing kit)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "year7-science", "science-skills", "img", "symbols")


def ink(p):
    return p.P["ink"]


def outline(p, d, w=3.0, fill="none"):
    p.raw(f'<path d="{d}" fill="{fill}" stroke="{ink(p)}" stroke-width="{w}" '
          f'stroke-linejoin="round" stroke-linecap="round"/>')


def ground(p, y):
    p.line(14, y, 286, y, 3.5, "ink")


# ---------------------------------------------------------------- 1
def lesson1(p):
    """What is Science? A magnifying glass over a question mark: looking
    closely is where every scientific question starts."""
    cx, cy, r = 128, 124, 86
    # handle first, so the rim sits over its end
    a = math.radians(-45)
    x0, y0 = cx + (r + 4) * math.cos(a), cy - (r + 4) * math.sin(a)
    p.line(x0, y0, 262, 258, 20, "dark")
    p.circle(cx, cy, r, "cream")
    p.ring(cx, cy, r, ink(p), 9)
    # glint
    p.raw(f'<path d="M{cx - 58},{cy - 30} A64,64 0 0 1 {cx - 28},{cy - 60}" fill="none" '
          f'stroke="{p.P["pale"]}" stroke-width="9" stroke-linecap="round"/>')
    # question mark, drawn as a stroke so it needs no font
    q = (f"M{cx - 30},{cy - 26} C{cx - 30},{cy - 66} {cx + 32},{cy - 66} {cx + 32},{cy - 28} "
         f"C{cx + 32},{cy - 2} {cx},{cy + 2} {cx},{cy + 30}")
    p.raw(f'<path d="{q}" fill="none" stroke="{p.P["warm"]}" stroke-width="17" '
          f'stroke-linecap="round" stroke-linejoin="round"/>')
    p.circle(cx, cy + 60, 11, "warm")


# ---------------------------------------------------------------- 2
def lesson2(p):
    """Experiment 1, Exploring the Lab: equipment drawn the scientific way,
    as flat 2D outlines (a conical flask and a beaker)."""
    gy = 250
    # conical flask
    fx, neck, top = 96, 22, 70
    body = f"M{fx - neck},{top} V{top + 60} L{fx - 74},{gy - 6} Q{fx - 76},{gy} {fx - 68},{gy} H{fx + 68} Q{fx + 76},{gy} {fx + 74},{gy - 6} L{fx + neck},{top + 60} V{top}"
    # liquid: a trapezoid filling the bottom of the cone
    ly = 186
    t = (ly - (top + 60)) / (gy - 6 - (top + 60))
    half = neck + (74 - neck) * t
    p.path(f"M{fx - half:.1f},{ly} L{fx - 74},{gy - 6} Q{fx - 76},{gy} {fx - 68},{gy} H{fx + 68} "
           f"Q{fx + 76},{gy} {fx + 74},{gy - 6} L{fx + half:.1f},{ly} Z", "dark")
    outline(p, body, 4)
    p.line(fx - neck - 6, top, fx + neck + 6, top, 4, "ink")
    # beaker
    bx, bw, bh = 196, 78, 112
    p.raw(f'<rect x="{bx}" y="{gy - 58}" width="{bw}" height="58" fill="{p.P["cool"]}"/>')
    p.line(bx, gy - 58, bx + bw, gy - 58, 3, "ink")
    outline(p, f"M{bx - 8},{gy - bh} Q{bx},{gy - bh} {bx},{gy - bh + 8} V{gy} H{bx + bw} V{gy - bh}", 4)
    for i in range(1, 4):
        y = gy - 26 * i
        p.line(bx + 8, y, bx + 22, y, 2.4, "ink")
    ground(p, gy + 2)


# ---------------------------------------------------------------- 3
def lesson3(p):
    """Experiment 2, Measuring Mass and Volume: reading a measuring
    cylinder at eye level, from the bottom of the meniscus."""
    cx, w, top, bot = 196, 56, 34, 262
    lvl = 150
    x0, x1 = cx - w / 2, cx + w / 2
    # water with a meniscus that curves down in the middle
    p.path(f"M{x0},{lvl - 9} Q{cx},{lvl + 13} {x1},{lvl - 9} V{bot - 12} H{x0} Z", "cool")
    p.raw(f'<path d="M{x0},{lvl - 9} Q{cx},{lvl + 13} {x1},{lvl - 9}" fill="none" stroke="{ink(p)}" stroke-width="2.6"/>')
    # scale ticks
    for i, y in enumerate(range(bot - 30, top + 10, -14)):
        p.line(x0 + 2, y, x0 + (20 if i % 5 == 0 else 11), y, 2, "ink")
    # cylinder and foot
    outline(p, f"M{x0 - 6},{top} Q{x0},{top} {x0},{top + 6} V{bot - 12} H{x1} V{top}", 4)
    p.raw(f'<rect x="{cx - 54}" y="{bot - 12}" width="108" height="14" rx="3" fill="{p.P["dark"]}"/>')
    # the eye, level with the bottom of the meniscus
    ey, ex = lvl + 2, 58
    p.path(f"M{ex - 36},{ey} Q{ex},{ey - 30} {ex + 36},{ey} Q{ex},{ey + 30} {ex - 36},{ey} Z", "pale",
           f' stroke="{ink(p)}" stroke-width="3.4"')
    p.circle(ex + 4, ey, 13, "dark")
    p.circle(ex + 8, ey - 4, 3.5, "pale")
    p.line(ex + 44, ey, x0 - 6, ey, 3, "warm", ' stroke-dasharray="2 9"')
    p.line(x1 + 6, ey, x1 + 30, ey, 3, "warm", ' stroke-dasharray="2 9"')


# ---------------------------------------------------------------- 4
def lesson4(p):
    """The Scientific Method: a loop of five steps, question to conclusion,
    with the arrow from the last back round to the first."""
    cx, cy, R, r = 150, 150, 104, 30
    fills = ["dark", "pale", "mustard", "pale", "warm"]
    angles = [90, 18, -54, -126, 162]
    for a in angles:
        s, e = math.radians(a - 15), math.radians(a - 57)
        x0, y0 = cx + R * math.cos(s), cy - R * math.sin(s)
        x1, y1 = cx + R * math.cos(e), cy - R * math.sin(e)
        p.raw(f'<path d="M{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" '
              f'stroke="{ink(p)}" stroke-width="4" stroke-linecap="round"/>')
        # arrowhead along the tangent at the end of the arc (clockwise on screen)
        tx, ty = math.sin(e), math.cos(e)
        nx, ny = -ty, tx
        h = 13
        p.raw(f'<path d="M{x1 + tx * 3:.1f},{y1 + ty * 3:.1f} L{x1 - tx * h + nx * h * .55:.1f},{y1 - ty * h + ny * h * .55:.1f} '
              f'L{x1 - tx * h - nx * h * .55:.1f},{y1 - ty * h - ny * h * .55:.1f} Z" fill="{ink(p)}"/>')
    for a, f in zip(angles, fills):
        x, y = cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))
        p.circle(x, y, r, f, f' stroke="{ink(p)}" stroke-width="4"')


# ---------------------------------------------------------------- 5
def lesson5(p):
    """Safety: safety glasses over a hazard triangle."""
    # glasses
    gy = 92
    for sx in (-1, 1):
        x = 150 + sx * 58
        p.path(f"M{x - 46},{gy - 4} Q{x - 46},{gy - 34} {x},{gy - 34} Q{x + 46},{gy - 34} {x + 46},{gy - 4} "
               f"Q{x + 46},{gy + 32} {x},{gy + 30} Q{x - 46},{gy + 32} {x - 46},{gy - 4} Z", "cool",
               f' stroke="{ink(p)}" stroke-width="6"')
        p.raw(f'<path d="M{x - 30},{gy - 14} Q{x - 22},{gy - 24} {x - 8},{gy - 24}" fill="none" '
              f'stroke="{p.P["pale"]}" stroke-width="6" stroke-linecap="round"/>')
    outline(p, f"M{150 - 12},{gy - 8} Q150,{gy - 22} {150 + 12},{gy - 8}", 6)
    p.line(150 - 104, gy - 10, 150 - 130, gy - 26, 6, "ink")
    p.line(150 + 104, gy - 10, 150 + 130, gy - 26, 6, "ink")
    # hazard triangle
    tx, ty, s = 150, 150, 120
    h = s * math.sqrt(3) / 2
    p.path(f"M{tx},{ty} L{tx + s / 2},{ty + h} L{tx - s / 2},{ty + h} Z", "mustard",
           f' stroke="{ink(p)}" stroke-width="6" stroke-linejoin="round"')
    p.line(tx, ty + 34, tx, ty + 70, 11, "ink")
    p.circle(tx, ty + 88, 7, "ink")


# ---------------------------------------------------------------- 6
def lesson6(p):
    """Experiment 3, Measuring Temperature and Time: a thermometer beside a
    stopwatch, one reading every whole minute."""
    # thermometer
    tx, top, bulb = 78, 36, 238
    p.raw(f'<rect x="{tx - 15}" y="{top}" width="30" height="{bulb - top}" rx="15" fill="{p.P["pale"]}" '
          f'stroke="{ink(p)}" stroke-width="4"/>')
    p.raw(f'<rect x="{tx - 5}" y="{110}" width="10" height="{bulb - 110}" fill="{p.P["warm"]}"/>')
    p.circle(tx, bulb + 10, 24, "warm", f' stroke="{ink(p)}" stroke-width="4"')
    for i, y in enumerate(range(60, 220, 16)):
        p.line(tx + 15, y, tx + (31 if i % 2 == 0 else 24), y, 2.4, "ink")
    # stopwatch
    cx, cy, R = 200, 170, 66
    p.raw(f'<rect x="{cx - 12}" y="{cy - R - 26}" width="24" height="18" rx="3" fill="{p.P["dark"]}"/>')
    p.line(cx, cy - R - 8, cx, cy - R + 2, 8, "ink")
    p.line(cx + R * .78, cy - R * .78, cx + R * .9, cy - R * .9, 9, "ink")
    p.circle(cx, cy, R, "cream", f' stroke="{ink(p)}" stroke-width="6"')
    # one minute elapsed: a mustard sector from 12 to 12 again would be a full
    # circle, so show the hand at 45 s with the swept part shaded
    p.path(f"M{cx},{cy} L{cx},{cy - R + 10} A{R - 10},{R - 10} 0 1 1 {cx - R + 10},{cy} Z", "mustard")
    for k in range(12):
        a = math.radians(90 - 30 * k)
        p.line(cx + (R - 6) * math.cos(a), cy - (R - 6) * math.sin(a),
               cx + (R - 16) * math.cos(a), cy - (R - 16) * math.sin(a), 3, "ink")
    p.line(cx, cy, cx - R + 18, cy, 4.5, "ink")
    p.circle(cx, cy, 6, "ink")


LESSONS = {n: globals()[f"lesson{n}"] for n in range(1, 7)}


def render(n, ground_=False):
    p = Pic("colour", f"sk{n}")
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
               else os.path.join(tempfile.gettempdir(), "skills-symbols-sheet.png"))
        sheet.save(out)
        print(f"preview sheet: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
