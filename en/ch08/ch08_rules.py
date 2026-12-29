"""Five withdrawal rules rewritten on one made-up return path."""
import math

Y = 46                       # ages 65 through 110
R_TECH = 0.03


def survival() -> list:
    S = [1.0]
    for x in range(65, 111):
        q = 1.0 if x == 110 else min(1.0, 0.01 * math.exp(0.095 * (x - 65)))
        S.append(S[-1] * (1 - q))
    return S


def adue(S: list, t: int, r: float) -> float:
    if S[t] <= 0:
        return 1.0
    return sum(S[k] / S[t] * (1 + r) ** -(k - t) for k in range(t, len(S)))


def toy_returns() -> list:
    """Made-up real gross returns: bad first years, then about 3%."""
    g = [0.90, 0.95, 1.00]
    g += [1.03 + 0.04 * math.sin(t) for t in range(3, Y)]
    return g


def run(rule: str, S: list, g: list, price: float, w0: float = 0.04) -> tuple:
    part = {"RV": 1.0, "MIX": 0.5}.get(rule, 0.0)
    W, out, broke = 1.0 - part, [], None
    for t in range(Y):
        ask = (W / adue(S, t, R_TECH) if rule in ("RP", "MIX")
               else w0 if rule == "W2" else 0.0)
        paid = min(ask, max(W, 0.0))
        if broke is None and paid < ask - 1e-12:
            broke = 65 + t
        out.append(paid + (part / price if part else 0.0))
        W = (W - paid) * g[t]
    return out, broke, W


S, g = survival(), toy_returns()
price = adue(S, 0, R_TECH) * 1.05
print(f"annuity price {price:.3f}, yearly payment {100 / price:.2f}%")
print(f"{'rule':5} {'age65':>6} {'age75':>6} {'age85':>6} {'age95':>6}"
      " ran out")
for rule in ("RP", "RV", "MIX", "W2", "LUMP"):
    if rule == "LUMP":       # 95.5% as W2 (60/40), 4.5% as RP
        a, broke, _ = run("W2", S, [x + 0.01 for x in g], price)
        b, _, _ = run("RP", S, g, price)
        c = [0.955 * x + 0.045 * y for x, y in zip(a, b)]
    else:
        c, broke, _ = run(rule, S, g, price)
    cells = " ".join(f"{c[a - 65] * 100:5.2f}%" for a in (65, 75, 85, 95))
    print(f"{rule:5} {cells} {broke if broke else '-'}")
