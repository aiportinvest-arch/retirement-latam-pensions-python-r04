"""CE, chance of keeping the minimum and shortfall, rewritten with
the standard library (made-up inputs)."""
GAMMA, ALPHA, FLOOR, C_REF = 3.12, 2 / 3, 0.030, 0.04
S = [1.0, 0.9, 0.7, 0.4]                 # made-up 4-year survival
PATHS = {"A flat": [[0.05] * 4, [0.05] * 4],
         "B bumpy": [[0.07, 0.07, 0.07, 0.07], [0.06, 0.04, 0.025, 0.02]],
         "C empty": [[0.08] * 4, [0.05, 0.02, 0.001, 0.0]]}


def ce(C: list, gamma: float = GAMMA) -> float:
    num = den = 0.0
    for c in C:
        u = [max(x, 0.1 * C_REF) ** (1 - gamma) / (1 - gamma) for x in c]
        per = sum(a * s for a, s in zip(u, S)) / sum(S)
        w = ALPHA if any(x < FLOOR - 1e-12 for x in c) else 1 - ALPHA
        num, den = num + w * per, den + w
    return ((1 - gamma) * num / den) ** (1 / (1 - gamma))


def p_min(C: list) -> float:
    """Mean chance of never falling below the minimum while alive."""
    Sd = S + [0.0]
    out = []
    for c in C:
        first = next((i for i, x in enumerate(c) if x < FLOOR - 1e-12),
                     len(c))
        out.append(1 - Sd[first])
    return sum(out) / len(out)


def shortfall(C: list) -> float:
    per = [sum(max(0.0, FLOOR - x) * s for x, s in zip(c, S)) / sum(S)
           for c in C]
    return sum(per) / len(per)


print(f"{'rule':7} {'mean':>6} {'CE':>6} {'p_min':>6} {'short':>7}")
for name, C in PATHS.items():
    mean = sum(sum(c) for c in C) / (len(C) * 4)
    print(f"{name:7} {mean * 100:5.2f}% {ce(C) * 100:5.2f}%"
          f" {p_min(C) * 100:5.1f}% {shortfall(C) * 100:6.3f}%")
print("CE of B with weight 1/2 instead of 2/3:", end=" ")
ALPHA = 0.5
print(f"{ce(PATHS['B bumpy']) * 100:.2f}%")
