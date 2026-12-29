"""Cap. 1 (a) La configuración por país, reescrita con la biblioteca
estándar. Las entradas son los valores de la tabla del libro."""

COUNTRIES = {
    "cl": ("Chile", "2004-08", "2026-07", 0.030, 20260930),
    "mx": ("México", "2001-08", "2026-08", 0.020, 20260929),
    "pe": ("Perú", "2005-06", "2026-08", 0.030, 20261001),
    "co": ("Colombia", "2003-02", "2026-07", 0.030, 20261002),
}
CL_FUND = {"A": 0.75, "B": 0.55, "C": 0.38, "D": 0.20, "E": 0.05}


def months(a: str, b: str) -> int:
    ya, ma = int(a[:4]), int(a[5:])
    yb, mb = int(b[:4]), int(b[5:])
    return (yb - ya) * 12 + (mb - ma) + 1


def cl_default(age: int) -> str:
    return "B" if age <= 35 else ("C" if age <= 55 else "D")


def weights(e: float) -> list:
    # acciones de EE. UU. y locales, bonos locales, efectivo
    return [e / 2, e / 2, 1 - e, 0.0]


if __name__ == "__main__":
    for code, (name, a, b, d, seed) in COUNTRIES.items():
        n = months(a, b)
        print(f"{code} {name:<8} {a}~{b} {n} meses {n / 12:4.1f} años "
              f"dividendo {d:.1%} semilla {seed}")
    for age in (25, 40, 60):
        f = cl_default(age)
        e = CL_FUND[f]
        w = [round(x, 3) for x in weights(e)]
        print(f"Chile {age} años: fondo {f}, acciones {e:.0%}, pesos {w}")
