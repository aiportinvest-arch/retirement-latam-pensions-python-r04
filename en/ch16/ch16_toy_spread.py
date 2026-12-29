"""Made-up returns: turn administrator gaps into 40-year balance gaps."""
N = 40


def fv(r):
    return (1 + r) * ((1 + r) ** N - 1) / r if abs(r) > 1e-12 else float(N)


def pct(v, q):                       # numpy default percentile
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


SAMPLES = {"tight (5, made up)": [4.0, 4.1, 4.2, 4.3, 4.4],
           "one outlier (made up)": [4.0, 4.1, 4.2, 4.3, 5.9],
           "wide (10, made up)": [2.2 + 0.25 * i for i in range(10)]}
for name, vals in SAMPLES.items():
    r, out = spread(vals)
    print(f"{name}: median {r:.2%}")
    for k, (dr, ch) in out.items():
        print(f"   {k}: dr {dr * 100:.2f} pts -> balance {ch:+.1%}")
dr = 0.01
print("Same 1-point gap: balance gap by median return")
for r in (0.0, 0.02, 0.04, 0.06):
    print(f"   r {r:.0%}: {fv(r + dr / 2) / fv(r - dr / 2) - 1:+.1%}")
