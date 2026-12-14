#!/usr/bin/env python3
"""Port Year 7 Maths V1 lessons (OneDrive HTML Lessons/<unit>) onto the SchoolSites deck system.
Usage: port_unit.py UNIT_JSON SRC_DIR OUT_DIR [--write]
UNIT_JSON: {"unit": "Number Patterns", "skip": ["2K"], "names": {code: file}, "of": 10}"""
import re, sys, os, html, glob, collections, json

CFG = json.load(open(sys.argv[1])); SRC, OUT = sys.argv[2], sys.argv[3]
UNIT = CFG['unit']

NOTE_MAP = {'accent': 'key', 'blue': 'key', 'flag': 'flag', 'purple': 'key'}
HEX_TOKEN = {'#0f766e': 'accent', '#0b5e57': 'accent', '#9a6410': 'warm', '#c23b32': 'neg',
             '#1e7d56': 'pos', '#16263d': 'ink', '#2456a6': 'accent', '#33508f': 'accent'}

def find_close(s, start):
    """index just after the </div> matching the <div at s[start]"""
    depth = 0
    for m in re.compile(r'<div\b|</div>').finditer(s, start):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0:
            return m.end()
    raise ValueError('unbalanced div at %d' % start)

def sub_divs(s, open_re, fn):
    """replace each <div ...> matching open_re (and its matching close) with fn(match, inner)"""
    pat = re.compile(open_re)
    pos = 0
    while True:
        m = pat.search(s, pos)
        if not m:
            return s
        end = find_close(s, m.start())
        inner = s[m.end():end - len('</div>')]
        rep = fn(m, inner)
        s = s[:m.start()] + rep + s[end:]
        pos = m.start() + 1

def fix_char_lists(s):
    # the generator split a list's HTML string into one <li> per character
    def rep(m):
        return ''.join(re.findall(r'<li>(.*?)</li>', m.group(0), re.S))
    return re.sub(r'(?:\s*<li>(?:.|&)</li>){4,}', rep, s, flags=re.S)

def h3_to_lbl(inner):
    m = re.match(r'\s*<h3>(.*?)</h3>', inner, re.S)
    if not m:
        return None, inner
    return m.group(1).strip(), inner[m.end():]

# natural width of the Fractions figures (their V1 drawing width): drawn at
# this size (data-w) instead of filling a wide plate
NAT_W = {'fbar': 440, 'fbars': 460, 'fnl': 520, 'fgrid': 280, 'numberline': 520}
def nat_w(kind, j):
    mw = re.search(r'"w":\s*(\d+)', j)
    return int(mw.group(1)) if mw else NAT_W.get(kind)

def fig_json(j):
    j = html.unescape(j) if False else j
    def r(m):
        return '"c":"%s"' % HEX_TOKEN[m.group(1).lower()]
    j = re.sub(r'"c":"(#[0-9A-Fa-f]{6})"', r, j)
    return j

