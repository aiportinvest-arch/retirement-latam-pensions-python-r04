"""Datos ficticios: de rendimientos distintos a saldos a 40 años."""
N = 40


def fv(r):
    return (1 + r) * ((1 + r) ** N - 1) / r if abs(r) > 1e-12 else float(N)


def pct(v, q):                       # percentil lineal, como numpy
    k = (len(v) - 1) * q / 100
    lo = int(k)
    hi = min(lo + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (k - lo)


def spread(vals_pct):
    v = sorted(x / 100 for x in vals_pct)
    r = pct(v, 50)
    out = {}
    for name, dr in (("max-min", v[-1] - v[0]),
                     ("p75-p25", pct(v, 75) - pct(v, 25))):
        out[name] = (dr, fv(r + dr / 2) / fv(r - dr / 2) - 1)
    return r, out


SAMPLES = {"juntas (5 ficticias)": [4.0, 4.1, 4.2, 4.3, 4.4],
           "una atípica (ficticia)": [4.0, 4.1, 4.2, 4.3, 5.9],
           "dispersas (10 ficticias)": [2.2 + 0.25 * i for i in range(10)]}
for name, vals in SAMPLES.items():
    r, out = spread(vals)
    print(f"{name}: mediana {r:.2%}")
    for k, (dr, ch) in out.items():
        print(f"   {k}: dr {dr * 100:.2f} pts -> saldo {ch:+.1%}")
dr = 0.01
print("Efecto de 1 punto de diferencia según la mediana")
for r in (0.0, 0.02, 0.04, 0.06):
    print(f"   r {r:.0%}: {fv(r + dr / 2) / fv(r - dr / 2) - 1:+.1%}")
