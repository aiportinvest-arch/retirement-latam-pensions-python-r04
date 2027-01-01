# Dibujar una tabla copiando el texto del libro (tabla ficticia)
import html
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

NAMES = {"RP": "Retiro programado", "RV": "Renta vitalicia"}
TABLE = {
    "head": ['<span class="nchip">RP</span> frente a',
             "Muestra A", "Veredicto"],
    "rows": [['<span class="nchip">RV</span>', "+3.70%p [3.69, 3.71]",
              "<b>mejor</b>"],
             ['Renta vitalicia(<span class="nchip">RV</span>)',
              "sin dato", "—"]],
    "cls": [[None, None, "pos"], [None, None, None]],
}
CHIP = re.compile(r'(\()?<span class="nchip">([^<]+)</span>(\))?')


def named(cell):
    def swap(m):
        opened, code, closed = m.group(1), m.group(2), m.group(3)
        if opened and closed:          # ya trae nombre y código
            return m.group(0)
        if code not in NAMES:
            return m.group(0)
        left, right = opened or "", closed or ""
        return f"{left}{NAMES[code]} <small>{code}</small>{right}"
    return CHIP.sub(swap, cell)


def render(t):
    out = []
    for i, row in enumerate(t["rows"]):
        cells = []
        for j, text in enumerate(row):
            kind = t["cls"][i][j]
            if kind:                   # veredicto: mismo texto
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
print("¿Las cifras quedan iguales?:", "sí" if same else "no")
