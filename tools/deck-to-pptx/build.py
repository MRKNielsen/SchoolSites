"""Lay out captured slide content (capture.py) as projector-sized PowerPoint.

usage: python3 build.py CAPTURE_DIR OUT.pptx [web_base_url]

Not a copy of the web layout: each slide's title, boxes, steps, tables and
figures are laid out afresh, with the largest body size (up to 28 pt) that
fits. Quizzes and simulations are left out; answers and working appear on
click in the web deck's order.
"""
import json, os, re, sys
from functools import lru_cache
from xml.sax.saxutils import escape
from lxml import etree
from PIL import ImageFont
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.oxml.ns import qn

import io
from PIL import Image

W, H = 960.0, 540.0          # slide in points
E = 12700                    # EMU per point
MX = 44.0                    # side margin
FONT = "Calibri"
FONTDIR = "/usr/share/fonts/truetype/crosextra/"
LH = 1.2                     # line height
SMAX, SMIN = 28.0, 15.0      # body size range
INK, SOFT = "1f2a33", "5b6570"
NS = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
NSP = NS + ' xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'


@lru_cache(maxsize=None)
def font(bold, italic, size):
    name = "Carlito-" + ("BoldItalic" if bold and italic else "Bold" if bold else "Italic" if italic else "Regular") + ".ttf"
    return ImageFont.truetype(FONTDIR + name, size=max(1, int(round(size * 4))))   # quarter-point precision


def tw(text, bold, italic, size):
    return font(bold, italic, size).getlength(text) / 4.0


# Year 7 maths (George, 16 Dec 2026): no body text under SMIN, and a slide that will not fit splits
# onto "(continued)" slides instead.  Science decks keep the original behaviour (FLOOR stays 0).
FLOOR = 0.0      # set to SMIN for a maths deck, and only while its slide body is being laid out
STRICT = False   # maths deck: split I Do | We Do columns, long boxes and lists across slides


def rsize(r, base):
    k = min(1.35, max(0.75, r.get("rel") or 1.0))
    if r.get("va"):
        k *= 0.7
    if FLOOR and not r.get("nofloor"):
        return max(base * k, FLOOR * (0.75 if r.get("va") else 1.0))   # superscripts stay readable too
    return base * k


def nlines(runs, base, width):
    """Greedy word wrap, measured with Carlito (Calibri's metrics)."""
    width = max(10.0, width)
    lines, cur = 1, 0.0
    for r in runs:
        if r.get("br"):
            lines += 1; cur = 0.0
            continue
        sz = rsize(r, base)
        for tok in re.findall(r"\S+\s*|\s+", r.get("text", "")):
            word = tok.rstrip()
            wlen = tw(word, r.get("bold"), r.get("italic"), sz) if word else 0
            full = tw(tok, r.get("bold"), r.get("italic"), sz)
            if cur > 0 and cur + wlen > width:
                lines += 1; cur = 0.0
                if not word:
                    continue
            while wlen > width:          # a word wider than the box
                lines += 1; wlen -= width
            cur += full if cur or word else 0
    return lines


def maxsize(runs, base):
    return max([rsize(r, base) for r in runs if not r.get("br") and r.get("text", "").strip()] or [base])


def text_h(runs, base, width):
    return nlines(runs, base, width * 0.97) * LH * maxsize(runs, base)


def compact_png(path):
    """Screenshots are 2x: keep diagrams as PNG, photos as JPEG."""
    im = Image.open(path)
    im.load()
    buf = io.BytesIO()
    if im.mode in ("RGBA", "P"):
        im = im.convert("RGB")
    # photographic content compresses far better as JPEG
    colours = len(set(im.resize((64, 64)).tobytes()[i:i+3] for i in range(0, 64*64*3, 3)))
    if colours > 1500:
        im.save(buf, "JPEG", quality=82)
    else:
        im.save(buf, "PNG", compress_level=3)
    buf.seek(0)
    return buf


