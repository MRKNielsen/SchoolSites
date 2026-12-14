#!/usr/bin/env python3
"""Rewrite George's older-generation Year 7 lesson files (Algebra, Equations:
title, goals, mini-test, I Do | We Do pairs, hinge, You Do with fluency +
problem solving, textbook, summary, exit) into the V1 shape port_unit.py reads.

  python3 old2v1.py SRC_DIR OUT_DIR UNIT_TITLE OF PAGES_JSON

Writes one V1-shaped file per lesson to OUT_DIR, named so port_unit finds its
code: "<Unit> - Lesson n - <Title> (<code>) - V1.html". Then run port_unit.py
on OUT_DIR as usual. Content is untouched: only the slide shell changes, inline
styles go (except the few V1 markers port_unit keys on), SVG hex colours become
theme tokens, stacked .fr fractions become MathJax, and the two scripted
reveals (a "reveal all" button, a table that fills in with its steps) become the
site's data-answer / data-steps-for forms.

PAGES_JSON: {"4A": 235, ...} start pages for decks with no textbook slide
(Algebra): a line under the You Do heading gives the page.
"""
import re, sys, os, glob, json, html
from bs4 import BeautifulSoup, NavigableString

SRC, OUT, UNIT, OF = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
PAGES = json.loads(sys.argv[5]) if len(sys.argv) > 5 else {}
os.makedirs(OUT, exist_ok=True)

KEEP_STYLE = {'margin:12px 0 4px', 'margin:0', 'display:block'}   # V1 markers port_unit reads
# SVG colours -> a class per role; the colours live in deck.css (".svgc"), so
# figures follow the theme and the dark scheme, and pages carry no hex
HEX = {
    '#33508f': 'accent', '#2456a6': 'accent', '#16263d': 'ink', '#5c6b80': 'muted', '#c23b32': 'neg',
    '#9a6410': 'warm', '#1e7d56': 'pos', '#6b3fa0': 'alt', '#8a6fc0': 'alt', '#c9d4e2': 'rule',
    '#eef2fb': 'tint', '#e7f0fb': 'tint', '#cfe0f6': 'tint2', '#f4f0fa': 'alt-tint', '#efe6fb': 'alt-tint',
    '#c9b7ea': 'alt-tint2', '#fdf1da': 'warm-tint', '#fce6c4': 'warm-tint2', '#fbd6d6': 'neg-tint',
    '#c9ead9': 'pos-tint', '#ffffff': 'card', '#fff': 'card',
    # Geometry & Measurement figures
    '#2b4260': 'ink', '#3d5a80': 'accent', '#0f766e': 'accent', '#eef2f7': 'tint', '#eaf0f7': 'tint',
    '#eef3f8': 'tint', '#e3eaf2': 'tint', '#e4ebf4': 'tint', '#dde6f1': 'tint2', '#8aa0b5': 'muted',
    '#9fb3c8': 'rule', '#f6dd9e': 'warm-tint', '#f0c558': 'warm-tint2',
    '#dde8f1': 'rule', '#c3d4e4': 'rule', '#a8610f': 'warm', '#b06a1a': 'warm', '#6b8a86': 'muted',
    '#eef5f4': 'tint', '#f4f9f8': 'tint', '#0b5c55': 'accent',
    'rgba(37,86,166,0.10)': 'tint', 'rgba(37,86,166,0.2)': 'tint2', 'rgba(15,118,110,0.12)': 'tint',
    'rgba(15,118,110,0.10)': 'tint', 'rgba(61,90,128,0.32)': 'tint2', 'rgba(154,100,16,0.30)': 'warm-tint2',
    # Probability figures (George's purple theme)
    '#54209c': 'accent', '#6d28d9': 'accent', '#8b5cf6': 'accent', '#1b1033': 'ink', '#faf8ff': 'tint',
    '#c4b5fd': 'tint2', '#a78bfa': 'alt-tint2', '#6d28d922': 'accent-a', '#1e7d5622': 'pos-a',
}
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿️]')

def mathify(el):
    """inner of a .fr numerator/denominator -> TeX"""
    t = el.get_text()
    return (t.replace('−', '-').replace('×', r'\times ').replace('÷', r'\div ')
             .replace(' ', ' ').strip())

def tok(c):
    c = c.strip().lower()
    if c not in HEX:
        raise ValueError('svg colour %s has no class' % c)
    return HEX[c]

