"""Made-up inputs: balance at 65, age-based path vs a fixed 60%."""
import math
import random

FUND = {"B": 0.55, "C": 0.38, "D": 0.20}


def default_equity(age):
    return FUND["B"] if age <= 35 else FUND["C"] if age <= 55 else FUND["D"]


def balances(equity_of_age, n=3000, seed=11):
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        B = 0.0
        for age in range(25, 65):
            stock = math.exp(rng.gauss(0.050, 0.17)) - 1    # made-up stock
            bond = math.exp(rng.gauss(0.022, 0.07)) - 1     # made-up bond
            e = equity_of_age(age)
            B = (B + 1.0) * (1 + e * stock + (1 - e) * bond)
        out.append(B)
    return sorted(out)


def pct(xs, q):
    return xs[int(q * (len(xs) - 1))]


A = balances(default_equity)
F = balances(lambda a: 0.60)
print("balance at 65 (1 saved a year, made-up market)")
print(f"{'':8s}{'p10':>7s}{'p50':>8s}{'p90':>8s}")
for name, x in (("default", A), ("fixed60", F)):
    print(f"{name:8s}{pct(x, .1):7.1f}{pct(x, .5):8.1f}{pct(x, .9):8.1f}")
print("p50 difference %.0f%%" % ((pct(A, .5) / pct(F, .5) - 1) * 100))
print("p90-p10 width: default %.0f, fixed60 %.0f" % (
    pct(A, .9) - pct(A, .1), pct(F, .9) - pct(F, .1)))
avg = sum(default_equity(a) for a in range(25, 65)) / 40
print("average equity share while saving %.1f%%" % (avg * 100))
