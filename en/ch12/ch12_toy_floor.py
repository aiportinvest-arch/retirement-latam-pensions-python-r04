"""Made-up inputs: a public floor can flip the order of two rules."""
import math
import random


def survival(top=110):
    s, out = 1.0, [1.0]
    for age in range(65, top + 1):
        q = 1.0 if age == top else min(0.009 * math.exp(0.095 * (age - 65)), 1)
        s *= 1 - q
        out.append(s)
    return out[:-1]


def paths(rule, r, n=800, seed=3):
    S = survival()
    a = [sum(S[k] / S[t] * (1 + r) ** -(k - t) for k in range(t, len(S)))
         for t in range(len(S))]
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        W, c = 1.0, []
        for t in range(len(S)):
            want = W / a[t] if rule == "RP" else 0.04
            paid = min(want, max(W, 0.0))
            W = (W - paid) * math.exp(rng.gauss(0.035, 0.08))
            c.append(paid)
        out.append(c)
    return out, S


def ce(ps, S, pub, g=3.12, alpha=2 / 3, floor=0.03):
    ws, num, den = sum(S), 0.0, 0.0
    for c in ps:
        x = [v + pub for v in c]
        u = sum(max(v, 0.004) ** (1 - g) * s for v, s in zip(x, S)) / ws
        w = alpha if any(v < floor for v in x) else 1 - alpha
        num += w * u
        den += w
    return (num / den) ** (1 / (1 - g))


rp, S = paths("RP", 0.046)
w4, _ = paths("W2", 0.046)
print("made-up market, technical rate 4.6%")
print(f"{'public floor':>12s} {'CE RP%':>7s} {'CE 4%':>7s}  4% - RP")
for pub in (0.0, 0.005, 0.01, 0.02, 0.03):
    x, y = ce(rp, S, pub), ce(w4, S, pub)
    print(f"{pub * 100:11.1f}% {x * 100:7.2f} {y * 100:7.2f} "
          f"{(y - x) * 100:+8.2f}")
short = sum(any(v < 0.03 for v in c) for c in rp) / len(rp)
print(f"programmed-withdrawal paths under 3% without a floor: "
      f"{short:.0%}")