def directed_numbers(deck):
    """Directed Numbers components -> shared ones (no clash with the site's .chip,
    table.cmp, .rule): number lines and counters become numfig figures, signs
    become classes."""
    import json
    for el in deck.select('div.nl[data-nl]'):
        fig = json.loads(el['data-nl'])
        new = {'class': ['numfig'], 'data-kind': 'intline', 'data-fig': json.dumps(fig, ensure_ascii=False)}
        if el.has_attr('data-sync'): new['data-steps-for'] = '#' + el['data-sync']
        el.attrs = new
    for el in deck.select('div.ct[data-ct]'):
        el.attrs = {'class': ['numfig'], 'data-kind': 'counters', 'data-fig': el['data-ct']}
    REN = {('div', 'chips'): 'intchips', ('span', 'chip'): 'intchip', ('div', 'cmp'): 'cmpgrid',
           ('div', 'rule'): 'rulebox', ('table', 'signgrid'): 'signgrid'}
    for (tag, c), new in REN.items():
        for el in deck.find_all(tag, class_=c):
            el['class'] = [new if k == c else k for k in el['class']]
    for el in deck.select('.dot'):
        el['class'] = ['dot'] + [{'n': 'neg', 'p': 'accent', 'z': 'grey'}.get(k, k) for k in el['class'] if k != 'dot']
    SIGN = {'pos': 'sgn-pos', 'neg': 'sgn-neg', 'r-left': 'c-red', 'r-right': 'c-blue', 'hi': 'c-purple',
            'plus': 'c-blue', 'minus': 'c-red', 'right': 'ok', 'wrong': 'bad'}
    for el in deck.find_all(class_=True):
        if el.name in ('svg',) or 'dot' in el['class'] or el.find_parent('svg'): continue
        cl = el['class']
        if 'cbox' in cl or el.name in ('span', 'td', 'b', 'strong', 'em', 'i'):
            el['class'] = [SIGN.get(k, k) if (k not in ('right', 'wrong') or 'cbox' in cl) else k for k in cl]


