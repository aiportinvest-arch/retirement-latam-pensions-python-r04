"""1장 (a) 나라 설정을 표준 라이브러리로 다시 쓰기. 입력은 책 표의 값."""

COUNTRIES = {
    "cl": ("칠레", "2004-08", "2026-07", 0.030, 20260930),
    "mx": ("멕시코", "2001-08", "2026-08", 0.020, 20260929),
    "pe": ("페루", "2005-06", "2026-08", 0.030, 20261001),
    "co": ("콜롬비아", "2003-02", "2026-07", 0.030, 20261002),
}
CL_FUND = {"A": 0.75, "B": 0.55, "C": 0.38, "D": 0.20, "E": 0.05}


def months(a: str, b: str) -> int:
    ya, ma = int(a[:4]), int(a[5:])
    yb, mb = int(b[:4]), int(b[5:])
    return (yb - ya) * 12 + (mb - ma) + 1


def cl_default(age: int) -> str:
    return "B" if age <= 35 else ("C" if age <= 55 else "D")


def weights(e: float) -> list:
    return [e / 2, e / 2, 1 - e, 0.0]   # 미국·현지 주식, 현지 채권, 현금


if __name__ == "__main__":
    for code, (name, a, b, d, seed) in COUNTRIES.items():
        n = months(a, b)
        print(f"{code} {name:<5} {a}~{b} {n}개월 {n / 12:4.1f}년 "
              f"배당 {d:.1%} 시드 {seed}")
    for age in (25, 40, 60):
        f = cl_default(age)
        e = CL_FUND[f]
        w = [round(x, 3) for x in weights(e)]
        print(f"칠레 {age}세: 펀드 {f}, 주식 {e:.0%}, 비중 {w}")
