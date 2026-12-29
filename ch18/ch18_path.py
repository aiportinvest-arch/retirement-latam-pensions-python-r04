"""기본 경로와 60/40 의 적립을 손으로 계산한다(수익률은 가상)."""
R_EQ, R_BOND, R_CASH = 0.06, 0.02, 0.00      # 가상 실질 수익률


def default_equity(age, scale=1.0):
    if age >= 65:
        return None                          # 단기 금융 펀드
    return (0.10 if age >= 60 else 0.45) * scale


def yearly_return(e):
    if e is None:
        return R_CASH
    return e * R_EQ + (1 - e) * R_BOND


def accumulate(path):
    b = 0.0
    for age in range(25, 65):
        b = (b + 1.0) * (1 + yearly_return(path(age)))
    return b


six = accumulate(lambda a: 0.60)
full = accumulate(default_equity)
short = accumulate(lambda a: default_equity(a, 0.75))
print("65세 잔고(연 적립액의 배수)")
print(f"  60/40 고정       {six:7.1f}")
print(f"  기본 경로        {full:7.1f}  ({full / six - 1:+.1%})")
print(f"  한도의 75%       {short:7.1f}  ({short / six - 1:+.1%})")
print("\n나이  기본 경로 주식  60/40")
for age in (25, 45, 59, 60, 64, 65):
    e = default_equity(age)
    text = "현금" if e is None else f"{e:.0%}"
    print(f"{age:>3}  {text:>12}  {0.6:>5.0%}")