def convert(path, n):
    s = open(path, encoding='utf-8').read()
    soup = BeautifulSoup(s, 'html.parser')
    title = soup.title.string
    m = re.match(r'\s*(Above Level (\d+)|\w+)\s*[—-]\s*(.*?)\s*\|', title)
    if m.group(2):
        code = 'AL' + m.group(2)
        # an above-level deck named for its Year 8 section (8A ...) keeps that in its title
        tt = re.sub(r'^Above Level \d+\s*—\s*', '', title.split('|')[0]).strip()
    else:
        code, tt = m.group(1), m.group(3)
    deck = soup.find('div', id='deck')
    for d in deck.find_all('details'):
        pass
    # a few styles carry meaning: keep it as a class
    for el in deck.find_all(style=True):
        st = el['style']
        add = []
        if 'color:var(--youdo)' in st: add.append('c-green')
        if 'color:var(--red)' in st: add.append('c-red')
        if el.name == 'span' and 'side' in el.get('class', []):
            add.append('top' if st.startswith('top') else 'left')
        if 'grid-template-columns:1fr 1fr 1fr' in st: add.append('three')
        if st.startswith('display:flex;flex-wrap:wrap') and el.find('div', class_='qcard', recursive=False): add.append('cardrow')   # Measurement challenge cards
        if add: el['class'] = el.get('class', []) + add
    # styles: drop all but the V1 markers
    for el in deck.find_all(style=True):
        if el.name in ('svg', 'rect', 'circle', 'path', 'line', 'polygon', 'text', 'ellipse', 'g', 'polyline'):
            continue
        st = el['style'].strip().rstrip(';')
        keep = (st == 'margin:0' and 'note' in el.get('class', [])) or \
               (st == 'display:block' and 'posed' in el.get('class', [])) or st == 'margin:12px 0 4px'
        if not keep:
            del el['style']
    for el in deck.select('div.posed'):
        el['class'] = ['posed']
    # SVG: hex colours -> classes (f-<role> fill, s-<role> stroke); the svg gets .svgc
    for svg in deck.find_all('svg'):
        if svg.find_parent(class_='wb-banner'):
            svg.decompose(); continue
        svg['class'] = svg.get('class', []) + ['svgc']
        for el in [svg] + svg.find_all(True):
            cl = []
            for a, p in (('fill', 'f'), ('stroke', 's')):
                if el.has_attr(a) and (el[a].startswith('#') or el[a].startswith('rgba(')):
                    cl.append('%s-%s' % (p, tok(el[a]))); del el[a]
            if el.has_attr('style'):
                st = el['style'].replace(' ', '').rstrip(';')
                if st in ('width:100%;height:auto', 'display:none'):   # CSS sizes the svg; staged parts start hidden anyway
                    del el['style']
                else:
                    raise ValueError('svg style %r in %s' % (st, path))
            if el.has_attr('fill-opacity') and el['fill-opacity'] in ('1', '0.92'):
                del el['fill-opacity']
            if cl: el['class'] = el.get('class', []) + cl
            if el.has_attr('font-family'):
                el['class'] = el.get('class', []) + ['math' if 'STIX' in el['font-family'] else 'sans']
                del el['font-family']
    # stacked .fr fractions -> MathJax
    for fr in deck.select('span.fr'):
        num, den = fr.select_one('.num'), fr.select_one('.den')
        fr.replace_with(NavigableString(r'\(\dfrac{%s}{%s}\)' % (mathify(num), mathify(den))))
    # "reveal all" button (data-show=g) and its .sol[data-reveal=g] spots -> data-answer on their common box
    for btn in deck.select('button[data-show]'):
        g = btn['data-show']; spots = deck.select('[data-reveal="%s"]' % g)
        anc = spots[0]
        while not all(anc in sp.parents or anc is sp for sp in spots):
            anc = anc.parent
        aid = 'rv-%s-%s' % (code.lower(), g)
        anc['id'] = aid
        anc['class'] = anc.get('class', []) + ['sol-group']
        btn['data-answer'] = '#' + aid; del btn['data-show']
        for sp in spots: del sp['data-reveal']
    # a data-ans button outside a question card: its answer gets an id
    for i, btn in enumerate(deck.select('button.reveal-btn[data-ans]')):
        if btn.find_parent(class_='qcard'): continue
        a_ = btn.find_next_sibling(class_='a')
        if a_ is None or btn.find_parent(class_='note') and 'Answers' in (btn.find_parent(class_='note').h3 or btn).get_text(): continue
        aid = 'ans-%s-x%d' % (code.lower(), i)
        a_['id'] = aid; btn['data-answer'] = '#' + aid; del btn['data-ans']
    # a table that fills in with its steps -> data-steps-for + .gstage cells
    for td in deck.select('td.sol[data-sync]'):
        sid, st = td['data-sync'], td['data-st']
        tb = td.find_parent('table'); tb['data-steps-for'] = '#' + sid
        inner = ''.join(str(c) for c in td.contents)
        td.clear(); td.append(BeautifulSoup('<span class="gstage" data-stage="%s">%s</span>' % (st, inner), 'html.parser'))
        td['class'] = [c for c in td['class'] if c != 'sol'] or None
        if td['class'] is None: del td['class']
        del td['data-sync'], td['data-st']
    for tr in deck.select('tr.eqhi'):
        del tr['class']
        if tr.has_attr('data-sync'): del tr['data-sync']
    directed_numbers(deck)

    secs = deck.find_all('section', recursive=False)
    # title: lesson pill first, emoji out of pills, h1 without the code
    t0 = secs[0]
    for p in t0.select('.pill'):
        txt = EMOJI.sub('', p.get_text()).replace(' ', ' ').strip()
        p.string = txt
        if re.match(r'Lessons?\s*\d', txt):   # George's own period count (Geometry "Lessons 1–2"): the site's pill replaces it
            p.decompose()
    hm = t0.select_one('.head-meta')
    pill = soup.new_tag('span', attrs={'class': 'pill'})
    pill.string = 'Above level' if code.startswith('AL') else 'Lesson %d of %d' % (n, OF)
    hm.insert(0, pill)
    h1 = t0.h1
    h1.string = re.sub(r'^\s*(Above Level \d+|\w+)\s*·\s*', '', ' '.join(h1.get_text(' ').split()))

    for sec in secs[1:]:
        h2 = sec.find('h2')
        h2t = h2.get_text() if h2 else ''
        # notes with no colour: the slide decides what they are
        for nt in sec.select('div.note'):
            cl = nt['class']
            if cl == ['note']:
                h3 = nt.find('h3'); h = h3.get_text() if h3 else ''
                if 'Problem Solving' in h:
                    nt['style'] = 'border-left:5px solid var(--youdo);max-width:1180px;width:100%;margin:0 auto'
                elif h.strip().startswith('Answers'):
                    nt['style'] = 'margin:10px auto 0;max-width:1180px;width:100%'
                elif nt.get('style') == 'margin:0':
                    pass                                    # a hinge option
                else:
                    nt['class'] = ['note', 'accent']
            elif 'purple' in cl:
                nt['class'] = ['note', 'accent']
        # You Do with a long fluency list: fluency full width in columns, problem solving under it
        fl = [nt for nt in sec.select('div.note') if nt.h3 and 'Fluency' in nt.h3.get_text()]
        if fl:
            cols = fl[0].find_parent('div', class_='cols')
            if cols is not None:
                cols.unwrap()
            sec['class'] = sec.get('class', []) + ['top', 'youdo-fl']
            # the worked answers get a slide of their own: on one slide with the
            # questions they push everything off the bottom
            ans = [nt for nt in sec.select('div.note') if nt.h3 and nt.h3.get_text().strip().startswith('Answers')]
            if ans:
                ex = re.sub(r'^\s*You Do\s*', '', h2t).strip()
                ns = BeautifulSoup('<section class="slide top"><div class="eyebrow">Independent practice &middot; <b>Answers</b></div>'
                                   '<h2><span class="phase-tag youdo">You Do</span> Answers &mdash; %s</h2></section>' % html.escape(ex), 'html.parser').section
                a_ = ans[0].extract()
                inner = a_.select_one('.a')
                if inner is not None:      # one line per question: "(a) E  (b) N  (c) E"
                    h = re.sub(r'<br/?>\s*\(', ' &nbsp; (', inner.decode_contents(formatter='html'))
                    inner.clear(); inner.append(BeautifulSoup(h, 'html.parser'))
                ns['class'] = ns['class'] + ['youdo-ans']
                ns.append(a_)
                sec.insert_after(ns)
        if 'textbook' in h2t.lower() and sec.select_one('table'):
            textbook(sec, soup, code)
        if sec.get('class') and 'exit-slide' in sec['class']:
            exit_slide(sec, soup)
        if h2 and h2.select_one('.phase-tag.youdo') and 'Exercise' in h2t and code in PAGES:
            p = soup.new_tag('p', attrs={'class': 'lede'})
            pg = PAGES[code]   # a number, or the whole sentence for a deck that spans two exercises
            p.append(BeautifulSoup(pg if isinstance(pg, str) else 'Textbook: Exercise&nbsp;%s starts on <b>page&nbsp;%d</b>.' % (code, pg), 'html.parser'))
            h2.insert_after(p)

    tag = soup.select_one('.lessontag')
    out = soup.decode(formatter='html').replace('<br/>', '<br>').replace('data-ans=""', 'data-ans')
    out = re.sub(r'<title>.*?</title>', '<title>%s &mdash; %s | Year 7 %s</title>' % (code, html.escape(tt), html.escape(UNIT)), out, flags=re.S)
    name = '%s - Lesson %d - %s (%s) - V1.html' % (UNIT, n, re.sub(r'[^\w ]', '', tt), code)
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(out)
    return code, name

