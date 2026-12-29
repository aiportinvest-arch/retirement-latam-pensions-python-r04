"""인출 규칙 다섯 가지를 가상 수익 경로 하나 위에서 다시 쓴다."""
import math

Y = 46                       # 65세부터 110세까지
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
    """처음 몇 해가 나쁘고 그 뒤 3% 대인 가상 실질 총수익."""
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
print(f"종신연금 값 {price:.3f}, 연 지급 {100 / price:.2f}%")
print(f"{'규칙':5} {'65세':>6} {'75세':>6} {'85세':>6} {'95세':>6} 고갈")
for rule in ("RP", "RV", "MIX", "W2", "LUMP"):
    if rule == "LUMP":       # 95.5% 는 W2 방식(60/40), 4.5% 는 RP
        a, broke, _ = run("W2", S, [x + 0.01 for x in g], price)
        b, _, _ = run("RP", S, g, price)
        c = [0.955 * x + 0.045 * y for x, y in zip(a, b)]
    else:
        c, broke, _ = run(rule, S, g, price)
    cells = " ".join(f"{c[a - 65] * 100:5.2f}%" for a in (65, 75, 85, 95))
    print(f"{rule:5} {cells} {broke if broke else '-'}")
