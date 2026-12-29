"""판정기(묶음 평균 구간, verdict, combine, downgrade)를 다시 쓴다(가상 입력)."""
import math
import random

T19 = 2.093024               # t 분포 0.975, 자유도 19


def interval(diffs: list) -> tuple:
    k = len(diffs)
    m = sum(diffs) / k
    sd = math.sqrt(sum((d - m) ** 2 for d in diffs) / (k - 1))
    h = T19 * sd / math.sqrt(k)
    return m - h, m + h


def verdict(ci: tuple) -> str:
    if ci[0] > 0:
        return "better"
    return "worse" if ci[1] < 0 else "not distinguishable"


def combine(local: str, other: str) -> str:
    return local if local == other else "not distinguishable"


def downgrade(base: str, sens: list) -> str:
    flip = any(s != base for s in sens)
    return f"{base} (depends on assumption)" if flip else base


random.seed(1)
for name, shift in (("뚜렷한 이득", 0.004), ("아주 작은 이득", 0.0002),
                    ("뚜렷한 손해", -0.004)):
    diffs = [shift + random.gauss(0, 0.001) for _ in range(20)]
    lo, hi = interval(diffs)
    print(f"{name:9} [{lo * 100:+.3f}, {hi * 100:+.3f}]%p "
          f"{verdict((lo, hi))}")

print()
print(combine("better", "better"))
print(combine("better", "not distinguishable"))
print(combine("better", "worse"))
base = combine("worse", "worse")
print(downgrade(base, ["worse", "worse", "worse"]))
print(downgrade(base, ["worse", "not distinguishable"]))
