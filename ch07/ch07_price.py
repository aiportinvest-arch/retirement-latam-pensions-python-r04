"""종신연금 값을 매기는 식을 표준 라이브러리로 다시 쓴다(가상 입력)."""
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
    """t 년 차에 살아 있는 사람에게 해마다 1 을 선불로 주는 현가."""
    if S[t] <= 0:
        return 1.0
    return sum(S[k] / S[t] * (1 + r) ** -(k - t) for k in range(t, len(S)))


def yearly(r: float, load: float = 0.05, s: float = 1.0) -> tuple:
    q = [min(1.0, v * s) for v in toy_qx()]
    q[MAX_AGE] = 1.0
    price = adue(survival(q, 65), 0, r) * (1 + load)
    return price, 1 / price


if __name__ == "__main__":
    print("기준: r=3%, 부가 5%, s=1.00")
    print(f"{'바꾼 가정':14} {'값(a)':>7} {'연 지급':>8}")
    cases = [("기본", {}), ("r=2%", {"r": 0.02}), ("r=4%", {"r": 0.04}),
             ("부가 0%", {"load": 0.0}), ("부가 10%", {"load": 0.10}),
             ("s=0.85", {"s": 0.85}), ("s=0.70", {"s": 0.70})]
    for name, kw in cases:
        price, pay = yearly(**{"r": 0.03, **kw})
        print(f"{name:14} {price:7.3f} {pay * 100:7.3f}%")
    S = survival(toy_qx(), 65)
    print("나이별 계수 a_t (r=3%):",
          {65 + t: round(adue(S, t, 0.03), 2) for t in (0, 10, 20, 30)})
    fair = adue(S, 0, 0.03)
    print("MW 0.90 의 가격 = 공정 계수/0.90 =", round(fair / 0.90, 3))
