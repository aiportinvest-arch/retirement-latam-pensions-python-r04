# 상위 10% 경로만 골라 판정을 다시 하는 순서 (표준 라이브러리, 가상 입력)
import math
import random
import statistics

rng = random.Random(7)
N, K, T95 = 2000, 20, 2.093          # 경로 수, 묶음 수, t(19) 97.5%


def one_path():
    infl = [math.exp(rng.gauss(0.04, 0.03)) for _ in range(10)]
    cum = math.prod(infl)            # 은퇴 첫 10년 누적 물가
    hot = max(0.0, cum - 1.6)
    ret = rng.gauss(0.0, 0.15)
    a = 0.060 * (1 + rng.gauss(0, 0.02))           # 고정형 규칙의 소득
    b = 0.052 * math.exp(ret - 0.10 * hot)         # 잔고형 규칙의 소득
    return cum, a, b


paths = [one_path() for _ in range(N)]
cut = sorted(p[0] for p in paths)[int(0.9 * N)]
stress = [p for p in paths if p[0] >= cut]


def ce(xs, g=3.12):
    u = sum(x ** (1 - g) for x in xs) / len(xs)
    return u ** (1 / (1 - g))


def interval(rows):
    size = len(rows) // K
    d = []
    for i in range(K):
        part = rows[i * size:(i + 1) * size]
        d.append(ce([p[1] for p in part]) - ce([p[2] for p in part]))
    m = statistics.mean(d)
    h = T95 * statistics.stdev(d) / math.sqrt(K)
    return m - h, m + h


def word(lo, hi):
    return "낫다" if lo > 0 else ("나쁘다" if hi < 0 else "구분 안 됨")


print(f"누적 물가 상위 10% 문턱 {cut:.3f}, 고른 경로 {len(stress)}개")
for name, rows in (("모든 경로", paths), ("물가 상위", stress)):
    lo, hi = interval(rows)
    print(f"{name}: 구간 {lo:+.5f} ~ {hi:+.5f} -> {word(lo, hi)}")