def convert_body(b, code):
    b = fix_char_lists(b)
    b = re.sub(r'<!--.*?-->\n?', '', b, flags=re.S)
    b = re.sub(r'&radic;\((\d+)<sup>2</sup> \+ (\d+)<sup>2</sup>\)', r'\\(\\sqrt{\1^2 + \2^2}\\)', b)
    b = b.replace('&radic;area', r'\(\sqrt{\text{area}}\)')
    b = re.sub(r'&radic;(\d+)', r'\\(\\sqrt{\1}\\)', b)

    # ---- Fractions unit (V1 files from Dec 2026) ----
    # stacked .frac spans -> MathJax (the site's one maths engine)
    b = re.sub(r'<span class="frac"><span class="n">(.*?)</span><span class="d">(.*?)</span></span>',
               r'\\(\\dfrac{\1}{\2}\\)', b)
    # "Compare two models" slide: plain label above each figure; the loose
    # reveal becomes a question card so the answer sits blind under it
    b = re.sub(r'<div class="lbl" style="margin-bottom:6px">(.*?)</div>', r'<span class="lbl">\1</span>', b)
    b = re.sub(r'<button class="reveal-btn" data-ans>(Which model helps most\?)</button>\s*<div class="a">(.*?)</div>',
               r'<div class="qcard"><div class="q">\1</div><button class="reveal-btn">Show answer</button><div class="a">\2</div></div>', b, flags=re.S)
    # textbook pages line -> the site's slide-11 wording (start page in the lede and label)
    mp = re.search(r'\s*<p class="tbpages"[^>]*>.*?Exercise (\w+), pp\. (\d+)&ndash;(\d+)</b></p>', b, re.S)
    if mp:
        ex, p0, p1 = mp.groups()
        b = b[:mp.start()] + b[mp.end():]
        b = b.replace('<p class="lede">Work through Exercise&nbsp;%s at your level' % ex,
                      '<p class="lede">Exercise&nbsp;%s starts on <b>page&nbsp;%s</b> (pp.&nbsp;%s&ndash;%s). Work through it at your level' % (ex, p0, p0, p1), 1)
        b = b.replace('Cambridge textbook &mdash; Exercise %s</h3>' % ex, 'Cambridge textbook &mdash; Exercise %s &middot; page %s</h3>' % (ex, p0), 1)
    # a figure set straight into a column (not in a .diagram): its own plate
    b = re.sub(r'(<span class="lbl">[^<]*</span>)<div class="fig" data-kind="(\w+)" data-fig=\'(.*?)\'></div>',
               lambda m: '%s<div class="numfig" data-kind="%s" data-w="%d" data-fig=\'%s\'></div>' % (m.group(1), m.group(2), nat_w(m.group(2), m.group(3)), fig_json(m.group(3))), b)

    # ---- Statistics unit: a hand-built divided bar -> numfig divbar ----
    def divbar(m):
        parts = re.findall(r'<div style="width:(\d+)%;background:#\w+;[^"]*">(.*?)<br>(\d+)%</div>', m.group(1))
        js = json.dumps({'parts': [{'label': html.unescape(l), 'pct': int(p)} for w, l, p in parts]}, ensure_ascii=False)
        return '<div class="diagram" style="max-width:%spx"><div class="fig" data-kind="divbar" data-fig=\'%s\'></div>' % (m.group(0).split('max-width:')[1].split('px')[0], js)
    b = re.sub(r'<div class="diagram" style="max-width:\d+px"><div style="display:flex;border-radius:8px;overflow:hidden;border:1.5px solid var\(--line\)">((?:<div style="width:\d+%;[^"]*">.*?</div>)+)</div>', divbar, b)

    # ---- Decimals unit: place-value tables (inline styles -> classes); two captions -> one
    b = b.replace('<table class="tbl" style="width:auto;margin:8px auto">', '<table class="dtab pv">')
    b = b.replace('<th style="text-align:center;padding:6px 14px">', '<th>')
    b = b.replace('<td style="text-align:center;font-size:1.4rem;padding:6px 14px">', '<td>')
    b = re.sub(r'<div class="figcap">([^<]*(?:<(?!/div)[^>]*>[^<]*)*)</div><div class="figcap">(.*?)</div>', r'<div class="figcap">\1 &middot; \2</div>', b)

    # ---- Statistics unit: stem-and-leaf tables (George's inline styles -> classes) ----
    b = b.replace('<table class="dtab" style="font-family:\'STIX Two Text\',Georgia,serif;margin:0 auto">', '<table class="dtab stemleaf">')
    b = b.replace('<td style="text-align:center;border-right:2.5px solid var(--accent);font-weight:700">', '<td class="stem">')
    b = b.replace('<td style="text-align:left;letter-spacing:4px;padding-left:10px">', '<td class="leaf">')
    b = b.replace('<td style="text-align:left;letter-spacing:4px">', '<td class="leaf">')
    b = b.replace('<td style="text-align:right;letter-spacing:4px">', '<td class="leaf back">')
    b = b.replace('<td style="font-weight:700">', '<td class="stem mid">')

    def natural_w(h):
        # an svg with no width of its own fills its plate, which on a two-column slide is far
        # wider than George drew it for (his .diagram was max 300px): 1.4x its viewBox width, at most 280
        def one(m):
            t = m.group(0)
            if re.search(r'\swidth="', t): return t
            vb = re.search(r'viewbox="[\d.\-]+ [\d.\-]+ ([\d.]+) [\d.]+"', t, re.I)
            return t.replace('<svg', '<svg width="%d"' % min(280, round(float(vb.group(1)) * 1.4)), 1) if vb else t
        return re.sub(r'<svg\b[^>]*>', one, h)
    # ---- figures / diagrams (before notes: some diagrams wrap a note) ----
    def diagram(m, inner):
        attrs = m.group(0)
        sync = re.search(r'data-sync="(\w+)"', attrs)
        cap = ''
        mc = re.search(r'<div class="figcap">(.*?)</div>\s*$', inner, re.S)
        if mc:
            cap = mc.group(1); inner = inner[:mc.start()]
        capp = '<p class="figcap">%s</p>' % cap if cap else ''
        mf = re.match(r'\s*<div class="fig" data-kind="(\w+)" data-fig=\'(.*?)\'></div>\s*$', inner, re.S)
        if mf:
            mw = re.search(r'max-width:(\d+)px', attrs)
            w = int(mw.group(1)) if mw else 300
            syn = ' data-steps-for="#%s"' % sync.group(1) if sync else ''
            if '"staged":true' in mf.group(2) and not sync:
                raise ValueError('staged figure with no step list in %s' % code)
            # the V1 lesson's own figure width (its max-width less the 10px plate padding)
            return '<div class="graph-card fit"><div class="numfig" data-kind="%s" data-w="%d"%s data-fig=\'%s\'></div>%s</div>' % (
                mf.group(1), w - 20, syn, fig_json(mf.group(2)), capp)
        ms = re.match(r'\s*<div style="font-family:\'STIX Two Text\',Georgia,serif;[^"]*">(.*)</div>\s*$', inner, re.S)
        if ms:
            return '<div class="box key"><p><b>%s</b></p>%s</div>' % (ms.group(1).strip(),
                   '<p class="note">%s</p>' % cap if cap else '')
        mcalc = re.match(r'\s*<div class="calc"( style="font-size:1.7rem")?>(.*)</div>\s*$', inner, re.S)
        if mcalc:
            body = re.sub(r'\s*style="display:none"', '', mcalc.group(2))
            cls = 'colcalc big' if mcalc.group(1) else 'colcalc'
            syn = ' data-steps-for="#%s"' % sync.group(1) if sync else ''
            return '<div class="graph-card calc-card"><div class="%s"%s>%s</div>%s</div>' % (cls, syn, body, capp)
        mn = re.match(r'\s*<div class="note accent" style="margin:0">(.*)</div>\s*$', inner, re.S)
        if mn:
            return '<div class="box key"><p>%s</p>%s</div>' % (mn.group(1).strip(),
                   '<p class="note">%s</p>' % cap if cap else '')
        mt = re.match(r'\s*(<table class="dtab(?: stemleaf| pv)?">.*</table>)\s*$', inner, re.S)
        if mt:
            tb = re.sub(r'\s*style="display:none"', '', mt.group(1))
            if sync:
                tb = tb.replace('<table class="dtab">', '<table class="dtab" data-steps-for="#%s">' % sync.group(1), 1)
            return '<div class="graph-card">%s%s</div>' % (tb, capp)
        # a static SVG (George's own, or one his JS drew, baked by gm_bake.py): its own plate at
        # the V1 width; .gstage parts staged on a step list (data-sync, or the baked data-steps-for)
        mb = re.match(r'\s*(?:<div class="[^"]*\bfig[^"]*"([^>]*)>)?\s*(<svg\b.*</svg>)\s*(?:</div>)?\s*(?:<div>((?:(?!<div).)*?)</div>)?\s*$', inner, re.S)
        if mb:
            if mb.group(3) and not capp:   # a caption set as a bare <div> under the figure (Geometry 7B)
                capp = '<p class="figcap">%s</p>' % mb.group(3).strip()
            mw = re.search(r'max-width:(\d+)px', attrs)
            sv = mb.group(2)
            if mw:
                sv = re.sub(r'^<svg\b', '<svg width="%d"' % (int(mw.group(1)) - 20), sv, count=1)
            else:
                sv = natural_w(sv)
            sf = re.search(r'data-steps-for="(#[\w-]+)"', (mb.group(1) or '') + attrs)
            syn = ' data-steps-for="%s"' % sf.group(1) if sf else (' data-steps-for="#%s"' % sync.group(1) if sync else '')
            return '<div class="graph-card fit figbake"%s>%s%s</div>' % (syn, sv, capp)
        if '<svg' in inner:   # anything else drawn: several figures, a grid of them, captions under each
            def figcls(mm):
                ks = mm.group(1).split()
                if any(k.startswith('fig') and k not in ('figcap', 'figrow') for k in ks):
                    ks = ['figcell'] + [k for k in ks if k in ('sm',)]
                return 'class="%s"' % ' '.join(ks)
            body = natural_w(re.sub(r'class="([^"]*)"', figcls, inner))
            body = re.sub(r'<div class="figcap">(.*?)</div>', r'<p class="figcap">\1</p>', body, flags=re.S)
            syn = ' data-steps-for="#%s"' % sync.group(1) if sync else ''
            return '<div class="graph-card figbake"%s>%s%s</div>' % (syn, body, capp)
        raise ValueError('unknown diagram in %s: %s' % (code, inner[:200]))
    b = b.replace('<div class="diagram fig">', '<div class="diagram">')   # Geometry: .fig only set a width
    b = sub_divs(b, r'<div class="diagram"[^>]*>', diagram)
    # a written sum set straight into a column (Decimals 5C): its own plate
    b = re.sub(r'<div class="calc">(.*?)</div>', r'<div class="graph-card calc-card"><div class="colcalc">\1</div></div>', b)
    b = b.replace('<table class="dtab stemleaf"', '<table class="tbl stemleaf"')
    b = b.replace('<table class="dtab pv"', '<table class="tbl pv"')
    b = b.replace('<table class="dtab"', '<table class="tbl filled"')
    b = re.sub(r'<div class="fig" data-kind="(\w+)" data-fig=\'(.*?)\'></div>',
               lambda m: '<div class="graph-card fit"><div class="numfig" data-kind="%s" data-w="%d" data-fig=\'%s\'></div></div>' % (m.group(1), nat_w(m.group(1), m.group(2)), fig_json(m.group(2))), b)

    # ---- hinge question: options -> .hopts/.hopt, ring the right one ----
    def hinge(m, inner):
        if '<div class="qgrid" style="margin:12px 0 4px">' not in inner:
            return m.group(0) + inner + '</div>'
        ans = re.search(r'<div class="a"><b>Answer:?\s*([A-D])\b', inner)
        if not ans:
            raise ValueError('hinge without answer letter in ' + code)
        L = ans.group(1)
        def opts(mm, oi):
            def one(mo, io):
                letter = re.match(r'\s*<b>([A-D])</b>', io).group(1)
                return '<div class="hopt%s">%s</div>' % (' ok' if letter == L else '', io)
            return '<div class="hopts">' + sub_divs(oi, r'<div class="note" style="margin:0">', one) + '</div>'
        inner = sub_divs(inner, r'<div class="qgrid" style="margin:12px 0 4px">', opts)
        return '<div class="qcard">' + inner + '</div>'
    b = sub_divs(b, r'<div class="qcard">', hinge)

    # ---- You Do answers box -> .box.answer with an id'd hidden answer ----
    n_ans = [0]
    def yd_answers(m, inner):
        n_ans[0] += 1
        aid = 'ans-%s-%d' % (code.lower(), n_ans[0])   # ids must not start with a digit: they're used as CSS selectors
        t, rest = h3_to_lbl(inner)
        rest = rest.replace('<button class="reveal-btn" data-ans>', '<button class="reveal-btn" data-answer="#%s">' % aid, 1)
        rest = rest.replace('<div class="a">', '<div class="a" id="%s">' % aid, 1)
        return '<div class="box answer"><span class="lbl">%s</span>%s</div>' % (t, rest)
    b = sub_divs(b, r'<div class="note" style="margin:10px auto 0;max-width:1180px;width:100%">', yd_answers)

    # ---- exit key -> qcard answer ----
    b = re.sub(r'<div style="margin-top:10px">(\s*)<button class="reveal-btn" data-ans>(.*?)</button>(\s*)<div class="a" style="text-align:left;display:none">',
               r'<div class="qcard">\1<button class="reveal-btn">\2</button>\3<div class="a">', b, flags=re.S)

    # ---- posed example -> .box.question ----
    def posed(m, inner):
        mm = re.match(r'\s*<span class="lbl">(.*?)</span>\s*(?:<br>)?\s*(.*?)\s*$', inner, re.S)
        if not mm:            # an unlabelled example (Algebra above-level decks)
            return '<div class="box question"><p><b>%s</b></p></div>' % inner.strip()
        return '<div class="box question"><span class="lbl">%s</span><p><b>%s</b></p></div>' % (mm.group(1), mm.group(2))
    b = sub_divs(b, r'<div class="posed"[^>]*>', posed)

    # ---- I do | We do pair ----
    def sbscol(m, inner):
        return '<div>' + inner + '</div>'
    def sbsgrid(m, inner):
        return '<div class="cols even split">' + sub_divs(inner, r'<div class="sbscol [lr]">', sbscol) + '</div>'
    b = sub_divs(b, r'<div class="sbs-stack">', lambda m, inner: '<div>' + inner + '</div>')   # Probability: a figure and its note, stacked
    b = sub_divs(b, r'<div class="sbsgrid">', sbsgrid)

    # ---- notes -> boxes ----
    def note(m, inner):
        attrs = m.group(0)
        cls = re.search(r'class="([^"]*)"', attrs).group(1).split()
        st = re.search(r'style="([^"]*)"', attrs)
        st = st.group(1) if st else ''
        var = [c for c in cls if c not in ('note', 'sbsnote')]
        if var:
            v = var[0]
            if v == 'tip':
                # a tip in the I-do column defines the method: key; elsewhere it's advice: hint
                kind = 'TIP'
            else:
                kind = NOTE_MAP[v]
        elif 'var(--youdo)' in st:
            kind = 'try'
        elif 'var(--amber)' in st:
            kind = 'example'
        else:
            raise ValueError('plain note in %s: %s' % (code, inner[:120]))
        t, rest = h3_to_lbl(inner)
        t = re.sub(r'^&#1\d{5};\s*', '', t) if t else t     # drop a typed emoji in a label
        lbl = '<span class="lbl">%s</span>' % t if t else ''
        return '<div class="box %s">%s%s</div>' % (kind, lbl, rest)
    b = sub_divs(b, r'<div class="note[^"]*"[^>]*>', note)
    # resolve TIP by position: inside the first column of a split pair -> key
    def resolve_tips(m, inner):
        first_end = find_close(inner, inner.index('<div>'))
        col1 = inner[:first_end].replace('<div class="box TIP">', '<div class="box key">')
        return m.group(0) + col1 + inner[first_end:] + '</div>'
    b = sub_divs(b, r'<div class="cols even split">', resolve_tips)
    # We Do answers that are all figures (2F's factor trees): cards side by side, so
    # three tall answers don't stack off the bottom of the screen
    def figure_row(m, inner):
        first_end = find_close(inner, inner.index('<div>'))
        col2 = inner[first_end:]
        cards = re.findall(r'<div class="qcard">', col2)
        if len(cards) >= 2 and col2.count('class="numfig"') == len(cards):
            i0 = col2.index('<div class="qcard">'); i1 = col2.rindex('</div>')
            col2 = col2[:i0] + '<div class="qgrid c3">\n      ' + col2[i0:i1] + '</div>\n    ' + col2[i1:]
        return m.group(0) + inner[:first_end] + col2 + '</div>'
    b = sub_divs(b, r'<div class="cols even split">', figure_row)
    b = b.replace('<div class="box TIP">', '<div class="box hint">')

    # ---- daily numeracy two-column quick-fire ----
    b = b.replace('<div class="cols even" style="align-items:start;gap:26px">', '<div class="cols even">')
    b = re.sub(r'<h3 style="font-size:16px;color:var\(--(?:teal|rose|blue|green|violet|orange)-dark\);[^"]*">', '<h3 class="c-blue">', b)
    b = re.sub(r'<h3 style="font-size:16px;color:var\(--amber\);[^"]*">', '<h3 class="c-amber">', b)
    b = b.replace('<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">', '<div class="qgrid compact">')
    b = b.replace('<div class="qcard" style="padding:11px 14px">', '<div class="qcard">')
    b = b.replace('<div class="q" style="font-size:16px">', '<div class="q">')
    b = b.replace('<div class="a" style="font-size:15.5px">', '<div class="a">')

    # ---- textbook table ----
    b = b.replace('<table class="tbx">', '<table class="tbl">')
    b = b.replace('<th style="color:var(--youdo)">', '<th class="c-green">')
    b = b.replace('<th style="color:var(--amber)">', '<th class="c-amber">')
    b = b.replace('<th style="color:var(--red)">', '<th class="c-red">')
    b = re.sub(r'<div style="font-size:14.5px;color:var\(--muted\);margin-top:6px">(.*?)</div>', r'<p class="mini">\1</p>', b, flags=re.S)
    b = b.replace('<ol style="padding-left:20px">', '<ol>')

    # ---- small renames ----
    b = b.replace('<div class="wb-banner">', '<div class="cue">')
    b = re.sub(r'<div class="(eyebrow|subtitle|start-hint)">(.*?)</div>', r'<p class="\1">\2</p>', b, flags=re.S)
    b = re.sub(r'<div class="figcap">(.*?)</div>', r'<p class="figcap">\1</p>', b, flags=re.S)
    b = b.replace('<button class="reveal-btn" data-ans>', '<button class="reveal-btn">')
    b = re.sub(r'data-steps="([\w-]+)"', r'data-target="#\1"', b)
    # "renumber" maps George's lesson labels (e.g. 4i, 4ii) to the site's 1..N
    b = re.sub(r'<span class="pill">Lesson (\w+)(?: of \d+)?</span>', lambda m: '<span class="pill">Lesson %s of %d</span>' % (CFG.get('renumber', {}).get(m.group(1), m.group(1)), CFG['of']), b)
    b = b.replace('<span class="pill">Above level</span>', '<span class="pill pill-ext">Above level</span>')
    # exit slide heading as in the template; drop the typed emoji
    b = re.sub(r'(<div class="exit-wrap">.*?)<h2>(?:&#127919;\s*)?(.*?)</h2>', r'\1<h1>\2</h1>', b, flags=re.S)

    # ---- slide-menu titles ----
    def menu(m):
        sec = m.group(0)
        if 'title-slide' in sec:
            t = 'Title'
        elif 'exit-slide' in sec:
            t = 'Exit ticket'
        else:
            h = re.search(r'<h2>(.*?)</h2>', sec, re.S)
            t = re.sub(r'<span class="phase-tag[^"]*">.*?</span>', '', h.group(1))
            t = re.sub(r'<[^>]+>', '', t).strip()
            t = html.unescape(t).replace('"', '&quot;')
            t = re.sub(r'^[\U0001F300-\U0001FAFF]\s*', '', t)
        return sec.replace('<section class="', '<section data-menu="%s" class="' % t, 1)
    b = re.sub(r'<section class="slide[^"]*">.*?</section>', menu, b, flags=re.S)
    return b

