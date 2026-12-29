"""확실성 등가, 최소선 확률, 부족분을 표준 라이브러리로 다시 쓴다(가상 입력)."""
GAMMA, ALPHA, FLOOR, C_REF = 3.12, 2 / 3, 0.030, 0.04
S = [1.0, 0.9, 0.7, 0.4]                 # 가상의 4년 생존 확률
PATHS = {"A 평평": [[0.05] * 4, [0.05] * 4],
         "B 들쭉": [[0.07, 0.07, 0.07, 0.07], [0.06, 0.04, 0.025, 0.02]],
         "C 바닥": [[0.08] * 4, [0.05, 0.02, 0.001, 0.0]]}


def ce(C: list, gamma: float = GAMMA) -> float:
    num = den = 0.0
    for c in C:
        u = [max(x, 0.1 * C_REF) ** (1 - gamma) / (1 - gamma) for x in c]
        per = sum(a * s for a, s in zip(u, S)) / sum(S)
        w = ALPHA if any(x < FLOOR - 1e-12 for x in c) else 1 - ALPHA
        num, den = num + w * per, den + w
    return ((1 - gamma) * num / den) ** (1 / (1 - gamma))


def p_min(C: list) -> float:
    """살아 있는 동안 한 번도 최소선 밑으로 안 내려갈 확률의 평균."""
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


print(f"{'규칙':6} {'평균':>6} {'CE':>6} {'p_min':>6} {'부족분':>7}")
for name, C in PATHS.items():
    mean = sum(sum(c) for c in C) / (len(C) * 4)
    print(f"{name:6} {mean * 100:5.2f}% {ce(C) * 100:5.2f}%"
          f" {p_min(C) * 100:5.1f}% {shortfall(C) * 100:6.3f}%")
print("가중 2/3 대신 1/2 로 두면 B 의 CE:", end=" ")
ALPHA = 0.5
print(f"{ce(PATHS['B 들쭉']) * 100:.2f}%")