def textbook(sec, soup, code):
    """the textbook slide -> V1: one level table per exercise. The exercise is the
    table's own (a deck may not be named for it: 10D2, 10IJ); a slide with two
    exercises gets both start pages in its lede, from George's "Textbook pages" line."""
    tables = sec.select('table')
    first = tables[0].find('tr').find(['th', 'td']).get_text(strip=True) if tables else ''
    if tables and not first.startswith('Exercise'):
        bridge(sec, soup, tables[0])     # Probability L8: no exercise of its own
        return
    exs = []
    for tb in tables:
        rows = tb.find_all('tr')
        ex = re.sub(r'^Exercises?\s*', '', rows[0].find(['th', 'td']).get_text(strip=True)) or code
        exs.append(ex)
        body = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % ''.join(str(c) for c in td.contents) for td in r.find_all('td')) for r in rows[1:])
        note = tb.find_parent('div', class_='note')
        mini = note.find_all('div')[-1] if note.find_all('div') else None
        new = BeautifulSoup(
            '<div class="note" style="border-left:5px solid var(--amber)"><h3>&#128218; Cambridge textbook &mdash; Exercise %s</h3>'
            '<table class="tbx"><tr><th>Exercise %s</th><th style="color:var(--youdo)">Mild</th><th style="color:var(--amber)">Medium</th>'
            '<th style="color:var(--red)">Spicy &#127798;</th></tr>%s</table>'
            '<div style="font-size:14.5px;color:var(--muted);margin-top:6px">%s</div></div>'
            % (ex, ex, body, ''.join(str(c) for c in mini.contents) if mini else ''), 'html.parser')
        note.replace_with(new)
    lede = sec.select_one('p.lede')
    lede.clear()
    if len(exs) == 1:
        lede.append(BeautifulSoup('Work through Exercise&nbsp;%s at your level &mdash; start on Mild, then push up.' % exs[0], 'html.parser'))
        return
    tp = sec.select_one('p.tbpages')
    pg = re.findall(r'Exercise (\w+), pp\. (\d+)\D(\d+)', tp.get_text()) if tp else []
    parts = ['Exercise&nbsp;%s starts on <b>page&nbsp;%s</b> (pp.&nbsp;%s&ndash;%s)' % (k, a, a, b) for k, a, b in pg]
    lede.append(BeautifulSoup('%s. Work through both at your level &mdash; start on Mild, then push up.' % ' and '.join(parts), 'html.parser'))
    if tp: tp.decompose()
    for d in sec.find_all('div', recursive=False):
        if d.get_text(strip=True).startswith('Start at your level') and not d.find('table'):
            d.decompose()

