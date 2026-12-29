"""Ch. 3 (a) Carrying empty months forward and chaining a price
index, rewritten. The inputs are made up."""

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
    mark = "  (carried)" if m in missing else ""
    print(m, full[m], mark)
print("carried months", len(missing), "-", ", ".join(missing))
print("sample length without them",
      len(drop_carried(full, missing)), "/", len(full))
print("chained index (made-up 120.0, then 0.3, -0.1, 0.5%):",
      chain(120.0, [0.3, -0.1, 0.5]))