KNOWN_JS_HOOKS = {'answers-blind', 'fit', 'c3', 'numfig', 'gstage', 'colcalc', 'calc-card', 'op', 'ln', 'big', 'ok', 'active', 'split', 'compact', 'cue', 'warm', 'inner-d'}

def visible_words(h):
    h = re.sub(r'<(script|style)\b.*?</\1>', ' ', h, flags=re.S)
    h = h.replace(r'\(\sqrt{\text{area}}\)', '&radic;area')
    h = re.sub(r'\\\(\\sqrt\{(\d+)\^2 \+ (\d+)\^2\}\\\)', r'&radic;(\1<sup>2</sup> + \2<sup>2</sup>)', h)
    h = re.sub(r'\\\(\\sqrt\{(\d+)\}\\\)', r'&radic;\1', h)
    h = re.sub(r'\\\(\\dfrac\{(.*?)\}\{(.*?)\}\\\)', r' \1 \2 ', h)
    h = re.sub(r'<span class="frac"><span class="n">(.*?)</span><span class="d">(.*?)</span></span>', r' \1 \2 ', h)
    h = re.sub(r'Exercise&nbsp;(\w+) starts on <b>page&nbsp;\d+</b> \(pp\.&nbsp;(\d+)&ndash;(\d+)\)\. Work through it', r'Textbook pages: Exercise \1, pp. \2&ndash;\3 Work through Exercise&nbsp;\1', h)
    h = re.sub(r"(Exercise \w+) &middot; page \d+<", r"\1<", h)
    h = re.sub(r'<p class="tbpages"[^>]*>', ' ', h)
    h = re.sub(r'<div class="numfig" data-kind="divbar"[^>]*data-fig=\'(.*?)\'', lambda m: ' '.join('%s %d%%' % (p['label'], p['pct']) for p in json.loads(m.group(1))['parts']) + ' <x', h)
    h = re.sub(r'Lesson (\w+) of \d+', r'Lesson # of N', h)
    h = re.sub(r'(<span class="pill">)Lesson (\w+)</span>', r'\1Lesson # of N</span>', h)
    h = re.sub(r'<[^>]+>', ' ', h)
    h = html.unescape(h)
    h = re.sub(r'[\U0001F300-\U0001FAFF]', ' ', h)
    return collections.Counter(re.findall(r'[^\s]+', h))

