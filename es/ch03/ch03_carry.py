"""Cap. 3 (a) Arrastrar los meses vacíos y encadenar la inflación,
reescrito. Las entradas son inventadas."""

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
    mark = "  (arrastrado)" if m in missing else ""
    print(m, full[m], mark)
print("meses arrastrados", len(missing), ":", ", ".join(missing))
print("muestra sin ellos", len(drop_carried(full, missing)), "/",
      len(full))
print("IPC encadenado (índice 120.0 inventado, luego 0.3, -0.1, 0.5%):",
      chain(120.0, [0.3, -0.1, 0.5]))