def bridge(sec, soup, tb):
    """a lesson the textbook has no exercise for (Probability L8): George's
    consolidation table, kept as it is, and a lede with the start page from
    his "Textbook pages" line"""
    note = tb.find_parent('div', class_='note')
    h3 = note.find('h3'); ps = note.find_all('p'); mini = note.find_all('div')[-1] if note.find_all('div') else None
    tb.attrs = {'class': ['tbx']}
    for th in tb.find_all('th'):
        st = th.get('style', '')
        if st: del th['style']
        th.attrs.update({'style': st} if st in ('color:var(--youdo)', 'color:var(--amber)', 'color:var(--red)') else {})
    new = BeautifulSoup(
        '<div class="note" style="border-left:5px solid var(--amber)"><h3>%s</h3>%s%s'
        '<div style="font-size:14.5px;color:var(--muted);margin-top:6px">%s</div></div>'
        % (''.join(str(c) for c in h3.contents), ''.join(str(p) for p in ps), str(tb),
           ''.join(str(c) for c in mini.contents) if mini else ''), 'html.parser')
    note.replace_with(new)
    tp = sec.select_one('p.tbpages')
    pg = re.findall(r'Exercise (\w+), pp\. (\d+)\D(\d+)', tp.get_text()) if tp else []
    lede = sec.select_one('p.lede')
    if lede is None:
        lede = soup.new_tag('p', attrs={'class': 'lede'}); sec.h2.insert_after(lede)
    lede.clear()
    lede.append(BeautifulSoup(' '.join('Exercise&nbsp;%s starts on <b>page&nbsp;%s</b> (pp.&nbsp;%s&ndash;%s).' % (k, a, a, b) for k, a, b in pg)
                              + ' Consolidate with the questions below, then move on to the extension decks.', 'html.parser'))
    if tp: tp.decompose()

def exit_slide(sec, soup):
    w = sec.select_one('.exit-wrap')
    key = w.select_one('.note-key')
    if key is None:   # already the V1 exit (Directed Numbers AL, Geometry, Measurement)
        return
    kt = ''.join(str(c) for c in key.contents)
    kt = re.sub(r'^\s*Key:\s*', '', kt)
    nxt = ''
    mm = re.search(r'\s*Next:(.*)$', kt, re.S)
    if mm:
        nxt, kt = mm.group(1).strip(), kt[:mm.start()]
    kt = re.sub(r'(?:(?<=^)|(?<=\s)|(?<=&nbsp;))(\d)\)\s*', r'<b>\1.</b> ', kt.strip())
    h2 = w.find('h2'); h2.clear(); h2.append(BeautifulSoup('&#127919; Before you go', 'html.parser'))
    eb = soup.new_tag('div', attrs={'class': 'eyebrow'}); eb.string = 'Exit ticket'; h2.insert_before(eb)
    key.replace_with(BeautifulSoup(
        '<div style="margin-top:10px"><button class="reveal-btn" data-ans>Show key</button>'
        '<div class="a" style="text-align:left;display:none">%s</div></div>%s'
        % (kt, ('<p class="start-hint">Next: %s</p>' % nxt) if nxt else ''), 'html.parser'))

files = sorted(glob.glob(os.path.join(SRC, '*.html')),
               key=lambda f: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', os.path.basename(f))])
for f in files:
    mm = re.search(r'(?:Lesson|Above Level) (\d+)', os.path.basename(f))
    print(convert(f, int(mm.group(1))))