MATHJAX = """<script>
  window.MathJax = {
    tex: { inlineMath: [['\\\\(', '\\\\)']], displayMath: [['\\\\[', '\\\\]']] },
    svg: { fontCache: 'global' },
    options: { skipHtmlTags: ['script','noscript','style','textarea','pre','code'] },
    startup: { pageReady: () => MathJax.startup.defaultPageReady()
      .then(() => window.dispatchEvent(new Event('resize'))) }
  };
</script>
<script src="../../assets/vendor/mathjax/tex-svg.js" async></script>
"""

def build(src_path):
    s = open(src_path, encoding='utf-8').read()
    fn = os.path.basename(src_path)
    m = re.search(r'\((\w+)\) - V\d', fn); code = m.group(1)
    # "key": "lesson" — a unit where two lessons share a textbook code (Fractions:
    # 3B, 3E, 3F, 3G twice) names its decks by George's lesson label instead
    key = re.search(r'Lesson (\w+) - ', fn).group(1) if CFG.get('key') == 'lesson' else code
    title = re.search(r'<title>(.*?)</title>', s).group(1)
    # src_unit: the unit's name in George's titles when the site spells it differently
    title = title.replace('| Year 7 ' + CFG.get('src_unit', UNIT), '| ' + UNIT)
    title = re.sub(r'^(AL\d) &mdash; Above Level \d - ', r'\1 &mdash; ', title)   # suffix = the unit's nav label, so the tree strips it
    lessontag = re.search(r'<div class="lessontag">(.*?)</div>', s).group(1)
    d0 = s.index('<div class="deck" id="deck">')
    d1 = s.index('<script', d0)
    deck = s[d0 + len('<div class="deck" id="deck">'):d1]
    deck = deck[:deck.rstrip().rfind('</div>')]          # the deck's own closing div
    body = convert_body(deck, code)
    nslides = body.count('<section ')
    uses_fig = 'numfig' in body or 'data-steps-for' in body
    short = re.sub(r'\s*\|.*$', '', title)
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
{MATHJAX if chr(92) + '(' in body else ''}<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bitter:wght@500;700;800&family=Outfit:wght@400;500;600;700&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/css/tokens.css">
<link rel="stylesheet" href="../../assets/css/deck.css">
<link rel="stylesheet" href="../../assets/css/workbook.css">
<script src="../../assets/js/workbook.js"></script>
<link rel="stylesheet" href="../../assets/css/teachtools.css">
<link rel="stylesheet" href="../../assets/css/sitenav.css">
<script src="../../assets/js/sitenav.js" defer></script>
<link rel="icon" href="../../assets/icons/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../../assets/icons/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="../../assets/icons/apple-touch-icon.png">
<link rel="manifest" href="../../site.webmanifest">
<meta name="theme-color" content="#24576f">
</head>
<body class="deck-page theme-maths workbook wb-maths">
<div class="progress"></div>
<div class="lessontag">{lessontag}</div>
<a class="homebtn" href="index.html" title="{UNIT} home">&#8962; {UNIT}</a>
<main class="deck answers-blind">
{body.strip()}

