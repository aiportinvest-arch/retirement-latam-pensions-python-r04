"""Ch. 1 (a) Country settings rewritten with the standard library.
Inputs are the values in the book's tables."""

COUNTRIES = {
    "cl": ("Chile", "2004-08", "2026-07", 0.030, 20260930),
    "mx": ("Mexico", "2001-08", "2026-08", 0.020, 20260929),
    "pe": ("Peru", "2005-06", "2026-08", 0.030, 20261001),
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
    return [e / 2, e / 2, 1 - e, 0.0]   # US, local equity; bond; cash


if __name__ == "__main__":
    for code, (name, a, b, d, seed) in COUNTRIES.items():
        n = months(a, b)
        print(f"{code} {name:<8} {a}~{b} {n} months {n / 12:4.1f} yr "
              f"div {d:.1%} seed {seed}")
    for age in (25, 40, 60):
        f = cl_default(age)
        e = CL_FUND[f]
        w = [round(x, 3) for x in weights(e)]
        print(f"Chile age {age}: fund {f}, equity {e:.0%}, weights {w}")
