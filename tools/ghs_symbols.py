#!/usr/bin/env python3
"""GHS hazard pictograms (explosive, corrosive) as SVG, for the site.

Drawn to match the hand-built flammable and irritant diamonds already
inline on Science Skills deck 5 (Hazard symbols slide): white diamond,
red #C8302A border 9.8 wide, black #111 pictogram. Colours are literal on
purpose -- a hazard pictogram is a regulated sign, not part of the theme.

Every file uses a 180 x 180 viewBox with the diamond centred at (90, 90)
and a half-diagonal of 70, the same geometry as the deck's inline ones.
To place one over a diamond centred at (cx, cy) in a larger SVG:

    <image href="img/symbols/ghs-explosive.svg" x="cx-90" y="cy-90" width="180" height="180"/>

The booklet gets ink copies from the same geometry: the pictogram alone,
in the booklet's Ink (#111111), with no diamond -- the A5 Lesson Booklet
draws its own thin ink diamonds in TikZ (sss-lessons.tex, \\haz) and
places the PDF over one. Same 180 x 180 box, so a diamond of half-diagonal
h cm takes the PDF at width 180/70 * h cm (2.443 cm for h = 0.95).

    python3 tools/ghs_symbols.py        # needs rsvg-convert for the PDFs

Writes
    year7-science/science-skills/img/symbols/ghs-explosive.svg      colour, site
    year7-science/science-skills/img/symbols/ghs-corrosive.svg
    year7-science/science-skills/booklet/art/ghs-explosive-ink.svg  ink, booklet
    year7-science/science-skills/booklet/art/ghs-explosive-ink.pdf
    year7-science/science-skills/booklet/art/ghs-corrosive-ink.svg
    year7-science/science-skills/booklet/art/ghs-corrosive-ink.pdf
"""
import math
import os
import random
import shutil
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "year7-science", "science-skills", "img", "symbols")
ART = os.path.join(ROOT, "year7-science", "science-skills", "booklet", "art")

RED, INK, WHITE = "#C8302A", "#111", "#fff"


def f(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


DIAMOND = True  # False for the booklet's ink copies (TikZ draws the diamond)


def frame(title, body):
    if not DIAMOND:
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 180" '
                f'width="180" height="180"><title>{title}</title>' + body + "</svg>\n")
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 180" '
        f'width="180" height="180" role="img" aria-label="{title}">'
        f"<title>{title}</title>"
        f'<path d="M90,20 L160,90 L90,160 L20,90 Z" fill="{WHITE}" stroke="{RED}" '
        'stroke-width="9.8" stroke-linejoin="round"/>'
        + body + "</svg>\n"
    )


