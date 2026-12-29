"""사망률표에서 생존 확률을 만드는 식을 표준 라이브러리로 다시 쓴다.

입력은 가상의 곰페르츠 꼴 사망률이다. 실제 나라의 표가 아니다.
"""
import math

MAX_AGE = 110


def toy_qx(a: float = 0.0100, b: float = 0.095) -> list:
    """65세 사망률이 a, 나이마다 b 비율로 커지는 가상 표."""
    q = [min(1.0, a * math.exp(b * (x - 65))) for x in range(MAX_AGE + 1)]
    q[MAX_AGE] = 1.0
    return q


def survival(q: list, age0: int) -> list:
    """S[t] = age0 세에 살아 있던 사람이 t 년 뒤 연초에 살아 있을 확률."""
    out = [1.0]
    for x in range(age0, MAX_AGE + 1):
        out.append(out[-1] * (1 - q[x]))
    return out


def scaled(q: list, s: float) -> list:
    out = [min(v * s, 1.0) for v in q]
    out[MAX_AGE] = 1.0
    return out


def life_years(S: list) -> float:
    """앞으로 더 사는 해의 기댓값(연초 생존을 더한 값, 올해 제외)."""
    return sum(S[1:])


def annuity(S: list, r: float) -> float:
    return sum(p * (1 + r) ** -k for k, p in enumerate(S))


if __name__ == "__main__":
    base = toy_qx()
    print("가상 사망률: 65세", base[65], " 85세", round(base[85], 4))
    print(f"{'s':>5} {'기대여생':>8} {'S(85)':>7} {'S(95)':>7} {'계수':>7}")
    for s in (1.00, 0.85, 0.70):
        S = survival(scaled(base, s), 65)
        print(f"{s:5.2f} {life_years(S):8.2f} {S[20]:7.3f} {S[30]:7.3f}"
              f" {annuity(S, 0.03):7.3f}")
    S = survival(base, 65)
    print("S 의 길이", len(S), " 마지막 값", S[-1])
    print("곱으로 확인: S(2) =", round((1 - base[65]) * (1 - base[66]), 8),
          "=", round(S[2], 8))