def add_timing(slide, groups):
    """groups: [[spid, ...], ...] in click order; each group appears on one click."""
    if not groups:
        return
    n = [2]
    def nid():
        n[0] += 1
        return n[0]
    pars = []
    for g in groups:
        effects = []
        for j, spid in enumerate(g):
            a, b = nid(), nid()
            node = "clickEffect" if j == 0 else "withEffect"
            effects.append(
                f'<p:par><p:cTn id="{a}" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" nodeType="{node}">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                f'<p:set><p:cBhvr><p:cTn id="{b}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
                f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set></p:childTnLst></p:cTn></p:par>')
        o, i = nid(), nid()
        pars.append(f'<p:par><p:cTn id="{o}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
                    f'<p:par><p:cTn id="{i}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                    + "".join(effects) + '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    bld = "".join(f'<p:bldP spid="{s}" grpId="0"/>' for g in groups for s in g
                  if s in add_timing.textual)
    xml = (f'<p:timing {NSP}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
           f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
           + "".join(pars) +
           '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
           '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
           '</p:childTnLst></p:cTn></p:par></p:tnLst>'
           + (f'<p:bldLst>{bld}</p:bldLst>' if bld else '') + '</p:timing>')
    # grpId must be present on the effect nodes that have a bldP
    el = etree.fromstring(xml)
    for ctn in el.iter(qn("p:cTn")):
        if ctn.get("presetClass") == "entr":
            spid = ctn.find(".//" + qn("p:spTgt")).get("spid")
            if spid in add_timing.textual:
                ctn.set("grpId", "0")
    slide._element.append(el)
add_timing.textual = set()


# ---------------------------------------------------------------- layout
class Ctx:
    def __init__(self, s, figcap, draw):
        self.s, self.figcap, self.draw = s, figcap, draw
        self.ops = []

    def op(self, **k):
        if self.draw:
            if FLOOR:
                k["floor"] = FLOOR   # drawn later: remember the body-text floor it was measured with
            self.ops.append(k)


PARA_K = {"lede": 1.06, "subtitle": 1.1, "note": 0.86, "small": 0.82, "credit": 0.75, "head": 1.08,
          "kicker": 0.9, "goals-lbl": 0.9, "math": 1.0, "figcap": 0.82}


def para_k(cls):
    for c in (cls or "").split():
        if c in PARA_K:
            return PARA_K[c]
    return 1.0


def lay(nodes, x, y, w, cx, click=0, color=None):
    """Lay out a list of nodes from (x, y) in width w. Returns the height."""
    s = cx.s
    gap = 0.5 * s
    h0 = y
    first = True
    for n in nodes:
        if not first:
            y += gap
        hh = lay1(n, x, y, w, cx, n.get("click") or click, color)
        if hh <= 0 and not first:
            y -= gap
        y += hh
        first = first and hh <= 0
    return y - h0


def lay1(n, x, y, w, cx, click, color):
    s, t = cx.s, n["t"]
    if t == "para":
        size = s * para_k(n.get("cls"))
        runs = n["runs"]
        if "head" in (n.get("cls") or ""):
            runs = [dict(r, bold=True) for r in runs]
        h = text_h(runs, size, w)
        cx.op(k="text", x=x, y=y, w=w, h=h, runs=runs, size=size, align=n.get("align", "l"), click=click, color=color)
        return h
    if t == "pills":
        runs = [{"text": "  ·  ".join(n["items"]), "color": SOFT, "bold": True, "nofloor": True}]
        h = text_h(runs, 0.62 * s, w)
        cx.op(k="text", x=x, y=y, w=w, h=h, runs=runs, size=0.62 * s, click=click)
        return h
    if t == "list":
        ind = 1.15 * s if n.get("bullets", True) else 0
        y0 = y
        for i, it in enumerate(n["items"]):
            if i:
                y += 0.28 * s
            c = it.get("click") or click
            h = text_h(it["runs"], s, w - ind)
            if ind:
                mark = f"{i + 1 + n.get('start', 0)}." if n.get("ordered") else "•"
                cx.op(k="text", x=x, y=y, w=ind - 0.25 * s, h=LH * s, align="r", size=s,
                      runs=[{"text": mark, "color": color or SOFT, "bold": n.get("ordered")}], click=c)
            cx.op(k="text", x=x + ind, y=y, w=w - ind, h=h, runs=it["runs"], size=s, click=c, color=color)
            y += h
            if it.get("kids"):
                y += 0.25 * s
                y += lay(it["kids"], x + ind, y, w - ind, cx, c, color)
        return y - y0
    if t == "steps":
        d = 1.15 * s
        tx = d + 0.45 * s
        y0 = y
        for i, it in enumerate(n["items"]):
            if i:
                y += 0.38 * s
            c = it.get("click") or click
            th = text_h(it["runs"], s, w - tx)
            if it.get("no") or True:
                fill = "b23a24" if it.get("ans") else (it.get("nobg") or "1e4d78")
                cy = y + max(0, (LH * s - d) / 2)
                cx.op(k="rect", x=x, y=cy, w=d, h=d, fill=fill, rad=0.18 * d, click=c)
                cx.op(k="text", x=x, y=cy + (d - LH * 0.72 * s) / 2, w=d, h=d, align="ctr", size=0.72 * s,
                      runs=[{"text": it.get("no") or ("✓" if it.get("ans") else str(i + 1)), "color": "ffffff", "bold": True, "nofloor": True}], click=c)
            cx.op(k="text", x=x + tx, y=y, w=w - tx, h=th, runs=it["runs"], size=s, click=c, color=color)
            y += max(th, d)
            if it.get("kids"):
                y += 0.25 * s
                y += lay(it["kids"], x + tx, y, w - tx, cx, c, color)
        return y - y0
    if t == "box":
        pad = 0.55 * s
        y0 = y
        lab = n.get("label")
        inner = y + pad
        ls = 0.62 * s
        if lab and lab.get("text"):
            lw = tw(lab["text"], True, False, ls) + len(lab["text"]) * 0.08 * ls + 0.9 * ls
            lh = LH * ls + 0.35 * ls
            if lab.get("bg"):
                cx.op(k="rect", x=x + pad, y=inner, w=min(lw, w - 2 * pad), h=lh, fill=lab["bg"], rad=3, click=click)
            cx.op(k="text", x=x + pad + 0.45 * ls, y=inner + 0.175 * ls, w=min(lw, w - 2 * pad), h=LH * ls, size=ls,
                  runs=[{"text": lab["text"], "color": lab.get("color") or INK, "bold": True, "ls": 0.08 * ls, "nofloor": True}], click=click)
            inner += lh + 0.4 * s
        hk = lay(n["kids"], x + pad, inner, w - 2 * pad, Ctx(s, cx.figcap, False))
        total = (inner - y) + hk + pad
        cx.op(k="rect", x=x, y=y, w=w, h=total, fill=n.get("bg") or "fbf8f1", line=n.get("border"), rad=6, click=click, under=True)
        lay(n["kids"], x + pad, inner, w - 2 * pad, cx, click, color)
        return total
    if t == "answer":
        y0 = y
        cx.op(k="line", x1=x, y1=y + 0.15 * s, x2=x + w, y2=y + 0.15 * s, c="b9ad92", dash=True, click=click)
        y += 0.45 * s
        lab = n.get("label")
        if lab and lab.get("text"):
            ls = 0.62 * s
            cx.op(k="text", x=x, y=y, w=w, h=LH * ls, size=ls,
                  runs=[{"text": lab["text"], "color": lab.get("color") or "1e7d56", "bold": True, "ls": 0.08 * ls, "nofloor": True}], click=click)
            y += LH * ls + 0.25 * s
        y += lay(n["kids"], x, y, w, cx, click, color)
        return y - y0
    if t == "cols" and STRICT and w < 0.55 * (W - 2 * MX):
        # maths: columns nested in a narrow column stack one under the other
        return lay([dict(k, click=k.get("click") or n.get("click", 0)) for col in n["cols"] for k in col], x, y, w, cx, click, color)
    if t == "cols":
        g = 0.8 * s
        ws = n["weights"]
        tot = sum(ws)
        avail = w - g * (len(ws) - 1)
        hs, xx = [], x
        for wi, col_nodes in zip(ws, n["cols"]):
            cw = avail * wi / tot
            hs.append(lay(col_nodes, xx, y, cw, cx, click, color))
            xx += cw + g
        return max(hs or [0])
    if t == "table":
        return lay_table(n, x, y, w, cx, click)
    if t == "fig":
        if not n.get("file"):
            return 0
        asp = n["w"] / max(1.0, n["h"])
        dw = min(w, n["w"] * 1.1)          # up to ~1.8x its on-screen web size
        dh = dw / asp
        if dh > cx.figcap:
            dh = cx.figcap; dw = dh * asp
        cx.op(k="pic", x=x + (w - dw) / 2, y=y, w=dw, h=dh, node=n, click=click)
        return dh
    return 0


def lay_table(n, x, y, w, cx, click):
    s = cx.s
    size = 0.86 * s
    padx, pady = 0.4 * s, 0.24 * s
    rows = n["rows"]
    ncol = max(sum(c.get("span", 1) for c in r["cells"]) for r in rows)
    # column widths from the widest-populated row, then by text share
    ref = max(rows, key=lambda r: len(r["cells"]))["cells"]
    raw = []
    for c in ref:
        raw += [max(1.0, c.get("w", 1)) / c.get("span", 1)] * c.get("span", 1)
    if len(raw) < ncol:
        raw += [sum(raw) / len(raw)] * (ncol - len(raw))
    tot = sum(raw)
    cws = [w * r / tot for r in raw]
    y0 = y
    for ri, r in enumerate(rows):
        # row height
        hs, ci = [], 0
        for c in r["cells"]:
            sp = c.get("span", 1)
            cw = sum(cws[ci:ci + sp]); ci += sp
            runs = [dict(q, bold=True) for q in c["runs"]] if c.get("th") else c["runs"]
            hs.append(text_h(runs, size, cw - 2 * padx))
        rh = max(hs or [LH * size]) + 2 * pady
        xx, ci = x, 0
        for c in r["cells"]:
            sp = c.get("span", 1)
            cw = sum(cws[ci:ci + sp]); ci += sp
            cc = c.get("click") or r.get("click") or click
            fill = c.get("bg") or (n.get("headBg") if ri == 0 and c.get("th") else None)
            if fill:
                cx.op(k="rect", x=xx, y=y, w=cw, h=rh, fill=fill, rad=0, click=cc, under=True)
            runs = [dict(q, bold=True) for q in c["runs"]] if c.get("th") else c["runs"]
            cx.op(k="text", x=xx + padx, y=y + pady, w=cw - 2 * padx, h=rh - 2 * pady, runs=runs, size=size, click=cc)
            if xx > x:
                cx.op(k="line", x1=xx, y1=y, x2=xx, y2=y + rh, c=n.get("ruleColor") or "cdbf9f", lw=0.75, click=0)
            xx += cw
        y += rh
        cx.op(k="line", x1=x, y1=y, x2=x + w, y2=y, c=n.get("ruleColor") or "cdbf9f", lw=1.5 if ri == 0 else 0.75, click=0)
    cx.op(k="line", x1=x, y1=y0, x2=x + w, y2=y0, c=n.get("ruleColor") or "cdbf9f", lw=0.75, click=0)
    return y - y0


def fit(nodes, x, y, w, hmax):
    """Largest body size (and figure cap) at which nodes fit in hmax."""
    s = SMAX
    while s >= SMIN:
        cap = min(hmax * 0.95, s * 13.5)
        h = lay(nodes, x, y, w, Ctx(s, cap, False))
        if h <= hmax:
            return s, cap, h
        s -= 1
    for cap_k in (0.7, 0.5, 0.35):
        cap = hmax * cap_k
        h = lay(nodes, x, y, w, Ctx(SMIN, cap, False))
        if h <= hmax:
            return SMIN, cap, h
    return None


# ---------------------------------------------------------------- render
def rgb(h):
    return RGBColor.from_string(h.upper())


def put_text(slide, o):
    global FLOOR
    FLOOR = o.get("floor", 0.0)
    try:
        return _put_text(slide, o)
    finally:
        FLOOR = 0.0


def _put_text(slide, o):
    tb = slide.shapes.add_textbox(Emu(int(o["x"] * E)), Emu(int(o["y"] * E)),
                                  Emu(int(max(4, o["w"]) * E)), Emu(int(max(4, o["h"]) * E)))
    tf = tb.text_frame
    tf.word_wrap = True
    bp = tf._txBody.find(qn("a:bodyPr"))
    for k in ("lIns", "rIns", "tIns", "bIns"):
        bp.set(k, "0")
    base = o["size"]
    lh = int(round(LH * maxsize(o["runs"], base) * 100))
    algn = o.get("align", "l")
    xml = [f'<a:p {NS}><a:pPr algn="{algn}"><a:lnSpc><a:spcPts val="{lh}"/></a:lnSpc></a:pPr>']
    for r in o["runs"]:
        if r.get("br"):
            xml.append("<a:br/>")
            continue
        sz = rsize(r, base)
        a = f'lang="en-AU" sz="{int(round(sz * 100))}"'
        if r.get("bold"): a += ' b="1"'
        if r.get("italic"): a += ' i="1"'
        if r.get("ls"): a += f' spc="{int(r["ls"] * 100)}"'
        if r.get("va") == "sub": a += ' baseline="-25000"'
        if r.get("va") == "sup": a += ' baseline="30000"'
        c = o.get("color") or r.get("color") or INK
        if o.get("color") and r.get("color") and r["color"].lower() not in ("1f2a33", "16263d", "4b5560", "1a2b34"):
            c = r["color"] if o["color"] == INK else o["color"]
        xml.append(f'<a:r><a:rPr {a} dirty="0"><a:solidFill><a:srgbClr val="{c.upper()}"/></a:solidFill>'
                   f'<a:latin typeface="{FONT}"/><a:cs typeface="{FONT}"/></a:rPr><a:t>{escape(r.get("text", ""))}</a:t></a:r>')
    xml.append("</a:p>")
    body = tf._txBody
    for p in body.findall(qn("a:p")):
        body.remove(p)
    body.append(etree.fromstring("".join(xml)))
    add_timing.textual.add(str(tb.shape_id))
    return tb


def put_rect(slide, o):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if o.get("rad", 0) > 0.5 else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(kind, Emu(int(o["x"] * E)), Emu(int(o["y"] * E)), Emu(int(o["w"] * E)), Emu(int(max(1, o["h"]) * E)))
    if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = min(0.5, o["rad"] / max(1, min(o["w"], o["h"])))
    if o.get("fill"):
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(o["fill"])
    else:
        sh.fill.background()
    if o.get("line"):
        sh.line.color.rgb = rgb(o["line"]); sh.line.width = Pt(1.25)
    else:
        sh.line.fill.background()
    st = sh._element.find(qn("p:style"))
    if st is not None:
        sh._element.remove(st)
    return sh


def put_line(slide, o):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Emu(int(o["x1"] * E)), Emu(int(o["y1"] * E)),
                                   Emu(int(o["x2"] * E)), Emu(int(o["y2"] * E)))
    c.line.color.rgb = rgb(o["c"]); c.line.width = Pt(o.get("lw", 1))
    if o.get("dash"):
        c.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    st = c._element.find(qn("p:style"))
    if st is not None:
        c._element.remove(st)
    return c


def render(slide, ops, cap_dir, groups):
    # backgrounds first so text is never hidden behind a later box
    ops = sorted(ops, key=lambda o: 0 if o.get("under") else 1)
    # nested boxes: an outer box must sit under an inner one; ops are emitted
    # inner-first, so draw "under" rects outermost (largest) first
    under = sorted([o for o in ops if o.get("under")], key=lambda o: -o["w"] * o["h"])
    rest = [o for o in ops if not o.get("under")]
    for o in under + rest:
        k = o["k"]
        if k == "text":
            sh = put_text(slide, o)
        elif k == "rect":
            sh = put_rect(slide, o)
        elif k == "line":
            sh = put_line(slide, o)
        elif k == "pic":
            n = o["node"]
            pre = n.get("prefile") and os.path.join(cap_dir, n["prefile"])
            args = (Emu(int(o["x"] * E)), Emu(int(o["y"] * E)), Emu(int(o["w"] * E)), Emu(int(o["h"] * E)))
            if pre and os.path.exists(pre):
                slide.shapes.add_picture(compact_png(pre), *args)
                sh = slide.shapes.add_picture(compact_png(os.path.join(cap_dir, n["file"])), *args)
                fc = n.get("fragClick") or 0
                if fc:
                    groups.setdefault(fc, []).append(str(sh.shape_id))
                continue
            sh = slide.shapes.add_picture(compact_png(os.path.join(cap_dir, n["file"])), *args)
        else:
            continue
        if o.get("click"):
            groups.setdefault(o["click"], []).append(str(sh.shape_id))


def header(sd, cx, tag_text):
    """Eyebrow, phase tag and title. Returns the y where content starts."""
    hd = sd["head"]
    y = 22.0
    if hd.get("eyebrow"):
        cx.op(k="text", x=MX, y=y, w=W - 2 * MX, h=18, size=13,
              runs=[{"text": hd["eyebrow"], "color": SOFT, "bold": True, "ls": 1.2}])
        y += 24
    ts = 34.0
    x = MX
    if hd.get("tag"):
        tg = hd["tag"]
        cw = tw(tg["text"], True, False, 15) + 15 * 0.08 * len(tg["text"]) + 20
        cx.op(k="rect", x=x, y=y + 7, w=cw, h=28, fill=tg.get("bg") or "1e4d78", rad=3)
        cx.op(k="text", x=x, y=y + 7 + (28 - 18) / 2, w=cw, h=18, size=15, align="ctr",
              runs=[{"text": tg["text"], "color": tg.get("color") or "ffffff", "bold": True, "ls": 1.2}])
        x += cw + 14
    if hd.get("title"):
        runs = [dict(r, bold=True, rel=1) for r in hd["title"]]
        h = text_h(runs, ts, W - MX - x)
        if h > 2.5 * LH * ts:
            ts = 28.0; h = text_h(runs, ts, W - MX - x)
        cx.op(k="text", x=x, y=y, w=W - MX - x, h=h, runs=runs, size=ts)
        y += h
    return y + 16


def build(cap_dir, out, base_url=""):
    meta = json.load(open(os.path.join(cap_dir, "slides.json"), encoding="utf8"))
    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(int(W * E)), Emu(int(H * E))
    blank = prs.slide_layouts[6]
    prs.core_properties.title = meta["title"]
    web = base_url.rstrip("/") + "/" + meta["rel"] if base_url else ""
    tag = meta.get("tag", "")
    global STRICT
    STRICT = meta.get("rel", "").startswith("year7-mathematics/")
    for i, sd in enumerate(meta["slides"]):
        if sd["skip"]:
            continue
        pages = layout_slide(sd, tag)
        for pi, (ops, bg) in enumerate(pages):
            slide = prs.slides.add_slide(blank)
            f = slide.background.fill
            f.solid(); f.fore_color.rgb = rgb(bg)
            groups = {}
            render(slide, ops, cap_dir, groups)
            add_timing(slide, [groups[k] for k in sorted(groups)])
            notes = [x for x in [sd.get("menu")] + sd.get("book", []) + sd.get("teacher", []) if x]
            if web:
                notes.append(f"Online version: {web}#{i + 1}")
            slide.notes_slide.notes_text_frame.text = "\n".join(notes)
            add_timing.textual = set()
    prs.save(out)


def layout_slide(sd, tag):
    paper = sd.get("paper") or "f5efe2"
    if sd["kind"] == "title":
        return [(title_slide(sd), paper)]
    if sd["kind"] == "section":
        return [section_slide(sd)]
    # normal slide; split across pages if it cannot fit at the smallest size
    body = sd["body"]
    pages, rest = [], list(body)
    first = True
    while True:
        cx = Ctx(SMAX, 0, True)
        hd = dict(sd)
        if not first:
            hd = dict(sd, head=dict(sd["head"], title=(sd["head"].get("title") or []) + [{"text": " (continued)", "color": SOFT}]))
        top = header(hd, cx, tag)
        bottom = H - 36
        take = rest
        global FLOOR
        FLOOR = SMIN if STRICT else 0.0
        res = fit(take, MX, top, W - 2 * MX, bottom - top)
        while res is None and len(take) > 1:
            take = take[:-1]
            res = fit(take, MX, top, W - 2 * MX, bottom - top)
        if res is None and STRICT and len(take) == 1 and split_node(take[0]):
            rest = split_node(take[0]) + rest[1:]   # break the one big block up and try again
            FLOOR = 0.0
            continue
        if res is None:          # a single node too big: draw at the smallest size anyway
            res = (SMIN, (bottom - top) * 0.35, 0)
        if STRICT and len(take) == 1 and len(rest) > 1 and take[0].get("cls") == "phase":
            sub = split_node(rest[1])   # a label alone on a slide: break up what follows it instead
            if sub:
                rest = [rest[0]] + sub + rest[2:]
                FLOOR = 0.0
                continue
            take = rest[:2]
            res = fit(take, MX, top, W - 2 * MX, bottom - top) or (SMIN, (bottom - top) * 0.35, 0)
        if STRICT and 1 < len(take) < len(rest) and take[-1].get("cls") == "phase":
            take = take[:-1]     # an I Do / We Do label goes over with what it labels
            res = fit(take, MX, top, W - 2 * MX, bottom - top) or res
        s, cap, h = res
        left = (bottom - top) - h
        off = min(left * 0.3, 28) if left > 0 else 0
        cx.s, cx.figcap = s, cap
        lay(take, MX, top + off, W - 2 * MX, cx)
        FLOOR = 0.0
        footer(cx, sd, tag)
        pages.append((cx.ops, paper))
        rest = rest[len(take):]
        first = False
        if not rest:
            break
    return pages


def split_node(n):
    """A block too big for one slide, as smaller blocks in reading order (or None)."""
    t = n.get("t")
    if t == "cols":                      # I Do | We Do: one column after the other
        out = []
        for col in n["cols"]:
            out += [dict(k, click=k.get("click") or n.get("click", 0)) for k in col]
        return out if len(out) > 1 else None
    if t in ("box", "answer") and len(n.get("kids", [])) > 1:
        kids = n["kids"]; m = (len(kids) + 1) // 2
        return [dict(n, kids=kids[:m]), dict(n, kids=kids[m:])]
    if t in ("box", "answer") and len(n.get("kids", [])) == 1:
        sub = split_node(n["kids"][0])
        return [dict(n, kids=[k]) for k in sub] if sub else None
    if t in ("list", "steps") and len(n.get("items", [])) > 1:
        it = n["items"]; m = (len(it) + 1) // 2
        return [dict(n, items=it[:m]), dict(n, items=it[m:], start=n.get("start", 0) + m)]
    if t == "table" and len(n.get("rows", [])) > 3:
        r = n["rows"]; m = (len(r) + 1) // 2
        return [dict(n, rows=r[:m]), dict(n, rows=[r[0]] + r[m:])]   # header row repeated
    return None


def footer(cx, sd, tag):
    if tag:
        cx.op(k="text", x=MX, y=H - 26, w=420, h=14, size=11, runs=[{"text": tag.upper(), "color": "8a8f94", "bold": True, "ls": 0.8}])
    if sd.get("book"):
        txt = "  |  ".join(b if "orkbook" in b else "Booklet: " + b.replace("Booklet ", "") for b in sd["book"])
        cx.op(k="text", x=W - MX - 480, y=H - 27, w=480, h=16, size=13, align="r",
              runs=[{"text": "\U0001F4D6 ", "color": "1d6b69"}, {"text": txt, "color": "1d6b69", "bold": True}])


def title_slide(sd):
    cx = Ctx(26, 420, True)
    hd = sd["head"]
    cover = next((n for n in sd["body"] if n.get("t") == "fig" and n.get("cover")), None)
    lw = 560 if cover else W - 2 * MX
    y = 120.0
    if hd.get("eyebrow"):
        h = text_h([{"text": hd["eyebrow"], "bold": True}], 14, lw)
        cx.op(k="text", x=MX, y=y, w=lw, h=h, size=14, runs=[{"text": hd["eyebrow"], "color": SOFT, "bold": True, "ls": 1.2}])
        y += h + 14
    if hd.get("title"):
        runs = [dict(r, bold=True, rel=1) for r in hd["title"]]
        h = text_h(runs, 50, lw)
        cx.op(k="text", x=MX, y=y, w=lw, h=h, runs=runs, size=50)
        y += h + 18
    for n in sd["body"]:
        if n is cover:
            continue
        if n["t"] == "para":
            h = text_h(n["runs"], 24, lw)
            cx.op(k="text", x=MX, y=y, w=lw, h=h, runs=n["runs"], size=24, color=SOFT)
            y += h + 16
        elif n["t"] == "pills":
            runs = [{"text": "  ·  ".join(n["items"]), "color": SOFT, "bold": True, "nofloor": True}]
            cx.op(k="text", x=MX, y=y, w=lw, h=24, runs=runs, size=16)
            y += 30
    if cover and cover.get("file"):
        ch = 440.0
        cw = ch * cover["w"] / cover["h"]
        cx.op(k="pic", x=W - MX - cw, y=(H - ch) / 2, w=cw, h=ch, node=cover)
    return cx.ops


def section_slide(sd):
    bg = sd.get("slideBg") or sd.get("accent") or "1d6b69"
    cx = Ctx(26, 300, True)
    hd = sd["head"]
    x, w = 80.0, W - 160
    y = 150.0
    if hd.get("eyebrow"):
        cx.op(k="text", x=x, y=y, w=w, h=22, size=16, runs=[{"text": hd["eyebrow"], "color": "ffffff", "bold": True, "ls": 1.5}])
        y += 30
    if hd.get("title"):
        runs = [dict(r, bold=True, rel=1, color="ffffff") for r in hd["title"]]
        h = text_h(runs, 46, w)
        cx.op(k="text", x=x, y=y, w=w, h=h, runs=runs, size=46, color="ffffff")
        y += h + 24
    lay(sd["body"], x, y, w, cx, 0, "ffffff")
    # one mustard circle, as on the printed divider pages
    cx.ops.insert(0, {"k": "rect", "x": W - 260, "y": -120, "w": 380, "h": 380, "fill": "d9a12b", "rad": 190, "under": True})
    return cx.ops, bg


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
