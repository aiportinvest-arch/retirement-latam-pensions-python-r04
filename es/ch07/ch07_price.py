"""Reescribe con la biblioteca estándar la fórmula del precio de la
renta vitalicia (entradas inventadas)."""
import math

MAX_AGE = 110


def toy_qx() -> list:
    q = [min(1.0, 0.01 * math.exp(0.095 * (x - 65))) for x in range(111)]
    q[MAX_AGE] = 1.0
    return q


def survival(q: list, age0: int) -> list:
    out = [1.0]
    for x in range(age0, MAX_AGE + 1):
        out.append(out[-1] * (1 - q[x]))
    return out


def adue(S: list, t: int, r: float) -> float:
    """Valor presente de pagar 1 por año, por adelantado, a quien está
    vivo en el año t."""
    if S[t] <= 0:
        return 1.0
    return sum(S[k] / S[t] * (1 + r) ** -(k - t)
               for k in range(t, len(S)))


def yearly(r: float, load: float = 0.05, s: float = 1.0) -> tuple:
    q = [min(1.0, v * s) for v in toy_qx()]
    q[MAX_AGE] = 1.0
    price = adue(survival(q, 65), 0, r) * (1 + load)
    return price, 1 / price


if __name__ == "__main__":
    print("base: r=3%, recargo 5%, s=1.00")
    print(f"{'supuesto':14} {'precio':>7} {'pago anual':>10}")
    cases = [("base", {}), ("r=2%", {"r": 0.02}), ("r=4%", {"r": 0.04}),
             ("recargo 0%", {"load": 0.0}),
             ("recargo 10%", {"load": 0.10}),
             ("s=0.85", {"s": 0.85}), ("s=0.70", {"s": 0.70})]
    for name, kw in cases:
        price, pay = yearly(**{"r": 0.03, **kw})
        print(f"{name:14} {price:7.3f} {pay * 100:9.3f}%")
    S = survival(toy_qx(), 65)
    print("factor por edad a_t (r=3%):")
    print({65 + t: round(adue(S, t, 0.03), 2) for t in (0, 10, 20, 30)})
    fair = adue(S, 0, 0.03)
    print("precio con MW 0.90 = factor justo/0.90 =",
          round(fair / 0.90, 3))
