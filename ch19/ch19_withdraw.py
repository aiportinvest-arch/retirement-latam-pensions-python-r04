"""조기 인출의 값을 손계산한다(수익률은 가상, 40년 적립)."""


def growth(age):
    """그 나이의 가상 실질 수익률(기본 경로 모양)."""
    return 0.045 if age < 60 else 0.02


def balance(takes):
    b = 0.0
    for age in range(25, 65):
        b *= 1 - takes.get(age, 0.0)       # 인출은 적립 전에
        b = (b + 1.0) * (1 + growth(age))
    return b


def before(age):
    """age 시점 잔고(인출 직전)."""
    b = 0.0
    for a in range(25, age):
        b = (b + 1.0) * (1 + growth(a))
    return b


def future_share(age):
    """65세 잔고 가운데 age 시점 잔고에서 자란 몫."""
    grow = 1.0
    for a in range(age, 65):
        grow *= 1 + growth(a)
    return before(age) * grow / balance({})


print("인출 나이  잔고의 몫  10%  25%  50%")
for age in (30, 40, 50):
    share = future_share(age)
    row = [balance({age: f}) / balance({}) - 1 for f in (0.1, 0.25, 0.5)]
    print(f"{age:>6}  {share:10.1%}  " +
          "  ".join(f"{x:+.1%}" for x in row))
split = {50: 0.5 / 3, 51: 0.5 / 3, 52: 0.5 / 3}
print("50세 50%를 셋으로 나누면:",
      f"{balance(split) / balance({}) - 1:+.1%}")
