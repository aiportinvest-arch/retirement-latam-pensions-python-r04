# Rehacer el veredicto solo con el 10% superior (datos ficticios)
import math
import random
import statistics

rng = random.Random(7)
N, K, T95 = 2000, 20, 2.093          # trayectorias, lotes, t(19)


def one_path():
    infl = [math.exp(rng.gauss(0.04, 0.03)) for _ in range(10)]
    cum = math.prod(infl)            # precios, primeros 10 años
    hot = max(0.0, cum - 1.6)
    ret = rng.gauss(0.0, 0.15)
    a = 0.060 * (1 + rng.gauss(0, 0.02))           # ingreso de la regla fija
    b = 0.052 * math.exp(ret - 0.10 * hot)         # ingreso ligado al saldo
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
    if lo > 0:
        return "mejor"
    return "peor" if hi < 0 else "no se distingue"


print(f"Umbral del 10% de inflación {cut:.3f}, "
      f"trayectorias elegidas {len(stress)}")
for name, rows in (("Todas", paths), ("Inflación alta", stress)):
    lo, hi = interval(rows)
    print(f"{name}: {lo:+.5f} ~ {hi:+.5f} -> {word(lo, hi)}")
