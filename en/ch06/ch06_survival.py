"""The formula that turns a mortality table into survival
probabilities, rewritten with the standard library.

The input is a made-up Gompertz-type table, not any country's.
"""
import math

MAX_AGE = 110


def toy_qx(a: float = 0.0100, b: float = 0.095) -> list:
    """Made-up table: rate a at 65, growing at rate b per year."""
    q = [min(1.0, a * math.exp(b * (x - 65))) for x in range(MAX_AGE + 1)]
    q[MAX_AGE] = 1.0
    return q


def survival(q: list, age0: int) -> list:
    """S[t] = chance that someone alive at age0 is alive at the
    start of year t."""
    out = [1.0]
    for x in range(age0, MAX_AGE + 1):
        out.append(out[-1] * (1 - q[x]))
    return out


def scaled(q: list, s: float) -> list:
    out = [min(v * s, 1.0) for v in q]
    out[MAX_AGE] = 1.0
    return out


def life_years(S: list) -> float:
    """Expected further years (sum of start-of-year survival,
    this year excluded)."""
    return sum(S[1:])


def annuity(S: list, r: float) -> float:
    return sum(p * (1 + r) ** -k for k, p in enumerate(S))


if __name__ == "__main__":
    base = toy_qx()
    print("made-up mortality: age 65", base[65],
          " age 85", round(base[85], 4))
    print(f"{'s':>5} {'life exp':>8} {'S(85)':>7} {'S(95)':>7}"
          f" {'factor':>7}")
    for s in (1.00, 0.85, 0.70):
        S = survival(scaled(base, s), 65)
        print(f"{s:5.2f} {life_years(S):8.2f} {S[20]:7.3f} {S[30]:7.3f}"
              f" {annuity(S, 0.03):7.3f}")
    S = survival(base, 65)
    print("length of S", len(S), " last value", S[-1])
    print("product check: S(2) =", round((1 - base[65]) * (1 - base[66]), 8),
          "=", round(S[2], 8))
