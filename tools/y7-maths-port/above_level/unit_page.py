#!/usr/bin/env python3
"""Unit-page sections for the above-level program (Year 7 Maths).

  python3 unit_page.py SITE_ROOT whole-numbers number-patterns statistics ...

For each unit page: the above-level workbook card goes into the Workbook section
(renamed "Workbooks"), above the lesson slides, so it is not missed at the bottom of
the page; the old "Above-level workbook" section is removed. Safe to run twice.

Also used as a module by the unit scripts: above_level_section(cards, intro) builds
the "Above level" deck grid, workbook_card(href, title, desc) one feature card,
plans_section(...) the "Unit plans" section.
"""
import os, re, sys

WB_SUB = ('The student workbook has every lesson, with working space for each question. '
          'The above-level workbook has every above-level lesson, with fluency, problem-solving and reasoning questions.')


def workbook_card(href, title, desc):
    return ('  <a class="deck-card feature" href="%s">\n    <div class="fi">&#128210;</div>\n    <div class="fbody">\n'
            '      <div class="dc-title">%s</div>\n      <div class="dc-desc">%s</div>\n    </div>\n'
            '    <div class="dc-kind">PDF</div>\n  </a>\n') % (href, title, desc)


def plan_card(href, title, desc):
    return ('  <a class="deck-card feature" href="%s">\n    <div class="fi">&#128197;</div>\n    <div class="fbody">\n'
            '      <div class="dc-title">%s</div>\n      <div class="dc-desc">%s</div>\n    </div>\n'
            '    <div class="go">Open &rarr;</div>\n  </a>\n') % (href, title, desc)


def plans_section(sub, cards):
    return ('<h2 class="section-head">Unit plans</h2>\n<p class="section-sub">%s</p>\n\n<div class="deck-grid">\n\n%s</div>\n\n'
            % (sub, '\n'.join(cards)))


def deck_card(href, code, title, desc):
    return ('  <a class="deck-card" href="%s">\n    <div class="dc-num">%s</div>\n    <div class="dc-title">%s</div>\n'
            '    <div class="dc-desc">%s</div>\n  </a>\n') % (href, code, title, desc)


def above_level_section(cards, intro):
    return ('<h2 class="section-head">Above level</h2>\n<p class="section-sub">%s</p>\n\n<div class="deck-grid">\n\n%s\n</div>\n\n'
            % (intro, '\n'.join(cards)))


def merge_workbooks(s):
    """move the above-level workbook card(s) up into the Workbook section"""
    m = re.search(r'<h2 class="section-head">Above-level workbook</h2>.*?<div class="deck-grid">\n(.*?)</div>\s*(?=<h2|<footer)', s, re.S)
    if not m:
        return s
    cards = re.findall(r'(  <a class="deck-card feature".*?</a>\n)', m.group(1), re.S)
    # the workbook card is on the unit page: href ../booklet/... stays valid
    s = s[:m.start()] + s[m.end():]
    w = re.search(r'<h2 class="section-head">Workbooks?</h2>\s*<p class="section-sub">.*?</p>\s*<div class="deck-grid">\n(.*?)</div>\n(?=\s*<h2)', s, re.S)
    assert w, 'no Workbook section'
    body = w.group(1).rstrip('\n') + '\n\n' + '\n'.join(c for c in cards if c.split('href="')[1].split('"')[0] not in w.group(1))
    s = s[:w.start()] + ('<h2 class="section-head">Workbooks</h2>\n<p class="section-sub">%s</p>\n\n<div class="deck-grid">\n%s</div>\n'
                         % (WB_SUB, body)) + s[w.end():]
    return s


if __name__ == '__main__':
    root = sys.argv[1]
    for unit in sys.argv[2:]:
        p = os.path.join(root, 'year7-mathematics', unit, 'index.html')
        s = open(p, encoding='utf-8').read()
        t = merge_workbooks(s)
        if t != s:
            open(p, 'w', encoding='utf-8', newline='\n').write(t)
        print(unit, 'changed' if t != s else 'unchanged')
