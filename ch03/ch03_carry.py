"""3장 (a) 빈 달 이어 쓰기와 물가 잇기를 다시 쓰기. 입력은 가상이다."""

MONTHS = ["2030-%02d" % m for m in range(1, 9)]
RAW = {"2030-01": 6.0, "2030-02": 6.2, "2030-04": 5.9,
       "2030-07": 5.5, "2030-08": 5.6}


def carry(raw: dict, months: list) -> tuple:
    out, missing, last = {}, [], None
    for m in months:
        if m in raw:
            last = raw[m]
        else:
            missing.append(m)
        out[m] = last
    return out, missing


def drop_carried(values: dict, missing: list) -> dict:
    return {m: v for m, v in values.items() if m not in missing}


def chain(level: float, mom_pct: list) -> list:
    out = []
    for p in mom_pct:
        level *= 1 + p / 100
        out.append(round(level, 3))
    return out


full, missing = carry(RAW, MONTHS)
for m in MONTHS:
    mark = "  (이어 씀)" if m in missing else ""
    print(m, full[m], mark)
print("이어 쓴 달", len(missing), "개:", ", ".join(missing))
print("뺀 표본 길이", len(drop_carried(full, missing)), "/", len(full))
print("물가 잇기(가상 지수 120.0 뒤에 0.3, -0.1, 0.5%):",
      chain(120.0, [0.3, -0.1, 0.5]))
