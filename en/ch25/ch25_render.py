# Draw a small table keeping the book text as is (made-up table)
import html
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

NAMES = {"RP": "Programmed withdrawal",     # code -> plain name
         "RV": "Life annuity"}
TABLE = {
    "head": ['<span class="nchip">RP</span> vs', "Sample A", "Verdict"],
    "rows": [['<span class="nchip">RV</span>', "+3.70 pp [3.69, 3.71]",
              "<b>better</b>"],
             ['Life annuity (<span class="nchip">RV</span>)', "no value", "—"]],
    "cls": [[None, None, "pos"], [None, None, None]],
}
CHIP = re.compile(r'(\()?<span class="nchip">([^<]+)</span>(\))?')


def named(cell):
    def swap(m):
        opened, code, closed = m.group(1), m.group(2), m.group(3)
        if opened and closed:          # name already written: keep
            return m.group(0)
        if code not in NAMES:
            return m.group(0)
        return f"{opened or ''}{NAMES[code]} <small>{code}</small>{closed or ''}"
    return CHIP.sub(swap, cell)


def render(t):
    out = []
    for i, row in enumerate(t["rows"]):
        cells = []
        for j, text in enumerate(row):
            kind = t["cls"][i][j]
            if kind:                   # verdict cell: style only
                word = re.sub(r"</?b>", "", text)
                cells.append(f'<span class="badge {kind}">{word}</span>')
            else:
                cells.append(named(text))
        out.append(cells)
    return out


def shown(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


before = [[shown(c) for c in r] for r in TABLE["rows"]]
after = [[shown(c) for c in r] for r in render(TABLE)]
for b, a in zip(before, after):
    print(" | ".join(b))
    print("  ->", " | ".join(a))
digits = re.compile(r"[\d.]+")
same = all(digits.findall(b[1]) == digits.findall(a[1])
           for b, a in zip(before, after))
print("Number text unchanged:", "yes" if same else "no")