# ---------------------------------------------------------------- explosive
def explosive():
    cx, cy, r = 86, 96, 11
    out = []
    # shrapnel spikes: tapered triangles from the ball's edge (angle deg, length)
    spikes = [(-80, 30), (-62, 36), (-48, 44), (-34, 40), (-20, 42), (-8, 36),
              (5, 38), (18, 34), (160, 26), (172, 34), (186, 30), (198, 24),
              (-100, 22), (-118, 18), (32, 24)]
    for a, L in spikes:
        t = math.radians(a)
        ux, uy = math.cos(t), math.sin(t)
        px, py = -uy, ux
        b = r + 2
        w = 1.9
        pts = [(cx + ux * b + px * w, cy + uy * b + py * w),
               (cx + ux * (b + L), cy + uy * (b + L)),
               (cx + ux * b - px * w, cy + uy * b - py * w)]
        out.append('<path d="M' + " L".join(f"{f(x)},{f(y)}" for x, y in pts) + f' Z" fill="{INK}"/>')
    # flying fragments: small irregular quads
    rnd = random.Random(7)
    frags = [(108, 62, 5), (122, 76, 4), (70, 66, 4), (100, 50, 3.5), (128, 98, 4),
             (60, 104, 4), (112, 112, 3.5), (74, 116, 3), (96, 72, 3), (54, 88, 3)]
    for x, y, s in frags:
        pts = []
        for k in range(4):
            t = math.radians(k * 90 + rnd.uniform(-25, 25) + rnd.uniform(0, 90))
            rr = s * rnd.uniform(0.6, 1.1)
            pts.append((x + rr * math.cos(t), y + rr * math.sin(t)))
        pts.sort(key=lambda p: math.atan2(p[1] - y, p[0] - x))
        out.append('<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f' Z" fill="{INK}"/>')
    # the bursting ball, with a white crack opening on its lower right
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}"/>')
    crack = [(cx - 1, cy + 1), (cx + 5, cy - 4), (cx + 4, cy + 2), (cx + 12, cy + 1),
             (cx + 9, cy + 6), (cx + 4, cy + 13), (cx + 3, cy + 6)]
    out.append('<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in crack) + f' Z" fill="{WHITE}"/>')
    return frame("Explosive hazard symbol", "".join(out))


# ---------------------------------------------------------------- corrosive
def drop(x, y, s=1.0):
    """Teardrop with its point upward, centred low at (x, y)."""
    return (f'<path d="M{f(x)},{f(y - 4.5 * s)} C{f(x + 3.2 * s)},{f(y - 0.5 * s)} '
            f'{f(x + 3.2 * s)},{f(y + 3 * s)} {f(x)},{f(y + 3 * s)} '
            f'C{f(x - 3.2 * s)},{f(y + 3 * s)} {f(x - 3.2 * s)},{f(y - 0.5 * s)} '
            f'{f(x)},{f(y - 4.5 * s)} Z" fill="{INK}"/>')


def fume(x, y, n=3):
    """A rising wavy wisp starting at (x, y)."""
    d = f"M{f(x)},{f(y)}"
    for i in range(n):
        s = 1 if i % 2 == 0 else -1
        d += f" q{f(3 * s)},-2.5 0,-5"
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>'


def tube(x0, x1, y, mouth_left=True):
    """Test tube lying flat from x0 to x1, lip at the mouth end turned down."""
    h = 7.0
    if mouth_left:
        d = (f"M{f(x0)},{f(y + h + 7)} L{f(x0)},{f(y + h / 2)} "
             f"Q{f(x0)},{f(y)} {f(x0 + 4)},{f(y)} L{f(x1 - h / 2)},{f(y)} "
             f"A{f(h / 2)},{f(h / 2)} 0 0 1 {f(x1 - h / 2)},{f(y + h)} L{f(x0 + 5)},{f(y + h)} "
             f"Q{f(x0 + 3.5)},{f(y + h)} {f(x0 + 3.5)},{f(y + h + 2)} L{f(x0 + 3.5)},{f(y + h + 7)}")
    else:
        d = (f"M{f(x1)},{f(y + h + 7)} L{f(x1)},{f(y + h / 2)} "
             f"Q{f(x1)},{f(y)} {f(x1 - 4)},{f(y)} L{f(x0 + h / 2)},{f(y)} "
             f"A{f(h / 2)},{f(h / 2)} 0 0 0 {f(x0 + h / 2)},{f(y + h)} L{f(x1 - 5)},{f(y + h)} "
             f"Q{f(x1 - 3.5)},{f(y + h)} {f(x1 - 3.5)},{f(y + h + 2)} L{f(x1 - 3.5)},{f(y + h + 7)}")
    return f'<path d="{d}" fill="{WHITE}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'


TILT = 12


def turn(x, y, ox, oy, deg):
    """Point (x, y) rotated deg degrees (SVG sense, clockwise) about (ox, oy)."""
    t = math.radians(deg)
    dx, dy = x - ox, y - oy
    return ox + dx * math.cos(t) - dy * math.sin(t), oy + dx * math.sin(t) + dy * math.cos(t)


def corrosive():
    o = []
    # left: liquid poured on a metal bar, which is eaten away
    # tubes tip down toward the mouth by TILT degrees, about their closed end
    o.append(f'<g transform="rotate({-TILT} 84 65.5)">' + tube(50, 84, 62, mouth_left=True)
             + f'<rect x="50" y="69" width="3.5" height="7" fill="{INK}"/></g>')  # liquid in the lip
    lx, _ = turn(51.75, 76, 84, 65.5, -TILT)
    o.append(drop(lx, 82))
    o.append(drop(lx, 92, 0.85))
    o.append(f'<path d="M40,104 L{f(lx - 6)},104 A6,6 0 0 0 {f(lx + 6)},104 L80,104 L80,111 L40,111 Z" fill="{INK}"/>')
    o.append(fume(lx - 9, 101))
    o.append(fume(lx - 14, 99, 2))
    o.append(fume(lx + 9, 101))
    o.append(fume(lx + 14, 99, 2))
    # right: liquid poured on a hand, which is eaten away
    o.append(f'<g transform="rotate({TILT} 96 65.5)">' + tube(96, 130, 62, mouth_left=False)
             + f'<rect x="126.5" y="69" width="3.5" height="7" fill="{INK}"/></g>')
    rx, _ = turn(128.25, 76, 96, 65.5, TILT)
    o.append(drop(rx, 82))
    o.append(drop(rx, 91, 0.85))
    # hand, back of the hand up, fingers pointing left, eaten where the acid lands
    hand = ("M146,101 C140,99.5 135,99.5 132.5,100 "
            f"A4.2,4.2 0 0 1 124.2,100.5 "
            "L109,101 C104.5,101 104.5,106 109,106 L115,106 "
            "L107,106.2 C102.8,106.2 102.8,111.2 107,111.2 L115,111.2 "
            "L109.5,111.4 C105.8,111.4 105.8,116 109.5,116 L119,116 "
            "C123,118.5 128,118.5 134,116.5 C138,115 142,114.5 146,114.5")
    o.append(f'<path d="{hand}" fill="{WHITE}" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    o.append(f'<path d="M119,111.2 L123,111.2 M118,106 L122,106" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')
    o.append(fume(rx - 9, 97))
    o.append(fume(rx - 14, 99, 2))
    o.append(fume(rx + 9, 97))
    o.append(fume(rx + 14, 99, 2))
    return frame("Corrosive hazard symbol", "".join(o))


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", os.path.relpath(path, ROOT))


def main():
    global INK, DIAMOND
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(ART, exist_ok=True)
    for name, draw in (("ghs-explosive", explosive), ("ghs-corrosive", corrosive)):
        INK, DIAMOND = "#111", True
        write(os.path.join(OUT, name + ".svg"), draw())
        INK, DIAMOND = "#111111", False
        ink = os.path.join(ART, name + "-ink.svg")
        write(ink, draw())
        if shutil.which("rsvg-convert"):
            pdf = ink[:-4] + ".pdf"
            subprocess.run(["rsvg-convert", "-f", "pdf", "-o", pdf, ink], check=True)
            print("wrote", os.path.relpath(pdf, ROOT))
        else:
            print("rsvg-convert not found: ink PDFs not rebuilt")


if __name__ == "__main__":
    main()
