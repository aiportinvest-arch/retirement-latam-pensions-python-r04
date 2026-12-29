"""Made-up inputs: run sensitivity cells and rewrite the rule that
downgrades a verdict."""
import math
import random


def survival(age0=65, top=110):
    # made-up mortality: grows exponentially with age
    s, out = 1.0, [1.0]
    for age in range(age0, top + 1):
        q = 1.0 if age == top else min(0.008 * math.exp(0.10 * (age - 65)), 1)
        s *= 1 - q
        out.append(s)
    return out


def annuity(S, t, r):
    return sum(S[k] / S[t] * (1 + r) ** -(k - t) for k in range(t, len(S)))


def ce(paths, S, g=3.12):
    ws = sum(S[:-1])
    u = [sum(max(c, 0.004) ** (1 - g) * S[t] for t, c in enumerate(p)) / ws
         for p in paths]
    return (sum(u) / len(u)) ** (1 / (1 - g))


def cell(r, load, mu, seed=7):
    S = survival()
    Y = len(S) - 1
    a = [annuity(S, t, r) if S[t] > 0 else 1.0 for t in range(Y)]
    pay = 1 / (annuity(S, 0, r) * (1 + load))
    rng = random.Random(seed)
    rp = []
    for _ in range(600):
        W, path = 1.0, []
        for t in range(Y):
            c = W / a[t]
            path.append(c)
            W = (W - c) * math.exp(rng.gauss(mu, 0.07))
        rp.append(path)
    diff = ce([[pay] * Y], S) - ce(rp, S)
    return pay, diff, "better" if diff > 0 else "worse"


def downgrade(base, sens):
    flips = [s for s in sens if s != base]
    return base if not flips else base + " (depends on assumption)"


BASE = (0.028, 0.05, 0.03)
CELLS = {"base": BASE, "r-1%p": (0.018, 0.05, 0.03),
         "r+1%p": (0.038, 0.05, 0.03), "load 0": (0.028, 0.0, 0.03),
         "load 10": (0.028, 0.10, 0.03), "load 250": (0.028, 2.5, 0.03)}
res = {k: cell(*v) for k, v in CELLS.items()}
print(f"{'cell':9s} {'pay%':>6s} {'CE diff%p':>10s}  verdict (made-up)")
for k, (pay, d, v) in res.items():
    print(f"{k:9s} {pay * 100:6.2f} {d * 100:10.2f}  {v}")
base = res["base"][2]
for label, drop in (("without load 250", "load 250"), ("all cells", None)):
    sens = [v[2] for k, v in res.items() if k not in ("base", drop)]
    print(f"{label:17s} -> {downgrade(base, sens)}")
