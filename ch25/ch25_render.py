# "책 표를 글자 그대로" 방식의 작은 표 그리기 (표준 라이브러리, 가상 표)
import html
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

NAMES = {"RP": "계획 인출", "RV": "종신연금"}           # 기호 -> 쉬운 이름
TABLE = {
    "head": ['<span class="nchip">RP</span> 대비', "표본 가", "판정"],
    "rows": [['<span class="nchip">RV</span>', "+3.70%p [3.69, 3.71]",
              "<b>낫다</b>"],
             ['종신연금(<span class="nchip">RV</span>)', "값 없음", "—"]],
    "cls": [[None, None, "pos"], [None, None, None]],
}
CHIP = re.compile(r'(\()?<span class="nchip">([^<]+)</span>(\))?')


def named(cell):
    def swap(m):
        opened, code, closed = m.group(1), m.group(2), m.group(3)
        if opened and closed:          # 이름 옆에 기호를 이미 적은 칸은 그대로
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
            if kind:                   # 판정 칸: 글자는 두고 모양만 바꾼다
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
print("숫자 글자가 그대로인가:", "예" if same else "아니오")