</main>

<div class="keyhint"><span class="key">&rarr;</span> reveals then advances &middot; <span class="key">&larr;</span> back &middot; <span class="key">M</span> slide menu &middot; <span class="key">F</span> fullscreen &middot; tools on the right edge</div>
<div class="chrome">
  <button class="navbtn" data-nav="prev" aria-label="Previous slide">&larr;</button>
  <span class="counter">1 / {nslides}</span>
  <button class="navbtn" data-nav="next" aria-label="Next slide">&rarr;</button>
  <button class="navbtn menubtn" aria-label="Slide menu">&#9776;</button>
</div>
<div class="slidemenu" hidden>
  <button class="menuclose" aria-label="Close menu">&times;</button>
  <h2>{short} &mdash; slide overview</h2>
  <div class="menugrid"></div>
</div>

<script src="../../assets/js/deck.js" defer></script>
{'<script src="../../assets/js/numfig.js" defer></script>' + chr(10) if uses_fig else ''}<script src="../../assets/js/teachtools.js" defer></script>
</body>
</html>
'''
    # ---------- checks ----------
    main = out[out.index('<main class="deck'):out.index('</main>')]
    probs = []
    if re.search(r'\sstyle="', main): probs.append('inline style left: ' + str(re.findall(r'<[^>]*\sstyle="[^"]*"[^>]*>', main)[:3]))
    if re.search(r'(?<!&)#[0-9A-Fa-f]{6}\b', main): probs.append('hex left: ' + str(re.findall(r'.{30}(?<!&)#[0-9A-Fa-f]{6}', main)[:3]))
    for bad in ('<div class="note', 'data-ans>', 'data-ans ', 'sbs', 'posed', 'class="diagram', 'class="fig"', 'wb-banner', 'data-sync', 'class="calc"', 'dtab', 'tbx', '<li>&lt;'):
        if bad in main: probs.append('leftover ' + bad)
    if main.count('<section') != main.count('</section>'): probs.append('section count mismatch')
    # every reveal-btn wired: qcard ancestor, data-answer or data-target
    for mb in re.finditer(r'<button class="reveal-btn"([^>]*)>', main):
        if 'data-answer' in mb.group(1) or 'data-target' in mb.group(1): continue
        before = main[:mb.start()]
        if before.rfind('<div class="qcard"') <= before.rfind('</section>'):
            probs.append('unwired reveal-btn near ' + main[mb.start():mb.start()+80])
    # ids unique
    ids = re.findall(r'\sid="([^"]+)"', main)
    dup = [i for i, c in collections.Counter(ids).items() if c > 1]
    if dup: probs.append('dup ids ' + str(dup))
    for t in re.findall(r'data-target="#(\w[\w-]*)"|data-answer="#([\w-]+)"|data-steps-for="#([\w-]+)"', main):
        i = next(x for x in t if x)
        if i not in ids: probs.append('missing target id ' + i)
    # text preserved
    src_words = visible_words(fix_char_lists(deck))
    out_words = visible_words(main)
    lost = src_words - out_words
    if lost: probs.append('TEXT LOST: ' + str(dict(lost)))
    gained = out_words - src_words
    return key, out, nslides, probs, gained

CSS = open(os.path.join(OUT, '../../assets/css/tokens.css'), encoding='utf-8').read() + open(os.path.join(OUT, '../../assets/css/deck.css'), encoding='utf-8').read() + open(os.path.join(OUT, '../../assets/css/workbook.css'), encoding='utf-8').read()
results = {}
for p in sorted(glob.glob(os.path.join(SRC, '*.html'))):
    if any('(%s)' % k in p for k in CFG.get('skip', [])): continue
    code, out, n, probs, gained = build(p)
    classes = set(k for m in re.findall(r'class="([^"]+)"', out) for k in m.split())
    unknown = sorted(k for k in classes if k not in KNOWN_JS_HOOKS and not re.search(r'\.' + re.escape(k) + r'(?![\w-])', CSS))
    if unknown: probs.append('classes not in shared CSS: ' + str(unknown))
    results[code] = (out, probs)
    print(code, n, 'slides', 'OK' if not probs else probs, '| added words:', dict(gained) if gained else '-')
if '--write' in sys.argv:
    names = CFG['names']
    for code, (out, probs) in results.items():
        assert not probs, code
        open(os.path.join(OUT, names[code]), 'w', encoding='utf-8', newline='\n').write(out)
    print('written')
